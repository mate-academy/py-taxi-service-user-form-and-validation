from django import forms
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .forms import CarForm, DriverCreationForm, DriverLicenseUpdateForm
from .models import Car, Manufacturer


class DriverFormTests(TestCase):
    def test_both_forms_reject_invalid_license_numbers(self):
        for form_class in (DriverCreationForm, DriverLicenseUpdateForm):
            for number in ("abc12345", "ABC1234X", " ABC12345", "ABC12345 "):
                with self.subTest(form=form_class, number=number):
                    form = form_class(data={"license_number": number})
                    self.assertIn("license_number", form.errors)

    def test_creation_hashes_password(self):
        password = "Example-pass-123"
        form = DriverCreationForm(data={
            "username": "alex",
            "license_number": "ABC12345",
            "password1": password,
            "password2": password,
        })
        self.assertTrue(form.is_valid(), form.errors)
        self.assertTrue(form.save().check_password(password))


class CarAssignmentTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.driver = get_user_model().objects.create_user(
            username="alex", license_number="ABC12345"
        )
        cls.other = get_user_model().objects.create_user(
            username="sam", license_number="DEF67890"
        )
        manufacturer = Manufacturer.objects.create(
            name="Toyota", country="Japan"
        )
        cls.car = Car.objects.create(model="Yaris", manufacturer=manufacturer)
        cls.car.drivers.add(cls.other)
        cls.url = reverse("taxi:toggle-assign-to-car", args=[cls.car.pk])

    def test_driver_checkboxes(self):
        self.assertIsInstance(
            CarForm().fields["drivers"].widget, forms.CheckboxSelectMultiple
        )

    def test_only_authenticated_post_changes_drivers(self):
        self.assertEqual(self.client.post(self.url).status_code, 302)
        self.client.force_login(self.driver)
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(list(self.car.drivers.all()), [self.other])

    def test_toggle_only_affects_current_driver(self):
        self.client.force_login(self.driver)
        response = self.client.post(self.url, follow=True)
        self.assertContains(response, "Delete me from this car")
        self.assertCountEqual(
            self.car.drivers.all(), [self.driver, self.other]
        )
        response = self.client.post(self.url, follow=True)
        self.assertContains(response, "Assign me to this car")
        self.assertEqual(list(self.car.drivers.all()), [self.other])

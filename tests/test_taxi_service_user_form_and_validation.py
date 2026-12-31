from django.contrib.auth import get_user_model
from django import forms
from django.test import TestCase
from django.urls import reverse

from taxi.forms import CarForm, DriverCreationForm, DriverLicenseUpdateForm
from taxi.models import Car, Manufacturer


class ValidLicenseNumberFormTests(TestCase):
    @staticmethod
    def create_form(test_license_number):
        return DriverLicenseUpdateForm(
            data={"license_number": test_license_number}
        )

    def test_validation_license_number_with_valid_data(self):
        self.assertTrue(self.create_form("TES12345").is_valid())

    def test_length_of_license_number_should_be_not_more_than_8(self):
        self.assertFalse(self.create_form("TES123456").is_valid())

    def test_length_of_license_number_should_be_not_less_than_8(self):
        self.assertFalse(self.create_form("TES1234").is_valid())

    def test_first_3_characters_should_be_uppercase_letters(self):
        self.assertFalse(self.create_form("TE123456").is_valid())

    def test_last_5_characters_should_be_be_digits(self):
        self.assertFalse(self.create_form("TEST2345").is_valid())

    def test_creation_form_validates_license_number(self):
        data = {
            "username": "new.driver",
            "password1": "SecurePass123!",
            "password2": "SecurePass123!",
            "license_number": "bad12345",
        }
        self.assertFalse(DriverCreationForm(data=data).is_valid())
        data["license_number"] = "NEW12345"
        self.assertTrue(DriverCreationForm(data=data).is_valid())


class DriverViewsTest(TestCase):
    def setUp(self) -> None:
        self.user = get_user_model().objects.create_user(
            username="admin.user",
            license_number="ADM12345",
            first_name="Admin",
            last_name="User",
            password="1qazcde3",
        )
        self.client.force_login(self.user)

    def test_update_driver_license_number_with_valid_data(self):
        test_license_number = "ADM22345"
        response = self.client.post(
            reverse("taxi:driver-update", kwargs={"pk": self.user.id}),
            data={"license_number": test_license_number},
        )
        self.assertEqual(response.status_code, 302)

    def test_update_driver_license_number_with_not_valid_data(self):
        test_license_number = "a5"
        response = self.client.post(
            reverse("taxi:driver-update", kwargs={"pk": self.user.id}),
            data={"license_number": test_license_number},
        )
        self.assertEqual(response.status_code, 200)

    def test_delete_driver(self):
        driver = get_user_model().objects.create(
            username="not_admin.user",
            license_number="NOT12345",
            first_name="Not Admin",
            last_name="User",
            password="1qazcde3",
        )
        response = self.client.post(
            reverse("taxi:driver-delete", kwargs={"pk": driver.id})
        )
        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            get_user_model().objects.filter(id=driver.id).exists()
        )

    def test_delete_cancel_returns_to_previous_page(self):
        delete_url = reverse(
            "taxi:driver-delete", kwargs={"pk": self.user.pk}
        )
        previous_url = reverse("taxi:driver-list")
        response = self.client.get(delete_url, HTTP_REFERER=previous_url)
        self.assertContains(response, f'href="{previous_url}"')

    def test_delete_cancel_falls_back_to_driver_detail(self):
        delete_url = reverse(
            "taxi:driver-delete", kwargs={"pk": self.user.pk}
        )
        fallback_url = self.user.get_absolute_url()
        self.assertContains(
            self.client.get(delete_url), f'href="{fallback_url}"'
        )
        self.assertContains(
            self.client.get(
                delete_url, HTTP_REFERER="https://other.example/drivers/"
            ),
            f'href="{fallback_url}"',
        )

    def test_create_driver_hashes_password(self):
        response = self.client.post(
            reverse("taxi:driver-create"),
            data={
                "username": "new.driver",
                "password1": "SecurePass123!",
                "password2": "SecurePass123!",
                "license_number": "NEW12345",
            },
        )
        self.assertEqual(response.status_code, 302)
        driver = get_user_model().objects.get(username="new.driver")
        self.assertTrue(driver.check_password("SecurePass123!"))

    def test_assign_and_remove_current_user_from_car(self):
        manufacturer = Manufacturer.objects.create(
            name="Example", country="Ukraine"
        )
        car = Car.objects.create(model="Example", manufacturer=manufacturer)
        url = reverse("taxi:toggle-assign-to-car", kwargs={"pk": car.pk})

        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertEqual(self.client.post(url).status_code, 302)
        self.assertTrue(car.drivers.filter(pk=self.user.pk).exists())
        self.assertContains(
            self.client.get(reverse("taxi:car-detail", kwargs={"pk": car.pk})),
            "Delete me from this car",
        )
        self.assertEqual(self.client.post(url).status_code, 302)
        self.assertFalse(car.drivers.filter(pk=self.user.pk).exists())

    def test_car_form_uses_driver_checkboxes(self):
        self.assertIsInstance(
            CarForm().fields["drivers"].widget,
            forms.CheckboxSelectMultiple,
        )

import re
from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from taxi.models import Car


Driver = get_user_model()
LICENSE_PATTERN = re.compile(r"^[A-Z]{3}[0-9]{5}$")


def check_license_number(license_number):
    if not LICENSE_PATTERN.fullmatch(license_number):
        raise forms.ValidationError(
            "License number must be 8 characters: "
            "first 3 uppercase letters and last 5 digits."
        )
    return license_number


class DriverCreationForm(UserCreationForm):
    license_number = forms.CharField(
        max_length=8,
        required=True,
        validators=[check_license_number],
    )

    class Meta(UserCreationForm.Meta):
        model = Driver
        fields = (
            "username",
            "first_name",
            "last_name",
            "license_number",
        )


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        max_length=8,
        required=True,
        validators=[check_license_number],
    )

    class Meta:
        model = Driver
        fields = ("license_number",)


class CarForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=Driver.objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = Car
        fields = "__all__"

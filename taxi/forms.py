from django import forms
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError
from string import ascii_uppercase, digits

from taxi.models import Car

User = get_user_model()


def validate_license_number(value):

    if len(value) != 8:
        raise ValidationError(
            "The license number must contain 8 characters"
        )
    letters = value[:3]
    numbers = value[3:]

    if not all(letter in ascii_uppercase for letter in letters):
        raise ValidationError(
            "The first 3 characters must be uppercase letters (A–Z)."
        )
    if not all(number in digits for number in numbers):
        raise ValidationError(
            "The last 5 characters must be digits (0–9)."
        )


class DriverCreationForm(UserCreationForm):
    license_number = forms.CharField(validators=[validate_license_number])

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + (
            "license_number",
            "first_name",
            "last_name",
        )


class DriverLicenseUpdateForm(UserChangeForm):
    license_number = forms.CharField(validators=[validate_license_number])

    class Meta(UserChangeForm.Meta):
        model = User
        fields = ("license_number",)


class CarCreationForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = "__all__"
        widgets = {
            "drivers": forms.CheckboxSelectMultiple,
        }

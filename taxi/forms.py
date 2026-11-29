import string

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

from taxi.models import Car

LICENSE_NUMBER_LENGTH = 8
LICENSE_LETTERS_COUNT = 3


def validate_license_number(license_number: str) -> str:
    if len(license_number) != LICENSE_NUMBER_LENGTH:
        raise ValidationError(
            "License number should consist of "
            f"{LICENSE_NUMBER_LENGTH} characters"
        )

    letters = license_number[:LICENSE_LETTERS_COUNT]
    digits = license_number[LICENSE_LETTERS_COUNT:]

    if not all(char in string.ascii_uppercase for char in letters):
        raise ValidationError(
            "First 3 characters should be uppercase letters"
        )
    if not all(char in string.digits for char in digits):
        raise ValidationError("Last 5 characters should be digits")

    return license_number


class DriverCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = UserCreationForm.Meta.fields + (
            "first_name",
            "last_name",
            "license_number",
        )

    def clean_license_number(self) -> str:
        return validate_license_number(self.cleaned_data["license_number"])


class DriverLicenseUpdateForm(forms.ModelForm):
    class Meta:
        model = get_user_model()
        fields = ("license_number",)

    def clean_license_number(self) -> str:
        return validate_license_number(self.cleaned_data["license_number"])


class CarForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Car
        fields = "__all__"

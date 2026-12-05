from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError

from .models import Car

LICENSE_LENGTH = 8


def validate_license_number(license_number: str) -> str:
    if len(license_number) != LICENSE_LENGTH:
        raise ValidationError(
            f"License number should consist of {LICENSE_LENGTH} characters"
        )

    letters, digits = license_number[:3], license_number[3:]

    if not (letters.isascii() and letters.isalpha() and letters.isupper()):
        raise ValidationError(
            "First 3 characters should be uppercase letters"
        )

    if not digits.isdigit():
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
        required=False,
    )

    class Meta:
        model = Car
        fields = "__all__"

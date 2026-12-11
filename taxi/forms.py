import re

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django.core.exceptions import ValidationError

from taxi.models import Car


def validate_license_number(license_number):
    if not license_number:
        raise ValidationError("license_number must be set")
    if len(license_number) != 8:
        raise ValidationError("Ensure the license number is 8 characters long")
    elif not re.fullmatch(r"[A-Z]{3}", license_number[:3]):
        raise ValidationError(
            "Ensure first 3 characters are uppercase letters"
        )
    elif not re.fullmatch(r"[0-9]{5}", license_number[3:]):
        raise ValidationError("Ensure last 5 characters are digits")
    return license_number


class DriverCreationForm(UserCreationForm):
    def clean_license_number(self):
        license_number = self.cleaned_data.get("license_number")
        license_number = validate_license_number(license_number)
        return license_number

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = (
            UserCreationForm.Meta.fields
            + (
                "first_name",
                "last_name",
                "license_number",
            )
        )


class DriverLicenseUpdateForm(forms.ModelForm):
    def clean_license_number(self):
        license_number = self.cleaned_data.get("license_number")
        license_number = validate_license_number(license_number)
        return license_number

    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ("license_number",)


class CarForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False,
    )

    class Meta:
        model = Car
        fields = "__all__"

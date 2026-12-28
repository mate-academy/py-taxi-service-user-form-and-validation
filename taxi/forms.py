from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm

from .models import Car


class LicenseNumberField(forms.RegexField):
    def __init__(self):
        super().__init__(
            regex=r"\A[A-Z]{3}[0-9]{5}\Z",
            strip=False,
            help_text="Format: ABC12345",
            error_messages={
                "invalid": "Use 3 uppercase letters followed by 5 digits."
            },
        )


class DriverCreationForm(UserCreationForm):
    license_number = LicenseNumberField()

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = ("username", "first_name", "last_name", "license_number")


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = LicenseNumberField()

    class Meta:
        model = get_user_model()
        fields = ("license_number",)


class CarForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ("model", "manufacturer", "drivers")
        widgets = {"drivers": forms.CheckboxSelectMultiple()}

from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator

from taxi.models import Driver, Car


class DriverLicenseUpdateForm(forms.ModelForm):
    LICENSE_NUM_LENGTH = 8
    license_number = forms.CharField(
        validators=[
            RegexValidator(
                regex=r"^[A-Z]{3}[0-9]{5}$",
                message="Use three uppercase letters, and five digits.",
            )
        ]
    )

    class Meta:
        model = get_user_model()
        fields = "username", "first_name", "last_name", "license_number"


class DriverCreateForm(UserCreationForm):
    LICENSE_NUM_LENGTH = 8
    license_number = forms.CharField(
        validators=[
            RegexValidator(
                regex=r"^[A-Z]{3}[0-9]{5}$",
                message="Use three uppercase letters, and five digits.",
            )
        ]
    )

    class Meta:
        model = get_user_model()
        fields = (
            "username",
            "first_name",
            "last_name",
            "password1",
            "password2",
            "license_number"
        )


class CarCreateForm(forms.ModelForm):
    class Meta:
        model = Car
        fields = ("model", "manufacturer", "drivers")
        widgets = {
            "drivers": forms.CheckboxSelectMultiple,
        }

import django.forms as forms
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator
from django.contrib.auth.forms import UserCreationForm

from .models import Driver, Car


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{3}\d{5}$")]
    )

    class Meta:
        model = Driver
        fields = ("license_number",)


class DriverCreateForm(UserCreationForm):
    license_number = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{3}\d{5}$")]
    )

    class Meta:
        model = get_user_model()
        fields = (
            "username",
            "email",
            "license_number",
            "first_name",
            "last_name"
        )


class CarCreateForm(forms.ModelForm):

    class Meta:
        model = Car
        fields = "__all__"
        widgets = {
            "drivers": forms.CheckboxSelectMultiple,
        }

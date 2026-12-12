import django.forms as forms
from django.core.validators import RegexValidator
from django.contrib.auth.forms import UserCreationForm

from .models import Driver


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{3}\d{5}$")]
    )

    class Meta:
        model = Driver
        fields = ("license_number",)


class DriverCreateForm(UserCreationForm):
    license_plate = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{2}\d{4}[A-Z]{2}$")]
    )
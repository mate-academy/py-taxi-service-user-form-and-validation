import django.forms as forms
from django.core.validators import RegexValidator

from .models import Driver


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{3}\d{5}$")]
    )

    class Meta:
        model = Driver
        license = {
            "driver_license_number": forms.CharField()
        }
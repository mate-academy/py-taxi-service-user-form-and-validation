import django.forms as forms
from django.core.validators import RegexValidator

from .models import Driver


class DriverLicenseUpdateForm(forms.ModelForm):
    license_plate = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{2}\d{4}[A-Z]{2}$")]
    )

    class Meta:
        model = Driver
import django.forms as forms

from .models import Driver


class DriverLicenseUpdateForm(forms.ModelForm):
    class Meta:
        model = Driver
import django.forms as forms
from django.contrib.auth import get_user_model
from django.contrib.auth.models import User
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
    license_number = forms.CharField(
        validators=[RegexValidator(r"^[A-Z]{3}\d{5}$")]
    )

    class Meta:
        model = get_user_model()
        fields = ("username", "email", "license_number", "first_name", "last_name", "password1", "password2")
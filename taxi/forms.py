from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django.core.validators import RegexValidator

from taxi.models import Car


class DriverCreationForm(UserCreationForm):
    license_number = forms.CharField(
        max_length=8,
        validators=[RegexValidator(
            regex=r"[A-Z]{3}[0-9]{5}",
            message="License number must contain exactly 3 uppercase letters "
                    "followed by 5 digits (e.g. ABC12345)."
        )]
    )

    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = (
            "username",
            "first_name",
            "last_name",
            "license_number"
        )


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        max_length=8,
        validators=[RegexValidator(
            regex=r"[A-Z]{3}[0-9]{5}",
            message="License number must contain exactly 3 uppercase letters "
                    "followed by 5 digits (e.g. ABC12345)."
        )]
    )

    class Meta:
        model = get_user_model()
        fields = ("license_number",)


class CarForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
    )

    class Meta:
        model = Car
        fields = "__all__"

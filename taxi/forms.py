import re

from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django import forms

from taxi.models import Driver, Car


class DriverCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = UserCreationForm.Meta.fields + (
            "first_name",
            "last_name",
            "license_number"
        )

    def clean_license_number(self):
        license_number = self.cleaned_data.get(
            "license_number"
        )
        result = re.match(
            r"^[A-Z]{3}\d{5}$",
            str(license_number)
        )

        if not result:
            raise forms.ValidationError(
                "Этот license_number не відповідає вимогам. Будьте уважні!"
            )
        return license_number


class DriverLicenseUpdateForm(UserChangeForm):
    password = None

    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ("license_number", )

    def clean_license_number(self):
        license_number = self.cleaned_data.get("license_number")
        result = re.match(r"^[A-Z]{3}\d{5}$", str(license_number))

        if not result:
            raise forms.ValidationError(
                "Этот license_number не відповідає вимогам. Будьте уважні!"
            )
        return license_number


class CarForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=False
    )

    class Meta:
        model = Car
        fields = "__all__"

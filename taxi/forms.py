from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import ValidationError
from django import forms

from taxi.models import Car


class DriverCreateForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = (UserCreationForm.Meta.fields
                  + ("license_number", "first_name", "last_name", "is_staff"))

    def clean_license_number(self):
        license_number = self.cleaned_data["license_number"]

        if len(license_number) != 8:
            raise ValidationError(
                "Ensure that proper length of license number"
            )
        license_letters = license_number[:3]
        if not (license_letters.isalpha() and license_letters.isupper()):
            raise ValidationError(
                "First three chars should be UPPERCASE."
            )
        if not license_number[3::].isdigit():
            raise ValidationError(
                "Last five chars should be numbers."
            )
        return license_number


class DriverLicenseUpdateForm(forms.ModelForm):
    class Meta:
        fields = ("license_number",)
        model = get_user_model()

    def clean_license_number(self):
        license_number = self.cleaned_data["license_number"]

        if len(license_number) != 8:
            raise ValidationError(
                "Ensure that proper length of license number"
            )
        license_letters = license_number[:3]
        if not (license_letters.isalpha() and license_letters.isupper()):
            raise ValidationError(
                "First three chars should be UPPERCASE."
            )
        if not license_number[3::].isdigit():
            raise ValidationError(
                "Last five chars should be numbers."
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

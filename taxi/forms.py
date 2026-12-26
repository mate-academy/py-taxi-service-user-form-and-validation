from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm
from django import forms

from taxi.models import Driver, Car


class DriverCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = get_user_model()
        fields = UserCreationForm.Meta.fields + ("first_name",
                                                 "last_name",
                                                 "license_number",)

    def clean_license_number(self):
        license_number = self.cleaned_data["license_number"]
        if len(license_number) != 8:
            raise (forms.ValidationError
                   ("License_number must be 8 digits"))
        if not license_number[:3].isalpha():
            raise (forms.ValidationError
                   ("License_numbers first 3 digits must be alphabetical"))
        if not license_number[:3].isupper():
            raise (forms.ValidationError
                   ("License_numbers first 3 digits must be uppercase"))
        if not license_number[3:].isdigit():
            raise (forms.ValidationError
                   ("License_numbers last 5 characters must be digits"))
        return license_number


class DriverLicenseUpdateForm(UserChangeForm):
    class Meta(UserChangeForm.Meta):
        model = get_user_model()
        fields = ("license_number",)

    def clean_license_number(self):
        license_number = self.cleaned_data["license_number"]
        if len(license_number) != 8:
            raise (forms.ValidationError
                   ("License_number must be 8 digits"))
        if not license_number[:3].isalpha():
            raise (forms.ValidationError
                   ("License_numbers first 3 digits must be alphabetical"))
        if not license_number[:3].isupper():
            raise (forms.ValidationError
                   ("License_numbers first 3 digits must be uppercase"))
        if not license_number[3:].isdigit():
            raise (forms.ValidationError
                   ("License_numbers last 5 characters must be digits"))
        return license_number


class CarcreationForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        widget=forms.CheckboxSelectMultiple,
        required=True
    )

    class Meta(UserCreationForm.Meta):
        model = Car
        fields = ["model", "manufacturer", "drivers"]

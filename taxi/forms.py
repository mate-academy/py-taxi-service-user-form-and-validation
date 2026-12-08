from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.core.validators import RegexValidator
from django.forms.widgets import CheckboxSelectMultiple

from .models import Driver, Car


class DriverLicenseUpdateForm(forms.ModelForm):
    license_number = forms.CharField(
        min_length=8,
        max_length=8,
        validators=[RegexValidator(regex=r"\A[A-Z]{3}[0-9]{5}\Z")],
        required=True,
    )

    class Meta:
        model = get_user_model()
        fields = ("license_number",)


class AuthorCreationForm(UserCreationForm):
    license_number = forms.CharField(
        min_length=8,
        max_length=8,
        validators=[RegexValidator(regex=r"\A[A-Z]{3}[0-9]{5}\Z")],
        required=True,
    )

    class Meta:
        model = get_user_model()
        fields = UserCreationForm.Meta.fields + ("license_number",)


class CarCreationForm(forms.ModelForm):
    drivers = forms.ModelMultipleChoiceField(
        queryset=get_user_model().objects.all(),
        required=False,
        widget=CheckboxSelectMultiple
    )

    class Meta:
        model = Car
        fields = "__all__"

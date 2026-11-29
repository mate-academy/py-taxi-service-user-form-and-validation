from django import forms


def validate_license_number(value):
    if len(value) != 8:
        raise forms.ValidationError(
            "License number must be 8 characters long."
        )

    letters = value[:3]
    digits = value[3:]

    if not (letters.isascii() and letters.isalpha() and letters.isupper()):
        raise forms.ValidationError(
            "The first 3 characters must be uppercase Latin letters."
        )

    if not (digits.isascii() and digits.isdigit()):
        raise forms.ValidationError(
            "The last 5 characters must be digits from 0 to 9."
        )

    return value

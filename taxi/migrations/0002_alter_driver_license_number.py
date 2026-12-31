from django.core.validators import RegexValidator
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("taxi", "0001_initial"),
    ]

    operations = [
        migrations.AlterField(
            model_name="driver",
            name="license_number",
            field=models.CharField(
                max_length=255,
                unique=True,
                validators=[
                    RegexValidator(
                        regex=r"\A[A-Z]{3}[0-9]{5}\Z",
                        message=(
                            "License number must contain 3 uppercase letters "
                            "and 5 digits."
                        ),
                    )
                ],
            ),
        ),
    ]

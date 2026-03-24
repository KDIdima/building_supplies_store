from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models


class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="Пользователь",
    )
    phone = models.CharField(
        "Телефон",
        max_length=20,
        blank=True,
        validators=[RegexValidator(regex=r"^[0-9+\-() ]+$", message="Введите корректный номер телефона.")],
    )
    city = models.CharField("Город", max_length=120, blank=True)
    address = models.CharField("Адрес", max_length=255, blank=True)
    company_name = models.CharField("Компания", max_length=255, blank=True)

    class Meta:
        verbose_name = "Профиль"
        verbose_name_plural = "Профили"

    def __str__(self) -> str:
        return f"Профиль {self.user.get_username()}"

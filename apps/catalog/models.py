from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models
from django.urls import reverse


class Category(models.Model):
    name = models.CharField("Название", max_length=120, unique=True)
    slug = models.SlugField("Slug", max_length=150, unique=True)
    description = models.TextField("Описание", blank=True)
    image = models.ImageField("Изображение", upload_to="categories/", blank=True, null=True)
    is_active = models.BooleanField("Активна", default=True)
    created_at = models.DateTimeField("Создана", auto_now_add=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ("name",)
        indexes = [models.Index(fields=("slug",)), models.Index(fields=("is_active",))]

    def __str__(self) -> str:
        return self.name

    def get_absolute_url(self):
        return reverse("catalog:category_detail", kwargs={"slug": self.slug})


class Product(models.Model):
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name="products",
        verbose_name="Категория",
    )
    name = models.CharField("Название", max_length=255)
    slug = models.SlugField("Slug", max_length=255, unique=True)
    short_description = models.CharField("Краткое описание", max_length=255)
    description = models.TextField("Полное описание")
    price = models.DecimalField(
        "Цена",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    stock_quantity = models.PositiveIntegerField("Остаток на складе", default=0)
    sku = models.CharField("Артикул", max_length=64, unique=True)
    brand = models.CharField("Бренд", max_length=120)
    unit = models.CharField("Единица измерения", max_length=30, default="шт")
    image = models.ImageField("Изображение", upload_to="products/", blank=True, null=True)
    is_active = models.BooleanField("Активен", default=True)
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлен", auto_now=True)

    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        ordering = ("-created_at", "name")
        indexes = [
            models.Index(fields=("slug",)),
            models.Index(fields=("name",)),
            models.Index(fields=("price",)),
            models.Index(fields=("is_active",)),
            models.Index(fields=("category", "is_active")),
        ]

    def __str__(self) -> str:
        return self.name

    def clean(self):
        super().clean()
        if self.stock_quantity < 0:
            raise ValidationError({"stock_quantity": "Количество на складе не может быть отрицательным."})
        if self.price < 0:
            raise ValidationError({"price": "Цена не может быть отрицательной."})

    def get_absolute_url(self):
        return reverse("catalog:product_detail", kwargs={"slug": self.slug})

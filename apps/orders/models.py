from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator, RegexValidator
from django.db import models, transaction

from apps.catalog.models import Product


class Order(models.Model):
    class Status(models.TextChoices):
        NEW = "new", "Новый"
        PROCESSING = "processing", "В обработке"
        CONFIRMED = "confirmed", "Подтвержден"
        SHIPPED = "shipped", "Отправлен"
        COMPLETED = "completed", "Завершен"
        CANCELED = "canceled", "Отменен"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        related_name="orders",
        null=True,
        blank=True,
        verbose_name="Пользователь",
    )
    customer_name = models.CharField("Имя заказчика", max_length=255)
    phone = models.CharField(
        "Телефон",
        max_length=20,
        validators=[RegexValidator(regex=r"^[0-9+\-() ]+$", message="Введите корректный номер телефона.")],
    )
    email = models.EmailField("Email")
    delivery_address = models.TextField("Адрес доставки")
    comment = models.TextField("Комментарий", blank=True)
    total_amount = models.DecimalField(
        "Итоговая сумма",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.00"))],
    )
    status = models.CharField("Статус", max_length=20, choices=Status.choices, default=Status.NEW)
    created_at = models.DateTimeField("Создан", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлен", auto_now=True)

    class Meta:
        verbose_name = "Заказ"
        verbose_name_plural = "Заказы"
        ordering = ("-created_at",)
        indexes = [models.Index(fields=("status",)), models.Index(fields=("created_at",))]

    def __str__(self) -> str:
        return f"Заказ #{self.pk}"

    @classmethod
    def create_from_cart(cls, *, user, cart, cleaned_data):
        with transaction.atomic():
            order = cls.objects.create(
                user=user,
                customer_name=cleaned_data["customer_name"],
                phone=cleaned_data["phone"],
                email=cleaned_data["email"],
                delivery_address=cleaned_data["delivery_address"],
                comment=cleaned_data.get("comment", ""),
                total_amount=cart.get_total_price(),
            )
            for item in cart:
                product = item["product"]
                quantity = item["quantity"]
                if quantity > product.stock_quantity:
                    raise ValueError(f"Недостаточно товара {product.name} на складе.")
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    product_name=product.name,
                    sku=product.sku,
                    price=item["price"],
                    quantity=quantity,
                )
                product.stock_quantity -= quantity
                product.save(update_fields=["stock_quantity", "updated_at"])
            return order


class OrderItem(models.Model):
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items", verbose_name="Заказ")
    product = models.ForeignKey(Product, on_delete=models.SET_NULL, null=True, blank=True, related_name="order_items")
    product_name = models.CharField("Название товара", max_length=255)
    sku = models.CharField("Артикул", max_length=64)
    price = models.DecimalField("Цена", max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField("Количество")

    class Meta:
        verbose_name = "Позиция заказа"
        verbose_name_plural = "Позиции заказа"

    def __str__(self) -> str:
        return f"{self.product_name} x {self.quantity}"

    @property
    def total_price(self):
        return self.price * self.quantity

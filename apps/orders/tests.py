from decimal import Decimal

from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse

from apps.catalog.models import Category, Product
from .models import Order


class OrdersTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username="buyer", email="buyer@example.com", password="StrongPassword123"
        )
        self.category = Category.objects.create(name="Сухие смеси", slug="suhie-smesi")
        self.product = Product.objects.create(
            category=self.category,
            name="Цемент М500",
            slug="cement-m500",
            short_description="Тестовый цемент",
            description="Описание товара",
            price=Decimal("500.00"),
            stock_quantity=25,
            sku="CEM-500",
            brand="EuroCement",
            unit="мешок",
        )

    def test_checkout_creates_order(self):
        self.client.login(username="buyer", password="StrongPassword123")
        session = self.client.session
        session["cart"] = {
            str(self.product.id): {
                "quantity": 2,
                "price": str(self.product.price),
                "name": self.product.name,
                "sku": self.product.sku,
            }
        }
        session.save()

        response = self.client.post(
            reverse("orders:checkout"),
            {
                "customer_name": "Покупатель",
                "phone": "+79990000000",
                "email": "buyer@example.com",
                "delivery_address": "Москва, ул. Строителей, 10",
                "comment": "Позвонить за час",
            },
        )

        order = Order.objects.first()
        self.assertRedirects(response, reverse("orders:detail", kwargs={"pk": order.pk}))
        self.assertEqual(order.items.count(), 1)
        self.product.refresh_from_db()
        self.assertEqual(self.product.stock_quantity, 23)

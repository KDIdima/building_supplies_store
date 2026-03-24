from decimal import Decimal

from django.test import Client, TestCase
from django.urls import reverse

from apps.catalog.models import Category, Product


class CartTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name="Крепеж", slug="krepezh")
        self.product = Product.objects.create(
            category=self.category,
            name="Саморезы",
            slug="samorezy",
            short_description="Тестовый крепеж",
            description="Подробное описание",
            price=Decimal("150.00"),
            stock_quantity=10,
            sku="FIX-001",
            brand="FixPro",
            unit="упак",
        )

    def test_add_product_to_cart(self):
        response = self.client.post(reverse("cart:add", kwargs={"product_id": self.product.id}), {"quantity": 2})
        self.assertRedirects(response, reverse("cart:detail"))
        session_cart = self.client.session.get("cart", {})
        self.assertEqual(session_cart[str(self.product.id)]["quantity"], 2)

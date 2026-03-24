from decimal import Decimal

from django.test import Client, TestCase
from django.urls import reverse

from .models import Category, Product


class CatalogModelTests(TestCase):
    def test_product_absolute_url(self):
        category = Category.objects.create(name="Инструменты", slug="instrumenty")
        product = Product.objects.create(
            category=category,
            name="Тестовый товар",
            slug="testovyj-tovar",
            short_description="Краткое описание",
            description="Подробное описание",
            price=Decimal("100.00"),
            stock_quantity=5,
            sku="SKU-001",
            brand="Brand",
            unit="шт",
        )
        self.assertEqual(product.get_absolute_url(), reverse("catalog:product_detail", kwargs={"slug": product.slug}))


class CatalogViewsTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.category = Category.objects.create(name="Электрика", slug="elektrika")
        self.product = Product.objects.create(
            category=self.category,
            name="Розетка",
            slug="rozetka",
            short_description="Товар для электромонтажа",
            description="Подробное описание розетки",
            price=Decimal("250.00"),
            stock_quantity=20,
            sku="ELE-001",
            brand="Electro",
            unit="шт",
        )

    def test_product_list_page(self):
        response = self.client.get(reverse("catalog:product_list"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.product.name)

    def test_search_filter(self):
        response = self.client.get(reverse("catalog:product_list"), {"query": "Розетка"})
        self.assertContains(response, self.product.name)

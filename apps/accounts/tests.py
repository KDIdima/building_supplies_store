from django.contrib.auth.models import User
from django.test import Client, TestCase
from django.urls import reverse


class AccountsTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_register_user(self):
        response = self.client.post(
            reverse("accounts:register"),
            {
                "username": "student",
                "first_name": "Иван",
                "last_name": "Петров",
                "email": "student@example.com",
                "password1": "StrongPassword123",
                "password2": "StrongPassword123",
            },
        )
        self.assertRedirects(response, reverse("accounts:profile"))
        self.assertTrue(User.objects.filter(username="student").exists())

    def test_login_user(self):
        User.objects.create_user(username="student", email="student@example.com", password="StrongPassword123")
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "student", "password": "StrongPassword123"},
        )
        self.assertEqual(response.status_code, 302)

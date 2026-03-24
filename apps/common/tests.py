from io import StringIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase


class CreateOrUpdateAdminCommandTests(TestCase):
    @patch.dict("os.environ", {}, clear=True)
    def test_command_skips_when_env_is_missing(self):
        output = StringIO()

        call_command("create_or_update_admin", stdout=output)

        self.assertIn("Суперпользователь не создан", output.getvalue())
        self.assertEqual(get_user_model().objects.count(), 0)

    @patch.dict(
        "os.environ",
        {
            "DJANGO_SUPERUSER_USERNAME": "admin",
            "DJANGO_SUPERUSER_EMAIL": "admin@example.com",
            "DJANGO_SUPERUSER_PASSWORD": "StrongPassword123",
        },
        clear=True,
    )
    def test_command_creates_superuser(self):
        call_command("create_or_update_admin")

        user = get_user_model().objects.get(username="admin")
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_staff)
        self.assertEqual(user.email, "admin@example.com")
        self.assertTrue(user.check_password("StrongPassword123"))

    @patch.dict(
        "os.environ",
        {
            "DJANGO_SUPERUSER_USERNAME": "admin",
            "DJANGO_SUPERUSER_EMAIL": "admin@example.com",
            "DJANGO_SUPERUSER_PASSWORD": "StrongPassword123",
        },
        clear=True,
    )
    def test_command_is_idempotent(self):
        call_command("create_or_update_admin")
        call_command("create_or_update_admin")

        self.assertEqual(get_user_model().objects.filter(username="admin").count(), 1)

    def test_command_updates_existing_user(self):
        user_model = get_user_model()
        user_model.objects.create_user(
            username="admin",
            email="old@example.com",
            password="OldPassword123",
            is_staff=False,
            is_superuser=False,
        )

        with patch.dict(
            "os.environ",
            {
                "DJANGO_SUPERUSER_USERNAME": "admin",
                "DJANGO_SUPERUSER_EMAIL": "new@example.com",
                "DJANGO_SUPERUSER_PASSWORD": "NewPassword123",
            },
            clear=True,
        ):
            call_command("create_or_update_admin")

        user = user_model.objects.get(username="admin")
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.is_staff)
        self.assertEqual(user.email, "new@example.com")
        self.assertTrue(user.check_password("NewPassword123"))

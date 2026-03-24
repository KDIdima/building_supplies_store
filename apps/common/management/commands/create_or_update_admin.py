import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Create or update a superuser from environment variables."

    required_env_names = (
        "DJANGO_SUPERUSER_USERNAME",
        "DJANGO_SUPERUSER_EMAIL",
        "DJANGO_SUPERUSER_PASSWORD",
    )

    def handle(self, *args, **options):
        credentials = {name: os.getenv(name, "").strip() for name in self.required_env_names}
        missing = [name for name, value in credentials.items() if not value]
        if missing:
            self.stdout.write(
                self.style.WARNING(
                    "Суперпользователь не создан: отсутствуют переменные окружения "
                    + ", ".join(missing)
                    + "."
                )
            )
            return

        username = credentials["DJANGO_SUPERUSER_USERNAME"]
        email = credentials["DJANGO_SUPERUSER_EMAIL"]
        password = credentials["DJANGO_SUPERUSER_PASSWORD"]

        user_model = get_user_model()
        user = user_model.objects.filter(username=username).first()
        if user is None:
            user = user_model.objects.filter(email__iexact=email).first()

        created = False
        if user is None:
            user = user_model.objects.create_user(username=username, email=email, password=password)
            created = True
        else:
            user.username = username
            if email:
                user.email = email
            if password:
                user.set_password(password)

        user.is_staff = True
        user.is_superuser = True
        user.is_active = True
        user.save()

        if created:
            self.stdout.write(self.style.SUCCESS(f"Суперпользователь '{username}' успешно создан."))
        else:
            self.stdout.write(self.style.SUCCESS(f"Суперпользователь '{username}' успешно обновлен."))

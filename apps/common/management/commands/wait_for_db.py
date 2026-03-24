import time

from django.core.management.base import BaseCommand
from django.db import connections
from django.db.utils import OperationalError


class Command(BaseCommand):
    help = "Wait until the configured database is available."

    def handle(self, *args, **options):
        self.stdout.write("Ожидание доступности базы данных...")
        db_conn = None
        for _ in range(30):
            try:
                db_conn = connections["default"]
                db_conn.cursor()
                break
            except OperationalError:
                time.sleep(1)
        else:
            raise OperationalError("Не удалось дождаться подключения к базе данных.")

        self.stdout.write(self.style.SUCCESS("База данных доступна."))

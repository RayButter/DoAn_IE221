import os

from django.core.management.base import BaseCommand
from django.db import transaction

from shop.models import User


class Command(BaseCommand):
    @transaction.atomic
    def handle(self, *args, **options):
        accounts = [
            ("admin_demo", "Quản trị viên", User.Role.ADMIN),
            ("khach_a", "Khách A", User.Role.CUSTOMER),
            ("khach_b", "Khách B", User.Role.CUSTOMER),
        ]
        for username, name, role in accounts:
            if not User.objects.filter(username=username).exists():
                user = User(username=username, full_name=name, role=role)
                user.set_password(os.environ[f"DEMO_{role}_PASSWORD"])
                user.save()
        self.stdout.write("Đã chuẩn bị tài khoản mẫu.")

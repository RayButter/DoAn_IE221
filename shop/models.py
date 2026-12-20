from django.contrib.auth.base_user import AbstractBaseUser
from django.core.validators import MinValueValidator
from django.db import models


class User(AbstractBaseUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Quản trị viên"
        CUSTOMER = "CUSTOMER", "Khách hàng"

    username = models.CharField(max_length=60, unique=True)
    full_name = models.CharField(max_length=100)
    role = models.CharField(max_length=10, choices=Role, default=Role.CUSTOMER)
    is_active = models.BooleanField(default=True)
    USERNAME_FIELD = "username"


class Product(models.Model):
    name = models.CharField(max_length=100, unique=True)
    price = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    is_active = models.BooleanField(default=True)


class SaleEvent(models.Model):
    name = models.CharField(max_length=100)
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    discount_type = models.CharField(max_length=10, choices=[("PERCENT", "Phần trăm"), ("FIXED", "Số tiền")])
    discount = models.PositiveIntegerField()


class SaleItem(models.Model):
    event = models.ForeignKey(SaleEvent, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.PROTECT)
    quota = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    unit_price = models.PositiveIntegerField()

    class Meta:
        unique_together = [("event", "product")]


class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDING", "Đang giữ"
        CONFIRMED = "CONFIRMED", "Đã xác nhận"
        CANCELLED = "CANCELLED", "Đã hủy"
        EXPIRED = "EXPIRED", "Hết hạn"

    customer = models.ForeignKey(User, on_delete=models.PROTECT)
    item = models.ForeignKey(SaleItem, on_delete=models.PROTECT, related_name="orders")
    quantity = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    status = models.CharField(max_length=10, choices=Status, default=Status.PENDING)
    expires_at = models.DateTimeField()

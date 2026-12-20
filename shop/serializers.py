from django.contrib.auth.password_validation import validate_password
from rest_framework import serializers

from .models import Product, User


class RegisterForm(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, trim_whitespace=False, max_length=128, validators=[validate_password])

    class Meta:
        model = User
        fields = ["id", "username", "full_name", "password"]

    def create(self, validated_data):
        password = validated_data.pop("password")
        user = User(**validated_data)
        user.set_password(password)
        user.save()
        return user


class LoginForm(serializers.Serializer):
    username = serializers.CharField(max_length=60)
    password = serializers.CharField(trim_whitespace=False, max_length=128)


class ProductSerializer(serializers.ModelSerializer):
    is_active = serializers.BooleanField(required=False)

    class Meta:
        model = Product
        fields = ["id", "name", "price", "is_active"]

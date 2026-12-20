import os

from django.core.management import call_command
from django.db import connection
from django.test import override_settings
from rest_framework.test import APIClient, APITestCase

from .models import User


@override_settings(SECURE_SSL_REDIRECT=False)
class AccountTests(APITestCase):
    def test_database(self):
        call_command("seed_demo")
        call_command("seed_demo")
        self.assertEqual(User.objects.count(), 3)
        self.assertEqual(len(connection.introspection.table_names()), 6)

    def test_register_and_login(self):
        data = {"username": "an", "password": "DemoAccount_2026!", "full_name": "An", "role": "ADMIN"}
        result = self.client.post("/api/register", data)
        self.assertEqual(result.status_code, 201)
        self.assertNotIn("password", result.data)
        self.assertEqual(self.client.post("/api/register", data).status_code, 400)
        login = self.client.post("/api/login", data)
        self.assertEqual(login.data["role"], "CUSTOMER")
        self.assertIn("access_token", login.data)
        data["password"] = "sai"
        self.assertEqual(self.client.post("/api/login", data).status_code, 401)


@override_settings(SECURE_SSL_REDIRECT=False)
class ProductTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo")

    def login(self, username, role):
        data = {"username": username, "password": os.environ[f"DEMO_{role}_PASSWORD"]}
        token = self.client.post("/api/login", data).data["access_token"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {token}")

    def test_permissions(self):
        data = {"name": "Áo thun", "price": 150000}
        self.assertEqual(self.client.get("/api/products").status_code, 200)
        self.assertEqual(self.client.post("/api/products", data).status_code, 401)
        self.login("khach_a", "CUSTOMER")
        self.assertEqual(self.client.post("/api/products", data).status_code, 403)

    def test_manage_products(self):
        self.login("admin_demo", "ADMIN")
        data = {"name": "Áo thun", "price": 150000}
        result = self.client.post("/api/products", data, format="json")
        self.assertEqual(result.status_code, 201)
        url = f"/api/products/{result.data['id']}"
        data["is_active"] = False
        self.assertEqual(self.client.put(url, data, format="json").status_code, 200)
        self.assertEqual(len(self.client.get("/api/products").data), 1)
        self.assertEqual(APIClient().get("/api/products").data, [])
        self.assertEqual(self.client.delete(url).status_code, 204)

    def test_invalid_price(self):
        self.login("admin_demo", "ADMIN")
        result = self.client.post("/api/products", {"name": "Túi", "price": 0})
        self.assertEqual(result.status_code, 400)

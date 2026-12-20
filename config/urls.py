from django.urls import path

from shop import views

urlpatterns = [
    path("api/register", views.Register.as_view()),
    path("api/login", views.Login.as_view()),
    path("api/products", views.Products.as_view()),
    path("api/products/<int:pk>", views.EditProduct.as_view()),
]

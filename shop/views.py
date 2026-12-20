from django.db.models import ProtectedError
from rest_framework import generics
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView

from .authentication import create_access_token
from .models import Product, User
from .permissions import AdminOrReadOnly
from .serializers import LoginForm, ProductSerializer, RegisterForm


class Register(generics.CreateAPIView):
    throttle_scope = "auth"
    permission_classes = [AllowAny]
    authentication_classes = []
    serializer_class = RegisterForm


class Login(APIView):
    throttle_scope = "auth"
    permission_classes = [AllowAny]
    authentication_classes = []

    def post(self, request):
        form = LoginForm(data=request.data)
        form.is_valid(raise_exception=True)
        data = form.validated_data
        user = User.objects.filter(username=data["username"], is_active=True).first()
        if not user or not user.check_password(data["password"]):
            return Response({"detail": "Sai tên đăng nhập hoặc mật khẩu."}, status=401)
        return Response({"access_token": create_access_token(user), "role": user.role})


class Products(generics.ListCreateAPIView):
    permission_classes = [AdminOrReadOnly]
    serializer_class = ProductSerializer

    def get_queryset(self):
        if self.request.user and self.request.user.role == User.Role.ADMIN:
            return Product.objects.all()
        return Product.objects.filter(is_active=True)


class EditProduct(generics.UpdateAPIView):
    permission_classes = [AdminOrReadOnly]
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    http_method_names = ["put", "delete", "options"]

    def delete(self, request, pk):
        try:
            self.get_object().delete()
        except ProtectedError:
            return Response({"detail": "Sản phẩm đã có trong đợt bán."}, status=409)
        return Response(status=204)

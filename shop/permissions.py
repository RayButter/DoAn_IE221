from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import User


class AdminOrReadOnly(BasePermission):
    def has_permission(self, request, view):
        return request.method in SAFE_METHODS or bool(request.user and request.user.role == User.Role.ADMIN)

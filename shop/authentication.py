from datetime import timedelta

import jwt
from django.conf import settings
from django.utils import timezone
from rest_framework.authentication import BaseAuthentication, get_authorization_header
from rest_framework.exceptions import AuthenticationFailed

from .models import User


def create_access_token(user):
    now = timezone.now()
    return jwt.encode({"sub": str(user.pk), "iat": now, "exp": now + timedelta(hours=1), "iss": "ie221-baseline"}, settings.SECRET_KEY, algorithm="HS256")


class AccessTokenAuthentication(BaseAuthentication):
    def authenticate(self, request):
        parts = get_authorization_header(request).split()
        if not parts:
            return None
        if len(parts) != 2 or parts[0].lower() != b"bearer":
            raise AuthenticationFailed("Header đăng nhập phải là Bearer <access_token>.")
        try:
            payload = jwt.decode(parts[1], settings.SECRET_KEY, algorithms=["HS256"], issuer="ie221-baseline", options={"require": ["sub", "exp", "iat", "iss"]})
            user = User.objects.get(pk=int(payload["sub"]), is_active=True)
        except (jwt.PyJWTError, User.DoesNotExist, ValueError, TypeError):
            raise AuthenticationFailed("Token không hợp lệ hoặc đã hết hạn.")
        return user, payload

    def authenticate_header(self, request):
        return "Bearer"

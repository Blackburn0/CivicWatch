from django.urls import path
from users.views import register, profile
from rest_framework_simplejwt.views import (TokenObtainPairView,TokenRefreshView)

urlpatterns = [
    path("login", TokenObtainPairView.as_view(), name="users-login"),
    path("jwt/refresh/", TokenRefreshView.as_view(), name="jwt-refresh"),
    path("register/", register, name="users-register"),
    path("profile/", profile, name="users-profile"),
]

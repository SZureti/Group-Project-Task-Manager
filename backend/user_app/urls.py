from django.urls import path

from .views import Login, Logout, Me, Register

urlpatterns = [
    path("auth/register/", Register.as_view()),
    path("auth/login/", Login.as_view()),
    path("auth/logout/", Logout.as_view()),
    path("users/me/", Me.as_view()),
]

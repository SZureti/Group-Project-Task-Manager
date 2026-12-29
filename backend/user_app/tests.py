from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import User


class AuthTests(APITestCase):
    def test_register_returns_token_and_user(self):
        response = self.client.post(
            reverse("register"),
            {"username": "alice", "email": "alice@example.com", "password": "password123"},
        )
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn("token", response.data)
        self.assertEqual(response.data["user"]["username"], "alice")

    def test_login_me_and_logout_flow(self):
        User.objects.create_user(
            username="bob", email="bob@example.com", password="password123"
        )
        login_res = self.client.post(
            reverse("login"), {"username": "bob", "password": "password123"}
        )
        self.assertEqual(login_res.status_code, status.HTTP_200_OK)
        token = login_res.data["token"]

        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")
        me_res = self.client.get(reverse("me"))
        self.assertEqual(me_res.status_code, status.HTTP_200_OK)
        self.assertEqual(me_res.data["email"], "bob@example.com")

        logout_res = self.client.post(reverse("logout"))
        self.assertEqual(logout_res.status_code, status.HTTP_204_NO_CONTENT)

        after_logout = self.client.get(reverse("me"))
        self.assertEqual(after_logout.status_code, status.HTTP_401_UNAUTHORIZED)

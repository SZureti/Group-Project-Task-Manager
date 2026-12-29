from rest_framework.test import APITestCase


class AuthTests(APITestCase):
    def setUp(self):
        self.data = {"username": "alice", "email": "alice@example.com", "password": "Str0ng-pass-123"}
        self.res = self.client.post("/api/v1/auth/register/", self.data, format="json")

    def use_token(self, token):
        self.client.credentials(HTTP_AUTHORIZATION=f"Token {token}")

    def test_register(self):
        self.assertEqual(self.res.status_code, 201)
        self.assertIn("token", self.res.data)
        self.assertNotIn("password", self.res.data["user"])

    def test_login_and_view_own_info(self):
        res = self.client.post("/api/v1/auth/login/", self.data, format="json")
        self.use_token(res.data["token"])
        self.assertEqual(self.client.get("/api/v1/users/me/").data["username"], "alice")

    def test_wrong_password_is_rejected(self):
        res = self.client.post("/api/v1/auth/login/", {"username": "alice", "password": "nope"}, format="json")
        self.assertEqual(res.status_code, 400)

    def test_logout_ends_the_token(self):
        self.use_token(self.res.data["token"])
        self.assertEqual(self.client.post("/api/v1/auth/logout/").status_code, 204)
        self.assertEqual(self.client.get("/api/v1/users/me/").status_code, 401)

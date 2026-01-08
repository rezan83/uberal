from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.reverse import reverse
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import AccessToken

PASSWORD = "SomepaSsword1234&)"


def get_base_user_data():
    return {
        "username": "user@example.com",
        "first_name": "Test",
        "last_name": "User",
        "password": PASSWORD,
        "password2": PASSWORD,
    }


def create_user(**overrides):
    data = get_base_user_data()
    data.update(overrides)
    data.pop("password2", None)
    return get_user_model().objects.create_user(**data)


class UserRegistrationTest(APITestCase):
    def test_user_can_sign_up(self):
        response = self.client.post(reverse("sign_up"), get_base_user_data())
        user = get_user_model().objects.last()
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(user.username, response.data["username"])
        self.assertEqual(user.first_name, response.data["first_name"])
        self.assertEqual(user.last_name, response.data["last_name"])
        self.assertTrue(user.check_password(PASSWORD))
        self.assertTrue(user.is_active)
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        # self.assertEqual(user.email, response.data['username'])

    def test_user_can_log_in(self):  # new
        user = create_user()
        response = self.client.post(
            reverse("log_in"), {"username": user.username, "password": PASSWORD}
        )

        # 1. Assert Status and structure
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)
        self.assertIn("refresh", response.data)

        # 2. Assert the token actually works (The best way to "test" a token)
        access_token = response.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {access_token}")

        # Try to access a protected profile view
        # profile_response = self.client.get(reverse("user-profile"))
        # self.assertEqual(profile_response.status_code, status.HTTP_200_OK)
        # self.assertEqual(profile_response.data["username"], user.username)
        token_str = response.data["access"]
        token = AccessToken(token_str)
        self.assertEqual(int(token["id"]), user.id)

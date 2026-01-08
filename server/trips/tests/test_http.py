# from django.contrib.auth import get_user_model
# from rest_framework import status
# from rest_framework.reverse import reverse
# from rest_framework.test import APITestCase

# PASSWORD = "SomepaSsword1234&)"
# user_data = {
#     "username": "user@example.com",
#     "first_name": "Test",
#     "last_name": "User",
#     "password": PASSWORD,
#     "password2": PASSWORD,
# }

# class UserRegistrationTest(APITestCase):
#     def test_user_registration(self):
#         response = self.client.post(reverse('sign_up'), user_data)
#         user = get_user_model().objects.last()
#         self.assertEqual(response.status_code, status.HTTP_201_CREATED)
#         self.assertEqual(user.username, response.data['username'])
#         self.assertEqual(user.first_name, response.data['first_name'])
#         self.assertEqual(user.last_name, response.data['last_name'])
#         self.assertTrue(user.check_password(PASSWORD))
#         self.assertTrue(user.is_active)
#         self.assertFalse(user.is_staff)
#         self.assertFalse(user.is_superuser)
#         # self.assertEqual(user.email, response.data['username'])

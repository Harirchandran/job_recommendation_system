from django.test import TestCase
from django.contrib.auth import get_user_model

class CustomUserTests(TestCase):
    def test_create_candidate_user(self):
        """
        Ensure we can create a candidate user with the correct user type.
        """
        User = get_user_model()
        user = User.objects.create_user(
            username='testcandidate',
            password='testpassword',
            utype='candidate'
        )
        self.assertEqual(user.utype, 'candidate')
        self.assertTrue(user.check_password('testpassword'))
        self.assertFalse(user.is_superuser)

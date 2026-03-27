from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from subscriptions.models import Subscription


class SubscriptionTestCase(TestCase):
    def setUp(self):
        """Setup test user for all cases."""
        self.user = User.objects.create_user(username="testuser", password="password123")

    def test_premium_access_with_subscription(self):
        """Test premium content access with a valid subscription (should succeed)."""
        self.client.login(username="testuser", password="password123")
        Subscription.objects.create(user=self.user, is_active=True)

        response = self.client.get(reverse("premium_content"))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Welcome to premium content!"})
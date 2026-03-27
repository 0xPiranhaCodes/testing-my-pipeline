from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse
from subscriptions.models import Subscription
from subscriptions.views import premium_content


class SubscriptionTestCase(TestCase):
    def setUp(self):
        """Setup test user for all cases."""
        self.user = User.objects.create_user(username="testuser", password="password123")

    def test_premium_access_without_login(self):
        """Test premium content without logging in."""
        wrapped_function = premium_content.__wrapped__.__wrapped__
        if wrapped_function == premium_content:
            self.fail("Test should fail before implementing subscription_required. The wrapper is unchanged.")
        response = self.client.get(reverse("premium_content"))
        self.assertEqual(response.status_code, 302, "Test should pass after implementing subscription_required")

    def test_premium_access_without_subscription(self):
        """Test premium content access without a subscription (should fail)."""
        self.client.login(username="testuser", password="password123")
        response = self.client.get(reverse("premium_content"))
        self.assertEqual(response.status_code, 403)

    def test_premium_access_with_subscription(self):
        """Test premium content access with a valid subscription (should succeed)."""
        self.client.login(username="testuser", password="password123")
        Subscription.objects.create(user=self.user, is_active=True)

        response = self.client.get(reverse("premium_content"))
        self.assertEqual(response.status_code, 200)
        self.assertJSONEqual(response.content, {"message": "Welcome to premium content!"})

    def test_expired_subscription(self):
        """Test premium content access with an expired subscription (should fail)."""
        self.client.login(username="testuser", password="password123")
        Subscription.objects.create(user=self.user, is_active=False)

        response = self.client.get(reverse("premium_content"))
        self.assertEqual(response.status_code, 403)

if __name__ == "__main__":
    TestCase.main()

from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from functools import wraps

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')


def subscription_required(view_func):
    """
    Complete this function to:
    - Implement a decorator that checks if the user has an active subscription.
    - If the user is not authenticated, return a `401 Unauthorized` response.
    - If the user does not have an active subscription, return a `403 Forbidden` response.

    Expected Behavior:
    - If the user is **authenticated** and has an **active subscription**, proceed with the original view function.
    - If the user is **not logged in**, return:
        ```json
        {"error": "User must be logged in"}
        ```
    - If the user does not have an **active subscription**, return:
        ```json
        {"error": "Subscription required"}
        ```
    """
    pass


@login_required  # Ensures only authenticated users can access
@subscription_required  # Ensures user has an active subscription
def premium_content(request):
    """
    Complete this function to:
    - Return a JSON response with a success message if the user has a valid subscription.

    Expected Response:
    ```json
    {"message": "Welcome to premium content!"}
    ```
    """
    pass


def free_content(request):
    """
    Complete this function to:
    - Return a JSON response with a message for public content.

    Expected Response:
    ```json
    {"message": "Welcome to free content!"}
    ```
    """
    pass

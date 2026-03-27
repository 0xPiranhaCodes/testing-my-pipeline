from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from functools import wraps

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')

def subscription_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"error": "User must be logged in"}, status=401)

        if not hasattr(request.user, 'subscription') or not request.user.subscription.is_active:
            return JsonResponse({"error": "Subscription required"}, status=403)

        return view_func(request, *args, **kwargs)

    return wrapper

@login_required  # Ensures only authenticated users can access
@subscription_required  # Ensures user has an active subscription
def premium_content(request):
    return JsonResponse({"message": "Welcome to premium content!"})

def free_content(request):
    return JsonResponse({"message": "Welcome to free content!"})

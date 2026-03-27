from django.urls import path
from .views import premium_content, free_content, index

urlpatterns = [
    path('', index, name='index'),
    path("premium/", premium_content, name="premium_content"),
    path("free/", free_content, name="free_content"),
]


from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import TaskViewSet

# Create a router and register viewsets with it.
router = DefaultRouter()
router.register(r"tasks", TaskViewSet, basename="task")

# The API URLs are determined automatically by the router.
urlpatterns = [
    path("", include(router.urls)),
]

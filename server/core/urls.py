from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .views import (
    HabitLogViewSet,
    HabitViewSet,
    TaskViewSet,
    TimeLogViewSet,
    dashboard_stats,
)

# Create a router and register viewsets with it.
router = DefaultRouter()
router.register(r"tasks", TaskViewSet, basename="task")
router.register(r"habits", HabitViewSet, basename="habit")
router.register(r"habit-logs", HabitLogViewSet, basename="habitlog")
router.register(r"time-logs", TimeLogViewSet, basename="timelog")

# The API URLs are determined automatically by the router.
urlpatterns = [
    path("", include(router.urls)),
    path("dashboard-stats/", dashboard_stats, name="dashboard-stats"),
]

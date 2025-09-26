from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .modules.habits.views import HabitLogViewSet, HabitViewSet, get_habit_choices
from .modules.tasks.views import TaskViewSet
from .modules.timelogs.views import TimeLogViewSet
from .views import calendar_events, dashboard_stats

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
    path("habit-choices/", get_habit_choices, name="habit-choices"),
    path("calendar-events/", calendar_events, name="calendar-events"),
]

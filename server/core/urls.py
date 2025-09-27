from django.urls import include, path
from rest_framework.routers import DefaultRouter

from .modules.habits.views import HabitLogViewSet, HabitViewSet, get_habit_choices
from .modules.notifications.views import NotificationViewSet
from .modules.tasks.views import TaskViewSet
from .modules.timelogs.views import TimeLogViewSet
from .modules.users.views import DeleteAccountView, UserProfileView
from .views import (
    ExportUserDataView,
    analytics_charts,
    analytics_stats,
    calendar_events,
    dashboard_stats,
    habit_heatmap_data,
)

# Create a router and register viewsets with it.
router = DefaultRouter()
router.register(r"tasks", TaskViewSet, basename="task")
router.register(r"habits", HabitViewSet, basename="habit")
router.register(r"habit-logs", HabitLogViewSet, basename="habitlog")
router.register(r"time-logs", TimeLogViewSet, basename="timelog")
router.register(r"notifications", NotificationViewSet, basename="notification")

# The API URLs are determined automatically by the router.
urlpatterns = [
    path("", include(router.urls)),
    path("user-profile/", UserProfileView.as_view(), name="user-profile"),
    path("delete-account/", DeleteAccountView.as_view(), name="delete-account"),
    path("export-data/", ExportUserDataView.as_view(), name="export-data"),
    path("dashboard-stats/", dashboard_stats, name="dashboard-stats"),
    path("analytics-stats/", analytics_stats, name="analytics-stats"),
    path("analytics-charts/", analytics_charts, name="analytics-charts"),
    path("habit-heatmap/", habit_heatmap_data, name="habit-heatmap"),
    path("habit-choices/", get_habit_choices, name="habit-choices"),
    path("calendar-events/", calendar_events, name="calendar-events"),
]

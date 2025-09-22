from django.utils import timezone
from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Habit, HabitLog, Task, TimeLog
from .serializers import (
    HabitLogSerializer,
    HabitSerializer,
    TaskSerializer,
    TimeLogSerializer,
)

# Create your views here.


class TaskViewSet(viewsets.ModelViewSet):
    """
    A viewset that provides default `create()`, `retrieve()`, `update()`,
    `partial_update()`, `destroy()` and `list()` actions.
    """

    queryset = Task.objects.all()
    serializer_class = TaskSerializer


class HabitViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit instances.
    """

    queryset = Habit.objects.all()
    serializer_class = HabitSerializer


class HabitLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit logs.
    """

    queryset = HabitLog.objects.all()
    serializer_class = HabitLogSerializer


class TimeLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing time logs for tasks.
    """

    queryset = TimeLog.objects.all()
    serializer_class = TimeLogSerializer


@api_view(["GET"])
def dashboard_stats(request):
    """
    An API view to return key statistics for the dashboard.
    """
    today = timezone.now().date()

    # Calculate stats for Tasks
    total_tasks = Task.objects.count()
    completed_tasks_today = Task.objects.filter(
        completed=True, updated_at__date=today
    ).count()

    completion_rate = 0
    if total_tasks > 0:
        completion_rate = round(
            (Task.objects.filter(completed=True).count() / total_tasks) * 100
        )

    habits_done_today = 0
    total_habits = 5
    day_streak = 7

    data = {
        "tasks_today": {
            "value": completed_tasks_today,
            "trend": "↑ 20%",
            "trend_direction": "up",
        },
        "completion_rate": {
            "value": f"{completion_rate}%",
            "trend": "↑ 5%",
            "trend_direction": "up",
        },
        "day_streak": {
            "value": day_streak,
            "trend": "🔥 Keep it up!",
            "trend_direction": "up",
        },
        "habits_done": {
            "value": f"{habits_done_today}/{total_habits}",
            "trend": "Almost there!",
            "trend_direction": "up",
        },
    }

    return Response(data)

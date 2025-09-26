from datetime import datetime, timedelta

from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .modules.habits.models import Habit, HabitLog

# Import models from their new locations
from .modules.tasks.models import Task


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def calendar_events(request):
    """
    An API view to return tasks and habit logs for a given month and year.
    Accepts 'month' and 'year' as query parameters.
    """
    try:
        year = int(request.query_params.get("year", timezone.now().year))
        month = int(request.query_params.get("month", timezone.now().month))
    except (ValueError, TypeError):
        return Response({"error": "Invalid year or month format"}, status=400)

    start_date = datetime(year, month, 1)
    if month == 12:
        end_date = datetime(year + 1, 1, 1)
    else:
        end_date = datetime(year, month + 1, 1)

    user = request.user
    tasks = Task.objects.filter(user=user, due_date__range=(start_date, end_date))
    habit_logs = HabitLog.objects.filter(
        habit__user=user, completion_date__range=(start_date.date(), end_date.date())
    )

    events = []
    for task in tasks:
        if task.due_date:
            events.append(
                {
                    "id": f"task-{task.id}",
                    "title": task.title,
                    "date": task.due_date.strftime("%Y-%m-%d"),
                    "type": "task",
                    "completed": task.completed,
                }
            )
    for log in habit_logs:
        events.append(
            {
                "id": f"habit-{log.id}",
                "title": log.habit.title,
                "date": log.completion_date.strftime("%Y-%m-%d"),
                "type": "habit",
            }
        )
    return Response(events)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """
    An API view to return key statistics for the dashboard, now with dynamic calculations.
    """
    user = request.user
    today = timezone.now().date()

    # --- Task Statistics ---
    tasks_today = Task.objects.filter(user=user, due_date__date=today).count()

    total_tasks = Task.objects.filter(user=user).count()
    total_completed_tasks = Task.objects.filter(user=user, completed=True).count()
    completion_rate = 0
    if total_tasks > 0:
        completion_rate = round((total_completed_tasks / total_tasks) * 100)

    # --- Habit Statistics ---
    total_habits = Habit.objects.filter(user=user).count()
    habits_done_today = HabitLog.objects.filter(
        habit__user=user, completion_date=today
    ).count()

    # --- Streak Calculation ---
    day_streak = 0
    completion_dates = set(
        HabitLog.objects.filter(habit__user=user)
        .order_by("-completion_date")
        .values_list("completion_date", flat=True)
        .distinct()
    )
    if today in completion_dates:
        day_streak = 1
        current_day = today - timedelta(days=1)
        while current_day in completion_dates:
            day_streak += 1
            current_day -= timedelta(days=1)

    # --- Conditional Streak Message ---
    if day_streak > 0:
        streak_trend_message = "🔥 Keep it up!"
        streak_trend_direction = "up"
    else:
        streak_trend_message = "Start a new streak!"
        streak_trend_direction = "neutral"

    # --- Assemble Response Data ---
    data = {
        "tasks_today": {
            "value": tasks_today,
            "trend": "Due today",
            "trend_direction": "neutral",
        },
        "completion_rate": {
            "value": f"{completion_rate}%",
            "trend": "Lifetime",
            "trend_direction": "neutral",
        },
        "day_streak": {
            "value": day_streak,
            "trend": streak_trend_message,
            "trend_direction": streak_trend_direction,
        },
        "habits_done": {
            "value": f"{habits_done_today}/{total_habits}",
            "trend": "Completed today",
            "trend_direction": "neutral",
        },
    }

    return Response(data)

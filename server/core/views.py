from datetime import datetime, timedelta

from django.db.models import Count, Sum
from django.db.models.functions import Coalesce, TruncDate
from django.http import JsonResponse
from django.utils import timezone
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .modules.habits.models import Habit, HabitLog
from .modules.habits.serializers import HabitSerializer
from .modules.tasks.models import Task
from .modules.tasks.serializers import TaskSerializer
from .modules.timelogs.models import TimeLog


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def habit_heatmap_data(request):
    """
    Provides data structured for a calendar-style heatmap of habit completions.
    """
    user = request.user
    # Efficiently fetch habits and their related completion dates
    habits_with_logs = Habit.objects.filter(user=user).prefetch_related("logs")

    heatmap_data = []
    for habit in habits_with_logs:
        completion_dates = [
            log.completion_date.strftime("%Y-%m-%d")
            for log in habit.logs.all()  # type: ignore
        ]
        heatmap_data.append(
            {
                "habit_id": habit.id,
                "title": habit.title,
                "completion_dates": completion_dates,
            }
        )

    return Response(heatmap_data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def analytics_charts(request):
    """
    Provides structured data specifically for the charts on the Analytics page.
    """
    user = request.user
    thirty_days_ago = timezone.now().date() - timedelta(days=29)

    # 1. Data for Task Completion Trend (Line Chart)
    # Get all completed tasks grouped by day for the last 30 days
    completed_tasks_by_day = (
        Task.objects.filter(
            user=user, completed=True, updated_at__date__gte=thirty_days_ago
        )
        .annotate(date=TruncDate("updated_at"))
        .values("date")
        .annotate(count=Count("id"))
        .order_by("date")
    )

    # Create a dictionary for quick lookups
    completion_dict = {item["date"]: item["count"] for item in completed_tasks_by_day}

    # Generate labels (last 30 days) and corresponding data
    line_chart_labels = []
    line_chart_data = []
    for i in range(30):
        day = thirty_days_ago + timedelta(days=i)
        line_chart_labels.append(day.strftime("%b %d"))
        line_chart_data.append(completion_dict.get(day, 0))

    # 2. Data for Category Distribution (Pie Chart)
    category_data = (
        Task.objects.filter(user=user)
        .values("category")
        .annotate(count=Count("category"))
        .order_by("-count")
    )

    # Convert category codes to full names for the chart
    category_map = dict(Task.CATEGORY_CHOICES)
    pie_chart_labels = [
        category_map.get(item["category"], "Unknown") for item in category_data
    ]
    pie_chart_data = [item["count"] for item in category_data]

    # 3. Data for Habit Performance (Bar Chart) - NOTE: This will be replaced on the frontend
    habits = (
        Habit.objects.filter(user=user)
        .annotate(log_count=Count("logs"))
        .order_by("-log_count")
    )
    bar_chart_labels = [habit.title for habit in habits]
    bar_chart_data = [habit.log_count for habit in habits]  # type: ignore

    data = {
        "task_completion_trend": {"labels": line_chart_labels, "data": line_chart_data},
        "category_distribution": {"labels": pie_chart_labels, "data": pie_chart_data},
        "habit_performance": {"labels": bar_chart_labels, "data": bar_chart_data},
    }

    return Response(data)


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def analytics_stats(request):
    """
    An API view to return key statistics for the Analytics page.
    Calculations are based on the last 30 days of activity.
    """
    user = request.user
    thirty_days_ago = timezone.now() - timedelta(days=30)

    # 1. Tasks Completed (last 30 days)
    tasks_completed = Task.objects.filter(
        user=user, completed=True, updated_at__gte=thirty_days_ago
    ).count()

    # 2. Success Rate (last 30 days)
    total_tasks_period = Task.objects.filter(
        user=user, created_at__gte=thirty_days_ago
    ).count()
    completed_tasks_period = Task.objects.filter(
        user=user, completed=True, created_at__gte=thirty_days_ago
    ).count()
    success_rate = 0
    if total_tasks_period > 0:
        success_rate = round((completed_tasks_period / total_tasks_period) * 100)

    # 3. Best Streak (all time)
    all_logs = (
        HabitLog.objects.filter(habit__user=user)
        .order_by("completion_date")
        .values_list("completion_date", flat=True)
        .distinct()
    )

    best_streak = 0
    current_streak = 0
    if all_logs:
        current_streak = 1
        best_streak = 1
        # Iterate through the logs to find the longest consecutive sequence
        for i in range(1, len(all_logs)):
            # Check if the current date is exactly one day after the previous one
            if (all_logs[i] - all_logs[i - 1]).days == 1:
                current_streak += 1
            else:
                # If the streak is broken, reset the current streak
                current_streak = 1
            # Update the best streak if the current one is greater
            if current_streak > best_streak:
                best_streak = current_streak

    # 4. Daily Average (productive time, last 30 days)
    total_duration_seconds = (
        TimeLog.objects.filter(user=user, start_time__gte=thirty_days_ago)
        .aggregate(total=Coalesce(Sum("duration"), timedelta(0)))
        .get("total", timedelta(0))
        .total_seconds()
    )
    # To get a daily average, we divide by 30 days.
    avg_seconds_per_day = total_duration_seconds / 30
    avg_hours = avg_seconds_per_day / 3600
    daily_avg_formatted = f"{avg_hours:.1f}h"  # Format to one decimal place

    data = {
        "tasks_completed": {
            "value": tasks_completed,
            "trend": "Last 30 days",
            "trend_direction": "neutral",
        },
        "success_rate": {
            "value": f"{success_rate}%",
            "trend": "Last 30 days",
            "trend_direction": "neutral",
        },
        "best_streak": {
            "value": best_streak,
            "trend": "All-time record",
            "trend_direction": "up",
        },
        "daily_average": {
            "value": daily_avg_formatted,
            "trend": "Productive time",
            "trend_direction": "neutral",
        },
    }
    return Response(data)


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


class ExportUserDataView(APIView):
    """
    A view to export all of a user's tasks and habits as a JSON file.
    """

    permission_classes = [IsAuthenticated]

    def get(self, request, *args, **kwargs):
        user = request.user

        # Fetch and serialize tasks
        tasks = Task.objects.filter(user=user)
        task_serializer = TaskSerializer(tasks, many=True)

        # Fetch and serialize habits (including their logs)
        habits = Habit.objects.filter(user=user)
        habit_serializer = HabitSerializer(habits, many=True)

        # Combine the data
        export_data = {
            "tasks": task_serializer.data,
            "habits": habit_serializer.data,
        }

        # Create a JSON response and set the Content-Disposition header
        # to trigger a file download in the browser.
        response = JsonResponse(export_data)
        response["Content-Disposition"] = 'attachment; filename="taskhabit_data.json"'

        return response

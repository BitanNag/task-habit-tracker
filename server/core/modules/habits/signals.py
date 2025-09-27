from datetime import timedelta

from django.db.models.signals import post_save
from django.dispatch import receiver

from core.modules.notifications.models import Notification

from .models import HabitLog


@receiver(post_save, sender=HabitLog)
def create_milestone_notification(sender, instance, created, **kwargs):
    """
    A signal that creates a notification when a user reaches a habit streak milestone.
    """
    # Only run this logic when a new HabitLog is created
    if not created:
        return

    habit = instance.habit
    user = habit.user

    # Check if the user has notifications enabled
    if not hasattr(user, "profile") or not user.profile.receives_notifications:
        return

    # --- Calculate the current streak for this specific habit ---
    # Fetch all completion dates for this habit, ordered chronologically
    all_logs = (
        HabitLog.objects.filter(habit=habit)
        .order_by("completion_date")
        .values_list("completion_date", flat=True)
    )

    if not all_logs:
        return

    current_streak = 0
    # Start checking from today (the date of the log just created)
    expected_date = instance.completion_date

    # Iterate backwards through the sorted completion dates
    for log_date in reversed(all_logs):
        if log_date == expected_date:
            current_streak += 1
            # The next expected date is the day before the current one
            expected_date -= timedelta(days=1)
        else:
            # As soon a gap is found, the streak is broken, so stop counting
            break

    # Define the milestones we want to celebrate
    MILESTONES = [3, 7, 14, 30, 60, 100]

    # Check if the current streak is one of the defined milestones
    if current_streak in MILESTONES:
        message = f"🎉 Congratulations! You've reached a {current_streak}-day streak for '{habit.title}'. Keep up the great work!"
        Notification.objects.create(
            user=user,
            message=message,
            notification_type=Notification.NotificationType.HABIT_MILESTONE,
        )

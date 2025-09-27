from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Notification(models.Model):
    """
    Represents a notification for a user.
    """

    id = models.BigAutoField(primary_key=True, auto_created=True)

    class NotificationType(models.TextChoices):
        TASK_REMINDER = "TASK_REMINDER", "Task Reminder"
        HABIT_MILESTONE = "HABIT_MILESTONE", "Habit Milestone"
        WEEKLY_SUMMARY = "WEEKLY_SUMMARY", "Weekly Summary"
        INFO = "INFO", "Informational"

    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="notifications"
    )
    message = models.TextField()
    notification_type = models.CharField(
        max_length=20,
        choices=NotificationType.choices,
        default=NotificationType.INFO,
    )
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"Notification for {self.user.username}: {self.message[:30]}"

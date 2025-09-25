from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

User = get_user_model()


class Habit(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="habits")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class HabitLog(models.Model):
    # Used a string 'Habit' instead of the class to prevent circular import issues
    habit = models.ForeignKey("Habit", on_delete=models.CASCADE, related_name="logs")
    completion_date = models.DateField(default=timezone.now)

    class Meta:
        unique_together = ("habit", "completion_date")

    def __str__(self):
        return f"{self.habit.title} - {self.completion_date}"

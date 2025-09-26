from django.contrib.auth import get_user_model
from django.db import models
from django.utils import timezone

User = get_user_model()


class Habit(models.Model):
    id = models.BigAutoField(primary_key=True, auto_created=True)

    # Define choices
    class IconChoices(models.TextChoices):
        TARGET = "TARGET", "🎯 Target"
        RUN = "RUN", "🏃 Run"
        READ = "READ", "📖 Read"
        MEDITATE = "MEDITATE", "🧘 Meditate"
        WATER = "WATER", "💧 Water"
        JOURNAL = "JOURNAL", "✏️ Journal"
        STRENGTH = "STRENGTH", "💪 Strength"
        ART = "ART", "🎨 Art"
        CODE = "CODE", "💻 Code"

    class FrequencyChoices(models.TextChoices):
        DAILY = "DAILY", "Daily"
        WEEKDAYS = "WEEKDAYS", "Weekdays"
        WEEKENDS = "WEEKENDS", "Weekends"

    class GoalUnitChoices(models.TextChoices):
        MINUTES = "MINUTES", "minutes"
        TIMES = "TIMES", "times"
        PAGES = "PAGES", "pages"
        GLASSES = "GLASSES", "glasses"

    class CategoryChoices(models.TextChoices):
        HEALTH = "HEALTH", "Health & Fitness"
        LEARNING = "LEARNING", "Learning"
        PRODUCTIVITY = "PRODUCTIVITY", "Productivity"
        MINDFULNESS = "MINDFULNESS", "Mindfulness"
        OTHER = "OTHER", "Other"

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="habits")
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    # Add the new icon field
    icon = models.CharField(
        max_length=20,
        choices=IconChoices.choices,
        default=IconChoices.TARGET,
    )
    frequency = models.CharField(
        max_length=20,
        choices=FrequencyChoices.choices,
        default=FrequencyChoices.DAILY,
    )
    target_time = models.TimeField(null=True, blank=True)
    goal_target = models.PositiveIntegerField(null=True, blank=True)
    goal_unit = models.CharField(
        max_length=20,
        choices=GoalUnitChoices.choices,
        null=True,
        blank=True,
    )
    category = models.CharField(
        max_length=20,
        choices=CategoryChoices.choices,
        default=CategoryChoices.OTHER,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class HabitLog(models.Model):
    id = models.BigAutoField(primary_key=True, auto_created=True)
    # Used a string 'Habit' instead of the class to prevent circular import issues
    habit = models.ForeignKey("Habit", on_delete=models.CASCADE, related_name="logs")
    completion_date = models.DateField(default=timezone.now)

    class Meta:
        unique_together = ("habit", "completion_date")

    def __str__(self):
        return f"{self.habit.title} - {self.completion_date}"

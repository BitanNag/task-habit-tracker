from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Task(models.Model):
    id = models.BigAutoField(primary_key=True, auto_created=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="tasks")

    PRIORITY_CHOICES = [
        ("L", "Low"),
        ("M", "Medium"),
        ("H", "High"),
    ]
    CATEGORY_CHOICES = [
        ("WK", "Work"),
        ("PS", "Personal"),
        ("HL", "Health"),
        ("LR", "Learning"),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    completed = models.BooleanField(default=False)
    due_date = models.DateTimeField(null=True, blank=True)
    priority = models.CharField(max_length=1, choices=PRIORITY_CHOICES, default="M")
    category = models.CharField(max_length=2, choices=CATEGORY_CHOICES, default="PS")

    tags = models.CharField(max_length=255, blank=True, null=True)
    set_reminder = models.BooleanField(default=False)
    is_recurring = models.BooleanField(default=False)

    reminder_sent = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

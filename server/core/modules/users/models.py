from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    receives_notifications = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

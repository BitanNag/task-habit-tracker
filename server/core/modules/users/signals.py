from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import UserProfile


@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    """
    A signal that creates a UserProfile automatically
    whenever a new User instance is created.
    """
    if created:
        UserProfile.objects.create(user=instance)

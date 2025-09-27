from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from core.modules.notifications.models import Notification
from core.modules.tasks.models import Task


class Command(BaseCommand):
    help = "Scans for tasks due soon and creates notifications for users."

    def handle(self, *args, **options):
        # Define the time window for reminders (e.g., tasks due in the next 24 hours)
        now = timezone.now()
        reminder_window = now + timedelta(hours=24)

        # Find tasks that meet the criteria for a reminder
        tasks_to_remind = Task.objects.filter(
            due_date__lte=reminder_window,  # Due within the next 24 hours
            due_date__gte=now,  # Due date has not passed yet
            completed=False,  # Task is not completed
            reminder_sent=False,  # Reminder has not been sent yet
            user__profile__receives_notifications=True,  # User has notifications enabled
        ).select_related(
            "user", "user__profile"
        )  # Optimize query to fetch related user and profile

        if not tasks_to_remind:
            self.stdout.write(self.style.SUCCESS("No tasks found needing reminders."))
            return

        notifications_to_create = []
        for task in tasks_to_remind:
            message = f"Reminder: Your task '{task.title}' is due soon."
            notifications_to_create.append(
                Notification(
                    user=task.user,
                    message=message,
                    notification_type=Notification.NotificationType.TASK_REMINDER,
                )
            )

        # Create all notifications in a single, efficient database query
        Notification.objects.bulk_create(notifications_to_create)

        # Mark tasks as having had their reminder sent
        tasks_to_remind.update(reminder_sent=True)

        self.stdout.write(
            self.style.SUCCESS(
                f"Successfully created {len(notifications_to_create)} task reminders."
            )
        )

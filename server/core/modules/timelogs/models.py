from django.db import models
from django.utils import timezone


class TimeLog(models.Model):
    # Used a string 'tasks.Task' to reference the model in another module
    task = models.ForeignKey(
        "core.Task", on_delete=models.CASCADE, related_name="timelogs"
    )
    start_time = models.DateTimeField(default=timezone.now)
    end_time = models.DateTimeField(null=True, blank=True)
    duration = models.DurationField(null=True, blank=True)

    def __str__(self):
        return f"Log for {self.task.title}"

    def save(self, *args, **kwargs):
        # Automatically calculate the duration if end_time is set
        if self.end_time and self.start_time:
            self.duration = self.end_time - self.start_time
        super().save(*args, **kwargs)

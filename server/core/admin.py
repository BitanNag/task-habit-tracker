from django.contrib import admin

# Import all the models we want to see in the admin panel
from .modules.habits.models import Habit, HabitLog
from .modules.notifications.models import Notification
from .modules.tasks.models import Task
from .modules.timelogs.models import TimeLog
from .modules.users.models import UserProfile

# Register your models here.
# This tells Django to make these models manageable in the admin interface.

# A simple registration will do for now.
admin.site.register(Task)
admin.site.register(Habit)
admin.site.register(HabitLog)
admin.site.register(TimeLog)
admin.site.register(Notification)
admin.site.register(UserProfile)

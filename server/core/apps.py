from django.apps import AppConfig


class CoreConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core"

    # Add this method to import signals when the app is ready
    def ready(self):
        import core.modules.habits.signals  # noqa

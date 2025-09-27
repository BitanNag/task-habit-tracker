from django.apps import AppConfig


class UsersConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "core.modules.users"

    def ready(self):
        import core.modules.users.signals  # noqa

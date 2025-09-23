from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    priority_display = serializers.CharField(
        source="get_priority_display", read_only=True
    )
    category_display = serializers.CharField(
        source="get_category_display", read_only=True
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "completed",
            "due_date",
            "priority",
            "priority_display",
            "category",
            "category_display",
            "tags",
            "set_reminder",
            "is_recurring",
            "created_at",
            "updated_at",
        ]
        # Made the raw choice fields write-only, so API consumers only see the display version
        extra_kwargs = {
            "priority": {"write_only": True},
            "category": {"write_only": True},
        }

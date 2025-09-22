from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    priority = serializers.CharField(source="get_priority_display")
    category = serializers.CharField(source="get_category_display")

    class Meta:
        model = Task
        fields = [
            "id",
            "title",
            "description",
            "completed",
            "due_date",
            "priority",
            "category",
            "created_at",
            "updated_at",
        ]

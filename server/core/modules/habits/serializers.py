from rest_framework import serializers

from .models import Habit, HabitLog


class HabitLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = HabitLog
        fields = ["id", "completion_date"]


class HabitSerializer(serializers.ModelSerializer):
    # This nests the log data within the habit data
    logs = HabitLogSerializer(many=True, read_only=True)

    class Meta:
        model = Habit
        fields = ["id", "title", "description", "created_at", "logs"]

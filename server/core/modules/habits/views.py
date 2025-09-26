from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Habit, HabitLog
from .serializers import HabitLogSerializer, HabitSerializer


@api_view(["GET"])
def get_habit_choices(request):  # Renamed function
    """
    An endpoint to provide all available habit-related choices to the frontend.
    This makes the backend the single source of truth.
    """

    # Helper to convert a TextChoices class to a simple dictionary
    def choices_to_dict(choices_class):
        return {code: label for code, label in choices_class.choices}

    choices = {
        # Parse emoji from the icon's display name
        "icons": {
            code: label.split(" ")[0] for code, label in Habit.IconChoices.choices
        },
        "frequencies": choices_to_dict(Habit.FrequencyChoices),
        "units": choices_to_dict(Habit.GoalUnitChoices),
        "categories": choices_to_dict(Habit.CategoryChoices),
    }
    return Response(choices)


class HabitViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit instances.
    """

    serializer_class = HabitSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        This view should return a list of all the habits
        for the currently authenticated user.
        """
        user = self.request.user
        return Habit.objects.filter(user=user)

    def perform_create(self, serializer):
        """
        Associate the habit with the logged-in user before saving.
        """
        serializer.save(user=self.request.user)


class HabitLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit logs.
    """

    queryset = HabitLog.objects.all()
    serializer_class = HabitLogSerializer
    permission_classes = [IsAuthenticated]

    # Need to refine the queryset for HabitLog in a future step to ensure
    # users can only log for habits they own.

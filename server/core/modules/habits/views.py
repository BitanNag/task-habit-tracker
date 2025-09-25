from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Habit, HabitLog
from .serializers import HabitLogSerializer, HabitSerializer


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

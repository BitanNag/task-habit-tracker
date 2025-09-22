from rest_framework import viewsets

from .models import Habit, HabitLog
from .serializers import HabitLogSerializer, HabitSerializer


class HabitViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit instances.
    """

    queryset = Habit.objects.all()
    serializer_class = HabitSerializer


class HabitLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing habit logs.
    """

    queryset = HabitLog.objects.all()
    serializer_class = HabitLogSerializer

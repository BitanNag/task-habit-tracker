from rest_framework import viewsets

from .models import TimeLog
from .serializers import TimeLogSerializer


class TimeLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing time logs for tasks.
    """

    queryset = TimeLog.objects.all()
    serializer_class = TimeLogSerializer

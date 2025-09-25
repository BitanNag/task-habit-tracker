from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import TimeLog
from .serializers import TimeLogSerializer


class TimeLogViewSet(viewsets.ModelViewSet):
    """
    A viewset for viewing and editing time logs for tasks.
    """

    serializer_class = TimeLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        """
        This view should return a list of all the time logs
        for the currently authenticated user.
        """
        user = self.request.user
        return TimeLog.objects.filter(user=user)

    def perform_create(self, serializer):
        """
        Associate the time log with the logged-in user before saving.
        """
        serializer.save(user=self.request.user)

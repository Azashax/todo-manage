from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Task
from .permissions import IsTaskOwner
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated, IsTaskOwner]

    def get_queryset(self):
        return Task.objects.filter(
            owner=self.request.user,
            is_deleted=False,
        ).order_by("-created_at")

    def perform_destroy(self, instance):
        instance.soft_delete()
from django.utils import timezone
from rest_framework import serializers

from .models import Task, TaskStatus


class TaskSerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Task
        fields = (
            "id",
            "owner",
            "title",
            "description",
            "status",
            "priority",
            "deadline",
            "is_completed",
            "completed_at",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "completed_at",
            "created_at",
            "updated_at",
        )

    def validate(self, attrs):
        status_value = attrs.get("status")
        is_completed = attrs.get("is_completed")

        if status_value == TaskStatus.DONE:
            attrs["is_completed"] = True

        if is_completed is True and "status" not in attrs:
            attrs["status"] = TaskStatus.DONE

        return attrs

    def create(self, validated_data):
        if validated_data.get("is_completed"):
            validated_data["completed_at"] = timezone.now()
        return super().create(validated_data)

    def update(self, instance, validated_data):
        status_value = validated_data.get("status", instance.status)
        is_completed = validated_data.get("is_completed", instance.is_completed)

        if status_value == TaskStatus.DONE or is_completed:
            validated_data["is_completed"] = True
            if not instance.completed_at:
                validated_data["completed_at"] = timezone.now()
        else:
            validated_data["is_completed"] = False
            validated_data["completed_at"] = None

        return super().update(instance, validated_data)
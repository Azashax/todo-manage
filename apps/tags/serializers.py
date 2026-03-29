from rest_framework import serializers

from .models import Tag


class TagSerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Tag
        fields = (
            "id",
            "owner",
            "name",
            "color",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_name(self, value):
        request = self.context["request"]
        qs = Tag.objects.filter(
            owner=request.user,
            name=value,
            is_deleted=False,
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError("У вас уже есть тег с таким названием.")

        return value
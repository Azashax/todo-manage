from rest_framework import serializers

from .models import Category


class CategorySerializer(serializers.ModelSerializer):
    owner = serializers.HiddenField(default=serializers.CurrentUserDefault())

    class Meta:
        model = Category
        fields = (
            "id",
            "owner",
            "name",
            "color",
            "icon",
            "created_at",
            "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate_name(self, value):
        request = self.context["request"]
        qs = Category.objects.filter(
            owner=request.user,
            name=value,
            is_deleted=False,
        )

        if self.instance:
            qs = qs.exclude(pk=self.instance.pk)

        if qs.exists():
            raise serializers.ValidationError("У вас уже есть категория с таким названием.")

        return value
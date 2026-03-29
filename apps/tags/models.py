from django.conf import settings
from django.db import models

from apps.common.models import TimeStampedModel, SoftDeleteModel


class TagType(models.TextChoices):
    TASK = "task"
    EXPENSE = "expense"


class Tag(TimeStampedModel, SoftDeleteModel):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tags",
    )
    name = models.CharField(max_length=80)
    color = models.CharField(max_length=20, blank=True)
    type = models.CharField(
        max_length=20,
        choices=TagType.choices,
        default=TagType.TASK
    )
    class Meta:
        db_table = "tags"
        ordering = ("name",)
        constraints = [
            models.UniqueConstraint(
                fields=("owner", "name"),
                condition=models.Q(is_deleted=False),
                name="uniq_active_tag_per_owner",
            )
        ]
        indexes = [
            models.Index(fields=("owner", "name")),
        ]

    def __str__(self):
        return f"{self.owner_id} - {self.name}"
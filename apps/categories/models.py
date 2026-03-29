from django.conf import settings
from django.db import models
from apps.common.models import TimeStampedModel, SoftDeleteModel


class CategoryType(models.TextChoices):
    TASK = "task"
    EXPENSE = "expense"


class Category(TimeStampedModel, SoftDeleteModel):
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="categories",
    )
    name = models.CharField(max_length=120)
    color = models.CharField(max_length=20, blank=True)
    icon = models.CharField(max_length=50, blank=True)
    type = models.CharField(
        max_length=20,
        choices=CategoryType.choices,
        default=CategoryType.TASK
    )
    class Meta:
        db_table = "categories"
        ordering = ("name",)
        constraints = [
            models.UniqueConstraint(
                fields=("owner", "name"),
                condition=models.Q(is_deleted=False),
                name="uniq_active_category_per_owner",
            )
        ]
        indexes = [
            models.Index(fields=("owner", "name")),
        ]

    def __str__(self):
        return f"{self.owner_id} - {self.name} - {self.type}"
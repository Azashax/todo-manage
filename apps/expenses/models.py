from django.conf import settings
from django.db import models
from apps.common.models import TimeStampedModel
from django.utils import timezone
from apps.common.models.base import SoftDeleteModel


class Expenses(TimeStampedModel, SoftDeleteModel):
    class Currency(models.TextChoices):
        UZS = "UZS", "UZS"
        USD = "USD", "USD"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="expenses",
    )
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    amount = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.CharField(
        max_length=10,
        choices=Currency.choices,
        default=Currency.UZS,
    )

    category = models.ForeignKey(
        "categories.Category",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="expenses",
        limit_choices_to={"type": "expense"},
    )
    
    tags = models.ManyToManyField(
        "tags.Tag",
        null=True,
        blank=True,
        related_name="expenses",
        limit_choices_to={"type": "expense"},
    )
    is_completed = models.BooleanField(default=False, db_index=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def __str__(self):
        return f"{self.title} - {self.amount} {self.currency}"

    def save(self, *args, **kwargs):
        if self.is_completed and not self.completed_at:
            self.completed_at = timezone.now()

        if not self.is_completed:
            self.completed_at = None

        super().save(*args, **kwargs)
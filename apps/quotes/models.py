from django.db import models

from apps.common.models import TimeStampedModel


class Quote(TimeStampedModel):
    text = models.TextField()
    author = models.CharField(max_length=255, blank=True)

    is_active = models.BooleanField(default=True, db_index=True)
    language = models.CharField(max_length=10, default="ru", db_index=True)

    class Meta:
        db_table = "quotes"
        ordering = ("-created_at",)

    def __str__(self):
        return f"{self.author or 'Unknown'}: {self.text[:50]}"
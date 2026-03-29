from django.contrib import admin

from .models import Quote


@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ("id", "author", "is_active", "language", "created_at")
    search_fields = ("text", "author")
    list_filter = ("is_active", "language")
    readonly_fields = ("created_at", "updated_at")
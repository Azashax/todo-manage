from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("id", "title", "owner", "status", "priority", "created_at")
    search_fields = ("owner__username", "owner__first_name", "owner__last_name")
    list_filter = ("priority", "status")
    readonly_fields = ("created_at", "updated_at")
    list_select_related = ("owner",)
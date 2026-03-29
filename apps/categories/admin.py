from django.contrib import admin
from .models import Category


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    ordering = ("name",)
    list_display = ("id", "name", "owner", "color", "type", "created_at", "is_deleted")
    search_fields = ("name", "owner__email", "owner__username")
    list_filter = ("is_deleted", "created_at")
    readonly_fields = ("created_at", "updated_at", "deleted_at")
    list_select_related = ("owner",)

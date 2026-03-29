from django.contrib import admin

from .models import Expenses


@admin.register(Expenses)
class ExpensesAdmin(admin.ModelAdmin):
    ordering = ("-created_at",)
    list_display = ("id", "title", "owner", "amount", "currency")
    search_fields = ("owner__username", "owner__first_name", "owner__last_name")
    list_filter = ("currency",)
    readonly_fields = ("created_at", "updated_at")
    list_select_related = ("owner",)
    
    
    
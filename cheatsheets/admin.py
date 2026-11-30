from django.contrib import admin

from .models import CheatSheet


@admin.register(CheatSheet)
class CheatSheetAdmin(admin.ModelAdmin):
    list_display = ("title", "created_at")
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}

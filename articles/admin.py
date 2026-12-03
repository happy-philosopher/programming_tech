from django.contrib import admin

from .models import Article


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title", "is_published", "created_at")
    list_editable = ("is_published",)
    list_filter = ("is_published", "tags")
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    fieldsets = (
        (None, {"fields": ("title", "slug", "lead")}),
        ("Содержание", {"fields": ("image", "body")}),
        ("Публикация", {"fields": ("tags", "is_published")}),
    )

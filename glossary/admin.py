from django.contrib import admin

from .models import Category, Term


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(Term)
class TermAdmin(admin.ModelAdmin):
    list_display = ("title", "subtitle", "category", "difficulty", "created_at")
    list_filter = ("difficulty", "category", "tags")
    search_fields = ("title", "definition", "explanation")
    prepopulated_fields = {"slug": ("title",)}
    filter_horizontal = ("tags",)
    fieldsets = (
        (None, {"fields": ("title", "subtitle", "slug")}),
        ("Содержание", {"fields": ("definition", "explanation", "analogy")}),
        ("Классификация", {"fields": ("category", "difficulty", "tags")}),
    )

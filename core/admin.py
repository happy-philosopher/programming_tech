from django.contrib import admin

from .models import Tag

admin.site.site_header = "Дневник технологий — админка"
admin.site.site_title = "Дневник технологий"
admin.site.index_title = "Управление содержимым сайта"


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}
    search_fields = ("name",)

from django.contrib import admin
from django.urls import include, path, register_converter

from core.converters import UniSlugConverter


register_converter(UniSlugConverter, "unislug")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("core.urls")),
    path("glossary/", include("glossary.urls")),
    path("articles/", include("articles.urls")),
    path("cheatsheets/", include("cheatsheets.urls")),
    path("comparisons/", include("comparisons.urls")),
    path("quiz/", include("quizzes.urls")),
]

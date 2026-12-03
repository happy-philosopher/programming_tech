from django.urls import path

from . import views

app_name = "glossary"

urlpatterns = [
    path("", views.TermListView.as_view(), name="list"),
    path("export/<str:fmt>/", views.export_terms, name="export"),
    path("<unislug:slug>/", views.TermDetailView.as_view(), name="detail"),
]

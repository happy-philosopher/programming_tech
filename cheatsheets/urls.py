from django.urls import path

from . import views

app_name = "cheatsheets"

urlpatterns = [
    path("", views.CheatSheetListView.as_view(), name="list"),
    path("<unislug:slug>/", views.CheatSheetDetailView.as_view(), name="detail"),
]

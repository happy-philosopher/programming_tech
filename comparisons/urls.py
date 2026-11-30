from django.urls import path

from . import views

app_name = "comparisons"

urlpatterns = [
    path("", views.ComparisonListView.as_view(), name="list"),
    path("<unislug:slug>/", views.ComparisonDetailView.as_view(), name="detail"),
]

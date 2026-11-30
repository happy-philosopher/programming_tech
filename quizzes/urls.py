from django.urls import path

from . import views

app_name = "quizzes"

urlpatterns = [
    path("", views.list_view, name="list"),
    path("<unislug:term_slug>/", views.quiz_view, name="term_quiz"),
]

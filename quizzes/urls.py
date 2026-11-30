from django.urls import path

from . import views

app_name = "quizzes"

urlpatterns = [
    path("<unislug:term_slug>/", views.quiz_view, name="term_quiz"),
]

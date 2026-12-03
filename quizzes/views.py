from django.db.models import Count
from django.shortcuts import get_object_or_404, render

from core.models import published_for_user
from .models import Quiz


def list_view(request):
    """Страница раздела «Квизы»: все квизы, отсортированные по термину."""
    quizzes = (
        published_for_user(Quiz.objects, request.user)
        .select_related("term")
        .annotate(question_count=Count("questions"))
        .order_by("term__title")
    )
    return render(request, "quizzes/list.html", {"quizzes": quizzes})


def quiz_view(request, term_slug):
    queryset = (
        published_for_user(Quiz.objects, request.user)
        .select_related("term")
        .prefetch_related("questions__choices")
    )
    quiz = get_object_or_404(queryset, term__slug=term_slug)

    if request.method == "POST":
        total = correct = 0
        details = []
        for question in quiz.questions.all():
            total += 1
            raw = request.POST.get(f"question_{question.id}")
            choice = None
            if raw:
                try:
                    choice = next(
                        (c for c in question.choices.all() if c.id == int(raw)), None
                    )
                except ValueError:
                    choice = None
            is_correct = bool(choice and choice.is_correct)
            correct += int(is_correct)
            details.append({
                "question": question,
                "chosen": choice,
                "is_correct": is_correct,
                "right_text": next(
                    (c.text for c in question.choices.all() if c.is_correct), ""
                ),
            })
        percent = round(100 * correct / total) if total else 0
        return render(request, "quizzes/result.html", {
            "quiz": quiz,
            "total": total,
            "correct": correct,
            "percent": percent,
            "details": details,
        })

    return render(request, "quizzes/quiz.html", {"quiz": quiz})

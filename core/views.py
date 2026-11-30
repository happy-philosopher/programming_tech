from datetime import date
from quizzes.models import Quiz

from django.views.generic import TemplateView

from articles.models import Article
from cheatsheets.models import CheatSheet
from comparisons.models import Comparison
from glossary.models import Term


def term_of_the_day():
    """Термин дня: детерминированно меняется каждый день (без случайности на
    каждое обновление страницы — посетитель за день видит один и тот же термин).
    """
    terms = list(Term.objects.order_by("id"))
    if not terms:
        return None
    return terms[date.today().toordinal() % len(terms)]


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["term_of_the_day"] = term_of_the_day()
        context["latest_terms"] = Term.objects.order_by("-created_at")[:3]
        context["latest_articles"] = Article.objects.order_by("-created_at")[:2]
        context["latest_cheatsheets"] = CheatSheet.objects.order_by("-created_at")[:2]
        context["latest_comparisons"] = Comparison.objects.order_by("-created_at")[:2]
        context["latest_quizzes"] = Quiz.objects.select_related("term").order_by("term__title")
        context["term_count"] = Term.objects.count()
        context["article_count"] = Article.objects.count()
        return context

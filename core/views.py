from datetime import date

from django.views.generic import TemplateView

from articles.models import Article
from cheatsheets.models import CheatSheet
from comparisons.models import Comparison
from glossary.models import Term
from quizzes.models import Quiz


def term_of_the_day():
    """Термин дня: детерминированно меняется каждый день."""
    terms = list(Term.objects.filter(is_published=True).order_by("id"))
    if not terms:
        return None
    return terms[date.today().toordinal() % len(terms)]


class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["term_of_the_day"] = term_of_the_day()
        context["latest_terms"] = Term.objects.filter(is_published=True).order_by("-created_at")[:3]
        context["latest_articles"] = Article.objects.filter(is_published=True).order_by("-created_at")[:2]
        context["latest_cheatsheets"] = CheatSheet.objects.filter(is_published=True).order_by("-created_at")[:2]
        context["latest_comparisons"] = Comparison.objects.filter(is_published=True).order_by("-created_at")[:2]
        context["latest_quizzes"] = (
            Quiz.objects.filter(is_published=True)
            .select_related("term")
            .order_by("term__title")
        )
        context["term_count"] = Term.objects.filter(is_published=True).count()
        context["article_count"] = Article.objects.filter(is_published=True).count()
        return context

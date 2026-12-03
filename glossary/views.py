from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView
from django.http import Http404, HttpResponse

from core.models import published_for_user
from .models import Category, Term
from . import export

class TermListView(ListView):
    model = Term
    template_name = "glossary/list.html"
    context_object_name = "terms"

    def get_queryset(self):
        queryset = (
            Term.objects.select_related("category")
            .prefetch_related("tags")
            .order_by("title")
        )
        queryset = published_for_user(queryset, self.request.user)
        query = self.request.GET.get("q", "").strip()
        if query:
            queryset = queryset.filter(
                Q(title__icontains=query)
                | Q(subtitle__icontains=query)
                | Q(definition__icontains=query)
                | Q(explanation__icontains=query)
            )
        category_slug = self.request.GET.get("category")
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        difficulty = self.request.GET.get("difficulty")
        if difficulty in ("beginner", "middle", "advanced"):
            queryset = queryset.filter(difficulty=difficulty)
        return queryset

    def get_template_names(self):
        # HTMX получает только фрагмент со списком карточек, без каркаса страницы
        if self.request.headers.get("HX-Request"):
            return ["glossary/_grid.html"]
        return ["glossary/list.html"]

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.all()
        context["current_query"] = self.request.GET.get("q", "")
        context["current_category"] = self.request.GET.get("category", "")
        context["current_difficulty"] = self.request.GET.get("difficulty", "")
        return context


class TermDetailView(DetailView):
    model = Term
    template_name = "glossary/detail.html"
    context_object_name = "term"
    slug_field = "slug"

    def get_queryset(self):
        return published_for_user(
            Term.objects.select_related("category").prefetch_related("tags"),
            self.request.user,
        )


def export_terms(request, fmt):
    """Выгрузка словаря терминов: CSV (для Excel), JSON и PDF."""
    if fmt not in ("csv", "json", "pdf"):
        raise Http404
    terms = (
        Term.objects.select_related("category")
        .prefetch_related("tags")
        .order_by("title")
    )
    if not request.user.is_staff:
        terms = terms.filter(is_published=True)

    builders = {"csv": ("text/csv; charset=utf-8", "glossary.csv"),
                "json": ("application/json; charset=utf-8", "glossary.json"),
                "pdf": ("application/pdf", "glossary.pdf")}
    content_type, filename = builders[fmt]
    data = {"csv": export.build_csv, "json": export.build_json, "pdf": export.build_pdf}[fmt](terms)
    response = HttpResponse(data, content_type=content_type)
    response["Content-Disposition"] = f'attachment; filename="{filename}"'
    return response

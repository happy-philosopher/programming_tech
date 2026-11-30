from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .models import Category, Term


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

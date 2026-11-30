from django.views.generic import DetailView, ListView

from .models import Comparison


class ComparisonListView(ListView):
    model = Comparison
    template_name = "comparisons/list.html"
    context_object_name = "comparisons"


class ComparisonDetailView(DetailView):
    model = Comparison
    template_name = "comparisons/detail.html"
    context_object_name = "comparison"
    slug_field = "slug"

from django.views.generic import DetailView, ListView

from core.models import published_for_user
from .models import Comparison


class ComparisonListView(ListView):
    model = Comparison
    template_name = "comparisons/list.html"
    context_object_name = "comparisons"

    def get_queryset(self):
        return published_for_user(Comparison.objects.all(), self.request.user)


class ComparisonDetailView(DetailView):
    model = Comparison
    template_name = "comparisons/detail.html"
    context_object_name = "comparison"
    slug_field = "slug"

    def get_queryset(self):
        return published_for_user(Comparison.objects.all(), self.request.user)

from django.views.generic import DetailView, ListView

from core.models import published_for_user
from .models import CheatSheet


class CheatSheetListView(ListView):
    model = CheatSheet
    template_name = "cheatsheets/list.html"
    context_object_name = "sheets"

    def get_queryset(self):
        return published_for_user(CheatSheet.objects.all(), self.request.user)


class CheatSheetDetailView(DetailView):
    model = CheatSheet
    template_name = "cheatsheets/detail.html"
    context_object_name = "sheet"
    slug_field = "slug"

    def get_queryset(self):
        return published_for_user(CheatSheet.objects.all(), self.request.user)

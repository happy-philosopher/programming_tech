from django.views.generic import DetailView, ListView

from .models import CheatSheet


class CheatSheetListView(ListView):
    model = CheatSheet
    template_name = "cheatsheets/list.html"
    context_object_name = "sheets"


class CheatSheetDetailView(DetailView):
    model = CheatSheet
    template_name = "cheatsheets/detail.html"
    context_object_name = "sheet"
    slug_field = "slug"

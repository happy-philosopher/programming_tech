from django.views.generic import DetailView, ListView

from core.models import published_for_user
from .models import Article


class ArticleListView(ListView):
    model = Article
    template_name = "articles/list.html"
    context_object_name = "articles"

    def get_queryset(self):
        return published_for_user(Article.objects.prefetch_related("tags"), self.request.user)


class ArticleDetailView(DetailView):
    model = Article
    template_name = "articles/detail.html"
    context_object_name = "article"
    slug_field = "slug"

    def get_queryset(self):
        return published_for_user(Article.objects.all(), self.request.user)

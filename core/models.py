import itertools

from django.db import models
from django.utils.text import slugify


class TimeStampedModel(models.Model):
    """Общая база для всех контентных моделей: даты создания и правки."""

    created_at = models.DateTimeField("Создано", auto_now_add=True)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        abstract = True


def generate_unique_slug(model, title, instance):
    """Человеко-понятный адрес из названия: «питон», «django», «django-2» и т.д."""
    base = slugify(title, allow_unicode=True) or "item"
    for i in itertools.count(1):
        candidate = base if i == 1 else f"{base}-{i}"
        query = model.objects.filter(slug=candidate)
        if instance.pk:
            query = query.exclude(pk=instance.pk)
        if not query.exists():
            return candidate
    return base


def render_markdown(text):
    """Markdown -> HTML. Используется в статьях и шпаргалках."""
    import markdown

    return markdown.markdown(text or "", extensions=["fenced_code", "tables"])


class Tag(TimeStampedModel):
    """Метка для связывания терминов, статей и шпаргалок по темам."""

    name = models.CharField("Название", max_length=100, unique=True)
    slug = models.SlugField("Адрес", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Тег"
        verbose_name_plural = "Теги"
        ordering = ("name",)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(Tag, self.name, self)
        super().save(*args, **kwargs)


def published_for_user(queryset, user):
    """Черновики (is_published=False) видит только администратор."""
    if user.is_staff:
        return queryset
    return queryset.filter(is_published=True)


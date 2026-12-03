from django.db import models

from core.models import TimeStampedModel, generate_unique_slug, render_markdown


class CheatSheet(TimeStampedModel):
    title = models.CharField("Заголовок", max_length=250, unique=True)
    intro = models.CharField("Короткое описание", max_length=300, blank=True)
    body = models.TextField("Содержимое (Markdown)")
    slug = models.SlugField("Адрес", max_length=270, unique=True, blank=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        verbose_name = "Шпаргалка"
        verbose_name_plural = "Шпаргалки"
        ordering = ("title",)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(CheatSheet, self.title, self)
        super().save(*args, **kwargs)

    @property
    def body_html(self):
        return render_markdown(self.body)

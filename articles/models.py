from django.db import models

from core.models import TimeStampedModel, generate_unique_slug, render_markdown


class Article(TimeStampedModel):
    title = models.CharField("Заголовок", max_length=250, unique=True)
    lead = models.CharField("Краткий анонс", max_length=300)
    body = models.TextField("Текст статьи (Markdown)")
    tags = models.ManyToManyField("core.Tag", verbose_name="Теги", blank=True)
    slug = models.SlugField("Адрес", max_length=270, unique=True, blank=True)
    image = models.ImageField("Изображение", upload_to="articles/", blank=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        verbose_name = "Статья"
        verbose_name_plural = "Статьи"
        ordering = ("-created_at",)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(Article, self.title, self)
        super().save(*args, **kwargs)

    @property
    def body_html(self):
        return render_markdown(self.body)

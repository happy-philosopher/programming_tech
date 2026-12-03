from django.db import models

from core.models import TimeStampedModel, generate_unique_slug


class Comparison(TimeStampedModel):
    """Сравнительная таблица: столбцы и строки хранятся в JSON,
    поэтому заполнять удобно прямо в админке без вложенных моделей."""

    title = models.CharField("Заголовок", max_length=250, unique=True)
    lead = models.CharField("Короткое описание", max_length=300, blank=True)
    columns = models.JSONField(
        "Столбцы таблицы",
        default=list,
        help_text='Например: ["Критерий", "Django", "FastAPI"]',
    )
    rows = models.JSONField(
        "Строки таблицы",
        default=list,
        help_text='Например: [["Тип", "Сайт «под ключ»", "API-сервис"]]',
    )
    slug = models.SlugField("Адрес", max_length=270, unique=True, blank=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        verbose_name = "Сравнение"
        verbose_name_plural = "Сравнения"
        ordering = ("title",)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(Comparison, self.title, self)
        super().save(*args, **kwargs)

from django.db import models

from core.models import TimeStampedModel, generate_unique_slug


class Category(models.Model):
    name = models.CharField("Название", max_length=100, unique=True)
    slug = models.SlugField("Адрес", max_length=120, unique=True, blank=True)

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ("name",)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(Category, self.name, self)
        super().save(*args, **kwargs)


class Term(TimeStampedModel):
    DIFFICULTY_CHOICES = [
        ("beginner", "Новичок"),
        ("middle", "Средний"),
        ("advanced", "Продвинутый"),
    ]

    title = models.CharField("Название технологии", max_length=200, unique=True)
    subtitle = models.CharField("Подзаголовок", max_length=200, blank=True)
    definition = models.TextField("Определение")
    explanation = models.TextField("Как это работает")
    analogy = models.TextField("Простое объяснение (аналогия)", blank=True)
    difficulty = models.CharField(
        "Уровень сложности", max_length=20, choices=DIFFICULTY_CHOICES, default="beginner"
    )
    category = models.ForeignKey(
        Category, verbose_name="Категория", on_delete=models.SET_NULL,
        null=True, blank=True, related_name="terms",
    )
    tags = models.ManyToManyField("core.Tag", verbose_name="Теги", blank=True)
    slug = models.SlugField("Адрес", max_length=220, unique=True, blank=True)
    image = models.ImageField("Изображение", upload_to="terms/", blank=True)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        verbose_name = "Термин"
        verbose_name_plural = "Глоссарий"
        ordering = ("title",)

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = generate_unique_slug(Term, self.title, self)
        super().save(*args, **kwargs)

    @property
    def difficulty_label(self):
        return self.get_difficulty_display()

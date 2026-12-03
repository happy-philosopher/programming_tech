from django.db import models

from glossary.models import Term


class Quiz(models.Model):
    term = models.OneToOneField(
        Term, verbose_name="Термин", on_delete=models.CASCADE, related_name="quiz"
    )
    title = models.CharField("Заголовок квиза", max_length=250)
    is_published = models.BooleanField("Опубликовано", default=True)

    class Meta:
        verbose_name = "Квиз"
        verbose_name_plural = "Квизы"

    def __str__(self):
        return self.title


class Question(models.Model):
    quiz = models.ForeignKey(
        Quiz, verbose_name="Квиз", on_delete=models.CASCADE, related_name="questions"
    )
    text = models.CharField("Вопрос", max_length=500)
    order = models.PositiveSmallIntegerField("Порядок", default=0)

    class Meta:
        verbose_name = "Вопрос"
        verbose_name_plural = "Вопросы"
        ordering = ("order", "id")

    def __str__(self):
        return self.text


class Choice(models.Model):
    question = models.ForeignKey(
        Question, verbose_name="Вопрос", on_delete=models.CASCADE, related_name="choices"
    )
    text = models.CharField("Вариант ответа", max_length=500)
    is_correct = models.BooleanField("Правильный ответ", default=False)

    class Meta:
        verbose_name = "Вариант ответа"
        verbose_name_plural = "Варианты ответов"

    def __str__(self):
        return self.text

"""Кастомные конвертеры маршрутов.

Стандартный <slug:slug> допускает только латиницу и цифры,
а наши адреса генерируются из русских названий (allow_unicode=True).
Поэтому используем <unislug:slug> — он пропускает и кириллицу.
"""
import unicodedata


class UniSlugConverter:
    """Слово-адрес: буквы (в т.ч. кириллица), цифры, дефис и подчёркивание."""

    regex = r"[-\w]+"

    def to_python(self, value):
        return value

    def to_url(self, value):
        return value

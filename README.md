# Технологии программирования

Сайт-дневник технологий: глоссарий «как для детей», статьи об ускорении
программ, шпаргалки, сравнения и мини-квизы. Наполнение — только через
админку Django (роль администратора).

## Стек

- Python + Django 6.1.3
- PostgreSQL (psycopg 3)
- Шаблоны Django + Bootstrap 5 + HTMX (поиск в глоссарии без перезагрузки)
- Markdown для статей и шпаргалок

## Структура

```
techdiary/
├── manage.py
├── requirements.txt
├── .env.example
├── config/          # настройки, корневые urls
├── core/            # общее: теги, базовые модели, главная страница, сид-данные
├── glossary/        # словарь терминов и технологий
├── articles/        # статьи (в т.ч. об ускорении программ)
├── cheatsheets/     # шпаргалки («Git за 10 команд» и т.п.)
├── comparisons/     # сравнительные таблицы
├── quizzes/         # мини-квизы по терминам
├── templates/       # шаблоны
└── static/          # css
```

## Запуск

1. Создайте базу PostgreSQL (если её ещё нет):

   ```sql
   CREATE DATABASE techdiary;
   ```

2. Виртуальное окружение и зависимости:

   ```
   python -m venv venv
   venv\Scripts\activate        (Windows)
   source venv/bin/activate       (Linux/macOS)
   pip install -r requirements.txt
   ```

3. Настройки базы: скопируйте `.env.example` в `.env` и впишите
   свои POSTGRES_USER / POSTGRES_PASSWORD.

4. Примените миграции и создайте админа:

   ```
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Наполните сайт демо-данными (необязательно, но удобно):

   ```
   python manage.py seed_demo
   ```

6. Запуск:

   ```
   python manage.py runserver
   ```

Откройте http://127.0.0.1:8000/ и http://127.0.0.1:8000/admin/

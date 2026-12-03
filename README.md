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

## Деплой: PostgreSQL + Gunicorn + Nginx

Схема: **Nginx** принимает запросы на 80/443, статику отдаёт сам,
остальное проксирует на **Gunicorn** (`127.0.0.1:8001`), который запускает
Django-приложение из `config.wsgi`. Gunicorn работает под systemd.
Схема рассчитана на Linux-сервер (на Windows Gunicorn не запускается).

### 1. Системные пакеты и база

```bash
sudo apt update
sudo apt install -y python3-venv python3-pip postgresql nginx
```

Создайте пользователя и базу PostgreSQL:

```bash
sudo -u postgres psql -c "CREATE USER techdiary WITH PASSWORD 'сильный-пароль';"
sudo -u postgres psql -c "CREATE DATABASE techdiary OWNER techdiary;"
```

### 2. Код и окружение

```bash
sudo mkdir -p /srv/techdiary
sudo chown $USER:$USER /srv/techdiary
git clone <repo-url> /srv/techdiary
cd /srv/techdiary

python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
cp .env.example .env
```

В `.env` обязательно:

```
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<длинный случайный ключ>
DJANGO_ALLOWED_HOSTS=example.com,www.example.com,<ip-сервера>
DJANGO_CSRF_TRUSTED_ORIGINS=https://example.com,https://www.example.com
POSTGRES_DB=techdiary
POSTGRES_USER=techdiary
POSTGRES_PASSWORD=сильный-пароль
```

Сгенерировать ключ: `python3 -c "import secrets; print(secrets.token_urlsafe(50))"`.

### 3. Миграции и статика

```bash
.venv/bin/python manage.py migrate
.venv/bin/python manage.py createsuperuser
.venv/bin/python manage.py collectstatic --noinput
.venv/bin/python manage.py seed_demo        # необязательно
```

### 4. Gunicorn (systemd)

```bash
sudo cp deploy/gunicorn.service /etc/systemd/system/techdiary.service
sudo chown -R www-data:www-data /srv/techdiary
sudo systemctl daemon-reload
sudo systemctl enable --now techdiary
sudo systemctl status techdiary
```

Проверка: `curl -I http://127.0.0.1:8001/` (ожидаем ответ Django).
Логи: `sudo journalctl -u techdiary -f`.
Параметры воркеров и таймаутов — в `deploy/gunicorn.conf.py`.

### 5. Nginx

```bash
sudo cp deploy/nginx-techdiary.conf /etc/nginx/sites-available/techdiary.conf
sudo ln -s /etc/nginx/sites-available/techdiary.conf /etc/nginx/sites-enabled/
sudo rm -f /etc/nginx/sites-enabled/default
sudo nginx -t
sudo systemctl reload nginx
```

В `deploy/nginx-techdiary.conf` замените `server_name` и путь
`/static/` (alias), если проект лежит не в `/srv/techdiary`.

### 6. HTTPS (Let's Encrypt)

```bash
sudo apt install -y certbot python3-certbot-nginx
sudo certbot --nginx -d example.com -d www.example.com
```

После выпуска сертификата включите в `.env`:

```
DJANGO_SECURE_COOKIES=1
DJANGO_SSL_REDIRECT=1
```

и перезапустите: `sudo systemctl restart techdiary`.

### Обновление приложения

```bash
cd /srv/techdiary
git pull
.venv/bin/pip install -r requirements.txt
.venv/bin/python manage.py migrate
.venv/bin/python manage.py collectstatic --noinput
sudo systemctl restart techdiary
```

## Запуск в Docker Compose

Альтернатива systemd: три контейнера — `db` (PostgreSQL), `web`
(Gunicorn + Django) и `nginx` (статика и прокси). Миграции и
`collectstatic` выполняются автоматически при старте `web`.

Файлы: `Dockerfile`, `docker-compose.yml`, `deploy/docker/`.

### 1. Настройки

```bash
cp .env.example .env
```

В `.env` задайте:

```
DJANGO_DEBUG=0
DJANGO_SECRET_KEY=<длинный случайный ключ>
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1,<домен-или-ip>
DJANGO_CSRF_TRUSTED_ORIGINS=http://localhost,http://<домен-или-ip>
POSTGRES_DB=techdiary
POSTGRES_USER=techdiary
POSTGRES_PASSWORD=сильный-пароль
```

`POSTGRES_HOST`/`POSTGRES_PORT` в `.env` не важны: compose переопределяет
их на `db:5432`.

### 2. Запуск

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f web
```

Сайт: http://localhost/ (порт 80). Админка: http://localhost/admin/.

Создать администратора:

```bash
docker compose exec web python manage.py createsuperuser
```

Демо-данные (необязательно):

```bash
docker compose exec web python manage.py seed_demo
```

### 3. Обновление

```bash
git pull
docker compose up -d --build
```

### 4. HTTPS

TLS проще всего терминировать отдельным reverse-proxy (Caddy, Traefik)
или добавить сертификаты в `deploy/docker/nginx.conf` и опубликовать
порт 443. После включения https задайте в `.env`
`DJANGO_SECURE_COOKIES=1` и `DJANGO_SSL_REDIRECT=1`.

### Полезное

```bash
docker compose exec db psql -U techdiary -d techdiary   # консоль БД
docker compose down                                      # остановить
docker compose down -v                                   # + удалить данные БД
```


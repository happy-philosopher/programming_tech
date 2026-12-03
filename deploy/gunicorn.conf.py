"""Конфигурация Gunicorn для проекта techdiary.

Запуск:
    gunicorn --config deploy/gunicorn.conf.py config.wsgi:application
"""

import multiprocessing
import os

# Nginx проксирует запросы на этот адрес (только локальная сеть).
bind = os.getenv("GUNICORN_BIND", "127.0.0.1:8001")

# Классическая формула: 2 * CPU + 1.
workers = int(os.getenv("GUNICORN_WORKERS", multiprocessing.cpu_count() * 2 + 1))
threads = int(os.getenv("GUNICORN_THREADS", "2"))
worker_class = "gthread"

timeout = int(os.getenv("GUNICORN_TIMEOUT", "60"))
graceful_timeout = 30
keepalive = 5

# Периодический перезапуск воркеров защищает от утечек памяти.
max_requests = 1000
max_requests_jitter = 100

# Логи пишем в stdout/stderr — их забирает journald.
accesslog = "-"
errorlog = "-"
loglevel = os.getenv("GUNICORN_LOGLEVEL", "info")

# Доверяем заголовкам X-Forwarded-* только от локального Nginx.
forwarded_allow_ips = "127.0.0.1"

proc_name = "techdiary"

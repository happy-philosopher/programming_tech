#!/bin/sh
set -e

echo "==> collectstatic"
python manage.py collectstatic --noinput

echo "==> migrate"
python manage.py migrate --noinput

echo "==> starting: $*"
exec "$@"

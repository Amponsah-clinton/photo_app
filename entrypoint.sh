#!/bin/bash
set -e

echo "==> Running database migrations..."
python manage.py makemigrations --noinput
python manage.py migrate --noinput

echo "==> Collecting static files..."
python manage.py collectstatic --noinput --clear

echo "==> Generating sample photos (if none exist)..."
python manage.py generate_photos

echo "==> Creating default superuser (admin / admin123)..."
python manage.py shell -c "
from django.contrib.auth import get_user_model
User = get_user_model()
if not User.objects.filter(username='admin').exists():
    User.objects.create_superuser('admin', 'admin@gallery.local', 'admin123')
    print('Superuser created: admin / admin123')
else:
    print('Superuser already exists.')
"

echo "==> Starting Gunicorn on port 8000..."
exec gunicorn config.wsgi:application \
  --bind 0.0.0.0:8000 \
  --workers 2 \
  --timeout 60 \
  --access-logfile - \
  --error-logfile -

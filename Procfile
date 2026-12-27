web: python manage.py migrate --noinput && python manage.py collectstatic --noinput && python manage.py sync_seed_media && gunicorn obibiniProduction.wsgi:application --bind 0.0.0.0:${PORT:-8000}

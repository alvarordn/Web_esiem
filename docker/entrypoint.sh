#!/bin/sh
# Runs on every start of the "web" container: apply migrations, refresh static files, then
# hand over to the command (gunicorn by default, or e.g. "python manage.py createsuperuser").
set -e

if [ "$1" = "gunicorn" ]; then
    python manage.py migrate --noinput
    python manage.py collectstatic --noinput --clear --verbosity 0
fi

exec "$@"

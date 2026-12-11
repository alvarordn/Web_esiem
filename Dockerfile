# ESIEM web app: Django served by gunicorn. nginx (docker/nginx.conf) sits in front of it
# and serves /static/ and /media/ from the shared volumes. See docker-compose.yml.
FROM python:3.14-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

# Unprivileged user; media/ and staticfiles/ exist (owned by it) so the named volumes
# mounted there start with the right ownership.
RUN useradd --system --uid 1000 --home /app esiem \
    && mkdir -p /app/media /app/staticfiles \
    && chown esiem:esiem /app/media /app/staticfiles

COPY --chown=esiem:esiem . .
RUN chmod +x docker/entrypoint.sh

USER esiem
EXPOSE 8000
ENTRYPOINT ["docker/entrypoint.sh"]
CMD ["gunicorn", "esiem.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3", "--timeout", "120", "--access-logfile", "-", "--no-control-socket"]

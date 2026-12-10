# Back-end (Flask + uWSGI) image.
# Python 3.12 (modernized stack; the legacy Flask 1.1.2 / Python 3.9 stack was EOL).
FROM python:3.12-slim

# build-essential is only needed to compile uWSGI from its sdist; it is removed
# afterwards to keep the image small. psycopg2-binary and pandas ship as wheels.
COPY requirements.txt /app/requirements.txt
RUN apt-get update \
    && apt-get upgrade -y \
    && apt-get install -y --no-install-recommends build-essential \
    && pip install --no-cache-dir --upgrade pip setuptools wheel \
    && pip install --no-cache-dir -r /app/requirements.txt \
    && pip uninstall -y setuptools wheel \
    && apt-get purge -y --auto-remove build-essential \
    && rm -rf /var/lib/apt/lists/*

# Application code. config.py resolves the secret directory as ../../secret
# relative to www/config, i.e. /app/secret, which is mounted at runtime.
COPY www /app/www

WORKDIR /app/www

# Select the production configuration profile (see config/config.py).
ENV APP_CONFIG=production
# FLASK_APP lets "flask db upgrade" work via `docker compose exec api ...`.
ENV FLASK_APP=application.py

EXPOSE 8080

CMD ["uwsgi", "--ini", "uwsgi_docker.ini"]

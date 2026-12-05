# Lucent

For local development, create a root `.env` from `.env.example` if you do not
already have one. Use the credentials for a PostgreSQL database your user owns,
and generate a unique Django secret key.

```sh
uv sync
uv run python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
```

Set `DJANGO_SECRET_KEY` in `.env` to the generated value. Exported environment
variables take precedence over `.env` values. Once PostgreSQL is running, apply
the migrations and start Django.

```sh
uv run python src/lucent/manage.py migrate
uv run python src/lucent/manage.py runserver
```

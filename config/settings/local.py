from .base import *


DEBUG = True

ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

CSRF_TRUSTED_ORIGINS = [
    "http://127.0.0.1",
    "http://localhost",
]

EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"

# Для локальной разработки можно ослабить логи БД, либо наоборот включить INFO
LOGGING["loggers"]["django.db.backends"]["level"] = "WARNING"

# Swagger и Redoc в локалке обычно доступны
SPECTACULAR_SETTINGS["SERVE_PERMISSIONS"] = ["rest_framework.permissions.AllowAny"]
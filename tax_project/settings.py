from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = 'django-insecure-7fvpkdi7oh^u5i^11x@qz1xca1u(or=q-5^i32vf0mb32u*z_5'

DEBUG = True

ALLOWED_HOSTS = []

INSTALLED_APPS = [
    'tax_app',
]

MIDDLEWARE = [
    'django.middleware.common.CommonMiddleware',
]

ROOT_URLCONF = 'tax_project.urls'

WSGI_APPLICATION = 'tax_project.wsgi.application'

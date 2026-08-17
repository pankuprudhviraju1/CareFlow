from pathlib import Path
import os
BASE_DIR=Path(__file__).resolve().parent.parent
SECRET_KEY=os.getenv("SECRET_KEY","development-only-change-me-please-set-a-strong-production-secret")
DEBUG=os.getenv("DEBUG","true").lower()=="true"
ALLOWED_HOSTS=os.getenv("ALLOWED_HOSTS","localhost,127.0.0.1").split(",")
INSTALLED_APPS=["django.contrib.auth","django.contrib.contenttypes","django.contrib.sessions","django.contrib.messages","django.contrib.staticfiles","hospital"]
MIDDLEWARE=["django.middleware.security.SecurityMiddleware","whitenoise.middleware.WhiteNoiseMiddleware","django.contrib.sessions.middleware.SessionMiddleware","django.middleware.common.CommonMiddleware","django.middleware.csrf.CsrfViewMiddleware","django.contrib.auth.middleware.AuthenticationMiddleware","django.contrib.messages.middleware.MessageMiddleware","django.middleware.clickjacking.XFrameOptionsMiddleware"]
ROOT_URLCONF="careflow.urls"
TEMPLATES=[{"BACKEND":"django.template.backends.django.DjangoTemplates","DIRS":[],"APP_DIRS":True,"OPTIONS":{"context_processors":["django.template.context_processors.request","django.contrib.auth.context_processors.auth","django.contrib.messages.context_processors.messages"]}}]
WSGI_APPLICATION="careflow.wsgi.application"
DATABASES={"default":{"ENGINE":"django.db.backends.sqlite3","NAME":BASE_DIR/"careflow.sqlite3"}}
AUTH_PASSWORD_VALIDATORS=[]
LANGUAGE_CODE="en-us";TIME_ZONE="Asia/Kolkata";USE_I18N=True;USE_TZ=True
STATIC_URL="static/";STATIC_ROOT=BASE_DIR/"staticfiles";DEFAULT_AUTO_FIELD="django.db.models.BigAutoField"
LOGIN_URL="login";LOGIN_REDIRECT_URL="dashboard";LOGOUT_REDIRECT_URL="login"
SECURE_CONTENT_TYPE_NOSNIFF=True;X_FRAME_OPTIONS="DENY";SESSION_COOKIE_HTTPONLY=True
if not DEBUG:
    SECURE_SSL_REDIRECT=True
    SECURE_HSTS_SECONDS=31536000
    SECURE_HSTS_INCLUDE_SUBDOMAINS=True
    SESSION_COOKIE_SECURE=True
    CSRF_COOKIE_SECURE=True

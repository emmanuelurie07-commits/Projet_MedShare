"""Réglages dédiés aux tests MedShare.

Utilisé pour exécuter la suite de tests localement et rapidement, sans
toucher à la base Supabase (pas de base `test_postgres` créée à distance) :

    python manage.py test --settings=medshare.settings_test

Hérite de tous les réglages de production/développement (medshare.settings)
et remplace uniquement la base de données par une SQLite en mémoire.
"""
from .settings import *  # noqa: F401,F403

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': ':memory:',
    }
}

# Résout les différences SQLite/Supabase (aucun impact fonctionnel).
DATABASES['default']['TEST'] = {'NAME': ':memory:'}

# Les tests ne doivent rien envoyer : boîte mémoire.
EMAIL_BACKEND = 'django.core.mail.backends.locmem.EmailBackend'

# Le .env de production a DEBUG=False : le bloc de sécurité de settings.py a
# alors activé la redirection HTTPS (301) et les cookies « Secure », que le
# client de test (HTTP) ne peut pas suivre. On neutralise ces réglages pour
# que la suite teste la logique applicative, pas le durcissement HTTPS.
DEBUG = True
SECURE_SSL_REDIRECT = False
SECURE_HSTS_SECONDS = 0
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False

# STORAGES a été calculé au chargement de settings.py avec DEBUG=False
# (=> CompressedManifestStaticFilesStorage, qui exige un manifeste issu de
# collectstatic). En test, on sert les fichiers statiques sans manifeste.
STORAGES = {
    'default': STORAGES['default'],
    'staticfiles': {
        'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
    },
}
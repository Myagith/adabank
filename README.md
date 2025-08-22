# Coris Bank - Django 5 + PostgreSQL

## Prérequis
- Python 3.11+
- PostgreSQL 14+
- Pip, venv

## Installation (développement)
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt  # (facultatif si vous installez via pip)
export USE_SQLITE=True
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Accès: `http://127.0.0.1:8000/`

Connexion: créez un utilisateur (superuser) puis connectez-vous via `/auth/login/`.

## Configuration PostgreSQL (production)
Définissez les variables d'environnement:
- `POSTGRES_DB`, `POSTGRES_USER`, `POSTGRES_PASSWORD`, `POSTGRES_HOST`, `POSTGRES_PORT`
- `USE_SQLITE=False`
- `DJANGO_ALLOWED_HOSTS="example.com,www.example.com"`
- `EMAIL_BACKEND` (par ex. `django.core.mail.backends.smtp.EmailBackend`)
- `DEFAULT_FROM_EMAIL`

Appliquez les migrations:
```
python manage.py migrate
```

Collecte des fichiers statiques:
```
python manage.py collectstatic --noinput
```

## Apps et Fonctionnalités
- banks: CRUD banques, filtre pays/ville, Top 15 par nombre de clients, export Excel, email de bienvenue.
- customers: CRUD clients, recherche multicritères, liste des clients d'une banque, email de bienvenue.
- accounts: Ouverture/Clôture de compte, détails, liste par client.
- transactions: Création et liste avec filtres (date, montant, type, compte).
- billing: Facturation (création facture), export PDF et envoi par email.
- dashboard: Tableau de bord avec graphiques (Chart.js) et statistiques.

## Authentification
- Système de connexion/déconnexion sans `@login_required` via `SessionRequiredMixin`.
- `LOGIN_URL=/auth/login/` configurable dans `settings.py`.

## Export
- Excel: paramètre `?export=xlsx` sur la liste des banques.
- PDF: `/billing/export/pdf/` et PDF de facture envoyé par email lors de la création.

## Tests
```
export USE_SQLITE=True
python manage.py test
```

## Structure des templates et statiques
- Templates dans `templates/<app_name>/...`
- CSS/JS dans `static/`

## Déploiement
- Configurer les variables d'environnement de production
- Base PostgreSQL accessible
- `collectstatic`
- Service WSGI (gunicorn/uwsgi) derrière un serveur web (nginx)
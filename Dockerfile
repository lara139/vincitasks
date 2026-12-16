# Installation 
FROM python:3.12-slim AS build

WORKDIR /app

# Copie du fichier des dépendances
COPY requirements.txt .

# Installation des dépendances dans /install
RUN pip install --prefix=/install -r requirements.txt

# Run
FROM python:3.12-slim AS run

WORKDIR /app

#Version de l'application
ARG APP_VERSION=dev
ENV APP_VERSION=${APP_VERSION}

# Emplacement de la base SQLite
ENV VINCITASKS_DB=/tmp/vincitasks.db

#Récupération des dépendances installées dans l'image build
COPY --from=build /install /usr/local

# Copie du code de l'application
COPY . .

# Créer un utilisateur non root pour exécuter l'application
RUN groupadd --gid 10001 appuser && useradd --uid 10001 --gid 10001 --no-create-home --shell /usr/sbin/nologin appuser

# Exécuter l'application sans root
USER 10001

# Exposer le port 8000 pour l'application
EXPOSE 8000

# Véifier que l'application répond sur /health
HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 CMD curl -f http://localhost:8000/health || exit 1

# Démarrer le serveur
CMD ["gunicorn", "-b", "0.0.0.0:8000", "wsgi:app"]
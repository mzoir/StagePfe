# Stage PFE Monitor — démarrer l'interface

## Architecture ajoutée

- `frontend/` : application React + TypeScript + Vite, Tailwind CSS, Recharts et Lucide.
- `app/server.py` : serveur FastAPI séparé du script Groq historique `app/main.py`.
- `app/api/routes.py` : endpoints de lecture qui s'appuient sur la table `jobs` existante.

## 1. Installer les dépendances Python

Depuis le dossier racine `StagePfe` :

```bash
python -m venv .venv
# Windows PowerShell : .venv\\Scripts\\Activate.ps1
# macOS/Linux : source .venv/bin/activate
pip install -r requirements.txt
```

Configurez le fichier `.env` à partir de `.env.example` avec les paramètres PostgreSQL réels. Ne partagez jamais ce fichier et ne committez pas les clés API.

## 2. Démarrer l'API

La base PostgreSQL doit être démarrée. Créez la table initiale avec la fonction fournie :

```bash
python -c "from app.database import init_db; init_db()"
```

```bash
uvicorn app.server:app --reload --host 127.0.0.1 --port 8000
```

Documentation API : http://127.0.0.1:8000/docs
Vérification : http://127.0.0.1:8000/api/v1/health

## 3. Démarrer React

Dans un deuxième terminal :

```bash
cd frontend
npm install
copy .env.example .env
npm run dev
```

Sous PowerShell, `copy` peut être remplacé par `Copy-Item .env.example .env`.
Interface : http://localhost:5173

## Endpoints disponibles

- `GET /api/v1/health`
- `GET /api/v1/dashboard`
- `GET /api/v1/jobs?page=1&page_size=20&q=python&job_type=PFE&location=Rabat&domain=Data`
- `GET /api/v1/sources`
- `GET /api/v1/analytics`

## État fonctionnel actuel

Le Dashboard, Offres, Sources et Analytics lisent les champs déjà présents dans `jobs`. AI Matching est une première interface de configuration : le scoring personnalisé n'est pas encore implémenté ni simulé. Les pages utilisent des données d'exemple uniquement lorsque l'API est indisponible, avec un bandeau de démonstration visible.

## Important — archive d'origine

L'archive source contenait un environnement virtuel `.venv` et un fichier `.env`. Ils ne sont pas inclus dans cette version de travail. Recréez l'environnement local et configurez vos propres secrets. Gardez `.env` hors de Git.

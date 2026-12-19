# MedSignal Vision AI

**Medical Image Enhancement and Brain Tumor Segmentation Using Spatial and Frequency Domain Processing and Deep Learning**

Traitement du signal et des images médicales, amélioration des IRM et segmentation des tumeurs cérébrales par Deep Learning.

**Auteur** — Oussama Allouch, Master Intelligence Artificielle et Science des Données, Faculté des Sciences et Techniques de Tanger, Maroc.

> Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques.

## Question de recherche

Dans quelle mesure les traitements classiques dans les domaines spatial et fréquentiel améliorent-ils les performances et la robustesse des modèles de segmentation des tumeurs cérébrales ?

Le projet vise à comparer, sur une partition patient reproductible de BraTS, des prétraitements classiques et deux architectures de segmentation (U-Net léger et U-Net avec encodeur ResNet34). Le choix de la version BraTS et la vérification des conditions d'accès sont prévus au jour 02.

## État actuel

Jour 01 terminé et publié sur [GitHub](https://github.com/oussama-allouch/MedSignal-Vision-AI). L'accueil, l'endpoint de santé et l'environnement de développement initial sont disponibles. Les contrôles backend, frontend, navigateur et Docker Compose ont été exécutés avec succès. Les méthodes scientifiques, l'import des données, les modèles et les benchmarks figurent dans la feuille de route. Les résultats expérimentaux sont en attente.

## Installation locale (Windows)

Pré-requis vérifiés au jour 01 — Python 3.13, Node.js 24, npm 11, Git. Le code Python cible 3.11+ et ne requiert pas CUDA. Utiliser une version de Python 3.11 à 3.13 pour le socle backend.

Depuis la racine du projet dans PowerShell :

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m uvicorn backend.app.main:app --host 127.0.0.1 --port 8000 --reload
```

Dans un deuxième terminal :

```powershell
cd frontend
npm ci
npm run dev
```

- Accueil — [http://127.0.0.1:5173](http://127.0.0.1:5173)
- État de l'API — [http://127.0.0.1:8000/api/v1/health](http://127.0.0.1:8000/api/v1/health)
- Swagger — [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

La page d'accueil interroge la route de santé via le proxy Vite. Le contrôle peut être relancé avec le bouton d'actualisation.

## Contrôles de qualité

Depuis la racine :

```powershell
.\.venv\Scripts\python.exe -m pytest
.\.venv\Scripts\python.exe -m ruff check .
.\.venv\Scripts\python.exe -m ruff format --check .
docker compose config --quiet
```

Depuis frontend/ :

```powershell
npm run lint
npm run format:check
npm run typecheck
npm test
npm run build
```

Pour le test E2E, laisser le backend en cours d'exécution sur le port 8000, puis dans frontend/ :

```powershell
npx playwright install chromium
npm run test:e2e
```

Il est aussi possible d'utiliser Edge déjà installé sur Windows avec `$env:PLAYWRIGHT_CHANNEL = "msedge"` avant le test.

## Docker

Démarrer Docker Desktop (moteur Linux), puis, à la racine :

```powershell
docker compose up --build
```

L'accueil est exposé sur le port 5173 et FastAPI sur le port 8000, uniquement sur la boucle locale. Nginx relaie /api, /docs et /openapi.json vers le service backend.

Arrêter les services avec `docker compose down`.

## Architecture

| Répertoire | Rôle |
| --- | --- |
| frontend/ | React, TypeScript, Tailwind, Lucide, tests Vitest et Playwright |
| backend/ | FastAPI, schémas Pydantic, API et tests |
| src/ | Modules Python réutilisables pour les traitements et l'apprentissage |
| notebooks/ | Notebooks Colab planifiés |
| configs/, scripts/ | Configurations expérimentales et orchestration |
| data/, checkpoints/, experiments/ | Données et artefacts locaux ignorés par Git |
| docs/ | Architecture, étude scientifique, journaux, rapport |
| .github/workflows/ | Contrôles CPU automatisés |

Les dépendances scientifiques et Deep Learning seront complétées aux journées correspondantes. Le fichier requirements-colab.txt définit le premier socle de préparation NIfTI, à utiliser après vérification de l'environnement Colab. PyTorch et Torchvision seront gérés selon l'environnement effectif.

## Documentation

- [Plan de projet](PROJECT_PLAN.md)
- [Progression](PROGRESS.md)
- [Journal des changements](CHANGELOG.md)
- [Architecture](docs/architecture/overview.md)
- [Stratégie locale et Colab](docs/architecture/execution_strategy.md)
- [Journal du jour 01](docs/daily_logs/day_01.md)
- [Instructions de travail](AGENTS.md)

Les jeux de données BraTS, les checkpoints sensibles ou volumineux et les identifiants d'accès restent en dehors de Git.

# MedSignal Vision AI

**Medical Image Enhancement and Brain Tumor Segmentation Using Spatial and Frequency Domain Processing and Deep Learning**

Traitement du signal et des images médicales, amélioration des IRM et segmentation des tumeurs cérébrales par Deep Learning.

**Auteur** — Oussama Allouch, Master Intelligence Artificielle et Science des Données, Faculté des Sciences et Techniques de Tanger, Maroc.

> Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques.

## Question de recherche

Dans quelle mesure les traitements classiques dans les domaines spatial et fréquentiel améliorent-ils les performances et la robustesse des modèles de segmentation des tumeurs cérébrales ?

Le projet vise à comparer, sur une partition patient reproductible de BraTS, des prétraitements classiques et deux architectures de segmentation (U-Net léger et U-Net avec encodeur ResNet34). BraTS 2023 Adult Glioma v1 (Synapse syn51514132) est le dataset retenu, avec accès individuel confirmé et conditions CC BY-NC 4.0 acceptées par l'auteur. [Étude du Jour 02](docs/research/brats_dataset.md).

## État actuel

Jours 01 et 02 (tâches techniques) terminés. L'accueil, l'endpoint de santé et l'environnement de développement initial sont disponibles. Le notebook de configuration Colab a réussi ses 13 cellules sur Tesla T4 et PyTorch 2.14.1+cu130, avec CUDA 13.0. L'accès Synapse à BraTS GLI 2023 v1 est confirmé par l'auteur. Le traitement Colab privé paraît compatible avec les conditions examinées, sous réserve des obligations applicables, et aucune confirmation explicite des organisateurs sur Colab n'a été obtenue. Le Jour 03 est implémenté et attend l'acquisition réelle dans Colab, l'analyse exploratoire et la revue du rapport. Le [notebook d'acquisition](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/01_brats_acquisition_eda.ipynb) et son [guide d'exécution](docs/dataset_acquisition.md) permettent de sélectionner 60 patients de manière reproductible avec téléchargement désactivé par défaut. Les méthodes scientifiques, les modèles et les benchmarks figurent dans la feuille de route.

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

Les dépendances scientifiques de base sont déclarées dans requirements-colab.txt. Le [notebook Colab du Jour 02](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/00_colab_setup.ipynb) a vérifié les bibliothèques en préservant PyTorch et CUDA. Face aux 2,91 GiB disponibles sur Drive et 112,54 GiB dans Colab, la stratégie future utilise le stockage temporaire Colab pour les données et le Drive pour les artefacts essentiels autorisés. [Guide Colab](docs/colab_setup.md), [stratégie de stockage et reprise](docs/architecture/execution_strategy.md).

## Documentation

- [Plan de projet](PROJECT_PLAN.md)
- [Progression](PROGRESS.md)
- [Journal des changements](CHANGELOG.md)
- [Architecture](docs/architecture/overview.md)
- [Stratégie locale et Colab](docs/architecture/execution_strategy.md)
- [Journal du jour 01](docs/daily_logs/day_01.md)
- [Journal du jour 02](docs/daily_logs/day_02.md)
- [Étude BraTS](docs/research/brats_dataset.md)
- [Fondements scientifiques](docs/research/scientific_background.md)
- [Guide Colab](docs/colab_setup.md)
- [Instructions de travail](AGENTS.md)

Les jeux de données BraTS, les checkpoints sensibles ou volumineux et les identifiants d'accès restent en dehors de Git.

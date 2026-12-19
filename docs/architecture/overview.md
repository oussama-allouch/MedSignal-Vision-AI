# Architecture logicielle

Le monorepo est organisé autour d'une bibliothèque Python scientifique commune aux notebooks et au backend. Le premier incrément fournit la communication HTTP entre un accueil frontend et une API versionnée.

```mermaid
flowchart LR
    Browser["Navigateur React"] --> Proxy["Vite (dev) / Nginx (Docker)"]
    Proxy -->|"/api/v1/health"| API["FastAPI"]
    API -.->|Jours suivants| Services["Services de traitement"]
    Services -.-> Library["src/ (modules Python)"]
    Colab["Notebooks Colab (planifiés)"] -.-> Library
    Colab -.-> Drive["Drive autorisé (planifié)"]
```

## Socle du jour 01

- Frontend : React + TypeScript + Vite, Tailwind avec plugin Vite, Lucide, état de santé affiché en temps réel au chargement et sur demande. Style bleu marine et sarcelle, interface française.
- Backend : FastAPI, route GET /api/v1/health, réponse Pydantic, schéma OpenAPI et Swagger.
- Exécution : Vite relaie les requêtes API sans CORS nécessaire en développement. Le frontend construit est servi par Nginx dans Docker Compose et utilise le même chemin relatif.
- Qualité : Pytest, Ruff, ESLint, Prettier, Vitest, Playwright, workflow GitHub Actions CPU.

## Extension planifiée

Les traitements dans src/ sont indépendants de FastAPI et des notebooks. Les services backend valideront les entrées et appelleront ces fonctions. Les notebooks importeront les mêmes modules pour préparer les données, entraîner et évaluer les modèles. Les modèles et fichiers de résultats validés fourniront ensuite les sorties à l'API locale.

Les futures pages couvrent tableau de bord, explorateur d'images, traitement spatial, Fourier, bruit/débruitage, contraste, contours, segmentation, benchmark et méthodologie. L'architecture frontend intégrera shadcn/ui, React Router, TanStack Query et Recharts selon l'arrivée des fonctionnalités.

Les routes API futures couvrent upload, échantillons, métadonnées, histogrammes, filtrage spatial/fréquentiel, bruit, débruitage, contraste, contours, segmentation et résultats. L'inférence sera disponible sur CPU avec poids de confiance et modalité FLAIR attendue.

## Références techniques

- [Tailwind CSS – intégration avec Vite](https://tailwindcss.com/docs/installation/using-vite)
- [Vite – configuration du serveur](https://vite.dev/config/server-options)
- [FastAPI – tests](https://fastapi.tiangolo.com/tutorial/testing/)

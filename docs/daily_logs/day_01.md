# Jour 01 — Initialisation et configuration

**Date** — 19 décembre 2026

## Objectifs

Initialiser le monorepo et Git, créer l'accueil frontend et la route de santé, préparer les environnements locaux/Colab, la documentation, les configurations Docker et les vérifications CPU.

## Travaux

- Inspection d'un dossier de travail vide et initialisation de la branche main.
- Création des dossiers scientifiques, frontend React, TypeScript et Tailwind CSS, et backend FastAPI.
- Contrôle de santé HTTP réel depuis l'accueil en français.
- Mise en place des tests de santé, tests frontend, scénario Playwright, Ruff, ESLint, Prettier et CI.
- Préparation des dépendances, Docker Compose, stratégie locale/Colab et plan expérimental.

## Fichiers

- Racine : AGENTS.md, PROJECT_PLAN.md, PROGRESS.md, CHANGELOG.md, README.md, requirements*.txt, pyproject.toml, docker-compose.yml, .gitignore, .gitattributes, .dockerignore.
- backend/ : application, route, schéma, tests et Dockerfile.
- frontend/ : configuration, sources React, styles, tests, Dockerfile et Nginx.
- src/, notebooks/, configs/, scripts/, tests/, data/, checkpoints/, experiments/ : structure initiale.
- docs/ : architecture, stratégie, suivi journalier et dossiers pour les futurs livrables.
- .github/workflows/ci.yml : workflow de contrôle CPU.

## Vérifications locales

| Contrôle effectué | Résultat observé |
| --- | --- |
| Installation dans .venv et pip check | Réussis, aucune dépendance cassée |
| Pytest | 2 tests réussis (route de santé et OpenAPI) |
| Ruff (check et format) | Réussis |
| Installation npm | Réussie, 0 vulnérabilité signalée par npm |
| ESLint, Prettier et TypeScript | Réussis |
| Vitest | 2 tests réussis (API disponible et reprise après erreur) |
| Vite build | Réussi |
| Playwright avec Microsoft Edge et backend Uvicorn local | 1 test réussi |
| Docker Compose config | Valide |
| Construction des images Docker | Backend et frontend construits |
| Docker Compose up --wait | Backend healthy et frontend démarré |
| Requêtes via Nginx | Accueil, santé, Swagger et OpenAPI accessibles ; statut HTTP 200 |
| Playwright avec Microsoft Edge et Docker Compose | 1 test réussi |
| Vérification visuelle | Écrans 1440 et 375 px, aucun débordement horizontal observé |
| Git diff --cached --check | Réussi |

Réponse réelle de GET /api/v1/health :

```json
{
  "status": "ok",
  "service": "MedSignal Vision AI",
  "version": "0.1.0"
}
```

Les services de validation ont été arrêtés après les tests. Le workflow GitHub Actions est configuré et le code a été publié. Le résultat d'exécution sur GitHub n'a pas été vérifié.

## Colab et résultats

Stratégie documentée dans [execution_strategy.md](../architecture/execution_strategy.md). Aucune exécution Colab, analyse de données ou expérience de segmentation au jour 01.

## Blocages et limites

- Le résultat du workflow GitHub Actions distant reste à vérifier.
- Le runtime Colab et les bibliothèques scientifiques seront vérifiés aux journées correspondantes.

## Commit

Commit d'initialisation sur main avec le message `chore: initialize MedSignal Vision AI project`.

Hash du commit initial publié : `4533bbe1c0576b424edb0330d5d8a91d4edc12a2`.

Publication sur [oussama-allouch/MedSignal-Vision-AI](https://github.com/oussama-allouch/MedSignal-Vision-AI), après autorisation de l'auteur. La commande `git ls-remote origin refs/heads/main` a confirmé le hash initial sur GitHub.

## Suite

Jour 02 après demande explicite de l'auteur.

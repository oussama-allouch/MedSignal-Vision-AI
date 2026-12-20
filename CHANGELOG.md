# Changelog

## Unreleased — 2026-12-20 (Jour 02, Colab vérifié)

### Added

- Étude des sources officielles BraTS 2020 et 2021, des conditions de licence, de l'accès effectif et des modalités de segmentation Whole Tumor.
- Documentation des fondements scientifiques et du protocole de comparaison E0–E8.
- Notebook 00 pour les 13 contrôles Colab GPU, Drive, Git, dépendances scientifiques et rapport persistant.
- Guide d'exécution manuelle et suivi du blocage d'accès BraTS.

### Changed

- Validation des 13 cellules Colab sur Tesla T4 et PyTorch 2.14.1+cu130 avec les résultats réels fournis par l'auteur.
- BraTS 2023 Adult Glioma v1 approuvé sous conditions, métadonnées officielles et exigence CC BY-NC documentées. Whole Tumor utilise les labels 1, 2 et 3 de cette édition.
- Stratégie de stockage temporaire Colab pour les données et Drive privé pour les artefacts essentiels autorisés, adaptée aux espaces libres mesurés.
- Documentation de la reprise après réinitialisation, du budget pour 60 patients, des dépendances Python 3.13 et de la coexistence réellement observée des trois fournisseurs OpenCV. Recommandation future d'un fournisseur unique headless 4.14.0.94.
- Confirmation de l'accès individuel Synapse et de la permission de traitement cloud encore nécessaire. Aucune acquisition de dataset.

## 0.1.0 — 2026-12-19 (Jour 01)

### Added

- Initialisation du monorepo, fichiers de planification et stratégie d'exécution locale/Colab.
- Application FastAPI et endpoint /api/v1/health documenté par OpenAPI.
- Accueil React, TypeScript et Tailwind CSS en français avec contrôle réel de la santé de l'API.
- Configuration Docker Compose, vérifications CPU, GitHub Actions et règles d'exclusion des données/checkpoints.

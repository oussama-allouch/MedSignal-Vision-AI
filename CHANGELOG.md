# Changelog

## Unreleased — 2026-12-21 (Jour 03, en attente d'exécution Colab)

### Added

- Notebook 01 d'acquisition BraTS GLI 2023 et d'analyse exploratoire en 23 cellules, avec authentification privée Synapse, vérification de l'accès et autorisation manuelle désactivée par défaut.
- Modules de vérification d'intégrité, inventaire ZIP, sélection reproductible de 60 patients uniques (seed 42), extraction sélective FLAIR/segmentation, validation NIfTI et mesures Whole Tumor.
- Rapports agrégés, manifeste privé de sélection, guide d'exécution et de reprise, tests CPU sur données synthétiques et protections Git des artefacts privés.

### Changed

- Plan de stockage temporaire avec les chemins /content/medsignal_data/raw et selected, contrôle de place disponible et conservation des NIfTI originaux.
- Métadonnées et exigences Synapse revérifiées. Exécution réelle, résultats EDA et clôture du Jour 03 en attente du retour de l'auteur.

## Unreleased — 2026-12-20 (Jour 02, tâches techniques terminées)

### Added

- Étude des sources officielles BraTS 2020 et 2021, des conditions de licence, de l'accès effectif et des modalités de segmentation Whole Tumor.
- Documentation des fondements scientifiques et du protocole de comparaison E0–E8.
- Notebook 00 pour les 13 contrôles Colab GPU, Drive, Git, dépendances scientifiques et rapport persistant.
- Guide d'exécution manuelle et suivi du blocage d'accès BraTS.

### Changed

- Validation des 13 cellules Colab sur Tesla T4 et PyTorch 2.14.1+cu130 avec les résultats réels fournis par l'auteur.
- BraTS 2023 Adult Glioma v1 retenu, métadonnées officielles et exigence CC BY-NC documentées. Whole Tumor utilise les labels 1, 2 et 3 de cette édition.
- Stratégie de stockage temporaire Colab pour les données et Drive privé pour les artefacts essentiels autorisés, adaptée aux espaces libres mesurés.
- Documentation de la reprise après réinitialisation, du budget pour 60 patients, des dépendances Python 3.13 et de la coexistence réellement observée des trois fournisseurs OpenCV. Recommandation future d'un fournisseur unique headless 4.14.0.94.
- Compte Synapse de l'auteur créé, conditions acceptées et permission de téléchargement du dossier et de l'archive syn51514132 v1 confirmée par l'auteur.
- Conditions supplémentaires Synapse revues. Traitement privé non commercial dans Colab considéré compatible avec les textes examinés, sous réserve des obligations applicables, avec absence de confirmation explicite des organisateurs consignée. Protection des identifiants et séparation des données, artefacts privés et code documentées.
- Tâches techniques du Jour 02 terminées. Aucune acquisition du dataset.

## 0.1.0 — 2026-12-19 (Jour 01)

### Added

- Initialisation du monorepo, fichiers de planification et stratégie d'exécution locale/Colab.
- Application FastAPI et endpoint /api/v1/health documenté par OpenAPI.
- Accueil React, TypeScript et Tailwind CSS en français avec contrôle réel de la santé de l'API.
- Configuration Docker Compose, vérifications CPU, GitHub Actions et règles d'exclusion des données/checkpoints.

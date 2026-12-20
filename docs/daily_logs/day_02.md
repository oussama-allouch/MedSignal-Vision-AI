# Jour 02 — Étude scientifique, BraTS et Google Colab

**Date** — 20 décembre 2026.

**État** — En attente de vérification Colab et de décision sur la version BraTS accessible.

## Objectifs

- Étudier les éditions officielles BraTS 2020 et 2021, leurs licences, l'accès et les annotations.
- Définir le protocole scientifique, les références et l'usage prévu de FLAIR, NIfTI et Whole Tumor.
- Préparer un notebook Colab GPU avec montage Drive, vérification des dépendances, synchronisation Git et sauvegarde d'un rapport.
- Publier la documentation et le notebook sur main, puis attendre les résultats réels.

## Travaux et observations

- Dépôt local initialement propre, branche main suivie par origin/main. Commit initial de travail `d4171257652d6e7826f6b733ddf9d6a20b720f64`. Le dépôt GitHub public autorisé a été vérifié.
- BraTS 2021 est préféré sur le plan scientifique et possède une distribution TCIA sous CC BY 4.0. Cependant, le paquet Aspera officiel indique que ses fichiers sont indisponibles.
- Le portail historique CBICA IPP de BraTS 2020 affiche un avis de dépréciation. Synapse indique que les éditions 2018–2021 ne sont plus hébergées.
- BraTS 2023 Adult Glioma est proposé par Synapse comme piste officielle. Les conditions publiques de novembre 2026 confirment la licence CC BY-NC et la nécessité d'accepter les termes après inscription. Une décision explicite reste nécessaire avant de remplacer l'édition envisagée, et les modalités de stockage cloud doivent être confirmées.
- La documentation explique les annotations WT 2020/2021, la géométrie des volumes et la méthodologie de comparaison avec partition patient.
- Le notebook comporte les 13 cellules exécutables demandées, configure le dépôt réel et enregistre les résultats horodatés dans Drive. Il utilise le PyTorch/CUDA préinstallé.

Voir [l'étude BraTS](../research/brats_dataset.md) pour les liens vérifiés, les observations d'accès et les conditions de réutilisation.

## Fichiers modifiés ou créés

- `docs/research/brats_dataset.md`, `docs/research/scientific_background.md`.
- `notebooks/00_colab_setup.ipynb`, `requirements-colab.txt`.
- `docs/colab_setup.md`, `docs/daily_logs/day_02.md`.
- `README.md`, `PROGRESS.md`, `CHANGELOG.md`.

## Vérifications locales

| Contrôle | Résultat |
| --- | --- |
| Pytest existant | 2/2 réussis |
| Notebook nbformat | Schéma valide, 13 cellules de code compilables, aucun résultat prérempli |
| Ruff check et format | Réussis après mise en forme du notebook |
| Résolution pip des dépendances Colab (dry-run Windows Python 3.13) | Réussie, aucune installation dans l'environnement backend |
| Clone réel du dépôt public GitHub et répétition de la mise à jour | Réussis, SHA local et origin/main concordants sur le commit du Jour 01 |
| Installation ciblée et imports locaux (venv temporaire héritant de Miniconda) | Réussis. NiBabel 5.5.0 installé dans la venv de test, NumPy 2.4.2, SciPy 1.17.0, OpenCV 4.13.0 et PyTorch 2.10.0+cpu importés |
| Réexécution de la création de dossiers, gestion de CUDA absent, sauvegarde JSON et repli temporaire | Réussis dans un dossier local de test simulant le montage Drive |

Les vérifications locales portent sur le code et la configuration. Elles ne constituent pas une exécution Colab.

## Exécution Colab attendue

[Ouvrir 00_colab_setup.ipynb dans Google Colab](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/00_colab_setup.ipynb). Suivre [le guide détaillé](../colab_setup.md), sélectionner un GPU, exécuter toutes les cellules dans l'ordre et transmettre le JSON dans `MyDrive/MedSignal-Vision-AI/logs/`.

## Résultats scientifiques

Aucune acquisition de données, exécution de notebook sur Colab, mesure GPU Colab, expérience, benchmark ou formation de modèle réalisée. Les champs de sortie du notebook sont vides dans Git.

## Blocages et tâches restantes

- Attendre le rapport réel Colab (GPU, CPU/Python, CUDA, bibliothèques, Git, Drive, espace disponible et test tensoriel).
- Obtenir la décision de l'auteur sur le choix entre attendre l'accès à BraTS 2021 et vérifier la distribution officielle BraTS 2023 GLI.
- Confirmer les conditions applicables à la version effectivement retenue, notamment l'utilisation d'une copie privée via Drive/Colab, avant acquisition.
- Attendre la validation du Jour 02 et l'instruction explicite pour commencer le Jour 03.

## Commit

Message du commit sur main — `docs: define research methodology and BraTS requirements`.

Le hash du commit contenant ce journal sera retrouvé avec `git log -1 --format=%H -- docs/daily_logs/day_02.md`.

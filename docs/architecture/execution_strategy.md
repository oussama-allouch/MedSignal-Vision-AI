# Stratégie d'exécution locale et Google Colab

## Poste local

Configuration déclarée par l'auteur : Windows, NVIDIA GTX 1650 Ti Max-Q, 4 Go VRAM, 16 Go RAM, SSD NVMe.

Environnement inspecté le 19 décembre 2026 :

| Outil | Version / état |
| --- | --- |
| Python (Miniconda) | 3.13.11 |
| Python (launcher Windows) | 3.14 disponible également |
| Node.js | 24.14.1 |
| npm | 11.11.0 |
| Git | 2.52.0.windows.1 |
| Docker / Compose | 29.2.1 / 5.0.2, moteur Docker Desktop démarré pour la validation |
| PyTorch (Miniconda existant) | 2.10.0+cpu, CUDA indisponible |
| Torchvision (Miniconda existant) | 0.25.0 |

Le socle local utilise un environnement virtuel isolé et les dépendances FastAPI. Il ne nécessite pas PyTorch. Les bibliothèques scientifiques seront ajoutées progressivement selon les étapes, avec compatibilité Python 3.11–3.13 comme objectif. Pour les modèles, choisir le périphérique selon torch.cuda.is_available(), accepter le CPU et charger avec map_location.

## Colab

Les opérations Colab seront exécutées manuellement par l'auteur. Le jour 02 vérifiera le runtime et préparera le notebook de configuration. L'accès Drive et BraTS sera conditionné aux autorisations confirmées.

Pour chaque notebook, la configuration devra inclure le dépôt autorisé, le commit Git effectivement utilisé, les chemins du dataset, des partitions, des checkpoints et des résultats. Monter Drive si autorisé, cloner ou mettre à jour le dépôt, afficher le commit, inspecter le système/CPU/GPU et les versions installées, puis installer uniquement les dépendances nécessaires et compatibles. Conserver le PyTorch Colab préinstallé lorsqu'il est compatible.

Préparer la structure persistante suivante dans MyDrive après autorisation :

```text
MedSignal-Vision-AI/
  datasets/BraTS/
  processed/
  splits/
  checkpoints/
  results/
  figures/
  logs/
```

Les données restent privées selon leur licence. À chaque session, vérifier la capacité disponible, éventuellement copier un sous-ensemble de travail dans /content et sauvegarder durablement les manifestes, configurations et artefacts autorisés.

## Notebooks planifiés

| Notebook | Jour | Objectif |
| --- | --- | --- |
| 00_colab_setup.ipynb | 02 | Configurer le runtime et les chemins, vérifier les versions et ressources. |
| 01_prepare_brats.ipynb | 03 | Préparer NIfTI et les partitions patient. |
| 02_gpu_smoke_test.ipynb | 13 | Vérifier les formes, le débit, la mémoire et un court entraînement. |
| 03_train_baselines.ipynb | 14 | Entraîner E1 et E6. |
| 04_train_preprocessing_experiments.ipynb | 15 | Entraîner E2–E4 et, selon budget, E5/E7. |
| 05_evaluate_and_export.ipynb | 16 | Évaluer E8 et le test gelé, exporter les métriques et figures. |

Chaque notebook importera src/ et enregistrera les résultats réels. Sauvegarder le dernier état complet à chaque époque et le meilleur modèle selon le Dice de validation, ainsi que l'historique, la configuration, les graines et le commit. Définir le batch après benchmark GPU et reprendre depuis le dernier checkpoint si la session est interrompue.

Aucune exécution Colab ni acquisition BraTS n'est prévue au jour 01.

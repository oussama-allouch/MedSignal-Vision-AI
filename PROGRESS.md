# Suivi de MedSignal Vision AI

| Jour | État | Journal |
| --- | --- | --- |
| 01 | Terminé et publié | [Jour 01](docs/daily_logs/day_01.md) |
| 02 | Terminé (tâches techniques). Colab vérifié et accès BraTS GLI confirmé | [Jour 02](docs/daily_logs/day_02.md) |
| 03 | À réaliser | — |
| 04 | À réaliser | — |
| 05 | À réaliser | — |
| 06 | À réaliser | — |
| 07 | À réaliser | — |
| 08 | À réaliser | — |
| 09 | À réaliser | — |
| 10 | À réaliser | — |
| 11 | À réaliser | — |
| 12 | À réaliser | — |
| 13 | À réaliser | — |
| 14 | À réaliser | — |
| 15 | À réaliser | — |
| 16 | À réaliser | — |
| 17 | À réaliser | — |
| 18 | À réaliser | — |
| 19 | À réaliser | — |
| 20 | À réaliser | — |

## État des expériences

| Expérience | État |
| --- | --- |
| E0–E8 | Aucun entraînement ou benchmark exécuté |

## Jour 02 — Configuration Colab et accès BraTS validés

L'auteur a exécuté les 13 cellules du notebook 00 sur le commit `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`. Python 3.13.18, Tesla T4 (15 360 MiB), PyTorch 2.14.1+cu130, CUDA 13.0, imports, montage Drive et test tensoriel GPU ont réussi. Le rapport indique `ready_for_review` et aucun contrôle en attente. La sortie JSON a été vérifiée dans le notebook sauvegardé sur GitHub par l'auteur au commit `b92ce5d55ad908efd554f37026d7c853d802f1c9`. [Guide et résultats Colab](docs/colab_setup.md).

BraTS 2023 Adult Glioma, archive d'entraînement officielle syn51514132 v1 (12,27 GiB), est retenu. L'auteur confirme avoir créé son compte Synapse, accepté les conditions CC BY-NC 4.0 et obtenu la permission de télécharger le dossier et l'archive spécifique. L'identité de l'archive et son unique exigence d'accès individuelle sont vérifiées via les métadonnées publiques. Le traitement privé non commercial dans Colab paraît compatible avec les conditions examinées, sous réserve des obligations applicables. La confirmation explicite des organisateurs concernant Colab n'a pas été obtenue. [Étude BraTS](docs/research/brats_dataset.md).

Le stockage disponible était de 112,54 GiB sur Colab et 2,91 GiB sur Drive. Le plan réserve le disque temporaire aux données et le Drive aux artefacts essentiels autorisés. Pour 60 patients, l'estimation archive + données + tableaux traités est de 16,36 GiB. [Stockage et reprise](docs/architecture/execution_strategy.md).

L'inventaire OpenCV réel confirme trois distributions (python et python-headless 5.1.0.95, contrib-python 4.14.0.94) alors que cv2 importe la version 4.14.0. La stratégie future privilégie un seul fournisseur headless 4.14.0.94 après contrôle des dépendances. [Audit OpenCV](docs/colab_setup.md#audit-des-distributions-opencv).

Les tâches techniques du Jour 02 sont terminées. Aucune donnée BraTS n'a été téléchargée. Le Jour 03 attend une instruction explicite de l'auteur, avec respect des conditions d'utilisation applicables.

## Publication

La branche main a été publiée sur le [dépôt GitHub autorisé](https://github.com/oussama-allouch/MedSignal-Vision-AI). Le commit initial `4533bbe1c0576b424edb0330d5d8a91d4edc12a2` a été vérifié sur le remote origin.

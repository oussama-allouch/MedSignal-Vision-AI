# Jour 02 — Étude scientifique, BraTS et Google Colab

**Date** — 20 décembre 2026.

**État** — Tâches techniques terminées. Configuration Colab vérifiée avec succès. Accès individuel à BraTS 2023 GLI v1 et acceptation des conditions CC BY-NC 4.0 confirmés par l'auteur. Le traitement privé non commercial dans Colab paraît compatible avec les conditions examinées, sous réserve des obligations applicables, aucune confirmation explicite des organisateurs concernant Colab n'ayant été obtenue.

## Objectifs

- Étudier les éditions officielles BraTS 2020 et 2021, leurs licences, l'accès et les annotations.
- Définir le protocole scientifique, les références et l'usage prévu de FLAIR, NIfTI et Whole Tumor.
- Préparer un notebook Colab GPU avec montage Drive, vérification des dépendances, synchronisation Git et sauvegarde d'un rapport.
- Publier la documentation et le notebook sur main, vérifier les résultats réels et adapter la stratégie de stockage.

## Travaux et observations

- Dépôt local initialement propre, branche main suivie par origin/main. Commit initial de travail `d4171257652d6e7826f6b733ddf9d6a20b720f64`. Le dépôt GitHub public autorisé a été vérifié.
- BraTS 2021 a été identifié comme candidat scientifique et possède une distribution TCIA sous CC BY 4.0. Cependant, le paquet Aspera officiel indique que ses fichiers sont indisponibles.
- Le portail historique CBICA IPP de BraTS 2020 affiche un avis de dépréciation. Synapse indique que les éditions 2018–2021 ne sont plus hébergées.
- BraTS 2023 Adult Glioma est retenu par l'auteur. La vérification des métadonnées publiques confirme le fichier syn51514132 v1 (exactement 13 172 616 844 octets), son MD5 publié et l'exigence individuelle d'accès 9606684 v4. Le texte officiel de cette exigence confirme la licence CC BY-NC 4.0 et les citations requises.
- L'auteur a confirmé avoir créé son compte Synapse, accepté les conditions d'utilisation complètes et obtenu la permission de téléchargement du dossier et de l'archive spécifique. Les conditions relues ne comportent aucune interdiction cloud explicite. Le traitement Colab privé paraît compatible avec ces conditions, sous réserve des obligations applicables. La confirmation spécifique des organisateurs n'a pas été obtenue.
- La documentation explique les annotations WT de chaque édition. Pour GLI 2023, le masque binaire combine les labels 1, 2 et 3, et les suffixes de fichiers FLAIR/segmentation sont `-t2f.nii.gz` et `-seg.nii.gz`. Les acquisitions sont regroupées par identifiant patient avant le split 70/15/15.
- Le notebook comporte les 13 cellules exécutables demandées, configure le dépôt réel et enregistre les résultats horodatés dans Drive. Il utilise le PyTorch/CUDA préinstallé.
- Après réception des résultats, la stratégie est adaptée pour utiliser /content pour les données brutes et préparées et le Drive privé pour les artefacts essentiels autorisés. Les estimations de capacité et la reprise après réinitialisation sont documentées.
- L'édition retenue conserve FLAIR, WT binaire, coupes 2D axiales 192 × 192, environ 60 patients (42/9/9), U-Net léger, U-Net ResNet34 préentraîné ImageNet, apprentissage GPU Colab et inférence locale CPU.

Voir [l'étude BraTS](../research/brats_dataset.md) pour les liens vérifiés, les observations d'accès et les conditions de réutilisation.

## Fichiers modifiés ou créés

- `docs/research/brats_dataset.md`, `docs/research/scientific_background.md`.
- `notebooks/00_colab_setup.ipynb`, `requirements-colab.txt`.
- `docs/colab_setup.md`, `docs/daily_logs/day_02.md`.
- `README.md`, `PROGRESS.md`, `CHANGELOG.md`.
- Lors de la validation finale du setup, actualisation de `AGENTS.md`, `PROJECT_PLAN.md`, `docs/architecture/execution_strategy.md` et des documents précédents. Le code du notebook testé est conservé au commit `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`. L'auteur a sauvegardé le notebook exécuté sur GitHub au commit `b92ce5d55ad908efd554f37026d7c853d802f1c9`. Ce commit distant a été récupéré et intégré sans écrasement.
- À la clôture des tâches techniques, mise à jour de la documentation de l'accès et des conditions, de PROGRESS.md, CHANGELOG.md, README.md, PROJECT_PLAN.md, AGENTS.md et de la stratégie d'exécution. Les protections Git pour les fichiers de configuration/cache Synapse et l'archive GLI ont été ajoutées.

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

Contrôles de la mise à jour de validation du 20/12/2026 — Pytest 2/2, Ruff check et format (36 fichiers), schéma et compilation des 13 cellules du notebook au SHA exécuté, liens documentaires locaux et calculs des budgets de stockage vérifiés avec succès. Le notebook sauvegardé par l'auteur a été comparé au code initial et ses résultats réels ont été relus. Les résolutions de dépendances futures sont détaillées ci-dessous.

Contrôles de clôture technique après confirmation Synapse — Pytest 2/2 réussis, Ruff check et format réussis (36 fichiers), schéma et sources du notebook inchangé validés, rapport réel préservé, liens documentaires et conversion de la taille de l'archive vérifiés. Les règles d'exclusion Git pour `.synapseConfig`, `.synapseCache/` et l'archive GLI ont été vérifiées avec `git check-ignore`.

## Exécution Colab réelle — 13/13 cellules

L'auteur a transmis les résultats suivants le 20/12/2026.

| Mesure ou contrôle | Valeur déclarée après exécution |
| --- | --- |
| Python | 3.13.18 |
| GPU | NVIDIA Tesla T4 |
| Mémoire GPU dédiée | 15 360 MiB |
| Pilote NVIDIA | 580.82.07 |
| CUDA | 13.0 |
| PyTorch | 2.14.1+cu130 |
| CUDA disponible | True |
| Calcul tensoriel GPU | PASSED |
| Google Drive | Monté avec succès |
| Espace libre Colab | 112,54 GiB |
| Espace libre Drive | 2,91 GiB |
| Répertoires projet | Tous créés |
| GitHub | Clone réalisé |
| SHA local et distant | `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`, identiques |
| NumPy | 2.4.6 |
| SciPy | 1.16.3 |
| OpenCV (cv2) | 4.14.0 |
| NiBabel | 5.5.0 |
| Imports | Tous réussis |
| Pending checks | Aucun |
| Overall status | `ready_for_review` |
| Dataset téléchargé | false |

Rapport — `MyDrive/MedSignal-Vision-AI/logs/colab_setup_20261220T204220544919Z.json`. Le connecteur Google Drive n'a pas retrouvé le fichier. Les résultats détaillés et le champ exact `checks.dependency_install.retained` transmis par l'auteur ont été vérifiés dans la sortie JSON de la treizième cellule du notebook sauvegardé sur GitHub. Le SHA correspond au commit Git publié et les 12 contrôles sont réussis, avec sauvegarde persistante du rapport à la treizième cellule. La configuration Colab est validée. La version Torchvision reste à relever avant son utilisation. [Notebook exécuté](https://github.com/oussama-allouch/MedSignal-Vision-AI/blob/b92ce5d55ad908efd554f37026d7c853d802f1c9/notebooks/00_colab_setup.ipynb).

Le champ des dépendances conservées transmis par l'auteur contient NumPy 2.4.6, SciPy 1.16.3, NiBabel 5.5.0, opencv-python 5.1.0.95, opencv-python-headless 5.1.0.95 et opencv-contrib-python 4.14.0.94. Le module importé rapporte cv2 4.14.0, avec tous les imports réussis. Cette coexistence expose le module partagé à un changement de version suivant l'ordre d'installation. La consolidation future recommandée est un fournisseur unique opencv-python-headless 4.14.0.94, après contrôle des dépendances qui requièrent les autres variantes.

## Vérification des dépendances et budget de stockage

- Python 3.13.18, NumPy 2.4.6, SciPy 1.16.3, NiBabel 5.5.0 et OpenCV 4.14.0 ont été vérifiés dans la session réelle. Les métadonnées des bibliothèques scientifiques, Synapse, Albumentations (et albucore 0.0.24), SMP et timm ont été examinées. L'appariement d'origine PyTorch 2.14.1 / Torchvision 0.29.1 CUDA 13.0 est publié officiellement. La version Torchvision de Colab sera contrôlée avant l'implémentation des modèles.
- Une résolution pip dry-run de 72 paquets pour Linux x86_64 / CPython 3.13, avec contraintes NumPy 2.4.6, SciPy 1.16.3, NiBabel 5.5.0 et OpenCV headless 4.14.0.94, a réussi depuis le poste local. Elle inclut Synapseclient, Albumentations, Scikit-image, Scikit-learn, Pandas, Matplotlib et Pillow. Les autres paquets présents sur Colab pourront influencer la résolution sur place. Aucun changement d'environnement Colab n'est nécessaire pour valider le Jour 02.
- OpenCV recommande de n'avoir qu'un fournisseur du module cv2. L'inventaire réel a confirmé trois distributions, dont deux en 5.1.0.95. Le guide décrit la consolidation en un fournisseur headless 4.14.0.94, compatible avec NumPy 2.4.6 et le module réellement importé. Aucun paquet n'a été désinstallé dans Colab.
- L'archive officielle GLI v1 nécessite **12,27 GiB**. Pour environ 60 patients, FLAIR et masque en représentation non compressée équivalente nécessitent 2,49 GiB et les tableaux 192 × 192 au maximum 1,60 GiB, soit 16,36 GiB avec l'archive. La VM observée dispose de 112,54 GiB libres. Les 2,91 GiB de Drive sont réservés aux artefacts essentiels.

Voir le [guide Colab](../colab_setup.md), la [stratégie de stockage/reprise](../architecture/execution_strategy.md) et les [conditions BraTS](../research/brats_dataset.md).

## Résultats scientifiques

Le notebook de configuration Colab a été exécuté avec succès. Les mesures matérielles et logicielles proviennent de cette session et du rapport transmis par l'auteur. Aucune acquisition de données, expérience de segmentation, entraînement ou benchmark scientifique n'a été effectué. Les résultats d'exécution authentiques sont conservés dans le notebook sauvegardé par l'auteur au commit `b92ce5d55ad908efd554f37026d7c853d802f1c9`.

## Confirmation d'accès BraTS — 20/12/2026

| Contrôle | Résultat confirmé par l'auteur |
| --- | --- |
| Compte Synapse | Créé |
| Conditions BraTS 2023 | Relues et acceptées |
| Permission de téléchargement du dossier | Confirmée |
| Permission de téléchargement de l'archive spécifique | Confirmée |
| Dataset / version | BraTS 2023 Adult Glioma (GLI), syn51514132 v1 |
| Nom du fichier | ASNR-MICCAI-BraTS2023-GLI-Challenge-TrainingData.zip |
| Taille affichée | 12.27 GB |
| Licence | CC BY-NC 4.0 |
| Usage académique non commercial et citations | Confirmés par les conditions relues |
| Restriction cloud explicite dans les conditions | Aucune identifiée |
| Confirmation spécifique de Colab par les organisateurs | Non obtenue |

Les métadonnées publiques confirment indépendamment le nom, la version, le MD5 et la taille exacte de 13 172 616 844 octets (12,27 GiB). L'exigence 9606684 v4 est la seule exigence d'accès déclarée pour ce fichier, de type acceptation individuelle, sans certification ou validation de profil imposée. Les conditions générales de Synapse et sa procédure d'accès aux données contrôlées ont été revues. Elles imposent notamment l'accès individuel, la confidentialité, l'attribution des sources et l'interdiction de redistribuer des données à accès contrôlé. Les obligations légales et institutionnelles applicables restent à respecter. Le cas Colab privé est apprécié comme compatible avec les termes examinés, sans affirmation d'une autorisation spécifique des organisateurs. [Étude complète et sources](../research/brats_dataset.md).

## Clôture technique et conditions pour la suite

- Configuration Colab validée, choix du dataset finalisé, accès individuel confirmé et conditions documentées. Les tâches techniques du Jour 02 sont terminées.
- La stratégie reste de conserver les données originales et préparées dans le stockage temporaire de Colab lorsque les conditions applicables le permettent. Drive privé est réservé aux checkpoints, métriques, journaux et autres artefacts essentiels autorisés. GitHub contient exclusivement le code source et la documentation. Aucune publication publique d'IRM originales ou de masques, aucun partage de token Synapse.
- Le quota Drive (2,91 GiB) reste insuffisant pour le ZIP complet. Le plan de stockage et de reprise s'appuie sur la VM Colab, avec vérification des ressources à chaque session.
- Consolider OpenCV en fournisseur unique lorsque les nouvelles dépendances l'exigeront et relever la version Torchvision avant l'implémentation des modèles. Aucun changement du runtime validé aujourd'hui.
- Le téléchargement de BraTS et le Jour 03 attendent une instruction explicite de l'auteur. Aucune donnée n'a été téléchargée aujourd'hui.

## Commit

Commit du notebook exécuté — `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`, `docs: define research methodology and BraTS requirements`.

Commit de sauvegarde des résultats réels via Colab par l'auteur — `b92ce5d55ad908efd554f37026d7c853d802f1c9`, `Created using Colab`.

Commit de validation et mise à jour documentaire — `65aa4ae4c1dad0aa02c6e1dfc3db6cd7d725280e`, `docs: validate Colab setup and plan BraTS GLI storage`.

Commit de clôture technique du Jour 02 — `docs: finalize day 02 BraTS access and data governance`. Le hash est retrouvé avec `git log -1 --format=%H -- docs/daily_logs/day_02.md`.

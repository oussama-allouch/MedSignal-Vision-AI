# Plan de développement sur 20 jours

**Auteur** — Oussama Allouch, Master Intelligence Artificielle et Science des Données, FST Tanger.

**Objectif scientifique** — évaluer expérimentalement l'influence du traitement spatial et fréquentiel des images sur les performances et la robustesse de la segmentation des tumeurs cérébrales.

## Feuille de route

| Jour | Travaux | Critères d'acceptation |
| --- | --- | --- |
| 01 | Initialisation et environnement | Structure, accueil React/Tailwind, route de santé FastAPI, dépendances, Compose, tests CPU et documentation. Commit local et push si dépôt autorisé configuré. |
| 02 | Étude scientifique et Colab | Sources vérifiées, accès et licence BraTS documentés, stratégie Colab/Drive et conditions applicables établies, notebook 00 vérifié sur résultats réels. Décision de l'auteur sur le dataset. |
| 03 | Acquisition BraTS et analyse exploratoire | Notebook 01 avec accès Synapse, acquisition autorisée, contrôle ZIP, sélection reproductible de 60 patients, extraction FLAIR/segmentation, validation NIfTI, analyse des coupes axiales et volumes Whole Tumor, manifeste privé et rapport réel Colab. Les partitions patient 42/9/9 et la préparation des tableaux sont prévues ultérieurement. |
| 04 | Fondamentaux de l'image | Normalisations, statistiques, histogrammes, redimensionnement et tests. |
| 05 | Filtres spatiaux | Moyenne, Gaussien, médian, bilatéral, NLM et comparaisons documentées. |
| 06 | Analyse Fourier | FFT/IFFT, décalage, magnitude, phase, spectres et validation numérique de la reconstruction. |
| 07 | Filtres fréquentiels | Idéaux, gaussiens et Butterworth (passe-bas et passe-haut), paramètres et ringing. |
| 08 | Bruit et débruitage | Bruits gaussien, impulsionnel et Rician reproductibles, restauration spatiale et fréquentielle. |
| 09 | Contraste | Égalisation, CLAHE, gamma et étirement avec histogrammes. |
| 10 | Contours | Sobel, Canny, Laplacien, Prewitt et comparaison paramétrable. |
| 11 | Benchmark de restauration | PSNR, SSIM, MSE et temps sur images artificiellement bruitées, résultats réels CSV/JSON. |
| 12 | Segmentation classique | Otsu, morphologie, composantes connexes, métriques E0 et limites. |
| 13 | Modèles et pipeline | U-Net léger, U-Net ResNet34, loss, optimiseur, checkpoints, reprise et notebook 02 smoke test GPU. |
| 14 | Entraînement des références | E1 et E6 via notebook 03, historiques et checkpoints réels reçus. |
| 15 | Prétraitements | E2, E3 et E4 via notebook 04, configurations comparables sélectionnées sur validation et résultats réels. |
| 16 | Évaluation finale | E5/E7 selon budget GPU, E8, configurations gelées, notebook 05, résultats finaux et limites. |
| 17 | API et inférence | Routes de traitement, upload sécurisé, inférence CPU avec poids de confiance, tests d'intégration. |
| 18 | Interface complète | Pages du laboratoire et du benchmark, paramètres, comparaisons, graphiques et interface française. |
| 19 | Qualité et intégration | Tests unitaires, intégration et E2E complets, contrôle sécurité, Compose et CI CPU. |
| 20 | Rapport et release | Rapport académique français de 15–25 pages, guides, captures authentiques et release v1.0.0. |

À la fin de chaque journée, relire l'implémentation, effectuer les tests pertinents, corriger les défauts, mettre à jour les fichiers de suivi, committer et pousser vers le dépôt autorisé si configuré. Attendre la demande explicite de la prochaine journée.

## Protocole expérimental prévu

| Expérience | Modèle | Prétraitement/évaluation |
| --- | --- | --- |
| E0 | Otsu + morphologie | Segmentation classique |
| E1 | U-Net léger | Normalisation |
| E2 | U-Net léger | Débruitage spatial sélectionné |
| E3 | U-Net léger | Filtrage fréquentiel sélectionné |
| E4 | U-Net léger | CLAHE |
| E5 | U-Net léger | Combinaison justifiée, selon budget |
| E6 | U-Net ResNet34 préentraîné | Normalisation |
| E7 | U-Net ResNet34 préentraîné | Meilleur pipeline, selon budget |
| E8 | Modèles entraînés | Robustesse à plusieurs niveaux de bruit contrôlé |

E0, E1, E2, E3, E4 et E6 sont prioritaires. E1–E5 partagent architecture, partitions et budget d'entraînement comparable. E1 et E6 diffèrent aussi par l'architecture. L'effet du seul préentraînement nécessiterait, si possible, un ResNet34 entraîné à partir de poids aléatoires.

Un premier sous-ensemble d'environ 60 patients (extension à 100+ si faisable) sera extrait de BraTS 2023 Adult Glioma, archive d'entraînement officielle syn51514132 v1 dont l'accès individuel et l'acceptation de la licence CC BY-NC 4.0 sont confirmés par l'auteur. Le traitement privé non commercial dans Colab paraît compatible avec les conditions examinées, sous réserve des obligations applicables, sans confirmation explicite des organisateurs. Les partitions 70/15/15 seront enregistrées par patient. Le FLAIR (`-t2f.nii.gz`) et le masque (`-seg.nii.gz`) serviront à la segmentation binaire WT des labels 1, 2 et 3. Les paramètres sont sélectionnés sur validation et gelés avant le test final. Le test de robustesse applique le bruit avant le prétraitement assigné.

**Configuration initiale envisagée** — FLAIR 2D 192 × 192, U-Net binaire, Dice + BCEWithLogitsLoss, Adam ou AdamW, batch 8 ajustable, LR 0,001, maximum 30 époques, patience 5, meilleure validation Dice, reprise après interruption avec état complet. Le smoke test GPU précède les entraînements longs.

**Mesures prévues** — PSNR, SSIM, MSE, temps de traitement, Dice, IoU, précision, rappel, spécificité, HD95 quand défini, durée d'inférence, mémoire GPU, paramètres du modèle, historiques loss/Dice/LR. Rapporter au niveau patient et coupe, comportement sur les coupes négatives, conventions des masques vides et répétitions de graines si réalisables.

Le rapport du Jour 02 a validé un runtime Tesla T4 sous Python 3.13.18 et PyTorch 2.14.1+cu130. Les données brutes et préparées seront stockées temporairement sous /content lorsque les conditions de traitement le permettront, et les artefacts essentiels autorisés seront persistés dans Drive. Voir [la stratégie de stockage et reprise](docs/architecture/execution_strategy.md).

## Produits finaux attendus

- Application React et API FastAPI, bibliothèque Python de traitement.
- Deux architectures entraînées, six notebooks Colab réutilisant src/, configurations et résultats reproductibles.
- Graphiques réels, documentation du dataset, guides d'installation et d'utilisation.
- Dépôt GitHub, captures authentiques, rapport académique français et v1.0.0.

## Périmètre

Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques.

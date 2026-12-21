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

## Colab vérifié — 20 décembre 2026

L'auteur a exécuté les 13 cellules de `00_colab_setup.ipynb` sur le commit `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`. Les résultats transmis valident l'environnement Colab. Voir le [guide Colab](../colab_setup.md) et le [journal du Jour 02](../daily_logs/day_02.md).

| Ressource observée | Valeur |
| --- | --- |
| Python | 3.13.18 |
| GPU | NVIDIA Tesla T4 |
| Mémoire GPU dédiée | 15 360 MiB |
| Pilote NVIDIA / CUDA | 580.82.07 / 13.0 |
| PyTorch | 2.14.1+cu130 |
| CUDA / test tensoriel | Disponible / réussi |
| Espace libre Colab (`/content`) | **112,54 GiB** |
| Espace libre Google Drive | **2,91 GiB** |
| Drive et Git | Montage réussi, dossiers créés, clone et SHA concordants |

Ces valeurs décrivent la session vérifiée. Le matériel, l'espace libre et la durée des sessions peuvent varier lors d'une nouvelle allocation. Les machines virtuelles Colab sont temporaires. [FAQ Google Colab](https://research.google.com/colaboratory/faq.html).

Pour chaque notebook, enregistrer le commit utilisé, les chemins des données et sorties, les versions et les ressources. Conserver PyTorch et CUDA fournis par Colab. Monter Drive avec le compte autorisé et installer uniquement les dépendances requises et compatibles.

## Stratégie de stockage adaptée

Le dataset retenu est BraTS 2023 Adult Glioma, archive d'entraînement syn51514132 v1. L'auteur confirme son accès individuel Synapse et l'acceptation des conditions CC BY-NC 4.0. Le traitement Colab privé non commercial paraît compatible avec les textes examinés, sous réserve des obligations applicables. Aucune autorisation spécifique de Colab par les organisateurs n'a été obtenue. Le plan suivant s'appliquera aux données lorsque l'auteur autorisera l'acquisition au Jour 03.

| Stockage | Chemins futurs | Contenu |
| --- | --- | --- |
| Colab temporaire | `/content/MedSignal-Vision-AI/` | Clone Git |
| Colab temporaire | `/content/medsignal_data/raw/` | Archive officielle vérifiée |
| Colab temporaire | `/content/medsignal_data/selected/` | FLAIR et masque NIfTI du sous-ensemble sélectionné |
| Colab temporaire | `/content/medsignal_data/processed/` | Tableaux préparés futurs, chargés à la demande |
| Colab temporaire | `/content/medsignal_data/outputs/` | Sorties intermédiaires et checkpoints futurs en cours d'écriture |
| Drive privé | `MyDrive/MedSignal-Vision-AI/splits/` | Manifestes de partition et provenance, selon les droits applicables |
| Drive privé | `MyDrive/MedSignal-Vision-AI/checkpoints/` | Meilleurs poids et état de reprise nécessaire |
| Drive privé | `MyDrive/MedSignal-Vision-AI/results/`, `figures/`, `logs/` | Métriques, graphiques, configurations, rapports et journaux essentiels autorisés |

Les dossiers Drive `datasets/BraTS/` et `processed/` ont été créés durant le Jour 02. Ils resteront vides. La préparation et les lectures répétées des images utiliseront le disque local de la VM, et l'écriture Drive se limitera aux artefacts persistants autorisés.

### Dimensionnement initial pour 60 patients

La taille officielle de l'archive d'entraînement GLI 2023 v1 est de 13 172 616 844 octets, confirmée par l'API DRS de Synapse. Les hypothèses de travail sont un volume nominal 240 × 240 × 155, une image float32, un masque binaire uint8, une acquisition par patient et des coupes 192 × 192. Le nombre de coupes conservées est au plus 155 par patient. Les valeurs calculées ci-dessous servent à dimensionner le stockage et ne constituent pas des mesures expérimentales du dataset.

| Élément | Calcul | Espace estimé |
| --- | --- | ---: |
| Archive d'entraînement complète | Taille exacte publiée, 13 172 616 844 octets | **12,27 GiB** |
| Sous-ensemble FLAIR et masque (60 patients) | 60 × 240 × 240 × 155 × 5 octets, équivalent non compressé | 2,49 GiB |
| Données traitées (60 × 155 = 9 300 coupes maximum) | 9 300 × 192 × 192 × 5 octets | 1,60 GiB |
| Total de dimensionnement temporaire (60 patients) | Archive + sous-ensemble + tableaux | **16,36 GiB** |
| Extension à 100 patients | 12,27 + 4,16 + 2,66 GiB | 19,09 GiB |

Sources et provenance — [métadonnées DRS officielles](https://repo-prod.prod.sagebase.org/ga4gh/drs/v1/objects/syn51514132.1), [étude BraTS](../research/brats_dataset.md).

Les volumes réels sont distribués en NIfTI compressé. Leur taille exacte et celle des tableaux finaux seront mesurées après autorisation. L'estimation de 16,36 GiB laisse environ 96,18 GiB sur le runtime observé avant les autres besoins de calcul. L'archive complète excède de 9,36 GiB l'espace libre Drive de 2,91 GiB. Les deux représentations non compressées de 60 patients totaliseraient environ 4,09 GiB.

### Acquisition future sans duplication

1. Lors de l'acquisition autorisée par l'auteur, vérifier que les conditions acceptées et la permission individuelle Synapse sont toujours valides. Le traitement dans la VM privée Colab reste soumis aux conditions applicables. Avant chaque session, mesurer l'espace disponible et contrôler la taille/version/MD5 publiés.
2. Si la distribution propose uniquement le ZIP, télécharger l'archive une seule fois dans /content avec le client officiel. Conserver le jeton personnel Synapse dans Colab Secrets et le lire uniquement dans la session autorisée avec les scopes view et download. Ne jamais l'afficher ni le copier dans le code, les sorties, Drive ou GitHub. Comparer le checksum de la source.
3. Lire les noms de membres du ZIP sans extraction globale. Sélectionner environ 60 groupes patient annotés avec une graine et un ordre déterministes. Pour chaque patient retenu, extraire uniquement les fichiers `-t2f.nii.gz` et `-seg.nii.gz` de l'acquisition choisie, après validation du chemin et de la taille des membres.
4. Préserver les NIfTI compressés et charger les volumes à la demande. Convertir seulement le sous-ensemble utile vers les tableaux traités. Une représentation commune par patient peut servir à tous les pipelines E1–E7 en appliquant les transformations assignées à la volée.
5. Mesurer les octets réels de chaque sortie, conserver localement l'archive pour éviter un nouveau téléchargement dans la même session si l'espace le permet, et limiter les caches intermédiaires. Les grandes matrices, images et sorties de segmentation individuelles restent dans la VM.

Une extraction intégrale suivie d'une conversion non compressée des 1 251 cas historiques d'entraînement (quatre modalités float32 et masque uint8) représenterait environ 176,83 GiB sur les hypothèses ci-dessus. La sélection doit précéder la conversion. Le ZIP officiel étant plus volumineux que Drive, une récupération complète à chaque réinitialisation peut entraîner plusieurs transferts de 12,27 GiB. Une copie locale hors ligne autorisée de l'archive ou du sous-ensemble, conservée sur le poste de l'auteur, peut fournir une alternative de récupération si les conditions le permettent. Aucun cache non autorisé ni copie cloud supplémentaire n'est créé.

### Budget Drive de 2,91 GiB

La priorité va aux petits manifestes, configurations, journaux, métriques tabulaires CSV/JSON et figures sélectionnées, puis aux checkpoints nécessaires. Les tailles de modèles seront mesurées lors du smoke test du Jour 13. Pour estimer le budget en amont, prendre deux exemples illustratifs de 5 millions et 30 millions de paramètres. Des poids float32 représentent 4 octets par paramètre. Un état de reprise Adam/AdamW avec deux moments float32 représente approximativement 12 octets par paramètre avant les autres états et buffers.

| Artefact (estimation) | 5 M paramètres | 30 M paramètres |
| --- | ---: | ---: |
| Meilleurs poids (state_dict) | 19,1 MiB | 114,4 MiB |
| Dernier checkpoint de reprise complet | 57,2 MiB | 343,3 MiB |

Conserver le meilleur checkpoint de chaque expérience et le dernier état complet de chaque expérience interrompue ou active. Les cinq meilleurs U-Net légers, deux meilleurs ResNet34 U-Net et un checkpoint complet de 30 M paramètres représenteraient ensemble environ 0,65 GiB selon cet exemple. Si les derniers états de sept expériences étaient tous conservés, le total des meilleurs et derniers états atteindrait environ 1,27 GiB, hors buffers et métadonnées. Une sauvegarde en cours peut transitoirement doubler la taille du dernier état. Un budget prévisionnel d'environ 1,5–2 GiB de checkpoints et petits artefacts paraît envisageable sur les 2,91 GiB observés. Le nombre réel de paramètres, les sorties, les états d'optimiseur et le quota devront être vérifiés avant chaque expérience.

Sauvegarder le checkpoint d'abord dans la VM et vérifier sa lisibilité. Copier vers un fichier temporaire dans le répertoire Drive autorisé, vérifier taille et checksum, puis remplacer le fichier attendu en préservant le dernier état valide jusqu'à la réussite de la copie. En cas de quota insuffisant, réduire les sorties facultatives, exporter les artefacts terminés vers un stockage local autorisé et conserver les checkpoints nécessaires à la reprise. Aucun effacement automatique d'un état valide n'est prévu. Les originaux médicaux, masques et sorties individuelles restent privés et exclus de publication. Réserver GitHub au code et à la documentation, et conserver les figures agrégées essentielles dans Drive.

## Reprise après réinitialisation Colab

1. Relancer la configuration 00 dans un runtime disponible, vérifier ressources, CUDA, imports et espace, puis remonter le Drive privé. Le GPU et les versions peuvent différer entre sessions.
2. Reprendre au commit Git exact enregistré dans la configuration de l'expérience. Restaurer les versions des dépendances nécessaires de façon compatible avec le runtime et vérifier le hash du code avant l'entraînement. La procédure de clonage de 00 utilise main et journalise son SHA. Pour reprendre une expérience ancienne, récupérer explicitement le commit enregistré.
3. Récupérer la même archive/version officielle avec l'accès Synapse individuel valide, comparer le MD5 publié et restaurer le manifeste enregistré. Vérifier les identifiants pseudonymes et les hashes des fichiers, selon les droits applicables. Si une copie du manifeste ne peut pas être conservée sur Drive, la garder dans un stockage local autorisé et reconstruire le split déterministe à partir de la graine et de la source figée.
4. Recréer les dossiers temporaires et réextraire uniquement les FLAIR et masques des patients sélectionnés. Réexécuter la préparation avec le même commit, paramètres et versions. Vérifier le manifeste, la géométrie et la partition patient avant la reprise.
5. Charger le dernier checkpoint valide avec `map_location` adapté au périphérique. Restaurer poids, optimiseur, scheduler, epoch, historique, RNG Python/NumPy/PyTorch/CUDA et état du GradScaler si utilisé. Restaurer également l'état de l'arrêt précoce et celui des générateurs/échantillonneurs qui influencent l'ordre des données. Reprendre à l'époque suivante. Le meilleur poids de validation est conservé indépendamment.
6. Sauvegarder l'état complet à la fin de chaque époque et les meilleurs poids lorsque le Dice de validation s'améliore. Si une session s'arrête au milieu d'une époque, recommencer depuis le dernier état cohérent sauvegardé. Journaliser la nouvelle session, le matériel, les versions et tout changement de configuration.

La reproductibilité à travers des versions ou GPU différents nécessite des contrôles numériques supplémentaires. Les résultats de Colab 00 confirment le fonctionnement CUDA de la session de configuration. Ils ne présument pas des performances d'entraînement.

## Notebooks planifiés

| Notebook | Jour | Objectif |
| --- | --- | --- |
| 00_colab_setup.ipynb | 02 | Configurer le runtime et les chemins, vérifier les versions et ressources. |
| 01_brats_acquisition_eda.ipynb | 03 | Acquérir l'archive versionnée, sélectionner 60 patients, valider NIfTI et produire l'EDA et le manifeste privé. |
| 02_gpu_smoke_test.ipynb | 13 | Vérifier les formes, le débit, la mémoire et un court entraînement. |
| 03_train_baselines.ipynb | 14 | Entraîner E1 et E6. |
| 04_train_preprocessing_experiments.ipynb | 15 | Entraîner E2–E4 et, selon budget, E5/E7. |
| 05_evaluate_and_export.ipynb | 16 | Évaluer E8 et le test gelé, exporter les métriques et figures. |

Chaque notebook importera src/ et enregistrera les résultats réels. Le batch initial restera ajustable après benchmark GPU. L'inférence locale utilisera des poids de confiance, un modèle CPU et `map_location`. La compatibilité du state_dict produit dans Colab avec la version PyTorch CPU sera testée lors de l'implémentation de l'inférence.

Au Jour 02 seul le notebook de configuration a été exécuté. Le Jour 03 fournit le [guide d'acquisition et de reprise](../dataset_acquisition.md) et attend son exécution réelle sur Colab. La préparation, les partitions patient et les entraînements restent prévus ultérieurement.

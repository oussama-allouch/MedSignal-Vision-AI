# Jour 03 — Acquisition BraTS GLI et analyse exploratoire

Le [notebook 01](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/01_brats_acquisition_eda.ipynb) orchestre l'acquisition sur Google Colab et utilise les modules Python réutilisables `src/data/brats_acquisition.py` et `src/data/brats_eda.py`. Le téléchargement est désactivé par défaut. L'acquisition réelle et l'analyse exploratoire attendent l'exécution par l'auteur.

## Source, autorisations et gouvernance

Les métadonnées publiques ont été vérifiées en lecture seule le 21 décembre 2026.

| Champ | Valeur vérifiée |
| --- | --- |
| Dataset | BraTS 2023 Adult Glioma (GLI), entraînement |
| Entité versionnée | [syn51514132.1](https://www.synapse.org/Synapse:syn51514132) |
| Nom | ASNR-MICCAI-BraTS2023-GLI-Challenge-TrainingData.zip |
| Taille | 13 172 616 844 octets, soit 12,27 GiB (affichage Synapse 12,27 GB) |
| MD5 | `1abc1e06776230cc440977e4472dd5e1` |
| Licence | CC BY-NC 4.0 |
| Exigence | BraTS 2023 Post-Challenge Data Access, ID 9606684, version 4 |
| Accès individuel | Compte, acceptation des conditions et permission du fichier confirmés par l'auteur au Jour 02 |

[Métadonnées DRS versionnées](https://repo-prod.prod.sagebase.org/ga4gh/drs/v1/objects/syn51514132.1), [exigence d'accès](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51514132/accessRequirement), [texte officiel des conditions](https://repo-prod.prod.sagebase.org/repo/v1/access_requirement/9606684/wiki/633059).

L'accès déclaré par l'API publique présente une seule exigence de téléchargement individuelle, sans obligation supplémentaire de certification de l'utilisateur ni validation du profil pour cette exigence. L'acceptation des conditions CC BY-NC 4.0 permet la recherche non commerciale, avec attribution et citations scientifiques requises. Les règles Synapse exigent notamment la confidentialité, l'accès individuel et l'absence de redistribution des données contrôlées. L'activité de téléchargement et les informations du profil peuvent être communiquées aux organisateurs sur demande. Les obligations légales et institutionnelles applicables restent à respecter. [Licence](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en), [conditions Synapse](https://docs.synapse.org/synapse-docs/sharing-settings-permissions-and-conditions-for-use).

Les conditions d'accès examinées ne mentionnent aucune interdiction explicite de traitement cloud. Le traitement privé non commercial dans une VM Colab paraît compatible avec ces conditions, sous réserve des obligations applicables. La confirmation explicite des organisateurs concernant Colab n'a pas été obtenue. Avant d'autoriser l'acquisition, l'auteur vérifie que son usage de Colab et de Drive respecte les conditions en vigueur, y compris institutionnelles. La cellule 6 vérifie l'accès authentifié et les éventuelles actions requises. La cellule 7 recontrôle la version de l'exigence et interrompt la progression si les métadonnées ou les conditions déclarées ont changé. [Politique cloud discutée par Synapse](https://www.synapse.org/Synapse:syn5637528/discussion/threadId=1566), [FAQ Colab](https://research.google.com/colaboratory/faq.html).

Respecter les citations et l'attribution à syn51156910 indiquées dans les conditions, en particulier les références GLI 2023, BraTS et MedPerf recensées dans l'[étude du Jour 02](research/brats_dataset.md).

## Configuration scientifique

- FLAIR et segmentation originale, au format NIfTI compressé. L'exemple officiel GLI 2023 utilise `BraTS-GLI-00324-000-t2f.nii.gz` et `BraTS-GLI-00324-000-seg.nii.gz` dans le dossier de l'acquisition. L'inventaire vérifie ces conventions sur les noms effectivement présents et signale tout NIfTI non reconnu.
- Les identifiants racine patient regroupent les acquisitions baseline multiples, par exemple `BraTS-GLI-00324-000` et `BraTS-GLI-00324-001`. Les fichiers d'une paire doivent appartenir au même dossier et à la même acquisition. Pour chaque racine, choisir l'acquisition appariée au suffixe numérique le plus bas, puis trier les racines et échantillonner 60 patients sans remise avec `random.Random(42)`. La sélection complète est enregistrée dans le manifeste privé, assortie de la version, checksum et du SHA Git.
- GLI 2023 utilise les labels entiers 0 (fond), 1, 2 et 3. Le masque binaire Whole Tumor (WT) correspond à l'union 1, 2, 3. Les labels présents seront effectivement comptés et toute autre valeur rejetée. Un masque vide est valide pour l'analyse et signalé dans les statistiques.
- La validation porte sur les 60 paires sélectionnées. Le nombre de patients appariés par noms dans l'archive est distinct du nombre de paires dont le contenu NIfTI a été validé. Une paire invalide est recensée, sans remplacement automatique. Les partitions futures seront 42 entraînement, 9 validation, 9 test par patient. La préparation des coupes 2D axiales et les modèles U-Net léger et U-Net ResNet34 préentraîné ImageNet restent les étapes suivantes.

[Nomenclature officielle](https://www.synapse.org/Synapse:syn51156910/discussion/threadId=11354), [acquisitions multiples](https://www.synapse.org/Synapse:syn51156910/discussion/threadId=10676), [description de GLI 2023 et labels](https://www.synapse.org/Synapse:syn51156910/wiki/622351).

### Mesures produites

Pour chaque paire, NiBabel charge les volumes avec leurs propriétés NIfTI originales. Le pipeline vérifie les dimensions 3D, la concordance des formes, les affines finies et inversibles, le spacing cohérent et les unités spatiales, les intensités finies et l'appartenance des valeurs du masque à {0, 1, 2, 3}. Les archives et NIfTI sélectionnés sont contrôlés par taille, MD5 (archive) et CRC (membres), et restent inchangés sur disque.

Les tableaux sont réorientés en RAS en mémoire, par permutation et inversion d'axes, afin d'identifier anatomiquement les plans axial, coronal, sagittal. La présence d'une géométrie oblique significative déclenche une anomalie à examiner. L'EDA fournit les distributions réelles de formes, de spacing et d'orientation, les statistiques d'intensités par volume (minimum/maximum global, moyenne/écart-type et percentiles 1/99 des voxels non nuls), les comptes de voxels par label et les nombres de coupes axiales. Les coupes FLAIR vides, FLAIR non vides, WT vides, WT positives, ainsi que FLAIR non vides et WT vides sont comptées séparément. Les intensités demeurent dans les unités natives arbitraires de l'IRM.

Le volume WT est calculé par nombre de voxels non nuls × valeur absolue du déterminant de la matrice spatiale 3 × 3 de l'affine, avec conversion de l'unité vers mm³ si elle est connue. Une unité inconnue permet le compte de voxels mais donne un volume physique absent. Les résultats agrégés contiennent notamment minimum, maximum, moyenne, médiane, écart-type et percentiles 5/95. Les visualisations privées utilisent les coupes de surface WT maximale par plan (centre si le masque est vide).

## Stockage et reprise

La session du Jour 02 disposait de 112,54 GiB de disque temporaire, 2,91 GiB libres sur Drive et d'un GPU Tesla T4 (15 360 MiB). Le CPU suffit pour cette acquisition et l'EDA. Les ressources seront remesurées dans la nouvelle session.

| Emplacement | Contenu |
| --- | --- |
| `/content/medsignal_data/raw/` | ZIP officiel complet, environ 12,27 GiB |
| `/content/medsignal_data/selected/` | Seulement 60 paires FLAIR et segmentation en NIfTI compressé |
| `/content/medsignal_data/.synapseCache/` | Cache temporaire du client Synapse |
| `MyDrive/MedSignal-Vision-AI/logs/` | Rapport agrégé JSON |
| `MyDrive/MedSignal-Vision-AI/splits/` | Manifeste privé de sélection, si conservation autorisée |
| GitHub | Code et documentation |

Pour 60 patients, à titre d'estimation avec un volume 240 × 240 × 155, FLAIR float32 et masque uint8, l'équivalent non compressé des deux modalités représente environ 2,49 GiB. Les NIfTI retenus restent compressés et leur taille réelle est mesurée après inventaire. La cellule 8 vérifie une enveloppe de 18,27 GiB (archive + 4 GiB de sélection + 2 GiB de marge), ajustée à l'existence de l'archive, et la cellule 15 vérifie le coût exact des membres à extraire. L'archive complète dépasse largement le quota disponible sur Drive. Les futures données préparées resteront également temporaires. [Budget global et reprise d'entraînement](architecture/execution_strategy.md).

Après une réinitialisation Colab, rouvrir le notebook privé, remonter Drive, restaurer le secret et relancer les contrôles d'accès. Le manifeste privé donne le SHA Git, l'entité versionnée, le MD5, la graine et les identifiants sélectionnés. Pour reproduire une ancienne acquisition, utiliser le commit enregistré (le notebook récupère main par défaut) et les versions rapportées, puis retélécharger la même archive si l'accès est toujours permis. Réexécuter l'inventaire, sélectionner avec la même règle et comparer le nouveau manifeste à celui conservé avant d'utiliser les données. Dans la même VM, le ZIP complet est réutilisé après contrôle MD5 et les NIfTI sélectionnés existants après contrôle CRC/longueur. Conserver l'archive temporaire tant que l'espace est suffisant. Aucun téléchargement sur le poste local n'est nécessaire. Les partitions et checkpoints d'entraînement n'existent pas encore.

## Exécution manuelle dans Google Colab

1. Créer un **Personal Access Token** depuis les paramètres du compte sur [Synapse](https://www.synapse.org/). Se connecter, ouvrir le menu du profil, puis Settings → Personal Access Tokens → Create New Token. Nommer le jeton, par exemple `MedSignal-Colab`, sélectionner les scopes **View** et **Download**, puis créer le jeton et copier sa valeur dans le panneau Secrets de Colab. Le scope Modify est inutile. Le jeton doit rester confidentiel. [Configuration officielle du client](https://docs.synapse.org/synapse-docs/client-configuration).
2. Ouvrir le [notebook 01 sur Colab](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/01_brats_acquisition_eda.ipynb). Enregistrer une copie dans un Drive privé, vérifier ses paramètres de partage et garder l'option d'omission des sorties à la sauvegarde. Connecter un runtime (CPU ou GPU).
3. Dans la barre latérale de Colab, ouvrir **Secrets** (icône clé), choisir **Ajouter un secret**, nommer exactement `SYNAPSE_AUTH_TOKEN`, coller la valeur du jeton dans le champ secret et activer l'accès au notebook. Le client reçoit le jeton en mémoire; aucun fichier de credentials n'est requis.
4. Exécuter les cellules 1 à 8, dans l'ordre. Contrôler les résultats. Si les conditions, les permissions ou le runtime sont incompatibles, résoudre le problème avant de poursuivre.
5. En cellule 9, après la vérification des conditions de traitement privé applicables, remplacer `ACQUIRE_BRATS = False` par `ACQUIRE_BRATS = True` pour autoriser l'acquisition. Conserver `SAVE_PRIVATE_MANIFEST = True` si la conservation du manifeste sur Drive privé est permise; sinon choisir False pour le garder temporairement dans la VM. Exécuter la cellule 9, puis les cellules 10 à 23 une à une. Le téléchargement peut être long.

| Cellule | Action | Résultat attendu après exécution |
| ---: | --- | --- |
| 1 | Environnement | Python, système, GPU éventuel |
| 2 | Drive | Montage et répertoires privés disponibles |
| 3 | Git | SHA identique à origin/main |
| 4 | Dépendances | Versions importées, versions protégées inchangées |
| 5 | Authentification | Succès du login sans affichage du jeton |
| 6 | Accès | Version 1, can_download true, aucune action requise |
| 7 | Métadonnées | Nom, 13 172 616 844 octets, MD5 et exigence 9606684 v4 |
| 8 | Espace | Quotas actualisés et marge suffisante |
| 9 | Autorisation | False par défaut, True uniquement après décision de l'auteur |
| 10 | Acquisition | Archive officielle dans raw/ ou fichier temporaire préexistant |
| 11 | Intégrité | Taille et MD5 conformes |
| 12 | Inventaire | Nombre de membres ZIP et suffixes observés |
| 13 | Appariement | Nombre réel de patients appariés et anomalies |
| 14 | Sélection | 60 racines distinctes, graine 42, taille exacte des membres |
| 15 | Extraction | 120 fichiers attendus, taille réelle, intégrité vérifiée |
| 16 | NIfTI | Exemple lisible si disponible |
| 17 | Validation | Nombre de paires validées, erreurs réelles recensées |
| 18 | EDA | Distributions et comptes agrégés réels |
| 19 | Plans | IRM orthogonales affichées en privé |
| 20 | Masques | IRM, WT binaire et overlays privés |
| 21 | Volumes | Statistiques et histogramme WT |
| 22 | Persistance | Rapport et manifeste privé (selon option et permissions) |
| 23 | Bilan | Statut, contrôles en attente et chemin du rapport JSON final |

Le notebook installe uniquement les exigences manquantes, en protégeant les versions déjà présentes de NumPy, SciPy, PyTorch, Torchvision, Torchaudio, NiBabel, Matplotlib et des fournisseurs OpenCV connus. `requirements-acquisition.txt` ajoute notamment SynapseClient 4.15.0, dont les métadonnées déclarent Python >=3.11 et <3.16. Le runtime Python 3.13.18 du Jour 02 est compris dans cette plage. L'installation et les imports réels de cette étape seront vérifiés en cellule 4. OpenCV est inutile pour cette étape et son conflit de distributions reste documenté au [Jour 02](colab_setup.md#audit-des-distributions-opencv). [Métadonnées PyPI](https://pypi.org/project/synapseclient/4.15.0/).

## Rapport à transmettre

La cellule 23 affiche le chemin exact du fichier agrégé `MyDrive/MedSignal-Vision-AI/logs/day_03_acquisition_<horodatage UTC>.json`. Ouvrir le Drive privé ou le panneau fichiers Colab, naviguer dans ce dossier, télécharger le JSON et le transmettre pour revue. Si le montage échoue, le rapport de diagnostic reste dans `/content/medsignal_data/logs/`; le récupérer avant la fermeture de la session.

Le statut `ready_for_review` exige 60 paires validées, l'intégrité vérifiée, l'analyse et les visualisations réussies et la génération des rapports. Avec l'autorisation désactivée, le statut est `awaiting_acquisition` après précontrôles réussis. Un contrôle échoué ou une sélection non entièrement validée produit `needs_attention`. Les valeurs affichées ci-dessus sont les critères attendus; les nombres d'images, les intensités, les labels observés et les volumes réels restent inconnus jusqu'à l'exécution.

Le fichier `day_03_private_manifest_<horodatage UTC>.json` comporte des identifiants pseudonymes et les anomalies individuelles. Le conserver dans le stockage privé autorisé. Effacer les sorties d'IRM et de masques de toute copie de notebook destinée au partage, et garder le notebook source GitHub sans sorties. Ne publier aucun original, masque, manifeste individuel, identifiant Synapse personnel ni jeton.

Les contrôles de l'implémentation locale ont réussi sur des fixtures synthétiques (28 tests pytest, Ruff et validation nbformat). **État du Jour 03** — implémentation prête pour exécution Colab. Aucun téléchargement réel, aucune mesure EDA de BraTS et aucun entraînement réalisés localement.

# Étude et choix du dataset BraTS

**Auteur** — Oussama Allouch · **Date de vérification** — 20 décembre 2026.

## Décision actuelle

BraTS 2021 (tâche 1, segmentation, cohorte d'entraînement annotée) est le meilleur candidat parmi les éditions 2020 et 2021 sur les plans scientifique et documentaire. L'archive TCIA identifie précisément son DOI, ses conditions CC BY 4.0, sa géométrie et ses identifiants de cas. Elle offre un ensemble plus vaste pour l'extension future du projet.

**Blocage d'accès observé.** La page de téléchargement officielle mène à un paquet Aspera dont le contenu est indisponible lors de la vérification du 20/12/2026. Le portail CBICA IPP affiche un avis de fermeture et Synapse indique que les éditions 2018–2021 ne sont plus hébergées. Aucun accès effectif aux fichiers du dataset n'est donc confirmé. L'édition 2021 reste la préférence scientifique, sous réserve de rétablissement de l'accès officiel.

La recommandation pratique pour débloquer le projet est **BraTS 2023 Adult Glioma (BraTS-GLI)**, proposée par l'équipe Synapse pour accéder aux données des anciennes éditions avec un changement d'étiquetage. Avant de l'adopter, obtenir l'accord explicite de l'auteur, accepter et relire les conditions de cette distribution, puis confirmer son accès et son utilisation via Drive/Colab. Aucun changement de dataset ni téléchargement n'a été réalisé.

## Comparaison des versions

| Critère | BraTS 2020 | BraTS 2021 |
| --- | --- | --- |
| Organisateurs / tâche | MICCAI, segmentation de gliomes | RSNA-ASNR-MICCAI, Task 1 segmentation et Task 2 MGMT |
| Taille des cohortes du challenge | 369 entraînement, 125 validation, 166 test (660 cas) | 1 251 entraînement annoté, 219 validation, test privé. Le manuscrit v2 indique 570 test, 2 040 au total. Le site CBICA annonce 2 000 cas au total. |
| Modalités de segmentation | T1, T1ce/T1Gd, T2, FLAIR | T1, T1ce/T1Gd, T2, FLAIR |
| Format | NIfTI compressé `.nii.gz` | NIfTI compressé `.nii.gz` pour Task 1 |
| Géométrie nominale | 240 × 240 × 155 voxels, 1 mm isotrope | 240 × 240 × 155 voxels, 1 mm isotrope |
| Annotations de segmentation | Valeurs 0, 1, 2, 4 | Valeurs 0, 1, 2, 4 |
| Accès historique | Demande CBICA IPP avec compte approuvé | Compte Synapse + formulaire Task 1 |
| Distribution officielle actuelle | IPP déprécié, renvoi vers Synapse | TCIA DOI 10.7937/jc8x-9874, paquet actuellement indisponible |
| Taille de téléchargement | Taille compressée non vérifiable auprès de l'ancien portail | Paquet TCIA 142 Go (deux tâches, 1 480 sujets déclarés), composante NIfTI de segmentation environ 12 Go selon la description détaillée |
| Licence / attribution | Conditions d'utilisation publiées par CBICA, citations obligatoires. Licence CC spécifique non établie par cette page. | Conditions du challenge avec citations. Distribution publique TCIA de Task 1/2 sous CC BY 4.0, obligations TCIA. |

Les nombres décrivent les cohortes historiques ou le paquet référencé. Le manifeste réel, une fois accessible, établira les effectifs effectivement présents. Notre partition interne sera réalisée sur la cohorte annotée d'entraînement, car les annotations des cohortes de validation et de test du challenge ne sont pas distribuées publiquement. Sources primaires des effectifs et des divergences — [Baid et al., 2021, tableau I (version 2)](https://arxiv.org/html/2107.02314v2), [CBICA BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/data.html), [CBICA BraTS 2021](https://www.med.upenn.edu/cbica/brats2021/) et [fiche TCIA](https://wiki.cancerimagingarchive.net/display/DOI/RSNA-ASNR-MICCAI-BraTS-2021).

## Accès, inscription et observations réelles

### BraTS 2020

- [Page officielle des données](https://www.med.upenn.edu/cbica/brats2020/data.html).
- La procédure historique demandait de créer un compte IPP, attendre la vérification manuelle (3 à 4 jours annoncés), soumettre la demande BraTS'20, puis récupérer les liens dans le fichier de résultat. [Procédure historique de demande](https://www.med.upenn.edu/cbica/brats2020/registration.html).
- Le portail IPP, consulté dans un navigateur le 20/12/2026, affiche un avis de dépréciation qui redirige vers Synapse BraTS. Par conséquent, la procédure historique ne peut pas être considérée comme fonctionnelle. [Portail IPP](https://ipp.cbica.upenn.edu/), [Synapse BraTS](https://synapse.org/brats).
- Une demande de lien officiel actuel peut être adressée par l'auteur à brats2020@cbica.upenn.edu si cette édition doit être conservée. [Support BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/registration.html).

### BraTS 2021

- La segmentation utilisait Synapse syn25829067 avec inscription et formulaire. Le challenge Kaggle concernait la classification MGMT. [Site officiel CBICA](https://www.med.upenn.edu/cbica/brats2021/) (sections Data et Registration), [Synapse syn25829067](https://www.synapse.org/Synapse:syn25829067).
- L'équipe Synapse explique que les données 2018–2021 ne sont plus hébergées et indique la piste BraTS 2023. [Message sur le forum officiel Synapse](https://www.synapse.org/Synapse:syn25829067/discussion/threadId=12691).
- Le lien Download de la table Data Access de l'archive TCIA ouvre le paquet IBM Aspera. La table présente le téléchargement public sous CC BY 4.0. Pour la voie publique TCIA, l'inscription n'est généralement pas nécessaire. [Archive TCIA officielle, DOI 10.7937/jc8x-9874](https://wiki.cancerimagingarchive.net/display/DOI/RSNA-ASNR-MICCAI-BraTS-2021), [politique actuelle](https://www.cancerimagingarchive.net/data-usage-policies-and-restrictions/).
- Lors de la vérification du paquet RSNA-ASNR-MICCAI-BraTS-2021 le 20/12/2026, la page Aspera indiquait environ 407 245 fichiers et la description historique de 142 Go, avec les mentions « Files on server: No » et « Package content is not available ». Aucune donnée téléchargée. L'état du paquet peut évoluer.
- Le contenu des collections DICOM sources est distinct. Certaines acquisitions originales sont sous [accès contrôlé NIH](https://www.cancerimagingarchive.net/nih-controlled-data-access-policy/), notamment à cause du risque de reconstruction faciale. Leur accès suit la procédure dbGaP/CRDC actuelle. Elles ne font pas partie du projet.

Si le paquet TCIA redevient disponible, vérifier dans son interface la possibilité de sélectionner les fichiers NIfTI Task 1 annotés avant toute récupération. La [documentation IBM Faspex](https://download4.boulder.ibm.com/sar/CMA/OSA/0c8mr/0/IBM_Aspera_Faspex_5.0_Guide.pdf) décrit le téléchargement de fichiers particuliers à partir des détails d'un paquet. Cette possibilité n'a pas pu être testée sur le paquet BraTS indisponible.

### Piste officielle à soumettre à l'auteur

Le dossier BraTS 2023 GLI contient une entrée officielle pour le ZIP d'entraînement annoté syn51514132. Les métadonnées publiques de l'entité Synapse confirment le nom ASNR-MICCAI-BraTS2023-GLI-Challenge-TrainingData.zip, version 1. [Dossier BraTS 2023 GLI](https://www.synapse.org/Synapse:syn51514105), [ZIP d'entraînement annoté](https://www.synapse.org/Synapse:syn51514132).

Selon la procédure publiée, créer un compte Synapse, accéder au dossier Data, cliquer sur Request to Download, lire et accepter les conditions. La page Data Access/Download (mise à jour le 05/11/2026) a été vérifiée via son API de wiki publique. Elle confirme l'accès à tous les utilisateurs inscrits qui acceptent les conditions post-challenge sous CC BY-NC 4.0. L'accès effectif au ZIP requiert cette acceptation. Sa taille compressée n'est pas certifiée ici. [Dossier Data](https://www.synapse.org/Synapse:syn64952532), [conditions officielles](https://www.synapse.org/Synapse:syn51156910/wiki/627000), [API de wiki publique](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51156910/wiki/627000).

Le forum officiel précise le changement de label ET de 4 à 3 et fournit un [fichier de correspondance](https://www.synapse.org/Synapse:syn51615438). Il documente aussi les acquisitions supplémentaires de certains patients ([discussion officielle](https://www.synapse.org/Synapse:syn51156910/discussion/threadId=10676)). Si l'auteur choisit cette voie, il faudra vérifier les conditions, les noms, les labels et les groupes patient de cette édition. Le remplacement de version devra être enregistré dans le protocole.

## Licence, redistribution et traitement dans le cloud

**BraTS 2020** — CBICA autorise un usage avec les références demandées sur la [page d'inscription](https://www.med.upenn.edu/cbica/brats2020/registration.html). Cette déclaration ne précise pas les modalités de redistribution des fichiers, ni une autorisation explicite pour Google Drive/Colab. Les conditions liées à la nouvelle voie d'accès devront être vérifiées avant tout transfert.

**BraTS 2021 via TCIA** — Le paquet public du challenge est indiqué sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cette licence permet la reproduction, l'adaptation et le partage avec attribution, lien de licence et indication des changements. La [politique TCIA du 08/12/2026](https://www.cancerimagingarchive.net/data-usage-policies-and-restrictions/) précise les conditions de recherche, de confidentialité, de licences et d'hébergement des données publiques. D'après ces textes, une copie privée des NIfTI publics et leur calcul dans un runtime Colab sont compatibles avec la licence, sous réserve des conditions propres aux fichiers, des obligations applicables de protection des données et des règles de l'établissement. Aucune validation spécifique à Google Drive/Colab par les organisateurs n'a été trouvée. Cette analyse porte sur le paquet public CC BY, dont l'accès demeure bloqué.

**BraTS 2023 via Synapse** — Les [conditions post-challenge](https://www.synapse.org/Synapse:syn51156910/wiki/627000) imposent la licence [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/), l'usage non commercial et les citations demandées, ainsi qu'une mention du projet Synapse syn51156910. Elles ne précisent pas Google Drive ou Colab. La licence permet la copie et l'adaptation à des fins non commerciales avec attribution. La [documentation générale Synapse](https://docs.synapse.org/synapse-docs/sharing-settings-permissions-and-conditions-for-use) interdit de redistribuer ou partager les données à accès contrôlé, et exige que chaque utilisateur accepte individuellement les conditions. Le transfert privé vers un prestataire cloud doit rester conforme à ces conditions et être confirmé si leur application à ce prestataire est ambiguë. Aucun transfert de données vers Google n'est prévu aujourd'hui. Citer le manuscrit phare, les publications GLI indiquées et Karargyris et al., *Federated benchmarking of medical artificial intelligence with MedPerf* (2023), [DOI : 10.1038/s42256-023-00652-2](https://doi.org/10.1038/s42256-023-00652-2), si cette version est autorisée.

Pour notre projet, conserver les fichiers autorisés dans un dossier Drive privé, séparer le code des données, exclure les données et masques de GitHub, préserver les avis de licence, documenter la provenance et les transformations, et éviter toute tentative d'identification des participants. Les données originales DICOM contrôlées restent exclues. Les captures réelles ou artefacts publiés ultérieurement devront respecter la licence de l'édition retenue.

## Modalité initiale et annotations

Les quatre séquences apportent des informations complémentaires. FLAIR (Fluid-Attenuated Inversion Recovery) réduit le signal du liquide céphalorachidien dans une image pondérée T2, ce qui facilite la visualisation de certaines anomalies hyperintenses, notamment la région périlésionnelle. L'hyperintensité peut avoir d'autres causes. Elle ne constitue pas à elle seule une annotation tumorale. Voir [Clinician’s guide to the basic principles of MRI](https://academic.oup.com/pmj/article/99/1174/894/7148067).

Les éditions 2020/2021 utilisent des volumes multi-institutionnels préopératoires alignés sur un espace anatomique commun, rééchantillonnés à 1 mm isotrope et débarrassés du crâne. Les régions ont été annotées et vérifiées par des experts. Les identifiants pseudonymisés du cas et les noms de fichiers permettent d'associer image et masque. Les sources CBICA et TCIA documentent des correspondances avec certaines collections sources. Le découpage patient utilisera les identifiants du dataset officiel et vérifiera les doublons.

| Label 2020/2021 | Signification |
| --- | --- |
| 0 | Arrière-plan et tissu hors des régions annotées |
| 1 | Noyau nécrotique / non rehaussé (NCR/NET dans la nomenclature 2020) |
| 2 | Région périlésionnelle œdémateuse / infiltrée (ED) |
| 4 | Tumeur rehaussée par le contraste (ET) |

Sources — [description BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/data.html) et [description BraTS 2021 sur TCIA](https://wiki.cancerimagingarchive.net/display/DOI/RSNA-ASNR-MICCAI-BraTS-2021).

Le masque binaire Whole Tumor (WT) combine les régions 1, 2 et 4. Pour une annotation entière `L(x, y, z)`, fixer `WT = 1` si le label appartient à l'ensemble {1, 2, 4}, et `WT = 0` si le label est 0. Les labels inattendus doivent être signalés avant la conversion. L'objectif du modèle sera la segmentation binaire WT à partir du seul FLAIR. La perte d'information entre régions tumorales et les limites anatomiques propres au FLAIR seront discutées.

## NIfTI et protocole de préparation prévu

NIfTI associe un tableau volumique à un en-tête et à une matrice affine qui situe les voxels dans un espace de référence. Le format `.nii.gz` conserve ces métadonnées tout en compressant le fichier. La géométrie et l'orientation doivent être inspectées et comparées entre image et annotation avant d'extraire les coupes axiales (NiBabel, [coordonnées et affines](https://nipy.org/nibabel/coordinate_systems.html), [images NIfTI](https://nipy.org/nibabel/nifti_images.html)).

Après accès autorisé, sélectionner environ 60 patients annotés (objectif extensible à 100), conserver la modalité FLAIR et son masque, découper les volumes axialement, documenter orientation, affine, résolution, redimensionnement 192 × 192 et méthode d'interpolation (voisin le plus proche pour les masques). Les partitions figées de 42/9/9 patients (70/15/15 %) seront produites avec une graine enregistrée, sans chevauchement patient. Conserver les coupes cérébrales négatives et positives. L'exclusion des coupes entièrement vides sera fondée sur les intensités de l'image.

### Budget de stockage

Un volume de 240 × 240 × 155 contient 8 928 000 voxels. Une représentation non compressée float32 du FLAIR et uint8 du masque nécessite 44 640 000 octets par cas, soit environ 2,68 Go pour 60 cas ou 4,46 Go pour 100 cas. Ce sont des estimations calculées, indépendantes de la taille réelle des fichiers NIfTI compressés. Pour 369 cas avec quatre volumes float32 et un masque uint8, la même hypothèse donnerait environ 56 Go non compressés. La taille réelle de téléchargement BraTS 2020 n'a pas pu être vérifiée.

L'offre Google standard de 15 Go est partagée avec les autres services du compte ([Google Drive](https://support.google.com/drive/answer/9312312)). Réserver de l'espace pour les sorties, les checkpoints et une éventuelle archive temporaire. Le rapport Colab mesure l'espace disponible. Le téléchargement intégral des deux tâches BraTS 2021 dépasserait cette capacité.

## Références à citer

- Baid U., Ghodasara S., Mohan S., et al. (2023). *RSNA-ASNR-MICCAI-BraTS-2021 Dataset*. The Cancer Imaging Archive. [DOI : 10.7937/jc8x-9874](https://doi.org/10.7937/jc8x-9874).
- Baid U., et al. (2021). *The RSNA-ASNR-MICCAI BraTS 2021 Benchmark on Brain Tumor Segmentation and Radiogenomic Classification*. [arXiv:2107.02314](https://arxiv.org/abs/2107.02314).
- Menze B. H., et al. (2015). *The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS)*. IEEE TMI, 34(10), 1993–2024. [DOI : 10.1109/TMI.2014.2377694](https://doi.org/10.1109/TMI.2014.2377694).
- Bakas S., et al. (2017). *Advancing The Cancer Genome Atlas glioma MRI collections with expert segmentation labels and radiomic features*. Scientific Data, 4, 170117. [DOI : 10.1038/sdata.2017.117](https://doi.org/10.1038/sdata.2017.117).
- Bakas S., et al. (2018). *Identifying the Best Machine Learning Algorithms for Brain Tumor Segmentation, Progression Assessment, and Overall Survival Prediction in the BRATS Challenge*. [arXiv:1811.02629](https://arxiv.org/abs/1811.02629).

TCIA demande également de créditer le TCGA Research Network et le projet BraTS/Synapse syn25829067. Consulter la section Citations de la fiche dataset pour les mentions exactes et les citations des collections correspondantes avant publication des résultats.

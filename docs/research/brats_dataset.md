# Étude et choix du dataset BraTS

**Auteur** — Oussama Allouch · **Date de vérification et décision** — 20 décembre 2026.

## Décision actuelle

**BraTS 2023 Adult Glioma (BraTS-GLI), version 1 de l'archive d'entraînement syn51514132**, est l'édition retenue par l'auteur le 20/12/2026. L'auteur confirme avoir créé son compte Synapse, accepté les conditions d'utilisation complètes et obtenu la permission de téléchargement du dossier et de l'archive précise. La cohorte 2023 conserve la pertinence scientifique de BraTS 2021 pour les gliomes adultes, avec une nomenclature d'annotations mise à jour.

Les voies historiques BraTS 2020/2021 sont documentées ci-dessous. Le portail IPP est déprécié, Synapse a interrompu l'hébergement des éditions 2018–2021 et le paquet TCIA de 2021 était indisponible lors de la vérification initiale.

L'identité officielle du fichier GLI 2023, sa version, sa taille et les conditions de téléchargement ont été confirmées par les métadonnées publiques Synapse. La permission de téléchargement individuelle est confirmée par l'auteur. Le traitement privé non commercial dans Colab paraît compatible avec les conditions examinées, sous réserve des obligations applicables, et aucune confirmation explicite spécifique à Colab par les organisateurs n'a été obtenue. Les tâches techniques du Jour 02 sont terminées. **Aucune donnée BraTS n'a été téléchargée.**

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

### Édition préférée approuvée — BraTS 2023 Adult Glioma

| Métadonnée officielle | Valeur vérifiée le 20/12/2026 |
| --- | --- |
| Projet | BraTS 2023 Challenge, syn51156910 |
| Dossier | BraTS-GLI, syn51514105 |
| Fichier | ASNR-MICCAI-BraTS2023-GLI-Challenge-TrainingData.zip |
| Entité et version | syn51514132.1 |
| Taille compressée | 13 172 616 844 octets (13,17 Go, 12,27 GiB). Interface Synapse observée par l'auteur : 12.27 GB. |
| MD5 publié | `1abc1e06776230cc440977e4472dd5e1` |
| Exigence d'accès | BraTS 2023 Post-Challenge Data Access, ID 9606684, version 4 |
| Type d'exigence | SelfSignAccessRequirement (acceptation individuelle), certification et profil validé non requis selon les métadonnées |
| Licence | CC BY-NC 4.0, usage non commercial et citations requises |
| Accès individuel | Compte créé, conditions acceptées, dossier et fichier déverrouillés (confirmation de l'auteur) |

Sources — [archive officielle](https://www.synapse.org/Synapse:syn51514132), [métadonnées de version](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51514132/version/1), [métadonnées DRS de taille et checksum](https://repo-prod.prod.sagebase.org/ga4gh/drs/v1/objects/syn51514132.1), [exigence d'accès](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51514132/accessRequirement).

La page Data Access/Download, mise à jour le 05/11/2026, confirme l'accès aux utilisateurs inscrits acceptant les conditions post-challenge. Une vérification publique en lecture seule a identifié l'exigence d'accès ID 9606684, version 4, dont l'acceptation est individuelle. La nouvelle lecture de l'API renvoie une seule exigence de téléchargement pour cette archive, sans certification de l'utilisateur ni validation du profil imposées par cette exigence. Le texte exact (wiki 633059) confirme CC BY-NC, l'attribution obligatoire et le partage éventuel de l'activité de téléchargement et des informations du profil Synapse avec les organisateurs. [Exigence d'accès](https://repo-prod.prod.sagebase.org/repo/v1/entity/syn51514132/accessRequirement), [conditions officielles](https://www.synapse.org/Synapse:syn51156910/wiki/627000), [texte de l'exigence individuelle](https://repo-prod.prod.sagebase.org/repo/v1/access_requirement/9606684/wiki/633059).

Le 20/12/2026, l'auteur a confirmé que son compte est créé, les conditions affichées ont été intégralement relues et acceptées, et l'interface affiche la permission de télécharger le dossier Data et le fichier syn51514132 v1. La taille affichée de 12.27 GB concorde avec les 12,27 GiB calculés à partir des octets officiels. Il s'agit d'une confirmation obtenue depuis son compte authentifié. La consultation des métadonnées publiques a été réalisée indépendamment, sans jeton, sans connexion au compte de l'auteur et sans télécharger l'archive. [Dossier Data](https://www.synapse.org/Synapse:syn64952532).

La page officielle GLI décrit 1 470 patients et 5 880 volumes pour les cohortes d'entraînement et de validation réunies. Les 1 251 cas d'entraînement historiquement associés à BraTS 2021 constituent un repère, à confirmer dans l'archive 2023 et à dédupliquer par identifiant patient. La page indique également une version ultérieure dans BraTS 2025. Le projet fixe l'archive GLI 2023 v1 approuvée afin de préserver une provenance reproductible. [Wiki Adult Glioma](https://www.synapse.org/Synapse:syn51156910/wiki/622351), [manuscrit BraTS 2021](https://arxiv.org/html/2107.02314v2).

Le forum officiel documente le suffixe `-seg.nii.gz` pour les masques et `-t2f.nii.gz` pour FLAIR. Certains patients possèdent plusieurs acquisitions baseline, identifiées par les suffixes `-000`, `-001`. Regrouper toutes les acquisitions appartenant à la même racine patient (par exemple `BraTS-GLI-00324`) avant tout split. Pour le sous-ensemble initial, privilégier une acquisition annotée par patient, `-000` lorsqu'elle est disponible, selon une règle déterministe consignée au Jour 03. [Exemple officiel de fichiers annotés](https://www.synapse.org/Synapse:syn51156910/discussion/threadId=11354), [acquisitions supplémentaires](https://www.synapse.org/Synapse:syn51156910/discussion/threadId=10676), [mapping](https://www.synapse.org/Synapse:syn51615438).

## Licence, redistribution et traitement dans le cloud

**BraTS 2020** — CBICA autorise un usage avec les références demandées sur la [page d'inscription](https://www.med.upenn.edu/cbica/brats2020/registration.html). Cette déclaration ne précise pas les modalités de redistribution des fichiers, ni une autorisation explicite pour Google Drive/Colab. Les conditions liées à la nouvelle voie d'accès devront être vérifiées avant tout transfert.

**BraTS 2021 via TCIA** — Le paquet public du challenge est indiqué sous [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Cette licence permet la reproduction, l'adaptation et le partage avec attribution, lien de licence et indication des changements. La [politique TCIA du 08/12/2026](https://www.cancerimagingarchive.net/data-usage-policies-and-restrictions/) précise les conditions de recherche, de confidentialité, de licences et d'hébergement des données publiques. D'après ces textes, une copie privée des NIfTI publics et leur calcul dans un runtime Colab sont compatibles avec la licence, sous réserve des conditions propres aux fichiers, des obligations applicables de protection des données et des règles de l'établissement. Aucune validation spécifique à Google Drive/Colab par les organisateurs n'a été trouvée. Cette analyse porte sur le paquet public CC BY, dont l'accès demeure bloqué.

**BraTS 2023 via Synapse** — L'exigence d'accès individuelle et la page du projet imposent CC BY-NC 4.0, l'usage non commercial, les citations et l'attribution à syn51156910. La licence autorise la reproduction et l'adaptation à des fins non commerciales avec attribution. Le projet respecte cette finalité académique. Les conditions générales de Synapse exigent une acceptation individuelle et interdisent la redistribution des données à accès contrôlé. [Exigence officielle](https://repo-prod.prod.sagebase.org/repo/v1/access_requirement/9606684/wiki/633059), [texte CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/legalcode.en), [conditions de partage Synapse](https://docs.synapse.org/synapse-docs/sharing-settings-permissions-and-conditions-for-use).

**Traitement dans Colab et stockage Drive** — L'auteur confirme qu'aucune restriction explicite relative au cloud n'a été trouvée dans les conditions complètes affichées et acceptées sur Synapse. La relecture indépendante du texte de l'exigence 9606684 aboutit au même constat. La licence autorise la copie et l'adaptation non commerciales. Le traitement dans une VM Colab privée, sans partage des fichiers et exclusivement pour la recherche académique, paraît compatible avec ces conditions et la stratégie proposée. Cette appréciation ne constitue pas une autorisation explicite de Colab par les organisateurs, laquelle n'a pas été obtenue. Synapse rappelle que l'utilisateur reste responsable du traitement sur un fournisseur cloud, selon les conditions applicables. La conservation des manifestes dérivés, poids et résultats sur un Drive privé doit également respecter ces conditions. [Texte de l'exigence individuelle](https://repo-prod.prod.sagebase.org/repo/v1/access_requirement/9606684/wiki/633059), [discussion Synapse sur les fournisseurs cloud](https://www.synapse.org/Synapse:syn5637528/discussion/threadId=1566), [confidentialité et durée de vie des runtimes Colab](https://research.google.com/colaboratory/faq.html).

### Conditions complémentaires de Synapse

- Utiliser son propre compte et respecter les conditions générales, la politique de confidentialité et les conditions spécifiques du dataset. Chaque utilisateur doit disposer de son propre accès. La documentation Synapse sur les données à accès contrôlé interdit leur redistribution et leur partage, y compris avec un collaborateur qui souhaiterait les utiliser sans accepter lui-même les conditions. Les termes généraux exigent la citation de la source pour les résultats et proscrivent l'identification des participants. [Conditions de partage et d'utilisation](https://docs.synapse.org/synapse-docs/sharing-settings-permissions-and-conditions-for-use), [types d'accès](https://docs.synapse.org/synapse-docs/data-access-types), [conditions générales et section Restrictions](https://s3.amazonaws.com/static.synapse.org/governance/SageBionetworksSynapseTermsandConditionsofUse.pdf).
- Respecter les obligations applicables de confidentialité, de protection des données et les règles de l'établissement. La procédure générale Synapse prévoit des conditions spécifiques distinctes selon le dataset, ainsi que la possibilité de demandes de rapport ou de contrôle. L'exigence publique de cette archive GLI ne fait apparaître ni approbation ACT ou éthique préalable supplémentaire, ni certificat séparé. Cela ne dispense pas des obligations institutionnelles et légales qui s'appliquent à l'étude. [Synapse Commons Data Use Procedure](https://s3.amazonaws.com/static.synapse.org/governance/SynapseCommonsDataUseProcedure.pdf).
- Utiliser un notebook et un runtime privés. Google indique que les VM Colab sont propres au compte et que les sorties des notebooks sont partagées si le notebook est partagé. Éviter toute sortie de cellule contenant des images, masques ou données patient dans les notebooks publiés. [FAQ Colab](https://research.google.com/colaboratory/faq.html).
- Pour l'authentification programmatique future, conserver un token Synapse individuel dans Colab Secrets sous le nom `SYNAPSE_AUTH_TOKEN`, avec uniquement les droits view et download nécessaires. Lire le secret dans la session autorisée via `google.colab.userdata.get` sans l'afficher. Exclure jetons, fichiers de configuration d'authentification, liens signés et en-têtes d'accès de Git, Drive, journaux et messages. [Configuration du client Synapse](https://docs.synapse.org/synapse-docs/client-configuration).

Le projet doit citer le manuscrit phare, les références GLI requises et Karargyris et al., *Federated benchmarking of medical artificial intelligence with MedPerf* (2023). [DOI 10.1038/s42256-023-00652-2](https://doi.org/10.1038/s42256-023-00652-2), [conditions et citations BraTS 2023](https://www.synapse.org/Synapse:syn51156910/wiki/627000).

La mention d'attribution requise dans les publications est la suivante.

> Data used in this publication were obtained as part of the Brain Tumor Segmentation (BraTS) Challenge project through Synapse ID: syn51156910.

[Texte officiel de l'attribution](https://repo-prod.prod.sagebase.org/repo/v1/access_requirement/9606684/wiki/633059).

### Clarification facultative sur le cloud

Si une clarification explicite des organisateurs est souhaitée ou qu'une condition supplémentaire apparaît lors de l'acquisition, l'auteur peut adresser la question suivante via le [forum officiel BraTS 2023](https://www.synapse.org/Synapse:syn51156910/discussion). Aucun message n'a été envoyé.

> I am conducting non-commercial academic research at FST Tangier using the official BraTS 2023 Adult Glioma training dataset syn51514132, version 1. After individually accepting the post-challenge terms, may I download and temporarily process the dataset in a private Google Colab VM, retain only permitted checkpoints, split manifests, aggregate metrics, figures and logs in a private Google Drive, and use the resulting model for local academic CPU inference? The raw and processed patient images would remain in temporary Colab storage and would never be shared. Could you confirm whether this workflow is permitted and specify any applicable storage, retention or artifact-sharing conditions?

Pour notre projet, conserver les données autorisées uniquement dans l'espace de travail temporaire Colab et réserver le Drive privé aux checkpoints, métriques, journaux et autres artefacts essentiels autorisés pour la reprise. Réserver GitHub au code source et à la documentation, sans publication des IRM originales ni des masques, ni données individuelles ou artefacts médicaux dérivés. Préserver les avis de licence et documenter la provenance et les transformations. Les résultats agrégés peuvent être décrits dans la documentation dans le respect des conditions de la distribution.

## Modalité initiale et annotations

Les quatre séquences apportent des informations complémentaires. FLAIR (Fluid-Attenuated Inversion Recovery) réduit le signal du liquide céphalorachidien dans une image pondérée T2, ce qui facilite la visualisation de certaines anomalies hyperintenses, notamment la région périlésionnelle. L'hyperintensité peut avoir d'autres causes. Elle ne constitue pas à elle seule une annotation tumorale. Voir [Clinician’s guide to the basic principles of MRI](https://academic.oup.com/pmj/article/99/1174/894/7148067).

Les éditions 2020/2021 utilisent des volumes multi-institutionnels préopératoires alignés sur un espace anatomique commun, rééchantillonnés à 1 mm isotrope et débarrassés du crâne. Les régions ont été annotées et vérifiées par des experts. Les identifiants pseudonymisés du cas et les noms de fichiers permettent d'associer image et masque. Les sources CBICA et TCIA documentent des correspondances avec certaines collections sources. Le découpage patient utilisera les identifiants du dataset officiel et vérifiera les doublons.

| Label 2020/2021 | Label GLI 2023 | Signification |
| --- | --- | --- |
| 0 | 0 | Arrière-plan et tissu hors des régions annotées |
| 1 | 1 | Noyau nécrotique / non rehaussé (NCR/NET dans la nomenclature 2020) |
| 2 | 2 | Région périlésionnelle œdémateuse / infiltrée (ED) |
| 4 | 3 | Tumeur rehaussée par le contraste (ET) |

Sources — [description BraTS 2020](https://www.med.upenn.edu/cbica/brats2020/data.html), [description BraTS 2021 sur TCIA](https://wiki.cancerimagingarchive.net/display/DOI/RSNA-ASNR-MICCAI-BraTS-2021) et [description GLI 2023](https://www.synapse.org/Synapse:syn51156910/wiki/622351).

Pour l'édition GLI 2023 approuvée, le masque binaire Whole Tumor (WT) combine les régions **1, 2 et 3**. Pour une annotation entière `L(x, y, z)`, fixer `WT = 1` si le label appartient à {1, 2, 3}, et `WT = 0` si le label est 0. Vérifier que les valeurs observées sont un sous-ensemble de {0, 1, 2, 3}. Les labels inattendus, notamment 4, déclenchent un contrôle explicite de provenance avant conversion. Les anciennes éditions employaient {1, 2, 4}. L'objectif du modèle reste la segmentation binaire WT à partir du seul FLAIR. La perte d'information entre régions tumorales et les limites anatomiques propres au FLAIR seront discutées.

## NIfTI et protocole de préparation prévu

NIfTI associe un tableau volumique à un en-tête et à une matrice affine qui situe les voxels dans un espace de référence. Le format `.nii.gz` conserve ces métadonnées tout en compressant le fichier. La géométrie et l'orientation doivent être inspectées et comparées entre image et annotation avant d'extraire les coupes axiales (NiBabel, [coordonnées et affines](https://nipy.org/nibabel/coordinate_systems.html), [images NIfTI](https://nipy.org/nibabel/nifti_images.html)).

Après accès autorisé, sélectionner environ 60 patients annotés (objectif extensible à 100), conserver la modalité FLAIR et son masque, découper les volumes axialement, documenter orientation, affine, résolution, redimensionnement 192 × 192 et méthode d'interpolation (voisin le plus proche pour les masques). Les partitions figées de 42/9/9 patients (70/15/15 %) seront produites avec une graine enregistrée, sans chevauchement patient. Conserver les coupes cérébrales négatives et positives. L'exclusion des coupes entièrement vides sera fondée sur les intensités de l'image.

### Budget de stockage

Le rapport Colab de l'auteur indique 112,54 GiB libres dans /content et seulement 2,91 GiB dans Drive. L'archive officielle GLI 2023 v1 représente 12,27 GiB. Une représentation non compressée float32 du FLAIR et uint8 du masque sur 60 volumes de 240 × 240 × 155 nécessite environ 2,49 GiB. Les tableaux prétraités 192 × 192 nécessitent jusqu'à 1,60 GiB si toutes les 9 300 coupes sont conservées. Le total de dimensionnement est d'environ 16,36 GiB pour l'archive et les deux représentations de travail, avant espace temporaire de calcul. La stratégie consiste à extraire uniquement le FLAIR et le masque des 60 patients retenus et à préserver les fichiers NIfTI compressés. Les taille et géométrie effectives devront être vérifiées à réception. [Stratégie détaillée de stockage et reprise](../architecture/execution_strategy.md).

## Références à citer

- Baid U., Ghodasara S., Mohan S., et al. (2023). *RSNA-ASNR-MICCAI-BraTS-2021 Dataset*. The Cancer Imaging Archive. [DOI : 10.7937/jc8x-9874](https://doi.org/10.7937/jc8x-9874).
- Baid U., et al. (2021). *The RSNA-ASNR-MICCAI BraTS 2021 Benchmark on Brain Tumor Segmentation and Radiogenomic Classification*. [arXiv:2107.02314](https://arxiv.org/abs/2107.02314).
- Menze B. H., et al. (2015). *The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS)*. IEEE TMI, 34(10), 1993–2024. [DOI : 10.1109/TMI.2014.2377694](https://doi.org/10.1109/TMI.2014.2377694).
- Bakas S., et al. (2017). *Advancing The Cancer Genome Atlas glioma MRI collections with expert segmentation labels and radiomic features*. Scientific Data, 4, 170117. [DOI : 10.1038/sdata.2017.117](https://doi.org/10.1038/sdata.2017.117).
- Bakas S., et al. (2018). *Identifying the Best Machine Learning Algorithms for Brain Tumor Segmentation, Progression Assessment, and Overall Survival Prediction in the BRATS Challenge*. [arXiv:1811.02629](https://arxiv.org/abs/1811.02629).

Pour GLI 2023, citer également Karargyris A., et al. (2023), *Federated benchmarking of medical artificial intelligence with MedPerf*, Nature Machine Intelligence, 5, 799–810. [DOI 10.1038/s42256-023-00652-2](https://doi.org/10.1038/s42256-023-00652-2). Inclure la mention d'attribution du projet BraTS via Synapse syn51156910, conformément aux termes. Les citations historiques de TCIA et du TCGA Research Network restent utiles pour la provenance des données 2020/2021. [Citations demandées par le challenge GLI](https://www.synapse.org/Synapse:syn51156910/wiki/627000).

# Guide Google Colab — Jour 02

Ce notebook vérifie la configuration d'un runtime Google Colab GPU avec accès à Google Drive et à GitHub. Le Jour 02 a été exécuté avec succès par l'auteur le 20/12/2026. Il n'effectue aucun entraînement.

**Notebook** — [Ouvrir dans Google Colab](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/00_colab_setup.ipynb).

**Dépôt public** — branche main de [oussama-allouch/MedSignal-Vision-AI](https://github.com/oussama-allouch/MedSignal-Vision-AI).

## Résultats Colab vérifiés

Les 13 cellules ont été exécutées par Oussama Allouch sur le commit Git `51d15c5ccf27fedd5c9e76a61d42aef490f143b2`. Les résultats transmis par l'auteur ont ensuite été recoupés avec le notebook exécuté qu'il a lui-même sauvegardé sur GitHub. Les 13 sources de cellules correspondent exactement au notebook du commit exécuté et les compteurs d'exécution vont de 1 à 13. Le JSON imprimé par la dernière cellule confirme les résultats et le SHA. [Notebook exécuté, commit b92ce5d](https://github.com/oussama-allouch/MedSignal-Vision-AI/blob/b92ce5d55ad908efd554f37026d7c853d802f1c9/notebooks/00_colab_setup.ipynb).

| Contrôle | Résultat de la session du 20/12/2026 |
| --- | --- |
| Python | 3.13.18 |
| GPU NVIDIA | Tesla T4 |
| Mémoire GPU dédiée | 15 360 MiB (15 GiB) |
| Pilote NVIDIA | 580.82.07 |
| CUDA | 13.0 |
| PyTorch | 2.14.1+cu130 |
| `torch.cuda.is_available()` | True |
| Calcul tensoriel GPU | PASSED |
| NumPy | 2.4.6 |
| SciPy | 1.16.3 |
| OpenCV (module cv2) | 4.14.0 |
| NiBabel | 5.5.0 |
| Imports des bibliothèques | Réussis |
| Espace libre Colab | **112,54 GiB** |
| Espace libre Drive | **2,91 GiB** |
| Drive / répertoires projet | Montage et création réussis |
| GitHub / SHA local et distant | Clone réussi, SHA identiques |
| Contrôles en attente | Aucun |
| Statut global du rapport | `ready_for_review` |
| Dataset BraTS téléchargé | false |

Rapport enregistré par l'auteur dans `MyDrive/MedSignal-Vision-AI/logs/colab_setup_20261220T204220544919Z.json`. Le connecteur Drive n'a pas retrouvé ce fichier. La sortie JSON du notebook publié a permis de vérifier les résultats et `saved_to_drive: true`, ainsi que les trois distributions OpenCV transmises par l'auteur. La version exacte de Torchvision reste à relever avant son utilisation.

**Configuration Colab validée.** L'auteur confirme la création de son compte Synapse, l'acceptation des conditions CC BY-NC 4.0 et la permission de téléchargement du dossier et de l'archive BraTS 2023 GLI syn51514132 v1. Le traitement Colab privé paraît compatible avec les conditions examinées, sous réserve des obligations applicables. Aucune confirmation explicite des organisateurs concernant Colab n'a été obtenue. Aucune donnée n'a été chargée.

## Exécution manuelle

1. Ouvrir le lien Colab ci-dessus en étant connecté à son compte Google.
2. Dans le menu **Exécution / Runtime**, sélectionner **Modifier le type d'exécution / Change runtime type**. Choisir Python 3 et un accélérateur GPU disponible (T4 si proposé). La [FAQ de Google Colab](https://research.google.com/colaboratory/faq.html) précise que le matériel et le quota varient en fonction de la disponibilité.
3. Connecter le runtime. Exécuter les cellules de haut en bas, avec Shift+Entrée ou **Exécution → Tout exécuter**. La première cellule définit les chemins modifiables et initialise le rapport.
4. À la cellule 5, autoriser le montage de son propre Drive après lecture du dialogue. Colab peut demander une confirmation ou une authentification. Le [notebook officiel de Google](https://colab.research.google.com/notebooks/io.ipynb) explique ce montage.
5. À la cellule 6, noter l'espace libre réel, et vérifier aussi le quota du compte sur [Google One](https://one.google.com/storage). Les valeurs du montage sont des mesures du système de fichiers.
6. À la cellule 8, vérifier que Git clone ou met à jour le dépôt. À la cellule 9, relever le SHA exact et vérifier le statut passed.
7. Aux cellules 10 et 11, lire le compte rendu des dépendances. Le notebook garde NumPy, SciPy, OpenCV et NiBabel déjà présents si compatibles, et installe les paquets manquants. Il conserve PyTorch, Torchvision et CUDA du runtime.
8. À la cellule 12, vérifier le statut du calcul tensoriel CUDA. Si aucun GPU n'est alloué, le notebook signale le blocage et continue vers le rapport.
9. À la cellule 13, relever le chemin affiché et le statut global. Dans Drive, ouvrir `MyDrive/MedSignal-Vision-AI/logs/` et télécharger le fichier `colab_setup_*.json` correspondant à la dernière exécution. Si Drive a échoué, utiliser le volet Fichiers de Colab pour récupérer la copie temporaire sous /content/.
10. Transmettre le fichier JSON dans la conversation avec l'assistant. Si une erreur empêche l'exécution de la dernière cellule, partager le message exact de la cellule concernée.

## Contenu des 13 cellules

| Cellule | Action |
| --- | --- |
| 1 | Python, système, configuration des chemins et initialisation du rapport |
| 2 | nvidia-smi et état du pilote NVIDIA |
| 3 | Version PyTorch, version CUDA de son build, disponibilité CUDA |
| 4 | Nom des GPU et mémoire totale dédiée |
| 5 | Montage Google Drive |
| 6 | Espace disque /content et Drive |
| 7 | Répertoires persistants |
| 8 | Clone ou mise à jour Git (fast-forward) |
| 9 | SHA Git exact et comparaison avec origin/main |
| 10 | Installation ciblée selon requirements-colab.txt |
| 11 | Vérification des imports NumPy, SciPy, cv2, NiBabel et PyTorch |
| 12 | Multiplication matricielle synthétique et vérification CUDA |
| 13 | Rapport JSON horodaté |

## Chemins créés

```text
/content/MedSignal-Vision-AI/             # clone Git temporaire
/content/drive/MyDrive/MedSignal-Vision-AI/
├── datasets/
│   └── BraTS/
├── processed/
├── splits/
├── checkpoints/
├── results/
├── figures/
└── logs/
    └── colab_setup_<horodatage UTC>.json
```

Les répertoires `datasets/BraTS/` et `processed/` créés dans Drive resteront vides en raison du quota limité. Lorsque l'acquisition sera autorisée par l'auteur au Jour 03, les prochains notebooks utiliseront `/content/medsignal_work/archives/`, `raw/` et `processed/` pour les données temporaires, sous réserve des conditions applicables. Drive sera principalement consacré aux checkpoints, splits autorisés, métriques, figures agrégées et journaux essentiels. GitHub reste réservé au code source et à la documentation. Aucune image médicale originale ni aucun masque ne seront publiés. Le stockage et la reprise sont détaillés dans la [stratégie d'exécution](architecture/execution_strategy.md).

Le token Synapse personnel devra être conservé dans les Secrets Colab, accessible au seul notebook autorisé via `google.colab.userdata.get("SYNAPSE_AUTH_TOKEN")`. Utiliser les droits de consultation et de téléchargement nécessaires, sans imprimer le token, l'écrire dans la cellule, le sauvegarder dans Drive, l'inscrire dans les journaux ou le committer. Le Jour 02 ne requiert aucun token ni aucune authentification Synapse programmatique. [Configuration du client Synapse](https://docs.synapse.org/synapse-docs/client-configuration).

## Compatibilité des dépendances futures

L'environnement vérifié est Python 3.13.18, PyTorch 2.14.1+cu130 et NumPy 2.4.6. Les métadonnées des distributions et les roues binaires publiées pour CPython 3.13 sur Linux x86_64 ont été consultées le 20/12/2026. Les versions ci-dessous sont des candidats pour les étapes correspondantes. Leur intégration effective et leurs tests fonctionnels auront lieu lorsque le projet en aura besoin.

| Bibliothèque | Version / candidat | Compatibilité examinée |
| --- | --- | --- |
| NumPy | 2.4.6 (installé) | Python ≥3.11 et roue Linux cp313 |
| SciPy | 1.16.3 (installé) | Python ≥3.11, NumPy ≥1.25.2 et <2.6, donc NumPy 2.4.6 compatible |
| NiBabel | 5.5.0 (installé) | Python ≥3.11, NumPy ≥2.0 |
| OpenCV headless | 4.14.0.94 (candidat de distribution) | Roue ABI3 Linux, Python 3.13, NumPy ≥2.0. Le module importé dans Colab rapporte 4.14.0. |
| Torchvision | 0.29.1+cu130 (candidat officiel) | Appariement officiel avec Torch 2.14.1 CUDA 13.0, roue Linux cp313. Version déjà installée à contrôler. |
| Synapse Python Client | 4.15.0 | Python ≥3.11 et <3.16. Examiner les exigences transitives requests, urllib3, cryptography avant installation. |
| Albumentations | 2.0.8 | Python ≥3.9, NumPy ≥1.24.4, SciPy ≥1.10, OpenCV headless ≥4.9.0.80. Requiert albucore 0.0.24. |
| Segmentation Models PyTorch | 0.6.0 | Python ≥3.10, Torch ≥1.11, Torchvision ≥0.12, NumPy ≥1.21.2. Les versions CUDA ci-dessus satisfont ces contraintes déclarées. |
| timm (si SMP utilisé) | 1.0.32 | Python ≥3.10, dépend de Torch/Torchvision. À valider avec SMP. |
| Scikit-image | 0.26.0 | Python ≥3.11, NumPy ≥1.24, SciPy ≥1.11.4 |
| Scikit-learn | 1.8.0 (candidat) | Compatible Python 3.13, et retenu comme candidat pour garder la compatibilité Python 3.11 |
| Pandas | 3.1.2 | Python ≥3.11, NumPy ≥2.0.2 sous Python 3.13 |
| Matplotlib | 3.11.2 | Python ≥3.11, NumPy ≥1.25 |
| Pillow | 13.0.0 | Python ≥3.11 et roue Linux cp313 |

Sources officielles de compatibilité — [PyTorch versions précédentes](https://pytorch.org/get-started/previous-versions/), [index Torchvision CUDA 13.0](https://download.pytorch.org/whl/cu130/torchvision/), [Synapse Python Client](https://pypi.org/project/synapseclient/), [Albumentations](https://pypi.org/project/albumentations/2.0.8/), [Segmentation Models PyTorch](https://pypi.org/project/segmentation-models-pytorch/0.6.0/), [timm](https://pypi.org/project/timm/1.0.32/), [Scikit-image](https://pypi.org/project/scikit-image/0.26.0/), [Scikit-learn](https://pypi.org/project/scikit-learn/1.8.0/), [Pandas](https://pypi.org/project/pandas/3.1.2/), [Matplotlib](https://pypi.org/project/matplotlib/3.11.2/), [Pillow](https://pypi.org/project/Pillow/13.0.0/).

Les dépendances de base importées satisfont les contraintes publiées et les imports ont effectivement réussi dans Colab. Une résolution pip `--dry-run --only-binary=:all:` depuis Windows, avec des tags de roues Linux x86_64 / CPython 3.13 et contraintes sur NumPy 2.4.6, SciPy 1.16.3, NiBabel 5.5.0 et OpenCV headless 4.14.0.94, a résolu 72 paquets pour Synapseclient, Albumentations (dont albucore 0.0.24), Scikit-image, Scikit-learn, Pandas, Matplotlib et Pillow. Aucun paquet n'a été installé. Pour Torchvision, SMP et timm, les exigences déclarées et les roues officielles ont été vérifiées sans téléchargement de PyTorch. Ces contrôles ne reproduisent pas l'ensemble des dépendances du runtime Colab.

Les installations futures seront précédées d'une résolution `pip install --dry-run` avec contraintes sur les versions présentes (en particulier Torch, Torchvision si présente, NumPy et SciPy) et suivies de `pip check`, d'un redémarrage si nécessaire, des tests d'import et des tests numériques correspondant à l'étape. Les bibliothèques lourdes restent planifiées aux jours concernés. Conserver PyTorch/CUDA déjà fonctionnels.

La version officielle de Torchvision appariée est disponible sous CUDA 13.0. Vérifier d'abord `import torchvision`, sa version et les opérateurs nécessaires. Si le runtime possède déjà une version compatible, la conserver. Pour l'inférence locale, maintenir un environnement CPU et vérifier la lecture des poids avec `map_location="cpu"`. Les versions de Torch locales et Colab peuvent différer, ce qui justifie un test de chargement du state_dict avant déploiement.

### Audit des distributions OpenCV

Les quatre distributions PyPI (`opencv-python`, `opencv-python-headless`, `opencv-contrib-python`, `opencv-contrib-python-headless`) utilisent le même module `cv2`. Leur coexistence peut faire qu'une désinstallation efface des fichiers partagés ou qu'un paquet recouvre l'autre. La documentation OpenCV recommande un seul fournisseur. [OpenCV on Wheels](https://pypi.org/project/opencv-python-headless/).

Le champ exact `checks.dependency_install.retained` transmis par l'auteur confirme la coexistence des distributions suivantes.

| Distribution installée | Version réellement enregistrée |
| --- | --- |
| opencv-python | 5.1.0.95 |
| opencv-python-headless | 5.1.0.95 |
| opencv-contrib-python | 4.14.0.94 |
| cv2 effectivement importé | **4.14.0** |

Les imports sont tous réussis et le test CUDA est passé. Deux distributions annoncent la version majeure 5, alors que le module commun chargé rapporte 4.14.0. Le notebook a accepté le fournisseur contrib 4.14.0.94 et contrôlé la version effectivement importée conformément à la contrainte `>=4.10,<5`. Cette configuration fonctionne aujourd'hui, mais l'ordre d'installation ou de désinstallation peut changer le binaire chargé. Les distributions 5.1.0.95 ne satisfont pas la contrainte OpenCV 4.x du projet. La provenance exacte du binaire doit être vérifiée par son chemin et les métadonnées du runtime.

La commande de diagnostic suivante, prévue pour un nouveau runtime, inventoriera les paquets et le module importé sans modifier les paquets.

```python
from importlib import metadata

import cv2
from packaging.requirements import Requirement

providers = (
    "opencv-python",
    "opencv-python-headless",
    "opencv-contrib-python",
    "opencv-contrib-python-headless",
)

for provider in providers:
    try:
        print(provider, metadata.version(provider))
    except metadata.PackageNotFoundError:
        pass

print("cv2", cv2.__version__, cv2.__file__)
print("Distributions exposant cv2", metadata.packages_distributions().get("cv2", []))

for dist in metadata.distributions():
    for dependency in dist.requires or []:
        requirement = Requirement(dependency)
        if requirement.name.lower().replace("_", "-") in providers and (
            requirement.marker is None or requirement.marker.evaluate({"extra": ""})
        ):
            print(f"{dist.metadata['Name']} requiert {requirement}")
```

**Stratégie recommandée pour les futures sessions**

1. Dans un nouveau runtime, relever les distributions, le chemin `cv2.__file__`, les consommateurs de chaque fournisseur et l'état initial de `python -m pip check`. Conserver les versions PyTorch, CUDA, NumPy et SciPy fonctionnelles.
2. Lorsque les traitements spatiaux ou Albumentations auront besoin d'un environnement consolidé, choisir **`opencv-python-headless==4.14.0.94`** comme fournisseur unique. Cette version correspond au module 4.14.0 validé, dispose d'une roue Linux ABI3 compatible Python 3.13, accepte NumPy 2.4.6 et satisfait la dépendance déclarée par Albumentations 2.0.8. [Métadonnées OpenCV headless 4.14.0.94](https://pypi.org/project/opencv-python-headless/4.14.0.94/).
3. Vérifier que les dépendances réellement nécessaires peuvent fonctionner avec ce fournisseur. Dans le runtime jetable uniquement, et si le conflit de noms est résolu, désinstaller ensemble les quatre variantes OpenCV installables puis réinstaller uniquement la version headless choisie, avec contraintes sur les versions scientifiques et PyTorch déjà présentes. La désinstallation commune évite de laisser un module cv2 incomplet.
4. Redémarrer le kernel après le changement. Vérifier qu'un seul fournisseur OpenCV existe, que `cv2.__version__` vaut 4.14.0, tester les opérations utilisées et relancer `pip check`, les imports scientifiques et le test tensoriel CUDA.
5. Si une dépendance réellement requise impose un autre fournisseur par son nom de distribution, résoudre le conflit avant toute installation ou utiliser un environnement isolé compatible. Si les conflits avec les packages préinstallés empêchent la consolidation, revenir à un runtime Colab neuf pour conserver la configuration de base validée.

Le notebook 00 évite déjà d'installer le paquet headless si un fournisseur compatible est présent. Garder ce comportement pour la vérification de base. Éviter une installation brute de `requirements-colab.txt` dans un runtime contenant un autre fournisseur cv2. Aucun changement d'OpenCV, PyTorch ou CUDA n'a été effectué dans la session déclarée. La consolidation reste une décision de configuration future, lorsque les dépendances qui utilisent OpenCV seront effectivement nécessaires.

## Dépannage et réexécution

- **GPU absent ou CUDA indisponible** — Vérifier le type de runtime et la disponibilité du quota. Relancer dans un nouveau runtime GPU si disponible. Le rapport doit conserver les résultats réels de chaque tentative.
- **Drive inaccessible** — Vérifier son compte et le dialogue d'autorisation. Relancer les cellules 5 à 13 après résolution.
- **Git ne peut pas se mettre à jour** — Vérifier la connexion et l'état de la copie. Si nécessaire, utiliser un nouveau runtime Colab ou un autre chemin temporaire. Le notebook préserve les modifications locales et s'arrête pour l'étape Git en cas de divergence.
- **Bibliothèque incompatible ou import en erreur** — Tenter un runtime Colab neuf, relancer les contrôles et transmettre les versions ou erreurs. Le notebook préserve les versions compatibles, utilise les roues binaires disponibles, et les contraintes empêchent de remplacer les versions scientifiques déjà validées et PyTorch.
- **Espace insuffisant** — Vérifier le quota Drive et l'espace /content avant toute préparation ultérieure. Le dossier de rapport horodaté doit rester accessible.

Le notebook peut être relancé intégralement dans un nouveau runtime, ou rejoué dans l'ordre dans le même runtime après correction. Chaque lancement depuis la cellule 1 initialise un rapport horodaté distinct.

## Critères de validation

Le rapport doit inclure le SHA correspondant au dépôt, le GPU et sa mémoire réelle, la disponibilité CUDA, les versions des cinq modules scientifiques, l'espace libre, la présence des dossiers et le succès du test tensoriel. Le statut ready_for_review indique que les contrôles attendus ont réussi et qu'un fichier persistant a été écrit. En cas de needs_attention, examiner les contrôles concernés.

Les critères du notebook 00 sont satisfaits d'après les résultats réels transmis par l'auteur et vérifiés dans le notebook sauvegardé, avec `ready_for_review` et aucun contrôle en attente. La validation Colab et la confirmation individuelle de l'accès à l'archive GLI sont enregistrées. Le Jour 02 est techniquement terminé. Le Jour 03 attend une instruction explicite, et la stratégie de traitement Colab demeure soumise aux conditions d'utilisation applicables.

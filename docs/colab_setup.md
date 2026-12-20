# Guide Google Colab — Jour 02

Ce notebook vérifie la configuration d'un runtime Google Colab GPU avec accès à Google Drive et à GitHub. Il n'effectue aucun entraînement. Le résultat doit être transmis à l'assistant avant validation du Jour 02.

**Notebook** — [Ouvrir dans Google Colab](https://colab.research.google.com/github/oussama-allouch/MedSignal-Vision-AI/blob/main/notebooks/00_colab_setup.ipynb).

**Dépôt public** — branche main de [oussama-allouch/MedSignal-Vision-AI](https://github.com/oussama-allouch/MedSignal-Vision-AI).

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

La création des dossiers et la sauvegarde du rapport technique sont indépendantes de l'autorisation d'héberger le dataset. Conserver le répertoire BraTS vide jusqu'à confirmation de l'accès et des conditions de stockage de la version retenue ([étude BraTS](research/brats_dataset.md)).

## Dépannage et réexécution

- **GPU absent ou CUDA indisponible** — Vérifier le type de runtime et la disponibilité du quota. Relancer dans un nouveau runtime GPU si disponible. Le rapport doit conserver les résultats réels de chaque tentative.
- **Drive inaccessible** — Vérifier son compte et le dialogue d'autorisation. Relancer les cellules 5 à 13 après résolution.
- **Git ne peut pas se mettre à jour** — Vérifier la connexion et l'état de la copie. Si nécessaire, utiliser un nouveau runtime Colab ou un autre chemin temporaire. Le notebook préserve les modifications locales et s'arrête pour l'étape Git en cas de divergence.
- **Bibliothèque incompatible ou import en erreur** — Tenter un runtime Colab neuf, relancer les contrôles et transmettre les versions ou erreurs. Le notebook préserve les versions compatibles, utilise les roues binaires disponibles, et les contraintes empêchent de remplacer les versions scientifiques déjà validées et PyTorch.
- **Espace insuffisant** — Vérifier le quota Drive et l'espace /content avant toute préparation ultérieure. Le dossier de rapport horodaté doit rester accessible.

Le notebook peut être relancé intégralement dans un nouveau runtime, ou rejoué dans l'ordre dans le même runtime après correction. Chaque lancement depuis la cellule 1 initialise un rapport horodaté distinct.

## Critères de validation

Le rapport doit inclure le SHA correspondant au dépôt, le GPU et sa mémoire réelle, la disponibilité CUDA, les versions des cinq modules scientifiques, l'espace libre, la présence des dossiers et le succès du test tensoriel. Le statut ready_for_review indique que les contrôles attendus ont réussi et qu'un fichier persistant a été écrit. En cas de needs_attention, examiner les contrôles concernés.

Le Jour 02 restera en attente tant que l'assistant n'aura pas reçu les résultats et que la décision sur l'accès à BraTS n'aura pas été prise. Le Jour 03 est en attente d'une nouvelle instruction.

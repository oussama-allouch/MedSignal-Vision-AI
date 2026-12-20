# Fondements scientifiques et méthodologie

**MedSignal Vision AI** — Oussama Allouch, Master IA et Science des Données, FST Tanger. Jour 02, 20 décembre 2026.

## Problématique

Dans quelle mesure les techniques classiques de traitement d'image dans les domaines spatial et fréquentiel améliorent-elles les performances et la robustesse des modèles de Deep Learning pour segmenter les tumeurs cérébrales sur des coupes axiales FLAIR ?

Le benchmark BraTS fournit des références communes et des annotations expertes pour étudier les variations des performances de segmentation. Le choix initial du FLAIR réduit le coût en ressources et permet d'examiner l'effet de chaque prétraitement. Il limite aussi les informations disponibles sur les sous-régions tumorales. Voir Menze et al. [1], Bakas et al. [2] et Baid et al. [3].

### Hypothèses à tester

- H1 — La suppression contrôlée du bruit spatial ou fréquentiel peut améliorer le Dice patient moyen et la robustesse aux perturbations simulées, selon le filtre et sa force.
- H2 — CLAHE peut rendre certaines structures plus discernables, mais ses paramètres peuvent aussi amplifier les fluctuations du signal.
- H3 — Un encodage résiduel préentraîné peut modifier la qualité de segmentation et la sensibilité aux prétraitements, avec une consommation de ressources différente.
- H0 — La comparaison avec une normalisation seule peut ne montrer aucun gain mesurable ou montrer une dégradation. Les résultats seront évalués expérimentalement.

## Méthodes de traitement

### Domaine spatial et normalisation

La normalisation adapte l'échelle d'intensité de l'IRM. Le z-score calculé dans la région cérébrale s'écrit `(I - μ) / σ`, avec une gestion explicite des cas où σ est nul. Le Min-Max utilise les limites retenues pour ramener les intensités à l'intervalle [0, 1]. Les paramètres estimés au niveau du dataset sont ajustés sur l'entraînement.

Un filtre linéaire spatial calcule la convolution d'une image avec un noyau. Le filtre moyen et le gaussien réduisent certaines fluctuations, au prix d'un lissage potentiel des contours. Le filtre médian utilise une statistique d'ordre. Le filtre bilatéral donne davantage de poids aux pixels proches spatialement et en intensité [4]. Les Non-Local Means exploitent la similarité de voisinages, y compris à distance [5]. Les comparaisons documenteront la taille des noyaux, les paramètres, les bords, les intensités et le temps.

### Domaine fréquentiel

La transformation de Fourier discrète 2D d'une image de taille M × N associe à chaque fréquence (u, v) la valeur suivante.

$$
F(u,v) = \sum_{x=0}^{M-1}\sum_{y=0}^{N-1} I(x,y)e^{-2\pi i(ux/M+vy/N)}.
$$

La FFT permet son calcul efficace [6]. La magnitude et la phase constituent deux descriptions complémentaires du spectre. Le filtrage fréquentiel multiplie $F$ par une fonction de transfert $H$, puis applique l'IFFT. Pour une convolution circulaire, la multiplication correspond à la convolution spatiale. Les comparaisons préciseront le remplissage et les conditions de bord.

Les passe-bas idéaux, gaussiens et Butterworth réduisent les composantes de hautes fréquences et leurs complémentaires permettent l'exploration passe-haut. Une coupure abrupte peut créer des oscillations autour des transitions (ringing). Le protocole enregistrera le cutoff, l'ordre Butterworth, l'énergie fréquentielle et l'erreur de reconstruction FFT/IFFT, indépendamment de la normalisation des images affichées.

### Bruit, contraste, contours et segmentation classique

Des bruits gaussiens, impulsionnels et riciens simulés seront générés avec des graines et des niveaux fixes. Un modèle Rician simplifié est pertinent pour les images de magnitude IRM sous les hypothèses décrites par Gudbjartsson et Patz [7]. Les reconstructions modernes peuvent s'écarter de ce modèle. Les images d'origine serviront de références après corruption artificielle, avec leurs imperfections.

L'égalisation d'histogramme, CLAHE [8], la correction gamma et l'étirement des intensités seront comparés avec histogrammes avant/après. Sobel, Canny, Laplacien et Prewitt exploreront les contours. Les gradients peuvent refléter d'autres structures que les tumeurs. La référence classique E0 utilisera le seuil d'Otsu [9], puis des opérations morphologiques et l'analyse des composantes connexes. Les paramètres seront choisis avec la validation.

## Modèles de segmentation

- **U-Net léger** [10]. Un encodeur extrait le contexte à plusieurs résolutions et un décodeur reconstruit la carte de segmentation grâce aux connexions entre niveaux. Entrée unique FLAIR 192 × 192, sortie binaire WT via logits.
- **U-Net ResNet34** [11]. Encodeur résiduel initialisé avec des poids ImageNet, adapté de trois canaux RGB à un canal FLAIR de manière documentée. Comparaison avec architecture légère, choix de gel de l'encodeur évalué avec validation.

Les deux modèles seront entraînés avec Dice Loss combinée à BCEWithLogitsLoss, optimiseur Adam/AdamW, LR initial de 0,001, batch 8 ajustable après benchmark, maximum 30 époques et arrêt précoce (patience initiale de 5). La sélection de la meilleure époque utilisera le Dice de validation. Les checkpoints contiendront l'état nécessaire à la reprise, avec historique, configuration et graines.

## Plan d'expérience reproductible

| Expérience | Modèle | Prétraitement / comparaison |
| --- | --- | --- |
| E0 | Otsu et morphologie | Référence classique |
| E1 | U-Net léger | Normalisation seule |
| E2 | U-Net léger | Normalisation + débruitage spatial choisi sur validation |
| E3 | U-Net léger | Normalisation + filtrage fréquentiel choisi sur validation |
| E4 | U-Net léger | Normalisation + CLAHE choisie sur validation |
| E5 | U-Net léger | Combinaison justifiée, si GPU disponible |
| E6 | U-Net ResNet34 | Normalisation seule |
| E7 | U-Net ResNet34 | Meilleur prétraitement, si GPU disponible |
| E8 | Modèles déjà entraînés | Bruits contrôlés sur le test avant le prétraitement assigné |

L'ensemble des expériences partage la même partition patient 70/15/15, une résolution identique et un budget d'entraînement comparable. E1–E5 utilisent la même architecture et les mêmes réglages d'apprentissage. Les transformations d'augmentation s'appliquent uniquement à l'entraînement, géométriquement de façon cohérente à l'image et au masque. Les transformations d'intensité sont réservées à l'image. Les paramètres de traitement sont sélectionnés sur validation, puis les configurations et checkpoints sont gelés avant l'évaluation finale. La comparaison E1/E6 combine l'effet du préentraînement et celui des différences architecturales. Une ablation ResNet34 sans poids préentraînés isolerait mieux l'effet du transfert si le budget le permet.

Le découpage par patient, les graines, les versions logicielles, les commits, les paramètres et les états des modèles seront archivés. Rapporter les expériences uniques ou répétées distinctement et, si possible, répéter les comparaisons importantes avec plusieurs graines. L'édition retenue est BraTS 2023 Adult Glioma v1, avec accès Synapse confirmé par l'auteur. Le calcul Colab privé paraît compatible avec les conditions examinées, sous réserve des obligations applicables. L'entrée FLAIR et la segmentation WT binaire restent identiques au protocole, avec les labels tumoraux 1, 2 et 3 spécifiques à cette version. [Étude BraTS](brats_dataset.md).

## Évaluation et conventions prévues

La qualité de restauration sera évaluée avec MSE, PSNR et SSIM [12] entre l'image de référence et l'image restaurée après corruption artificielle, avec plage d'intensité définie. Le temps de traitement sera mesuré sur l'environnement déclaré.

Les métriques suivantes emploient TP, FP, FN et TN calculés à partir de masques binaires.

- Dice = 2 TP / (2 TP + FP + FN).
- IoU = TP / (TP + FP + FN).
- Précision = TP / (TP + FP), rappel = TP / (TP + FN) et spécificité = TN / (TN + FP).
- HD95 mesure le 95e percentile des distances de surface suivant une convention qui sera explicitée et testée. Lorsque les espacements et transformations sont disponibles, le calcul utilisera les coordonnées physiques.

Les masques tous deux vides recevront Dice = IoU = 1. En présence d'un seul masque vide, Dice = IoU = 0. Les ratios dont le dénominateur est nul seront signalés comme indéfinis et leur effectif sera rapporté. HD95 indéfini si l'une des deux surfaces est absente. Ces conventions seront appliquées de manière identique à tous les modèles. Les scores globaux, les distributions patient, les scores des coupes positives et le taux de faux positifs sur les coupes négatives seront rapportés. Les résultats volumétriques reconstruits seront privilégiés pour l'analyse par patient. Voir Taha et Hanbury [13].

Reporter également le nombre de paramètres, l'historique loss/Dice du train et de la validation, LR, durée, mémoire GPU et latence locale. Les mesures de performance ne seront disponibles qu'après l'exécution réelle des expériences.

## Limites scientifiques

Les IRM BraTS sont déjà alignées et prétraitées. L'évaluation mesure l'effet des traitements additionnels dans ce contexte. La segmentation 2D et la modalité unique limitent le contexte 3D et multimodal. Les coupes d'un même patient sont statistiquement dépendantes. Les métriques de restauration sur perturbations simulées ne suffisent pas à démontrer une meilleure qualité clinique. Le dataset comporte une population spécifique et ne garantit pas la généralisation à d'autres établissements, scanners ou pathologies.

> Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques.

## Bibliographie vérifiée

1. Menze B. H., et al. (2015). *The Multimodal Brain Tumor Image Segmentation Benchmark (BRATS)*. IEEE Transactions on Medical Imaging, 34(10), 1993–2024. [DOI : 10.1109/TMI.2014.2377694](https://doi.org/10.1109/TMI.2014.2377694).
2. Bakas S., et al. (2017). *Advancing The Cancer Genome Atlas glioma MRI collections with expert segmentation labels and radiomic features*. Scientific Data 4, 170117. [DOI : 10.1038/sdata.2017.117](https://doi.org/10.1038/sdata.2017.117).
3. Baid U., et al. (2021). *The RSNA-ASNR-MICCAI BraTS 2021 Benchmark on Brain Tumor Segmentation and Radiogenomic Classification*. [arXiv:2107.02314](https://arxiv.org/abs/2107.02314).
4. Tomasi C., Manduchi R. (1998). *Bilateral Filtering for Gray and Color Images*. ICCV, 839–846. [DOI : 10.1109/ICCV.1998.710815](https://doi.org/10.1109/ICCV.1998.710815).
5. Buades A., Coll B., Morel J.-M. (2005). *A non-local algorithm for image denoising*. CVPR, vol. 2. [DOI : 10.1109/CVPR.2005.38](https://doi.org/10.1109/CVPR.2005.38).
6. Cooley J. W., Tukey J. W. (1965). *An Algorithm for the Machine Calculation of Complex Fourier Series*. Mathematics of Computation, 19, 297–301. [Article IBM Research](https://research.ibm.com/publications/an-algorithm-for-the-machine-calculation-of-complex-fourier-series).
7. Gudbjartsson H., Patz S. (1995). *The Rician Distribution of Noisy MRI Data*. Magnetic Resonance in Medicine, 34(6), 910–914. [DOI : 10.1002/mrm.1910340618](https://doi.org/10.1002/mrm.1910340618).
8. Zuiderveld K. (1994). *Contrast Limited Adaptive Histogram Equalization*. Graphics Gems IV, 474–485. [DOI : 10.1016/B978-0-12-336156-1.50061-6](https://doi.org/10.1016/B978-0-12-336156-1.50061-6).
9. Otsu N. (1979). *A Threshold Selection Method from Gray-Level Histograms*. IEEE Transactions on Systems, Man, and Cybernetics, 9(1), 62–66. [DOI : 10.1109/TSMC.1979.4310076](https://doi.org/10.1109/TSMC.1979.4310076).
10. Ronneberger O., Fischer P., Brox T. (2015). *U-Net: Convolutional Networks for Biomedical Image Segmentation*. MICCAI. [arXiv:1505.04597](https://arxiv.org/abs/1505.04597).
11. He K., Zhang X., Ren S., Sun J. (2016). *Deep Residual Learning for Image Recognition*. CVPR, 770–778. [Article CVF](https://openaccess.thecvf.com/content_cvpr_2016/html/He_Deep_Residual_Learning_CVPR_2016_paper.html).
12. Wang Z., Bovik A. C., Sheikh H. R., Simoncelli E. P. (2004). *Image Quality Assessment: From Error Visibility to Structural Similarity*. IEEE Transactions on Image Processing, 13(4), 600–612. [Article auteur](https://ece.uwaterloo.ca/~z70wang/publications/ssim.pdf).
13. Taha A. A., Hanbury A. (2015). *Metrics for evaluating 3D medical image segmentation: analysis, selection, and tool*. BMC Medical Imaging, 15, 29. [DOI : 10.1186/s12880-015-0068-x](https://doi.org/10.1186/s12880-015-0068-x).

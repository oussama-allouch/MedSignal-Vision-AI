# MedSignal Vision AI — working instructions

Author: Oussama Allouch, Master's student in AI and Data Science, FST Tangier.

## Daily workflow

- Implement only the day explicitly requested. Follow [PROJECT_PLAN.md](PROJECT_PLAN.md) and stop after that day's review.
- Inspect Git status and remotes first. Use the authorized branch and repository; never force-push.
- Review changes, run relevant CPU-compatible tests, fix errors and update PROGRESS.md, CHANGELOG.md and docs/daily_logs/day_XX.md.
- Stage reviewed files, create a conventional Git commit and push if an authorized remote is configured. Report the actual commit hash, tests, changed files, remaining tasks and blockers.
- Record only observed results. A day involving training stays pending until the actual Colab outputs have been received and checked. Provide notebook instructions for the author to run manually.

## Research methodology

- Research question: how much can classical spatial and frequency domain processing improve brain tumor segmentation performance and robustness?
- The author approved BraTS 2023 Adult Glioma training archive Synapse syn51514132 version 1 as the preferred dataset, subject to individual authorized access and confirmation of cloud-processing conditions. Record the access agreement and verify those conditions before acquisition. The [Day 02 investigation](docs/research/brats_dataset.md) documents the remaining blockers.
- Use FLAIR axial 2D slices from aligned NIfTI volumes and binary Whole Tumor masks according to the selected release documentation. GLI 2023 uses FLAIR suffix -t2f.nii.gz and WT labels 1, 2, 3. Group multiple baseline acquisitions by patient before splitting. Target 192 × 192; preserve and document geometry, use nearest-neighbor mask resampling and exclude empty brain slices independently of tumor labels.
- Start with about 60 patients, split by patient (70/15/15) using a fixed seed and saved manifest. Include tumor-negative slices. Fit dataset-level preprocessing using training data only.
- Use consistent preprocessing across training, validation and inference. Tune on validation data only and freeze configurations before final test evaluation.
- Use E0–E8 as defined in the plan; report restoration and segmentation metrics, patient-level results and behavior on tumor-negative slices. Document metric conventions, empty masks, physical spacing, training histories and experimental limitations.
- Use controlled, seeded noise for restoration and robustness. Original MRIs are reference images for simulated corruption. Do not equate contrast enhancement or detected edges with accurate segmentation.
- Never fabricate figures, checkpoints, training logs, scientific references, dataset URLs or benchmark results.

## Implementation

- Use a modular monorepo: src/ for reusable scientific methods, backend/ for FastAPI presentation and validation, frontend/ for the French React interface and notebooks/ for Colab orchestration.
- Local inference and CI must run on CPU. Detect available devices, load trusted weights with map_location and enable GPU mixed precision only when supported. Make training resumable with best and last checkpoints, optimizer/scheduler/epoch/random state/history.
- Keep image and mask transformations aligned and intensity transformations image-only. Use synthetic test fixtures.
- Preserve the navy, teal, light and responsive UI. Include the required clinical-use notice. Expose actual available models and measurements. Return errors when trained weights are missing.
- Validate uploads (type, size, geometry), handle temporary files safely, and expose API routes under /api/v1.
- Add dependencies when their stage requires them. Use the same modules on Windows and Colab and preserve Colab's existing PyTorch installation where compatible.
- The validated Colab session had 112.54 GiB free temporary disk and 2.91 GiB free Drive. Once permitted, keep raw and processed datasets in /content and persist only essential authorized checkpoints, split manifests, metrics, figures and logs on private Drive. Restore source version and patient manifest deterministically on session reset.
- Never commit patient data, unauthorized images, private credentials, access tokens, virtual environments, node_modules or large checkpoints and datasets. Keep research outputs reviewed and appropriately licensed.

Required notice: « Prototype académique de recherche. Non validé cliniquement. Ne pas utiliser pour le diagnostic ou les décisions thérapeutiques. »

See [README.md](README.md), [docs/architecture/overview.md](docs/architecture/overview.md) and [docs/architecture/execution_strategy.md](docs/architecture/execution_strategy.md).

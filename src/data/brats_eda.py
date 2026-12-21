"""CPU-compatible geometry, label and exploratory statistics for GLI 2023."""

from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import nibabel as nib
import numpy as np

GLI_LABELS = (0, 1, 2, 3)
SPATIAL_UNITS_MM = {"mm": 1.0, "meter": 1000.0, "micron": 0.001}


def validate_mask(mask: np.ndarray) -> None:
    if not np.isfinite(mask).all() or not np.isin(mask, GLI_LABELS).all():
        raise ValueError("Invalid GLI 2023 segmentation labels")


@dataclass
class VolumePair:
    flair: np.ndarray
    mask: np.ndarray
    geometry: dict


def load_pair(flair_path: Path, mask_path: Path) -> VolumePair:
    """Validate native geometry, then orient arrays to RAS for anatomical EDA."""
    flair, mask = nib.load(flair_path), nib.load(mask_path)
    if len(flair.shape) != 3 or flair.shape != mask.shape or min(flair.shape) <= 0:
        raise ValueError("Expected aligned three-dimensional FLAIR and mask")
    affine = flair.affine
    if (
        not np.isfinite(affine).all()
        or not np.isfinite(mask.affine).all()
        or abs(np.linalg.det(affine[:3, :3])) < 1e-12
        or not np.allclose(affine, mask.affine, atol=1e-4, rtol=0)
    ):
        raise ValueError("Invalid or mismatching spatial affines")
    spacing = np.asarray(flair.header.get_zooms()[:3], dtype=float)
    mask_spacing = np.asarray(mask.header.get_zooms()[:3], dtype=float)
    if (
        not np.isfinite(spacing).all()
        or min(spacing) <= 0
        or not np.allclose(spacing, mask_spacing, atol=1e-4, rtol=0)
        or not np.allclose(spacing, nib.affines.voxel_sizes(affine), atol=1e-4, rtol=0)
    ):
        raise ValueError("Invalid or mismatching voxel spacing")
    unit = flair.header.get_xyzt_units()[0]
    if unit != mask.header.get_xyzt_units()[0]:
        raise ValueError("Mismatching spatial units")
    original_image = flair.get_fdata(dtype=np.float32, caching="unchanged")
    original_mask = mask.get_fdata(dtype=np.float64, caching="unchanged")
    if not np.isfinite(original_image).all():
        raise ValueError("Nonfinite FLAIR intensities")
    validate_mask(original_mask)
    orientation = nib.orientations.io_orientation(affine)
    image = nib.orientations.apply_orientation(original_image, orientation)
    labels = nib.orientations.apply_orientation(original_mask.astype(np.uint8), orientation)
    voxel_mm3 = None
    if unit in SPATIAL_UNITS_MM:
        voxel_mm3 = float(abs(np.linalg.det(affine[:3, :3])) * SPATIAL_UNITS_MM[unit] ** 3)
    # Oblique acquisitions cannot define exact anatomical planes through permutations alone.
    if np.max(nib.affines.obliquity(affine)) > 1e-3:
        raise ValueError("Oblique geometry requires a separate resampling decision")
    geometry = {
        "native_shape": list(flair.shape),
        "native_spacing": spacing.tolist(),
        "native_orientation": list(nib.aff2axcodes(affine)),
        "native_affine": affine.tolist(),
        "spatial_unit": unit,
        "voxel_volume_mm3": voxel_mm3,
        "ras_shape": list(image.shape),
        "ras_spacing": spacing[np.argsort(orientation[:, 0])].tolist(),
        "flair_dtype": str(flair.get_data_dtype()),
        "mask_dtype": str(mask.get_data_dtype()),
    }
    return VolumePair(image, labels, geometry)


def distribution(values: list[float]) -> dict:
    if not values:
        return {"count": 0}
    data = np.asarray(values, dtype=np.float64)
    return {
        "count": len(values),
        "min": float(data.min()),
        "max": float(data.max()),
        "mean": float(data.mean()),
        "median": float(np.median(data)),
        "std": float(data.std()),
        "p05": float(np.percentile(data, 5)),
        "p95": float(np.percentile(data, 95)),
    }


def summarize_pair(pair: VolumePair) -> dict:
    image, mask = pair.flair, pair.mask
    tumor = mask > 0
    brain = image != 0
    foreground = image[brain]
    intensity = {"min": float(image.min()), "max": float(image.max())}
    if foreground.size:
        intensity.update(
            {
                "nonzero_mean": float(foreground.mean(dtype=np.float64)),
                "nonzero_std": float(foreground.std(dtype=np.float64)),
                "nonzero_p01": float(np.percentile(foreground, 1)),
                "nonzero_p99": float(np.percentile(foreground, 99)),
            }
        )
    counts = np.bincount(mask.ravel(), minlength=4)
    tumor_voxels = int(tumor.sum())
    voxel_mm3 = pair.geometry["voxel_volume_mm3"]
    brain_axial = brain.any(axis=(0, 1))
    tumor_axial = tumor.any(axis=(0, 1))
    return {
        "geometry": pair.geometry,
        "intensity": intensity,
        "label_voxels": {str(label): int(counts[label]) for label in GLI_LABELS},
        "whole_tumor_voxels": tumor_voxels,
        "whole_tumor_mm3": tumor_voxels * voxel_mm3 if voxel_mm3 is not None else None,
        "axial_slices": {
            "total": image.shape[2],
            "flair_empty": int((~brain_axial).sum()),
            "flair_nonempty": int(brain_axial.sum()),
            "tumor_empty": int((~tumor_axial).sum()),
            "tumor_nonempty": int(tumor_axial.sum()),
            "flair_nonempty_tumor_empty": int((brain_axial & ~tumor_axial).sum()),
        },
    }


def aggregate_statistics(summaries: list[dict]) -> dict:
    shape_counts = Counter()
    spacing_counts = Counter()
    orientation_counts = Counter()
    unit_counts = Counter()
    labels = Counter({str(label): 0 for label in GLI_LABELS})
    slices = Counter()
    intensities = {}
    for item in summaries:
        geometry = item["geometry"]
        shape_counts[str(tuple(geometry["native_shape"]))] += 1
        spacing_counts[str(tuple(round(x, 6) for x in geometry["native_spacing"]))] += 1
        orientation_counts["".join(geometry["native_orientation"])] += 1
        unit_counts[geometry["spatial_unit"]] += 1
        labels.update(item["label_voxels"])
        slices.update(item["axial_slices"])
        for key, value in item["intensity"].items():
            intensities.setdefault(key, []).append(value)
    volumes = [item["whole_tumor_mm3"] for item in summaries if item["whole_tumor_mm3"] is not None]
    return {
        "validated_pairs": len(summaries),
        "native_shape_counts": dict(shape_counts),
        "native_spacing_counts": dict(spacing_counts),
        "native_orientation_counts": dict(orientation_counts),
        "spatial_unit_counts": dict(unit_counts),
        "label_voxels": dict(labels),
        "observed_labels": [int(label) for label, count in labels.items() if count],
        "per_patient_intensity_distributions": {
            key: distribution(values) for key, values in intensities.items()
        },
        "axial_slices": dict(slices),
        "whole_tumor_voxels": distribution([item["whole_tumor_voxels"] for item in summaries]),
        "whole_tumor_mm3": distribution(volumes),
        "physical_volume_unavailable": len(summaries) - len(volumes),
    }


def plot_planes(pair: VolumePair, overlay: bool = False) -> None:
    """Display native-resolution RAS sections privately; write no files."""
    import matplotlib.pyplot as plt

    tumor = pair.mask > 0
    nonzero = pair.flair[pair.flair != 0]
    low, high = np.percentile(nonzero, [1, 99]) if nonzero.size else (0, 1)
    columns = 3 if overlay else 1
    fig, axes = plt.subplots(3, columns, squeeze=False, figsize=(4 * columns, 11))
    for axis, plane in enumerate(("Sagittal", "Coronal", "Axial")):
        other = tuple(i for i in range(3) if i != axis)
        areas = tumor.sum(axis=other)
        index = int(areas.argmax()) if areas.any() else pair.flair.shape[axis] // 2
        image = np.take(pair.flair, index, axis=axis).T
        labels = np.take(tumor, index, axis=axis).T
        horizontal, vertical = other
        spacing = pair.geometry["ras_spacing"]
        aspect = spacing[vertical] / spacing[horizontal]
        axes[axis, 0].imshow(image, cmap="gray", origin="lower", vmin=low, vmax=high, aspect=aspect)
        axes[axis, 0].set_title(f"{plane} FLAIR")
        if overlay:
            axes[axis, 1].imshow(labels, cmap="gray", origin="lower", vmin=0, vmax=1, aspect=aspect)
            axes[axis, 1].set_title("Binary Whole Tumor")
            axes[axis, 2].imshow(
                image, cmap="gray", origin="lower", vmin=low, vmax=high, aspect=aspect
            )
            axes[axis, 2].imshow(
                np.ma.masked_where(~labels, labels), cmap="autumn", origin="lower", alpha=0.5
            )
            axes[axis, 2].set_title("FLAIR + WT")
        for panel in axes[axis]:
            panel.axis("off")
    fig.tight_layout()
    plt.show()
    plt.close(fig)

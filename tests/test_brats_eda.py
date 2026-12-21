import nibabel as nib
import numpy as np
import pytest

from src.data.brats_acquisition import extract_selected, inspect_archive, select_patients
from src.data.brats_eda import aggregate_statistics, load_pair, summarize_pair, validate_mask


def save_pair(directory, image, mask, affine, mask_affine=None, unit="mm"):
    paths = directory / "flair.nii.gz", directory / "seg.nii.gz"
    for values, transform, path in (
        (image, affine, paths[0]),
        (mask, affine if mask_affine is None else mask_affine, paths[1]),
    ):
        volume = nib.Nifti1Image(values, transform)
        volume.header.set_xyzt_units(unit)
        nib.save(volume, path)
    return paths


def test_geometry_labels_and_aggregate(tmp_path):
    image = np.zeros((3, 4, 5), dtype=np.float32)
    image[:, :, 1:4] = 10
    mask = np.zeros_like(image, dtype=np.uint8)
    mask[0, 0, 1] = 1
    mask[0, 1, 1] = 2
    mask[1, 0, 2] = 3
    affine = np.diag([-2, 3, 4, 1])
    paths = save_pair(tmp_path, image, mask, affine)
    original = [path.read_bytes() for path in paths]
    pair = load_pair(*paths)
    assert pair.geometry["native_orientation"] == ["L", "A", "S"]
    assert np.array_equal(pair.mask, np.flip(mask, axis=0))
    summary = summarize_pair(pair)
    assert summary["label_voxels"] == {"0": 57, "1": 1, "2": 1, "3": 1}
    assert summary["whole_tumor_voxels"] == 3
    assert summary["whole_tumor_mm3"] == pytest.approx(72)
    assert summary["axial_slices"] == {
        "total": 5,
        "flair_empty": 2,
        "flair_nonempty": 3,
        "tumor_empty": 3,
        "tumor_nonempty": 2,
        "flair_nonempty_tumor_empty": 1,
    }
    assert summary["intensity"]["nonzero_mean"] == 10
    aggregate = aggregate_statistics([summary, summary])
    assert aggregate["validated_pairs"] == 2
    assert aggregate["whole_tumor_mm3"]["median"] == pytest.approx(72)
    assert aggregate["label_voxels"]["3"] == 2
    assert aggregate["observed_labels"] == [0, 1, 2, 3]
    assert [path.read_bytes() for path in paths] == original


def test_axial_axis_follows_orientation(tmp_path):
    image = np.ones((2, 3, 4), dtype=np.float32)
    mask = np.zeros_like(image, dtype=np.uint8)
    mask[1, 0, 0] = 3
    affine = np.array([[0, 2, 0, 0], [0, 0, 3, 0], [4, 0, 0, 0], [0, 0, 0, 1]])
    pair = load_pair(*save_pair(tmp_path, image, mask, affine))
    assert pair.flair.shape == (3, 4, 2)
    assert pair.geometry["ras_spacing"] == [2, 3, 4]
    assert summarize_pair(pair)["axial_slices"]["total"] == 2


@pytest.mark.parametrize("label", [4, -1, 1.5, float("nan"), float("inf")])
def test_invalid_labels(label):
    with pytest.raises(ValueError, match="labels"):
        validate_mask(np.array([0, label], dtype=float))


def test_empty_mask_and_unknown_units(tmp_path):
    image = np.zeros((2, 3, 4), dtype=np.float32)
    mask = np.zeros_like(image, dtype=np.uint8)
    pair = load_pair(*save_pair(tmp_path, image, mask, np.eye(4), unit="unknown"))
    summary = summarize_pair(pair)
    assert summary["whole_tumor_voxels"] == 0
    assert summary["whole_tumor_mm3"] is None
    assert summary["axial_slices"]["flair_empty"] == 4
    assert aggregate_statistics([summary])["physical_volume_unavailable"] == 1


def test_affine_mismatch(tmp_path):
    image = np.ones((2, 3, 4), dtype=np.float32)
    mask = np.zeros_like(image, dtype=np.uint8)
    shifted = np.eye(4)
    shifted[0, 3] = 1
    with pytest.raises(ValueError, match="affines"):
        load_pair(*save_pair(tmp_path, image, mask, np.eye(4), shifted))


def test_shape_mismatch(tmp_path):
    image = np.ones((2, 3, 4), dtype=np.float32)
    mask = np.zeros((2, 3, 5), dtype=np.uint8)
    with pytest.raises(ValueError, match="three-dimensional"):
        load_pair(*save_pair(tmp_path, image, mask, np.eye(4)))


def test_corrupt_nifti_and_nonfinite_intensity(tmp_path):
    image = np.ones((2, 3, 4), dtype=np.float32)
    image[0, 0, 0] = np.nan
    mask = np.zeros_like(image, dtype=np.uint8)
    paths = save_pair(tmp_path, image, mask, np.eye(4))
    with pytest.raises(ValueError, match="Nonfinite"):
        load_pair(*paths)
    paths[0].write_bytes(b"not a NIfTI")
    with pytest.raises(nib.filebasedimages.ImageFileError):
        load_pair(*paths)


def test_selected_archive_to_aggregate(tmp_path):
    from zipfile import ZipFile

    image = np.ones((2, 3, 4), dtype=np.float32)
    mask = np.zeros_like(image, dtype=np.uint8)
    mask[0, 1, 2] = 3
    flair, seg = save_pair(tmp_path, image, mask, np.eye(4))
    archive_path = tmp_path / "synthetic.zip"
    with ZipFile(archive_path, "w") as archive:
        for number in range(3):
            acquisition = f"BraTS-GLI-{number:05d}-000"
            archive.write(flair, f"{acquisition}/{acquisition}-t2f.nii.gz")
            archive.write(seg, f"{acquisition}/{acquisition}-seg.nii.gz")
    selection = select_patients(inspect_archive(archive_path).pairs, count=2)
    extracted = extract_selected(archive_path, selection, tmp_path / "selected")
    stats = aggregate_statistics(
        [summarize_pair(load_pair(*paths)) for paths in extracted.values()]
    )
    assert stats["validated_pairs"] == 2
    assert stats["label_voxels"]["3"] == 2
    assert stats["whole_tumor_mm3"]["mean"] == pytest.approx(1)

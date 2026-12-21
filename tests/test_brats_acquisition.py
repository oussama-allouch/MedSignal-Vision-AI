import ast
import contextlib
import hashlib
import json
import stat
from pathlib import Path
from zipfile import ZipFile, ZipInfo

import pytest

from src.data.brats_acquisition import (
    extract_selected,
    inspect_archive,
    select_patients,
    verify_archive,
)


def add_patient(archive, number, session=0, modalities=("t2f", "seg")):
    acquisition = f"BraTS-GLI-{number:05d}-{session:03d}"
    for modality in modalities:
        archive.writestr(
            f"training/{acquisition}/{acquisition}-{modality}.nii.gz",
            f"synthetic-{acquisition}-{modality}".encode(),
        )


def test_matching_and_selection(tmp_path):
    path = tmp_path / "synthetic.zip"
    with ZipFile(path, "w") as archive:
        for number in reversed(range(70)):
            add_patient(archive, number, modalities=("t1n", "t1c", "t2w", "t2f", "seg"))
        add_patient(archive, 0, session=1)
        add_patient(archive, 80, modalities=("t2f",))
        archive.writestr("unexpected-flair.nii.gz", b"unknown")
    inventory = inspect_archive(path)
    assert inventory.patient_count == 71
    assert len(inventory.pairs) == 71
    assert inventory.modalities["t2f"] == 72
    assert {issue["reason"] for issue in inventory.issues} == {
        "unrecognized_nifti_name",
        "missing_or_ambiguous_pair",
    }
    selected = select_patients(inventory.pairs)
    assert len({pair.patient_id for pair in selected}) == 60
    assert selected == select_patients(list(reversed(inventory.pairs)))
    assert selected != select_patients(inventory.pairs, seed=43)
    assert all(pair.acquisition_id.endswith("-000") for pair in selected)
    with pytest.raises(ValueError, match="Insufficient"):
        select_patients(inventory.pairs, count=71)


def test_mismatched_directories_and_ambiguous_names(tmp_path):
    path = tmp_path / "synthetic.zip"
    acquisition = "BraTS-GLI-00001-000"
    with ZipFile(path, "w") as archive:
        add_patient(archive, 1)
        archive.writestr(f"other/{acquisition}-t2f.nii.gz", b"duplicate modality")
        archive.writestr("a/BraTS-GLI-00002-000-t2f.nii.gz", b"a")
        archive.writestr("b/BraTS-GLI-00002-000-seg.nii.gz", b"b")
    inventory = inspect_archive(path)
    assert inventory.pairs == []
    assert {issue["reason"] for issue in inventory.issues} == {
        "missing_or_ambiguous_pair",
        "inconsistent_pair",
    }


def test_only_selected_niftis_are_extracted_and_reused(tmp_path):
    path = tmp_path / "synthetic.zip"
    with ZipFile(path, "w") as archive:
        for number in range(3):
            add_patient(archive, number, modalities=("t2f", "seg", "t1c"))
    selected = select_patients(inspect_archive(path).pairs, count=2)
    destination = tmp_path / "selected"
    extracted = extract_selected(path, selected, destination)
    assert len(extracted) == 2
    assert len(list(destination.rglob("*.nii.gz"))) == 4
    assert not list(destination.rglob("*-t1c.nii.gz"))
    with ZipFile(path) as archive:
        for pair in selected:
            flair, mask = extracted[pair.patient_id]
            assert flair.read_bytes() == archive.read(pair.flair_member)
            assert mask.read_bytes() == archive.read(pair.mask_member)
    first = next(iter(extracted.values()))[0]
    first.write_bytes(b"corrupt")
    assert extract_selected(path, selected, destination) == extracted
    with ZipFile(path) as archive:
        assert first.read_bytes() == archive.read(selected[0].flair_member)


@pytest.mark.parametrize("unsafe", ["../escape", "/absolute", "C:/drive", "a/../x", "a\\x"])
def test_unsafe_archive_rejected(tmp_path, unsafe):
    path = tmp_path / "unsafe.zip"
    with ZipFile(path, "w") as archive:
        add_patient(archive, 1)
        archive.writestr(unsafe, b"bad")
    if "\\" in unsafe:
        # ZipInfo normalizes backslashes when writing on Windows.
        path.write_bytes(path.read_bytes().replace(b"a/x", b"a\\x"))
    with pytest.raises(ValueError, match="Unsafe"):
        inspect_archive(path)


def test_zip_symlink_rejected(tmp_path):
    path = tmp_path / "symlink.zip"
    with ZipFile(path, "w") as archive:
        link = ZipInfo("symbolic-link")
        link.create_system = 3
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        archive.writestr(link, b"../escape")
    with pytest.raises(ValueError, match="Unsafe"):
        inspect_archive(path)


def test_duplicate_zip_member_rejected(tmp_path):
    path = tmp_path / "duplicate.zip"
    with ZipFile(path, "w") as archive:
        archive.writestr("file.txt", b"first")
        with pytest.warns(UserWarning, match="Duplicate name"):
            archive.writestr("file.txt", b"second")
    with pytest.raises(ValueError, match="Duplicate"):
        inspect_archive(path)


def test_checksum_verification(tmp_path):
    path = tmp_path / "archive.zip"
    content = b"synthetic payload"
    path.write_bytes(content)
    checksum = hashlib.md5(content, usedforsecurity=False).hexdigest()
    assert verify_archive(path, len(content), checksum) == checksum
    with pytest.raises(ValueError, match="size"):
        verify_archive(path, 1, checksum)
    with pytest.raises(ValueError, match="checksum"):
        verify_archive(path, len(content), "0" * 32)


def test_notebook_structure_and_default_acquisition_disabled():
    notebook = json.loads(
        Path("notebooks/01_brats_acquisition_eda.ipynb").read_text(encoding="utf-8")
    )
    cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    assert len(cells) == 23
    assert notebook["metadata"]["colab"]["private_outputs"] is True
    for index, cell in enumerate(cells, start=1):
        assert cell["outputs"] == []
        assert cell["execution_count"] is None
        compile("".join(cell["source"]), f"cell_{index}", "exec")
    assert "ACQUIRE_BRATS = False" in "".join(cells[8]["source"])
    assert "downloadFile=False" in "".join(cells[5]["source"])
    assert "enabled=ACQUIRE_BRATS is True" in "".join(cells[9]["source"])


@pytest.mark.parametrize("authorized,access_ok", [(False, True), (True, False)])
def test_notebook_skips_acquisition_when_disabled_or_access_missing(
    tmp_path, authorized, access_ok
):
    notebook = json.loads(
        Path("notebooks/01_brats_acquisition_eda.ipynb").read_text(encoding="utf-8")
    )
    cells = [cell for cell in notebook["cells"] if cell["cell_type"] == "code"]
    definitions = ast.parse("".join(cells[0]["source"]))
    definitions.body = [node for node in definitions.body if isinstance(node, ast.FunctionDef)]
    checks = {
        name: {"status": "passed"}
        for name in (
            "environment",
            "drive",
            "repository",
            "dependencies",
            "authentication",
            "access",
            "metadata",
            "disk",
        )
    }
    if not access_ok:
        checks["access"] = {"status": "failed"}
    namespace = {
        "contextlib": contextlib,
        "checks": checks,
        "ROOT": tmp_path,
        "DRIVE": tmp_path,
        "RUN_ID": "synthetic_test",
        "report": {"checks": checks, "dataset_downloaded_this_run": False},
        "json": json,
    }
    from datetime import UTC, datetime

    namespace.update({"datetime": datetime, "UTC": UTC})
    exec(compile(definitions, "helpers", "exec"), namespace)
    for index, cell in enumerate(cells[8:], start=9):
        source = "".join(cell["source"])
        if index == 9 and authorized:
            source = source.replace("ACQUIRE_BRATS = False", "ACQUIRE_BRATS = True")
        exec(compile(source, "cell", "exec"), namespace)
    report = json.loads((tmp_path / "logs" / "day_03_acquisition_synthetic_test.json").read_text())
    expected_status = "awaiting_acquisition" if access_ok else "needs_attention"
    assert report["overall_status"] == expected_status
    assert report["dataset_downloaded_this_run"] is False
    assert report["checks"]["download"]["status"] == "skipped"
    assert not list(tmp_path.rglob("day_03_private_manifest_*.json"))

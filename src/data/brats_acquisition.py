"""Inspect and selectively extract the versioned BraTS 2023 GLI archive."""

import hashlib
import random
import re
import shutil
import stat
import tempfile
import zlib
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path, PurePosixPath
from zipfile import ZipFile, ZipInfo

SYNAPSE_ID = "syn51514132"
VERSION = 1
ARCHIVE_NAME = "ASNR-MICCAI-BraTS2023-GLI-Challenge-TrainingData.zip"
ARCHIVE_BYTES = 13_172_616_844
ARCHIVE_MD5 = "1abc1e06776230cc440977e4472dd5e1"
PATIENT_COUNT = 60
SEED = 42
MEMBER_PATTERN = re.compile(
    r"(?P<patient>BraTS-GLI-\d+)-(?P<session>\d+)-(?P<modality>t1n|t1c|t2w|t2f|seg)\.nii\.gz"
)


@dataclass(frozen=True)
class PatientPair:
    patient_id: str
    acquisition_id: str
    flair_member: str
    mask_member: str
    selected_bytes: int


@dataclass
class Inventory:
    pairs: list[PatientPair]
    modalities: dict[str, int]
    issues: list[dict]
    member_count: int
    patient_count: int


def verify_archive(path: Path, size: int = ARCHIVE_BYTES, md5: str = ARCHIVE_MD5) -> str:
    """Check the exact published size and MD5 before examining ZIP contents."""
    if path.stat().st_size != size:
        raise ValueError("Archive size differs from the published size")
    digest = hashlib.md5(usedforsecurity=False)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(8 * 1024 * 1024), b""):
            digest.update(block)
    actual = digest.hexdigest()
    if actual != md5.lower():
        raise ValueError("Archive checksum differs from the published MD5")
    return actual


def _safe_member(info: ZipInfo) -> PurePosixPath:
    name = info.orig_filename
    parts = name.rstrip("/").split("/")
    mode = stat.S_IFMT(info.external_attr >> 16)
    if (
        not name
        or name != info.filename
        or "\\" in name
        or ":" in name
        or any(part in {"", ".", ".."} for part in parts)
        or mode not in {0, stat.S_IFREG, stat.S_IFDIR}
        or info.flag_bits & 1
    ):
        raise ValueError("Unsafe or encrypted ZIP member")
    return PurePosixPath(name)


def _index(archive: ZipFile) -> dict[str, ZipInfo]:
    members = {}
    for info in archive.infolist():
        _safe_member(info)
        if info.filename in members:
            raise ValueError("Duplicate ZIP member")
        members[info.filename] = info
    return members


def inspect_archive(path: Path) -> Inventory:
    """Read the central directory; identify pairs without decompressing images."""
    groups = defaultdict(lambda: defaultdict(list))
    modalities = Counter()
    issues = []
    with ZipFile(path) as archive:
        members = _index(archive)
        for info in members.values():
            if info.is_dir():
                continue
            member = PurePosixPath(info.filename)
            match = MEMBER_PATTERN.fullmatch(member.name)
            if match is None:
                if member.name.endswith((".nii", ".nii.gz")):
                    issues.append({"reason": "unrecognized_nifti_name", "member": info.filename})
                continue
            patient, session, modality = match.groups()
            modalities[modality] += 1
            groups[(patient, session)][modality].append(info)

        pairs = []
        for (patient, session), files in sorted(groups.items()):
            acquisition = f"{patient}-{session}"
            flair, mask = files["t2f"], files["seg"]
            if len(flair) != 1 or len(mask) != 1:
                issues.append({"reason": "missing_or_ambiguous_pair", "acquisition": acquisition})
                continue
            if (
                PurePosixPath(flair[0].filename).parent != PurePosixPath(mask[0].filename).parent
                or min(flair[0].file_size, mask[0].file_size) <= 0
            ):
                issues.append({"reason": "inconsistent_pair", "acquisition": acquisition})
                continue
            pairs.append(
                PatientPair(
                    patient,
                    acquisition,
                    flair[0].filename,
                    mask[0].filename,
                    flair[0].file_size + mask[0].file_size,
                )
            )
    return Inventory(
        pairs, dict(modalities), issues, len(members), len({patient for patient, _ in groups})
    )


def select_patients(
    pairs: list[PatientPair], count: int = PATIENT_COUNT, seed: int = SEED
) -> list[PatientPair]:
    """Sample unique patients, taking the lowest available acquisition number."""
    by_patient = {}
    for pair in sorted(
        pairs, key=lambda item: (item.patient_id, int(item.acquisition_id.rsplit("-", 1)[1]))
    ):
        by_patient.setdefault(pair.patient_id, pair)
    if count <= 0 or count > len(by_patient):
        raise ValueError("Insufficient unique paired patients for the requested sample")
    chosen = sorted(random.Random(seed).sample(sorted(by_patient), count))
    return [by_patient[patient] for patient in chosen]


def _matches_file(path: Path, info: ZipInfo) -> bool:
    if not path.is_file() or path.stat().st_size != info.file_size:
        return False
    crc = 0
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            crc = zlib.crc32(block, crc)
    return crc == info.CRC


def extract_selected(
    archive_path: Path, pairs: list[PatientPair], destination: Path
) -> dict[str, tuple[Path, Path]]:
    """Extract only selected FLAIR and segmentation bytes, atomically per file."""
    destination.mkdir(parents=True, exist_ok=True)
    root = destination.resolve()
    plans = []
    extracted = {}
    with ZipFile(archive_path) as archive:
        members = _index(archive)
        for pair in pairs:
            paths = []
            for modality, member in (("t2f", pair.flair_member), ("seg", pair.mask_member)):
                info = members[member]
                name = _safe_member(info).name
                if (
                    name != f"{pair.acquisition_id}-{modality}.nii.gz"
                    or not MEMBER_PATTERN.fullmatch(name)
                    or info.is_dir()
                ):
                    raise ValueError("Selection does not identify a valid modality")
                output = root / pair.acquisition_id / name
                if not output.resolve().is_relative_to(root) or output.is_symlink():
                    raise ValueError("Extraction destination escapes the private directory")
                if output.parent.is_symlink():
                    raise ValueError("Symbolic links are not allowed in extraction directories")
                plans.append((info, output))
                paths.append(output)
            if pair.patient_id in extracted:
                raise ValueError("Selection contains repeated patients")
            extracted[pair.patient_id] = (paths[0], paths[1])

        pending = [(info, path) for info, path in plans if not _matches_file(path, info)]
        required = sum(info.file_size for info, _ in pending)
        if shutil.disk_usage(root).free < required:
            raise OSError("Insufficient temporary disk space for the selected members")
        for info, output in pending:
            output.parent.mkdir(parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as temporary:
                temporary_path = Path(temporary.name)
                try:
                    with archive.open(info) as source:
                        shutil.copyfileobj(source, temporary, length=1024 * 1024)
                    temporary.close()
                    if not _matches_file(temporary_path, info):
                        raise ValueError("Extracted member failed size or CRC verification")
                    temporary_path.replace(output)
                finally:
                    temporary.close()
                    temporary_path.unlink(missing_ok=True)
    return extracted

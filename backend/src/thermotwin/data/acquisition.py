"""Reproducible acquisition of the open NASA-attributed Zenodo deposit.

No arbitrary archive paths are extracted and existing destinations are preserved.
"""

from datetime import datetime, timezone
import hashlib
import io
import json
from pathlib import Path
import urllib.request
import zipfile

RECORD_URL = "https://zenodo.org/records/15346912"
METADATA_URL = "https://zenodo.org/api/records/15346912"
ARCHIVE_URL = METADATA_URL + "/files/CMAPSSData.zip/content"
PUBLISHED_MD5 = "79a22f36e80606c69d0e9e4da5bb2b7a"
PUBLISHED_SIZE = 12_425_978
FD001_MEMBERS = ("train_FD001.txt", "test_FD001.txt", "RUL_FD001.txt", "readme.txt")


def verify_archive(content: bytes) -> dict:
    """Check pinned deposit identity, ZIP CRC and unique bounded allowlisted files."""
    if len(content) != PUBLISHED_SIZE or hashlib.md5(content).hexdigest() != PUBLISHED_MD5:
        raise ValueError("Archive does not match the published Zenodo size/MD5")
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        validate_members(archive)
        if archive.testzip() is not None:
            raise ValueError("ZIP CRC validation failed")
    return {"bytes": len(content), "md5": hashlib.md5(content).hexdigest(),
            "sha256": hashlib.sha256(content).hexdigest(), "zip_crc": "passed"}


def validate_members(archive: zipfile.ZipFile) -> None:
    names = archive.namelist()
    for name in FD001_MEMBERS:
        if names.count(name) != 1:
            raise ValueError(f"Expected exactly one root archive member: {name}")
        member = archive.getinfo(name)
        if member.file_size > 20_000_000 or member.flag_bits & 1:
            raise ValueError(f"Oversized/encrypted member: {name}")


def extract_fd001(archive_path: Path, destination: Path) -> dict:
    """Validate the archive then create one new directory containing selected files."""
    content = archive_path.read_bytes()
    verification = verify_archive(content)
    with zipfile.ZipFile(io.BytesIO(content)) as archive:
        # All reads/CRCs succeed before any output is created. Never extractall.
        selected = {name: archive.read(name) for name in FD001_MEMBERS}
    destination.mkdir(parents=True, exist_ok=False)
    files = {}
    for name, data in selected.items():
        (destination / name).write_bytes(data)
        files[name] = {"bytes": len(data), "sha256": hashlib.sha256(data).hexdigest()}
    return {"archive": verification, "files": files}


def acquire(destination: Path) -> dict:
    """Download metadata and archive, pin checksum, retain source metadata and hashes."""
    if destination.exists():
        raise FileExistsError(f"Refusing to overwrite {destination}")
    with urllib.request.urlopen(METADATA_URL, timeout=60) as response:
        metadata_bytes = response.read(1_000_001)
    if len(metadata_bytes) > 1_000_000:
        raise ValueError("Metadata exceeds size limit")
    metadata = json.loads(metadata_bytes)
    info = next(f for f in metadata["files"] if f["key"] == "CMAPSSData.zip")
    if info["checksum"] != "md5:" + PUBLISHED_MD5 or info["size"] != PUBLISHED_SIZE:
        raise ValueError("Deposit metadata no longer matches pinned archive")
    with urllib.request.urlopen(ARCHIVE_URL, timeout=60) as response:
        content = response.read(20_000_001)
        final_url = response.url
    verification = verify_archive(content)
    destination.mkdir(parents=True, exist_ok=False)
    archive_path = destination / "CMAPSSData.zip"
    archive_path.write_bytes(content)
    (destination / "record.json").write_bytes(metadata_bytes)
    extraction = extract_fd001(archive_path, destination / "FD001")
    manifest = {
        "record_url": RECORD_URL, "metadata_url": METADATA_URL,
        "requested_url": ARCHIVE_URL, "final_url": final_url,
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "license_from_record": metadata["metadata"]["license"]["id"],
        "metadata_sha256": hashlib.sha256(metadata_bytes).hexdigest(),
        **verification, "files": extraction["files"],
        "verification_limit": "MD5 matches repository metadata; not a cryptographic source signature",
    }
    (destination / "acquisition.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    return manifest


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Acquire checksum-pinned C-MAPSS FD001 from Zenodo")
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    print(json.dumps(acquire(args.destination), indent=2))

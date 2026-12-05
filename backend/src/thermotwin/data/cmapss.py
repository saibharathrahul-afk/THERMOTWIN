"""Strict local C-MAPSS ingestion; no fitting or automatic test-label access."""

from dataclasses import dataclass
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
from typing import Literal

import numpy as np
import pandas as pd

from thermotwin import __version__

SETTINGS = tuple(f"setting_{i:02d}" for i in range(1, 4))
SENSORS = tuple(f"sensor_{i:02d}" for i in range(1, 22))
COLUMNS = ("engine_id", "cycle", *SETTINGS, *SENSORS)
SUBSETS = ("FD001", "FD002", "FD003", "FD004")
Split = Literal["train", "test"]


class DatasetValidationError(ValueError):
    """Input violates the declared C-MAPSS schema."""


@dataclass(frozen=True)
class Dataset:
    """Validated telemetry and its source identity. Frame contains no RUL labels."""

    frame: pd.DataFrame
    subset: str
    split: Split
    filename: str
    digest: str
    byte_count: int
    source_url: str | None
    acquired_at: str | None

    @property
    def namespace(self) -> str:
        return f"{self.subset}:{self.split}"

    def manifest(self) -> dict:
        """JSON-serializable provenance and descriptive quality, not fitted features."""
        counts = self.frame.groupby("engine_id", sort=True).size()
        sensor_frame = self.frame.loc[:, list(SENSORS)]
        return {
            "schema_version": "cmapss-26-v1",
            "parser_version": __version__,
            "namespace": self.namespace,
            "filename": self.filename,
            "sha256": self.digest,
            "bytes": self.byte_count,
            "source_url": self.source_url,
            "acquired_at": self.acquired_at,
            "ingested_at": datetime.now(timezone.utc).isoformat(),
            "rows": len(self.frame),
            "engines": len(counts),
            "cycles_per_engine": {"min": int(counts.min()), "max": int(counts.max())},
            "missing_values": int(self.frame.isna().sum().sum()),
            "constant_sensors": [s for s in SENSORS if sensor_frame[s].nunique() == 1],
            "sensor_summary": {
                s: {"min": float(sensor_frame[s].min()),
                    "max": float(sensor_frame[s].max()),
                    "mean": float(sensor_frame[s].mean())}
                for s in SENSORS
            },
            "notice": "Simulated telemetry; research only; not certified maintenance software.",
        }


def load_cmapss(
    path: str | Path,
    *,
    subset: str,
    split: Split,
    source_url: str | None = None,
    acquired_at: str | None = None,
) -> Dataset:
    """Read exact bytes once and reject malformed rows rather than repairing them.

    Blank lines are ignored. Each engine must start at cycle 1 and appear in
    increasing contiguous cycle order. Globally interleaved engines are allowed.
    Acquisition metadata is caller supplied; ingestion time is recorded separately.
    """
    if subset not in SUBSETS or split not in ("train", "test"):
        raise DatasetValidationError("Expected subset FD001–FD004 and split train/test")
    path = Path(path)
    content = path.read_bytes()
    try:
        lines = content.decode("utf-8-sig").splitlines()
    except UnicodeDecodeError as exc:
        raise DatasetValidationError("Expected UTF-8 numeric text") from exc
    rows = []
    last_cycle: dict[int, int] = {}
    for line_number, line in enumerate(lines, start=1):
        fields = line.split()
        if not fields:
            continue
        if len(fields) != len(COLUMNS):
            raise DatasetValidationError(f"Line {line_number}: expected 26 fields, got {len(fields)}")
        try:
            row = [float(field) for field in fields]
        except ValueError as exc:
            raise DatasetValidationError(f"Line {line_number}: nonnumeric field") from exc
        if not np.isfinite(row).all():
            raise DatasetValidationError(f"Line {line_number}: nonfinite value")
        if any(value < 1 or value > 2**31 - 1 or not value.is_integer() for value in row[:2]):
            raise DatasetValidationError(f"Line {line_number}: IDs/cycles must be positive 32-bit integers")
        engine, cycle = map(int, row[:2])
        expected = last_cycle.get(engine, 0) + 1
        if cycle != expected:
            raise DatasetValidationError(
                f"Line {line_number}: engine {engine} expected cycle {expected}, got {cycle}"
            )
        last_cycle[engine] = cycle
        rows.append(row)
    if not rows:
        raise DatasetValidationError("Dataset contains no telemetry rows")
    frame = pd.DataFrame(rows, columns=COLUMNS)
    frame[["engine_id", "cycle"]] = frame[["engine_id", "cycle"]].astype("int64")
    return Dataset(frame, subset, split, path.name, sha256(content).hexdigest(),
                   len(content), source_url, acquired_at)


def training_rul(dataset: Dataset, *, cap: int | None = None) -> pd.Series:
    """Construct targets only from explicitly run-to-failure training histories.

    Never call on truncated test histories. Targets are returned separately from
    features so the final lifetime cannot accidentally become a feature column.
    """
    if dataset.split != "train":
        raise DatasetValidationError("RUL target construction requires run-to-failure training data")
    if cap is not None and (isinstance(cap, bool) or not isinstance(cap, int) or cap < 1):
        raise DatasetValidationError("cap must be a positive integer or None")
    frame = dataset.frame
    targets = frame.groupby("engine_id")["cycle"].transform("max") - frame["cycle"]
    if cap is not None:
        targets = targets.clip(upper=cap)
    return targets.rename("rul_cycles")

"""Explicit endpoint-label validation, isolated from feature generation."""

from pathlib import Path

import numpy as np
import pandas as pd

from thermotwin.data.cmapss import Dataset, DatasetValidationError


def load_endpoint_rul(path: Path, test: Dataset) -> pd.Series:
    """Map line i to engine i, per C-MAPSS convention; no model evaluation here."""
    if test.split != "test":
        raise DatasetValidationError("Endpoint labels require a test dataset")
    ids = sorted(int(i) for i in test.frame.engine_id.unique())
    if ids != list(range(1, len(ids) + 1)):
        raise DatasetValidationError("Official endpoint ordering requires contiguous engine IDs 1..N")
    rows = [line.split() for line in path.read_text(encoding="utf-8-sig").splitlines() if line.strip()]
    if len(rows) != len(ids) or any(len(row) != 1 for row in rows):
        raise DatasetValidationError("Expected one RUL label per test engine")
    try:
        values = [float(row[0]) for row in rows]
    except ValueError as exc:
        raise DatasetValidationError("RUL labels must be numeric") from exc
    if any(not np.isfinite(v) or v < 0 or not v.is_integer() or v > 2**31 - 1 for v in values):
        raise DatasetValidationError("RUL labels must be finite nonnegative 32-bit integers")
    return pd.Series([int(v) for v in values], index=pd.Index(ids, name="engine_id"),
                     name="endpoint_rul_cycles", dtype="int64")

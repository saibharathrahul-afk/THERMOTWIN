"""Deterministic partitions of training engines, before learned preprocessing."""

from dataclasses import asdict, dataclass
import math
import random

from thermotwin.data.cmapss import Dataset, DatasetValidationError


@dataclass(frozen=True)
class EnginePartition:
    namespace: str
    input_sha256: str
    seed: int
    fit: tuple[int, ...]
    tuning: tuple[int, ...]
    calibration: tuple[int, ...]

    def manifest(self) -> dict:
        return {"partition_version": "engine-shuffle-v1", **asdict(self)}


def partition_engines(
    dataset: Dataset, *, seed: int = 17,
    tuning_fraction: float = 0.2, calibration_fraction: float = 0.2,
) -> EnginePartition:
    """Reserve ceil(n*fraction) engines each for tuning and calibration.

    Exact IDs and source hash are persisted. This creates no model or scaler and
    does not access official test histories or labels. At least one fit engine
    must remain after reserving both groups.
    """
    if dataset.split != "train":
        raise DatasetValidationError("Only official training engines may be partitioned")
    if isinstance(seed, bool) or not isinstance(seed, int):
        raise DatasetValidationError("seed must be an integer")
    for fraction in (tuning_fraction, calibration_fraction):
        if isinstance(fraction, bool) or not isinstance(fraction, (int, float)):
            raise DatasetValidationError("fractions must be finite numbers in (0,1)")
        if not math.isfinite(fraction) or not 0 < fraction < 1:
            raise DatasetValidationError("fractions must be finite numbers in (0,1)")
    engines = sorted(int(i) for i in dataset.frame.engine_id.unique())
    tuning_count = math.ceil(len(engines) * tuning_fraction)
    calibration_count = math.ceil(len(engines) * calibration_fraction)
    if tuning_count + calibration_count >= len(engines):
        raise DatasetValidationError("Fractions/engine count leave no fit engines")
    random.Random(seed).shuffle(engines)
    tuning = tuple(sorted(engines[:tuning_count]))
    boundary = tuning_count + calibration_count
    calibration = tuple(sorted(engines[tuning_count:boundary]))
    fit = tuple(sorted(engines[boundary:]))
    return EnginePartition(dataset.namespace, dataset.digest, seed, fit, tuning, calibration)

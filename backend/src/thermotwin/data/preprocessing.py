"""Fit-engine-only standardization with strictly trailing telemetry features."""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

from thermotwin.data.cmapss import Dataset, DatasetValidationError, SENSORS
from thermotwin.data.partitions import EnginePartition


def validate_partition(dataset: Dataset, partition: EnginePartition) -> None:
    if dataset.split != "train" or partition.namespace != dataset.namespace:
        raise DatasetValidationError("Partition must belong to this training namespace")
    if partition.input_sha256 != dataset.digest:
        raise DatasetValidationError("Partition input hash mismatch")
    groups = [partition.fit, partition.tuning, partition.calibration]
    flat = [engine for group in groups for engine in group]
    if any(not group for group in groups) or len(flat) != len(set(flat)):
        raise DatasetValidationError("Partition must contain nonempty disjoint groups")
    if set(flat) != set(dataset.frame.engine_id.unique()):
        raise DatasetValidationError("Partition must cover exactly the training engines")


@dataclass
class TelemetryPreprocessor:
    subset: str
    input_sha256: str
    fit_engines: tuple[int, ...]
    sensors: tuple[str, ...]
    dropped_constants: tuple[str, ...]
    scaler: StandardScaler
    window: int

    @classmethod
    def fit(cls, dataset: Dataset, partition: EnginePartition, *, window: int = 5):
        validate_partition(dataset, partition)
        if dataset.subset != "FD001":
            raise DatasetValidationError("Condition-aware preprocessing is only designed for FD001")
        if isinstance(window, bool) or not isinstance(window, int) or window < 1:
            raise DatasetValidationError("window must be a positive integer")
        frame = dataset.frame.loc[dataset.frame.engine_id.isin(partition.fit)]
        values = frame.loc[:, list(SENSORS)]
        if not np.isfinite(values.to_numpy()).all():
            raise DatasetValidationError("Missing/nonfinite fit telemetry; imputation is disabled")
        constants = tuple(s for s in SENSORS if values[s].nunique() == 1)
        sensors = tuple(s for s in SENSORS if s not in constants)
        if not sensors:
            raise DatasetValidationError("No varying fit sensors remain")
        scaler = StandardScaler().fit(values.loc[:, list(sensors)])
        return cls(dataset.subset, dataset.digest, partition.fit, sensors, constants, scaler, window)

    def transform(self, dataset: Dataset) -> pd.DataFrame:
        """No fit/refit, labels, lifetime, future samples or cross-engine history.

        Each channel yields scaled current value, trailing mean and one-cycle
        difference. First differences are zero at each engine's first cycle.
        Operational settings are retained in raw telemetry but excluded from this
        FD001 feature baseline. Values outside training ranges are not clipped.
        """
        if dataset.subset != self.subset:
            raise DatasetValidationError("Preprocessor subset mismatch")
        if dataset.subset != "FD001":
            raise DatasetValidationError("Condition-aware preprocessing is only designed for FD001")
        if not np.isfinite(dataset.frame.loc[:, list(SENSORS)].to_numpy()).all():
            raise DatasetValidationError("Missing/nonfinite telemetry; imputation is disabled")
        frame = dataset.frame
        scaled = pd.DataFrame(self.scaler.transform(frame.loc[:, list(self.sensors)]),
                              columns=self.sensors, index=frame.index)
        features = {}
        for sensor in self.sensors:
            group = scaled[sensor].groupby(frame.engine_id, sort=False)
            features[sensor + "__z"] = scaled[sensor]
            features[sensor + "__mean"] = group.transform(
                lambda values: values.rolling(self.window, min_periods=1).mean())
            features[sensor + "__delta"] = group.diff().fillna(0.0)
        result = pd.DataFrame(features, index=frame.index)
        if not np.isfinite(result.to_numpy()).all():
            raise DatasetValidationError("Nonfinite transformed features")
        return result

    def manifest(self) -> dict:
        return {
            "preprocessing_version": "fd001-causal-v1", "subset": self.subset,
            "input_sha256": self.input_sha256, "fit_engines": self.fit_engines,
            "sensors": self.sensors, "dropped_constant_sensors": self.dropped_constants,
            "mean": self.scaler.mean_.tolist(), "scale": self.scaler.scale_.tolist(),
            "window": self.window, "min_periods": 1, "first_delta": 0,
            "imputation": "none; fail on missing/nonfinite values",
            "weighting": "each fit cycle contributes equally to mean and population variance",
            "settings": "not features in FD001 baseline; raw values preserved",
        }

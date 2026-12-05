from dataclasses import replace

import numpy as np
import pandas as pd
import pytest

from thermotwin.data.cmapss import DatasetValidationError, load_cmapss
from thermotwin.data.partitions import partition_engines
from thermotwin.data.preprocessing import TelemetryPreprocessor


def setup(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    partition = partition_engines(data)
    return data, partition


def test_statistics_and_selection_use_fit_engines_only(telemetry_file):
    data, partition = setup(telemetry_file)
    pre = TelemetryPreprocessor.fit(data, partition)
    fit = data.frame[data.frame.engine_id.isin(partition.fit)]
    np.testing.assert_allclose(pre.scaler.mean_, fit[list(pre.sensors)].mean())
    np.testing.assert_allclose(pre.scaler.scale_, fit[list(pre.sensors)].std(ddof=0))
    perturbed = data.frame.copy()
    heldout = ~perturbed.engine_id.isin(partition.fit)
    perturbed.loc[heldout, "sensor_01"] += 10000
    perturbed.loc[heldout, "sensor_02"] *= 100000
    changed = TelemetryPreprocessor.fit(replace(data, frame=perturbed), partition)
    assert changed.sensors == pre.sensors  # sensor_01 stays dropped
    np.testing.assert_array_equal(changed.scaler.mean_, pre.scaler.mean_)
    np.testing.assert_array_equal(changed.scaler.scale_, pre.scaler.scale_)


def test_transform_cannot_refit_and_excludes_id_cycle_targets(telemetry_file):
    data, partition = setup(telemetry_file)
    pre = TelemetryPreprocessor.fit(data, partition)
    before = pre.scaler.mean_.copy()
    frame = data.frame.copy()
    frame.loc[:, "sensor_02"] *= 1000
    pre.transform(replace(data, frame=frame, split="test"))
    np.testing.assert_array_equal(before, pre.scaler.mean_)
    result = pre.transform(data)
    assert result.shape == (75, 60)
    assert all(c.startswith("sensor_") for c in result)
    assert np.isfinite(result.to_numpy()).all()


def test_future_and_other_engine_changes_cannot_change_earlier_features(telemetry_file):
    data, partition = setup(telemetry_file)
    pre = TelemetryPreprocessor.fit(data, partition)
    result = pre.transform(data)
    frame = data.frame.copy()
    mask = (frame.engine_id != 10) | (frame.cycle > 5)
    frame.loc[mask, "sensor_02"] += 100000
    changed = pre.transform(replace(data, frame=frame))
    earlier = (frame.engine_id == 10) & (frame.cycle <= 5)
    pd.testing.assert_frame_equal(result.loc[earlier], changed.loc[earlier])


def test_trailing_mean_and_delta_have_independent_hand_expected_values(telemetry_file):
    data, partition = setup(telemetry_file)
    pre = TelemetryPreprocessor.fit(data, partition, window=2)
    result = pre.transform(data)
    # First engine raw sensor_02 values: 101, 102, 103.
    index = list(pre.sensors).index("sensor_02")
    mean, scale = pre.scaler.mean_[index], pre.scaler.scale_[index]
    np.testing.assert_allclose(result.loc[:2, "sensor_02__mean"],
                               (np.array([101, 101.5, 102.5]) - mean) / scale)
    np.testing.assert_allclose(result.loc[:2, "sensor_02__delta"], [0, 1/scale, 1/scale])
    first_rows = data.frame.groupby("engine_id").head(1).index
    assert (result.loc[first_rows, "sensor_02__delta"] == 0).all()


@pytest.mark.parametrize("change", ["hash", "namespace", "overlap", "missing"])
def test_invalid_partition_is_rejected(telemetry_file, change):
    data, p = setup(telemetry_file)
    changes = {"hash": {"input_sha256": "bad"}, "namespace": {"namespace": "FD001:test"},
               "overlap": {"tuning": p.fit}, "missing": {"fit": p.fit[:-1]}}
    with pytest.raises(DatasetValidationError):
        TelemetryPreprocessor.fit(data, replace(p, **changes[change]))


@pytest.mark.parametrize("window", [0, True, 1.5])
def test_bad_window(telemetry_file, window):
    data, p = setup(telemetry_file)
    with pytest.raises(DatasetValidationError):
        TelemetryPreprocessor.fit(data, p, window=window)


def test_missing_data_fails_instead_of_silent_imputation(telemetry_file):
    data, p = setup(telemetry_file)
    pre = TelemetryPreprocessor.fit(data, p)
    frame = data.frame.copy()
    frame.loc[0, "sensor_02"] = np.nan
    with pytest.raises(DatasetValidationError, match="Missing"):
        pre.transform(replace(data, frame=frame))
    fit_idx = frame[frame.engine_id.isin(p.fit)].index[0]
    frame.loc[fit_idx, "sensor_02"] = np.inf
    with pytest.raises(DatasetValidationError, match="Missing"):
        TelemetryPreprocessor.fit(replace(data, frame=frame), p)


def test_other_operating_regimes_are_not_silently_accepted(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD002", split="train")
    with pytest.raises(DatasetValidationError, match="FD001"):
        TelemetryPreprocessor.fit(data, partition_engines(data))

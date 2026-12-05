from hashlib import sha256

import pytest

from thermotwin.data.cmapss import COLUMNS, DatasetValidationError, load_cmapss, training_rul
from thermotwin.data.partitions import partition_engines


def test_schema_provenance_and_quality(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    assert tuple(data.frame.columns) == COLUMNS
    assert len(data.frame) == 75
    assert str(data.frame.engine_id.dtype) == "int64"
    manifest = data.manifest()
    assert manifest["sha256"] == sha256(telemetry_file.read_bytes()).hexdigest()
    assert manifest["source_url"] is None
    assert manifest["acquired_at"] is None
    assert manifest["engines"] == 10
    assert manifest["cycles_per_engine"] == {"min": 3, "max": 12}
    assert manifest["constant_sensors"] == ["sensor_01"]
    assert manifest["missing_values"] == 0


def test_raw_and_capped_targets_are_separate(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    raw = training_rul(data)
    capped = training_rul(data, cap=3)
    assert raw[data.frame.engine_id == 1].tolist() == [2, 1, 0]
    assert raw[data.frame.engine_id == 10].tolist() == list(range(11, -1, -1))
    assert capped.max() == 3
    assert "rul_cycles" not in data.frame
    assert data.frame.groupby("engine_id").tail(1).index.map(raw.get).tolist() == [0] * 10


def test_test_data_cannot_generate_training_targets_or_partitions(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD001", split="test")
    with pytest.raises(DatasetValidationError, match="run-to-failure"):
        training_rul(data)
    with pytest.raises(DatasetValidationError, match="training engines"):
        partition_engines(data)


def test_training_and_test_ids_have_different_namespaces(telemetry_file):
    train = load_cmapss(telemetry_file, subset="FD001", split="train")
    test = load_cmapss(telemetry_file, subset="FD001", split="test")
    assert train.frame.engine_id.equals(test.frame.engine_id)
    assert train.namespace != test.namespace


@pytest.mark.parametrize("cap", [0, -1, 1.5, True])
def test_invalid_target_cap(telemetry_file, cap):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    with pytest.raises(DatasetValidationError, match="cap"):
        training_rul(data, cap=cap)


@pytest.mark.parametrize("content,match", [
    ("", "no telemetry"),
    ("1 1 0", "26 fields"),
    (" ".join(["1", "1"] + ["0"] * 25), "26 fields"),
    (" ".join(["1", "1", "invalid"] + ["0"] * 23), "nonnumeric"),
    (" ".join(["1", "1", "nan"] + ["0"] * 23), "nonfinite"),
    (" ".join(["1", "1", "inf"] + ["0"] * 23), "nonfinite"),
    (" ".join(["1.5", "1"] + ["0"] * 24), "integers"),
    (" ".join(["0", "1"] + ["0"] * 24), "integers"),
    (" ".join(["2147483648", "1"] + ["0"] * 24), "integers"),
    (" ".join(["1", "0"] + ["0"] * 24), "integers"),
    (" ".join(["1", "2"] + ["0"] * 24), "expected cycle 1"),
])
def test_malformed_input_rejected(tmp_path, content, match):
    path = tmp_path / "bad.txt"
    path.write_text(content)
    with pytest.raises(DatasetValidationError, match=match):
        load_cmapss(path, subset="FD001", split="train")


@pytest.mark.parametrize("cycles", [[1, 1], [1, 3], [1, 2, 1]])
def test_duplicate_missing_and_reversed_cycles(tmp_path, cycles):
    path = tmp_path / "bad_cycles.txt"
    path.write_text("\n".join(" ".join(map(str, [1, c] + [0] * 24)) for c in cycles))
    with pytest.raises(DatasetValidationError, match="expected cycle"):
        load_cmapss(path, subset="FD001", split="train")


def test_interleaved_engines_and_blank_lines_allowed(tmp_path):
    path = tmp_path / "interleaved.txt"
    path.write_text("\n\n".join(" ".join(map(str, [e, c] + [0] * 24))
                                for e, c in [(2, 1), (1, 1), (2, 2), (1, 2)]))
    data = load_cmapss(path, subset="FD001", split="train")
    assert len(data.frame) == 4


@pytest.mark.parametrize("subset,split", [("FD005", "train"), ("FD001", "validation")])
def test_invalid_source_identity(telemetry_file, subset, split):
    with pytest.raises(DatasetValidationError):
        load_cmapss(telemetry_file, subset=subset, split=split)


def test_partition_is_disjoint_complete_and_reproducible(telemetry_file):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    partition = partition_engines(data)
    assert partition == partition_engines(data)
    assert partition != partition_engines(data, seed=29)
    groups = [set(partition.fit), set(partition.tuning), set(partition.calibration)]
    assert [len(group) for group in groups] == [6, 2, 2]
    assert set.union(*groups) == set(range(1, 11))
    assert not (groups[0] & groups[1] or groups[0] & groups[2] or groups[1] & groups[2])
    assert partition.input_sha256 == data.digest
    assert partition.namespace == "FD001:train"


@pytest.mark.parametrize("kwargs", [
    {"tuning_fraction": float("nan")}, {"tuning_fraction": 0},
    {"calibration_fraction": 1}, {"calibration_fraction": True},
    {"tuning_fraction": 0.8, "calibration_fraction": 0.8}, {"seed": True},
])
def test_partition_invalid_config(telemetry_file, kwargs):
    data = load_cmapss(telemetry_file, subset="FD001", split="train")
    with pytest.raises(DatasetValidationError):
        partition_engines(data, **kwargs)

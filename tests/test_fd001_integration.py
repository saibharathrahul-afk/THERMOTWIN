"""Real file checks; invoked explicitly with --fd001-root, never downloaded by pytest."""

from hashlib import sha256

import numpy as np

from thermotwin.data.cmapss import load_cmapss, training_rul
from thermotwin.data.labels import load_endpoint_rul
from thermotwin.data.partitions import partition_engines
from thermotwin.data.preprocessing import TelemetryPreprocessor


def test_real_fd001_integrity_targets_and_preprocessing(fd001_root):
    expected = {
        "train_FD001.txt": "963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8",
        "test_FD001.txt": "3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851",
        "RUL_FD001.txt": "a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca",
    }
    for name, digest in expected.items():
        assert sha256((fd001_root / name).read_bytes()).hexdigest() == digest
    train = load_cmapss(fd001_root / "train_FD001.txt", subset="FD001", split="train")
    test = load_cmapss(fd001_root / "test_FD001.txt", subset="FD001", split="test")
    assert train.frame.shape == (20631, 26)
    assert test.frame.shape == (13096, 26)
    assert train.frame.engine_id.nunique() == test.frame.engine_id.nunique() == 100
    labels = load_endpoint_rul(fd001_root / "RUL_FD001.txt", test)
    assert len(labels) == 100 and labels.index.tolist() == list(range(1, 101))
    targets = training_rul(train)
    last = train.frame.groupby("engine_id").tail(1).index
    assert (targets.loc[last] == 0).all()
    for _, group in train.frame.groupby("engine_id"):
        np.testing.assert_array_equal(targets.loc[group.index].diff().dropna(), -1)
    partition = partition_engines(train, seed=17)
    assert [len(partition.fit), len(partition.tuning), len(partition.calibration)] == [60, 20, 20]
    pre = TelemetryPreprocessor.fit(train, partition)
    assert pre.dropped_constants == ("sensor_01", "sensor_05", "sensor_10", "sensor_16", "sensor_18", "sensor_19")
    before = pre.scaler.mean_.copy()
    for dataset in (train, test):
        features = pre.transform(dataset)
        assert features.shape == (len(dataset.frame), 45)
        assert np.isfinite(features.to_numpy()).all()
    np.testing.assert_array_equal(before, pre.scaler.mean_)

import json
from pathlib import Path

import pytest

from thermotwin.data.day1 import file_digest, run


def test_analysis_preserves_existing_outputs(tmp_path):
    with pytest.raises(FileExistsError):
        run(tmp_path / "missing", tmp_path, tmp_path / "processed")
    assert list(tmp_path.iterdir()) == []


def test_real_end_to_end_analysis_and_feature_reproducibility(fd001_root, tmp_path):
    output, processed = tmp_path / "report", tmp_path / "features"
    summary = run(fd001_root.parent, output, processed)
    assert summary["train"]["rows"] == 20631
    assert summary["test"]["rows"] == 13096
    assert summary["feature_count"] == 45
    for split in ("train", "test"):
        assert "sensor_summary" not in summary[split]
        assert "constant_sensors" not in summary[split]
    assert summary["rul_validation"]["test_endpoint_count"] == 100
    assert len(summary["partition"]["fit"]) == 60
    assert "tuning/calibration/test" in summary["eda_scope"]
    assert "rul" not in " ".join(summary["feature_columns"])
    for name, expected in summary["figures_sha256"].items():
        assert file_digest(output / name) == expected
        assert (output / name).read_bytes().startswith(b"\x89PNG")
    committed = Path("reports/day1/analysis.json")
    if committed.exists():
        previous = json.loads(committed.read_text(encoding="utf-8"))
        assert summary["local_feature_sha256"] == previous["local_feature_sha256"]
    assert (output / "index.html").exists()
    original = (output / "analysis.json").read_bytes()
    with pytest.raises(FileExistsError):
        run(fd001_root.parent, output, processed)
    assert (output / "analysis.json").read_bytes() == original

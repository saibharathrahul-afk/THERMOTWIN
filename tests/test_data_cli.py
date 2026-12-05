import json
import subprocess
import sys


def test_cli_manifest_and_no_overwrite(telemetry_file, tmp_path):
    output = tmp_path / "manifest.json"
    command = [sys.executable, "-m", "thermotwin.data", str(telemetry_file),
               "--subset", "FD001", "--split", "train", "--partition", "--output", str(output)]
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    assert result.returncode == 0, result.stderr
    manifest = json.loads(output.read_text())
    assert manifest["dataset"]["rows"] == 75
    assert len(manifest["partition"]["fit"]) == 6
    original = output.read_bytes()
    result = subprocess.run(command, capture_output=True, text=True, timeout=30)
    assert result.returncode == 2
    assert output.read_bytes() == original


def test_cli_missing_input_fails_without_output(tmp_path):
    output = tmp_path / "manifest.json"
    result = subprocess.run([sys.executable, "-m", "thermotwin.data", str(tmp_path / "absent.txt"),
                             "--subset", "FD001", "--split", "train", "--output", str(output)],
                            capture_output=True, text=True, timeout=30)
    assert result.returncode == 2
    assert "error:" in result.stderr
    assert not output.exists()

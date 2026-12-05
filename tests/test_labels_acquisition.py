import io
from pathlib import Path
import zipfile

import pytest

from thermotwin.data.acquisition import FD001_MEMBERS, acquire, validate_members, verify_archive
from thermotwin.data.cmapss import DatasetValidationError, load_cmapss
from thermotwin.data.labels import load_endpoint_rul


def test_endpoint_alignment(telemetry_file, tmp_path):
    data = load_cmapss(telemetry_file, subset="FD001", split="test")
    path = tmp_path / "rul.txt"
    path.write_text("\n".join(map(str, range(10))))
    labels = load_endpoint_rul(path, data)
    assert labels.index.tolist() == list(range(1, 11))
    assert labels.loc[1] == 0 and labels.loc[10] == 9
    with pytest.raises(DatasetValidationError):
        load_endpoint_rul(path, load_cmapss(telemetry_file, subset="FD001", split="train"))


@pytest.mark.parametrize("content", ["1\n", "\n".join(["nan"]*10),
                                     "\n".join(["-1"]*10), "\n".join(["1.5"]*10),
                                     "\n".join(["1 2"]*10), "\n".join(["bad"]*10)])
def test_bad_endpoint_labels(telemetry_file, tmp_path, content):
    data = load_cmapss(telemetry_file, subset="FD001", split="test")
    path = tmp_path / "rul.txt"
    path.write_text(content)
    with pytest.raises(DatasetValidationError):
        load_endpoint_rul(path, data)


def test_corrupt_archive_rejected():
    with pytest.raises(ValueError, match="published"):
        verify_archive(b"corrupt")


@pytest.mark.parametrize("names", [list(FD001_MEMBERS)[1:],
                                   ["../" + name for name in FD001_MEMBERS]])
def test_missing_and_traversal_members_rejected(names):
    data = io.BytesIO()
    with zipfile.ZipFile(data, "w") as archive:
        for name in names:
            archive.writestr(name, "0")
    with zipfile.ZipFile(data) as archive:
        with pytest.raises(ValueError, match="root archive member"):
            validate_members(archive)


def test_existing_acquisition_destination_preserved(tmp_path):
    with pytest.raises(FileExistsError):
        acquire(tmp_path)
    assert list(tmp_path.iterdir()) == []

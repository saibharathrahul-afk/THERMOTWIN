"""Synthetic fixtures only; not NASA benchmark records."""

import pytest


@pytest.fixture
def telemetry_file(tmp_path):
    path = tmp_path / "synthetic_train.txt"
    lines = []
    for engine in range(1, 11):
        for cycle in range(1, engine + 3):
            values = [engine, cycle, 0, 0, 0, *[100 + i * cycle for i in range(21)]]
            lines.append("  ".join(map(str, values)) + "  ")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path

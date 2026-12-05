"""Reproduce Day 1 validation, causal features and fit-engine-only EDA.

Usage: python -m thermotwin.data.day1 --raw data/raw/cmapss
No network, model fitting, test-RUL evaluation or database side effects.
"""

from datetime import datetime, timezone
from hashlib import sha256
from importlib.metadata import version
import json
import os
from pathlib import Path
import platform
import time
import zipfile

import pandas as pd

from thermotwin.data.acquisition import FD001_MEMBERS, RECORD_URL, verify_archive
from thermotwin.data.cmapss import SENSORS, DatasetValidationError, load_cmapss, training_rul
from thermotwin.data.labels import load_endpoint_rul
from thermotwin.data.partitions import partition_engines
from thermotwin.data.preprocessing import TelemetryPreprocessor


def file_digest(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def figures(fit: pd.DataFrame, sensors: tuple[str, ...], output: Path) -> list[str]:
    # Keep Matplotlib caches in the workspace, not the user's global profile.
    os.environ.setdefault("MPLCONFIGDIR", str(Path.cwd() / "artifacts" / "matplotlib-cache"))
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
    attribution = "NASA PCoE via Zenodo 15346912 (CC BY 4.0) | THERMOTWIN derived analysis | Research only"
    fig, axes = plt.subplots(1, 2, figsize=(13, 4.8))
    lifetimes = fit.groupby("engine_id").cycle.max()
    axes[0].hist(lifetimes, bins=12, color="#126c91", edgecolor="white")
    axes[0].set(xlabel="Run-to-failure lifetime (cycles)", ylabel="Fit engines",
                title=f"Lifetime distribution: {len(lifetimes)} fit engines")
    counts = fit[list(SENSORS)].nunique()
    axes[1].bar(range(21), counts, color=["#b24a35" if v == 1 else "#126c91" for v in counts])
    axes[1].set_xticks(range(21), [s[-2:] for s in SENSORS], rotation=60)
    axes[1].set(yscale="log", xlabel="Sensor ID", ylabel="Distinct observed values (log scale)",
                title="Fit-only variation; red = exactly constant")
    fig.suptitle("THERMOTWIN • FD001 data overview", fontweight="bold")
    fig.text(0.5, 0.015, attribution, ha="center", fontsize=8)
    fig.tight_layout(rect=(0, .05, 1, .95))
    fig.savefig(output / "overview.png", dpi=160)
    plt.close(fig)

    fig, axes = plt.subplots(2, 2, figsize=(12, 8))
    for ax, sensor in zip(axes.flat, ("sensor_02", "sensor_04", "sensor_11", "sensor_15")):
        group = fit.groupby("cycle")[sensor]
        mean = group.mean()
        low, high = group.quantile(.1), group.quantile(.9)
        ax.fill_between(mean.index, low, high, color="#126c91", alpha=.18,
                        label="10–90% observed engine range")
        ax.plot(mean.index, mean, color="#126c91", linewidth=1.5, label="Mean across surviving fit engines")
        ax.set(title=sensor, xlabel="Observed operating cycle", ylabel="Original sensor value (units unverified)")
    axes[0, 0].legend(fontsize=8)
    fig.suptitle("FD001 • Retrospective fit-engine trends", fontweight="bold")
    fig.text(.5, .045, "Engine count decreases at late cycles. Shaded bands describe observations, not RUL uncertainty.",
             ha="center", fontsize=9)
    fig.text(.5, .015, attribution, ha="center", fontsize=8)
    fig.tight_layout(rect=(0, .08, 1, .96))
    fig.savefig(output / "sensor_trends.png", dpi=160)
    plt.close(fig)

    correlation = fit[list(sensors)].corr(method="spearman")
    fig, ax = plt.subplots(figsize=(9, 8))
    plot = ax.imshow(correlation, cmap="RdBu_r", vmin=-1, vmax=1)
    labels = [s[-2:] for s in sensors]
    ax.set_xticks(range(len(labels)), labels)
    ax.set_yticks(range(len(labels)), labels)
    ax.set(xlabel="Sensor ID", ylabel="Sensor ID", title="Fit-only sensor Spearman correlations")
    fig.colorbar(plot, ax=ax, label="Spearman correlation")
    fig.text(.5, .06, "Pooled cycles are correlated samples; this is descriptive, not causal or inferential.",
             ha="center", fontsize=9)
    fig.text(.5, .025, attribution, ha="center", fontsize=8)
    fig.tight_layout(rect=(0, .09, 1, 1))
    fig.savefig(output / "correlation.png", dpi=160)
    plt.close(fig)
    return ["overview.png", "sensor_trends.png", "correlation.png"]


def run(raw: Path, output: Path, processed: Path) -> dict:
    """Validate provenance before writing any newly generated analysis directory."""
    started = time.perf_counter()
    if output.exists() or processed.exists():
        raise FileExistsError("Analysis/processed destination exists; choose new directories")
    acquisition = json.loads((raw / "acquisition.json").read_text(encoding="utf-8"))
    archive = verify_archive((raw / "CMAPSSData.zip").read_bytes())
    if acquisition["sha256"] != archive["sha256"] or acquisition["record_url"] != RECORD_URL:
        raise DatasetValidationError("Acquisition source/archive mismatch")
    with zipfile.ZipFile(raw / "CMAPSSData.zip") as source:
        for name in FD001_MEMBERS:
            digest = file_digest(raw / "FD001" / name)
            if (digest != acquisition["files"][name]["sha256"]
                    or digest != sha256(source.read(name)).hexdigest()):
                raise DatasetValidationError(f"Extracted-file hash mismatch: {name}")
    train, test = [load_cmapss(raw / "FD001" / f"{split}_FD001.txt", subset="FD001", split=split,
                               source_url=acquisition["requested_url"], acquired_at=acquisition["retrieved_at"])
                   for split in ("train", "test")]
    labels = load_endpoint_rul(raw / "FD001" / "RUL_FD001.txt", test)
    target = training_rul(train)
    terminal = train.frame.groupby("engine_id").tail(1).index
    if not (target.loc[terminal] == 0).all():
        raise DatasetValidationError("Terminal training RUL must be zero")
    for _, group in train.frame.groupby("engine_id"):
        if not (target.loc[group.index].diff().dropna() == -1).all():
            raise DatasetValidationError("Training RUL must decrease by one each cycle")
    partition = partition_engines(train, seed=17)
    preprocessor = TelemetryPreprocessor.fit(train, partition, window=5)
    transformed = {"train": preprocessor.transform(train), "test": preprocessor.transform(test)}
    output.mkdir(parents=True)
    processed.mkdir(parents=True)
    feature_hashes = {}
    for split, dataset in (("train", train), ("test", test)):
        frame = transformed[split]
        # Keys are metadata columns in exports; they are not predictive features.
        export = pd.concat([dataset.frame[["engine_id", "cycle"]], frame], axis=1)
        path = processed / f"{split}_features.csv"
        export.to_csv(path, index=False, float_format="%.10g", lineterminator="\n")
        feature_hashes[path.name] = file_digest(path)
    target_path = processed / "train_targets.csv"
    pd.concat([train.frame[["engine_id", "cycle"]], target], axis=1).to_csv(
        target_path, index=False, lineterminator="\n")
    feature_hashes[target_path.name] = file_digest(target_path)
    fit = train.frame.loc[train.frame.engine_id.isin(partition.fit)]
    names = figures(fit, preprocessor.sensors, output)
    sensor_analysis = {
        sensor: {"nunique": int(fit[sensor].nunique()), "std_population": float(fit[sensor].std(ddof=0))}
        for sensor in SENSORS
    }
    # Generic Dataset.manifest also offers sensor descriptive statistics. Exclude
    # these from full-split reports so held-out sensors do not become EDA inputs.
    quality = {
        split: {key: value for key, value in dataset.manifest().items()
                if key not in ("sensor_summary", "constant_sensors")}
        for split, dataset in (("train", train), ("test", test))
    }
    summary = {
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "notice": "Research prototype; not certified aircraft maintenance software",
        "acquisition": acquisition, "train": quality["train"], "test": quality["test"],
        "partition": partition.manifest(), "preprocessing": preprocessor.manifest(),
        "feature_rows": {split: len(frame) for split, frame in transformed.items()},
        "feature_count": len(transformed["train"].columns),
        "feature_columns": transformed["train"].columns.tolist(),
        "local_feature_sha256": feature_hashes,
        "rul_validation": {"train_terminal_zeros": True, "train_step_decrements": True,
                           "target_cap": None, "test_endpoint_count": len(labels),
                           "test_engine_order": "ascending IDs 1..100",
                           "test_labels_used_for": "integrity/format/alignment only; no fit or evaluation"},
        "fit_only_sensor_analysis": sensor_analysis,
        "eda_scope": "60 fit engines only; no tuning/calibration/test sensor EDA",
        "figures_sha256": {name: file_digest(output / name) for name in names},
        "environment": {"python": platform.python_version(), "platform": platform.platform(),
                        "packages": {p: version(p) for p in ["numpy", "pandas", "scipy", "scikit-learn", "matplotlib"]}},
        "source_sha256": {path.name: file_digest(path) for path in Path(__file__).parent.glob("*.py")},
        "elapsed_seconds": round(time.perf_counter() - started, 3),
    }
    (output / "analysis.json").write_text(json.dumps(summary, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    html = """<!doctype html><html lang="en"><meta charset="utf-8"><title>THERMOTWIN — Day 1</title>
<style>body{font:17px system-ui;max-width:1100px;margin:40px auto;padding:0 24px;color:#173340;background:#f6f9fa}
img{width:100%;background:white;margin:12px 0 30px}p{line-height:1.55}a{color:#126c91}</style>
<h1>THERMOTWIN — FD001 / Day 1</h1><p>Research prototype. Not certified aircraft maintenance software.</p>
<p>Verified 20,631 training rows and 13,096 test rows, 100 engines each. Missing/nonfinite observations: zero.
Train/test namespaces are separate. Endpoint labels were checked structurally; no prediction errors were examined.</p>
<p>Preprocessing uses 60 fit engines; tuning and calibration reserve 20 each. Six exact-constant sensors removed;
15 retained channels yield 45 causal features. Sensor 06 is low variation and is retained under this rule.</p>
<p>All plots below use fit engines only. Late-cycle cohorts shrink as engines fail; pooled correlations are descriptive.
Observed sensor bands are not RUL prediction intervals. Physical sensor units remain unverified.</p>
<h2>Fit-engine overview</h2><img alt="Fit engine lifetime histogram and sensor distinct-value counts" src="overview.png">
<h2>Retrospective sensor trends</h2><img alt="Four sensor means and observed ranges by operating cycle" src="sensor_trends.png">
<h2>Sensor correlation</h2><img alt="Fit-only Spearman correlation matrix" src="correlation.png">
<p>Source: <a href="https://zenodo.org/records/15346912">NASA PCoE via Zenodo 15346912</a>, CC BY 4.0.
Derived analysis by P Sai Bharath / THERMOTWIN. Raw bytes unchanged; features and figures are project-generated.</p>
<p><a href="analysis.json">Download provenance, partitions and analysis JSON</a></p></html>"""
    (output / "index.html").write_text(html, encoding="utf-8")
    return summary


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path, default=Path("data/raw/cmapss"))
    parser.add_argument("--output", type=Path, default=Path("reports/day1"))
    parser.add_argument("--processed", type=Path, default=Path("data/processed/day1"))
    args = parser.parse_args()
    result = run(args.raw, args.output, args.processed)
    print(json.dumps({"train_rows": result["train"]["rows"], "test_rows": result["test"]["rows"],
                      "features": result["feature_count"], "elapsed_seconds": result["elapsed_seconds"],
                      "report": str(args.output / "index.html")}, indent=2))

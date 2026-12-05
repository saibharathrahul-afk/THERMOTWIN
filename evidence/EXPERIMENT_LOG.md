# Experiment log

## ENV-001 — 2026-12-05 — host audit

Commands: Get-ChildItem -Force; git --version; python --version; node --version; Python importlib.util.find_spec and importlib.metadata.version for core packages; direct imports of pytest/numpy/pandas/sklearn/fastapi/httpx.

Observed: empty workspace; Git 2.52.0.windows.1; Python 3.11.9; Node 24.18.0. Package discovery succeeded, but actual sklearn import failed with NumPy ABI error through SciPy 1.11.2 against NumPy 2.4.6. This is a failed environment check, not a passed ML test. No host packages changed. Action: use isolated environment for implementation.

## SRC-001 — 2026-12-05 — source verification

Official NASA PCoE item 6 and NASA catalog inspected. Catalog legacy archive retrieval failed through web tool; PCoE archive link found but bytes not downloaded at M0. Official GfG page inspected; workshop eight-stage names and judging rubric not found. URLs/details in docs/DATASET_CARD.md and docs/COMPETITION_VERIFICATION.md. Searches are discovery evidence, not official-rule confirmation.

No predictive benchmark, numerical solver validation or performance experiment has run yet. Future entries must include input hashes/config, environment, command, actual results and failure notes.

## DOC-001 — 2026-12-05 — M0 repository checks

Parsed pyproject.toml with Python tomllib and checked relative Markdown links across 18 root/docs/evidence files: zero missing targets. git diff --check passed (new files were still untracked, so this does not validate their whitespace). Created isolated .venv successfully with Python 3.11.9. No application tests apply to the documentation-only foundation; core modules are explicit placeholders.

## DATA-001 — 2026-12-05 — archive acquisition failure

Attempted urllib.request.urlopen of https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip (NASA PCoE item 6 source). Initial sandbox request failed with WinError 10013. Retried with approved elevated network access: HTTP 403 Forbidden. Browser retrieval also failed for both this link and NASA's legacy archive URL. No local dataset bytes, archive hash or verified dataset counts exist. Real-data ingestion gate remains pending; no third-party mirror used.

## ENV-002 — 2026-12-05 — isolated environment

python -m venv .venv succeeded. Initial .venv\\Scripts\\python -m pip install -e ".[dev]" failed due sandbox network restriction fetching build dependencies. Retried with approved network access; installation succeeded. .venv\\Scripts\\python -m pip check: no broken requirements. Actual imports succeeded: NumPy 2.4.6, Pandas 2.3.3, SciPy 1.17.1, Scikit-learn 1.9.1, FastAPI 0.165.2, HTTPX 0.29.0, Pytest 9.2.0. Resolved dependencies saved via pip freeze --exclude-editable to requirements-dev.lock.txt. Host global packages unchanged.

## DATA-002 — 2026-12-05 — local reader and partition tests

Command: .venv\\Scripts\\python -m pytest -q. Result: **34 passed in 6.14s**, no failures. Input: generated synthetic fixture, 10 engines and 75 rows; not NASA telemetry. Includes CLI subprocess integration tests and schema/provenance/target/partition unit tests. Fixture engine partition is 6 fit / 2 tuning / 2 calibration. No measured predictive accuracy, learned-transform leakage result or physical validation is implied. NASA ingestion and model-pipeline leakage gates remain pending.

Final repository checks: relative Markdown link validation across 18 root/docs/evidence files found zero missing targets; TOML parse and git diff --check passed. git check-ignore confirmed .venv, raw telemetry and model artifacts are excluded. git remote -v was empty. Added .gitattributes for consistent LF source text. Git index writes require approved escalation under this workspace's read-only .git sandbox policy; commit commands use a workspace-scoped safe.directory setting because of Windows ownership boundaries.

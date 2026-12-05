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

## DAY1-AUDIT — 2026-12-05

Resumed clean tree at e48b9ec; both previous commits preserved, no remote configured. Existing tests: 34 passed in 4.20s. GitHub CLI absent. GitHub integration discovered but not confirmed connected. Git credential manager authenticated noninteractively as saibharathrahul-afk; credentials captured privately in memory, never printed/saved. Public repository lookup returned 404 (absence or private visibility, not definitive proof of absence). Publication is authorized by the owner's Day 1 push instruction; no other repository is in scope.

## DAY1-DATA — licensed deposit and preprocessing

NASA catalog and NASA-linked PHM mirror inspected. Separately identified open NASA-attributed Zenodo record 15346912 provides CMAPSSData.zip, CC BY 4.0 and published MD5. Initial metadata request hit sandbox WinError 10013; approved network retry succeeded. Downloaded 12,425,978 bytes; published MD5 matched; SHA-256 and ZIP CRC passed. First inspection download remains preserved in ignored data/raw/zenodo-15346912. Implemented acquisition command then ran successfully into data/raw/cmapss, retaining record.json, acquisition.json and safely allowlisted files. Hashes in evidence/day1/acquisition.json; no raw data committed.

Verified 20,631 train / 13,096 test rows, 100 engines per split, no missing/nonfinite values or invalid cycles. Readme inspected; terminal sensor-number typo documented. Training RUL terminal zeros/decrements checked; 100 test endpoint labels checked only for count/type/alignment. No predictive evaluation performed.

Implemented fit-only exact-constant selection, StandardScaler, trailing mean/difference features and partition validation. Seed 17 yields 60/20/20 engines; fit-only filtering retains 15 sensors/45 features. Matplotlib installed only in .venv and resolved dependency snapshot refreshed. pip check passes.

Validation progression: 57 fixture tests passed in 6.34s. First real-data invocation with a space-separated custom option failed during pytest option discovery; corrected invocation explicitly selects tests and uses --fd001-root=... . Command `.venv\Scripts\python -m pytest tests -q --fd001-root=data/raw/cmapss/FD001`: **59 passed in 7.65s**. Includes pinned real-file hashes, endpoint alignment and finite features, future/other-engine perturbation and fit-statistic leakage tests. No prediction metric is claimed.

## DAY1-EDA — analysis and final tests

Analysis command validates extracted bytes against both manifest and checksum-pinned ZIP. Exports ignored local features/targets, records versions/state/hashes, generates three fit-only Matplotlib PNGs and HTML/JSON. First run succeeded in 8.28s with a denied global-profile font-cache warning. Moved cache into workspace artifacts and regenerated in 6.428s without warning; final generated files refreshed into reports/day1/. No raw/feature CSV in Git. Visually inspected all PNGs: readable titles/axes/attribution, no clipping, caveats visible.

Final `.venv\Scripts\python -m pytest tests -q --fd001-root=data/raw/cmapss/FD001 --junitxml=artifacts/day1-tests.xml`: **61 passed in 13.35s**, no skips. Includes real-file full analysis reproduction; regenerated CSV hashes match retained analysis. Actual JUnit cases summarized in evidence/day1/test_results.json. No Day 2 model or physics code implemented.

Artifact checks: an inline PowerShell/Python check exited 1 without diagnostics; replaced it with scripts/check_day1_artifacts.py. The script passed: 20 Markdown files, zero missing local links, report source/figure hashes match current files, HTML assets exist, TOML parses. git diff --check passed; pip check passed again after Matplotlib install. git check-ignore confirms raw data, derived feature CSVs and font cache are excluded; git ls-files data/artifacts lists only .gitkeep files.

## DAY1-PUBLISH — completed steps

Created public saibharathrahul-afk/THERMOTWIN after authenticated account check; API confirmed newly created, empty repository. Configured origin for this target and successfully pushed main with preserved 9d88cd7/e48b9ec and data milestone 0b9f63e. No existing repository modified. Final report/evidence commit IDs and remote verification follow in evidence/day1/PUBLICATION.md after actual publication.

Analysis/report commit 8f2b6f1 was successfully pushed. git ls-remote confirmed exact full local/remote hash match; receipt at evidence/day1/remote_verification.json. Final review found full-split generic manifests contained sensor descriptive fields even though plots and preprocessing were fit-only. Removed sensor_summary/constant_sensors from full-split report manifests, added regression assertions, regenerated pipeline in 10.716s and reran tests. No predictive fitting/tuning occurred; feature CSV hashes remain unchanged. Artifact/source hash checker passed after regeneration. Final closeout publication is checked after its actual commit/push.

Reviewed final suite: **61 passed in 24.22s**, no failures/skips, same full-suite command with actual FD001 root and JUnit output. Updated machine-readable test evidence from this latest XML; prior timings above remain historical. No code changed after this suite; closeout only updates reports/evidence/publication records.

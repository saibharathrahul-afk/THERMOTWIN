# Experiment log

## ENV-001 — 2026-12-05 — host audit

Commands: Get-ChildItem -Force; git --version; python --version; node --version; Python importlib.util.find_spec and importlib.metadata.version for core packages; direct imports of pytest/numpy/pandas/sklearn/fastapi/httpx.

Observed: empty workspace; Git 2.52.0.windows.1; Python 3.11.9; Node 24.18.0. Package discovery succeeded, but actual sklearn import failed with NumPy ABI error through SciPy 1.11.2 against NumPy 2.4.6. This is a failed environment check, not a passed ML test. No host packages changed. Action: use isolated environment for implementation.

## SRC-001 — 2026-12-05 — source verification

Official NASA PCoE item 6 and NASA catalog inspected. Catalog legacy archive retrieval failed through web tool; PCoE archive link found but bytes not downloaded at M0. Official GfG page inspected; workshop eight-stage names and judging rubric not found. URLs/details in docs/DATASET_CARD.md and docs/COMPETITION_VERIFICATION.md. Searches are discovery evidence, not official-rule confirmation.

No predictive benchmark, numerical solver validation or performance experiment has run yet. Future entries must include input hashes/config, environment, command, actual results and failure notes.

## DOC-001 — 2026-12-05 — M0 repository checks

Parsed pyproject.toml with Python tomllib and checked relative Markdown links across 18 root/docs/evidence files: zero missing targets. git diff --check passed (new files were still untracked, so this does not validate their whitespace). Created isolated .venv successfully with Python 3.11.9. No application tests apply to the documentation-only foundation; core modules are explicit placeholders.

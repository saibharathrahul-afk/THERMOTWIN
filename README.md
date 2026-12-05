# THERMOTWIN

**AI-Assisted Digital Twin for Commercial Aircraft Engine Health and Performance Degradation Analysis**

Developer: **P Sai Bharath**, Aeronautical Engineering Student. Solo project.

Research prototype for historical telemetry replay, degradation analysis and remaining useful life (RUL) experiments. **Not certified aircraft maintenance software.** Outputs must not guide operational maintenance, dispatch or airworthiness decisions.

## Current state

**Day 1 of 15: dataset acceptance passed.** Existing work is preserved and extended with verified FD001 acquisition, provenance/quality checks, training RUL validation, engine-disjoint partitions, fit-only causal preprocessing and sensor EDA. All 61 tests pass, including real-data and analysis integration tests. No trained RUL model, validated turbofan solver, dashboard or deployed application exists yet. [Day 1 report](docs/DAY_1_REPORT.md) · [Sensor analysis](reports/day1/index.html) · [Roadmap](ROADMAP.md).

Planned stack: Python 3.11, FastAPI, NumPy, Pandas, Scikit-learn, SQLite; React/TypeScript and Plotly; Pytest; Docker Compose. No paid API is required at runtime.

## Development

```powershell
python -m venv .venv
.venv\Scripts\python -m pip install -r requirements-dev.lock.txt
.venv\Scripts\python -m pip install --no-deps -e .
.venv\Scripts\python -m pytest
```

The lock records the working Python 3.11 Windows environment; Linux/container verification is pending. For dependency updates, resolve from `pyproject.toml` in an isolated environment and rerun checks.

Validate locally acquired telemetry (does not read official test RUL labels):

```powershell
.venv\Scripts\python -m thermotwin.data data/raw/cmapss/FD001/train_FD001.txt --subset FD001 --split train --partition --output data/processed/fd001-manifest.json
```

The input file must already exist. The CLI refuses to overwrite an existing manifest. Source URL/acquisition time can be supplied with `--source-url`/`--acquired-at`; missing metadata is recorded as unknown. Quality summaries describe the file and must not be used as test-informed feature selection. Training partitions reserve 20% of engines each for tuning/calibration, with seed 17; exact IDs and file hash are recorded.

Dataset downloads and feature/model artifacts remain outside Git. Consult [the dataset card](docs/DATASET_CARD.md) for attribution, license scope and hashes. Reproduce acquisition and analysis:

```powershell
.venv\Scripts\python -m thermotwin.data.acquisition data/raw/cmapss
.venv\Scripts\python -m thermotwin.data.day1 --raw data/raw/cmapss --output reports/day1-reproduced --processed data/processed/day1-reproduced
.venv\Scripts\python -m pytest tests -q --fd001-root=data/raw/cmapss/FD001
```

Commands refuse existing output directories. Open the generated index.html locally; it is a static research report, not the application dashboard. Fixture tests need no NASA files; real-data tests are skipped unless explicitly given `--fd001-root`. Test endpoint labels were structurally verified only, with no predictive evaluation.

![FD001 fit-engine overview](reports/day1/overview.png)

## Engineering plan

- [Problem and scope](docs/PROBLEM_STATEMENT.md)
- [Requirements and acceptance criteria](docs/REQUIREMENTS.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Validation plan](docs/VALIDATION_PLAN.md)
- [Dataset card](docs/DATASET_CARD.md), [model card](docs/MODEL_CARD.md), [limitations](docs/LIMITATIONS.md)
- [Phase 0 audit and report](docs/PHASE_0_REPORT.md)
- [Evidence pack index](evidence/README.md)

## Competition and publication

Build with Codex — GeeksforGeeks × OpenAI. The supplied judging weights and eight-stage evidence requirement remain pending verification against official workshop rules. See [competition verification](docs/COMPETITION_VERIFICATION.md).

Public repository: https://github.com/saibharathrahul-afk/THERMOTWIN. Created with owner authorization in the Day 1 instruction; earlier local history preserved. Raw data and credentials are excluded. Publication does not certify the application or establish competition eligibility.

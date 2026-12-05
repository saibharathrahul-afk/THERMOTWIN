# THERMOTWIN

**AI-Assisted Digital Twin for Commercial Aircraft Engine Health and Performance Degradation Analysis**

Developer: **P Sai Bharath**, Aeronautical Engineering Student. Solo project.

Research prototype for historical telemetry replay, degradation analysis and remaining useful life (RUL) experiments. **Not certified aircraft maintenance software.** Outputs must not guide operational maintenance, dispatch or airworthiness decisions.

## Current state

Phase 0 engineering foundation is complete, with external competition verification pending. M1 now provides a strict local telemetry reader, provenance/quality manifests, training RUL targets, deterministic engine partitions and CLI. Its 34 tests use synthetic fixtures; the NASA-linked archive returned HTTP 403, so real FD001 validation remains pending. No trained model, validated turbofan solver, dashboard or deployed release exists yet. Implementation progress is tracked in [ROADMAP.md](ROADMAP.md).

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
.venv\Scripts\python -m thermotwin.data data/raw/train_FD001.txt --subset FD001 --split train --partition --output data/processed/fd001-manifest.json
```

The input file must already exist. The CLI refuses to overwrite an existing manifest. Source URL/acquisition time can be supplied with `--source-url`/`--acquired-at`; missing metadata is recorded as unknown. Quality summaries describe the file and must not be used as test-informed feature selection. Training partitions reserve 20% of engines each for tuning/calibration, with seed 17; exact IDs and file hash are recorded.

Dataset downloads and model artifacts remain outside version control. Consult [the dataset card](docs/DATASET_CARD.md) before acquiring data. An accessible catalog entry is not proof of a successful archive download.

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

Proposed public repository: https://github.com/saibharathrahul-afk/THERMOTWIN. **Not created or published; owner approval required.** No existing repositories will be modified.

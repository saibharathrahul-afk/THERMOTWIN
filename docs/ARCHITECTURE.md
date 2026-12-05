# Architecture

Status: proposed Phase 0 architecture. Preferred stack retained. Domain modules can progress independently; full physics and uncertainty designs require checkpoints.

```mermaid
flowchart LR
  RAW[Local C-MAPSS files] --> DATA[Validate and record provenance]
  DATA --> FEAT[Causal feature pipeline]
  FEAT --> FIT[Offline fit / tune / calibrate]
  FIT --> ART[Versioned model artifacts]
  DATA --> REPLAY[Telemetry replay]
  ART --> PRED[RUL inference]
  REPLAY --> PRED
  CFG[Scenario config and seed] --> PHYS[Educational turbofan solver]
  PHYS --> SCEN[Explicitly synthetic replay]
  REPLAY --> API[FastAPI services]
  PRED --> API
  SCEN --> API
  API <--> DB[(SQLite run metadata)]
  API --> UI[React TypeScript Plotly]
  API --> REPORT[Downloadable assessment]
```

## Boundaries and data contracts

TelemetryRecord: subset, source_split, engine_id, cycle, three settings and sensor_01–sensor_21. Unique identity includes subset and source_split; numeric IDs alone are insufficient.

DatasetManifest: source URL, retrieved timestamp, local file hashes, schema version, input quality summary. PartitionManifest: seed, exact fit/tune/calibration IDs, input hashes. TrainingRun: immutable config, dependency versions, feature list, target policy, metrics and artifact hashes. Prediction: run ID, engine identity, cycle cutoff, RUL in cycles, interval bounds/nominal level/method, out-of-distribution status. PhysicsResult: SI station states, thrust/fuel metrics when supported, input assumptions and balance residuals. No physical quantities inferred from unnamed telemetry by default.

SQLite stores manifests, experiment metadata, prediction/run references and scenario configs; arrays/models live under ignored data/ and artifacts/. JSON manifests provide portable experiment provenance. No database layer is needed for the initial pure data functions.

## Proposed service surface (not implemented)

GET /health; GET /datasets; GET /datasets/{id}/engines; GET /engines/{id}/telemetry?through_cycle=t; POST /predictions; POST /scenarios; GET /experiments; GET /reports/{run_id}. Engine IDs in HTTP resources are opaque composite keys. Import initially uses a local CLI, avoiding unsafe arbitrary-path web uploads. Training is an explicit offline command; requests never trigger fitting.

## ADR-001: offline FD001 first — adopted for initial data implementation

FD001 limits operating-condition complexity so leakage controls and baseline results can be tested before regime normalization. FD002–004 need a separate design for condition-aware transforms learned only from fit data. Cost: narrower initial conclusions. No deep model or paid LLM required.

## ADR-002: separate physics and telemetry — proposed checkpoint

Use a steady, zero-dimensional, separate-flow turbofan cycle with ideal-gas constant properties as an educational scenario solver. Begin with validated compressor/turbine relations. Before implementing the complete cycle, fix station notation, core/bypass mass flows, shaft-work balance, fuel mass treatment and choked/unchoked nozzle handling in a reviewed equation specification.

No claim of matching a named commercial engine; no component maps, transient spool dynamics, bleed/cooling or installation effects initially. Do not map C-MAPSS sensor trends to component efficiencies without an identifiable, independently validated calibration. This avoids treating a scenario illustration as a calibrated hybrid twin.

## ADR-003: uncertainty sampling — proposed checkpoint

Use a split-conformal absolute-residual baseline after selecting a point model, with fit/tuning/calibration engines separated. Calibration and evaluation must use a prespecified single truncated endpoint per engine to address within-engine correlation. The truncation rule, minimum history and endpoint distribution require a decision before calibration. Replay intervals at arbitrary cycles are exploratory unless validated for that sampling scheme. Report nominal coverage, empirical coverage, width and distribution-shift caveats.

## ADR-004: reports and runtime

Use HTML engineering reports first; PDF is optional after core functionality. Docker Compose is the planned local runnable release. No cloud service is required. React/TypeScript source will be introduced at the application milestone; frontend/ currently records that boundary only.

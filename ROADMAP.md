# Roadmap

Planning budget: 30 working calendar days, roughly 2–4 focused hours/day. Dates are relative to actual start; official deadline is pending verification. Scope favors a complete FD001 workflow over unvalidated breadth.

| Milestone | Budget | Deliverable and exit gate | Status |
|---|---:|---|---|
| M0: foundation | Days 1–2 | Audit, source checks, requirements, architecture, acceptance criteria, local Git and evidence | Documents established; external verification pending |
| M1: dataset engine | Days 3–5 | Strict C-MAPSS reader, provenance manifest, engine partitioning, data quality summary; real FD001 import and leakage tests | Core implemented; 34 fixture tests pass; actual FD001 import blocked by HTTP 403 |
| M2: physics | Days 6–9 | Component equations then separate-flow turbofan scenario; independent reference and energy-balance checks | Planned; architecture checkpoint before full solver |
| M3: telemetry twin | Days 10–12 | Cycle replay, causal normalized indicators, seeded scenarios, SQLite run metadata | Planned |
| M4: predictive baseline | Days 13–17 | Constant/age, ridge and random forest comparison; frozen fit/tune/calibration IDs; raw endpoint RMSE/MAE/score | Planned |
| M5: uncertainty and explanation | Days 18–20 | Engine-level calibration protocol, empirical 90% interval coverage/width, grouped validation permutation importance | Planned |
| M6: engineering application | Days 21–25 | FastAPI, React/TypeScript/Plotly, provenance-aware report export, integration and browser tests | Planned |
| M7: release and evidence | Days 26–28 | Locked environment, Docker Compose smoke test, reproducible benchmark, evidence audit | Planned |
| Buffer and submission | Days 29–30 | Fixes, demo, owner review and approved publication | Planned |

Defer FD002–FD004 until FD001 passes. Defer neural networks, online learning, live aircraft feeds, 3D animation and chatbot features. If prediction misses the improvement target, ship the honest comparison and explain failure. Preserve time for validation and reproducibility.

Major checkpoints: physics station/shaft/nozzle assumptions; uncertainty sampling protocol; any physics/telemetry coupling; release/publication. Changes require an updated architecture decision and owner review.

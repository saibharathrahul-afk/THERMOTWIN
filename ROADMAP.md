# Active roadmap — 15-day solo build

Owner revised the schedule to 15 days on 2026-12-05. Completed Phase 0/M1 work is preserved. Relative day numbers are a development plan, not a verified official deadline. Budget 4–6 focused hours/day; FD001 only initially. The historical 30-day plan below is superseded.

| Day | Scope and exit gate | Status |
|---|---|---|
| 1 | Licensed FD001 acquisition, provenance/RUL/partition checks, causal preprocessing, sensor EDA and tests | Passed: 61 tests including real files; report/evidence generated |
| 2 | Freeze validation endpoints/raw targets; constant/age/ridge baselines and hand-checked metrics | Planned; no official test tuning |
| 3 | Random forest comparison on identical tuning endpoints; saved configs/seeds and failed trials | Planned |
| 4 | Review uncertainty sampling ADR; separate-engine calibration and coverage/width checks | Planned; architecture checkpoint |
| 5 | Fix physics stations, SI units, shaft/fuel/nozzle assumptions and independent reference cases | Planned; architecture checkpoint |
| 6 | Validate compressor/turbine/fan relations and balance checks | Planned |
| 7 | Bounded educational separate-flow cycle, independent reference and sensitivities | Planned |
| 8 | Telemetry replay, health indicators and seeded synthetic scenarios | Planned |
| 9 | FastAPI services, SQLite run metadata, API integration tests | Planned |
| 10 | React/TypeScript/Plotly engine selection, trends and prediction/interval states | Planned |
| 11 | Model comparison and downloadable provenance-aware assessment | Planned |
| 12 | Browser end-to-end/error-state and report consistency tests | Planned |
| 13 | Frozen protocol, final official test evaluation, multi-seed benchmarks and limitations | Planned |
| 14 | Docker runnable release, clean-environment smoke test and evidence audit | Planned |
| 15 | Buffer, demo, owner review and approved release/submission | Planned |

Ambitious scope: defer extra physics breadth and UI polish if needed; keep supported equations explicit. Do not sacrifice leakage checks, independent numerical validation, uncertainty limitations or release reproduction. Report failed accuracy targets honestly. Day 1 stop boundary: no Day 2 predictive/physics work without a new instruction. Workshop stage names/rubric and eligibility remain pending. Owner authorized this repository's creation/push; unrelated repositories and deployments remain out of scope.

# Historical Phase 0 roadmap — superseded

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

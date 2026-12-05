# Limitations and open risks

- Research prototype; not certified aircraft maintenance software. No operational use or real-aircraft validation.
- Initial FD001 scope cannot support conclusions about multiple operating regimes or all turbofan fault modes.
- Simulated telemetry and an educational cycle model do not create a calibrated twin of a particular commercial engine.
- RUL is in cycles. Failure thresholds and labels are benchmark constructs, not maintenance instructions.
- Sensor meanings/units need archive verification; no physical efficiency estimation from unidentified channels.
- Constant-property, steady-flow physics omits maps, transients, cooling, bleed and installation losses. Full cycle design and independent reference validation remain pending.
- Model/uncertainty/explainability pipelines are planned. No demonstrated predictive performance, calibration or causal diagnosis exists.
- Correlated time-series samples break naive random-row validation. Even engine-disjoint results do not guarantee generalization under real-world domain shift.
- NASA catalog license is unspecified; acquired Zenodo deposit explicitly states CC BY 4.0. Scope and attribution are in DATASET_CARD.md. Raw data remains local.
- Host Python has an incompatible NumPy/SciPy combination. Use an isolated environment; do not repair global packages.
- The project .venv now passes dependency checks and imports; requirements-dev.lock.txt records resolved versions. Cross-platform/container reproduction is still pending.
- Day 1 resolves acquisition through a separately identified licensed Zenodo deposit and passes 61 tests, including actual files and fit-only preprocessing leakage checks. Previous S3 HTTP 403 remains a historical failed path.
- Official workshop rules, exact eight lifecycle names, eligibility, deadlines and supplied judging rubric need verification. The public event page mentions working professionals; student participation is unresolved.
- Public repository creation/push is authorized by the Day 1 request and completed. CI, UI, container release and deployed application URL remain pending; repository publication is not an application release.
- Exact-constant filtering retains low-variation sensor 06. Scaling weights fit cycles equally, so longer trajectories contribute more. No regime-aware preprocessing or OOD detector implemented.
- EDA is fit-only and descriptive; late-cycle cohorts shrink, correlations are not causal, and observed bands are not prediction intervals. Sensor units remain unreconciled. No outlier cleaning or imputation was justified by the zero-missing files.

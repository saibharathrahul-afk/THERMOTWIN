# Limitations and open risks

- Research prototype; not certified aircraft maintenance software. No operational use or real-aircraft validation.
- Initial FD001 scope cannot support conclusions about multiple operating regimes or all turbofan fault modes.
- Simulated telemetry and an educational cycle model do not create a calibrated twin of a particular commercial engine.
- RUL is in cycles. Failure thresholds and labels are benchmark constructs, not maintenance instructions.
- Sensor meanings/units need archive verification; no physical efficiency estimation from unidentified channels.
- Constant-property, steady-flow physics omits maps, transients, cooling, bleed and installation losses. Full cycle design and independent reference validation remain pending.
- Model/uncertainty/explainability pipelines are planned. No demonstrated predictive performance, calibration or causal diagnosis exists.
- Correlated time-series samples break naive random-row validation. Even engine-disjoint results do not guarantee generalization under real-world domain shift.
- Dataset license is unspecified in the NASA catalog; raw-data redistribution is not approved.
- Host Python has an incompatible NumPy/SciPy combination. Use an isolated environment; do not repair global packages.
- The project .venv now passes dependency checks and imports; requirements-dev.lock.txt records resolved versions. Cross-platform/container reproduction is still pending.
- Dataset reader and partitions pass 34 synthetic tests; real NASA file validation remains blocked by archive HTTP 403. No preprocessing leakage tests for learned transforms exist yet because those transforms are not implemented.
- Official workshop rules, exact eight lifecycle names, eligibility, deadlines and supplied judging rubric need verification. The public event page mentions working professionals; student participation is unresolved.
- Public repository, CI, UI, container release and deployed URL are not yet delivered. Publication requires owner approval.

# Problem statement

P Sai Bharath is building THERMOTWIN as a solo aeronautical engineering research project. A researcher needs to reproduce how a simulated engine's telemetry evolves, compare degradation indicators with RUL estimates, and inspect uncertainty and model failure. Disconnected notebooks and attractive plots alone do not provide traceable replay, controlled experiments or numerical validation.

## Research question

On the NASA C-MAPSS FD001 benchmark, can causal sensor-history features improve final-observation RUL estimates over transparent constant/age baselines, while empirical interval coverage and failure cases remain visible and reproducible?

Secondary question: under explicitly specified operating conditions, how do imposed component efficiency changes affect a simplified turbofan cycle's calculated performance? This is a separate educational experiment until any telemetry-to-physics mapping is independently validated.

## Primary workflow

Import and validate a dataset → inspect source and quality → select an engine → replay to a selected cycle → view causal sensor/health trends → view a versioned RUL prediction and interval → compare models and error metrics → export an engineering assessment with assumptions and provenance.

Scenario workflow: choose bounded physical inputs and degradation schedule → run a seeded simulation → compare healthy/degraded performance → export balance checks and assumptions. Synthetic scenarios must carry a distinct source label.

## Scope

Initial study uses FD001, offline models and a local single-user application. The twin is an offline telemetry replay and model-based scenario system, not a calibrated twin of a specific engine serial number. Research value comes from traceability, leakage controls, validated equations and honest uncertainty, rather than operational claims.

Excluded: certified maintenance recommendations, dispatch decisions, accurate fleet economics, proprietary engine maps, live ingestion, real-world fault diagnosis, causal claims from feature importance, and hours-to-failure estimates. User research and operational value are hypotheses; no interviews or airline validation have occurred.

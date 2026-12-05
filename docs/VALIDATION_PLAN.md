# Validation plan

Day 1 execution: acquisition, file hashes, schema, label alignment, engine partitions, causal preprocessing and full EDA reproduction are now checked by 61 passing tests. See DAY_1_REPORT.md and evidence/day1/test_results.json. The model/physics/application gates below remain future work.

## Data and leakage

Unit tests: whitespace parsing, schema width, nonfinite values, integer/positive identities, duplicates, missing cycles, ordering, training RUL at first/final cycles, and engine-disjoint partition coverage. Fixture data is tiny and synthetic, never reported as NASA benchmark evidence.

Integration gate: acquire official-linked archive, record hashes, safely inspect/extract allowlisted members, reconcile README counts, import actual FD001, check schema and counts, and record quality summary. Source-specific engine namespaces prevent train/test ID collisions.

Before any ML claim: train transforms on fit engines, prove changes to tuning/calibration/test values leave fit transforms unchanged, prove future-row mutations leave earlier features unchanged, and ensure windows never cross engines. Remove ID, source split, final lifetime and RUL from features. Choose feature selection, target cap and hyperparameters on tuning engines only.

## Numerical physics

Write equation/station specification before full solver. Independently hand-calculate component reference examples using a separate arithmetic path (not the production function), cite authoritative equation sources, and store all inputs, units, expected values and tolerances. Check monotonic component behavior within declared bounds and shaft/mass/energy residuals. Compare at least one complete healthy cycle with an independent worked reference before claiming validation; consistency alone is insufficient physical validation.

## Predictive experiments

Freeze input hashes, engine partitions, seeds 17/29/43, feature windows and raw/capped target definitions before final test access. Constant/age baselines, standardized ridge and random forest share exactly the same fit/evaluation endpoints and sample weights. Make engine contribution explicit so long trajectories do not silently dominate.

Evaluate one final observed row per official test engine against its provided final RUL label, in cycles. Primary: raw-target RMSE and MAE. If fitting capped labels (candidate cap 125, not finalized), report uncapped endpoint errors and capped-target errors separately. Report asymmetric score as sum of exp(-e/13)-1 when e<0 and exp(e/10)-1 otherwise, e=prediction-truth; validate sign and numerical overflow. This is a metric definition to verify against the original benchmark reference before calling it the official NASA score.

Report results per seed, baseline deltas, engine-level bootstrap intervals for comparative error and late-prediction failures. Never select a model based on final test results. Retain failed runs/configs. Verify metric formulas against hand examples independently.

## Uncertainty and explanations

Before implementing intervals, finalize ADR-003 endpoint sampling and finite-sample quantile convention. Calibration engines are disjoint from fit and tuning. Measure 90% interval coverage with binomial uncertainty and mean width, plus coverage by RUL range when sample sizes permit. Calibration residuals are not test residuals. Avoid presenting replay-cycle intervals as guaranteed calibrated endpoint intervals.

Permutation importance is computed on held-out tuning engines; correlated sensors can hide/share importance. Local contributions, if added, need method-specific validation and cannot be described as causal diagnosis.

## Application and release

API tests cover valid/invalid inputs, missing datasets/models and matching report/prediction values. End-to-end browser checks cover cycle selection, no future-data display, sensor plots, uncertainty, comparison and report download. Frontend type checking/build and Docker health/smoke checks must run before release. Record runtime/hardware for performance targets. Check all numerical JSON outputs are finite.

Reproduction command, dependency lock, exact configs, dataset hashes and machine details accompany benchmark artifacts. CI should run fixture-based tests without downloading NASA data; full benchmark is an explicit local/release action. Current tests and results belong in evidence/EXPERIMENT_LOG.md, not this future plan.

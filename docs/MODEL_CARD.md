# Model card

Status: no model trained, selected or validated. No accuracy or coverage results exist.

Day 1 preprocessing is implemented, not a predictive model: seed-17 60 fit / 20 tuning / 20 calibration engines; 15 fit-varying sensors with current z/trailing-five mean/delta features (45 total); uncapped training labels. Scaling weights fit cycles equally. Six exact constants removed; sensor 06 retained. Test labels checked structurally only. Exact IDs, state, versions and hashes are in reports/day1/analysis.json. Feature choices are provisional and still require tuning-only model comparisons.

Intended use: retrospective simulated-engine RUL research in cycles. Excluded: operational maintenance, dispatch, real-aircraft RUL or causal fault identification.

Planned baselines: training-target constant, training-fleet age/lifetime reference, ridge regression, random forest. Predictive inputs are causal sensor histories and operating settings; ID and targets excluded. Training-only preprocessing, engine-disjoint tuning/calibration and sealed official test evaluation are mandatory.

Pending decisions: exact causal features/window, target cap, per-engine weighting, hyperparameter grid and ADR-003 endpoint sampling. Prefer simple explainable models; deep learning only if justified by measured baseline failure and time budget.

Before selecting a release model, fill: dataset/file hashes, subset, exact engine partitions, dependencies, features, target policy, seeds, parameters, training time/hardware, raw and capped endpoint metrics, baseline comparison, uncertainty construction/coverage/width, failure cases and held-out importance. Link immutable experiment artifacts and commit. Missing values remain explicitly pending.

Intervals quantify empirical model error under a specified sampling distribution. They are not safety margins. Permutation importance describes predictive influence, not physical causation.

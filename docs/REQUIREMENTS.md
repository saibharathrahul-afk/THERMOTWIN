# Requirements and measurable acceptance criteria

All thresholds below are planned gates, not achieved results. Functional completion and scientific performance are recorded separately.

| ID | Requirement | Acceptance evidence |
|---|---|---|
| DATA-01 | Import C-MAPSS whitespace files | Exactly 26 finite numeric fields, positive integer engine/cycle IDs, unique keys and contiguous ordered cycles per engine; malformed input rejected with useful error |
| DATA-02 | Preserve provenance | Source URL, acquisition date, SHA-256 per input, parser version, subset and source split stored; raw bytes never silently overwritten |
| DATA-03 | Prevent leakage | Deterministic engine-disjoint fit/tune/calibration partition; tests prove official test labels and future rows cannot alter training transforms or earlier features |
| DATA-04 | Document quality | Row/engine/cycle counts, missingness and constant channels; actual FD001 archive readme reconciled before canonical counts are claimed |
| PHYS-01 | Educational turbofan model | SI input/output; validated bounds; station conventions; at least 2 independently calculated reference cases with relative error <=1e-6 on component equations |
| PHYS-02 | Check physical consistency | Positive station pressures/temperatures; shaft and energy residuals <=1e-6 relative for the declared idealized equations; invalid/non-expanding cases rejected explicitly |
| TWIN-01 | Causal replay | Selecting cycle t returns only observations <=t; repeat replay/config gives identical output; engine boundaries tested |
| TWIN-02 | Reproducible scenarios | Same seed/config/version yields identical telemetry and scenario hash; synthetic origin is present in API/UI/report |
| ML-01 | Baseline comparison | Constant and age baselines, ridge and random forest evaluated on identical endpoints; metrics include raw-RUL RMSE/MAE and asymmetric score; no claim of superiority without measurement |
| ML-02 | Scientific target | Target >=10% lower validation RMSE than best simple baseline, across seeds 17/29/43; report failure honestly; never tune on official test |
| ML-03 | Uncertainty | Separate-engine calibration; target empirical 90% endpoint coverage >=85%, reported with binomial interval and mean width; no guaranteed coverage claim under shift |
| ML-04 | Explainability | Validation permutation importance with repeated shuffles and correlation caveat; distinguish local influence from global importance |
| API-01 | Typed local API | Valid requests return finite values, units, dataset/model/run IDs; bad input returns 4xx; schema/integration tests pass |
| UI-01 | Engineering workflow | Browser test imports/selects/replays engine, changes cycle, inspects interval/model comparison and downloads report; empty/error/loading states exercised |
| REPORT-01 | Downloadable assessment | HTML initially, PDF optional; includes source, cycle cutoff, model/config hash, uncertainty method, limitations and research-only notice; report values match API |
| OPS-01 | Reproducible release | Clean environment + documented command runs tests/benchmark; Docker Compose startup and health check pass; dependency locks committed |
| PERF-01 | Usability target | FD001 import <30s and one-engine inference <1s on recorded development machine, measured after warm-up; report actual hardware and dataset size |
| EVID-01 | Honest evidence | Every completed milestone has real commands/outcomes and a genuine commit; eight-stage mapping finalized only with verified official workshop resource |
| PUB-01 | Publication control | New public THERMOTWIN remote/release created only after owner approval; existing repositories untouched |

Nonfunctional: local-first, no runtime paid API, no secrets or raw datasets in Git, explicit missing-model states, portable path handling, no arbitrary pickle upload/execution, bounded inputs and safe archive member handling. Authentication/multi-user hosting is outside initial scope; any public deployment needs a separate threat review.

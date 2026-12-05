# Day 1 of 15 — completion report

Developer: P Sai Bharath. Project: THERMOTWIN. Solo. Date: 2026-12-05, Asia/Kolkata. Research prototype, not certified aircraft maintenance software.

## Workspace audit

Resumed clean repository at e48b9ec; preserved Phase 0/M1 work and history. Existing 34 tests passed in 4.20s. No initial remote. Host Python unchanged; .venv used. Preferred stack retained; Matplotlib added as a development dependency for scientific figures.

## Dataset acquisition and integrity

Acquired CMAPSSData.zip from open NASA-attributed Zenodo record 15346912, CC BY 4.0. Verified published size/MD5, locally recorded SHA-256, ZIP CRC and individual file hashes. Saved actual API metadata and acquisition manifest. Extracted only four fixed root filenames. [Dataset card](DATASET_CARD.md) and [acquisition manifest](../evidence/day1/acquisition.json) document source, license scope and verification limits.

Actual train/test telemetry: **20,631 / 13,096 rows, 100 engines each**. All rows contain 26 finite fields. Missing values, duplicate keys, cycle gaps and reversed histories: zero. Readme confirms one operating condition and HPC degradation; its sensor-number typo is documented. Physical sensor names/units remain unverified.

## Preprocessing and missing-data checks

Seed 17: **60 fit / 20 tuning / 20 calibration engines**; exact IDs in [analysis JSON](../reports/day1/analysis.json). Exact-constant filtering and StandardScaler fit only on fit engines. Six channels removed; sensor 06 has two distinct values and is retained. Fifteen sensors yield 45 current-z/trailing-five-mean/delta features. Settings and engine/cycle metadata remain separate from predictive features.

No missing observations required imputation. Malformed/nonfinite inputs fail explicitly. No outlier deletion, clipping or regime normalization. Exported train/test features and uncapped training targets remain in ignored data/processed/. Scaling weights fit cycles equally, so longer histories contribute more; this choice has not been optimized on held-out engines.

## RUL labels and engine separation

Training targets are full training lifetime minus cycle: all terminal labels zero, successive targets decrement by one. The 100 official test endpoint labels pass finite nonnegative integer, count and ascending engine-ID alignment checks. Label access was limited to integrity/format/alignment; no predictive errors or test-label distributions examined.

Calibration/tuning engines cannot influence scaler statistics or exact-constant selection. Perturbation tests verify earlier features are unaffected by future or other-engine observations while preprocessing state remains fixed. No feature includes ID, cycle, RUL or final lifetime. Official training and test engine IDs have distinct namespaces.

## Exploratory analysis and visualizations

[Open the static analysis report](../reports/day1/index.html). Three figures generated and visually inspected: lifetime/variation overview, four retrospective sensor trends with observed 10–90% bands, and Spearman correlations. All EDA uses only the 60 fit engines. Late-cycle cohorts shrink; observed bands are not RUL uncertainty. Pooled correlations describe shared trends, not causal diagnosis. Sensor units remain unverified.

Final reviewed pipeline completed in **10.716 seconds**, Windows 10 build 22631 / Python 3.11.9 (earlier run: 6.428s). This includes validation, preprocessing, CSV export and figures; it is not an isolated import or inference benchmark. Source/package/feature/figure hashes are retained. Full-split manifests contain structural quality/provenance only; their generic sensor descriptive fields were removed during final review so published sensor EDA is fit-only.

## Test results and reproducibility

```powershell
.venv\Scripts\python -m pytest tests -q --fd001-root=data/raw/cmapss/FD001 --junitxml=artifacts/day1-tests.xml
```

**61 passed in 24.22s**, no skips, after the final report-scope correction (previous run: 61 passed in 13.35s). pip check: no broken requirements. End-to-end test regenerated real-file features in a temporary directory; CSV hashes match the retained report. [Actual per-test evidence](../evidence/day1/test_results.json) records latest cases, timings and command. Dependency snapshot refreshed. Tests never use the network.

`.venv\Scripts\python scripts/check_day1_artifacts.py` also passed: 20 Markdown files with no missing links, matching retained source/figure hashes and existing HTML assets. Git whitespace check passed and raw/feature/cache ignore rules verified.

First analysis emitted a denied global Matplotlib font-cache write warning but succeeded; cache was relocated to ignored workspace artifacts and final run had no warning. An initial custom-option pytest invocation failed discovery; documented explicit tests/--fd001-root=... invocation succeeded. Earlier failed dataset path remains recorded. No predictive model or accuracy result is claimed.

## Git commits and publication

Data milestone **0b9f63e**, pushed with preserved 9d88cd7/e48b9ec history to the new [public repository](https://github.com/saibharathrahul-afk/THERMOTWIN), authorized by the Day 1 instruction. Existing Git credential manager verified the correct account; no credentials printed or saved. No unrelated repository modified.

Analysis/report milestone **8f2b6f1** was pushed and its full remote hash verified. [PUBLICATION.md](../evidence/day1/PUBLICATION.md) records the observed checkpoint and final review correction; the accompanying closeout commit is verified after push without fabricating its own hash inside itself. Raw data, feature arrays, credentials, virtualenv and caches remain excluded.

## Acceptance and remaining blockers

All Day 1 data/analysis/test gates pass; final publication gate is documented in the push receipt. No dataset-access or environment blocker remains. Official workshop stage names/rubric, participation eligibility and deadline remain unverified. Day 1 does not establish competition compliance. Full physical sensor mapping, solver, RUL models, uncertainty, API/UI and runnable application release remain future work.

## Day 2 task list — not started

1. Freeze validation endpoint sampling, uncapped target policy, minimum history and model-selection protocol.
2. Implement constant and age/fleet baselines, then ridge with frozen preprocessing/configs/seeds.
3. Independently verify MAE/RMSE and asymmetric-score direction/overflow on hand cases; check original score source before calling it official.
4. Compare on tuning engines only; reserve calibration engines and avoid official test-error access.
5. Record actual results/failures and observable model/effort metadata; update model card/evidence, test, commit and push.

Day 1 stops here. No Day 2 predictive or physics implementation performed.

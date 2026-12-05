# Dataset card — FD001 verified on Day 1

Verification date: 2026-12-05, Asia/Kolkata. Developer: P Sai Bharath, solo.

## Acquired source and authorization

Used the open [NASA-attributed Zenodo v2 deposit](https://zenodo.org/records/15346912), DOI 10.5281/zenodo.15346912. Its metadata names NASA as creator and NASA Diagnostics and Prognostics Group as publisher, and specifies CC BY 4.0. This is an explicitly identified licensed deposit, rather than a silent mirror substitution. Depositor identity is based on repository metadata, not an independently authenticated NASA signature. NASA's catalog license remains unspecified; the CC BY statement applies specifically to this acquired deposit.

Citation: A. Saxena and K. Goebel (2008), “Turbofan Engine Degradation Simulation Data Set,” NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA. Associated paper: Saxena, Goebel, Simon and Eklund (2008), “Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation.” Raw bytes are unchanged. THERMOTWIN preprocessing and figures are derived outputs. Raw files remain ignored by Git.

## Integrity and provenance

Implemented acquisition command saves source metadata, retrieval time, final URL, archive/member sizes and hashes. [Acquisition evidence](../evidence/day1/acquisition.json) records the actual retrieval. Size 12,425,978 bytes and MD5 `79a22f36e80606c69d0e9e4da5bb2b7a` match Zenodo's metadata; ZIP CRC checks passed. SHA-256: `74bef434a34db25c7bf72e668ea4cd52afe5f2cf8e44367c55a82bfd91a5a34f`. Only four allowlisted root files are extracted; no archive-supplied paths or extractall are used. MD5 establishes agreement with repository metadata, not cryptographic source authentication; SHA-256 is locally measured identity.

| File | Bytes | SHA-256 |
|---|---:|---|
| train_FD001.txt | 3,515,356 | `963b5e22825b34d8b21c69e1aeb4af3e647050eb672ee8834ba4b5d91d2de0f8` |
| test_FD001.txt | 2,228,855 | `3cda7109ce17bafb5443f2ac926cfcf88154b941b8c4cf95eb55d1ddd6f52851` |
| RUL_FD001.txt | 429 | `a19c8ec94931949d0485bdc35118206e9c81c4547b422efb9cf86f4ceddbceca` |
| readme.txt | 2,442 | `4f5270554b775c67e73aff383c5436fd329d6e4cc3d3a116913276fae511269b` |

## Verified semantics and quality

Readme and files agree on 100 training and 100 test engines, one sea-level condition and HPC degradation for FD001. Actual rows have 26 columns: unit, cycle, 3 settings and 21 sensors. Readme/catalog last-column text incorrectly says sensor 26; the actual row width and five non-sensor columns establish 21 sensors. Physical sensor names/units remain unreconciled, so plots use neutral sensor IDs.

| Check | Train | Test |
|---|---:|---:|
| Rows | 20,631 | 13,096 |
| Engines | 100 | 100 |
| Cycles per engine, min–max | 128–362 | 31–303 |
| Missing/nonfinite values | 0 | 0 |
| Duplicate keys / gaps / reversed histories | 0 | 0 |

Training targets are uncapped final-cycle minus current-cycle: all terminal labels zero and successive targets decrease by one. The 100 test endpoint labels pass finite/nonnegative integer, row count and ascending unit alignment checks. They were accessed for structural verification only, never feature generation, fitting, tuning, EDA or predictive evaluation.

## Preprocessing and partition policy

Seed 17 freezes 60 fit / 20 tuning / 20 calibration engines. IDs and source hash accompany analysis artifacts. Exact-constant filtering and StandardScaler mean/population variance fit **only on fit engines**. Six constants are sensors 01, 05, 10, 16, 18, 19. Sensor 06 has low variation and stays under the exact-constant rule; no assumed seven-sensor drop list. Fifteen channels yield 45 current-z/trailing-five-mean/one-cycle-difference features. Trailing means use available history; first differences are zero. No feature spans engines or uses future cycles.

Each fit cycle has equal weight, so longer fit histories contribute more. Operational settings remain in raw telemetry but are excluded from this FD001 baseline. No imputation, clipping, regime normalization or outlier removal; missing/nonfinite values fail. Features contain no IDs, cycle, targets or final lifetimes. EDA uses fit engines only. Feature choices remain provisional for future comparison, not a tuned final model.

## Reproduce

```powershell
.venv\Scripts\python -m thermotwin.data.acquisition data/raw/cmapss
.venv\Scripts\python -m pytest tests -q --fd001-root=data/raw/cmapss/FD001
```

Acquisition refuses existing destinations. Real-data tests require explicit local input; tests never download data. Simulated trajectories cannot validate aircraft maintenance, multi-regime generalization, causal diagnosis or physical component calibration. Cycles are not hours. No predictive accuracy or uncertainty calibration is claimed.

# Phase 0/M1 historical record — superseded by Day 1 above

Status: source discovery verified 2026-12-05 (Asia/Kolkata); local archive acquisition and inspection pending. Actual HTTP download of the NASA-linked PCoE archive returned 403 after retry with approved network access. No dataset bytes were saved. Local-file ingestion is implemented and fixture-tested; this is not a verified FD001 import.

## Primary sources

- [NASA PCoE repository, item 6](https://www.nasa.gov/intelligent-systems-division/discovery-and-systems-health/pcoe/pcoe-data-set-repository/) links the [degradation archive](https://phm-datasets.s3.amazonaws.com/NASA/6.+Turbofan+Engine+Degradation+Simulation+Data+Set.zip). NASA describes four simulated sets with varying operating conditions and faults, and requests source acknowledgment.
- [NASA dataset catalog](https://data.nasa.gov/dataset/cmapss-jet-engine-simulated-data) lists a [legacy ZIP](https://data.nasa.gov/docs/legacy/CMAPSSData.zip); browser retrieval failed during Phase 0. Catalog license is unspecified; do not label the dataset CC0 or redistribute it without clarification.
- The [simulator software entry](https://data.nasa.gov/dataset/c-mapss-aircraft-engine-simulator-data) reports simulator packages unavailable. Simulator availability and degradation-file availability are different questions.

Dataset citation: A. Saxena and K. Goebel (2008), “Turbofan Engine Degradation Simulation Data Set,” NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA. Inspect archive readme and paper before finalizing dataset semantics and column units.

## Planned use and contract

Initial subset FD001. Expected standard format: engine ID, cycle, 3 operating settings, 21 sensor channels; whitespace-delimited numeric data. Training trajectories run to failure; test histories are truncated and final RUL labels are separate. These detailed file semantics/counts must be reconciled against the acquired archive documentation before claiming a verified import. Avoid guessing sensor names/units.

Only training engines are partitioned into fit/tuning/calibration groups. Official test histories and labels are isolated from model selection; final endpoint evaluation only. RUL is measured in cycles, with no conversion to flight hours. Composite engine identity includes subset and source split.

## Acquisition policy

Keep raw files ignored by Git; record requested/final source URL, retrieval timestamp, archive and file SHA-256, byte size and archive member names. SHA-256 measured locally provides identity, not authentication against an independent trusted checksum. Do not silently substitute a third-party mirror. Never extract arbitrary paths from archives; allowlist expected members and bound uncompressed sizes.

The current local reader computes file SHA-256 and byte count from exactly the bytes parsed, records supplied source/acquisition metadata or null, and stamps ingestion separately. Acquisition/extraction automation is not implemented. The manifest contains descriptive sensor summaries, not learned preprocessing; do not use official test summaries to select features. File source metadata is caller-supplied and is not independently authenticated by the parser.

## Limitations

Simulated degradation is not airline operational data. A benchmark measures performance within its simulation distribution; it cannot establish airworthiness, real-world reliability, causal faults or calibrated commercial-engine component parameters. Licensing and redistribution permissions remain unresolved. No downloaded bytes or performance results are claimed in Phase 0.

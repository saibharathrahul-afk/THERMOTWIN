# Dataset card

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

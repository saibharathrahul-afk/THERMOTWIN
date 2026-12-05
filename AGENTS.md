# THERMOTWIN agent instructions

## Project and owner

Owner/developer: P Sai Bharath; GitHub: saibharathrahul-afk; solo build. Build an engineering research prototype for turbofan health analysis. Display the research-only, non-certified status in the application and reports. Do not claim real-aircraft validity from simulated benchmarks.

## Work discipline

1. Inspect working tree, applicable instructions and affected modules before changes. Preserve user work. Never reset, clean or overwrite unrelated files.
2. Use milestones in ROADMAP.md. Report completed work, measured checks, blockers and next steps. Pause at major architecture changes with a concrete decision record.
3. Keep changes modular and reviewable; prefer simple baselines before complex models. Do not add paid API dependencies without agreement.
4. Run relevant tests after each implementation milestone. Record command, environment, input provenance and actual outcome in evidence. Failed attempts belong in EXPERIMENT_LOG.md.
5. Create genuine local commits at completed milestones. Never backdate, fabricate activity, or claim unrun checks. Respect existing Git identity; do not invent commit authorship.
6. Do not create a remote repository, push, deploy, publish, contact others or modify existing repositories without explicit owner approval. Target, once approved: saibharathrahul-afk/THERMOTWIN, public. Keep credentials and raw datasets out of Git.
7. Do not spawn subagents unless the owner explicitly authorizes delegation. Record only observable model IDs and effort settings; mark unavailable metadata unknown. Prefer a lightweight model for routine work when the user/runtime provides that control, stronger reasoning for architecture and scientific validation. Do not pretend to switch models.

## Architecture boundaries

- backend/src/thermotwin/data: schema validation, provenance, causal feature generation, engine-disjoint partitions.
- physics: SI-unit educational cycle calculations; no inference of physical efficiencies from anonymous sensor IDs without validation.
- twin: deterministic replay and explicitly labeled synthetic scenarios.
- ml: offline fitting, evaluation, uncertainty and feature influence; never train in request handlers.
- api: typed FastAPI contracts; services orchestrate domain modules.
- storage: SQLite metadata; large arrays/models in artifacts with hashes.
- frontend: React/TypeScript and Plotly; UI derives values from API responses, never invents RUL or confidence.

## Scientific requirements

- Namespace engines by subset and source split. Official training and test engines may share numeric IDs.
- Split training engines into fit/tuning/calibration sets before any learned preprocessing. Freeze IDs, seeds and config. Keep official test labels sealed until final evaluation.
- Fit imputers, feature selection, scalers, regime clusters and models on fit engines only. Use causal windows within one engine; no future observations or centered smoothing.
- Training RUL uses full run-to-failure lifetimes for targets only. Test final RUL labels must not enter replay, feature computation, fitting or tuning.
- State whether labels are capped; evaluate raw endpoint RUL and report capped results separately. A cycle is not an hour or flight time conversion.
- Uncertainty calibration uses separate engines and a declared sampling unit. Do not claim per-cycle exchangeability or guaranteed aircraft safety.
- Physics inputs/outputs require units, finite/domain checks, station conventions, mass/energy checks and independently calculated reference cases.
- Record provenance, hashes, versions, model settings, feature lists, all trial outcomes and limitations. Do not redistribute data until rights are clarified.

## Validation and release

Use Pytest for domain/integration checks, frontend type/build checks, and browser end-to-end tests once a UI exists. Measure accuracy, interval coverage/width and runtime; no invented benchmark thresholds presented as achievements. See docs/VALIDATION_PLAN.md.

Before release: reproducible dependency locks, complete runnable instructions, actual Docker smoke test, report export check, evidence review and owner approval to publish. Unverified competition stage names remain pending; never fill them from memory.

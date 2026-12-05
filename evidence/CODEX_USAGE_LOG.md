# Codex usage log

## 2026-12-05 — M0 foundation

Owner request: audit an empty workspace, verify sources, define THERMOTWIN and create Phase 0 foundation; continue incrementally, pause at major architecture decisions and do not publish without approval.

Agent: Codex; runtime instructions identify GPT-6 family. Exact selected model identifier and reasoning-effort setting are not exposed to this agent and remain **unknown**. No model switch or subagent use occurred. Do not infer settings from task difficulty. Owner can attach an actual app/session metadata export later.

Tools actually used: PowerShell workspace/environment audit, Git local initialization, web search/open for official NASA/GfG sources, apply_patch for repository files, asynchronous clarification for workshop rules. No paid runtime AI service was added.

Decisions: FD001-first, offline baseline models, separate educational physics and telemetry, empirical uncertainty with engine separation. Outputs: root project docs, requirements/architecture/validation docs, source verification, roadmap and evidence templates. Scientific claims and unverified competition details explicitly limited.

Validation: audit found host NumPy/SciPy incompatibility; no benchmark attempted. See EXPERIMENT_LOG.md. Future entries must state real commands/results and observable settings only.

## 2026-12-05 — M1 local dataset foundation

Same observable model metadata as M0; exact ID/effort unknown, no model switch or subagent. Implemented parser, manifests, target builder, partitioner and CLI with NumPy/Pandas. Added tests for input failures, namespace separation, partition reproducibility/disjointness, training-only target construction and CLI no-overwrite behavior. Used PowerShell/Python, apply_patch, Pytest, pip and local Git.

Installed dependencies into project .venv after sandbox network denial; imports and pip check passed. NASA-linked archive request failed with HTTP 403 after network escalation; no fallback dataset silently substituted. 34 fixture tests passed; actual FD001 import and predictive benchmarks remain pending. Captured resolved dependencies in requirements-dev.lock.txt.

Local Git initially could not write index under sandbox .git read-only access. Elevated commit then hit Windows sandbox/user ownership mismatch. Resolved with command-scoped safe.directory for this workspace only; no global Git trust settings changed. M0 commit: 9d88cd7. No remote created or push performed.

## 2026-12-05 — Day 1 of revised 15-day solo build

Continued existing code. Runtime identifies Codex/GPT-6 family; exact selected model ID and reasoning setting remain unobservable/unknown. No model switches, effort changes or subagents used. Do not infer settings from task difficulty.

Tools: PowerShell/Git/Python audit, official-source browsing and Zenodo API metadata, approved downloads, apply_patch, Pytest, NumPy/Pandas/Scikit-learn preprocessing and Matplotlib for EDA. Applied plugin-management skill to discover GitHub integration after gh CLI was absent; connection not assumed. Git's existing credential manager separately confirmed the correct account without exposing credentials.

Completed acquisition integrity, strict FD001 validation, endpoint-label structural verification and engine-disjoint fit-only causal preprocessing. 59 tests passed including real files and perturbation checks. No predictive model or accuracy claim. See experiment log and Day 1 evidence for measurements and final publication status.

Final Day 1: authored reproducible EDA/report command; visually inspected three PNGs using image tools. All 61 tests passed, including full real-data analysis and feature-hash reproduction; no skips. Created authorized public repository and pushed 0b9f63e plus earlier history with existing Git authentication. Exact model/effort remains unknown; no fabricated usage evidence. Final publication follows genuine commits and is recorded in the push receipt.

Final review removed held-out sensor descriptive fields from generic report manifests (plots/features were already fit-only). Added report-scope assertions and regenerated provenance; final suite 61 passed in 24.22s. Analysis checkpoint 8f2b6f1 pushed and remote hash verified. No Day 2 work, model switching or reasoning-setting claim added.

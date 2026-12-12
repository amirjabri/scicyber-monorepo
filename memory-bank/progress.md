# Progress Log

- Repo scaffolded (governance files, 4-tier package skeleton); M0 gate pending.

## Milestone 1 — complete (`glyphlang.protocol` + `shamanic_engine.oral_archive`)
- Added `packages/glyphlang/src/glyphlang/{contracts,loom,protocol}.py` (stdlib only, exported from `glyphlang/__init__.py`).
- Added `packages/shamanic-engine/src/shamanic_engine/oral_archive.py`: SQLite `schema_migrations` v1, 13-day Trecena Kiln Gate, tablet persistence, Generation II bootstrap.
- Tests: `test_contracts.py` (8), `test_loom.py` (11), `test_protocol_and_archive.py` (36), `test_scaffold.py` (4) → 59 passing under `make check`.
- Contract notes: `MeshBeacon` is exactly 32 bytes (`!4sHBB4B3Bb3BH3s6sH`, CRC-16/CCITT-FALSE); loom fold is D2 at 2 and D4 at 4/8/12 (D12 is not realisable on a 16×16 lattice and is not claimed); a tablet's hash is one SHA-256 over a canonical payload that includes `schema_version`, and verification hashes stored field order so order tampering is detected.
- Demo: `.venv/bin/python -m daykeeper_world.cli.demo_m1` fires a tablet, shows the mandala, detects one edited field, re-seals it as a new artefact, and refuses two weak Trecena windows.

## Milestone 2 — complete (`trust_graph`, `lattice`, `meme_ecology`, `WorldRunner`)
- Added Tier 1 `scicyber/linalg.py` (pure-Python Jacobi, Laplacians, Fiedler, von Neumann entropy; no numpy) and Tier 2 `config.py` (validating YAML loader) plus `trust_graph.py`, `lattice.py`, `meme_ecology.py`, `world.py`.
- Tests: `test_linalg.py` (12), `test_config.py` (7), `test_trust_graph.py` (12), `test_lattice.py` (10), `test_meme_ecology.py` (9), `tests/integration/test_world_replay.py` (7) → 116 total under `make check` (1.5 s).
- Contract notes: ego drift is `t *= (1 - rate)` (erosion); the Allee term is the strong-Allee logistic `r*eco*(1-eco/cap)*(eco-A)/A`; relief draws from *post-spoilage* surplus with a proportional per-donor budget floored at `header_keep`; `norm_eff_dim` (`exp(H)`, in [1,5]) is deliberately not `D_eff`.
- New config keys (documented in GDD.md §8): `relief.relief_rate`, `relief.header_keep`, `meme_fitness.*`, `covenant.*`. `types-PyYAML` added to the dev extras for mypy.
- Determinism: one injected `random.Random`, sorted iteration everywhere, per-day canonical-JSON transcript hashed as a sequence; replay proven across two fresh interpreters. `random.getstate()` is untouched by a run.
- Demo: `.venv/bin/python -m daykeeper_world.cli.demo_m2` (30 days, per-day hashes, two-interpreter comparison, Fiedler view).
- Open question for M3: the lattice has no harvest term, so surpluses decay to ~1e-5 in 30 days; a configured production rate is needed before the Monte Carlo band can be met.
- Harvest fix (pre-M3): `ecology.harvest_rate: 0.10`, eco-linked, applied with spoilage from pre-step state (`available = surplus*(1-spoilage) + harvest*eco`, clamped to `[0,cap]`). Day-30 surpluses move from `~1.4e-5` to `0.3571` (= 0.10/0.28 at eco = cap); a sub-cliff biome still dries out (`eco 0.0111`, `surplus 0.0071`). New tests: `test_food_is_not_created`, `test_harvest_sustains_equilibrium`; `test_spoilage_is_exactly_28_percent`, the proportional-relief test and the closure test were updated for the yield. 118 tests, `make check` clean.

## Milestone 3 — complete (`topology`, `steering`, `harness`, `adapter`)
- Added Tier 1 `scicyber/topology.py` (`Regime`, `TopologyState`, `participation_ratio`), `scicyber/steering.py` (`ControllerConfig`, `HyperspaceAlphaController`, `SteeringDecision`, `SteerableModelBackend`, `MockSteerableBackend`, `apply_steering`), and `scicyber/harness.py` (`GlyphRuleSet`, `Harness`, `RetryConfig`, `TruthContext`, `StepTrace`, `write_step_trace`).
- Added Tier 2 `shamanic_engine/adapter.py` (`snapshot_to_topology`, `glyphlang_truth_validator`); exported it from `shamanic_engine.__init__`.
- Tests: `test_topology.py` (27), `test_steering.py` (37), `test_harness.py` (34), `test_mock_backend.py` (5), `test_adapter.py` (28), `test_tier1_boundaries.py` (6), `tests/integration/test_harness_replay.py` (8), `tests/integration/test_demo_m3.py` (1) → 146 new; **264 total** under `make check` (3.1 s).
- Contract notes: `D_eff = (sum v_i^2)^2 / sum v_i^4` in `[1,4]`, with an all-zero vector returning `1.0`; turbulence if `strain >= 0.65` or `coherence <= 0.30`, habit if `novelty <= 0.35` and `strain <= 0.35`, optimal if `novelty >= 0.55` and `coherence >= 0.55`, else metastable. The gain is continuous: `0.72 -> 0.85` over novelty `0..0.35`, metastable `0.85`, optimal `0.85 -> 1.00` over `0.55..0.75`, turbulence `0.50`, resonance `x1.10`, clamped `[0,1.20]`. Technical queries return exactly `0.0` before any gain.
- Tier 1 config: `ControllerConfig` and `RetryConfig` are frozen stdlib dataclasses with explicit defaults; no Tier 1 YAML import, no magic numbers inside functions. `RetryConfig` defaults: `max_retries=2`, delays `0.25 s`/`0.50 s` capped at `4.0 s`, `alpha *= 0.65`, persistent tone/dominance step-down `0.10`.
- Truth seam: Tier 1 validates opaque JSON (`symbol`, `tones`, `fields`) and accepts only when the bound `TruthValidator` returns OK. Tier 2 binds `validate_utterance` to `GL-HONEST-06`; Tier 1 contains zero domain nouns and no `BiomeSnapshot` import.
- Determinism: `StepTrace` is canonical JSONL (`sort_keys=True`, compact separators); two fresh interpreters produce byte-identical traces and the global `random` state is unchanged because `MockSteerableBackend` uses only its injected `random.Random(seed)`.
- Boundary gate: fresh-subprocess import isolation (no Tier 2/3, YAML, NumPy/SciPy/Torch) plus an AST guard for the four forbidden domain nouns and global `random.*` calls.
- Demo: `.venv/bin/python -m daykeeper_world.cli.demo_m3` runs 8 stepped days end-to-end and a synthetic regime sweep. Open note: the starting lattice surpluses are below `famine_threshold`, so `famine_stress = 1.0` and the adapter honestly reports turbulence for the first days; the synthetic sweep exercises habit/metastable/optimal/turbulence.

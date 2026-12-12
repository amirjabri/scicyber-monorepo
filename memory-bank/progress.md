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

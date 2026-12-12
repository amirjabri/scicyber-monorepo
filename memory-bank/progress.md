# Progress Log

- Repo scaffolded (governance files, 4-tier package skeleton); M0 gate pending.

## Milestone 1 — complete (`glyphlang.protocol` + `shamanic_engine.oral_archive`)
- Added `packages/glyphlang/src/glyphlang/{contracts,loom,protocol}.py` (stdlib only, exported from `glyphlang/__init__.py`).
- Added `packages/shamanic-engine/src/shamanic_engine/oral_archive.py`: SQLite `schema_migrations` v1, 13-day Trecena Kiln Gate, tablet persistence, Generation II bootstrap.
- Tests: `test_contracts.py` (8), `test_loom.py` (11), `test_protocol_and_archive.py` (36), `test_scaffold.py` (4) → 59 passing under `make check`.
- Contract notes: `MeshBeacon` is exactly 32 bytes (`!4sHBB4B3Bb3BH3s6sH`, CRC-16/CCITT-FALSE); loom fold is D2 at 2 and D4 at 4/8/12 (D12 is not realisable on a 16×16 lattice and is not claimed); a tablet's hash is one SHA-256 over a canonical payload that includes `schema_version`, and verification hashes stored field order so order tampering is detected.
- Demo: `.venv/bin/python -m daykeeper_world.cli.demo_m1` fires a tablet, shows the mandala, detects one edited field, re-seals it as a new artefact, and refuses two weak Trecena windows.

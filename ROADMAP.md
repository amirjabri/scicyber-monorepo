# scicyber-monorepo Implementation Roadmap

Start a fresh Cline session per milestone. Load `@GDD.md @ROADMAP.md @memory-bank/progress.md` in Plan Mode, confirm tests first, then switch to Act Mode until `make check` passes.

## Milestone 1 — `glyphlang.protocol` & `shamanic_engine.oral_archive`
- [x] Add `packages/glyphlang/src/glyphlang/protocol.py` (`IntentGlyph`, `GlyphUtterance`, `ClayTablet`, `GL-HONEST-06`, `fire_clay_tablet`, `verify_and_render_tablet`) and export in `glyphlang/__init__.py`.
- [x] Implement `packages/shamanic-engine/src/shamanic_engine/oral_archive.py` with SQLite `schema_migrations`, 13-day Trecena Kiln Gate (`>= 10/13` positive `dN/dt`, net growth `>= 0.04`, mean `D_eff > 2.4`), `ClayTablet` persistence, and Generation II cultural ROM bootstrap.
- [x] Unit tests in `tests/unit/test_protocol_and_archive.py` verifying tamper detection, Kiln Gate rejection under Habit/Turbulence, and SQLite round-trip.

## Milestone 2 — Full Coupled Dynamics (`trust_graph`, `lattice`, `meme_ecology`)
- [ ] Implement `trust_graph.py` (asymmetric $N \times N$ updates, ego drift, feast healing, Fiedler cut targeting).
- [ ] Implement `lattice.py` (3-biome `River-Clay` / `Brine-Flats` / `Oak-Ridge` spoilage, surplus relief waves, parochial border closure).
- [ ] Implement `meme_ecology.py` (5-norm replicator ODE, inter-biome diffusion, Clash Friction $\Phi$, and live `CovenantRegistry` $C_{kl}$ coupling).
- [ ] Wire all three into `WorldRunner.step_day()` and verify byte-identical deterministic replay in `tests/integration/test_world_replay.py`.

## Milestone 3 — Closed-Loop `scicyber.harness` Integration
- [ ] Populate `packages/scicyber/src/scicyber/harness.py` with `ShamanicHyperspaceHarness`, `BiomeSnapshot -> TopologyState` adapter, retry-with-backoff loop, and rotating JSONL `StepTrace` logging.
- [ ] Add `tests/unit/test_harness.py` covering Turbulence damping, technical query bypass (`alpha = 0`), and post-generation retry recovery.

## Milestone 4 — FastAPI Multiplayer Server (`daykeeper-world/server`)
- [ ] Implement `WS /ws/circle/{room_code}` running `SingingCircleSession`, server beat-clock broadcast, Trickster cues, and periodic `harvest_world_impulse()` into `WorldRunner`.
- [ ] Implement `WS /ws/world/{room_code}` for validated `GlyphUtterance` routing and `ClayTablet` cross-valley gifting (zero text chat).
- [ ] Move any LLM calls onto an `asyncio.Queue` worker so inference never blocks the beat clock.
- [ ] Add FastAPI `TestClient` WebSocket integration tests in `tests/integration/test_ws_rooms.py`.

## Milestone 5 — Zero-Text WebAudio & Mandala Client (`apps/daykeeper-world/web/`)
- [ ] Build single-file `index.html` (vanilla JS, Canvas 2D, WebAudio API, zero npm).
- [ ] Render breathing 2/4/8/12-fold polar mandala, 7-seat Singing Circle, call-and-response arcs, Trickster pulse, and 5 pentatonic stones (`A S D F G`) synced to server beat ticks.
- [ ] Hide all numeric metrics (`N`, `dN/dt`, `D_eff`, Fiedler cut, active invariants) behind the `I` diagnostic drawer toggle.

## Milestone 6 — Monte Carlo Balance Regression & PyTorch Steering
- [ ] Implement `apps/daykeeper-world/src/daykeeper_world/cli/mc_balance.py` (100 seeds × 365 days; exits non-zero if survival/crisis rates leave `configs/balance_v1.yaml` bands).
- [ ] Implement `packages/scicyber/src/scicyber/steering_torch.py` (norm-preserving `register_forward_hook` with `finally:` cleanup) and `steering_eval.py` (Pareto sweep over `configs/eval_dilemmas.jsonl` writing `configs/steering_calib_v1.yaml`).

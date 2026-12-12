# Simulacrum Roadmap (Human-First v1)

**v1 Objective:** Deliver a playable, zero-install, offline-resilient 7-seat cybernetic tribal multiplayer game for human players (including a playable Human Trickster), backed by a deterministic pure-Python simulation core and Monte Carlo balance gates.

Live local LLM inference, serverless WebRTC browser meshes, and physical LoRa/ESP32 hardware bridges are strictly deferred to **v2 (post-M6)** so v1 reaches friends' night cleanly without scope creep.

---

## Completed Milestones

- [x] **Milestone 1 (`566cc56`) — Tier 0 Symbolic Contracts (`glyphlang`)**
  - Stdlib-only 32-byte `MeshBeacon` binary frames (CRC-16), canonical JSON serialization, `GL-HONEST-06` utterance validation, `BiomeSnapshot`, `ClayTablet` hashing, and tier-boundary guards (59 passing tests).
- [x] **Milestone 2 (`bfff020`, `ba06386`) — Tier 1 Linear Algebra & Tier 2 Dynamics Kernel**
  - Pure-Python `scicyber/linalg.py` (Jacobi eigensolver, zero-degree-safe `L_sym`, Fiedler cut, von Neumann entropy; zero `numpy`).
  - Validating YAML loader (`shamanic_engine/config.py`) reading `configs/balance_v1.yaml`.
  - Pure-function coupled subsystems: `trust_graph.py` (erosion, asymmetric hoarding resentment, feast healing), `lattice.py` (spoilage, eco-linked `harvest_rate`, proportional relief cap, strong-Allee logistic regrowth), `meme_ecology.py` (simplex projection, `norm_eff_dim`, `CovenantRegistry` ratchet), and `WorldRunner` verified by two-subprocess per-day replay digests (118 passing tests).

---

## Active v1 Path

- [x] **Milestone 3 (`d528728`) — Tier 1 Cybernetic Harness (`scicyber`)**
  - `TopologyState` in Tier 1 (`scicyber/topology.py`); `snapshot_to_topology` in Tier 2 (`shamanic_engine/adapter.py`), importing Tier 0 `BiomeSnapshot` and Tier 1 `TopologyState`.
  - `HyperspaceAlphaController`: `Habit` / `Optimal` / `Turbulence` regime classifier and continuous steering gain `alpha` with strict `alpha = 0.0` bypass on technical queries.
  - `GlyphRuleSet` + bounded retry/backoff loop (`scicyber/harness.py`) with injected `sleep_fn` (zero wall-clock sleeps in tests).
  - `SteerableModelBackend` protocol, deterministic `MockSteerableBackend` (injected `random.Random`), canonical JSONL `StepTrace` logging, and fresh-subprocess import isolation test.
  - **Exit gate:** `make check` green, deterministic `StepTrace` replay verified, zero Tier 2/3 or ML imports in `scicyber`.

- [x] **Milestone 4 (`88f7660`) — Tier 3 Live Multiplayer Hub (`apps/daykeeper-world`)**
  - FastAPI `/ws/room/{room_id}` JSON hub plus `/health` and `/api/tablets`; 7 seats (two per valley + playable Human Trickster) with deterministic 1–7 scaling, opaque `seat_token` reconnects and grace holds; room create/reset by `room_id`.
  - Pure 16-beat `analyzer.py`: phase coherence (answers-only, `5/6` locked), turn-taking balance, dominance with acoustic damping hint, motif entropy, fracture; all timing manual/injected (zero wall-clock sleeps).
  - `session.py` bridges live metrics into `WorldRunner`, `snapshot_to_topology` and `HyperspaceAlphaController`; Tier 0/2 `GL-HONEST-06` gating with structured feedback; legal glyphs per seat on every state broadcast; glyphs mutate the next day and broadcast; *Wayeb'* Trecena fires sealed `ClayTablet`s.
  - Room-scoped SQLite `ArchiveStore` (canonical payload, full SHA-256, sealed hash, parent lineage, timestamp, verified) bootstraps new sessions and serves lineage over HTTP.
  - **Exit gate:** 403 tests, `ruff` + `mypy packages apps` clean, `demo_m4` evidence, and a multi-client `TestClient` arc proving drought → legal `OFFER_FEAST` relief → *Wayeb'* window → *Trecena* Generation II tablet → SQLite persistence deterministically with zero sleeps.
  - M4 wire contract: `apps/daykeeper-world/PROTOCOL.md` (the M5 `MeshTransport` seam).

- [ ] **Milestone 5 — Tier 3 Zero-Install Sensory Client (`web/index.html`)**
  - Single-file, zero-npm HTML5 Canvas 2D + WebAudio client runnable offline in any modern browser.
  - 4 visual layers: 3 biome arcs with orbiting perishable surplus beads, 7 seats with live Fiedler trust threads, 16x16 polar mandala (2/4/8/12-fold symmetry), and 5 pentatonic stones (`A S D F G`) plus honesty-gated icon glyphs.
  - Procedural WebAudio engine (warm pentatonic voices, stereo seat panning, algorithmic reverb, sub-bass drought drone, interlock overtones), 60-second silent warm-up mode, optional `I` telemetry drawer, and a transport-agnostic `MeshTransport` interface seam.
  - **Exit gate:** End-to-end browser playtest over LAN/tunnel with zero text chat required.

- [ ] **Milestone 6 — Statistical Balance Gate & Friends' Night Polish**
  - Headless `mc_balance.py` Monte Carlo sweep (100+ seeds, multi-year horizons) verifying survival bands, crisis rates, and regime occupancy against `configs/balance_v1.yaml` as a CI check.
  - Live session pacing calibration (~25-minute mythic arc), acoustic polish, and remote tunnel instructions for friends' night.
  - **Exit gate:** CI Monte Carlo gate green; successful live multiplayer session sealing a Generation II `ClayTablet`.

---

## Deferred to v2 (Post-M6)

- [ ] Local steered LLM companion/Trickster implementing `SteerableModelBackend` (`llama.cpp` / Vulkan GPU backend).
- [ ] Serverless browser-to-browser `WebRtcMeshTransport` with offline QR-code SDP handshake and peer beat sync.
- [ ] `WebSerialBeaconTransport` streaming 32-byte `glyphlang` frames to ESP32/LoRa radios.
- [ ] Rule-of-Two second Tier 2 domain adapter (simulated local microgrid / mutual-credit commons) to validate standalone packaging of `glyphlang` and `scicyber`.

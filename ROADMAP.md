# Simulacrum Roadmap (Human-First v1)

> **Note (paste integrity):** transcribed from a chat paste that was truncated by
> ~338 characters inside Milestone 5/6. The gap is marked with an HTML comment
> below; everything outside that marker is verbatim. Nothing was invented to fill it.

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

- [ ] **Milestone 3 — Tier 1 Cybernetic Harness (`scicyber`)**
  - `TopologyState` and `snapshot_to_topology` adapter (Tier 1 -> Tier 0 only).
  - `HyperspaceAlphaController`: `Habit` / `Optimal` / `Turbulence` regime classifier and continuous steering gain `alpha` with strict `alpha = 0.0` bypass on technical queries.
  - `GlyphRuleSet` + bounded retry/backoff loop (`scicyber/harness.py`) with injected `sleep_fn` (zero wall-clock sleeps in tests).
  - `SteerableModelBackend` protocol, deterministic `MockSteerableBackend` (injected `random.Random`), canonical JSONL `StepTrace` logging, and fresh-subprocess import isolation test.
  - **Exit gate:** `make check` green, deterministic `StepTrace` replay verified, zero Tier 2/3 or ML imports in `scicyber`.

- [ ] **Milestone 4 — Tier 3 Live Multiplayer Hub (`apps/daykeeper-world`)**
  - FastAPI WebSocket room server hosting up to 7 human seats (3 valleys + playable Human Trickster) with deterministic seat scaling for 1–3 player tests.
  - Server-side beat clock, latency-forgiving interlock window, musical behavioral analyzer (phase coherence, turn-taking, dominance, motif entropy), live `GL-HONEST-06` gating, and SQLite `oral_archive` for Generation II `ClayTablet` persistence.
  - **Exit gate:** Multi-client WebSocket integration tests green; full crisis -> feast -> *Wayeb'* -> *Trecena* tablet firing proven via scripted client test.

- [ ] **Milestone 5 — Tier 3 Zero-Install Sensory Client (`web/index.html`)**
  - Single-file, zero-npm HTML5 Canvas 2D + WebAudio client runnable offline in any modern browser.
  - 4 visual layers: 3 biome arcs with orbiting perishable surplus beads, 7 seats with live Fiedler trust threads, 16x16 polar mandala (2/4/8/12-fold symmetry), and 5 pentatonic stones (`A S D F G`) plus honesty-gated icon glyphs.
  - Procedural WebAudio engine (warm pentatonic voices, stereo seat panning, algorithmic reverb, sub-bass drought drone, interlock overtones), 60-second silent warm-up mode, optional `I` telemetry drawer, and a transport-agnostic `MeshTransport` interface seam.
  - **Exit gate:** End-to-end browser playtest over LAN/tunnel with zero text chat re

<!-- [PASTE TRUNCATED — ~338 characters missing here: the remainder of the Milestone 5
     exit gate, the Milestone 6 heading, and its opening bullets. Restore from the
     Human-First v1 source; nothing below this marker was invented.] -->

stic polish, and remote tunnel instructions for friends' night.
  - **Exit gate:** CI Monte Carlo gate green; successful live multiplayer session sealing a Generation II `ClayTablet`.

---

## Deferred to v2 (Post-M6)

- [ ] Local steered LLM companion/Trickster implementing `SteerableModelBackend` (`llama.cpp` / Vulkan GPU backend).
- [ ] Serverless browser-to-browser `WebRtcMeshTransport` with offline QR-code SDP handshake and peer beat sync.
- [ ] `WebSerialBeaconTransport` streaming 32-byte `glyphlang` frames to ESP32/LoRa radios.
- [ ] Rule-of-Two second Tier 2 domain adapter (simulated local microgrid / mutual-credit commons) to validate standalone packaging of `glyphlang` and `scicyber`.

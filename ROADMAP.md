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

- [x] **Milestone 5 — Tier 3 Zero-Install Sensory Client (`web/index.html`)**
  - Single-file, zero-npm, zero-bundler retina HTML5 Canvas + WebAudio client (no external scripts, styles, fonts, audio files or service worker), served at `GET /` with `manifest.json`/`icon.svg` for Add to Home Screen.
  - 4 visual layers: 3 biome sectors with orbiting perishable surplus beads, 7 seats with live Fiedler trust threads and weakest-edge fracture, a 16x16 polar lattice plus rotating/breathing sacred-geometry mandala with bloom-driven 2/4/8/12-fold symmetry, and 5 curved pentatonic stones (`A S D F G`, multi-touch + keyboard) with 5 honesty-gated ritual seals.
  - Transport-agnostic `MeshTransport` seam: protocol-verbatim `WebSocketTransport` (sessionStorage `seat_token`, reconnect/backoff, clean leave/reset) plus an honest `SoloPracticeTransport` (unlit valleys, practice bloom, 60 s silent warm-up). No fabricated peers or economy.
  - Procedural WebAudio: reference clay-drum/ocarina, glassy FM chime, wooden marimba and bent-pluck timbres at GDD pitch classes, stereo seat panning, FDN reverb, phone-audible drought drone, a soft beat-synced `82 -> 38 Hz` heartbeat, interlock overtones, GDD §3.3 bloom tiers/filter, and per-seat `circle.damping.gain` (never a global duck).
  - Optional `I` telemetry drawer (tzolkin, day, regime, alpha, lambda_2, d_eff, bloom, warnings, share URL, reconnect/leave) and a verified Clay Tablet chronicle overlay after the gong tail. Zero mandatory text or chat during play.
  - FastAPI static routes preload the assets at startup and degrade to `503` without taking down `/health`, `/api/tablets`, `/tick` or `/ws/room/{room_id}`; `make run-lan` plus a tunnel checklist covers phone + laptop play.
  - M5.1 live-play parity pass: reference slate HUD/HTML-SVG dock/veil/right-side drawer/sealed tablet card; server-driven canvas layers; the reference timbres + heartbeat; fixes for the note double-count, transient reconnect, guessed glyph target, solo seat identity, audio node cleanup and the `daykeeper_world.server:app` Makefile target.
  - M5.2 live-room presence pass: serialized join/leave/reconnect fan-out with an old-socket ownership guard; measured HUD/dock clear zones; hollow empty seats, peer presence halos and a local double halo; a read-only Circle Voices roster with live note counts; a prior-speaker thread flare on every incoming peer note; and a declared `websockets>=12` runtime backend for live Uvicorn upgrades.
  - M5.3 staged-loop pass: additive wire-v1 `stage` / trust-filtered `draft` / unfiltered `state.score`; per-seat staged-versus-active 16-step patterns with bar-line commits; balance-backed full/rhythm/hidden visibility; brush-first anchored horizon; nested fractal octaves and tablet core; sample-accurate `barStart + phase * step` WebAudio scheduling.
  - M5.4 full sensory integration: additive wire-v1 `state.memes` (`clash`/`harmony`/`norms`/`covenants`) drives fractal phase-splitting, micro-detune, overtone warmth and a covenant phase-lock bloom; a config-driven autonomous Seat-6 Trickster injects deterministic syncopated counter-steps on Habit/dominance and yields to a human; additive `state.ancestor` renders the latest sealed `ClayTablet` as the deepest-octave watermark with *Wayeb'* shimmer; a measured reclamation pass keeps the client under 160 KiB.
  - M5.5 Hearth / stage mode: `join.observer` adds zero-seat observers with `welcome(seat=null, observer=true)`, a separate `RoomHub` observer registry, player-only `draft` fan-out, `observer_readonly` guards, and additive `state.stage_present`; `?mode=stage` runs a wide 16:9 TV display with full room audio and a join badge, while phones auto-handoff to Controller Audio (loop/heartbeat/drone/chime/shimmer suppressed, local touch previews retained) with a manual Full/Controller/Muted HUD. A structural reclamation pass lands the client at 155,793 bytes (8 KiB free for the icaro DSP upgrade).
  - M5.5b *icaro* WebAudio DSP: a fresh `masterComp` headroom bus (`-14/12/4`) replaces the old limiter; `JI12` + `stoneHz` blend 12-TET to scale-agnostic Just Intonation for every ensemble voice and phone preview; one shared 0.4 s smoothed-noise buffer drives velocity-scaled shacapa flicks/back-swishes; River-Clay voices use two parallel formants, a clamped previous-pitch scoop, a 6% sigh and one shared 5.2 Hz vibrato with per-note disconnects; a beat-locked theta LFO modulates the drone filter/amplitude and is ramped to zero in Controller/Muted modes. Net +2,823 bytes → **158,616 bytes** (under the untouched 159,500 gate), 4 new static guards, 514 tests (later 538 after the M5.6 audit suites).
  - **Exit gate:** 510 tests, `ruff` + `mypy packages apps` clean, static client audit (seam, protocol alignment, no CDNs, no sandbox/local simulation, zero inputs, sub-159.5 KiB), and a LAN/tunnel multi-device playtest with zero text chat required.

- [x] **Milestone 5.6 — Native Vega 64 Vulkan Stage (`apps/daykeeper-stage`)**
  - Installable Tier 3 `wgpu-py` (Mesa RADV Vulkan) 4K TV engine: observer-only `Hearth-Vulkan` handshake (`observer: true`, drafts hard-dropped), `net.py` RoomView with covenant/trickster rising-edge flashes and verbatim ancestor ROM, `audio_fft.py` four bands tuned 1:1 to the M5.5b icaro DSP, and a `StagePacker` with a 112-byte `StageUniforms`, 56×vec4 score, 49-float trust matrix, 8×vec4 seat slot (`0..6` seats + slot 7 `weakest_cut`) and 16×16 `r8unorm` ancestor texture.
  - Four passes: `kene_sim.wgsl` Gray-Scott + spore compute, `fractal.wgsl` HDR KIFS raymarch with live kené wall projection and 2-tap clash prism, `ritual_overlay.wgsl` additive spores/horizon/seats/Trickster/weakest-cut arc, and `bloom_tonemap.wgsl` half-res Kawase + ACES with an `SRGB` override so gamma is applied once.
  - CLI `--url/--fullscreen/--spores/--render-scale/--audio-device/--demo`, guarded GLFW fullscreen with F11/Escape, `make install-stage`, `make stage`, `make run-hearth`; docs cover Ubuntu and Arch Vega 64 packages.
  - **Exit gate:** 538 passed + 1 GPU skip, `ruff` + `mypy packages apps` clean, `web/index.html` unchanged at 158,616 bytes, and `WIRE_VERSION = 1` untouched.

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

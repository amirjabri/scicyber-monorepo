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

## Milestone 4 — complete (`rooms`, `analyzer`, `session`, `archive_store`, `server`)
- Added Tier 3 `config.py` (transport/room wiring), `clock.py` (pure `BeatClock` + injected sleeper), `calendar.py` (Tzolk'in/Trecena labels), `wire.py` (strict JSON frames + builders), `rooms.py` (7 seats, opaque tokens, grace reconnects, registry create/reset), `analyzer.py` (pure window metrics), `archive_store.py` (room-scoped SQLite lineage), `session.py` (tier bridge + glyph effects + tablet firing), `server.py` (FastAPI WS/HTTP hub), `cli/demo_m4.py`, and `apps/daykeeper-world/PROTOCOL.md`.
- Tier 2 additions (approved): optional `WorldRunner.step_day(*, feast: bool | None = None)` preserving the M2/M3 digests, and the `circle` balance section loaded into `BalanceConfig.circle`.
- Tests: 403 total under `make check` (8.4 s), ruff clean, `mypy packages apps` clean. New suites: `test_circle_config`, `test_world_seam`, `test_clock_calendar`, `test_wire`(+edges), `test_analyzer`(+edges), `test_archive_store`(+edges), `test_rooms`(+edges), `test_session` (arc/GL-HONEST-06/effects), `test_tier3_boundaries`, `tests/integration/test_server_ws`, `test_server_edges`, `test_m4_exit_gate`, `test_demo_m4`.
- Locked math: `phase_coherence = Σ answer weights / notes` (answers only; six-note chain = `5/6 = 0.833`), gap `1..4` interlocks with one grace beat at `0.50`, entropy/balance/non-dominance pillars, fracture `density > 0.60` or collisions, damping `share >= 0.45` + `balance <= 0.70`.
- Live bridge (GDD §8.12): `novelty_n` = EMA bloom over `concrescence.weights`, `velocity_dn` its daily delta, `d_eff` the Tier 1 participation ratio of the four behavioral pillars; coherence = circle mean trust, `lambda_2` = world Fiedler; explicit strain excludes famine (reported per biome instead). This is a documented M4 proxy until Tier 1 `concrescence` lands.
- Glyph effects: `offer_feast` forces the next day's feast; `warn_drought` is informational (warnings + one-sided care trust, never food); `request_bridge` lifts the weakest cut; `call_mirror` symmetrises the worst schism; `propose_covenant` (alias `seal_covenant`) pre-synthesises the canonical clash pair. Validation runs Tier 1 `GlyphRuleSet` + Tier 2 `glyphlang_truth_validator` first, then server availability; one glyph per seat per window.
- Exit evidence: `.venv/bin/python -m daykeeper_world.cli.demo_m4` fires a verified fold-12 tablet at day 361 (`positive_days 12`, `mean_d_eff 3.92`); the multi-client `TestClient` arc proves drought → feast → *Wayeb'* → tablet → SQLite and lineage, deterministically with manual ticks (zero sleeps).
- Note for M5: the hub serves only `/health`, `/api/tablets` and `/ws/room/{room_id}`; there is no browser UI yet. M5 consumes `PROTOCOL.md` and the per-seat `legal` lists.

## Milestone 5 — complete (`web/index.html`, `web_assets.py`, static routes)

- Added `apps/daykeeper-world/web/index.html` (single 110 KB file, no npm/bundler),
  `web/manifest.json`, `web/icon.svg`, and `daykeeper_world/web_assets.py`
  (UTF-8, 512 KiB cap, missing/oversized/mis-encoded assets become `None`).
  `ServerConfig.web_dir`/`DAYKEEPER_WEB_DIR` plus `default_web_dir()` allow a
  source checkout or a test fixture to supply the client.
- Served `GET /` (HTML, room-agnostic and tolerant of `?room=`), `GET
  /manifest.json` (`application/manifest+json`) and `GET /icon.svg`; assets are
  loaded once in lifespan. Missing assets degrade to `503` JSON while `/health`,
  `/api/tablets`, `/tick` and `/ws/room/{room_id}` stay up. Added `make run-lan`.
- Transport seam: `MeshTransport`, protocol-verbatim `WebSocketTransport`
  (sessionStorage `seat_token`, exponential backoff, ping/RTT, no `leave` on
  `pagehide`, replaced/reset/left handling) and an honest
  `SoloPracticeTransport` (unlit valleys, only the local seat, labelled practice
  bloom, 120 BPM, 60 s silent warm-up). The renderer and synth never touch a
  socket.
- Client: retina `Math.min(devicePixelRatio, 2)` canvas with four draw layers
  (biomes/beads, seats/trust threads, bloom-folded 16x16 mandala + 13-segment
  Trecena halo + Wayeb' palette, five curved stones + five legal-gated seals),
  multi-touch + `A S D F G`; procedural WebAudio (valley timbres, seat panning,
  FDN reverb, 110-180 Hz drought harmonics, interlock overtones, GDD §3.3
  bloom tiers and 320-3400 Hz filter, per-seat `circle.damping.gain`); optional
  `I` telemetry drawer; verified tablet overlay 3 s after the gong tail.
- Guards: `file://` never constructs a socket and skips `history.replaceState`
  (try/catch); `BeatSync.phase` clamps `dt`; own-note echoes are suppressed by a
  fingerprint queue; repeated state broadcasts do not replay events; malformed
  frames/tablets are ignored or shown as a cracked slab, never raw errors;
  reduced-motion, storage-denied, wake-lock-denied and audio-interruption paths
  are silent. No service worker, CDN, external font/audio or new dependency.
- Tests: **432 total** (403 M4 + 29 M5). New `test_web_assets.py` (5),
  `test_web_client.py` (16: mobile/retina CSS, sibling-script parsing, zero
  external resources/text chat, seam/single socket, wire + PROTOCOL.md frame
  alignment, fold thresholds, pentatonic, motif/note-cap bounds, audio
  procedural guard, manifest/icon, file/beat/damping guards, size cap) and
  `test_server_web.py` (8: `/`, room query, manifest/icon, 503 degradation with
  health/WS alive, configured web dir, live `state_paths` contract, M4 routes).
  Updated the M4 `/` assertion in `test_server_ws.py`.
- Contract notes: the live mandala is client-synthesised; only the tablet grid is
  server-verified. Fold comes from `circle.bloom` via Tier 0 thresholds; regime
  shapes motion, not geometry. Glyph motifs are 4 base tones + up to 4 recent
  stones (4-8). `note_cap` is asserted against
  `circle.max_notes_per_seat_per_window`. The default room is generated and
  persisted; `seat_token` is per-tab. No browser automation exists (no
  node/Playwright and no new dependency); the runtime gate is the LAN/tunnel
  playtest plus the static audit.
- Manual playtest: `make run-lan`; two phones/laptop join `?room=night`; veil
  unlock, background/foreground token reclaim, 1-4 beat interlock flares,
  fracture/damping, `I` drawer, share URL, illegal-glyph thud, and a manual-clock
  13-window tablet drill for the chronicle overlay. Open notes: SVG manifest
  icons are not honoured by every launcher, no service worker (offline mode is
  `file://` solo), and the client remains unminified for auditability.

## Milestone 5.1 — reference parity + live two-device fixes (on top of `f1ab84a`)
- Reference craft source: `/home/aj/Downloads/simulacrum_ref.html` (the `/tmp` copy was absent). The prototype's local world simulation, sandbox triggers, fake companion echo and canvas seat switching were deliberately **not** ported.
- Runtime fixes: the own-note echo no longer double-counts against the 8-note cap (the old client blocked after 4 taps); a transient socket close now keeps the WebSocket retrying instead of destroying it; `glyph` frames no longer guess a server target (the server chooses from its authoritative legal set); frame-handler exceptions are reported to the drawer instead of swallowed; solo fallback preserves the player's seat/biome; ended audio voices disconnect; `run-server`/`run-lan` use `daykeeper_world.server:app`.
- Client parity: slate palette, regime phase dot, 13-segment Trecena pill, HTML/SVG ritual seals + carved stone pads, whole-veil entry, right-side telemetry drawer, sealed tablet chronicle; the canvas now draws valley sectors/beads/cracks, quadratic trust with weakest-edge fracture, a 16x16 polar lattice + 5-ring sacred geometry, seat halos/pulses, ripples, gold/teal travel waves and embers from server frames only.
- Audio parity: reference clay drum/ocarina, glassy FM chime, wooden marimba and bent-pluck recipes at GDD `[62,64,67,69,71]`; beat-synced `82 -> 38 Hz` heartbeat (toggleable); FDN reverb via `createDelay`; per-seat `applyDamping`/`voiceGain(seat)`; no global ducking bus; no audio files.
- Guards: exactly two sibling scripts with the protocol JSON first; `100dvh`/`touch-action:none`/DPR clamp/`visualViewport`; no external CDN/font/audio; no text inputs; no local `state.valleys`/sandbox/cheat strings; `heartbeat_hz` and the note cap are tested against the protocol/balance config.
- Tests: **439 total** (403 M4 + 29 M5 + 7 M5.1 guards). `test_web_client.py` now has 23 tests: existing mobile/contract/seam/audio/size checks plus Makefile target, tactile dock, no-sandbox/local-simulation, heartbeat/voice recipes, echo double-count, glyph-target and transient-reconnect guards. `ruff` and `mypy packages apps` are clean.
- Manual gate: the user will run the live two-device LAN phone + desktop playtest after this commit; the automated gate is green. Open notes: no browser automation/Playwright dependency, no service worker (offline is `file://` solo), SVG manifest icons remain launcher-dependent.


## Milestone 5.2 — live-room presence and reconnect ownership
- Root cause found in live two-device play: the join fan-out already broadcast both seats, but (a) the telemetry drawer had no connected-player roster, (b) `resize()` used fixed HUD/dock reserves so lower seats could sit under the z-indexed dock, and (c) a replaced phone socket's `finally` unregistered/disconnected the **new** socket's seat after a token reconnect, flipping the peer to `connected: false` for every client.
- Server fix: `server.py` serializes join/leave/reconnect membership and the resulting state broadcast under `room.lock`; the socket `finally` releases the seat only when `hub.socket_for(room_id, seat) is socket`. The reconnect path now leaves the new peer registered and connected. Added integration tests for second-join fan-out, leave fan-out and replaced-socket ownership.
- Client fix: `resizeCanvas` measures the actual `.top-hud` and `.bottom-dock` rects and clamps the arc/seat/mandala radii inside the clear zone. `drawSeats` now renders hollow dashed empty seats, solid glowing peer orbs with a crisp outer halo/core, a Trickster diamond/third-eye, and a pulsing double halo for the local player. Incoming peer notes pulse/ripple the source seat, increment the live window count and draw a lit thread to the previous speaker (plus the existing interlock flare).
- Telemetry: added the read-only `Circle Voices (N/7)` section. Each connected seat shows a color dot, seat number, display name, biome/role, `(you)` tag and live note count; names use `textContent`; no inputs or chat. Roster refreshes on state and note frames.
- Runtime install fix: the venv had neither `websockets` nor `wsproto`, so Uvicorn served `GET /` but rejected every `/ws/room/{room_id}` upgrade; TestClient bypassed that layer. Added `websockets>=12` to `apps/daykeeper-world/pyproject.toml`, installed it in `.venv`, proved a real two-client Uvicorn upgrade (A saw Seat 1 flip from disconnected to `Kal` connected), and added a dependency/import guard in `test_scaffold.py`.
- Tests: **447 total** (403 M4 + 29 M5 + 7 M5.1 + 4 M5.2 client guards + 3 additional server WS cases + 1 websocket-backend guard = 447; `test_web_client.py` 27, `test_server_ws.py` 11, `test_scaffold.py` 5). `ruff` and `mypy packages apps` clean; JS bracket scan 0 errors; final client ~136 KiB (<160 KiB).
- Manual gate: repeat the two-device LAN playtest (phone + desktop). Verify both icons, the Circle Voices roster, a phone background/reconnect, and that the peer remains visible after the old socket closes.


## Milestone 5.3 — staged loop + fractal horizon
- Added additive wire-v1 `stage` (strict `[[phase, stone]]`, <=8 unique phases, optional armed glyph), `draft` (trust-filtered full/rhythm/hidden per recipient), and `state.score` (unfiltered committed active loop).
- `RoomSession` now keeps staged/active per seat, commits unconditionally at every beat-15->0, persists patterns, derives 4-8 ritual tones from the active pattern, broadcasts committed glyph events/rejects, and rejects legacy `note` frames from stage-mode seats with `bad_stage`.
- Balance config gained `draft_full_trust: 0.60`, `draft_rhythm_trust: 0.35`, and `stage_max_updates_per_window: 32`; no tuning constants were hardcoded in Python.
- Client: brush-first anchored 16-wedge horizon (stone 0 inner, 4 outer), five concentric visual rings, budget pips, clear-bar control, armed glyphs, and trust-filtered ghost inlays. The old inner-mandala draw was removed and replaced by the nested `r_k = R0 * rho^(k + phi_zoom)` fractal, regime dynamics, bar imprints, and a verified tablet core.
- Audio: active score scheduling uses absolute `barStart + phase * step` values from `ctx.currentTime`, a persistent bar origin with an 80-100 ms first-bar cushion and soft drift resync; ambient chimes are suppressed while the score plays, heartbeat remains. `playNote` accepts a scheduled `when`.
- Tests: **470 total**; `test_web_client.py` 29, `test_server_ws.py` 12, `test_stage_loop.py` 9, `test_wire.py` 20. `ruff` and `mypy packages apps` are clean; final client 156.9 KiB (<160 KiB).
- Manual gate: live two-device LAN playtest after commit; verify stage drafts, score scheduling, arm/clear, and reconnect persistence.

## Milestone 5.4 — full sensory integration (on top of `96ae531`)
- Tier 2: added `MemeState.harmony_phi()` (reconciled compatibility, clamped in Tier 3) and three `circle` balance keys — `trickster_dominance_threshold: 0.70`, `trickster_habit_trigger: true`, `trickster_injected_steps: 3` (validated `2..3`) — loaded through `shamanic_engine.config.Circle` with a strict boolean reader.
- `state.memes`: additive wire-v1 `{clash, harmony, norms, covenants}`. `clash`/`harmony` normalise `clash_phi`/`harmony_phi`; `harmony` is `0` before a *Wayeb'* `propose_covenant` and positive after it.
- `state.ancestor`: `null` on Generation I; `{generation: 1 + archive.count(room_id), digest, motif, grid}` from the newest sealed `ClayTablet` (`verify_and_render_tablet`), cached by `(count, latest_hash)` on Generation II+.
- Autonomous Trickster: in `_commit_bar`, when Seat 6 is empty and the previous closed bar was a genuine `habit` (controller regime + analyzer motif monotony) or one seat exceeded `trickster_dominance_threshold`, `trickster_injected_steps` deterministic counter-steps are placed in the least-occupied phases (fixed syncopation priority), answered with a `complementary_steps` offset, ingested before close, and published as seat-6 `state.score` rows. A human on Seat 6 suppresses them on the next broadcast. `RoomSession.reset()` clears `auto_steps`/`auto_active`/the ancestor cache and `Room.reset()` calls it.
- Client: clash splits alternating fractal octaves (chromatic double edge) and applies `±clash * micro_detune_cents` detune; harmony raises filter/overtone warmth; a covenant increment eases to phase-lock with a golden/indigo bloom. Autonomous seat-6 rows light the purple trickster orb, ripple/counter-pulse, and add a read-only `(auto)` roster row. The ancestor grid is drawn verbatim at `k = D` (side `clamp(r*1.4, 18, R_h*0.46)`), with *Wayeb'* shimmer on `beat % 8 == 0`.
- Tests: +18 → **488 total**. New `test_trickster.py`, `test_m54_telemetry.py`, `test_m54_trickster.py`, `test_analyzer_phase_profile.py`; extended config, meme-ecology and web-client guards. `ruff` + `mypy packages apps` clean; client **158,850 bytes (< 160 KiB)** after the measured reclamation pass (~5.1 KiB reclaimed from the 163,953-byte feature peak): shared score/roster helpers, `byId`/`isArr`/`isInt`/`round`/`max`/`cos`/`sin` aliases, minified protocol JSON, compacted CSS/body indentation, and dead-helper removal.
- Manual gate: LAN/tunnel playtest confirming meme phase tension and the covenant snap, autonomous counter-steps on a stagnant loop, and the ancestor watermark on a Generation II room.

## Milestone 5.5 — Hearth / stage mode (on top of `82566de`)
- Wire (still v1, additive only): `join` accepts optional boolean `observer` (omitted => `false`; non-bools are `malformed`); `welcome` gains `observer` and nullable `seat`/`seat_token`; `state.stage_present` joins the snapshot; `observer_readonly` is the new stable error code. No new frame types.
- `RoomHub` keeps a separate `observers` collection under `room.lock`; `broadcast` delivers `state`/`note`/`glyph`/`tablet` to observers, `broadcast_players` handles presence edges, and every `draft` still goes only through `socket_for(seat)`. Observer finalizers never touch `Room.disconnect` or a seat. `_release_observer` compares presence before/after, so two observers -> one disconnect leaves `stage_present=True` with no redundant fan-out.
- TV-first boot: the observer handshake calls `room.ensure_session()` before setting `stage_present` and sending the first snapshot, so `?room=night&mode=stage` renders the empty temple/ancestor state immediately. `_pump` still skips rooms with zero connected players.
- Read-only guard: `stage`, `note`, `glyph`, `reset` (and a second `join`) from an observer return `reject`/`observer_readonly` with zero mutation; `ping` answers `pong`; `leave` closes the observer without freeing a seat.
- Client: `?mode=stage` sends `observer: true` and never stores a token, hides `.bottom-dock`, disables stamping/horizon/keys, expands `resizeCanvas` to a 16:9 clear zone (TV cap `max(118,min(0.36h,0.20w))`), shows the join badge on welcome and fades it at two players, and ignores `draft` frames as defence in depth. Stage audio is the full mix; stage boot forces Full Ensemble and a two-state FULL/MUTED HUD control.
- Controller Audio: player phones observe `stage_present`; a false->true edge with no manual override selects Controller mode, closing the valley drone gate and suppressing score scheduling, heartbeat, shimmer, ambient chimes, non-local notes, interlocks, rituals and fracture while `playLocal` touch previews remain. HUD cycles Full -> Controller -> Muted and sets an in-session override; standard Mute still silences everything.
- Tests: +22 -> **510 total**. New `test_m55_stage_mode.py` (8: empty-room observer boot, draft privacy, committed score/glyph, tablet fan-out, read-only guard, disconnect presence, two-observer edge, autonomous Trickster parity) plus wire, web-client (stage contract, controller gates, exact size, JS scanner) and server-web cases. `ruff` + `mypy packages apps` clean.
- Client size: **155,793 bytes** (8,047 bytes free under 160 KiB; hard M5.5 target <=159,500 met). Reclamation: safe CSS whitespace minification (1,634 B) with exact `touch-action: none;`/`user-select: none;`/`prefers-reduced-motion: reduce` spacing preserved, two-space JS dedent (5,312 B), comment/dead-constant removal (`STONE_LETTERS`, `GLYPH_META`), stone-pad transform variables, redundant `window.` prefixes and two levels of inner indentation. All M5/M5.3/M5.4 guards remain.
- Manual gate: LAN playtest with a TV at `?mode=stage` plus two phones; verify the join badge, draft privacy, phone auto-handoff, TV mute/unmute, and a second observer (native Vulkan viewer) joining/leaving without flipping `stage_present`.

## Milestone 5.5b — icaro WebAudio DSP (on top of `c0c8d6b`)
- Client-only, zero wire changes (`WIRE_VERSION` stays 1): a `masterComp` headroom bus (`threshold -14`, `knee 12`, `ratio 4`, `attack 0.008`, `release 0.18`) replaces the old `-18/6` limiter between the final synth sum and `destination`; `applyDamping`, `voiceGain(seat)` and the mute gain are untouched.
- `JI12` (12 pure ratios) + `stoneHz` derive semitone offset/octave from `PROTOCOL.pentatonic_midi[0]` and blend 12-TET → JI by `jiMix = clamp((0.65*harmony + 0.35*(d_eff-1)/3) * (1 - 0.7*clash), 0, 1)`; ensemble `playNote` and phone `playLocal` previews share the tuning.
- One shared 0.4 s mono smoothed-noise buffer (`n = 0.35*n + 0.65*white`) in `initIcaro`; sample-accurate `playShacapa` flicks (85 ms `2400->4600` Hz, `Q 2.6`, `(phase&3)===0`) and back-swishes (55 ms `4800->3000`, `Q 3.2`, `(phase&1)===1`, deterministic ±5 ms), scaled by `circle.velocity`, with the hard `controller || muted || !leafBuf || !shacAmt` gate and panner into `master` + reverb.
- River-Clay `playVocal`: saw `0.28` + triangle `0.72` into two parallel bandpass formants (`Q 5.5` / `7.5 × 0.65`) across `mm/oo/ah/ee` (`v = clamp((k*0.75 + 0.25*a)*3, 0, 3)`, upper pair clamped at index 2), 75 ms previous-pitch scoop clamped ±5 semitones with a `max(20, …)` floor, 6 % sigh when `dur >= 0.42`, one shared persistent 5.2 Hz vibrato connected to both `saw.detune` and `tri.detune` and explicitly disconnected in `saw.onended`/`disposeVoice`. Brine chime, Oak marimba and Trickster bent-pluck stay intact.
- Beat-locked theta LFO (`4.5–6.8 Hz`, integer beat multiple) modulates `drone.filter.frequency` (`thetaF`) and a unity `amp` gain downstream of `setGate` (`thetaA`); `setController(true)`/`setMuted(true)` ramp both to 0 at `0.12 s`, so Controller phones remain silent between touches.
- Tests: **514 total** (+4 `test_m55b_*` guards: headroom/JI, shacapa, formants/theta anti-leak, size). `ruff` + `mypy packages apps` clean; JS bracket scan clean; client **158,616 bytes** (net +2,823 ≤ 3,000, under the untouched 159,500 gate, 5,224 B free under 160 KiB) after a level of JS body dedent with every test-anchor indentation preserved. `node` is not installed in this environment, so `node --check` was skipped by the existing guard (the Python scanner ran green).

## Milestone 5.6 — native Vega 64 Vulkan stage (on top of `2f8ef32`)
- Added `apps/daykeeper-stage` (src layout `daykeeper_stage`): `pyproject.toml` (`wgpu>=0.33`, `rendercanvas`, `glfw`, `numpy`, `websockets`, `[audio] sounddevice`, `daykeeper-stage` script, WGSL package data), `net.py`, `audio_fft.py`, `uniforms.py`, `renderer.py`, `__main__.py`, and `shaders/{kene_sim,fractal,ritual_overlay,bloom_tonemap}.wgsl` loaded only through `importlib.resources.files("daykeeper_stage.shaders")`.
- Transport: `ObserverClient` sends only the M5.5 `{"t":"join","v":1,"name":"Hearth-Vulkan","observer":true}` handshake (no `seat_token`), ingests `welcome/state/note/glyph/tablet`, hard-drops `draft`, and derives covenant/autonomous-Seat-6 rising-edge flashes plus the verbatim 16×16 ancestor grid.
- Uniforms: 112-byte `StageUniforms` (7×vec4 std140), 56×vec4 `score_steps`, 49-f32 `trust_mat`, 8×vec4 `seats_buf` `[connected, valley_id, active_or_notes, is_auto_trickster]` with slot 7 `weakest_cut`, 16×16 `r8unorm` ancestor texture byte-verbatim.
- Renderer: `wgpu` high-performance adapter; 1024×1024 ping-pong Gray-Scott (`kene_step` 8×8×1, CFL `2*0.2+2*0.2+4*0.05=1`) seeded `R=1.0` + centre `G=0.5`; `spore_step` 64×1×1 advecting `--spores` along `grad(V)`/trust/FFT; KIFS raymarch with live kené wall projection and 2-tap clash prism; additive spore/horizon/seat/Trickster/weakest-cut overlay; half-res Kawase + ACES; `SRGB` override (1.0 on `*-srgb`) so gamma is applied exactly once; internal `--render-scale 0.67` to native 4K.
- Audio: four bands tuned 1:1 to M5.5b (`35–90`, `90–400`, `400–2400`, `2400–8000` Hz); `auto` uses `pactl get-default-sink` + `.monitor` or a monitor entry from `sounddevice.query_devices()`, with deterministic beat-clock fallback when PortAudio/numpy/monitor is absent.
- CLI/Makefile: `--url/--fullscreen/--spores/--render-scale/--audio-device/--demo`; guarded GLFW fullscreen (`set_window_monitor` on the rendercanvas window, maximized fallback, F11/Escape); `make install-stage`, `make stage`, Ctrl-C-safe `make run-hearth`. README documents Ubuntu (`mesa-vulkan-drivers libglfw3 libportaudio2 pulseaudio-utils`) and Arch (`mesa vulkan-radeon glfw portaudio pipewire-pulse`).
- Tests: **538 passed + 1 skipped** (the shader suite skips cleanly without `wgpu`/adapter): new `test_stage_uniforms.py` (7), `test_stage_net.py` (8), `test_stage_packaging.py` (6), `test_stage_shaders.py` (2, skipped) and `tests/conftest.py` source bootstrap. `ruff` + `mypy packages apps` clean (optional wgpu/rendercanvas/glfw/sounddevice/numpy imports are mypy-ignored). `web/index.html` is at **158,616 bytes**; `WIRE_VERSION` remains **1**. Open note: the headless dispatch/readback test needs a real Vulkan adapter (or LavaPipe) to execute, and fullscreen depends on the GLFW backend's private window handle.

## Audit pass — runtime, protocol and packaging hardening
- **wgpu 0.33 API correctness (would have crashed on a Vega 64):** replaced the non-existent `wgpu.ComputeState` with `wgpu.ProgrammableStage`, moved `SRGB` to `wgpu.FragmentState(constants=...)` (render-pipeline creation has no top-level `constants`), and built the composite pipeline for the actual swapchain format instead of `rgba16float`. Verified against the published `wgpu-0.33.0` and `rendercanvas-3.1.1` wheels.
- **Readback/staging:** staging buffers now include `COPY_SRC` (required by `queue.read_buffer`); `KeneSim` aligns its 1024/64 textures to 32 px and uses ceil dispatch; `write_texture` row alignment was confirmed unnecessary in wgpu-py.
- **Bloom correctness:** removed the bright/blur attachment-feedback bindings (separate bright/blur/blur2/composite bind groups), fixed bright/blur UVs to the half-res internal target, added a second blur, and made the composite sample the blurred `bloom_a` with surface-space UVs. The fullscreen ritual overlay now maps to the internal HDR target.
- **Live planes:** `KeneSim.step(trust=...)` now forwards the packed 7×7 trust matrix (spores were ignoring live trust); `kene_step` seeds from `score_steps`; the weakest-cut arc is drawn between the actual FSM seat indices; dead fractal aliasing removed.
- **Audio:** restored River-Clay's `octave: -1` in `playVocal` (vocals were an octave high), clamped the shacapa buffer offset, and made the FFT fallback NaN-safe.
- **Transport/CLI:** state `ancestor: null` now clears a stale ROM; a failed observer send leaves release to the socket finalizer so the `stage_present` false edge is still broadcast; `main` reports startup failures without a traceback; dependency ranges pinned (`wgpu<0.34`, `rendercanvas<4`, etc.).
- **Room lifecycle:** `ServerConfig.max_rooms` (default 128, `DAYKEEPER_MAX_ROOMS`) bounds the registry; `RoomRegistry` evicts a never-joined room at capacity and refuses room creation only when every slot already owns a session, so pre-join room-id spam can no longer grow memory without limit.
- **Protocol:** `wire.py` now enforces the documented 4–8 tones in `0..4` (attached-hash length validation still wins); added tests.
- **Packaging/hygiene:** built the wheel offline and verified all four WGSL files load through `importlib.resources`; removed the generated `build/` and added a `mypy` exclude so a local wheel build cannot break typecheck. Independent esprima parse of the 131,727-char client passed; the sole `innerHTML` interpolates only static palette data.
- Final gate: **538 passed + 1 GPU skip**, `ruff` + `mypy packages apps` clean, client **158,616 bytes** (≤158,793 audit cap).

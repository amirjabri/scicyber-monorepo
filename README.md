# scicyber-monorepo

Daykeeper World and The Singing Circle: a four-tier neuro-symbolic simulacrum.

| Tier | Package | Imports |
|---|---|---|
| 0 | `packages/glyphlang` | stdlib only |
| 1 | `packages/scicyber` | `glyphlang` |
| 2 | `packages/shamanic-engine` | `glyphlang`, `scicyber`, `PyYAML` |
| 3 | `apps/daykeeper-world` | all three, `fastapi`, `uvicorn` |
| 3 | `apps/daykeeper-stage` | the wire contract, `wgpu`, `rendercanvas`, `numpy` |

## First run

```bash
/usr/bin/python3 -m venv .venv
make install          # editable installs of all four packages + dev tools
make init-memory
make check            # pytest + ruff + mypy
```

## Where to look

* `GDD.md` — the design document. Constants in it are authoritative.
* `ROADMAP.md` — milestones; M1-M5.5 are complete.
* `memory-bank/progress.md` — what each milestone changed and why.
* `.clinerules` — the tier boundaries and the TDD workflow.
* `apps/daykeeper-world/PROTOCOL.md` — the M4 JSON wire contract for the M5 client.

Milestone 1 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m1
```

Milestone 3 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m3
```

Milestone 4 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m4
```

The live hub serves the Milestone 5.5 Simulacrum client at `/`: a slate HUD,
HTML/SVG ritual seals and carved stone pads over a server-state canvas, with a
beat-synced heartbeat. The telemetry drawer includes a read-only **Circle Voices** roster; the anchored
16-step horizon ring and the fractal zoom mandala are driven by server `score`,
`draft`, and `state` frames. The canvas ring is measured against the actual
HUD/dock so every seat stays visible. The same document runs as `file://` for honest solo
practice:

```bash
make run-server
# open http://127.0.0.1:8000/?room=night

# phone + laptop on the same network (no auth/TLS; use a tunnel for remote play):
make run-lan
# open http://<lan-ip>:8000/?room=night on both devices
# TV / Hearth shared display (zero-seat observer, full room audio):
# open http://<lan-ip>:8000/?room=night&mode=stage
```

M5.5 adds a zero-seat Hearth observer: `?mode=stage` sends `observer: true`,
never takes a Seat, renders committed `state`/`glyph`/`tablet` frames on a wide
16:9 canvas, and never receives a trust-gated `draft`. Phones auto-switch to
**Controller Audio** when the hearth appears (score loop, heartbeat, drones,
chimes and shimmer go quiet; local stone-brush previews remain) unless the player
chooses Full/Controller/Muted in the HUD. The TV keeps a two-state FULL/MUTED
control and always boots in Full Ensemble.

There is no build step, no npm, no bundler, no service worker and no external
script/style/font/audio dependency. A missing room id is generated as
`circle-xxxx` and persisted in `localStorage`; a per-tab `seat_token` lives in
`sessionStorage`, so a backgrounded phone reclaims its seat within the reconnect
grace. Phones: headphones are recommended (the client shows a subtle
headphone/silent-switch pictogram), and Add to Home Screen gives the fullscreen
PWA shell from `manifest.json`.

## Native TV stage (M5.6, Vega 64)

`apps/daykeeper-stage` is an installable Tier 3 Python stage: `wgpu-py` on Mesa
RADV Vulkan, four GPU passes (kené Gray-Scott + spores, HDR KIFS raymarch,
additive ritual overlay, Kawase/ACES composite) at a `0.67` internal render
scale upscaled to native 4K. It joins the room as a zero-seat observer
(`observer: true`), never sends a mutating frame, and derives its four FFT bands
from the PipeWire monitor so the TV visuals match the phones' *icaro* audio.

Ubuntu/Debian (AMD Vega 64):

```bash
sudo apt install mesa-vulkan-drivers libglfw3 libportaudio2 pulseaudio-utils
make install-stage          # adds apps/daykeeper-stage[audio] to .venv
make run-hearth             # LAN server + browser hearth + fullscreen stage
# or, with `make run-server` already running:
make stage
```

Arch:

```bash
sudo pacman -S mesa vulkan-radeon glfw portaudio pipewire-pulse libpulse
```

The stage selects the high-performance adapter, supports `--fullscreen`,
`F11` (toggle), `Escape` (quit), `--spores 262144`, `--render-scale 0.67`,
`--audio-device auto` and `--demo` for an offline synthetic state. `auto`
resolves the default PipeWire/Pulse sink via `pactl get-default-sink`
(``<sink>.monitor``) or a `monitor` entry in `sounddevice.query_devices()`, and
falls back to deterministic beat-clock envelopes when no monitor exists. `make
run-hearth` traps Ctrl-C and tears the server and stage down together. The
swapchain format is detected: `*-srgb` surfaces skip the shader gamma, linear
surfaces apply `pow(col, 1/2.2)` once. If `wgpu`/`rendercanvas` are absent the
CLI exits with an install hint instead of a traceback.

For a remote friends' night, expose the hub with a tunnel such as
`cloudflared tunnel --url http://127.0.0.1:8000`; the client upgrades to
`wss://` automatically. Do not expose the bare LAN server publicly: the M5 hub
intentionally has no accounts or TLS.

`make check` covers **538 tests** (M4's 403 plus the M5/M5.1/M5.2 static
client audit, asset-loader, static-route, live-room fan-out and reconnect
guards, plus the M5.3 staged loop, M5.4 sensory integration, M5.5 Hearth
observer/stage-mode guards and the M5.6 stage suites; the headless WGSL suite
skips cleanly without `wgpu`/an adapter). M5.4 adds the additive wire-v1 `state.memes`
telemetry (meme clash/harmony driving fractal phase-splitting, micro-detune,
warmth and covenant phase-lock bloom), the config-driven autonomous Seat-6
Trickster, and `state.ancestor` (the latest sealed Clay Tablet drawn as the
deepest-octave watermark with *Wayeb'* shimmer). M5.5 adds the optional
`join.observer` handshake, player-only draft fan-out, the `observer_readonly`
guard, `state.stage_present`, wide-display stage mode and Controller Audio; the
client is **158,616 bytes**, leaving 5,224 bytes free under the 160 KiB cap. The
M5.5b *icaro* DSP adds a `masterComp` headroom bus, scale-agnostic Just
Intonation (`stoneHz`), a shared noise-buffer shacapa rattle, vowel-formant
River-Clay voices with a shared 5.2 Hz vibrato, and a beat-locked theta drone LFO
that is hard-gated off in Controller/Muted modes. M5.6 adds the installable
`apps/daykeeper-stage` native Vega 64 Vulkan engine (observer-only, four GPU
passes, PipeWire FFT tuned to those same icaro bands); see the stage section
above. The server serializes join/leave/reconnect
fan-out and protects a reconnected seat from its old socket finalizer. The make
targets use the module-level ASGI app (`daykeeper_world.server:app`). The package
declares `websockets>=12`: base Uvicorn serves HTTP without it but rejects live
WebSocket upgrades, which TestClient does not exercise.

## Warning: two packages are called `glyphlang`

This monorepo's Tier 0 is a fresh, stdlib-only `glyphlang`. The sibling project
`../cybernetic_harness` also ships a package named `glyphlang` (the older,
pydantic-based kernel). Keep the virtualenvs separate and never activate this
`.venv` while working in that repository — the import name would resolve to
whichever one is installed in the active environment.

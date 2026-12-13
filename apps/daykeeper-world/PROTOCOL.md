# Daykeeper World — M4 Wire Protocol (v1)

The hub speaks JSON text frames. One socket carries both the fast note fan-out
and the compact world-state snapshots; Milestone 5's `MeshTransport` seam wraps
this protocol without duplicating any physics.

Endpoint: `ws://<host>/ws/room/<room_id>` (room ids: `[a-z0-9][a-z0-9_-]{0,31}`).

## Client → server

| frame | fields | notes |
|---|---|---|
| `join` | `name` (1–64 chars), `seat_token` (optional), `v` (optional, 1) | must be the first frame |
| `note` | `stone` 0–4, `phase` 0–15 optional | phase is a hint; the server snaps it within ±1 beat |
| `glyph` | `intent`, `tones` (4–8 ints 0–4), `target` optional, `attached_tablet_hash` optional | `seal_covenant` is accepted as an alias for `propose_covenant` |
| `stage` | `steps` (≤8 `[[phase, stone]]` pairs, unique phase 0–15, stone 0–4), `glyph` optional/null | a full next-bar loop pattern; `bad_stage` for invalid shape/duplicates/cap |
| `leave` | — | frees the seat immediately and invalidates its token |
| `ping` | — | answered with `pong` |
| `reset` | — | host only; closes every socket and replaces the room |

## Server → client

| frame | fields |
|---|---|
| `welcome` | `v`, `room_id`, `seat`, `seat_token`, `name`, `biome`, `role`, `reconnected` |
| `state` | `v`, `room_id`, `day`, `beat`, `window`, `wayeb`, `tzolkin`, `trecena`, `biomes`, `seats`, `score`, `trust`, `alpha`, `circle`, `live`, `warnings`, `events`, `archive` |
| `note` | `seat`, `stone`, `beat_phase`, `window`, `snapped` (server-stamped) |
| `glyph` | `seat`, `intent`, `target`, `tones`, `accepted`, `effects` |
| `draft` | `seat`, `window`, `visibility` (`full`/`rhythm`/`hidden`), `steps`, `glyph` | a trust-filtered staged preview; rhythm steps have `null` stones; hidden sends `[]` |
| `reject` | `code`, `reason`, optional `intent` (structured feedback) |
| `tablet` | `room_id`, `tablet` (sealed `ClayTablet`), `fold`, `grid` (16×16), `verified`, `parent_hash`, `trecena` |
| `error` | `code`, `reason` |
| `bye` | `reason` (`replaced`, `left`, `reset`) |
| `pong` | — |

### `state` highlights

```json
{
  "trecena": {"start_day": 349, "days": 1, "gate": null},
  "seats": [{"seat": 0, "name": "Uma", "biome": "river_clay", "role": "valley",
             "connected": true, "notes": 2,
             "legal": ["offer_feast", "warn_drought"]}],
  "trust": {"circle": {"mean": 0.62, "lam2": 1.167, "weakest": ["seat_0", "seat_2", 0.55],
                       "edges": [["seat_0", "seat_1", 0.60]]},
            "world": {"mean": 0.55, "lam2": 1.333, "weakest": ["Ix", "Wren", 0.49],
                      "schism": 0.0}},
  "alpha": {"regime": "metastable", "alpha": 0.85},
  "circle": {"bloom": 0.472, "novelty": 0.472, "velocity": 0.021, "d_eff": 3.907,
             "phase_coherence": 0.833, "turn_taking_balance": 1.0,
             "dominance": 0.333, "dominant_seat": 0, "motif_entropy": 0.97,
             "interlocks": 5, "fracture": false, "habit": false, "damping": null},
  "score": [[0, 0, 3], [0, 4, 1]],
  "archive": {"tablets": 0, "latest": null, "legacy": {"preserved_skills": []}}
}
```

### Error codes

`bad_join`, `room_full`, `not_joined`, `bad_note`, `note_flood`, `glyph_limit`,
`bad_glyph`, `bad_stage`, `malformed`, `honesty` (GL-HONEST-06), `symbol`, `motif`,
`unavailable`, `too_large`, `unknown_type`, `reset_denied`, `internal`.

## HTTP

* `GET /health` — status, version, protocol and every room's day/connect/tablet counts.
* `GET /api/tablets?room_id=&hash=` — archived tablet records (lineage chain when `hash` is given).
* `POST /api/rooms/{room_id}/tick?beats=n` — manual beat advance, only when the server runs with `manual_clock=True` (tests/demo). Returns the closed day snapshots and any tablet envelopes, and broadcasts the same frames.

## M5 client conformance (non-normative)

`apps/daykeeper-world/web/index.html` speaks this protocol verbatim; `WIRE_VERSION`
stays **1**. The document is served at `GET /`, with `GET /manifest.json` and
`GET /icon.svg` for the PWA shell. The client validates `?room=` itself, rewrites
a clean room into the URL, keeps the room id in `localStorage` and a per-tab
`seat_token` in `sessionStorage`.

| client frame | client behaviour |
|---|---|
| `join` | sent once on socket open, with the stored token; the generated name is the only display text |
| `note` | local sound and ripple first, then `{stone, phase}`; the server echo is suppressed and counted once |
| `glyph` | only when legal; sends only `{intent, tones}` (4 base tones + up to 4 recent stones); the server chooses `target` |
| `leave` | explicit Leave only; `pagehide` keeps the seat recoverable for the grace window |
| `ping` | every 20 s while joined; RTT is shown in the optional drawer |
| `reset` | host-only, hold-to-confirm; the client rejoins once after `bye(reset)` |

| server frame | client reaction |
|---|---|
| `welcome` | seat, biome, role and token; promotes from solo; a transient close keeps retrying and promotes back on the next welcome |
| `state` | slate HUD + HTML/SVG dock + server-state canvas + drawer; audio tier/filter; `circle.damping.gain` per seat |
| `note` | valley timbre by source biome, pan by seat angle, 1–4-beat answer flare |
| `glyph` | target-biome flare and an intent motif; locked icons stay honest |
| `reject` | soft thud and unlock; never raw text on the play surface |
| `tablet` | gong, then the verified 16×16 grid and chronicle overlay after the tail fades |
| `error` / `bye` | drawer status; transient closes keep the socket retrying; fatal codes or bye fall back to honest solo without error spam |
| `pong` | latency only |

The regime dot, 13-segment Trecena pill, five SVG ritual seals, five carved
stone pads, entry veil, right-side drawer and sealed tablet card are HTML/SVG.
The canvas is a server-state view. The reference prototype's local world,
companion echo, quick-drought/sandbox triggers and seat switching are
deliberately not ported. `heartbeat_hz` is local audio art (`82 -> 38 Hz`)
synchronized to the server beat; it never changes the wire.

### M5.2 live-room presence fixes (non-normative)

A `join`, `leave` or valid-token replacement is serialized under the room lock
and broadcasts the resulting `state` to every socket in the room, not only to
the joining client. The reconnect path replaces the old socket; the old
socket's finalizer may release the seat only while it is still the registered
owner, so it can never unregister or disconnect the new peer. The wire fields
are unchanged (`WIRE_VERSION` stays **1**). The telemetry drawer's read-only
**Circle Voices** roster and the measured HUD/dock clear zone are presentation
only; they do not add client-chosen world state.

### M5.3 staged-loop additions (non-normative)

`stage` is the authoritative 16-step sequencer frame. The server stores a
per-seat `staged` buffer and, at every beat 15 -> 0, unconditionally copies it to
`active` for connected stage-mode seats, ingests the active steps into the
analyzer once, re-runs GL-HONEST-06 for any armed glyph, and broadcasts the new
`state.score`. Patterns persist across bars until replaced or cleared.

A recipient receives a `draft` built from `trust.circle.matrix[sender][recipient]`:
full at `>= draft_full_trust` (0.60), rhythm-only at `>= draft_rhythm_trust`
(0.35), and an empty hidden frame below it. `state.score` is the committed,
unfiltered active loop. Stage-mode seats reject legacy `note` frames with
`bad_stage`. The wire version remains **1**.

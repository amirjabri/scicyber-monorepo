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
| `leave` | — | frees the seat immediately and invalidates its token |
| `ping` | — | answered with `pong` |
| `reset` | — | host only; closes every socket and replaces the room |

## Server → client

| frame | fields |
|---|---|
| `welcome` | `v`, `room_id`, `seat`, `seat_token`, `name`, `biome`, `role`, `reconnected` |
| `state` | `v`, `room_id`, `day`, `beat`, `window`, `wayeb`, `tzolkin`, `trecena`, `biomes`, `seats`, `trust`, `alpha`, `circle`, `live`, `warnings`, `events`, `archive` |
| `note` | `seat`, `stone`, `beat_phase`, `window`, `snapped` (server-stamped) |
| `glyph` | `seat`, `intent`, `target`, `tones`, `accepted`, `effects` |
| `reject` | `code`, `reason`, optional `intent` (structured feedback) |
| `tablet` | `room_id`, `tablet` (sealed `ClayTablet`), `fold`, `grid` (16×16), `verified`, `parent_hash`, `trecena` |
| `error` | `code`, `reason` |
| `bye` | `reason` (`replaced`, `left`, `reset`) |
| `pong` | — |

### `state` highlights

```json
{
  "seats": [{"seat": 0, "name": "Uma", "biome": "river_clay", "role": "valley",
             "connected": true, "notes": 2,
             "legal": ["offer_feast", "warn_drought"]}],
  "trust": {"circle": {"mean": 0.62, "lam2": 1.167, "weakest": ["seat_0", "seat_2", 0.55],
                       "edges": [["seat_0", "seat_1", 0.60]]},
            "world": {"mean": 0.55, "lam2": 1.333, "weakest": ["Ix", "Wren", 0.49],
                      "schism": 0.0}},
  "alpha": {"regime": "metastable", "alpha": 0.85},
  "circle": {"bloom": 0.472, "novelty": 0.472, "d_eff": 3.907,
             "phase_coherence": 0.833, "turn_taking_balance": 1.0,
             "dominance": 0.333, "dominant_seat": 0, "motif_entropy": 0.97,
             "interlocks": 5, "fracture": false, "habit": false, "damping": null},
  "archive": {"tablets": 0, "latest": null, "legacy": {"preserved_skills": []}}
}
```

### Error codes

`bad_join`, `room_full`, `not_joined`, `bad_note`, `note_flood`, `glyph_limit`,
`bad_glyph`, `malformed`, `honesty` (GL-HONEST-06), `symbol`, `motif`,
`unavailable`, `too_large`, `unknown_type`, `reset_denied`, `internal`.

## HTTP

* `GET /health` — status, version, protocol and every room's day/connect/tablet counts.
* `GET /api/tablets?room_id=&hash=` — archived tablet records (lineage chain when `hash` is given).
* `POST /api/rooms/{room_id}/tick?beats=n` — manual beat advance, only when the server runs with `manual_clock=True` (tests/demo). Returns the closed day snapshots and any tablet envelopes, and broadcasts the same frames.

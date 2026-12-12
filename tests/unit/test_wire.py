"""Strict JSON wire decoding and the outbound builders."""

from __future__ import annotations

import json

import pytest
from daykeeper_world.wire import (
    ErrorCode,
    Glyph,
    Join,
    Leave,
    Note,
    Ping,
    Reset,
    WireError,
    bye,
    canonical_intent,
    decode_client_message,
    error,
    glyph_event,
    note_event,
    pong,
    reject,
    welcome,
)


def _decode(payload: object) -> object:
    return decode_client_message(json.dumps(payload))


def test_join_round_trip_and_defaults() -> None:
    assert _decode({"t": "join", "name": "Uma"}) == Join("Uma", None)
    assert _decode({"t": "join", "name": "Uma", "seat_token": "abc", "v": 1}) == Join(
        "Uma", "abc"
    )


def test_note_defaults_and_phase() -> None:
    assert _decode({"t": "note", "stone": 3}) == Note(3, None)
    assert _decode({"t": "note", "stone": 3, "phase": 7}) == Note(3, 7)


def test_glyph_alias_is_canonicalised() -> None:
    message = _decode(
        {
            "t": "glyph",
            "intent": "seal_covenant",
            "tones": [0, 2, 4, 1],
            "target": "brine_flats",
            "attached_tablet_hash": None,
        }
    )
    assert isinstance(message, Glyph)
    assert message.intent == "propose_covenant"
    assert canonical_intent("seal_covenant") == "propose_covenant"
    assert canonical_intent("offer_feast") == "offer_feast"


@pytest.mark.parametrize(
    ("payload", "expected"),
    [
        ({"t": "leave"}, Leave()),
        ({"t": "ping"}, Ping()),
        ({"t": "reset"}, Reset()),
    ],
)
def test_control_frames(payload: dict[str, object], expected: object) -> None:
    assert _decode(payload) == expected


def test_bad_frames_raise_named_codes() -> None:
    with pytest.raises(WireError) as malformed:
        decode_client_message("not json")
    assert malformed.value.code is ErrorCode.MALFORMED
    with pytest.raises(WireError) as unknown:
        _decode({"t": "shout"})
    assert unknown.value.code is ErrorCode.UNKNOWN_TYPE
    with pytest.raises(WireError) as stone:
        _decode({"t": "note", "stone": 9})
    assert stone.value.code is ErrorCode.BAD_NOTE
    with pytest.raises(WireError) as phase:
        _decode({"t": "note", "stone": 1, "phase": 16})
    assert phase.value.code is ErrorCode.BAD_NOTE
    with pytest.raises(WireError) as tone:
        _decode({"t": "glyph", "intent": "offer_feast", "tones": [True]})
    assert tone.value.code is ErrorCode.BAD_GLYPH
    with pytest.raises(WireError) as version:
        _decode({"t": "join", "name": "Uma", "v": 2})
    assert version.value.code is ErrorCode.BAD_JOIN


def test_oversize_frame_is_refused() -> None:
    with pytest.raises(WireError) as exc:
        decode_client_message("x" * 4096, max_bytes=64)
    assert exc.value.code is ErrorCode.TOO_LARGE


def test_outbound_builders_are_json_safe() -> None:
    frames = [
        welcome("r1", 0, "tok", "Uma", "river_clay", "valley"),
        note_event(0, 2, 5, 1, False),
        glyph_event(0, "offer_feast", "brine_flats", (0, 2, 4, 1), ("feast",)),
        reject("honesty", "GL-HONEST-06", intent="offer_feast"),
        error("room_full", "full"),
        bye("replaced"),
        pong(),
    ]
    encoded = json.dumps(frames)
    assert json.loads(encoded) == frames

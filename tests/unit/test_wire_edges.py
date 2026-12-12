"""Strict wire edge cases beyond the happy path."""

from __future__ import annotations

import json

import pytest
from daykeeper_world.wire import (
    ErrorCode,
    Glyph,
    Join,
    Note,
    WireError,
    decode_client_message,
)


def _decode(payload: object) -> object:
    return decode_client_message(json.dumps(payload))


def test_bytes_frames_decode() -> None:
    raw = json.dumps({"t": "join", "name": "Uma"}).encode("utf-8")
    assert decode_client_message(raw) == Join("Uma", None)


def test_non_object_and_missing_type() -> None:
    with pytest.raises(WireError) as non_object:
        _decode([1, 2, 3])
    assert non_object.value.code is ErrorCode.MALFORMED
    with pytest.raises(WireError) as missing:
        _decode({"name": "Uma"})
    assert missing.value.code is ErrorCode.MALFORMED


def test_join_name_and_token_limits() -> None:
    with pytest.raises(WireError) as name:
        _decode({"t": "join", "name": "x" * 65})
    assert name.value.code is ErrorCode.MALFORMED
    with pytest.raises(WireError) as token:
        _decode({"t": "join", "name": "Uma", "seat_token": "x" * 257})
    assert token.value.code is ErrorCode.MALFORMED
    with pytest.raises(WireError) as empty:
        _decode({"t": "join", "name": ""})
    assert empty.value.code is ErrorCode.MALFORMED


def test_glyph_target_and_attached_limits() -> None:
    with pytest.raises(WireError) as target:
        _decode({"t": "glyph", "intent": "offer_feast", "tones": [0], "target": "x" * 33})
    assert target.value.code is ErrorCode.MALFORMED
    with pytest.raises(WireError) as attached:
        _decode(
            {
                "t": "glyph",
                "intent": "gift_tablet",
                "tones": [0],
                "attached_tablet_hash": "x" * 65,
            }
        )
    assert attached.value.code is ErrorCode.MALFORMED


def test_glyph_missing_tones_is_refused() -> None:
    with pytest.raises(WireError) as exc:
        _decode({"t": "glyph", "intent": "offer_feast"})
    assert exc.value.code is ErrorCode.BAD_GLYPH


def test_unknown_intent_is_kept_for_the_validator() -> None:
    message = _decode({"t": "glyph", "intent": "shout", "tones": [0, 1, 2, 3]})
    assert isinstance(message, Glyph)
    assert message.intent == "shout"


def test_phase_zero_is_not_confused_with_missing() -> None:
    assert _decode({"t": "note", "stone": 0, "phase": 0}) == Note(0, 0)
    assert _decode({"t": "note", "stone": 0}) == Note(0, None)


def test_bool_stone_and_float_phase_are_refused() -> None:
    with pytest.raises(WireError):
        _decode({"t": "note", "stone": True})
    with pytest.raises(WireError):
        _decode({"t": "note", "stone": 1, "phase": 1.5})

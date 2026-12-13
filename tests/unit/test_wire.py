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
    Stage,
    WireError,
    bye,
    canonical_intent,
    decode_client_message,
    draft_event,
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
        _decode({"t": "glyph", "intent": "offer_feast", "tones": [True, 1, 2, 3]})
    assert tone.value.code is ErrorCode.BAD_GLYPH
    with pytest.raises(WireError) as too_few:
        _decode({"t": "glyph", "intent": "offer_feast", "tones": [0, 1, 2]})
    assert too_few.value.code is ErrorCode.BAD_GLYPH
    with pytest.raises(WireError) as out_of_range:
        _decode({"t": "glyph", "intent": "offer_feast", "tones": [0, 1, 2, 9]})
    assert out_of_range.value.code is ErrorCode.BAD_GLYPH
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


def test_stage_canonicalises_and_allows_empty_or_eight_steps() -> None:
    assert _decode({"t": "stage", "steps": [], "glyph": None}) == Stage((), None)
    message = _decode(
        {"t": "stage", "steps": [[4, 1], [0, 3]], "glyph": "seal_covenant"}
    )
    assert message == Stage(((0, 3), (4, 1)), "propose_covenant")
    eight = _decode(
        {"t": "stage", "steps": [[i, i % 5] for i in range(8)], "glyph": None}
    )
    assert isinstance(eight, Stage) and len(eight.steps) == 8


@pytest.mark.parametrize(
    "payload",
    [
        {"t": "stage", "steps": None},
        {"t": "stage", "steps": [[0, 0]] * 9},
        {"t": "stage", "steps": [[0]]},
        {"t": "stage", "steps": [[0, 0, 0]]},
        {"t": "stage", "steps": [[True, 0]]},
        {"t": "stage", "steps": [[0, False]]},
        {"t": "stage", "steps": [[16, 0]]},
        {"t": "stage", "steps": [[0, 5]]},
        {"t": "stage", "steps": [[0, 0], [0, 1]]},
    ],
)
def test_stage_rejects_malformed_or_duplicate_steps(payload: dict[str, object]) -> None:
    with pytest.raises(WireError) as exc:
        _decode(payload)
    assert exc.value.code is ErrorCode.BAD_STAGE


def test_draft_builder_keeps_null_stones_for_rhythm_only() -> None:
    full = draft_event(0, 7, "full", [(0, 2)], "offer_feast")
    rhythm = draft_event(0, 7, "rhythm", [(0, None)], None)
    hidden = draft_event(0, 7, "hidden", [], None)
    assert full["steps"] == [[0, 2]] and full["glyph"] == "offer_feast"
    assert rhythm["steps"] == [[0, None]] and rhythm["glyph"] is None
    assert hidden["steps"] == [] and hidden["visibility"] == "hidden"
    json.dumps([full, rhythm, hidden])


def test_join_observer_defaults_to_false() -> None:
    assert _decode({"t": "join", "name": "Hearth"}) == Join("Hearth", None, False)
    assert _decode(
        {"t": "join", "name": "Hearth", "seat_token": "abc", "observer": False}
    ) == Join("Hearth", "abc", False)


def test_join_observer_true_is_preserved() -> None:
    assert _decode({"t": "join", "name": "Hearth", "observer": True}) == Join(
        "Hearth", None, True
    )


@pytest.mark.parametrize("value", ["true", 1, 0, [], {}])
def test_join_observer_must_be_a_boolean(value: object) -> None:
    with pytest.raises(WireError) as exc:
        _decode({"t": "join", "name": "Hearth", "observer": value})
    assert exc.value.code is ErrorCode.MALFORMED
    assert "observer" in exc.value.reason


def test_welcome_observer_shape_is_explicit() -> None:
    observer = welcome(
        "night", None, None, "Hearth", "", "observer", observer=True
    )
    assert observer["seat"] is None
    assert observer["seat_token"] is None
    assert observer["observer"] is True
    player = welcome("night", 0, "tok", "Uma", "river_clay", "valley")
    assert player["observer"] is False
    assert player["seat"] == 0 and player["seat_token"] == "tok"
    assert "observer_readonly" in {code.value for code in ErrorCode}

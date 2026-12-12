"""The pure beat clock and the Maya day labels."""

from __future__ import annotations

import pytest
from daykeeper_world.calendar import (
    TRECENA_DAYS,
    trecena_label,
    trecena_start_index,
    tzolkin_label,
)
from daykeeper_world.clock import BeatClock


def test_phase_and_window_math() -> None:
    clock = BeatClock(16)
    assert clock.phase == 0 and clock.window == 0
    clock.advance(5)
    assert clock.phase == 5 and clock.window == 0
    clock.advance(11)
    assert clock.phase == 0 and clock.window == 1


def test_advance_reports_closed_windows() -> None:
    clock = BeatClock(16)
    assert clock.advance(16) == 1
    assert clock.advance(17) == 1
    assert clock.phase == 1
    assert clock.advance(0) == 0


def test_negative_advance_is_refused() -> None:
    with pytest.raises(ValueError):
        BeatClock(16).advance(-1)


def test_window_size_must_be_positive() -> None:
    with pytest.raises(ValueError):
        BeatClock(0)


def test_tzolkin_cycle() -> None:
    assert tzolkin_label(0) == "1 Imix"
    assert tzolkin_label(13) == "1 Ix"
    assert tzolkin_label(260) == "1 Imix"
    assert tzolkin_label(TRECENA_DAYS - 1) == "13 Ben"
    with pytest.raises(ValueError):
        tzolkin_label(-1)


def test_trecena_window_and_label() -> None:
    assert trecena_start_index(0) == 0
    assert trecena_start_index(12) == 0
    assert trecena_start_index(13) == 13
    assert trecena_label(0) == "Imix Trecena"
    assert trecena_label(14) == "Ix Trecena"

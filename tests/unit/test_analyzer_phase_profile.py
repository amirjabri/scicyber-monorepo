"""The read-only phase occupancy the autonomous Trickster reads."""

from __future__ import annotations

from daykeeper_world.analyzer import BehavioralAnalyzer, NoteEvent
from shamanic_engine import load_balance_config

CFG = load_balance_config().circle


def test_phase_profile_is_sorted_and_survives_scoring() -> None:
    analyzer = BehavioralAnalyzer(CFG)
    analyzer.ingest(NoteEvent(1, 4, 3))
    analyzer.ingest(NoteEvent(0, 2, 3))
    analyzer.ingest(NoteEvent(2, 0, 7))
    assert analyzer.phase_profile() == {3: (2, 4), 7: (0,)}
    analyzer.metrics()
    assert analyzer.phase_profile() == {3: (2, 4), 7: (0,)}
    analyzer.close()
    assert analyzer.phase_profile() == {}

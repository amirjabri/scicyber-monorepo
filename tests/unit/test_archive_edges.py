"""Archive edge cases: explicit parents, ordering, cycles and empty state."""

from __future__ import annotations

import sqlite3
from pathlib import Path

import pytest
from daykeeper_world.archive_store import ArchiveStore, TabletIntegrityError
from glyphlang.contracts import BiomeSnapshot
from glyphlang.protocol import ClayTablet, fire_clay_tablet


def _tablet(day: int, verse: str) -> ClayTablet:
    snapshot = BiomeSnapshot(
        biome_name="river_clay",
        day_index=day,
        surplus_food=0.42,
        is_wayeb=True,
        tzolkin_label="4 Ahau",
        agent_names=("Ix",),
        novelty_n=0.72,
        velocity_dn=0.0,
        d_eff=2.83,
    )
    return fire_clay_tablet(
        snap=snapshot,
        novelty_n=0.72,
        velocity_dn=0.0,
        d_eff=2.83,
        loom_seed=(1, 2, 3),
        motif_tones=(0, 2, 4),
        covenant_id=None,
        preserved_skills=("a",),
        epoch_title=f"T{day}",
        epoch_verse=verse,
    )


def test_empty_archive_behaviour(tmp_path: Path) -> None:
    with ArchiveStore(tmp_path / "a.sqlite") as archive:
        assert archive.count() == 0
        assert archive.latest("r1") is None
        assert archive.latest_hash("r1") is None
        legacy = archive.bootstrap("r1")
    assert legacy["tablet_hash"] is None
    assert legacy["preserved_skills"] == []


def test_explicit_parent_overrides_the_default(tmp_path: Path) -> None:
    with ArchiveStore(tmp_path / "a.sqlite") as archive:
        first = _tablet(1, "v1")
        second = _tablet(2, "v2")
        archive.seal(first, room_id="r1")
        archive.seal(second, room_id="r1", parent_hash="custom")
        record = archive.latest("r1")
    assert record is not None and record.parent_hash == "custom"


def test_records_are_sorted_by_day_across_rooms(tmp_path: Path) -> None:
    with ArchiveStore(tmp_path / "a.sqlite") as archive:
        archive.seal(_tablet(9, "late"), room_id="b")
        archive.seal(_tablet(2, "early"), room_id="a")
        records = archive.records()
    assert [record.fired_day for record in records] == [2, 9]
    assert [record.room_id for record in records] == ["a", "b"]


def test_lineage_cycle_is_detected(tmp_path: Path) -> None:
    path = tmp_path / "a.sqlite"
    first = _tablet(1, "v1")
    second = _tablet(2, "v2")
    with ArchiveStore(path) as archive:
        archive.seal(first, room_id="r1")
        archive.seal(second, room_id="r1")
    with sqlite3.connect(path) as conn:
        conn.execute(
            "UPDATE oral_archive SET parent_hash = ? WHERE tablet_hash = ?",
            (second.tablet_hash, first.tablet_hash),
        )
    with ArchiveStore(path) as archive, pytest.raises(TabletIntegrityError):
        archive.lineage(second.tablet_hash)


def test_two_rooms_keep_separate_latest_tablets(tmp_path: Path) -> None:
    with ArchiveStore(tmp_path / "a.sqlite") as archive:
        one = _tablet(1, "v1")
        two = _tablet(2, "v2")
        archive.seal(one, room_id="a")
        archive.seal(two, room_id="b")
        assert archive.latest_hash("a") == one.tablet_hash
        assert archive.latest_hash("b") == two.tablet_hash
        assert archive.bootstrap("a")["tablet_hash"] == one.tablet_hash

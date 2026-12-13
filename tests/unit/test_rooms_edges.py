"""Room edge cases: default names, no-op disconnects, capacity and views."""

from __future__ import annotations

from types import SimpleNamespace

import pytest
from daykeeper_world.config import ServerConfig
from daykeeper_world.rooms import Room, RoomRegistry


class _Archive:
    def count(self, room_id: str) -> int:
        return 0


class _Session:
    world = SimpleNamespace(day_index=0)
    archive = _Archive()

    def is_wayeb(self) -> bool:
        return True


def _factory(room_id: str, seat_views: object) -> _Session:
    return _Session()


def _tokens() -> object:
    counter = 0

    def next_token() -> str:
        nonlocal counter
        counter += 1
        return f"tok{counter}"

    return next_token


def _room(capacity: int = 7) -> Room:
    config = ServerConfig(manual_clock=True, capacity=capacity, token_factory=_tokens())
    return Room(
        "edge",
        config,
        session_factory=_factory,
        token_factory=config.token_factory,
    )


def test_default_names_follow_the_seat_number() -> None:
    room = _room()
    assert room.join("", None, 0).seat == 0
    assert room.seat_views()[0].name == "Voice 1"
    assert room.join("", None, 0).seat == 1
    assert room.seat_views()[1].name == "Voice 2"


def test_disconnect_of_an_empty_seat_is_a_noop() -> None:
    room = _room()
    room.disconnect(3, 10.0)
    assert room.connected_count() == 0
    assert room.seat_for_token("nope") is None


def test_capacity_one_rooms_hold_one_player() -> None:
    room = _room(capacity=1)
    assert room.join("Uma", None, 0).ok
    assert room.join("Kal", None, 0).reason == "room_full"


def test_room_registry_evicts_idle_rooms_at_capacity() -> None:
    config = ServerConfig(manual_clock=True, max_rooms=2, token_factory=_tokens())
    registry = RoomRegistry(config, _factory)
    assert registry.get_or_create("aaa").room_id == "aaa"
    assert registry.get_or_create("bbb").room_id == "bbb"
    assert registry.get_or_create("ccc").room_id == "ccc"
    assert "aaa" not in registry.rooms
    assert len(registry.rooms) == 2


def test_room_registry_refuses_when_every_room_has_a_session() -> None:
    config = ServerConfig(manual_clock=True, max_rooms=2, token_factory=_tokens())
    registry = RoomRegistry(config, _factory)
    registry.get_or_create("aaa").ensure_session()
    registry.get_or_create("bbb").ensure_session()
    with pytest.raises(ValueError, match="room limit"):
        registry.get_or_create("ccc")


def test_views_cover_all_seven_seats() -> None:
    room = _room()
    views = room.seat_views()
    assert len(views) == 7
    assert [view.index for view in views] == list(range(7))
    assert all(view.name == "" and not view.connected for view in views)


def test_registry_close_removes_the_room() -> None:
    registry = RoomRegistry(ServerConfig(manual_clock=True), _factory)
    registry.get_or_create("gone")
    assert registry.get("gone") is not None
    registry.close("gone")
    assert registry.get("gone") is None
    registry.close("never-seen")


def test_registry_rejects_an_invalid_room_id() -> None:
    registry = RoomRegistry(ServerConfig(manual_clock=True), _factory)
    with pytest.raises(ValueError):
        registry.get_or_create("BAD ID")

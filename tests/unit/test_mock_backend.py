"""The mock backend uses only an injected generator and is replayable."""

from __future__ import annotations

import random

import pytest
from scicyber.steering import MockSteerableBackend, SteerableModelBackend


def draws(backend: MockSteerableBackend, count: int = 20) -> list[str]:
    return [
        backend.generate("prompt", alpha=0.5, attempt=index)
        for index in range(count)
    ]


def test_mock_is_deterministic_with_the_same_seed() -> None:
    first = MockSteerableBackend(("a", "b", "c"), random.Random(7))
    second = MockSteerableBackend(("a", "b", "c"), random.Random(7))
    assert draws(first) == draws(second)


def test_mock_uses_only_the_injected_generator() -> None:
    random.seed(123)
    before = random.getstate()
    backend = MockSteerableBackend(("a", "b", "c"), random.Random(7))
    draws(backend)
    assert random.getstate() == before


def test_mock_rejects_empty_responses() -> None:
    with pytest.raises(ValueError, match="responses"):
        MockSteerableBackend((), random.Random(1))


def test_mock_satisfies_protocol() -> None:
    backend = MockSteerableBackend(("a",), random.Random(1))
    assert isinstance(backend, SteerableModelBackend)


def test_different_seeds_diverge() -> None:
    one = draws(MockSteerableBackend(("a", "b", "c"), random.Random(1)))
    two = draws(MockSteerableBackend(("a", "b", "c"), random.Random(2)))
    assert one != two

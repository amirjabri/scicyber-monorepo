"""Tier 1 topology: the 4-D participation ratio and the frozen state contract."""

from __future__ import annotations

import dataclasses
import math

import pytest
from scicyber.topology import TopologyState, participation_ratio


def test_participation_ratio_all_zero_is_one() -> None:
    assert participation_ratio((0.0, 0.0, 0.0, 0.0)) == 1.0


def test_participation_ratio_single_axis_is_one() -> None:
    assert participation_ratio((1.0, 0.0, 0.0, 0.0)) == pytest.approx(1.0)
    assert participation_ratio((0.0, -2.0, 0.0, 0.0)) == pytest.approx(1.0)


def test_participation_ratio_uniform_is_four() -> None:
    assert participation_ratio((1.0, 1.0, 1.0, 1.0)) == pytest.approx(4.0)
    assert participation_ratio((3.0, 3.0, 3.0, 3.0)) == pytest.approx(4.0)


def test_participation_ratio_two_components_is_two() -> None:
    assert participation_ratio((1.0, 1.0, 0.0, 0.0)) == pytest.approx(2.0)


def test_participation_ratio_is_scale_invariant() -> None:
    vec = (0.2, -0.5, 0.9, 0.1)
    scaled = tuple(1000.0 * v for v in vec)
    assert participation_ratio(vec) == pytest.approx(participation_ratio(scaled))


def test_participation_ratio_survives_large_values() -> None:
    result = participation_ratio((1e200, 1e200, 1e200, 1e200))
    assert result == pytest.approx(4.0)
    assert math.isfinite(result)


def test_participation_ratio_rejects_wrong_length() -> None:
    with pytest.raises(ValueError, match="four"):
        participation_ratio((1.0, 0.0, 0.0))


def test_participation_ratio_rejects_non_finite() -> None:
    with pytest.raises(ValueError, match="finite"):
        participation_ratio((1.0, math.nan, 0.0, 0.0))
    with pytest.raises(ValueError, match="finite"):
        participation_ratio((1.0, math.inf, 0.0, 0.0))


def test_topology_state_defaults_are_valid() -> None:
    state = TopologyState()
    assert state.lambda_2 == 0.0
    assert state.d_eff == 1.0
    assert state.coherence == 1.0
    assert state.novelty == 0.0
    assert state.strain == 0.0
    assert state.resonance_window is False


def test_topology_state_is_frozen() -> None:
    state = TopologyState()
    with pytest.raises(dataclasses.FrozenInstanceError):
        state.d_eff = 2.0  # type: ignore[misc]


@pytest.mark.parametrize(
    "field,value",
    [
        ("lambda_2", -0.1),
        ("lambda_2", 2.1),
        ("d_eff", 0.99),
        ("d_eff", 4.01),
        ("coherence", -0.1),
        ("coherence", 1.1),
        ("novelty", -0.1),
        ("novelty", 1.1),
        ("strain", -0.1),
        ("strain", 1.1),
    ],
)
def test_topology_state_rejects_out_of_range(field: str, value: float) -> None:
    with pytest.raises(ValueError, match=field):
        TopologyState(**{field: value})


def test_topology_state_accepts_boundaries() -> None:
    assert TopologyState(lambda_2=0.0, d_eff=1.0, coherence=0.0, novelty=0.0, strain=0.0)
    assert TopologyState(lambda_2=2.0, d_eff=4.0, coherence=1.0, novelty=1.0, strain=1.0)


@pytest.mark.parametrize(
    "field",
    ["lambda_2", "d_eff", "coherence", "novelty", "strain"],
)
def test_topology_state_rejects_non_finite(field: str) -> None:
    with pytest.raises(ValueError, match=field):
        TopologyState(**{field: math.nan})
    with pytest.raises(ValueError, match=field):
        TopologyState(**{field: math.inf})


def test_topology_state_equality_and_hash() -> None:
    a = TopologyState(lambda_2=0.5, d_eff=2.5, coherence=0.8, novelty=0.6, strain=0.1)
    b = TopologyState(lambda_2=0.5, d_eff=2.5, coherence=0.8, novelty=0.6, strain=0.1)
    assert a == b
    assert hash(a) == hash(b)

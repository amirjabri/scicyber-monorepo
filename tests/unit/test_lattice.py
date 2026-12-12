"""The three-biome lattice: spoilage, relief waves, border closure, Allee."""

from __future__ import annotations

import dataclasses

import pytest
from shamanic_engine.config import Relief, load_balance_config
from shamanic_engine.lattice import Biome, LatticeState, advance
from shamanic_engine.trust_graph import TrustGraph

NAMES = ("brine_flats", "oak_ridge", "river_clay")


def _state(**over: float) -> LatticeState:
    biomes = (
        Biome(name="brine_flats", eco=0.68, surplus=over.get("brine_flats", 0.24)),
        Biome(name="oak_ridge", eco=0.72, surplus=over.get("oak_ridge", 0.26)),
        Biome(name="river_clay", eco=0.78, surplus=over.get("river_clay", 0.30)),
    )
    return LatticeState(biomes=biomes)


def _closed() -> TrustGraph:
    """Every edge below the cut threshold: no relief can flow."""
    return TrustGraph.uniform(NAMES, 0.10)


def _open(value: float = 0.80) -> TrustGraph:
    return TrustGraph.uniform(NAMES, value)


def test_spoilage_is_exactly_the_configured_rate() -> None:
    # eco = 0 isolates spoilage: harvest contributes nothing, so the only change
    # to surplus is the configured decay.
    cfg = load_balance_config()
    before = LatticeState(
        biomes=(
            Biome("brine_flats", 0.0, 0.24),
            Biome("oak_ridge", 0.0, 0.26),
            Biome("river_clay", 0.0, 0.30),
        )
    )
    after = advance(before, trust=_closed(), config=cfg)
    for old, new in zip(before.biomes, after.biomes):
        assert new.surplus == pytest.approx(
            old.surplus * (1 - cfg.ecology.spoilage_rate), abs=1e-12
        )


def test_relief_flows_along_trusted_edges() -> None:
    cfg = load_balance_config()
    before = _state()
    after = advance(before, trust=_open(), config=cfg)
    rich = next(b for b in after.biomes if b.name == "river_clay")
    poor = next(b for b in after.biomes if b.name == "brine_flats")
    post_spoil_poor = 0.24 * (1 - cfg.ecology.spoilage_rate)
    assert poor.surplus > post_spoil_poor  # it received relief
    assert rich.surplus < 0.30 * (1 - cfg.ecology.spoilage_rate)  # it gave


def test_relief_never_drains_below_header_keep() -> None:
    cfg = load_balance_config()
    greedy = dataclasses.replace(
        cfg, relief=Relief(relief_rate=0.60, header_keep=0.05)
    )
    before = _state(river_clay=0.95)
    after = advance(before, trust=_open(), config=greedy)
    donor = next(b for b in after.biomes if b.name == "river_clay")
    assert donor.surplus >= greedy.relief.header_keep - 1e-9
    # The budget was binding, so the donor sits exactly on the keep line.
    assert donor.surplus == pytest.approx(greedy.relief.header_keep, abs=1e-9)


def test_relief_scaling_is_proportional() -> None:
    cfg = load_balance_config()
    greedy = dataclasses.replace(
        cfg, relief=Relief(relief_rate=0.60, header_keep=0.05)
    )
    before = _state(river_clay=0.95)
    after = advance(before, trust=_open(), config=greedy)
    post_spoil = {
        b.name: b.surplus * (1 - cfg.ecology.spoilage_rate)
        + cfg.ecology.harvest_rate * b.eco
        for b in before.biomes
    }
    received_brine = next(b for b in after.biomes if b.name == "brine_flats").surplus - post_spoil["brine_flats"]
    received_oak = next(b for b in after.biomes if b.name == "oak_ridge").surplus - post_spoil["oak_ridge"]
    # Symmetric receivers, so the scaled shares are equal.
    assert received_brine == pytest.approx(received_oak, abs=1e-9)
    sent = post_spoil["river_clay"] - greedy.relief.header_keep
    assert received_brine + received_oak == pytest.approx(sent, abs=1e-9)


def test_relief_is_order_independent() -> None:
    cfg = load_balance_config()
    forward = advance(_state(), trust=_open(), config=cfg)
    reversed_state = LatticeState(biomes=tuple(reversed(_state().biomes)))
    backward = advance(reversed_state, trust=_open(), config=cfg)
    by_name_forward = {b.name: (b.eco, b.surplus) for b in forward.biomes}
    by_name_backward = {b.name: (b.eco, b.surplus) for b in backward.biomes}
    assert by_name_forward == by_name_backward


def test_parochial_closure_blocks_relief() -> None:
    cfg = load_balance_config()
    after = advance(_state(), trust=_closed(), config=cfg)
    assert any("closure" in event for event in after.events)
    poor = next(b for b in after.biomes if b.name == "brine_flats")
    assert poor.surplus == pytest.approx(
        0.24 * (1 - cfg.ecology.spoilage_rate) + cfg.ecology.harvest_rate * 0.68,
        abs=1e-12,
    )


def test_allee_sign_flips_at_the_cliff() -> None:
    cfg = load_balance_config()
    above = LatticeState(biomes=(Biome("oak_ridge", 0.31, 0.5),))
    below = LatticeState(biomes=(Biome("oak_ridge", 0.29, 0.5),))
    assert advance(above, trust=_closed(), config=cfg).biomes[0].eco > 0.31
    assert advance(below, trust=_closed(), config=cfg).biomes[0].eco < 0.29


def test_allee_collapse_accelerates_per_capita() -> None:
    cfg = load_balance_config()

    def per_capita(eco: float) -> float:
        state = LatticeState(biomes=(Biome("oak_ridge", eco, 0.5),))
        after = advance(state, trust=_closed(), config=cfg).biomes[0].eco
        return abs(after - eco) / eco

    rates = [per_capita(0.29), per_capita(0.20), per_capita(0.10)]
    assert rates[0] < rates[1] < rates[2], rates


def test_regrowth_respects_a_non_unit_capacity() -> None:
    cfg = load_balance_config()
    standard = LatticeState(biomes=(Biome("oak_ridge", 1.0, 0.5, cap=1.0),))
    spacious = LatticeState(biomes=(Biome("oak_ridge", 1.0, 0.5, cap=2.0),))
    assert advance(standard, trust=_closed(), config=cfg).biomes[0].eco == pytest.approx(1.0)
    assert advance(spacious, trust=_closed(), config=cfg).biomes[0].eco > 1.0


def test_fields_stay_clamped_to_the_cap() -> None:
    cfg = load_balance_config()
    full = LatticeState(
        biomes=(Biome("brine_flats", 0.68, 0.99), Biome("river_clay", 0.78, 0.99))
    )
    after = advance(full, trust=_open(), config=cfg)
    for biome in after.biomes:
        assert 0.0 <= biome.eco <= biome.cap
        assert 0.0 <= biome.surplus <= biome.cap


def test_food_is_not_created() -> None:
    """Relief redistributes and the cap discards; nothing mints food."""
    cfg = load_balance_config()
    before = _state()
    after = advance(before, trust=_open(), config=cfg)
    available_total = sum(
        min(
            b.cap,
            b.surplus * (1 - cfg.ecology.spoilage_rate)
            + cfg.ecology.harvest_rate * b.eco,
        )
        for b in before.biomes
    )
    assert sum(b.surplus for b in after.biomes) <= available_total + 1e-12
    # No cap was hit here, so the books balance exactly.
    assert sum(b.surplus for b in after.biomes) == pytest.approx(
        available_total, abs=1e-12
    )


def test_harvest_sustains_equilibrium() -> None:
    """Healthy biomes settle at harvest/spoilage; sub-cliff biomes dry out.

    Measured: day-1 surpluses sit in 0.2408-0.2940 (the level the GDD quotes for
    the starting eco), and because ``eco`` climbs to the cap the day-30 surplus
    rises to the analytic steady state ``0.10 * 1.0 / 0.28 = 0.357143``.
    """
    cfg = load_balance_config()
    rate = cfg.ecology.harvest_rate
    spoil = cfg.ecology.spoilage_rate
    state = _state()

    first = advance(state, trust=_closed(), config=cfg)
    for biome in first.biomes:
        assert 0.24 <= biome.surplus <= 0.30, biome

    for _ in range(29):
        state = advance(state, trust=_closed(), config=cfg)
    for biome in state.biomes:
        assert biome.eco == pytest.approx(biome.cap, abs=1e-3), biome
        assert biome.surplus == pytest.approx(rate * biome.cap / spoil, abs=1e-2), biome
        assert biome.surplus > 0.30, biome

    starved = LatticeState(biomes=(Biome("oak_ridge", 0.20, 0.10),))
    for _ in range(30):
        starved = advance(starved, trust=_closed(), config=cfg)
    dying = starved.biomes[0]
    assert dying.eco < 0.02, dying
    assert dying.surplus < 0.01, dying

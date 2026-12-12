"""The frozen balance configuration is loaded, validated and not hardcoded."""

from __future__ import annotations

import dataclasses
from pathlib import Path

import pytest
from shamanic_engine.config import BalanceConfig, ConfigError, load_balance_config


def test_loader_reads_every_documented_constant() -> None:
    cfg = load_balance_config()
    assert cfg.schema_version == "1.0"
    assert cfg.preset_name == "goldilocks_v1"
    assert cfg.ecology.allee_cliff == pytest.approx(0.30)
    assert cfg.ecology.regrowth_rate == pytest.approx(0.14)
    assert cfg.ecology.spoilage_rate == pytest.approx(0.28)
    assert cfg.ecology.famine_threshold == pytest.approx(0.40)
    assert cfg.social.fiedler_cut_threshold == pytest.approx(0.35)
    assert cfg.social.ego_drift_rate == pytest.approx(0.03)
    assert cfg.social.feast_trust_gain == pytest.approx(0.08)
    assert cfg.social.hoard_asymmetry_penalty == pytest.approx(0.12)
    assert cfg.meme.replicator_dt == pytest.approx(0.18)
    assert cfg.meme.inter_biome_diffusion == pytest.approx(0.06)
    assert cfg.meme.wayeb_synergy_boost == pytest.approx(0.35)
    assert cfg.concrescence.weights == pytest.approx((0.28, 0.24, 0.24, 0.24))
    assert cfg.concrescence.ema_alpha == pytest.approx(0.30)
    assert cfg.concrescence.trecena_min_positive_days == 10
    assert cfg.concrescence.trecena_min_net_growth == pytest.approx(0.04)
    assert cfg.concrescence.trecena_min_d_eff == pytest.approx(2.40)
    assert cfg.monte_carlo.min_survival_rate == pytest.approx(0.35)
    assert cfg.monte_carlo.max_survival_rate == pytest.approx(0.60)
    assert cfg.monte_carlo.min_crisis_rate == pytest.approx(0.15)
    assert cfg.monte_carlo.max_crisis_rate == pytest.approx(0.35)


def test_relief_and_covenant_constants_are_loaded_not_hardcoded() -> None:
    cfg = load_balance_config()
    assert cfg.relief.relief_rate == pytest.approx(0.25)
    assert cfg.relief.header_keep == pytest.approx(0.05)
    assert cfg.covenant.clash_compatibility == pytest.approx(-0.45)
    assert cfg.covenant.sacred_compatibility == pytest.approx(0.35)
    assert cfg.covenant.clash_threshold == pytest.approx(0.10)
    assert cfg.meme_fitness.feast_surplus_bonus == pytest.approx(0.60)
    assert cfg.meme_fitness.vault_full_bonus == pytest.approx(0.60)


def test_weights_sum_to_one() -> None:
    cfg = load_balance_config()
    assert abs(sum(cfg.concrescence.weights) - 1.0) <= 1e-9


def test_config_is_frozen() -> None:
    cfg = load_balance_config()
    with pytest.raises(dataclasses.FrozenInstanceError):
        cfg.ecology.allee_cliff = 0.99  # type: ignore[misc]


def test_missing_key_raises_a_named_error(tmp_path) -> None:
    broken = tmp_path / "broken.yaml"
    broken.write_text(
        'schema_version: "1.0"\npreset_name: "x"\necology:\n  allee_cliff: 0.30\n',
        encoding="utf-8",
    )
    with pytest.raises(ConfigError, match="regrowth_rate"):
        load_balance_config(broken)


def test_wrong_schema_version_is_refused(tmp_path) -> None:
    source = Path(__file__).resolve().parents[2] / "configs" / "balance_v1.yaml"
    copy = tmp_path / "copy.yaml"
    copy.write_text(
        source.read_text(encoding="utf-8").replace('"1.0"', '"0.9"'), encoding="utf-8"
    )
    with pytest.raises(ConfigError, match="schema_version"):
        load_balance_config(copy)


def test_balance_config_type() -> None:
    assert isinstance(load_balance_config(), BalanceConfig)

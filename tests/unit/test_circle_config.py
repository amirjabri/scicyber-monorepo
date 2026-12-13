"""The analyzer's frozen ``circle`` section is loaded, never hardcoded."""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml
from shamanic_engine.config import DEFAULT_PATH, ConfigError, load_balance_config


def test_every_circle_constant_is_loaded() -> None:
    cfg = load_balance_config()
    circle = cfg.circle
    assert circle.window_beats == 16
    assert circle.interlock_gap_min == 1
    assert circle.interlock_gap_max == 4
    assert circle.interlock_optimal_min == 2
    assert circle.interlock_optimal_max == 3
    assert circle.interlock_grace_beats == 1
    assert circle.interlock_grace_weight == pytest.approx(0.50)
    assert circle.complementary_steps == (2, 3)
    assert circle.fracture_density == pytest.approx(0.60)
    assert circle.habit_entropy_max == pytest.approx(0.35)
    assert circle.dominance_threshold == pytest.approx(0.45)
    assert circle.damping_balance_max == pytest.approx(0.70)
    assert circle.damping_depth == pytest.approx(0.60)
    assert circle.damping_min_gain == pytest.approx(0.35)
    assert circle.interlock_trust_gain == pytest.approx(0.02)
    assert circle.fracture_trust_penalty == pytest.approx(0.02)
    assert circle.dominance_trust_penalty == pytest.approx(0.01)
    assert circle.warn_trust_gain == pytest.approx(0.02)
    assert circle.bridge_gain == pytest.approx(0.10)
    assert circle.max_notes_per_seat_per_window == 8
    assert circle.max_glyphs_per_seat_per_window == 1
    assert circle.draft_full_trust == pytest.approx(0.60)
    assert circle.draft_rhythm_trust == pytest.approx(0.35)
    assert circle.stage_max_updates_per_window == 32


def test_missing_circle_section_fails_by_name(tmp_path: Path) -> None:
    document = yaml.safe_load(DEFAULT_PATH.read_text(encoding="utf-8"))
    del document["circle"]
    path = tmp_path / "broken.yaml"
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
    with pytest.raises(ConfigError, match="circle"):
        load_balance_config(path)


def test_trickster_circle_fields_are_loaded() -> None:
    circle = load_balance_config().circle
    assert circle.trickster_dominance_threshold == pytest.approx(0.70)
    assert circle.trickster_habit_trigger is True
    assert circle.trickster_injected_steps == 3


def test_trickster_step_count_out_of_range_fails_by_name(tmp_path: Path) -> None:
    document = yaml.safe_load(DEFAULT_PATH.read_text(encoding="utf-8"))
    document["circle"]["trickster_injected_steps"] = 5
    path = tmp_path / "broken.yaml"
    path.write_text(yaml.safe_dump(document, sort_keys=False), encoding="utf-8")
    with pytest.raises(ConfigError, match="trickster_injected_steps"):
        load_balance_config(path)

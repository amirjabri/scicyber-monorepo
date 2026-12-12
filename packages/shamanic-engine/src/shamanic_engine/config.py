"""The frozen balance configuration, loaded and validated (Tier 2).

``.clinerules`` forbids hardcoding ecological, social or meme constants in Python,
so every number the simulation reads comes through :func:`load_balance_config`.
The loader fails loudly and *by name* when a key is missing, because a silently
defaulted ``spoilage_rate`` would change the world without changing any file.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any

import yaml

#: Contract version this loader understands.
SCHEMA_VERSION = "1.0"


class ConfigError(ValueError):
    """The balance configuration is missing a key or carries a wrong schema."""


def _default_path() -> Path:
    """Walk up from this module to find ``configs/balance_v1.yaml``."""
    here = Path(__file__).resolve()
    for parent in list(here.parents)[:8]:
        candidate = parent / "configs" / "balance_v1.yaml"
        if candidate.is_file():
            return candidate
    return here.parents[4] / "configs" / "balance_v1.yaml"


DEFAULT_PATH = _default_path()


@dataclass(frozen=True)
class Ecology:
    """Biome dynamics: logistic regrowth behind an Allee cliff, and spoilage."""

    allee_cliff: float
    regrowth_rate: float
    carrying_capacity: float
    spoilage_rate: float
    harvest_rate: float
    famine_threshold: float


@dataclass(frozen=True)
class Social:
    """Trust dynamics: asymmetry penalty, ego erosion, feast healing."""

    fiedler_cut_threshold: float
    ego_drift_rate: float
    feast_trust_gain: float
    hoard_asymmetry_penalty: float


@dataclass(frozen=True)
class Meme:
    """Replicator step, diffusion and the Wayeb' synergy boost."""

    replicator_dt: float
    inter_biome_diffusion: float
    wayeb_synergy_boost: float


@dataclass(frozen=True)
class Relief:
    """Open-hearth relief: how much a donor gives, and what it keeps."""

    relief_rate: float
    header_keep: float


@dataclass(frozen=True)
class MemeFitness:
    """Fitness bonuses that make feast and vaulting norms compete."""

    feast_surplus_bonus: float
    vault_full_bonus: float
    baseline: float


@dataclass(frozen=True)
class Covenant:
    """Compatibility of clashing norms, before and after synthesis."""

    clash_compatibility: float
    sacred_compatibility: float
    clash_threshold: float


@dataclass(frozen=True)
class Concrescence:
    """Pillar weights and the Trecena gate thresholds."""

    weights: tuple[float, float, float, float]
    ema_alpha: float
    trecena_min_positive_days: int
    trecena_min_net_growth: float
    trecena_min_d_eff: float


@dataclass(frozen=True)
class MonteCarlo:
    """Acceptable survival and crisis bands for the balance regression."""

    min_survival_rate: float
    max_survival_rate: float
    min_crisis_rate: float
    max_crisis_rate: float


@dataclass(frozen=True)
class BalanceConfig:
    """Every tuning constant the simulation is allowed to read."""

    schema_version: str
    preset_name: str
    ecology: Ecology
    social: Social
    meme: Meme
    relief: Relief
    meme_fitness: MemeFitness
    covenant: Covenant
    concrescence: Concrescence
    monte_carlo: MonteCarlo


def _section(document: dict[str, Any], name: str) -> dict[str, Any]:
    section = document.get(name)
    if not isinstance(section, dict):
        raise ConfigError(f"missing section {name!r} in the balance configuration")
    return section


def _number(document: dict[str, Any], key: str, where: str) -> float:
    if key not in document:
        raise ConfigError(f"missing key {key!r} in section {where!r}")
    try:
        return float(document[key])
    except (TypeError, ValueError) as exc:
        raise ConfigError(f"key {key!r} in {where!r} must be a number") from exc


def _integer(document: dict[str, Any], key: str, where: str) -> int:
    return int(_number(document, key, where))


def load_balance_config(path: Path | str | None = None) -> BalanceConfig:
    """Load and validate ``configs/balance_v1.yaml``.

    Args:
        path: optional override; defaults to the repository's balance file.

    Returns:
        A frozen :class:`BalanceConfig`.

    Raises:
        ConfigError: if the file is unreadable, the schema version differs, a
            section is absent, or a key is missing or not numeric. The message
            names the offending key.
    """
    target = Path(path) if path is not None else DEFAULT_PATH
    try:
        document = yaml.safe_load(target.read_text(encoding="utf-8"))
    except OSError as exc:
        raise ConfigError(f"cannot read balance configuration at {target}") from exc
    if not isinstance(document, dict):
        raise ConfigError(f"balance configuration at {target} is not a mapping")

    version = document.get("schema_version")
    if version != SCHEMA_VERSION:
        raise ConfigError(
            f"schema_version {version!r} is not the frozen {SCHEMA_VERSION!r}"
        )

    def _ecology() -> Ecology:
        section = _section(document, "ecology")
        return Ecology(
            allee_cliff=_number(section, "allee_cliff", "ecology"),
            regrowth_rate=_number(section, "regrowth_rate", "ecology"),
            carrying_capacity=_number(section, "carrying_capacity", "ecology"),
            spoilage_rate=_number(section, "spoilage_rate", "ecology"),
            harvest_rate=_number(section, "harvest_rate", "ecology"),
            famine_threshold=_number(section, "famine_threshold", "ecology"),
        )

    def _social() -> Social:
        section = _section(document, "social")
        return Social(
            fiedler_cut_threshold=_number(section, "fiedler_cut_threshold", "social"),
            ego_drift_rate=_number(section, "ego_drift_rate", "social"),
            feast_trust_gain=_number(section, "feast_trust_gain", "social"),
            hoard_asymmetry_penalty=_number(
                section, "hoard_asymmetry_penalty", "social"
            ),
        )

    def _meme() -> Meme:
        section = _section(document, "meme_ecology")
        return Meme(
            replicator_dt=_number(section, "replicator_dt", "meme_ecology"),
            inter_biome_diffusion=_number(
                section, "inter_biome_diffusion", "meme_ecology"
            ),
            wayeb_synergy_boost=_number(
                section, "wayeb_synergy_boost", "meme_ecology"
            ),
        )

    def _relief() -> Relief:
        section = _section(document, "relief")
        return Relief(
            relief_rate=_number(section, "relief_rate", "relief"),
            header_keep=_number(section, "header_keep", "relief"),
        )

    def _meme_fitness() -> MemeFitness:
        section = _section(document, "meme_fitness")
        return MemeFitness(
            feast_surplus_bonus=_number(
                section, "feast_surplus_bonus", "meme_fitness"
            ),
            vault_full_bonus=_number(section, "vault_full_bonus", "meme_fitness"),
            baseline=_number(section, "baseline", "meme_fitness"),
        )

    def _covenant() -> Covenant:
        section = _section(document, "covenant")
        return Covenant(
            clash_compatibility=_number(
                section, "clash_compatibility", "covenant"
            ),
            sacred_compatibility=_number(
                section, "sacred_compatibility", "covenant"
            ),
            clash_threshold=_number(section, "clash_threshold", "covenant"),
        )

    def _concrescence() -> Concrescence:
        section = _section(document, "concrescence")
        raw_weights = section.get("weights")
        if not isinstance(raw_weights, list) or len(raw_weights) != 4:
            raise ConfigError("concrescence.weights must be a list of four numbers")
        return Concrescence(
            weights=(
                float(raw_weights[0]),
                float(raw_weights[1]),
                float(raw_weights[2]),
                float(raw_weights[3]),
            ),
            ema_alpha=_number(section, "ema_alpha", "concrescence"),
            trecena_min_positive_days=_integer(
                section, "trecena_min_positive_days", "concrescence"
            ),
            trecena_min_net_growth=_number(
                section, "trecena_min_net_growth", "concrescence"
            ),
            trecena_min_d_eff=_number(
                section, "trecena_min_d_eff", "concrescence"
            ),
        )

    def _targets() -> MonteCarlo:
        section = _section(document, "monte_carlo_targets")
        return MonteCarlo(
            min_survival_rate=_number(section, "min_survival_rate", "monte_carlo_targets"),
            max_survival_rate=_number(section, "max_survival_rate", "monte_carlo_targets"),
            min_crisis_rate=_number(section, "min_crisis_rate", "monte_carlo_targets"),
            max_crisis_rate=_number(section, "max_crisis_rate", "monte_carlo_targets"),
        )

    # Built in document order, so a truncated file reports its earliest gap.
    return BalanceConfig(
        schema_version=str(version),
        preset_name=str(document.get("preset_name", "")),
        ecology=_ecology(),
        social=_social(),
        meme=_meme(),
        relief=_relief(),
        meme_fitness=_meme_fitness(),
        covenant=_covenant(),
        concrescence=_concrescence(),
        monte_carlo=_targets(),
    )


__all__ = [
    "DEFAULT_PATH",
    "SCHEMA_VERSION",
    "BalanceConfig",
    "Concrescence",
    "ConfigError",
    "Covenant",
    "Ecology",
    "Meme",
    "MemeFitness",
    "MonteCarlo",
    "Relief",
    "Social",
    "load_balance_config",
]

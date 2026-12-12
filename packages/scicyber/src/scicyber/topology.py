"""Tier 1 domain-neutral topology state and participation-ratio math.

The values here describe a spectral substrate without naming any domain entity:
connectivity, effective dimensionality, coherence, novelty and strain.
"""

from __future__ import annotations

import math
from collections.abc import Sequence
from dataclasses import dataclass
from enum import StrEnum


class Regime(StrEnum):
    """The four steering regimes named by the design document."""

    HABIT = "habit"
    METASTABLE = "metastable"
    OPTIMAL = "optimal"
    TURBULENCE = "turbulence"


def _finite(name: str, value: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{name} must be a finite number, got {value!r}") from exc
    if not math.isfinite(number):
        raise ValueError(f"{name} must be finite, got {value!r}")
    return number


@dataclass(frozen=True)
class TopologyState:
    """A frozen view of the substrate the controller reads.

    Attributes:
        lambda_2: Normalised-Laplacian connectivity in ``[0, 2]``. It is carried
            as spectral telemetry; M3 regime classification reads novelty,
            coherence and strain.
        d_eff: Four-dimensional participation ratio in ``[1, 4]``.
        coherence: Alignment in ``[0, 1]``.
        novelty: Departure from repetition in ``[0, 1]``.
        strain: Stress in ``[0, 1]``.
        resonance_window: A domain-neutral high-synergy window flag.
    """

    lambda_2: float = 0.0
    d_eff: float = 1.0
    coherence: float = 1.0
    novelty: float = 0.0
    strain: float = 0.0
    resonance_window: bool = False

    def __post_init__(self) -> None:
        for name, low, high in (
            ("lambda_2", 0.0, 2.0),
            ("d_eff", 1.0, 4.0),
            ("coherence", 0.0, 1.0),
            ("novelty", 0.0, 1.0),
            ("strain", 0.0, 1.0),
        ):
            number = _finite(name, getattr(self, name))
            if not low <= number <= high:
                raise ValueError(
                    f"{name} must be in [{low}, {high}], got {number!r}"
                )
        if not isinstance(self.resonance_window, bool):
            raise TypeError("resonance_window must be a bool")


def participation_ratio(vec4: Sequence[float]) -> float:
    """Return the four-dimensional participation ratio of ``vec4``.

    The ratio is ``(sum(v_i^2)^2) / sum(v_i^4)``, which lies in ``[1, 4]``.
    An all-zero vector returns ``1.0`` because it participates in no direction;
    the computation normalises by the largest magnitude first so very large or
    very small inputs do not overflow or underflow.

    Args:
        vec4: exactly four finite components.

    Returns:
        A float in ``[1.0, 4.0]``.

    Raises:
        ValueError: if the length is not four or any component is not finite.
    """
    if len(vec4) != 4:
        raise ValueError("participation_ratio requires exactly four components")
    values = [float(value) for value in vec4]
    if not all(math.isfinite(value) for value in values):
        raise ValueError("participation_ratio requires finite components")
    scale = max(abs(value) for value in values)
    if scale == 0.0:
        return 1.0
    scaled = [value / scale for value in values]
    squares = [value * value for value in scaled]
    total = math.fsum(squares)
    if total <= 0.0:
        return 1.0
    fourth = math.fsum(square * square for square in squares)
    if fourth <= 0.0:
        return 1.0
    ratio = (total * total) / fourth
    return min(4.0, max(1.0, ratio))


__all__ = ["Regime", "TopologyState", "participation_ratio"]

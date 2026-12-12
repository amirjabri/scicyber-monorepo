"""scicyber (Tier 1) — spectral kernels and the numbers that judge a topology.

Standard library only, apart from the optional ``[torch]`` extra used by the
steering modules. Tier 1 may import ``glyphlang`` and nothing above it.

Public surface:

* :mod:`scicyber.linalg` — Laplacians, a pure-Python Jacobi eigensolver, the
  Fiedler value, and von Neumann entropy.
* :mod:`scicyber.topology` — domain-neutral topology state and participation
  ratio.
* :mod:`scicyber.steering` — regime-aware gain and the backend seam.
* :mod:`scicyber.harness` — rules, truth gating, bounded retry and traces.
"""

from __future__ import annotations

from .harness import (
    GlyphRuleSet,
    Harness,
    HarnessOutcome,
    RejectionCode,
    RetryConfig,
    StepTrace,
    ToneBounds,
    TruthContext,
    TruthValidator,
    TruthVerdict,
    ValidationResult,
    write_step_trace,
)
from .linalg import (
    build_adjacency,
    degree,
    fiedler,
    jacobi_eigen,
    jacobi_eigenvalues,
    laplacian,
    normalized_laplacian,
    von_neumann_entropy,
)
from .steering import (
    ControllerConfig,
    HyperspaceAlphaController,
    MockSteerableBackend,
    SteerableModelBackend,
    SteeringDecision,
    apply_steering,
)
from .topology import Regime, TopologyState, participation_ratio

__version__ = "0.3.0"

__all__ = [
    "ControllerConfig",
    "GlyphRuleSet",
    "Harness",
    "HarnessOutcome",
    "HyperspaceAlphaController",
    "MockSteerableBackend",
    "Regime",
    "RejectionCode",
    "RetryConfig",
    "SteerableModelBackend",
    "SteeringDecision",
    "StepTrace",
    "ToneBounds",
    "TopologyState",
    "TruthContext",
    "TruthValidator",
    "TruthVerdict",
    "ValidationResult",
    "__version__",
    "apply_steering",
    "build_adjacency",
    "degree",
    "fiedler",
    "jacobi_eigen",
    "jacobi_eigenvalues",
    "laplacian",
    "normalized_laplacian",
    "participation_ratio",
    "von_neumann_entropy",
    "write_step_trace",
]

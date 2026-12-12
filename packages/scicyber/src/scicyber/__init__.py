"""scicyber (Tier 1) — spectral kernels and the numbers that judge a world.

Standard library only, apart from the optional ``[torch]`` extra used by the
steering modules. Tier 1 may import ``glyphlang`` and nothing above it.

Public surface:

* :mod:`scicyber.linalg` — Laplacians, a pure-Python Jacobi eigensolver, the
  Fiedler value, and von Neumann entropy.
"""

from __future__ import annotations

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

__version__ = "0.2.0"

__all__ = [
    "__version__",
    "build_adjacency",
    "degree",
    "fiedler",
    "jacobi_eigen",
    "jacobi_eigenvalues",
    "laplacian",
    "normalized_laplacian",
    "von_neumann_entropy",
]

"""shamanic_engine (Tier 2) — the deterministic world, its people and its songs.

May import ``glyphlang``, ``scicyber`` and ``PyYAML``. No FastAPI, no websockets,
no PyTorch: this tier is the simulation, not the transport.
"""

from __future__ import annotations

from .adapter import glyphlang_truth_validator, snapshot_to_topology
from .config import BalanceConfig, ConfigError, load_balance_config
from .lattice import Biome, LatticeState
from .lattice import advance as advance_lattice
from .meme_ecology import (
    NORMS,
    CovenantRegistry,
    MemeState,
    norm_eff_dim,
)
from .meme_ecology import advance as advance_memes
from .trust_graph import TrustGraph
from .trust_graph import advance as advance_trust
from .world import WorldRunner, canonical, sha256_text

__version__ = "0.3.0"

__all__ = [
    "NORMS",
    "BalanceConfig",
    "Biome",
    "ConfigError",
    "CovenantRegistry",
    "LatticeState",
    "MemeState",
    "TrustGraph",
    "WorldRunner",
    "__version__",
    "advance_lattice",
    "advance_memes",
    "advance_trust",
    "canonical",
    "glyphlang_truth_validator",
    "load_balance_config",
    "norm_eff_dim",
    "sha256_text",
    "snapshot_to_topology",
]

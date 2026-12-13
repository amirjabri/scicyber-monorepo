"""Package-data WGSL resources, loaded only via ``importlib.resources``."""

from __future__ import annotations

from importlib.resources import files

SHADER_NAMES: tuple[str, ...] = (
    "kene_sim",
    "fractal",
    "ritual_overlay",
    "bloom_tonemap",
)


def load(name: str) -> str:
    """Return one WGSL source verbatim."""
    if name not in SHADER_NAMES:
        raise KeyError(f"unknown shader {name!r}")
    return (files("daykeeper_stage.shaders") / f"{name}.wgsl").read_text(
        encoding="utf-8"
    )


def load_all() -> dict[str, str]:
    return {name: load(name) for name in SHADER_NAMES}


__all__ = ["SHADER_NAMES", "load", "load_all"]

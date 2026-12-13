"""M5.6 headless GPU gate: compile every WGSL module and dispatch compute.

The whole module skips cleanly when ``wgpu`` or a Vulkan adapter is absent, so
``make check`` stays green on a headless CI box.
"""

from __future__ import annotations

import math

import pytest

wgpu = pytest.importorskip("wgpu")
pytest.importorskip("rendercanvas")
pytest.importorskip("glfw")

from daykeeper_stage import renderer


def _device() -> object:
    try:
        return renderer.create_device(force_fallback=True)
    except Exception as exc:  # noqa: BLE001  # pragma: no cover - environment
        pytest.skip(f"no wgpu adapter: {exc}")


def test_shaders_compile_and_pipelines_build() -> None:
    device = _device()
    modules = renderer.compile_shaders(device)
    assert set(modules) == {"kene_sim", "fractal", "ritual_overlay", "bloom_tonemap"}
    pipelines = renderer.build_pipelines(device, "rgba16float")
    assert "kene" in pipelines and "spore" in pipelines
    assert "fractal" in pipelines and "overlay" in pipelines and "composite" in pipelines


def test_kene_and_spore_dispatch_reads_finite_values() -> None:
    device = _device()
    sim = renderer.KeneSim(device, size=64, spores=256)
    sim.seed()
    sim.step(uniforms=renderer.blank_uniforms(), score=renderer.blank_score(), beat=1)
    kene = sim.read_kene()
    spores = sim.read_spores()
    assert len(kene) == 64 * 64 * 4
    assert len(spores) == 256 * 4
    assert all(math.isfinite(value) for value in kene)
    assert all(math.isfinite(value) for value in spores)
    assert any(value != 0.0 for value in kene)

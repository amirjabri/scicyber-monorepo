"""M5.6 packaging: shader resources, CLI flags and the offline demo source."""

from __future__ import annotations

from importlib.resources import files
from pathlib import Path

from daykeeper_stage import __version__
from daykeeper_stage.__main__ import build_parser, demo_view
from daykeeper_stage.shaders import SHADER_NAMES, load, load_all


def test_all_four_wgsl_resources_load() -> None:
    names = ("kene_sim", "fractal", "ritual_overlay", "bloom_tonemap")
    assert SHADER_NAMES == names
    root = files("daykeeper_stage.shaders")
    for name in names:
        text = (root / f"{name}.wgsl").read_text(encoding="utf-8")
        assert text.strip()
        assert "@compute" in text or "@vertex" in text or "@fragment" in text
        assert load(name) == text
    both = load_all()
    assert set(both) == set(names)


def test_cli_defaults_and_overrides() -> None:
    parser = build_parser()
    args = parser.parse_args([])
    assert args.url == "ws://127.0.0.1:8000/ws/room/night"
    assert args.fullscreen is False
    assert args.spores == 262144
    assert args.render_scale == 0.67
    assert args.audio_device == "auto"
    assert args.demo is False
    custom = parser.parse_args(
        ["--url", "ws://h/ws/room/x", "--fullscreen", "--spores", "1024", "--render-scale", "0.5", "--audio-device", "3", "--demo"]
    )
    assert custom.url == "ws://h/ws/room/x"
    assert custom.fullscreen is True
    assert custom.spores == 1024
    assert custom.render_scale == 0.5
    assert custom.audio_device == "3"
    assert custom.demo is True


def test_demo_source_is_deterministic_and_cycles() -> None:
    first = demo_view(0.0)
    assert first == demo_view(0.0)
    assert first.room_id == "demo" and first.connected is True
    assert first.ancestor is not None
    assert len(first.ancestor) == 16 and len(first.ancestor[0]) == 16
    regimes = {demo_view(t).regime for t in (0.0, 4.0, 8.0, 12.0, 16.0, 20.0)}
    assert regimes == {"optimal", "turbulence"}
    assert any(demo_view(t).wayeb for t in (0.0, 4.0, 8.0, 12.0, 16.0, 20.0))
    assert demo_view(1.0).trickster_pulse() >= 0.0
    assert demo_view(0.0).score and len(demo_view(0.0).score) >= 1


def test_package_version() -> None:
    assert __version__ == "0.1.0"


ROOT = Path(__file__).resolve().parents[2]
STAGE = ROOT / "apps" / "daykeeper-stage" / "src" / "daykeeper_stage"


def test_renderer_uses_the_wgpu_033_api_and_safe_staging() -> None:
    text = (STAGE / "renderer.py").read_text(encoding="utf-8")
    assert "wgpu.ProgrammableStage" in text
    assert "wgpu.ComputeState" not in text
    assert "constants=constants or {}" in text
    assert "wgpu.BufferUsage.COPY_SRC" in text
    assert "trust=packed.trust_mat" in text
    assert "KeneSim(device, SIM_SIZE, spores, target_format=target_format)" in text
    for marker in ("bright_bind", "blur_bind", "blur2_bind", "composite_bind"):
        assert marker in text, marker


def test_shaders_use_surface_uvs_and_live_planes() -> None:
    bloom = (STAGE / "shaders" / "bloom_tonemap.wgsl").read_text(encoding="utf-8")
    assert "u.u0.zw * u.u6.w * 0.5" in bloom
    assert "textureSampleLevel(bloom_a" in bloom
    kene = (STAGE / "shaders" / "kene_sim.wgsl").read_text(encoding="utf-8")
    assert "score_steps[" in kene
    overlay = (STAGE / "shaders" / "ritual_overlay.wgsl").read_text(encoding="utf-8")
    assert "fn seat_point" in overlay and "let valid = step(0.0, seats[7].x)" in overlay
    fractal = (STAGE / "shaders" / "fractal.wgsl").read_text(encoding="utf-8")
    assert "textureSampleLevel(kene_tex" in fractal
    assert "u32(round(textureLoad(ancestor" in fractal

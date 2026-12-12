"""The web asset loader: UTF-8 text, size caps and missing-file degradation."""

from __future__ import annotations

from pathlib import Path

from daykeeper_world.web_assets import MAX_ASSET_BYTES, WebAssets, load_web_assets


def test_missing_dir_yields_empty_assets(tmp_path: Path) -> None:
    assets = load_web_assets(tmp_path / "missing")
    assert assets == WebAssets(index=None, manifest=None, icon=None)
    assert assets.ready is False


def test_loads_index_manifest_and_icon(tmp_path: Path) -> None:
    (tmp_path / "index.html").write_text("<canvas></canvas>", encoding="utf-8")
    (tmp_path / "manifest.json").write_text('{"name": "x"}', encoding="utf-8")
    (tmp_path / "icon.svg").write_text("<svg></svg>", encoding="utf-8")

    assets = load_web_assets(tmp_path)

    assert assets.index == "<canvas></canvas>"
    assert assets.manifest == '{"name": "x"}'
    assert assets.icon == "<svg></svg>"
    assert assets.ready is True


def test_oversized_asset_is_refused(tmp_path: Path) -> None:
    (tmp_path / "index.html").write_bytes(b"x" * (MAX_ASSET_BYTES + 1))
    assert load_web_assets(tmp_path).index is None


def test_invalid_utf8_is_refused(tmp_path: Path) -> None:
    (tmp_path / "index.html").write_bytes(b"\xff\xfe\x00bad")
    assert load_web_assets(tmp_path).index is None


def test_directory_named_index_is_refused(tmp_path: Path) -> None:
    (tmp_path / "index.html").mkdir()
    assert load_web_assets(tmp_path).index is None

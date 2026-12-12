"""Tier 3 boundaries: no upper tiers, no ML, no wall-clock sleeps in the core."""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

SRC = (
    Path(__file__).resolve().parents[2]
    / "apps"
    / "daykeeper-world"
    / "src"
    / "daykeeper_world"
)
CORE = ("analyzer.py", "session.py", "rooms.py", "archive_store.py", "wire.py")
FORBIDDEN = ("numpy", "scipy", "torch", "yaml")


def fresh(code: str) -> str:
    proc = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=False
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def test_core_modules_import_only_the_lower_tiers() -> None:
    out = fresh(
        "import daykeeper_world.analyzer, daykeeper_world.session,"
        " daykeeper_world.rooms, daykeeper_world.archive_store, sys;"
        "forbidden = ('numpy','scipy','torch','fastapi','uvicorn');"
        "print(sorted({m.split('.')[0] for m in sys.modules"
        "              if m.split('.')[0] in forbidden}))"
    )
    assert out == "[]"


def test_server_is_the_only_module_that_pulls_fastapi() -> None:
    out = fresh(
        "import daykeeper_world.server, sys;"
        "print('fastapi' in sys.modules)"
    )
    assert out == "True"


def test_tier2_still_does_not_import_tier3() -> None:
    out = fresh(
        "import shamanic_engine, sys; print('daykeeper_world' in sys.modules)"
    )
    assert out == "False"


def test_no_wall_clock_sleeps_in_the_core() -> None:
    offenders: list[str] = []
    for name in CORE:
        tree = ast.parse((SRC / name).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Attribute):
                continue
            owner = node.func.value
            if (
                isinstance(owner, ast.Name)
                and owner.id in {"time", "asyncio"}
                and node.func.attr == "sleep"
            ):
                offenders.append(f"{name}: {owner.id}.sleep")
    assert not offenders, offenders


def test_no_global_random_calls_in_the_core() -> None:
    offenders: list[str] = []
    for name in CORE:
        tree = ast.parse((SRC / name).read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "random"
                and node.attr != "Random"
            ):
                offenders.append(f"{name}: random.{node.attr}")
    assert not offenders, offenders

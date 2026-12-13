"""M0 smoke test: the four tiers import, and the tier DAG is not inverted.

This is deliberately tiny. Its job is to make `make check` meaningful before the
first feature lands: if a package cannot be imported in the venv, or if a lower
tier has grown a dependency on a higher one, that is a scaffold bug, not a
feature bug, and it should fail here.

Import boundaries are checked in a *fresh interpreter*: any test that imports
everything in-process cannot see them, because sys.modules is shared.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

THIRD_PARTY = ("pydantic", "numpy", "yaml", "fastapi", "uvicorn", "torch")


def _fresh(code: str) -> str:
    """Run ``code`` in a clean interpreter and return its stdout."""
    proc = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=False
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def test_all_four_tiers_import() -> None:
    out = _fresh(
        "import glyphlang, scicyber, shamanic_engine, daykeeper_world;"
        "print(glyphlang.__version__, scicyber.__version__,"
        "      shamanic_engine.__version__, daykeeper_world.__version__)"
    )
    assert len(out.split()) == 4, out


def test_tier0_pulls_no_third_party_modules() -> None:
    code = (
        "import glyphlang, sys;"
        "print(sorted({m.split('.')[0] for m in sys.modules"
        f"              if m.split('.')[0] in {THIRD_PARTY!r}}}))"
    )
    out = _fresh(code)
    assert out == "[]", f"Tier 0 imported third-party modules: {out}"


def test_tier1_does_not_pull_tier2_or_tier3() -> None:
    out = _fresh(
        "import scicyber, sys;"
        "print('shamanic_engine' in sys.modules, 'daykeeper_world' in sys.modules)"
    )
    assert out == "False False", out


def test_tier2_does_not_pull_tier3() -> None:
    out = _fresh("import shamanic_engine, sys; print('daykeeper_world' in sys.modules)")
    assert out == "False", out


def test_daykeeper_declares_a_live_websocket_backend() -> None:
    pyproject = (
        Path(__file__).resolve().parents[2]
        / "apps"
        / "daykeeper-world"
        / "pyproject.toml"
    ).read_text(encoding="utf-8")
    assert "websockets>=12" in pyproject
    assert (
        _fresh(
            "import importlib.util as u; "
            "print(bool(u.find_spec('websockets')))"
        )
        == "True"
    )

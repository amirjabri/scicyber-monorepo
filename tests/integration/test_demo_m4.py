"""The M4 demo runs headless in a fresh interpreter."""

from __future__ import annotations

import subprocess
import sys


def test_demo_m4_runs_and_fires_a_tablet() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "daykeeper_world.cli.demo_m4"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "act 1" in proc.stdout
    assert "trecena" in proc.stdout.lower()
    assert "verified" in proc.stdout.lower()
    assert "tablets        : 1" in proc.stdout

"""The M3 demo runs end-to-end in a fresh interpreter."""

from __future__ import annotations

import subprocess
import sys


def test_demo_m3_runs() -> None:
    proc = subprocess.run(
        [sys.executable, "-m", "daykeeper_world.cli.demo_m3"],
        capture_output=True,
        text=True,
        check=False,
    )
    assert proc.returncode == 0, proc.stderr
    assert "act 1" in proc.stdout
    assert "jsonl" in proc.stdout.lower()
    assert "technical bypass" in proc.stdout.lower()

"""Test bootstrap: make the native stage package importable from the source tree.

``make check`` must work before ``make install-stage`` (and on headless CI where
the optional ``wgpu``/``sounddevice`` wheels are absent), so the stage source
directory is added to ``sys.path`` instead of relying on an editable install.
"""

from __future__ import annotations

import sys
from pathlib import Path

STAGE_SRC = Path(__file__).resolve().parent.parent / "apps" / "daykeeper-stage" / "src"

if str(STAGE_SRC) not in sys.path:
    sys.path.insert(0, str(STAGE_SRC))

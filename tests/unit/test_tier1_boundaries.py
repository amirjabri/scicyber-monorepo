"""Tier 1 boundaries: no upper tiers, no ML/YAML, no domain nouns, no global RNG."""

from __future__ import annotations

import ast
import subprocess
import sys
from pathlib import Path

SCICYBER_SRC = (
    Path(__file__).resolve().parents[2] / "packages" / "scicyber" / "src" / "scicyber"
)
FORBIDDEN_THIRD_PARTY = (
    "numpy",
    "scipy",
    "torch",
    "yaml",
    "transformers",
    "pydantic",
    "fastapi",
    "uvicorn",
)
FORBIDDEN_NOUNS = ("biome", "feast", "villager", "trecena")


def fresh(code: str) -> str:
    proc = subprocess.run(
        [sys.executable, "-c", code], capture_output=True, text=True, check=False
    )
    assert proc.returncode == 0, proc.stderr
    return proc.stdout.strip()


def source_files() -> list[Path]:
    return sorted(SCICYBER_SRC.rglob("*.py"))


def tokens(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    found: list[str] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            found.append(node.id)
        elif isinstance(node, ast.Attribute):
            found.append(node.attr)
        elif isinstance(node, ast.arg):
            found.append(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            found.append(node.name)
        elif isinstance(node, ast.Constant) and isinstance(node.value, str):
            found.append(node.value)
    return found


def imported_modules(path: Path) -> list[tuple[str, list[str]]]:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    imports: list[tuple[str, list[str]]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend((alias.name, []) for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append((node.module or "", [alias.name for alias in node.names]))
    return imports


def test_scicyber_imports_no_tier2_or_tier3() -> None:
    out = fresh(
        "import scicyber, sys;"
        "print('shamanic_engine' in sys.modules, 'daykeeper_world' in sys.modules)"
    )
    assert out == "False False"


def test_scicyber_imports_no_third_party_modules() -> None:
    out = fresh(
        "import scicyber, sys;"
        f"forbidden = {FORBIDDEN_THIRD_PARTY!r};"
        "print(sorted({m.split('.')[0] for m in sys.modules"
        "              if m.split('.')[0] in forbidden}))"
    )
    assert out == "[]"


def test_no_game_nouns_in_tier1_source() -> None:
    offenders: list[str] = []
    for path in source_files():
        for token in tokens(path):
            lowered = token.lower()
            if any(noun in lowered for noun in FORBIDDEN_NOUNS):
                offenders.append(f"{path.relative_to(SCICYBER_SRC)}: {token!r}")
    assert not offenders, offenders


def test_no_biome_snapshot_import() -> None:
    offenders: list[str] = []
    for path in source_files():
        for module, names in imported_modules(path):
            if any("BiomeSnapshot" in name for name in names):
                offenders.append(f"{path.relative_to(SCICYBER_SRC)}: {module}")
    assert not offenders, offenders


def test_no_global_random_calls() -> None:
    offenders: list[str] = []
    for path in source_files():
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.Attribute)
                and isinstance(node.value, ast.Name)
                and node.value.id == "random"
                and node.attr != "Random"
            ):
                offenders.append(f"{path.relative_to(SCICYBER_SRC)}: random.{node.attr}")
    assert not offenders, offenders


def test_tier2_adapter_can_import_both_tiers() -> None:
    out = fresh(
        "import shamanic_engine.adapter as adapter;"
        "print(hasattr(adapter, 'snapshot_to_topology'),"
        "      hasattr(adapter, 'glyphlang_truth_validator'))"
    )
    assert out == "True True"

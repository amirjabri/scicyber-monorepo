# scicyber-monorepo

Daykeeper World and The Singing Circle: a four-tier neuro-symbolic simulacrum.

| Tier | Package | Imports |
|---|---|---|
| 0 | `packages/glyphlang` | stdlib only |
| 1 | `packages/scicyber` | `glyphlang` |
| 2 | `packages/shamanic-engine` | `glyphlang`, `scicyber`, `PyYAML` |
| 3 | `apps/daykeeper-world` | all three, `fastapi`, `uvicorn` |

## First run

```bash
/usr/bin/python3 -m venv .venv
make install          # editable installs of all four packages + dev tools
make init-memory
make check            # pytest + ruff + mypy
```

## Where to look

* `GDD.md` — the design document. Constants in it are authoritative.
* `ROADMAP.md` — milestones; M1-M4 are complete.
* `memory-bank/progress.md` — what each milestone changed and why.
* `.clinerules` — the tier boundaries and the TDD workflow.
* `apps/daykeeper-world/PROTOCOL.md` — the M4 JSON wire contract for the M5 client.

Milestone 1 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m1
```

Milestone 3 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m3
```

Milestone 4 evidence:

```bash
.venv/bin/python -m daykeeper_world.cli.demo_m4
```

The live hub (health/status only in M4; the browser UI lands in M5):

```bash
make run-server
# curl http://127.0.0.1:8000/health
```

## Warning: two packages are called `glyphlang`

This monorepo's Tier 0 is a fresh, stdlib-only `glyphlang`. The sibling project
`../cybernetic_harness` also ships a package named `glyphlang` (the older,
pydantic-based kernel). Keep the virtualenvs separate and never activate this
`.venv` while working in that repository — the import name would resolve to
whichever one is installed in the active environment.

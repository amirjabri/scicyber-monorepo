VENV := .venv/bin
PYTHON := $(VENV)/python
PYTEST := $(VENV)/pytest
RUFF := $(VENV)/ruff
MYPY := $(VENV)/mypy
UVICORN := $(VENV)/uvicorn

.PHONY: install install-stage check test lint typecheck balance run-server run-lan stage run-hearth init-memory

install:
	$(VENV)/pip install -e packages/glyphlang
	$(VENV)/pip install -e packages/scicyber
	$(VENV)/pip install -e packages/shamanic-engine
	$(VENV)/pip install -e "apps/daykeeper-world[dev]"

test:
	$(PYTEST) tests/unit tests/integration

lint:
	$(RUFF) check packages tests apps

typecheck:
	$(MYPY) packages apps

check: test lint typecheck

balance:
	$(PYTHON) apps/daykeeper-world/src/daykeeper_world/cli/mc_balance.py --config configs/balance_v1.yaml --seeds 100 --days 365

run-server:
	$(UVICORN) daykeeper_world.server:app --reload --host 127.0.0.1 --port 8000

run-lan:
	$(UVICORN) daykeeper_world.server:app --host 0.0.0.0 --port 8000

install-stage:
	$(VENV)/pip install -e packages/glyphlang
	$(VENV)/pip install -e packages/scicyber
	$(VENV)/pip install -e packages/shamanic-engine
	$(VENV)/pip install -e "apps/daykeeper-world[dev]"
	$(VENV)/pip install -e "apps/daykeeper-stage[audio]"

stage:
	$(VENV)/daykeeper-stage --url ws://127.0.0.1:8000/ws/room/night --fullscreen --spores 262144 --audio-device auto

run-hearth:
	@set -e; \
	$(UVICORN) daykeeper_world.server:app --host 0.0.0.0 --port 8000 & SERVER=$$!; \
	STAGE=; \
	cleanup() { [ -n "$$STAGE" ] && kill $$STAGE 2>/dev/null || true; kill $$SERVER 2>/dev/null || true; }; \
	trap cleanup INT TERM EXIT; \
	for i in $$(seq 1 50); do curl -sf http://127.0.0.1:8000/health >/dev/null 2>&1 && break; sleep 0.1; done; \
	(xdg-open "http://127.0.0.1:8000/?room=night&mode=stage" >/dev/null 2>&1 || gio open "http://127.0.0.1:8000/?room=night&mode=stage" >/dev/null 2>&1 || true) & \
	$(VENV)/daykeeper-stage --url ws://127.0.0.1:8000/ws/room/night --fullscreen --spores 262144 --audio-device auto & STAGE=$$!; \
	wait $$STAGE

init-memory:
	mkdir -p memory-bank
	@test -f memory-bank/progress.md || printf "# Progress Log\n\n- Repo scaffolded; unit tests passing.\n" > memory-bank/progress.md

.PHONY: help install test lint format clean \
        ingest_tiger ingest_acs ingest_places ingest_svi \
        ingest_sld ingest_food ingest_lodes ingest_nfhl \
        transform_acs build_crosswalk build_marts refresh_all

# ── defaults ──────────────────────────────────────────────────────────────────
PYTHON   ?= python
YEAR     ?= 2023

help:  ## Show this help
	@grep -E '^[a-zA-Z_-]+:.*?##' $(MAKEFILE_LIST) | \
	  awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# ── environment ───────────────────────────────────────────────────────────────
install:  ## Install package + dev deps (editable)
	$(PYTHON) -m pip install -e ".[dev]"

# ── quality ───────────────────────────────────────────────────────────────────
test:  ## Run pytest suite
	$(PYTHON) -m pytest

lint:  ## Run ruff linter
	$(PYTHON) -m ruff check src/ tests/

format:  ## Auto-format with ruff
	$(PYTHON) -m ruff format src/ tests/

# ── ingest commands ───────────────────────────────────────────────────────────
ingest_tiger:  ## Download TIGER/Line boundaries
	$(PYTHON) -m geo_data_hub.cli.main ingest tiger

ingest_acs:  ## Download ACS 5-year data
	$(PYTHON) -m geo_data_hub.cli.main ingest acs --year $(YEAR)

ingest_places:  ## Download CDC PLACES
	$(PYTHON) -m geo_data_hub.cli.main ingest places

ingest_svi:  ## Download CDC SVI
	$(PYTHON) -m geo_data_hub.cli.main ingest svi --year $(YEAR)

ingest_sld:  ## Download EPA Smart Location Database
	$(PYTHON) -m geo_data_hub.cli.main ingest sld

ingest_food:  ## Download USDA Food Access Atlas
	$(PYTHON) -m geo_data_hub.cli.main ingest food-access

ingest_lodes:  ## Download LEHD/LODES
	$(PYTHON) -m geo_data_hub.cli.main ingest lodes --year $(YEAR)

ingest_nfhl:  ## Download FEMA NFHL flood data
	$(PYTHON) -m geo_data_hub.cli.main ingest nfhl

# ── transform commands ────────────────────────────────────────────────────────
transform_acs:  ## Transform ACS raw → silver
	$(PYTHON) -m geo_data_hub.cli.main transform acs --year $(YEAR)

# ── build commands ────────────────────────────────────────────────────────────
build_crosswalk:  ## Build all crosswalk files
	$(PYTHON) -m geo_data_hub.cli.main build-crosswalk bg tract
	$(PYTHON) -m geo_data_hub.cli.main build-crosswalk tract county
	$(PYTHON) -m geo_data_hub.cli.main build-crosswalk zcta tract

build_marts:  ## Build all Gold marts
	$(PYTHON) -m geo_data_hub.cli.main build-mart demographics --year $(YEAR)
	$(PYTHON) -m geo_data_hub.cli.main build-mart built-env --year $(YEAR)
	$(PYTHON) -m geo_data_hub.cli.main build-mart health --year $(YEAR)
	$(PYTHON) -m geo_data_hub.cli.main build-mart food-access --year $(YEAR)
	$(PYTHON) -m geo_data_hub.cli.main build-mart flood --year $(YEAR)

refresh_all:  ## Full pipeline: ingest → transform → crosswalk → marts
	$(MAKE) ingest_tiger
	$(MAKE) ingest_acs
	$(MAKE) ingest_places
	$(MAKE) ingest_svi
	$(MAKE) ingest_sld
	$(MAKE) ingest_food
	$(MAKE) ingest_lodes
	$(MAKE) ingest_nfhl
	$(MAKE) transform_acs
	$(MAKE) build_crosswalk
	$(MAKE) build_marts

# ── housekeeping ──────────────────────────────────────────────────────────────
clean:  ## Remove Python cache files
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete 2>/dev/null || true
	find . -name ".ruff_cache" -exec rm -rf {} + 2>/dev/null || true

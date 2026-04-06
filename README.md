# geo-data-hub

Personal US city research / public health spatial data warehouse.

Local-first · DuckDB + Parquet/GeoParquet · Long-term maintainable

---

## Quick Start

```bash
# 1. Install (Python 3.11+)
make install

# 2. Verify
python -m geo_data_hub.cli.main --help
make test
make lint

# 3. Ingest data (Phase 2+)
make ingest_tiger
make ingest_acs YEAR=2023

# 4. Build marts (Phase 7+)
make build_marts YEAR=2023
```

---

## Directory Layout

```
.
├── catalog/               # YAML catalog: datasets, variables, geography specs
│   ├── datasets.yml
│   ├── variables.yml
│   └── geography.yml
├── data/
│   ├── raw/               # Original downloads — append-only, never overwrite
│   │   ├── census/
│   │   ├── cdc/
│   │   ├── epa/
│   │   ├── usda/
│   │   ├── lehd/
│   │   └── fema/
│   ├── silver/            # Standardized Parquet / GeoParquet
│   │   ├── boundaries/    # GeoParquet boundary files
│   │   ├── tabular/       # Indicator tables (no geometry)
│   │   ├── spatial/       # Spatial join outputs
│   │   └── crosswalk/     # Geography crosswalk files
│   └── gold/
│       ├── marts/         # Theme-specific wide tables for analysis
│       └── feature_panels/
├── notebooks/             # Jupyter analysis examples
├── src/geo_data_hub/      # Python package
│   ├── config.py          # Project root & path config
│   ├── paths.py           # Path builder functions
│   ├── logging_utils.py   # Structured logging
│   ├── ingest/            # Data download modules
│   ├── transform/         # Raw → Silver transformations
│   ├── loaders/           # File & catalog loaders
│   ├── marts/             # Gold mart builders
│   ├── utils/             # Shared helpers
│   └── cli/               # Click CLI entry point
└── tests/
```

---

## CLI Reference

```bash
# List available commands
python -m geo_data_hub.cli.main --help

# Ingest
python -m geo_data_hub.cli.main ingest tiger
python -m geo_data_hub.cli.main ingest acs --year 2023

# Transform
python -m geo_data_hub.cli.main transform acs --year 2023

# Crosswalk
python -m geo_data_hub.cli.main build-crosswalk bg tract

# Gold marts
python -m geo_data_hub.cli.main build-mart demographics --year 2023
```

---

## Environment Variables

| Variable | Default | Purpose |
|----------|---------|---------|
| `DATA_ROOT` | `./data` | Override data directory location |
| `LOG_LEVEL` | `INFO` | Logging verbosity (`DEBUG`, `INFO`, `WARNING`) |

---

## Data Layers

| Layer | Format | Rule |
|-------|--------|------|
| Raw | Original (CSV, Shapefile, XLSX) | Append-only, never overwrite |
| Silver | Parquet / GeoParquet | Standardized, snake_case columns |
| Gold | Parquet | Theme-specific wide tables |

Every record in Silver and Gold carries: `geoid`, `geog_type`, `year`, `release`, `boundary_vintage`.

---

## GEOID Standards

| Geography | Length | Example |
|-----------|--------|---------|
| county | 5 | `06037` (LA County) |
| tract | 11 | `06037137000` |
| block_group | 12 | `060371370001` |
| zcta | 5 | `90210` |

---

## Makefile Commands

```bash
make install        # Install package + dev deps
make test           # Run pytest
make lint           # Ruff linter
make format         # Auto-format
make ingest_tiger   # Download TIGER/Line boundaries
make ingest_acs     # Download ACS 5-year (YEAR=2023)
make build_crosswalk
make build_marts
make refresh_all    # Full pipeline
```

---

## Development Phases

| Phase | Status | Description |
|-------|--------|-------------|
| 1 | ✅ Done | Project scaffold |
| 2 | Pending | Geography base resources (TIGER/Line) |
| 3 | Pending | Ingest framework |
| 4 | Pending | Transform framework |
| 5 | Pending | 8 datasets: ACS, PLACES, SVI, SLD, Food, LODES, NFHL |
| 6 | Pending | Crosswalk construction |
| 7 | Pending | Gold mart tables |
| 8 | Pending | Notebook examples |

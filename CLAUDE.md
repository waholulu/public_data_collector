# geo-data-hub — Claude Code Rules

## Project Purpose
Personal US city research / public health spatial data warehouse.
Local-first, single-user, long-term maintainable.

## Stack
Python 3.11+ · DuckDB · Pandas/GeoPandas · PyArrow · PyYAML · Click · pytest · ruff

## Strict Rules

### Directory & naming
- NEVER change the directory structure defined in `plan.md` and `README.md`
- NEVER rename catalog fields (dataset_id, source_name, raw_path, silver_path, is_additive, etc.)
- NEVER rename existing mart files or geography keys
- All column names: `snake_case`

### Data layers
- Raw layer: APPEND-ONLY. Never overwrite existing files.
- Silver: Parquet (tabular) or GeoParquet (spatial). Always include: `geoid`, `geog_type`, `year`, `release`, `boundary_vintage`, `dataset_id`
- Gold: wide tables in `data/gold/marts/`. Name pattern: `mart_{geog}_{theme}_{year}.parquet`
- Geometry stored separately from indicators — never embed geometry in indicator tables

### GEOID standards
| geog_type    | length |
|--------------|--------|
| county       | 5      |
| tract        | 11     |
| block_group  | 12     |
| zcta         | 5      |
Always zero-pad. Use `standardize_geoid()` from `src/geo_data_hub/transform/standardize_geoid.py`.

### Paths
- NEVER hardcode absolute paths
- Use `paths.py` functions: `raw_path()`, `silver_path()`, `gold_path()`, `catalog_path()`
- `DATA_ROOT` env var overrides default `./data`

### Catalog
- All dataset metadata lives in `catalog/datasets.yml`
- All variable metadata lives in `catalog/variables.yml`
- All geography specs live in `catalog/geography.yml`
- Use `catalog_loader.py` to load — do NOT read YAML inline in business logic

### Code style
- Simple, readable, testable — no over-abstraction
- No dependencies beyond what's in `pyproject.toml` without asking
- Each function does ONE thing
- All exceptions must have readable messages
- Run `make lint` before finishing any code change

### Testing
- `make test` must pass at every phase
- New functions need at least one test
- Use fixtures from `tests/conftest.py`

## Path Helper Quick Reference
```python
from geo_data_hub.paths import raw_path, silver_path, gold_path, catalog_path

raw_path("census", "acs5", "2023")          # data/raw/census/acs5/2023/
silver_path("tabular", "acs5_2023.parquet") # data/silver/tabular/acs5_2023.parquet
gold_path("mart_tract_demographics", 2023)  # data/gold/marts/mart_tract_demographics_2023.parquet
catalog_path("datasets.yml")                # catalog/datasets.yml
```

## CLI Pattern
```bash
python -m geo_data_hub.cli.main ingest tiger
python -m geo_data_hub.cli.main transform acs --year 2023
python -m geo_data_hub.cli.main build-crosswalk bg tract
python -m geo_data_hub.cli.main build-mart demographics --year 2023
```

## Phase Checklist (before marking a phase done)
1. `make test` passes
2. `make lint` passes
3. README phase table updated
4. No hardcoded paths
5. New catalog entries added to appropriate YAML
6. Commit message is descriptive

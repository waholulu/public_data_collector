# Skill: ingest-dataset

## Purpose
Add or update a data ingest script for a named dataset.

## Usage
```
/ingest-dataset <dataset_id>
```
Example: `/ingest-dataset cdc_places_2024`

## What this skill does
Given a `dataset_id` from `catalog/datasets.yml`, this skill will:
1. Read the existing catalog entry for the dataset
2. Locate or create `src/geo_data_hub/ingest/{source_name}.py`
3. Implement the download function using the `ingest_method` from the catalog
4. Use `utils/io.py:download_file()` for HTTP downloads (append-only)
5. Save raw files to `raw_path(source, dataset, release)`
6. Write or update the corresponding test in `tests/`

## Rules
- NEVER overwrite an existing raw file — check `check_raw_exists()` first
- Always use `raw_path()` from `paths.py` — no hardcoded paths
- Log progress using `get_logger(__name__)`
- Raise clear `RuntimeError` or `ValueError` on failure
- Run `make lint` before finishing

## Template pattern
```python
def ingest_{dataset_name}(year: int = YYYY) -> None:
    dest = raw_path("{source}", "{dataset}", str(year))
    if check_raw_exists("{source}", "{dataset}", str(year)):
        logger.info("Raw data already exists, skipping: %s", dest)
        return
    ensure_dir(dest)
    download_file(URL_TEMPLATE.format(year=year), dest / "filename.csv")
```

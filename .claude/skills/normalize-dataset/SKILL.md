# Skill: normalize-dataset

## Purpose
Write or update the raw → silver transformation for a named dataset.

## Usage
```
/normalize-dataset <dataset_id>
```
Example: `/normalize-dataset acs5_2023`

## What this skill does
Given a `dataset_id`, this skill will:
1. Read the catalog entry from `catalog/datasets.yml`
2. Read the variable list from `catalog/variables.yml` for this dataset
3. Load raw data from `raw_path(source, dataset, release)`
4. Standardize column names using `normalize_columns.py:normalize_column_names()`
5. Standardize GEOIDs using `standardize_geoid.py:validate_geoid_series()`
6. Add metadata columns using `normalize_columns.py:add_metadata_columns()`
7. Write output to `silver_path(layer, filename)` as Parquet or GeoParquet
8. Validate output using `utils/validation.py:assert_silver_valid()`

## Required output columns (Silver)
Every Silver table must contain:
```
geoid | geog_type | dataset_id | year | release | boundary_vintage | [data columns...]
```

## Rules
- Column names must be snake_case
- Use `validate_geoid_series()` on the GEOID column before writing
- Never embed geometry in tabular tables
- Set correct Parquet compression: `snappy` for tabular, `zstd` for spatial
- Write tests to `tests/test_transform_{dataset_id}.py`

## Template pattern
```python
def transform_{dataset_name}(year: int = YYYY) -> Path:
    # 1. Load raw
    raw_dir = raw_path("{source}", "{dataset}", str(year))
    df = pd.read_csv(raw_dir / "data.csv", dtype=str)
    # 2. Normalize
    df = normalize_column_names(df)
    df = df.rename(columns={"{source_col}": "geoid"})
    df["geoid"] = validate_geoid_series(df["geoid"], "{geog_type}")
    # 3. Cast types
    df["{numeric_col}"] = pd.to_numeric(df["{numeric_col}"], errors="coerce")
    # 4. Add metadata
    df = add_metadata_columns(df, dataset_id="{dataset_id}", ...)
    # 5. Validate & write
    assert_silver_valid(df, "{geog_type}")
    out = silver_path("{layer}", "{dataset_id}.parquet")
    df.to_parquet(out, index=False)
    return out
```

# Skill: refresh-mart

## Purpose
Rebuild a Gold mart table for a given year, updating the output Parquet file.

## Usage
```
/refresh-mart <mart_name> --year <year>
```
Example: `/refresh-mart demographics --year 2023`

## Available marts
| mart_name    | output file                              | primary source silver tables             |
|--------------|------------------------------------------|------------------------------------------|
| demographics | mart_tract_demographics_{year}.parquet   | acs5_{year}.parquet, cdc_svi_{year}.parquet |
| built-env    | mart_bg_built_env_{year}.parquet         | epa_sld_v3.parquet, lehd_lodes_{year}.parquet |
| health       | mart_tract_health_{year}.parquet         | cdc_places_{year}.parquet               |
| food-access  | mart_tract_food_access_{year}.parquet    | usda_food_access_{year}.parquet         |
| flood        | mart_tract_flood_exposure_{year}.parquet | fema_nfhl_{year}.parquet (spatial join) |

## Rules
- Always read Silver sources; never read from Gold as a source
- Join on `geoid` — ensure both sides have standardized GEOIDs before joining
- Select only columns defined in `catalog/variables.yml` for the mart's theme
- Output must include: `geoid`, `geog_type`, `year`, `boundary_vintage`
- Write to `gold_path("{mart_name}", year)` — overwrites existing Gold file
- Print row count and column list to stdout after writing
- Update `tests/test_marts.py` — remove skip markers and add real assertions

## Implementation steps
1. Load Silver source tables via `load_silver_table()`
2. Get variable list from `get_variables_for_dataset(dataset_id)` → select columns
3. Standardize GEOID columns on all tables
4. Join tables on `geoid`; keep only rows with non-null GEOIDs
5. Add `year` and `boundary_vintage` if not present
6. Validate with `assert_silver_valid()` (reuses the Silver validator for Gold too)
7. Write: `df.to_parquet(gold_path("{mart_name}", year), index=False)`
8. Log: row count, column list, output path

## Column naming convention
- Use `standard_variable_name` from `variables.yml` as the column name
- Not `source_variable_name`

# Skill: build-crosswalk

## Purpose
Build a geography crosswalk Parquet file between two geographic levels.

## Usage
```
/build-crosswalk <from_geog> <to_geog>
```
Example: `/build-crosswalk zcta tract`

## Supported crosswalks
| from_geog   | to_geog | method                          |
|-------------|---------|----------------------------------|
| block_group | tract   | Parent GEOID extraction (exact)  |
| tract       | county  | Parent GEOID extraction (exact)  |
| zcta        | tract   | Spatial area-weighted overlay    |

## Output schema (Silver)
```
silver/crosswalk/{from_geog}_to_{to_geog}.parquet

Columns:
  from_geog_type       : str   — e.g. "zcta"
  from_geoid           : str   — zero-padded source GEOID
  to_geog_type         : str   — e.g. "tract"
  to_geoid             : str   — zero-padded target GEOID
  weight_area          : float — fraction of from_geog area in to_geog
  weight_population    : float — fraction of from_geog population in to_geog (may be null)
  source_boundary_vintage : int
  target_boundary_vintage : int
```

## Rules
- `weight_area` values for each `from_geoid` must sum to ~1.0 (±0.01 tolerance for edge effects)
- Use `EPSG:5070` (Albers Equal Area) for area calculations — never geographic CRS
- For nested geographies (bg→tract, tract→county), use parent GEOID slice — no spatial join needed
- For non-nested (zcta→tract), use `geopandas.overlay()` with `how="intersection"`
- Write tests to `tests/test_crosswalk.py` (remove the skip markers)

## Implementation steps (for non-nested crosswalk)
1. Load source boundary: `load_silver_geo("boundaries", "{from_geog}_2020.parquet")`
2. Load target boundary: `load_silver_geo("boundaries", "{to_geog}_2020.parquet")`
3. Reproject both to `EPSG:5070` for area calculation
4. Compute intersection: `overlay(source, target, how="intersection")`
5. Calculate area of each intersection polygon
6. Compute `weight_area = intersection_area / source_area` per source unit
7. Validate: check weight sums ≈ 1.0 per `from_geoid`
8. Write to `silver_path("crosswalk", "{from_geog}_to_{to_geog}.parquet")`

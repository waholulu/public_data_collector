"""Path builder functions for all data layers.

All functions return Path objects. No hardcoded absolute paths anywhere else
in the codebase — use these helpers exclusively.

Layers
------
raw/     : original downloads, append-only
silver/  : standardized Parquet / GeoParquet
gold/    : theme-specific wide tables (marts)
catalog/ : YAML catalog files
"""

from pathlib import Path

from geo_data_hub.config import CATALOG_DIR, DATA_ROOT

# ── Raw layer ──────────────────────────────────────────────────────────────────

def raw_path(source: str, dataset: str, release: str) -> Path:
    """Return the raw directory for a given source / dataset / release.

    Example
    -------
    raw_path("census", "acs5", "2023")
    → data/raw/census/acs5/2023/
    """
    return DATA_ROOT / "raw" / source / dataset / release


# ── Silver layer ───────────────────────────────────────────────────────────────

def silver_path(layer: str, filename: str | None = None) -> Path:
    """Return the silver directory (or a specific file within it).

    Parameters
    ----------
    layer    : one of "boundaries", "tabular", "spatial", "crosswalk"
    filename : optional file name (e.g. "acs5_2023.parquet")

    Example
    -------
    silver_path("tabular")                      → data/silver/tabular/
    silver_path("tabular", "acs5_2023.parquet") → data/silver/tabular/acs5_2023.parquet
    """
    base = DATA_ROOT / "silver" / layer
    return base / filename if filename else base


# ── Gold layer ─────────────────────────────────────────────────────────────────

def gold_path(mart_name: str, year: int | str | None = None) -> Path:
    """Return the path to a Gold mart Parquet file.

    Parameters
    ----------
    mart_name : e.g. "mart_tract_demographics"
    year      : optional year suffix, e.g. 2023

    Example
    -------
    gold_path("mart_tract_demographics", 2023)
    → data/gold/marts/mart_tract_demographics_2023.parquet
    """
    suffix = f"_{year}" if year is not None else ""
    return DATA_ROOT / "gold" / "marts" / f"{mart_name}{suffix}.parquet"


def feature_panel_path(name: str) -> Path:
    """Return the path to a feature panel file.

    Example
    -------
    feature_panel_path("panel_tract_2018_2023")
    → data/gold/feature_panels/panel_tract_2018_2023.parquet
    """
    return DATA_ROOT / "gold" / "feature_panels" / name


# ── Catalog layer ──────────────────────────────────────────────────────────────

def catalog_path(filename: str) -> Path:
    """Return the path to a catalog YAML file.

    Example
    -------
    catalog_path("datasets.yml") → catalog/datasets.yml
    """
    return CATALOG_DIR / filename

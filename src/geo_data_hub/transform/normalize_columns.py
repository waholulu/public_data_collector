"""Column normalization utilities for raw → silver transformation.

Ensures all Silver-layer DataFrames have:
- snake_case column names
- Required metadata columns: geoid, geog_type, year, release, boundary_vintage, dataset_id
"""

import re

import pandas as pd


def to_snake_case(name: str) -> str:
    """Convert a column name to snake_case.

    Examples
    --------
    >>> to_snake_case("TotalPopulation")
    'total_population'
    >>> to_snake_case("MedianHHI")
    'median_hhi'
    >>> to_snake_case("B01003_001E")
    'b01003_001e'
    """
    # Insert underscore between lowercase→uppercase transitions
    s = re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", name)
    # Insert underscore between letter and digit groups when appropriate
    s = re.sub(r"([A-Z]+)([A-Z][a-z])", r"\1_\2", s)
    return s.lower()


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """Rename all columns to snake_case. Returns a new DataFrame."""
    return df.rename(columns={col: to_snake_case(col) for col in df.columns})


def add_metadata_columns(
    df: pd.DataFrame,
    *,
    dataset_id: str,
    geog_type: str,
    year: int,
    release: str,
    boundary_vintage: int,
) -> pd.DataFrame:
    """Add required metadata columns to a Silver-layer DataFrame.

    Inserts columns at the front of the DataFrame. Existing columns with these
    names are overwritten.

    Parameters
    ----------
    df               : Input DataFrame (must have a 'geoid' column already).
    dataset_id       : Matches catalog/datasets.yml dataset_id field.
    geog_type        : One of "county", "tract", "block_group", "zcta".
    year             : Data year (e.g. 2023).
    release          : Release label (e.g. "2019-2023" or "2024").
    boundary_vintage : Year of the boundary file used (e.g. 2020).

    Returns
    -------
    pd.DataFrame : DataFrame with metadata columns prepended.
    """
    if "geoid" not in df.columns:
        raise ValueError(
            "DataFrame must have a 'geoid' column before adding metadata. "
            "Run standardize_geoid() first."
        )

    meta = {
        "dataset_id": dataset_id,
        "geog_type": geog_type,
        "year": year,
        "release": release,
        "boundary_vintage": boundary_vintage,
    }

    for col, val in meta.items():
        df = df.assign(**{col: val})

    # Reorder so metadata columns come first
    meta_cols = ["geoid", "geog_type", "dataset_id", "year", "release", "boundary_vintage"]
    other_cols = [c for c in df.columns if c not in meta_cols]
    return df[meta_cols + other_cols]

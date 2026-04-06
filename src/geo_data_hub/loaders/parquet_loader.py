"""Parquet and GeoParquet loaders for Silver and Gold layer files."""

from typing import TYPE_CHECKING

from geo_data_hub.logging_utils import get_logger

logger = get_logger(__name__)

if TYPE_CHECKING:
    import geopandas as gpd
    import pandas as pd


def load_silver_table(layer: str, filename: str) -> "pd.DataFrame":
    """Load a Silver tabular Parquet file into a pandas DataFrame.

    Parameters
    ----------
    layer    : Silver sublayer ("tabular", "crosswalk", etc.)
    filename : Parquet filename (e.g. "acs5_2023.parquet")

    Returns
    -------
    pd.DataFrame
    """
    import pandas as pd

    from geo_data_hub.paths import silver_path

    path = silver_path(layer, filename)
    if not path.exists():
        raise FileNotFoundError(
            f"Silver file not found: {path}. "
            "Run the appropriate transform step first."
        )
    logger.debug("Loading %s", path)
    return pd.read_parquet(path)


def load_silver_geo(layer: str, filename: str) -> "gpd.GeoDataFrame":
    """Load a Silver GeoParquet file into a GeoDataFrame.

    Parameters
    ----------
    layer    : Silver sublayer ("boundaries", "spatial", etc.)
    filename : GeoParquet filename (e.g. "tract_2020.parquet")

    Returns
    -------
    gpd.GeoDataFrame
    """
    import geopandas as gpd

    from geo_data_hub.paths import silver_path

    path = silver_path(layer, filename)
    if not path.exists():
        raise FileNotFoundError(
            f"Silver GeoParquet not found: {path}. "
            "Run the appropriate boundary build step first."
        )
    logger.debug("Loading GeoParquet %s", path)
    return gpd.read_parquet(path)


def load_gold_mart(mart_name: str, year: int | str | None = None) -> "pd.DataFrame":
    """Load a Gold mart Parquet file into a pandas DataFrame.

    Parameters
    ----------
    mart_name : Mart base name (e.g. "mart_tract_demographics")
    year      : Optional year suffix.

    Returns
    -------
    pd.DataFrame
    """
    import pandas as pd

    from geo_data_hub.paths import gold_path

    path = gold_path(mart_name, year)
    if not path.exists():
        raise FileNotFoundError(
            f"Gold mart not found: {path}. "
            "Run `make build_marts` first."
        )
    logger.debug("Loading mart %s", path)
    return pd.read_parquet(path)

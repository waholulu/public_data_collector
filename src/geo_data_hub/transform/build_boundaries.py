"""Build Silver boundary GeoParquet files from raw TIGER/Line shapefiles.

Phase 2 will implement the actual conversion logic.
"""

from pathlib import Path

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import silver_path

logger = get_logger(__name__)

# Target CRS for all boundary files
TARGET_CRS = "EPSG:4269"


def build_tract_boundaries(vintage: int = 2020) -> Path:
    """Convert raw TIGER/Line tract shapefiles → silver/boundaries/tract_{vintage}.parquet.

    Parameters
    ----------
    vintage : Boundary year (default 2020).

    Returns
    -------
    Path : Output GeoParquet file path.
    """
    # TODO (Phase 2): implement
    # - Read raw shapefiles from raw_path("census", "tiger_line/tract", str(vintage))
    # - Concatenate all state files into a single GeoDataFrame
    # - Standardize GEOID column (validate_geoid_series)
    # - Set CRS to TARGET_CRS
    # - Add columns: geog_type="tract", boundary_vintage=vintage
    # - Write to silver_path("boundaries", f"tract_{vintage}.parquet")
    out = silver_path("boundaries", f"tract_{vintage}.parquet")
    logger.info("build_tract_boundaries not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 2")


def build_bg_boundaries(vintage: int = 2020) -> Path:
    """Convert raw TIGER/Line block group shapefiles → silver/boundaries/bg_{vintage}.parquet."""
    out = silver_path("boundaries", f"bg_{vintage}.parquet")
    logger.info("build_bg_boundaries not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 2")


def build_county_boundaries(vintage: int = 2020) -> Path:
    """Convert raw TIGER/Line county shapefiles → silver/boundaries/county_{vintage}.parquet."""
    out = silver_path("boundaries", f"county_{vintage}.parquet")
    logger.info("build_county_boundaries not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 2")


def build_zcta_boundaries(vintage: int = 2020) -> Path:
    """Convert raw TIGER/Line ZCTA shapefiles → silver/boundaries/zcta_{vintage}.parquet."""
    out = silver_path("boundaries", f"zcta_{vintage}.parquet")
    logger.info("build_zcta_boundaries not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 2")

"""Build geography crosswalk files using spatial intersection.

Phase 6 will implement the actual crosswalk construction.
"""

from pathlib import Path

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import silver_path

logger = get_logger(__name__)


def build_bg_to_tract(vintage: int = 2020) -> Path:
    """Build block_group → tract crosswalk using parent GEOID lookup.

    Block groups nest perfectly within tracts, so this is a direct parent
    GEOID extraction — no area-weighted intersection needed.
    Weight columns (weight_area, weight_population) will be 1.0 for all rows.

    Output: silver/crosswalk/bg_to_tract.parquet
    """
    out = silver_path("crosswalk", "bg_to_tract.parquet")
    logger.info("build_bg_to_tract not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 6")


def build_tract_to_county(vintage: int = 2020) -> Path:
    """Build tract → county crosswalk using parent GEOID lookup.

    Tracts nest within counties. Direct parent extraction, weight = 1.0.

    Output: silver/crosswalk/tract_to_county.parquet
    """
    out = silver_path("crosswalk", "tract_to_county.parquet")
    logger.info("build_tract_to_county not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 6")


def build_zcta_to_tract(vintage: int = 2020) -> Path:
    """Build ZCTA → tract crosswalk using area-weighted spatial intersection.

    ZCTAs do not nest within tracts; this requires a spatial overlay to compute
    fractional area weights.

    Output: silver/crosswalk/zcta_to_tract.parquet
    """
    out = silver_path("crosswalk", "zcta_to_tract.parquet")
    logger.info("build_zcta_to_tract not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 6")

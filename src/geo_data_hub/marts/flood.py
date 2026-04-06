"""Gold mart: tract-level flood exposure.

Output: data/gold/marts/mart_tract_flood_exposure_{year}.parquet

Source silver tables:
- silver/spatial/fema_nfhl_{year}.parquet  (flood zone polygons)
- silver/boundaries/tract_2020.parquet     (for spatial join / area calculation)
"""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import gold_path

logger = get_logger(__name__)


def build_flood_mart(year: int) -> None:
    """Build the tract-level flood exposure mart.

    Computes fraction of tract area in each FEMA flood zone
    (AE/AO = 100-year, X500 = 500-year, X = minimal, etc.).

    Parameters
    ----------
    year : Target year (e.g. 2024 for NFHL 2024).
    """
    # TODO (Phase 7): implement
    # 1. Load FEMA NFHL silver spatial layer
    # 2. Load tract boundaries
    # 3. Spatial overlay → compute area fractions per flood zone
    # 4. Pivot to tract-level wide table
    # 5. Write to gold_path("mart_tract_flood_exposure", year)
    out = gold_path("mart_tract_flood_exposure", year)
    logger.info("build_flood_mart not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 7")

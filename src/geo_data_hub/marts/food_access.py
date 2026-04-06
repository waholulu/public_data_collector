"""Gold mart: tract-level food access indicators.

Output: data/gold/marts/mart_tract_food_access_{year}.parquet

Source silver tables:
- silver/tabular/usda_food_access_{year}.parquet  (LILA flags, distance to stores)
"""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import gold_path

logger = get_logger(__name__)


def build_food_access_mart(year: int) -> None:
    """Build the tract-level food access mart.

    Parameters
    ----------
    year : Target year (e.g. 2019 for USDA Food Atlas 2019).
    """
    # TODO (Phase 7): implement
    out = gold_path("mart_tract_food_access", year)
    logger.info("build_food_access_mart not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 7")

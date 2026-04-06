"""Gold mart: tract-level health indicators.

Output: data/gold/marts/mart_tract_health_{year}.parquet

Source silver tables:
- silver/tabular/cdc_places_{year}.parquet  (chronic disease prevalence)
"""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import gold_path

logger = get_logger(__name__)


def build_health_mart(year: int) -> None:
    """Build the tract-level health mart.

    Parameters
    ----------
    year : Target year (e.g. 2024 for PLACES 2024 release).
    """
    # TODO (Phase 7): implement
    out = gold_path("mart_tract_health", year)
    logger.info("build_health_mart not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 7")

"""Gold mart: tract-level demographics.

Output: data/gold/marts/mart_tract_demographics_{year}.parquet

Source silver tables:
- silver/tabular/acs5_{year}.parquet     (population, income, poverty, housing tenure)
- silver/tabular/cdc_svi_{year}.parquet  (social vulnerability index)
"""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import gold_path

logger = get_logger(__name__)


def build_demographics_mart(year: int) -> None:
    """Build the tract-level demographics mart for the given year.

    Parameters
    ----------
    year : Target year (e.g. 2023).
    """
    # TODO (Phase 7): implement
    # 1. Load silver/tabular/acs5_{year}.parquet
    # 2. Load silver/tabular/cdc_svi_{year}.parquet (if available)
    # 3. Join on geoid
    # 4. Select and rename columns per variables.yml
    # 5. Write to gold_path("mart_tract_demographics", year)
    out = gold_path("mart_tract_demographics", year)
    logger.info("build_demographics_mart not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 7")

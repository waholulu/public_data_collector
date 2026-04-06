"""Gold mart: block-group-level built environment.

Output: data/gold/marts/mart_bg_built_env_{year}.parquet

Source silver tables:
- silver/tabular/epa_sld_v3.parquet   (walkability, transit access, land use)
- silver/tabular/lehd_lodes_{year}.parquet (employment density, job types)
"""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import gold_path

logger = get_logger(__name__)


def build_built_env_mart(year: int) -> None:
    """Build the block-group-level built environment mart.

    Parameters
    ----------
    year : Target year (e.g. 2021 for SLD v3 / LODES 2021).
    """
    # TODO (Phase 7): implement
    out = gold_path("mart_bg_built_env", year)
    logger.info("build_built_env_mart not yet implemented. Target: %s", out)
    raise NotImplementedError("Implement in Phase 7")

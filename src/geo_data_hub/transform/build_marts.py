"""Orchestration layer for building Gold mart tables from Silver inputs.

Phase 7 will implement the actual mart construction logic.
Individual mart builders live in src/geo_data_hub/marts/.
"""

from geo_data_hub.logging_utils import get_logger

logger = get_logger(__name__)


def build_all_marts(year: int) -> None:
    """Build all Gold mart tables for the given year.

    Calls each mart builder in sequence. Requires all Silver inputs to be present.

    Parameters
    ----------
    year : Target year for all marts.
    """
    # TODO (Phase 7): call individual mart builders
    # from geo_data_hub.marts.demographics import build_demographics_mart
    # from geo_data_hub.marts.health import build_health_mart
    # ...
    logger.info("build_all_marts not yet implemented for year=%s", year)
    raise NotImplementedError("Implement in Phase 7")

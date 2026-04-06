"""Census Bureau data ingest: TIGER/Line boundaries and ACS 5-year estimates.

Phase 2 will implement the actual download logic.
"""


from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_tiger_boundaries(vintage: int = 2020) -> None:
    """Download TIGER/Line boundary shapefiles for all standard geographies.

    Downloads tract, block_group, county, and ZCTA shapefiles for all US states.
    Files are saved to data/raw/census/tiger_line/{geog_type}/{vintage}/.

    Parameters
    ----------
    vintage : Boundary year (default 2020 for 2020 decennial boundaries)
    """
    # TODO (Phase 2): implement TIGER/Line download
    # - Iterate over state FIPS codes
    # - Download tl_{vintage}_{state_fips}_{geog_type}.zip from Census FTP
    # - Verify file integrity (checksum if available)
    # - Extract to raw_path("census", f"tiger_line/{geog_type}", str(vintage))
    dest = raw_path("census", "tiger_line/tract", str(vintage))
    logger.info("Tiger ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("Tiger boundary download — implement in Phase 2")


def ingest_acs5(year: int = 2023, geography: str = "tract") -> None:
    """Download ACS 5-year estimates from the Census API.

    Retrieves variables defined in catalog/variables.yml for dataset_id=acs5_{year}.
    Output saved as JSON to data/raw/census/acs5/{year}/.

    Parameters
    ----------
    year      : End year of the 5-year period (e.g., 2023 → 2019-2023 estimates)
    geography : Geographic level to query ("tract", "block_group", "county")
    """
    # TODO (Phase 3): implement Census API download
    # - Load variable list from catalog/variables.yml filtered by dataset_id=acs5_{year}
    # - Paginate through states to retrieve all tracts
    # - Handle rate limiting and retries
    # - Save raw JSON response to raw_path("census", "acs5", str(year))
    dest = raw_path("census", "acs5", str(year))
    logger.info("ACS5 ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("ACS 5-year download — implement in Phase 3")

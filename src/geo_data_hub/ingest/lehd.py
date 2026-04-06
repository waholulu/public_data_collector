"""LEHD data ingest: LODES Origin-Destination Employment Statistics."""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_lodes(year: int = 2021, states: list[str] | None = None) -> None:
    """Download LEHD LODES Workplace Area Characteristics (WAC) files.

    Downloads WAC CSV.GZ files per state for the specified year.
    Saved to data/raw/lehd/lodes/{year}/.

    Parameters
    ----------
    year   : LODES year (e.g. 2021)
    states : List of state abbreviations (e.g. ["CA", "TX"]). None = all states.
    """
    # TODO (Phase 5): implement LEHD LODES download
    # URL template: https://lehd.ces.census.gov/data/lodes/LODES8/{state}/wac/{state}_wac_S000_JT00_{year}.csv.gz
    # - Iterate over state list (default: all 50 states + DC)
    # - Download WAC files (and optionally RAC files)
    # - Save to raw_path("lehd", "lodes", str(year)) / {state}/
    dest = raw_path("lehd", "lodes", str(year))
    logger.info("LEHD LODES ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("LEHD LODES download — implement in Phase 5")

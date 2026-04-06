"""CDC data ingest: PLACES health data and SVI social vulnerability index."""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_places(release: str = "2024") -> None:
    """Download CDC PLACES tract-level health estimates.

    Downloads the CSV file for the specified release year from the CDC website.
    Saved to data/raw/cdc/places/{release}/.

    Parameters
    ----------
    release : Release year string (e.g. "2024")
    """
    # TODO (Phase 5): implement CDC PLACES download
    # URL: https://data.cdc.gov/api/views/{view_id}/rows.csv?accessType=DOWNLOAD
    # - Verify release year is in catalog/datasets.yml
    # - Download CSV (large file ~500MB, use streaming)
    # - Save with original filename to raw_path("cdc", "places", release)
    dest = raw_path("cdc", "places", release)
    logger.info("CDC PLACES ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("CDC PLACES download — implement in Phase 5")


def ingest_svi(year: int = 2022) -> None:
    """Download CDC/ATSDR Social Vulnerability Index CSV.

    Downloads national CSV file for the specified year.
    Saved to data/raw/cdc/svi/{year}/.

    Parameters
    ----------
    year : SVI release year (2018, 2020, 2022)
    """
    # TODO (Phase 5): implement CDC SVI download
    # URL: https://www.atsdr.cdc.gov/placeandhealth/svi/data_documentation_download.html
    dest = raw_path("cdc", "svi", str(year))
    logger.info("CDC SVI ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("CDC SVI download — implement in Phase 5")

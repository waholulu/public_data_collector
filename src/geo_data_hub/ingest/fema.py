"""FEMA data ingest: National Flood Hazard Layer (NFHL)."""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_nfhl(release: str = "2024") -> None:
    """Download FEMA National Flood Hazard Layer national GDB.

    Downloads the national NFHL file geodatabase.
    Saved to data/raw/fema/nfhl/{release}/.

    Parameters
    ----------
    release : Approximate release year label (e.g. "2024")
    """
    # TODO (Phase 5): implement FEMA NFHL download
    # URL: https://msc.fema.gov/portal/downloadProduct?productTypeID=NFHL
    # Note: NFHL is very large (~10GB). Consider downloading by state or county.
    # FEMA API: https://hazards.fema.gov/nfhl/rest/services/public/NFHL/MapServer
    dest = raw_path("fema", "nfhl", release)
    logger.info("FEMA NFHL ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("FEMA NFHL download — implement in Phase 5")

"""EPA data ingest: Smart Location Database."""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_sld(version: str = "v3") -> None:
    """Download EPA Smart Location Database file geodatabase.

    Downloads the national GDB file for the specified version.
    Saved to data/raw/epa/sld/{version}/.

    Parameters
    ----------
    version : SLD version string (e.g. "v3")
    """
    # TODO (Phase 5): implement EPA SLD download
    # URL: https://edg.epa.gov/EPADataCommons/public/OA/SLD/SmartLocationDatabaseV3.zip
    # - Download ZIP (~800MB)
    # - Extract GDB to raw_path("epa", "sld", version)
    dest = raw_path("epa", "sld", version)
    logger.info("EPA SLD ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("EPA Smart Location Database download — implement in Phase 5")

"""Raw file loaders for various source formats."""

from pathlib import Path

from geo_data_hub.logging_utils import get_logger

logger = get_logger(__name__)


def list_raw_files(source: str, dataset: str, release: str, pattern: str = "*") -> list[Path]:
    """List files in a raw layer directory matching a glob pattern.

    Parameters
    ----------
    source  : Source agency ("census", "cdc", etc.)
    dataset : Dataset name ("acs5", "places", etc.)
    release : Release year or version string
    pattern : Glob pattern (default "*" = all files)

    Returns
    -------
    list[Path] : Sorted list of matching file paths.
    """
    from geo_data_hub.paths import raw_path

    d = raw_path(source, dataset, release)
    if not d.exists():
        logger.warning("Raw directory does not exist: %s", d)
        return []
    return sorted(d.glob(pattern))


def check_raw_exists(source: str, dataset: str, release: str) -> bool:
    """Return True if the raw directory exists and contains at least one file."""
    files = list_raw_files(source, dataset, release)
    return len(files) > 0

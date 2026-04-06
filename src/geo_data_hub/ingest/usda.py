"""USDA data ingest: Food Access Research Atlas."""

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.paths import raw_path

logger = get_logger(__name__)


def ingest_food_access(year: int = 2019) -> None:
    """Download USDA Food Access Research Atlas Excel file.

    Downloads the national XLSX file for the specified year.
    Saved to data/raw/usda/food_access/{year}/.

    Parameters
    ----------
    year : Atlas release year (2015, 2019)
    """
    # TODO (Phase 5): implement USDA Food Access download
    # URL: https://www.ers.usda.gov/webdocs/DataFiles/80591/FoodAccessResearchAtlasData{year}.xlsx
    dest = raw_path("usda", "food_access", str(year))
    logger.info("USDA Food Access ingest not yet implemented. Target dir: %s", dest)
    raise NotImplementedError("USDA Food Access download — implement in Phase 5")

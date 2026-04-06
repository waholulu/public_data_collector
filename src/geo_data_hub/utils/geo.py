"""Geospatial utility helpers."""

from __future__ import annotations

from typing import TYPE_CHECKING

from geo_data_hub.logging_utils import get_logger

if TYPE_CHECKING:
    import geopandas as gpd
    import pandas as pd

logger = get_logger(__name__)

TARGET_CRS = "EPSG:4269"  # NAD83 geographic (standard for Census data)
PROJECTED_CRS = "EPSG:5070"  # Albers Equal Area — use for area calculations


def reproject_to_target(gdf: "gpd.GeoDataFrame", crs: str = TARGET_CRS) -> "gpd.GeoDataFrame":
    """Reproject a GeoDataFrame to the target CRS if needed.

    Parameters
    ----------
    gdf : Input GeoDataFrame.
    crs : Target CRS string (default EPSG:4269).

    Returns
    -------
    gpd.GeoDataFrame : Reprojected GeoDataFrame (or input if already correct CRS).
    """

    if gdf.crs is None:
        logger.warning("GeoDataFrame has no CRS. Setting to %s without reprojecting.", crs)
        return gdf.set_crs(crs)
    if gdf.crs.to_string() != crs:
        logger.info("Reprojecting from %s to %s", gdf.crs.to_string(), crs)
        return gdf.to_crs(crs)
    return gdf


def compute_area_km2(gdf: "gpd.GeoDataFrame") -> "pd.Series":
    """Compute polygon area in square kilometers using an equal-area projection.

    Parameters
    ----------
    gdf : GeoDataFrame in any CRS.

    Returns
    -------
    pd.Series : Area values in km².
    """

    projected = gdf.to_crs(PROJECTED_CRS)
    return projected.geometry.area / 1e6  # m² → km²

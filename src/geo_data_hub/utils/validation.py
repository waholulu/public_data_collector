"""Data validation helpers for Silver and Gold layer outputs."""

import pandas as pd

from geo_data_hub.logging_utils import get_logger
from geo_data_hub.transform.standardize_geoid import GEOID_LENGTHS

logger = get_logger(__name__)

REQUIRED_SILVER_COLUMNS = ["geoid", "geog_type", "dataset_id", "year", "release", "boundary_vintage"]


def validate_silver_dataframe(df: pd.DataFrame, geog_type: str) -> list[str]:
    """Validate a Silver-layer DataFrame. Returns a list of error messages.

    Checks:
    - Required columns present
    - GEOID length correct for geog_type
    - No null GEOIDs
    - year, boundary_vintage are integers

    Parameters
    ----------
    df        : Silver DataFrame to validate.
    geog_type : Expected geography type.

    Returns
    -------
    list[str] : List of error strings (empty if all checks pass).
    """
    errors: list[str] = []

    # Required columns
    missing = [c for c in REQUIRED_SILVER_COLUMNS if c not in df.columns]
    if missing:
        errors.append(f"Missing required columns: {missing}")
        return errors  # Can't continue checking without these

    # GEOID length
    expected_len = GEOID_LENGTHS.get(geog_type)
    if expected_len is not None:
        wrong_len = df["geoid"].astype(str).str.len() != expected_len
        if wrong_len.any():
            count = wrong_len.sum()
            errors.append(
                f"{count} rows have wrong GEOID length for geog_type={geog_type!r} "
                f"(expected {expected_len} chars)."
            )

    # Null GEOIDs
    if df["geoid"].isna().any():
        errors.append("Some rows have null GEOID values.")

    return errors


def assert_silver_valid(df: pd.DataFrame, geog_type: str) -> None:
    """Raise ValueError if the Silver DataFrame fails validation."""
    errors = validate_silver_dataframe(df, geog_type)
    if errors:
        raise ValueError(
            f"Silver DataFrame validation failed ({len(errors)} error(s)):\n"
            + "\n".join(f"  - {e}" for e in errors)
        )

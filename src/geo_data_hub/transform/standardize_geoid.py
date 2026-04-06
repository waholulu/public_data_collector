"""GEOID standardization utilities.

All geographic identifiers in this project must conform to fixed-length FIPS codes.
Use these functions whenever reading raw data to ensure consistent joins.

GEOID lengths
-------------
county       :  5  (state 2 + county 3)
tract        : 11  (state 2 + county 3 + tract 6)
block_group  : 12  (state 2 + county 3 + tract 6 + block group 1)
zcta         :  5  (5-digit ZIP code tabulation area)
"""

import pandas as pd

GEOID_LENGTHS: dict[str, int] = {
    "county": 5,
    "tract": 11,
    "block_group": 12,
    "zcta": 5,
}

VALID_GEOG_TYPES = set(GEOID_LENGTHS.keys())


def standardize_geoid(geoid: str | int, geog_type: str) -> str:
    """Zero-pad and validate a single GEOID string.

    Parameters
    ----------
    geoid     : Raw GEOID value (string or integer).
    geog_type : Geography type key — one of "county", "tract", "block_group", "zcta".

    Returns
    -------
    str : Zero-padded GEOID of the correct length.

    Raises
    ------
    KeyError    : If geog_type is not recognized.
    ValueError  : If the resulting GEOID is longer than expected (cannot be padded).

    Examples
    --------
    >>> standardize_geoid("6037", "county")
    '06037'
    >>> standardize_geoid(6037137000, "tract")
    '06037137000'
    >>> standardize_geoid("060371370001", "block_group")
    '060371370001'
    """
    if geog_type not in GEOID_LENGTHS:
        raise KeyError(
            f"Unknown geog_type {geog_type!r}. Valid types: {sorted(VALID_GEOG_TYPES)}"
        )

    expected = GEOID_LENGTHS[geog_type]
    g = str(geoid).strip().zfill(expected)

    if len(g) > expected:
        raise ValueError(
            f"GEOID {geoid!r} has {len(g)} characters after stripping, "
            f"expected at most {expected} for geog_type={geog_type!r}."
        )

    return g


def validate_geoid_series(series: pd.Series, geog_type: str) -> pd.Series:
    """Zero-pad a pandas Series of GEOIDs to the correct length.

    Parameters
    ----------
    series    : Series of raw GEOID values (string or integer).
    geog_type : Geography type key.

    Returns
    -------
    pd.Series : String Series with zero-padded GEOIDs.

    Raises
    ------
    ValueError : If any resulting GEOID exceeds the expected length.

    Examples
    --------
    >>> import pandas as pd
    >>> validate_geoid_series(pd.Series(["6037", "1001", "36061"]), "county")
    0    06037
    1    01001
    2    36061
    dtype: object
    """
    expected = GEOID_LENGTHS[geog_type]
    result = series.astype(str).str.strip().str.zfill(expected)

    too_long = result.str.len() > expected
    if too_long.any():
        bad = series[too_long].head(5).tolist()
        raise ValueError(
            f"Some GEOIDs exceed the expected length of {expected} "
            f"for geog_type={geog_type!r}. First offenders: {bad}"
        )

    return result


def extract_parent_geoid(geoid: str, geog_type: str) -> str:
    """Extract the parent GEOID from a child GEOID using defined slice rules.

    Parameters
    ----------
    geoid     : Standardized child GEOID string.
    geog_type : Geography type of the *child* (e.g. "tract" → parent is "county").

    Returns
    -------
    str : Parent GEOID.

    Raises
    ------
    KeyError : If geog_type has no defined parent.

    Examples
    --------
    >>> extract_parent_geoid("06037137000", "tract")
    '06037'
    >>> extract_parent_geoid("060371370001", "block_group")
    '06037137000'
    """
    parent_slices: dict[str, tuple[int, int]] = {
        "tract": (0, 5),         # county
        "block_group": (0, 11),  # tract
    }
    if geog_type not in parent_slices:
        raise KeyError(
            f"No parent GEOID rule defined for geog_type={geog_type!r}. "
            f"Defined for: {sorted(parent_slices.keys())}"
        )
    start, end = parent_slices[geog_type]
    return geoid[start:end]

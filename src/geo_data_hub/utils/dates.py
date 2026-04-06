"""Date and year utility helpers."""

import re
from datetime import date


def current_year() -> int:
    """Return the current calendar year."""
    return date.today().year


def parse_year(value: str | int) -> int:
    """Parse a year value from a string or integer.

    Accepts: 2023, "2023", "2019-2023" (returns end year), "v3" (raises).

    Parameters
    ----------
    value : Year string or integer.

    Returns
    -------
    int : Parsed year.

    Raises
    ------
    ValueError : If no 4-digit year can be extracted.

    Examples
    --------
    >>> parse_year(2023)
    2023
    >>> parse_year("2019-2023")
    2023
    >>> parse_year("2023_data")
    2023
    """
    if isinstance(value, int):
        return value
    matches = re.findall(r"\d{4}", str(value))
    if not matches:
        raise ValueError(f"Cannot extract a 4-digit year from {value!r}.")
    return int(matches[-1])  # Return last 4-digit match (end year for ranges)


def acs_release_label(end_year: int) -> str:
    """Return the ACS 5-year release label string.

    Example
    -------
    >>> acs_release_label(2023)
    '2019-2023'
    """
    return f"{end_year - 4}-{end_year}"

"""YAML catalog loader with field validation.

Loads datasets.yml, variables.yml, and geography.yml from the catalog/ directory.
Raises clear errors if required fields are missing.

Usage
-----
from geo_data_hub.loaders.catalog_loader import load_datasets, get_dataset

datasets = load_datasets()
acs = get_dataset("acs5_2023")
"""

from pathlib import Path
from typing import Any

import yaml

from geo_data_hub.paths import catalog_path

# Required fields per catalog type — validated on load
REQUIRED_DATASET_FIELDS = [
    "dataset_id",
    "source_name",
    "raw_path",
    "silver_path",
    "primary_geography",
    "year",
    "boundary_vintage",
]

REQUIRED_VARIABLE_FIELDS = [
    "dataset_id",
    "source_variable_name",
    "standard_variable_name",
    "is_additive",
    "recommended_weight_type",
]

REQUIRED_GEOGRAPHY_FIELDS = [
    "geog_type",
    "geoid_len",
    "crs",
    "description",
]


def _load_yaml(path: Path) -> dict:
    """Load a YAML file and return its parsed content."""
    if not path.exists():
        raise FileNotFoundError(f"Catalog file not found: {path}")
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def _validate_entries(entries: list[dict], required_fields: list[str], source_file: str) -> None:
    """Raise ValueError if any entry is missing a required field."""
    for i, entry in enumerate(entries):
        missing = [f for f in required_fields if f not in entry]
        if missing:
            entry_id = entry.get("dataset_id") or entry.get("geog_type") or f"index {i}"
            raise ValueError(
                f"Catalog entry {entry_id!r} in {source_file} is missing "
                f"required fields: {missing}"
            )


def load_datasets() -> list[dict[str, Any]]:
    """Load and validate catalog/datasets.yml.

    Returns
    -------
    list[dict] : All dataset entries.

    Raises
    ------
    FileNotFoundError : If datasets.yml does not exist.
    ValueError        : If any entry is missing required fields.
    """
    path = catalog_path("datasets.yml")
    data = _load_yaml(path)
    entries = data.get("datasets", [])
    _validate_entries(entries, REQUIRED_DATASET_FIELDS, "datasets.yml")
    return entries


def load_variables() -> list[dict[str, Any]]:
    """Load and validate catalog/variables.yml.

    Returns
    -------
    list[dict] : All variable entries.
    """
    path = catalog_path("variables.yml")
    data = _load_yaml(path)
    entries = data.get("variables", [])
    _validate_entries(entries, REQUIRED_VARIABLE_FIELDS, "variables.yml")
    return entries


def load_geography() -> list[dict[str, Any]]:
    """Load and validate catalog/geography.yml.

    Returns
    -------
    list[dict] : All geography entries.
    """
    path = catalog_path("geography.yml")
    data = _load_yaml(path)
    entries = data.get("geographies", [])
    _validate_entries(entries, REQUIRED_GEOGRAPHY_FIELDS, "geography.yml")
    return entries


def get_dataset(dataset_id: str) -> dict[str, Any]:
    """Look up a single dataset by its dataset_id.

    Parameters
    ----------
    dataset_id : The unique dataset identifier (e.g. "acs5_2023").

    Returns
    -------
    dict : The matching catalog entry.

    Raises
    ------
    KeyError : If no dataset with the given ID exists.
    """
    datasets = load_datasets()
    for ds in datasets:
        if ds["dataset_id"] == dataset_id:
            return ds
    available = [ds["dataset_id"] for ds in datasets]
    raise KeyError(
        f"Dataset {dataset_id!r} not found in catalog. "
        f"Available dataset_ids: {available}"
    )


def get_variables_for_dataset(dataset_id: str) -> list[dict[str, Any]]:
    """Return all variable entries for a given dataset_id.

    Parameters
    ----------
    dataset_id : The dataset identifier.

    Returns
    -------
    list[dict] : Variable entries matching the dataset_id.
    """
    variables = load_variables()
    return [v for v in variables if v["dataset_id"] == dataset_id]


def get_geography(geog_type: str) -> dict[str, Any]:
    """Look up a geography definition by geog_type.

    Parameters
    ----------
    geog_type : One of "county", "tract", "block_group", "zcta".

    Returns
    -------
    dict : The matching geography entry.

    Raises
    ------
    KeyError : If the geog_type is not in the catalog.
    """
    geographies = load_geography()
    for geo in geographies:
        if geo["geog_type"] == geog_type:
            return geo
    available = [g["geog_type"] for g in geographies]
    raise KeyError(
        f"Geography {geog_type!r} not found in catalog. "
        f"Available geog_types: {available}"
    )

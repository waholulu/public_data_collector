"""Shared pytest fixtures for geo-data-hub tests."""

from pathlib import Path

import pytest


@pytest.fixture(scope="session")
def project_root() -> Path:
    """Return the project root directory (repo root)."""
    from geo_data_hub.config import PROJECT_ROOT
    return PROJECT_ROOT


@pytest.fixture(scope="session")
def catalog_dir(project_root: Path) -> Path:
    """Return the catalog/ directory path."""
    return project_root / "catalog"


@pytest.fixture(scope="session")
def data_root(project_root: Path) -> Path:
    """Return the data/ directory path."""
    from geo_data_hub.config import DATA_ROOT
    return DATA_ROOT

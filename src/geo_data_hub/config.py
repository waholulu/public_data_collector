"""Project-wide configuration.

Resolves paths from the package location so there are no hardcoded absolute paths.
Override DATA_ROOT via environment variable if data lives elsewhere.
"""

import os
from pathlib import Path

# Project root = repo root (3 levels up from this file: config.py → geo_data_hub/ → src/ → root)
PROJECT_ROOT: Path = Path(__file__).resolve().parent.parent.parent

# Data root can be overridden via environment variable
_env_data_root = os.environ.get("DATA_ROOT")
DATA_ROOT: Path = Path(_env_data_root) if _env_data_root else PROJECT_ROOT / "data"

# Catalog directory
CATALOG_DIR: Path = PROJECT_ROOT / "catalog"


def get_config() -> dict:
    """Return the current configuration as a plain dict."""
    return {
        "project_root": PROJECT_ROOT,
        "data_root": DATA_ROOT,
        "catalog_dir": CATALOG_DIR,
        "log_level": os.environ.get("LOG_LEVEL", "INFO"),
    }

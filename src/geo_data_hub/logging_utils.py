"""Centralized logging setup.

Usage
-----
from geo_data_hub.logging_utils import get_logger
logger = get_logger(__name__)
logger.info("Starting ingest for %s", dataset_id)
"""

import logging
import os
import sys


def get_logger(name: str) -> logging.Logger:
    """Return a logger configured for this project.

    Log level is controlled by the LOG_LEVEL environment variable (default: INFO).
    Output goes to stderr so it doesn't interfere with piped stdout.
    """
    logger = logging.getLogger(name)

    if not logger.handlers:
        level_name = os.environ.get("LOG_LEVEL", "INFO").upper()
        level = getattr(logging, level_name, logging.INFO)

        handler = logging.StreamHandler(sys.stderr)
        handler.setLevel(level)

        fmt = logging.Formatter(
            fmt="%(asctime)s [%(levelname)s] %(name)s — %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        )
        handler.setFormatter(fmt)

        logger.addHandler(handler)
        logger.setLevel(level)
        logger.propagate = False

    return logger

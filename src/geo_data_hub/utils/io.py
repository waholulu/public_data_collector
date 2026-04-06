"""File I/O helpers: safe writes, atomic renames, download utilities."""

import hashlib
import shutil
from pathlib import Path

import requests
from tqdm import tqdm

from geo_data_hub.logging_utils import get_logger

logger = get_logger(__name__)


def ensure_dir(path: Path) -> Path:
    """Create a directory (and parents) if it doesn't exist. Returns the path."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def download_file(url: str, dest: Path, *, chunk_size: int = 1024 * 1024) -> Path:
    """Download a file from a URL with a progress bar.

    Skips the download if the destination file already exists (append-only rule).

    Parameters
    ----------
    url        : Source URL.
    dest       : Destination file path.
    chunk_size : Streaming chunk size in bytes (default 1 MB).

    Returns
    -------
    Path : The destination file path.
    """
    if dest.exists():
        logger.info("File already exists, skipping download: %s", dest)
        return dest

    ensure_dir(dest.parent)
    tmp = dest.with_suffix(dest.suffix + ".tmp")

    logger.info("Downloading %s → %s", url, dest)
    try:
        with requests.get(url, stream=True, timeout=300) as r:
            r.raise_for_status()
            total = int(r.headers.get("content-length", 0)) or None
            with open(tmp, "wb") as f, tqdm(
                total=total, unit="B", unit_scale=True, desc=dest.name
            ) as bar:
                for chunk in r.iter_content(chunk_size=chunk_size):
                    f.write(chunk)
                    bar.update(len(chunk))
        # Atomic rename only after successful download
        shutil.move(str(tmp), str(dest))
    except Exception:
        if tmp.exists():
            tmp.unlink()
        raise

    logger.info("Downloaded %s (%.1f MB)", dest.name, dest.stat().st_size / 1e6)
    return dest


def md5_file(path: Path) -> str:
    """Compute the MD5 hex digest of a file."""
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

from pathlib import Path
from typing import Any


def file_exists(path: Path) -> bool:
    """Return ``True`` if *path* is a regular file with non-zero size."""
    try:
        return path.is_file() and path.stat().st_size > 0
    except OSError:
        return False


def is_non_empty(value: Any) -> bool:
    """Return ``True`` when *value* is neither ``None`` nor an empty container.

    * ``None``                  → ``False``
    * ``[]``, ``{}``, ``''``    → ``False``
    * Everything else           → ``True``
    """
    if value is None:
        return False
    if isinstance(value, (list, dict, str)):
        return len(value) > 0
    return True


def safe_index(lst: list, idx: int, default: Any = None) -> Any:
    """Return ``lst[idx]`` or *default* when the index is out of range."""
    try:
        return lst[idx]
    except IndexError:
        return default

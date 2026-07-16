import json
from pathlib import Path
from typing import Any, Optional


def safe_get(data: dict, *keys: str, default: Any = None) -> Any:
    """Traverse a nested dict safely, returning *default* on any miss.

    Example::

        value = safe_get(blob, 'pipeline', 'stats', 'rows_loaded', default=0)
    """
    cur = data
    for k in keys:
        if not isinstance(cur, dict):
            return default
        cur = cur.get(k, default)
    return cur


def load_json_safe(path: Path) -> Any:
    """Load a JSON file and return its parsed content.

    Returns ``None`` (rather than raising) when the file is missing,
    unreadable, or contains invalid JSON.
    """
    try:
        with open(path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return None


def clamp(value: float, lo: float, hi: float) -> float:
    """Clamp *value* to the inclusive range [*lo*, *hi*]."""
    return max(lo, min(hi, value))


def latest_by_timestamp(records: list, key: str = 'timestamp') -> Optional[dict]:
    """Return the record with the lexicographically greatest *key* value.

    Falls back to the last element when the key is absent or comparison
    fails.  Returns ``None`` for an empty list.
    """
    if not records:
        return None
    try:
        return max(records, key=lambda x: x.get(key, ''))
    except Exception:
        return records[-1]

import json
from typing import List, Dict, Any
from dashboard.config import CONFIG


def load_audit() -> List[Dict[str, Any]]:
    """Load audit history. Returns empty list on failure."""
    file_path = CONFIG.paths.audit / "profiling_history.json"
    try:
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
    except Exception:
        pass
    return []

import json
from typing import Dict, Any
from dashboard.config import CONFIG


def load_metadata() -> Dict[str, Any]:
    """Load all metadata files into a dictionary. Returns empty dict on failure."""
    metadata = {}
    try:
        if CONFIG.paths.metadata.exists():
            for file_path in CONFIG.paths.metadata.glob("*.json"):
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        metadata[file_path.stem] = json.load(f)
                except Exception:
                    continue
    except Exception:
        pass
    return metadata

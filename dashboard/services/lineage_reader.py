import json
from typing import Dict, Any
from dashboard.config import CONFIG


def load_lineage() -> Dict[str, Any]:
    """Load all lineage files. Returns empty dict on failure."""
    lineage_data = {}
    try:
        if CONFIG.paths.lineage.exists():
            for file_path in CONFIG.paths.lineage.glob("*.json"):
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        lineage_data[file_path.stem] = json.load(f)
                except Exception:
                    continue
    except Exception:
        pass
    return lineage_data

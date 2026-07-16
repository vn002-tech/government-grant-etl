import json
from typing import Dict, Any, List
from dashboard.config import CONFIG


def load_benchmark() -> List[Dict[str, Any]]:
    """Load execution run metrics. Returns empty list on failure."""
    file_path = CONFIG.paths.benchmark / "run_metrics.json"
    try:
        if file_path.exists():
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
    except Exception:
        pass
    return {}

"""
Generates dataset profiles and calculates the Config-driven Data Quality Score.
"""

import json
from datetime import datetime

import pandas as pd
import yaml

from src.config.settings import settings
from src.core.logger import get_logger
from src.core.schemas import ProfilingResult

logger = get_logger(__name__)


class DataProfiler:
    def __init__(self):
        self.config_path = settings.PROJECT_ROOT / "config.yaml"
        self.weights = self._load_weights()
        self.audit_dir = settings.AUDIT_DIR
        self.audit_dir.mkdir(parents=True, exist_ok=True)

    def _load_weights(self) -> dict:
        """Loads data quality weights from config.yaml"""
        if self.config_path.exists():
            with open(self.config_path, "r", encoding="utf-8") as f:
                config = yaml.safe_load(f)
                return config.get("quality", {}).get(
                    "weights",
                    {
                        "completeness": 30,
                        "consistency": 20,
                        "validity": 20,
                        "duplicate": 15,
                        "null": 15,
                    },
                )
        return {
            "completeness": 30,
            "consistency": 20,
            "validity": 20,
            "duplicate": 15,
            "null": 15,
        }

    def profile(self, df: pd.DataFrame, dataset_name: str) -> ProfilingResult:
        """Profiles the dataframe and calculates a Config-driven Quality Score."""
        logger.info(f"Profiling dataset: {dataset_name}")

        total_rows = len(df)
        if total_rows == 0:
            return ProfilingResult(dataset_name, 0, 0, 0, 0.0)

        total_cells = df.size
        missing_cells = df.isnull().sum().sum()
        duplicate_rows = df.duplicated().sum()

        # Calculate individual metric scores (0-100)
        completeness_score = (
            ((total_cells - missing_cells) / total_cells) * 100
            if total_cells > 0
            else 0
        )
        uniqueness_score = (
            ((total_rows - duplicate_rows) / total_rows) * 100 if total_rows > 0 else 0
        )

        # Weighted calculation from config
        w_comp = self.weights.get("completeness", 30) / 100.0
        w_dup = self.weights.get("duplicate", 15) / 100.0
        w_null = self.weights.get("null", 15) / 100.0

        # Proxy metrics since consistency/validity are assessed later.
        # This gives a baseline score that could be updated by validation engine.
        quality_score = (
            (completeness_score * w_comp)
            + (uniqueness_score * w_dup)
            + (completeness_score * w_null)
        )
        # Assuming consistency and validity start at 100% until proven otherwise
        quality_score += 100 * (self.weights.get("consistency", 20) / 100.0)
        quality_score += 100 * (self.weights.get("validity", 20) / 100.0)

        quality_score = round(min(quality_score, 100.0), 2)

        result = ProfilingResult(
            dataset_name=dataset_name,
            total_rows=int(total_rows),
            missing_cells=int(missing_cells),
            duplicate_rows=int(duplicate_rows),
            quality_score=float(quality_score),
        )

        logger.info(
            f"Profiling complete. Config-driven Quality Score: {quality_score}%"
        )
        self._log_audit_json(result)

        return result

    def _log_audit_json(self, result: ProfilingResult):
        """Logs the profiling result to a JSON audit file for the dashboard."""
        audit_file = self.audit_dir / "profiling_history.json"

        data = []
        if audit_file.exists():
            with open(audit_file, "r", encoding="utf-8") as f:
                try:
                    data = json.load(f)
                except json.JSONDecodeError:
                    pass

        data.append(
            {
                "timestamp": datetime.now().isoformat(),
                "dataset_name": result.dataset_name,
                "total_rows": result.total_rows,
                "missing_cells": result.missing_cells,
                "duplicate_rows": result.duplicate_rows,
                "quality_score": result.quality_score,
            }
        )

        with open(audit_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

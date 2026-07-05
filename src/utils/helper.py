"""
Helper utilities including JSON-based performance benchmarking.
"""
import time
import psutil
import json
import os
from datetime import datetime
from functools import wraps
from pathlib import Path
from src.core.logger import get_logger
from src.config.settings import settings

logger = get_logger(__name__)

def benchmark(stage_name: str = None):
    """
    Decorator to benchmark execution time, CPU, and memory usage.
    Outputs metrics to JSON files for Dashboard consumption.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            bench_dir = settings.PROJECT_ROOT / 'benchmark'
            bench_dir.mkdir(parents=True, exist_ok=True)
            
            process = psutil.Process()
            # Reset CPU times for accurate measurement
            process.cpu_percent()
            
            mem_before = process.memory_info().rss / (1024 * 1024) # MB
            start_time = time.time()
            
            result = func(*args, **kwargs)
            
            end_time = time.time()
            cpu_usage = process.cpu_percent()
            mem_after = process.memory_info().rss / (1024 * 1024) # MB
            
            execution_time = end_time - start_time
            peak_memory = mem_after # Simplified
            
            name = stage_name or func.__name__
            
            rows_sec = 0
            if hasattr(result, 'shape') and len(result.shape) == 2:
                rows = result.shape[0]
                if execution_time > 0:
                    rows_sec = round(rows / execution_time, 2)
                    
            metric = {
                "stage": name,
                "timestamp": datetime.now().isoformat(),
                "execution_time_sec": round(execution_time, 4),
                "cpu_percent": cpu_usage,
                "peak_memory_mb": round(peak_memory, 2),
                "rows_per_sec": rows_sec
            }
            
            # Append to centralized benchmark JSON
            bench_file = bench_dir / f"{name}_metrics.json"
            data = []
            if bench_file.exists():
                with open(bench_file, 'r', encoding='utf-8') as f:
                    try:
                        data = json.load(f)
                    except Exception:
                        pass
            
            data.append(metric)
            with open(bench_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=4)
                
            logger.info(f"[{name}] Time: {execution_time:.4f}s | CPU: {cpu_usage}% | Peak Mem: {peak_memory:.2f}MB")
            
            return result
        return wrapper
    return decorator

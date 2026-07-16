from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class ThemeConfig:
    primary: str = "#2563EB"
    success: str = "#16A34A"
    warning: str = "#F59E0B"
    danger: str = "#DC2626"
    info: str = "#0EA5E9"
    background: str = "#0F172A"
    surface: str = "#1E293B"
    surface2: str = "#243347"
    border: str = "#334155"
    text: str = "#F1F5F9"
    muted: str = "#94A3B8"


@dataclass
class PathsConfig:
    root: Path = field(default_factory=lambda: Path(__file__).resolve().parent.parent)

    @property
    def data_dashboard(self) -> Path:
        return self.root / "data" / "dashboard"

    @property
    def audit(self) -> Path:
        return self.root / "audit"

    @property
    def benchmark(self) -> Path:
        return self.root / "benchmark"

    @property
    def metadata(self) -> Path:
        return self.root / "metadata"

    @property
    def lineage(self) -> Path:
        return self.root / "lineage"


@dataclass
class DashboardConfig:
    theme: ThemeConfig = field(default_factory=ThemeConfig)
    paths: PathsConfig = field(default_factory=PathsConfig)


CONFIG = DashboardConfig()

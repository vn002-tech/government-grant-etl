from typing import Optional, Union


def fmt_number(value: Optional[Union[int, float]], decimals: int = 0) -> str:
    """Format a numeric value with thousands separators.

    Returns ``'-'`` for ``None`` or any non-numeric input.
    """
    if value is None:
        return "-"
    try:
        if decimals == 0:
            return f"{int(value):,}"
        return f"{float(value):,.{decimals}f}"
    except (TypeError, ValueError):
        return "-"


def fmt_duration(seconds: Optional[float]) -> str:
    """Format a duration given in seconds into a human-readable string.

    Examples: ``'<1 ms'``, ``'320 ms'``, ``'4.50 s'``, ``'2m 10s'``.
    Returns ``'-'`` for ``None`` or non-numeric input.
    """
    if seconds is None:
        return "-"
    try:
        s = float(seconds)
        if s < 0.001:
            return "<1 ms"
        if s < 1:
            return f"{s * 1000:.0f} ms"
        if s < 60:
            return f"{s:.2f} s"
        m = int(s // 60)
        return f"{m}m {s % 60:.0f}s"
    except (TypeError, ValueError):
        return "-"


def fmt_percentage(value: Optional[float], decimals: int = 1) -> str:
    """Format a float as a percentage string, e.g. ``'98.7%'``.

    Returns ``'-'`` for ``None`` or non-numeric input.
    """
    if value is None:
        return "-"
    try:
        return f"{float(value):.{decimals}f}%"
    except (TypeError, ValueError):
        return "-"


def fmt_memory(mb: Optional[float]) -> str:
    """Format a memory size given in megabytes.

    Automatically switches to GB when ≥ 1024 MB.
    Returns ``'-'`` for ``None`` or non-numeric input.
    """
    if mb is None:
        return "-"
    try:
        v = float(mb)
        if v >= 1024:
            return f"{v / 1024:.1f} GB"
        return f"{v:.0f} MB"
    except (TypeError, ValueError):
        return "-"


def fmt_rows(value: Optional[int]) -> str:
    """Format a row count with K / M suffix for large numbers.

    Returns ``'-'`` for ``None`` or non-numeric input.
    """
    if value is None:
        return "-"
    try:
        v = int(value)
        if v >= 1_000_000:
            return f"{v / 1_000_000:.1f}M"
        if v >= 1_000:
            return f"{v / 1_000:.1f}K"
        return str(v)
    except (TypeError, ValueError):
        return "-"


def fmt_currency(value: Optional[float], symbol: str = "Rp") -> str:
    """Format a Rupiah (or other) currency value.

    Uses Indonesian short-form suffixes:
    * ≥ 1 billion  → ``'Rp X.XX M'``  (miliar)
    * ≥ 1 million  → ``'Rp X.XX Jt'`` (juta)
    * Otherwise    → ``'Rp X,XXX'``

    Returns ``'-'`` for ``None`` or non-numeric input.
    """
    if value is None:
        return "-"
    try:
        v = float(value)
        if v >= 1_000_000_000:
            return f"{symbol} {v / 1_000_000_000:.2f} M"
        if v >= 1_000_000:
            return f"{symbol} {v / 1_000_000:.2f} Jt"
        return f"{symbol} {v:,.0f}"
    except (TypeError, ValueError):
        return "-"


def fmt_timestamp(ts: Optional[str]) -> str:
    """Parse an ISO-8601 timestamp and return ``'YYYY-MM-DD HH:MM:SS'``.

    Falls back to ``str(ts)`` when parsing fails.
    Returns ``'-'`` for falsy input.
    """
    if not ts:
        return "-"
    try:
        from datetime import datetime

        dt = datetime.fromisoformat(str(ts))
        return dt.strftime("%Y-%m-%d %H:%M:%S")
    except Exception:
        return str(ts)


def fmt_score_color(score: float) -> str:
    """Return a hex color for a quality/completeness score.

    * ≥ 95 → success green
    * ≥ 85 → warning amber
    * <  85 → danger red
    """
    if score >= 95:
        return "#16A34A"
    if score >= 85:
        return "#F59E0B"
    return "#DC2626"

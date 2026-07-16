from dashboard.config import CONFIG

T = CONFIG.theme

# ── Colour helpers ────────────────────────────────────────────────────────────

def score_to_color(score: float) -> str:
    """Map a 0-100 quality/completeness score to a semantic hex colour.

    * score ≥ 95  → success green
    * score ≥ 85  → warning amber
    * score <  85 → danger red
    """
    if score >= 95:
        return T.success
    if score >= 85:
        return T.warning
    return T.danger


def status_to_color(status: str) -> str:
    """Map a pipeline / connection status string to a semantic hex colour.

    Recognised status values (case-insensitive):

    * SUCCESS, PASS, CONNECTED   → success green
    * FAILED, FAIL, ERROR,
      DISCONNECTED                → danger red
    * WARNING, SKIPPED            → warning amber
    * anything else               → info blue
    """
    s = (status or '').upper()
    if s in ('SUCCESS', 'PASS', 'CONNECTED'):
        return T.success
    if s in ('FAILED', 'FAIL', 'ERROR', 'DISCONNECTED'):
        return T.danger
    if s in ('WARNING', 'SKIPPED'):
        return T.warning
    return T.info


def gradient(value: float, low: float = 0, high: float = 100) -> str:
    """Interpolate between danger red (low) and success green (high).

    *value* is clamped to [low, high] before interpolation.
    Returns an ``rgb(r,g,b)`` string.
    """
    ratio = max(0.0, min(1.0, (value - low) / (high - low) if high > low else 0.0))
    r = int(220 * (1 - ratio) + 22 * ratio)
    g = int(38  * (1 - ratio) + 163 * ratio)
    b = int(38  * (1 - ratio) + 74  * ratio)
    return f'rgb({r},{g},{b})'


# ── Categorical palette ───────────────────────────────────────────────────────

PALETTE: list[str] = [
    '#2563EB',  # primary blue
    '#0EA5E9',  # info cyan
    '#16A34A',  # success green
    '#F59E0B',  # warning amber
    '#DC2626',  # danger red
    '#7C3AED',  # violet
    '#DB2777',  # pink
    '#059669',  # teal
    '#D97706',  # orange
    '#4F46E5',  # indigo
]

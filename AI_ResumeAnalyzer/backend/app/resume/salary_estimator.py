from typing import Dict

BASE_BANDS_USD = {
    "Junior/Entry": (65000, 95000),
    "Mid-Level": (95000, 140000),
    "Senior": (140000, 195000),
    "Staff/Lead": (185000, 260000),
    "Principal/Leadership": (230000, 340000),
}


def estimate_salary_band(seniority_level: str, role_multiplier: float = 1.0) -> Dict[str, object]:
    """Return an indicative, non-binding USD compensation range heuristic."""
    low, high = BASE_BANDS_USD.get(seniority_level, BASE_BANDS_USD["Mid-Level"])
    mult = max(0.5, min(2.0, float(role_multiplier)))
    return {
        "seniority": seniority_level,
        "currency": "USD",
        "min": int(round(low * mult, -3)),
        "max": int(round(high * mult, -3)),
        "disclaimer": "Indicative heuristic only; varies by market and company.",
    }

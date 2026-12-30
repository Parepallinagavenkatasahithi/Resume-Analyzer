from typing import List, Dict, Tuple


def _to_months(ym: str) -> int:
    year, month = ym.split("-")
    return int(year) * 12 + int(month)


def detect_employment_gaps(ranges: List[Tuple[str, str]], min_gap_months: int = 3) -> List[Dict[str, object]]:
    """Detect gaps >= min_gap_months between sorted (YYYY-MM, YYYY-MM) employment intervals."""
    if len(ranges) < 2:
        return []
    parsed = sorted(((_to_months(s), _to_months(e), s, e) for s, e in ranges), key=lambda x: x[0])
    gaps: List[Dict[str, object]] = []
    max_end_m = parsed[0][1]
    max_end_s = parsed[0][3]
    for start_m, end_m, start_s, end_s in parsed[1:]:
        diff = start_m - max_end_m
        if diff >= min_gap_months:
            gaps.append({"from": max_end_s, "to": start_s, "months": diff})
        if end_m > max_end_m:
            max_end_m = end_m
            max_end_s = end_s
    return gaps

from datetime import date
import re
from typing import List, Tuple

_YEAR_RANGE_RE = re.compile(
    r"\b((?:19|20)\d{2})\s*(?:-|–|—|to)\s*((?:19|20)\d{2}|present|current|now)\b",
    re.IGNORECASE,
)
_EXPLICIT_YEARS_RE = re.compile(r"\b(\d{1,2})\+?\s*(?:years?|yrs?)\b", re.IGNORECASE)


def _merge_intervals(intervals: List[Tuple[int, int]]) -> List[Tuple[int, int]]:
    if not intervals:
        return []
    ordered = sorted(intervals)
    merged = [ordered[0]]
    for start, end in ordered[1:]:
        prev_start, prev_end = merged[-1]
        if start <= prev_end:
            merged[-1] = (prev_start, max(prev_end, end))
        else:
            merged.append((start, end))
    return merged


def extract_experience_ranges(
    text: str,
    current_year: int | None = None,
) -> List[Tuple[int, int]]:
    """Extract normalized (start_year, end_year) work intervals from resume text."""
    ref_year = current_year or date.today().year
    intervals: List[Tuple[int, int]] = []
    for start_raw, end_raw in _YEAR_RANGE_RE.findall(text):
        start_year = int(start_raw)
        end_year = ref_year if end_raw.lower() in {"present", "current", "now"} else int(end_raw)
        if 1970 <= start_year <= end_year <= ref_year + 1:
            intervals.append((start_year, end_year))
    return _merge_intervals(intervals)


def estimate_years_experience(
    text: str,
    current_year: int | None = None,
) -> int:
    """Estimate total years of experience from date ranges or explicit year mentions."""
    merged = extract_experience_ranges(text, current_year=current_year)
    if merged:
        return sum(max(1, end - start) for start, end in merged)

    explicit = [int(match) for match in _EXPLICIT_YEARS_RE.findall(text) if int(match) <= 50]
    return max(explicit) if explicit else 0

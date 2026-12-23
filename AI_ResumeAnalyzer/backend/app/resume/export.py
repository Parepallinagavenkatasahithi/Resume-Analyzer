import csv
import io
import json
from typing import Any, Dict, Iterable

_FORMULA_PREFIXES = ("=", "+", "-", "@", "\t", "\r")


def sanitize_csv_cell(value: Any) -> str:
    """Escape spreadsheet formula prefixes to prevent CSV formula injection."""
    text = "" if value is None else str(value)
    stripped = text.lstrip()
    if stripped.startswith(_FORMULA_PREFIXES) or text.startswith(_FORMULA_PREFIXES):
        return f"'{text}"
    return text


def export_history_to_csv(records: Iterable[Dict[str, Any]]) -> str:
    """Serialize resume analysis history records into a sanitized CSV string."""
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(["ID", "Title", "ATS Score", "Skills Count", "Created At"])

    for item in records:
        analysis = item.get("analysis_data")
        if isinstance(analysis, str):
            try:
                analysis = json.loads(analysis)
            except json.JSONDecodeError:
                analysis = {}
        skills_count = len((analysis or {}).get("skills_found", []))
        writer.writerow([
            item.get("id", ""),
            sanitize_csv_cell(item.get("title", "")),
            item.get("score", 0),
            skills_count,
            sanitize_csv_cell(item.get("created_at", "")),
        ])

    return output.getvalue()


def format_analysis_summary_markdown(record: Dict[str, Any]) -> str:
    """Format a single resume analysis record as a clean Markdown report."""
    title = record.get("title", "Resume")
    score = record.get("score", 0)
    analysis = record.get("analysis_data") or {}
    if isinstance(analysis, str):
        try:
            analysis = json.loads(analysis)
        except json.JSONDecodeError:
            analysis = {}

    skills = analysis.get("skills_found", [])
    skills_line = ", ".join(skills) if skills else "None detected"

    lines = [
        f"# Resume Analysis Report: {title}",
        "",
        f"- **ATS Score:** {score}/100",
        f"- **Detected Skills ({len(skills)}):** {skills_line}",
    ]
    top_jobs = analysis.get("top_jobs", [])
    if top_jobs:
        lines.extend(["", "## Top Job Matches"])
        for job in top_jobs:
            lines.append(
                f"- **{job.get('title', 'Role')}** ({job.get('company', 'Company')}): {job.get('match_score', 0)}%"
            )
    return "\n".join(lines) + "\n"

from app.resume.export import (
    export_history_to_csv,
    format_analysis_summary_markdown,
    sanitize_csv_cell,
)


def test_sanitize_csv_cell_prevents_formula_injection():
    assert sanitize_csv_cell("=CMD|'/C calc'!A0") == "'=CMD|'/C calc'!A0"
    assert sanitize_csv_cell("  +SUM(1,2)") == "'  +SUM(1,2)"
    assert sanitize_csv_cell("-1+1") == "'-1+1"
    assert sanitize_csv_cell("@SUM(A1)") == "'@SUM(A1)"
    assert sanitize_csv_cell("resume_2026.pdf") == "resume_2026.pdf"


def test_export_history_to_csv_and_markdown_report():
    records = [
        {
            "id": 1,
            "title": "=evil.pdf",
            "score": 84,
            "created_at": "2026-01-15T10:00:00Z",
            "analysis_data": {
                "skills_found": ["Python", "FastAPI"],
                "top_jobs": [{"title": "Backend Engineer", "company": "DataFlow", "match_score": 80}],
            },
        }
    ]
    csv_text = export_history_to_csv(records)
    assert "ID,Title,ATS Score,Skills Count,Created At" in csv_text
    assert "1,'=evil.pdf,84,2,2026-01-15T10:00:00Z" in csv_text

    md = format_analysis_summary_markdown(records[0])
    assert "# Resume Analysis Report: =evil.pdf" in md
    assert "**ATS Score:** 84/100" in md
    assert "Python, FastAPI" in md
    assert "**Backend Engineer** (DataFlow): 80%" in md

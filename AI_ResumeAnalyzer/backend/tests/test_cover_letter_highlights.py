from app.resume.cover_letter_highlights import extract_cover_letter_highlights


def test_cover_letter_highlights_ranks_skill_and_metric_lines():
    resume = (
        "- Assisted team with daily meetings.\n"
        "- Built Python FastAPI microservices on AWS reducing latency by 35%.\n"
        "- Maintained Python scripts for CSV exports."
    )
    top = extract_cover_letter_highlights(resume, ["Python", "FastAPI", "AWS"], max_items=2)
    assert "FastAPI" in top[0]
    assert len(top) == 2

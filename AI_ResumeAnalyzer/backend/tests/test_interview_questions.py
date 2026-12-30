from app.resume.interview_questions import generate_interview_questions


def test_generate_interview_questions():
    qs = generate_interview_questions(["Kubernetes", "Terraform"], ["Python"])
    assert len(qs) == 3
    assert qs[0]["type"] == "gap_assessment"
    assert qs[-1]["type"] == "deep_dive"

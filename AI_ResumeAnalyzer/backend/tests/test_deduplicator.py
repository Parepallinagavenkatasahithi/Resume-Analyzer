from app.resume.deduplicator import compute_resume_fingerprint, find_duplicate_resume_ids


def test_compute_resume_fingerprint_normalizes_whitespace_and_case():
    fp1 = compute_resume_fingerprint("  Python   FastAPI\nSQL ")
    fp2 = compute_resume_fingerprint("python fastapi sql")
    assert fp1 == fp2
    assert len(fp1) == 64


def test_find_duplicate_resume_ids_groups_matching_payloads():
    records = [
        {"id": 1, "content": "Python FastAPI Developer"},
        {"id": 2, "content": "  python   fastapi developer "},
        {"id": 3, "content": "React TypeScript Developer"},
        {"id": 4, "content": "   "},
    ]
    assert find_duplicate_resume_ids(records) == [[1, 2]]

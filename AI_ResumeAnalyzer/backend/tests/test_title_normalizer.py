from app.nlp.title_normalizer import normalize_job_title


def test_normalize_job_title():
    assert normalize_job_title("Sr. SWE II") == "Software Engineer"
    assert normalize_job_title("Senior SRE") == "DevOps Engineer"
    assert normalize_job_title("ML Engineer") == "Data Scientist"
    assert normalize_job_title("") == "Unknown"

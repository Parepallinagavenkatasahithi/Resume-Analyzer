from app.nlp.certification_extractor import extract_certifications


def test_extract_certifications():
    text = "Hold AWS Certified Solutions Architect, CKA, and CompTIA Security+ credentials."
    certs = extract_certifications(text)
    assert "AWS Certified Solutions Architect" in certs
    assert "CKA" in certs
    assert "CompTIA Security+" in certs
    assert extract_certifications("") == []

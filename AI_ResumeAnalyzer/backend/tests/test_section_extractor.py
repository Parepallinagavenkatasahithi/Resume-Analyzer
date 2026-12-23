from app.nlp.section_extractor import extract_contact_info, split_resume_sections


def test_extract_contact_info_finds_email_phone_and_links():
    text = "Ada Lovelace\nada@analytical.dev | +1 (555) 123-4567 | https://github.com/ada"
    info = extract_contact_info(text)
    assert info["email"] == "ada@analytical.dev"
    assert info["phone"] == "+1 (555) 123-4567"
    assert "https://github.com/ada" in info["links"]


def test_split_resume_sections_groups_lines_by_canonical_heading():
    resume = (
        "Ada Lovelace\n"
        "Professional Summary:\n"
        "Backend engineer focused on distributed systems.\n"
        "Work Experience\n"
        "- Built FastAPI services.\n"
        "Technical Skills\n"
        "Python, PostgreSQL, Docker\n"
    )
    sections = split_resume_sections(resume)
    assert sections["header"] == "Ada Lovelace"
    assert "distributed systems" in sections["summary"]
    assert "FastAPI" in sections["experience"]
    assert "PostgreSQL" in sections["skills"]

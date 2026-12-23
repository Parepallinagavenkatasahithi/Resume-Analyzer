from app.nlp.education_parser import extract_education_details


def test_extract_education_details_identifies_degrees_gpa_and_years():
    text = (
        "Education\n"
        "M.S. in Computer Science, 2024 - GPA: 3.92/4.0\n"
        "B.Tech in Information Technology, 2022\n"
    )
    info = extract_education_details(text)
    assert info["highest_degree"] == "Master's"
    assert info["degrees"] == ["Master's", "Bachelor's"]
    assert info["gpa"] == "3.92/4.0"
    assert info["years"] == [2022, 2024]


def test_extract_education_details_handles_missing_fields():
    info = extract_education_details("Experienced software developer.")
    assert info == {
        "degrees": [],
        "highest_degree": None,
        "gpa": None,
        "years": [],
    }

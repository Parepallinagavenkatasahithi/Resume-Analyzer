from app.resume.ats_formatting import check_ats_formatting


def test_ats_formatting_flags_symbols_and_tables():
    clean = "Summary\n- Built API\n- Shipped v2"
    assert check_ats_formatting(clean)["ats_friendly"] is True
    messy = "Col1 | Col2 | " * 8 + "★"
    res = check_ats_formatting(messy)
    assert res["ats_friendly"] is False
    assert len(res["warnings"]) >= 2

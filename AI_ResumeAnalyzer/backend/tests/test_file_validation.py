from app.resume.file_validation import sanitize_filename, validate_resume_upload


def test_sanitize_filename_strips_paths():
    assert sanitize_filename("../../etc/passwd.txt") == "passwd.txt"
    assert sanitize_filename("   ") == "resume.txt"


def test_validate_resume_upload_checks_magic_bytes_and_limits():
    ok_pdf, name = validate_resume_upload("cv.pdf", b"%PDF-1.7\ncontent")
    assert ok_pdf is True
    assert name == "cv.pdf"

    bad_pdf, msg = validate_resume_upload("fake.pdf", b"not-a-pdf")
    assert bad_pdf is False
    assert "PDF" in msg

    ok_docx, _ = validate_resume_upload("cv.docx", b"PK\x03\x04content")
    assert ok_docx is True

    bad_docx, msg = validate_resume_upload("fake.docx", b"plain-text")
    assert bad_docx is False
    assert "DOCX" in msg

    bad_txt, msg = validate_resume_upload("bin.txt", b"hello\x00world")
    assert bad_txt is False
    assert "null bytes" in msg

    too_big, _ = validate_resume_upload("big.txt", b"a" * 20, max_bytes=10)
    assert too_big is False

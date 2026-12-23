from app.resume.audit_logger import AuditEventRecorder, redact_audit_metadata


def test_redact_audit_metadata_masks_nested_secrets():
    cleaned = redact_audit_metadata({
        "email": "ada@example.com",
        "password": "secret",
        "nested": [{"access_token": "jwt-123", "title": "cv.pdf"}],
    })
    assert cleaned["email"] == "ada@example.com"
    assert cleaned["password"] == "[REDACTED]"
    assert cleaned["nested"][0]["access_token"] == "[REDACTED]"
    assert cleaned["nested"][0]["title"] == "cv.pdf"


def test_audit_event_recorder_bounds_and_filters_events():
    recorder = AuditEventRecorder(max_events=2)
    recorder.record("auth.login", actor_id=1, metadata={"token": "abc"})
    recorder.record("resume.upload", actor_id=1, resource="cv.pdf")
    recorder.record("resume.delete", actor_id=1, resource="old.pdf")

    all_events = recorder.list_events()
    assert len(all_events) == 2
    assert all_events[0]["action"] == "resume.delete"
    assert recorder.list_events(action="resume.upload")[0]["resource"] == "cv.pdf"

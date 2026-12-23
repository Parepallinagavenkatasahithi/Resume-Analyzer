from app.core.rate_limit import LoginLockoutTracker, SlidingWindowRateLimiter


def test_sliding_window_rate_limiter_enforces_and_expires():
    now = [100.0]
    limiter = SlidingWindowRateLimiter(max_requests=2, window_seconds=10.0, clock=lambda: now[0])

    assert limiter.allow("ip:1.2.3.4") is True
    assert limiter.remaining("ip:1.2.3.4") == 1
    assert limiter.allow("ip:1.2.3.4") is True
    assert limiter.allow("ip:1.2.3.4") is False

    now[0] += 10.1
    assert limiter.allow("ip:1.2.3.4") is True


def test_login_lockout_tracker_locks_and_recovers():
    now = [50.0]
    tracker = LoginLockoutTracker(max_failures=3, lockout_seconds=60.0, clock=lambda: now[0])

    assert tracker.is_locked("user@example.com") is False
    assert tracker.record_failure("user@example.com") is False
    assert tracker.record_failure("user@example.com") is False
    assert tracker.record_failure("user@example.com") is True
    assert tracker.is_locked("user@example.com") is True

    now[0] += 61.0
    assert tracker.is_locked("user@example.com") is False

    tracker.record_failure("user@example.com")
    tracker.record_success("user@example.com")
    assert tracker.is_locked("user@example.com") is False

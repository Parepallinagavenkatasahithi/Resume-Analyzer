from collections import defaultdict, deque
from threading import Lock
import time
from typing import Callable, Deque, Dict


class SlidingWindowRateLimiter:
    """Thread-safe in-memory sliding-window rate limiter."""

    def __init__(
        self,
        max_requests: int,
        window_seconds: float,
        clock: Callable[[], float] = time.monotonic,
    ):
        if max_requests <= 0:
            raise ValueError("max_requests must be positive")
        if window_seconds <= 0:
            raise ValueError("window_seconds must be positive")
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._clock = clock
        self._events: Dict[str, Deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def allow(self, key: str) -> bool:
        """Record an attempt for key and return True if within rate limit."""
        now = self._clock()
        cutoff = now - self.window_seconds
        with self._lock:
            bucket = self._events[key]
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()
            if len(bucket) >= self.max_requests:
                return False
            bucket.append(now)
            return True

    def remaining(self, key: str) -> int:
        """Return remaining allowed requests in the current window."""
        now = self._clock()
        cutoff = now - self.window_seconds
        with self._lock:
            bucket = self._events[key]
            while bucket and bucket[0] <= cutoff:
                bucket.popleft()
            return max(0, self.max_requests - len(bucket))

    def reset(self, key: str) -> None:
        """Clear recorded events for key."""
        with self._lock:
            self._events.pop(key, None)


class LoginLockoutTracker:
    """Track consecutive failed login attempts and enforce temporary lockouts."""

    def __init__(
        self,
        max_failures: int = 5,
        lockout_seconds: float = 300.0,
        clock: Callable[[], float] = time.monotonic,
    ):
        self.max_failures = max_failures
        self.lockout_seconds = lockout_seconds
        self._clock = clock
        self._failures: Dict[str, int] = {}
        self._locked_until: Dict[str, float] = {}
        self._lock = Lock()

    def is_locked(self, key: str) -> bool:
        """Return True if key is currently locked out."""
        now = self._clock()
        with self._lock:
            until = self._locked_until.get(key)
            if until is None:
                return False
            if now >= until:
                self._locked_until.pop(key, None)
                self._failures.pop(key, None)
                return False
            return True

    def record_failure(self, key: str) -> bool:
        """Increment failure count for key and return True if lockout triggered."""
        now = self._clock()
        with self._lock:
            count = self._failures.get(key, 0) + 1
            self._failures[key] = count
            if count >= self.max_failures:
                self._locked_until[key] = now + self.lockout_seconds
                return True
            return False

    def record_success(self, key: str) -> None:
        """Clear failure and lockout counters on successful login."""
        with self._lock:
            self._failures.pop(key, None)
            self._locked_until.pop(key, None)

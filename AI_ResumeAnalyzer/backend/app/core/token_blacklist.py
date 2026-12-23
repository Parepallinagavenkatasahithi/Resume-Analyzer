from threading import Lock
import time
from typing import Callable, Dict


class TokenRevocationStore:
    """Thread-safe in-memory JWT jti revocation store with TTL pruning."""

    def __init__(self, clock: Callable[[], float] = time.time):
        self._clock = clock
        self._revoked: Dict[str, float] = {}
        self._lock = Lock()

    def revoke(self, jti: str, expires_at: float) -> None:
        """Record a revoked token jti until its expiration timestamp."""
        if not jti:
            return
        with self._lock:
            self._prune_unlocked(self._clock())
            self._revoked[jti] = expires_at

    def is_revoked(self, jti: str) -> bool:
        """Return True if jti is actively revoked and unexpired."""
        if not jti:
            return False
        now = self._clock()
        with self._lock:
            self._prune_unlocked(now)
            exp = self._revoked.get(jti)
            return exp is not None and exp > now

    def prune_expired(self) -> int:
        """Remove expired revocation entries and return count removed."""
        with self._lock:
            return self._prune_unlocked(self._clock())

    def _prune_unlocked(self, now: float) -> int:
        expired = [key for key, exp in self._revoked.items() if exp <= now]
        for key in expired:
            del self._revoked[key]
        return len(expired)

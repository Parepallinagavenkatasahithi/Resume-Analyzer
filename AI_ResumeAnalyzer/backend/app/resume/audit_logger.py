from datetime import datetime, timezone
from threading import Lock
from typing import Any, Dict, List

_REDACTED_KEYS = frozenset({
    "password",
    "hashed_password",
    "token",
    "access_token",
    "refresh_token",
    "secret",
    "authorization",
    "api_key",
})


def redact_audit_metadata(metadata: Any) -> Any:
    """Recursively mask sensitive fields in audit event metadata."""
    if isinstance(metadata, dict):
        return {
            key: ("[REDACTED]" if str(key).lower() in _REDACTED_KEYS else redact_audit_metadata(val))
            for key, val in metadata.items()
        }
    if isinstance(metadata, list):
        return [redact_audit_metadata(item) for item in metadata]
    return metadata


class AuditEventRecorder:
    """Thread-safe in-memory recorder for security and resume activity events."""

    def __init__(self, max_events: int = 500):
        self.max_events = max(1, max_events)
        self._events: List[Dict[str, Any]] = []
        self._lock = Lock()

    def record(
        self,
        action: str,
        actor_id: int | str | None = None,
        resource: str | None = None,
        metadata: Dict[str, Any] | None = None,
    ) -> Dict[str, Any]:
        entry = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "action": action.strip(),
            "actor_id": actor_id,
            "resource": resource,
            "metadata": redact_audit_metadata(metadata or {}),
        }
        with self._lock:
            self._events.append(entry)
            if len(self._events) > self.max_events:
                self._events = self._events[-self.max_events :]
        return entry

    def list_events(self, action: str | None = None, limit: int = 50) -> List[Dict[str, Any]]:
        with self._lock:
            items = list(reversed(self._events))
        if action:
            items = [e for e in items if e["action"] == action]
        return items[: max(1, limit)]

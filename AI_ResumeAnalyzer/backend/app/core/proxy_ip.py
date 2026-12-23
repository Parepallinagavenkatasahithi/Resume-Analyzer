import ipaddress
from typing import Iterable

from fastapi import Request

DEFAULT_TRUSTED_PROXIES = ("127.0.0.1", "::1")


def _is_valid_ip(candidate: str) -> bool:
    try:
        ipaddress.ip_address(candidate)
        return True
    except ValueError:
        return False


def get_client_ip(
    request: Request,
    trusted_proxies: Iterable[str] = DEFAULT_TRUSTED_PROXIES,
) -> str:
    """Safely extract client IP, honoring X-Forwarded-For only from trusted proxies."""
    peer_host = request.client.host if request.client else "unknown"
    trusted = {p.strip() for p in trusted_proxies if p.strip()}

    if peer_host in trusted:
        forwarded_for = request.headers.get("X-Forwarded-For", "")
        if forwarded_for:
            first_hop = forwarded_for.split(",", 1)[0].strip()
            if _is_valid_ip(first_hop):
                return first_hop
    return peer_host

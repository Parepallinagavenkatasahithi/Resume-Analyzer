from types import SimpleNamespace

from app.core.proxy_ip import get_client_ip


def _mock_request(peer_host: str, xff: str | None = None):
    headers = {"X-Forwarded-For": xff} if xff else {}
    return SimpleNamespace(
        client=SimpleNamespace(host=peer_host),
        headers=headers,
    )


def test_get_client_ip_ignores_spoofed_xff_from_untrusted_peer():
    req = _mock_request("198.51.100.10", xff="203.0.113.5")
    assert get_client_ip(req) == "198.51.100.10"


def test_get_client_ip_uses_valid_xff_from_trusted_proxy():
    req = _mock_request("127.0.0.1", xff="203.0.113.5, 10.0.0.1")
    assert get_client_ip(req) == "203.0.113.5"

    bad_xff = _mock_request("127.0.0.1", xff="not-an-ip")
    assert get_client_ip(bad_xff) == "127.0.0.1"

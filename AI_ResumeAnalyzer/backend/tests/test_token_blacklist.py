from app.core.token_blacklist import TokenRevocationStore


def test_token_revocation_store_revokes_and_expires():
    now = [1000.0]
    store = TokenRevocationStore(clock=lambda: now[0])

    assert store.is_revoked("jti-1") is False
    store.revoke("jti-1", expires_at=1060.0)
    assert store.is_revoked("jti-1") is True

    now[0] = 1061.0
    assert store.is_revoked("jti-1") is False
    assert store.prune_expired() == 0


def test_token_revocation_store_prune_expired_count():
    now = [500.0]
    store = TokenRevocationStore(clock=lambda: now[0])
    store.revoke("jti-a", expires_at=510.0)
    store.revoke("jti-b", expires_at=600.0)

    now[0] = 520.0
    removed = store.prune_expired()
    assert removed == 1
    assert store.is_revoked("jti-b") is True

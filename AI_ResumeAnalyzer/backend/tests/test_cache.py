from app.core.cache import TTLCache


def test_ttl_cache_expires_and_evicts_lru():
    now = [10.0]
    cache: TTLCache[str] = TTLCache(max_size=2, ttl_seconds=30.0, clock=lambda: now[0])

    cache.set("a", "alpha")
    cache.set("b", "beta")
    assert cache.get("a") == "alpha"  # promotes 'a', so 'b' is LRU
    cache.set("c", "gamma")

    assert cache.get("b") is None
    assert cache.get("a") == "alpha"
    assert cache.get("c") == "gamma"

    now[0] += 31.0
    assert cache.get("a") is None
    assert cache.get("c") is None

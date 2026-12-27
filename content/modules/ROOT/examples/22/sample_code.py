from functools import lru_cache

@lru_cache(maxsize=128)
def expensive_lookup(key: str) -> dict:
    # Simulate a slow database query
    import time
    time.sleep(0.1)
    return {"key": key, "value": f"result_{key}"}

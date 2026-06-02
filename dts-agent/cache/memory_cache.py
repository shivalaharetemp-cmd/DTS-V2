from .models import CacheEntry


class MemoryCache:

    def __init__(self):

        self._cache = {}

    def get(
        self,
        key: str
    ):

        entry = self._cache.get(
            key
        )

        if entry is None:
            return None

        return entry.value

    def set(
        self,
        key: str,
        value: dict
    ):

        self._cache[key] = CacheEntry(
            key=key,
            value=value
        )

    def delete(
        self,
        key: str
    ):

        self._cache.pop(
            key,
            None
        )

    def clear(self):

        self._cache.clear()
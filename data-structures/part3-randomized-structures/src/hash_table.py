"""
Hash Table implementation using Separate Chaining.

Design choices:
- Each bucket is a Python list of entries.
- We track load factor alpha = n / m
- We resize (rehash) when alpha exceeds a chosen threshold.

Why resizing matters:
Resizing is O(n), but it happens occasionally.
By keeping alpha bounded, we keep bucket sizes small on average,
which supports expected O(1) operations.

This implementation supports:
- put(key, value)
- get(key)
- remove(key)
- contains(key)
- items()
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Any, List, Tuple, Callable, Optional


@dataclass
class Entry:
    key: Any
    value: Any


class HashTableChaining:
    def __init__(
        self,
        initial_capacity: int = 8,
        max_load: float = 0.75,
        hash_func: Optional[Callable[[Any], int]] = None,
    ) -> None:
        """
        initial_capacity: number of buckets (will grow by doubling)
        max_load: resize when load factor exceeds this

        If hash_func is not provided, we use Python's built-in hash().
        """
        if initial_capacity <= 0:
            raise ValueError("initial_capacity must be > 0")
        if not (0.1 <= max_load <= 0.95):
            raise ValueError("max_load should usually be between 0.1 and 0.95")

        self._capacity = initial_capacity
        self._max_load = max_load
        self._size = 0
        self._hash_func = hash_func if hash_func is not None else hash
        self._buckets: List[List[Entry]] = [[] for _ in range(self._capacity)]

    def __len__(self) -> int:
        return self._size

    def __repr__(self) -> str:
        return f"HashTableChaining(size={self._size}, capacity={self._capacity}, load={self.load_factor():.2f})"

    # -------------------------
    # Core helpers
    # -------------------------
    def load_factor(self) -> float:
        return self._size / self._capacity

    def _index(self, key: Any) -> int:
        # Map hash -> bucket index
        return self._hash_func(key) % self._capacity

    # -------------------------
    # Core operations
    # -------------------------
    def put(self, key: Any, value: Any) -> None:
        """
        Insert or update key -> value.

        Average/expected: O(1) if buckets remain small.
        Worst case: O(n) if many collisions in one bucket.
        """
        if self.load_factor() > self._max_load:
            self._resize(self._capacity * 2)

        idx = self._index(key)
        bucket = self._buckets[idx]

        # Update if key exists
        for entry in bucket:
            if entry.key == key:
                entry.value = value
                return

        # Otherwise insert new
        bucket.append(Entry(key, value))
        self._size += 1

    def get(self, key: Any) -> Any:
        idx = self._index(key)
        bucket = self._buckets[idx]
        for entry in bucket:
            if entry.key == key:
                return entry.value
        raise KeyError(key)

    def contains(self, key: Any) -> bool:
        idx = self._index(key)
        return any(entry.key == key for entry in self._buckets[idx])

    def remove(self, key: Any) -> Any:
        """
        Remove key and return its value.
        """
        idx = self._index(key)
        bucket = self._buckets[idx]
        for i, entry in enumerate(bucket):
            if entry.key == key:
                val = entry.value
                bucket.pop(i)
                self._size -= 1
                return val
        raise KeyError(key)

    def items(self) -> List[Tuple[Any, Any]]:
        """
        Return all (key, value) pairs.
        Runtime: O(n)
        """
        out: List[Tuple[Any, Any]] = []
        for bucket in self._buckets:
            for entry in bucket:
                out.append((entry.key, entry.value))
        return out

    # -------------------------
    # Resize (rehash)
    # -------------------------
    def _resize(self, new_capacity: int) -> None:
        """
        Resizing is O(n): we rehash all stored items into a new bucket array.
        """
        old_items = self.items()

        self._capacity = new_capacity
        self._buckets = [[] for _ in range(self._capacity)]
        self._size = 0

        for k, v in old_items:
            self.put(k, v)

    # -------------------------
    # Learning / debugging helpers
    # -------------------------
    def bucket_sizes(self) -> List[int]:
        """
        Return the sizes of each bucket.
        """
        return [len(b) for b in self._buckets]

    def max_bucket_size(self) -> int:
        return max(self.bucket_sizes(), default=0)



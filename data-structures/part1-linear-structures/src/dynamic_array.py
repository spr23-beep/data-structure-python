"""
A simple resizable array (dynamic array) implementation.
In Python, the built-in 'list' already behaves like a dynamic array,
but implementing it manually helped me understand:

- capacity vs size
- amortized O(1) append
- shifting costs for insert/remove

This structure is a concrete implementation that can satisfy a "List ADT".
"""

from typing import Generic, Iterator, List, Optional, TypeVar

T = TypeVar("T")


class DynamicArray(Generic[T]):
    def __init__(self, initial_capacity: int = 8) -> None:
        if initial_capacity <= 0:
            raise ValueError("initial_capacity must be > 0")

        self._capacity: int = initial_capacity
        self._size: int = 0
        self._data: List[Optional[T]] = [None] * self._capacity

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        for i in range(self._size):
            # Safe because items 0..size-1 are always real values (not None placeholders)
            yield self._data[i]  # type: ignore

    def __repr__(self) -> str:
        items = ", ".join(repr(x) for x in self)
        return f"DynamicArray([{items}])"

    # -------------------------
    # Core operations
    # -------------------------
    def get(self, index: int) -> T:
        self._check_index(index)
        return self._data[index]  # type: ignore

    def set(self, index: int, value: T) -> None:
        self._check_index(index)
        self._data[index] = value

    def append(self, value: T) -> None:
        """
        Append to end.
        Amortized O(1), occasional O(n) when resizing happens.
        """
        if self._size == self._capacity:
            self._resize(self._capacity * 2)

        self._data[self._size] = value
        self._size += 1

    def pop(self) -> T:
        """
        Remove and return the last element.
        O(1) amortized. We optionally shrink if array becomes too empty.
        """
        if self._size == 0:
            raise IndexError("pop from empty DynamicArray")

        last_index = self._size - 1
        val = self._data[last_index]
        self._data[last_index] = None
        self._size -= 1

        # If array is 1/4 full, halve capacity (but never below 8)
        if self._capacity > 8 and self._size <= self._capacity // 4:
            self._resize(max(8, self._capacity // 2))

        return val  # type: ignore

    def insert(self, index: int, value: T) -> None:
        """
        Insert at a position.
        Worst-case O(n) because we must shift items to the right.
        """
        if index < 0 or index > self._size:
            raise IndexError("index out of bounds")

        if self._size == self._capacity:
            self._resize(self._capacity * 2)

        # Shift right from end -> index
        for i in range(self._size, index, -1):
            self._data[i] = self._data[i - 1]

        self._data[index] = value
        self._size += 1

    def remove_at(self, index: int) -> T:
        """
        Remove item at index and return it.
        O(n) due to shifting left.
        """
        self._check_index(index)

        val = self._data[index]
        # Shift left
        for i in range(index, self._size - 1):
            self._data[i] = self._data[i + 1]

        self._data[self._size - 1] = None
        self._size -= 1

        if self._capacity > 8 and self._size <= self._capacity // 4:
            self._resize(max(8, self._capacity // 2))

        return val  # type: ignore

    # -------------------------
    # Helpers
    # -------------------------
    def _resize(self, new_capacity: int) -> None:
        """
        Resizing is O(n) because every element is copied.
        This is why append is amortized O(1): resizing is rare.
        """
        new_data: List[Optional[T]] = [None] * new_capacity
        for i in range(self._size):
            new_data[i] = self._data[i]

        self._data = new_data
        self._capacity = new_capacity

    def _check_index(self, index: int) -> None:
        if index < 0 or index >= self._size:
            raise IndexError("index out of bounds")

    # debugging
    def debug_state(self) -> str:
        return f"size={self._size}, capacity={self._capacity}, raw={self._data}"

"""
Min Heap implementation stored in a Python list.

Heap invariant (Min Heap):
  - Every parent <= its children
"""

from typing import List


class MinHeap:
    def __init__(self) -> None:
        self._data: List[int] = []

    def __len__(self) -> int:
        return len(self._data)

    def __repr__(self) -> str:
        return f"MinHeap({self._data})"

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def peek(self) -> int:
        """
        Return minimum element without removing it.
        Runtime: O(1)
        """
        if not self._data:
            raise IndexError("peek from empty heap")
        return self._data[0]

    def push(self, x: int) -> None:
        """
        Insert element and restore heap property via sift-up.
        Runtime: O(log n)
        """
        self._data.append(x)
        self._sift_up(len(self._data) - 1)

    def pop(self) -> int:
        """
        Remove and return minimum element.
        Swap root with last element, pop last, sift-down.
        Runtime: O(log n)
        """
        if not self._data:
            raise IndexError("pop from empty heap")

        if len(self._data) == 1:
            return self._data.pop()

        min_val = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return min_val

    # -------------------------
    # Core heap mechanics
    # -------------------------
    def _parent(self, i: int) -> int:
        return (i - 1) // 2

    def _left(self, i: int) -> int:
        return 2 * i + 1

    def _right(self, i: int) -> int:
        return 2 * i + 2

    def _sift_up(self, i: int) -> None:
        while i > 0:
            p = self._parent(i)
            if self._data[p] <= self._data[i]:
                break
            self._data[p], self._data[i] = self._data[i], self._data[p]
            i = p

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            left = self._left(i)
            right = self._right(i)
            smallest = i

            if left < n and self._data[left] < self._data[smallest]:
                smallest = left
            if right < n and self._data[right] < self._data[smallest]:
                smallest = right

            if smallest == i:
                break

            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest

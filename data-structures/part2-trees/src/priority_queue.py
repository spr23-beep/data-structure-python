"""
A small Priority Queue built on top of MinHeap.
Lower priority number = higher priority (common convention).
"""

from typing import Generic, TypeVar, List, Tuple
from .min_heap import MinHeap

T = TypeVar("T")


class PriorityQueue(Generic[T]):
    def __init__(self) -> None:
        # To keep MinHeap simple (int-only), store priorities in heap and
        # keep a parallel list of (priority, value).
        #
        # Small improvement: implement heap directly for tuples here.
        self._data: List[Tuple[int, T]] = []

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def push(self, priority: int, value: T) -> None:
        """
        Runtime: O(log n)
        """
        self._data.append((priority, value))
        self._sift_up(len(self._data) - 1)

    def peek(self) -> Tuple[int, T]:
        """
        Runtime: O(1)
        """
        if not self._data:
            raise IndexError("peek from empty priority queue")
        return self._data[0]

    def pop(self) -> Tuple[int, T]:
        """
        Runtime: O(log n)
        """
        if not self._data:
            raise IndexError("pop from empty priority queue")

        if len(self._data) == 1:
            return self._data.pop()

        top = self._data[0]
        self._data[0] = self._data.pop()
        self._sift_down(0)
        return top

    # -------------------------
    # Heap helpers for tuples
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
            if self._data[p][0] <= self._data[i][0]:
                break
            self._data[p], self._data[i] = self._data[i], self._data[p]
            i = p

    def _sift_down(self, i: int) -> None:
        n = len(self._data)
        while True:
            left = self._left(i)
            right = self._right(i)
            smallest = i

            if left < n and self._data[left][0] < self._data[smallest][0]:
                smallest = left
            if right < n and self._data[right][0] < self._data[smallest][0]:
                smallest = right

            if smallest == i:
                break

            self._data[i], self._data[smallest] = self._data[smallest], self._data[i]
            i = smallest



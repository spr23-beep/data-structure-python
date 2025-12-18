"""
A Queue (FIFO) built on top of SinglyLinkedList.
This shows why linked lists are natural for queues:
- enqueue at tail O(1)
- dequeue at head O(1)
"""

from typing import Generic, TypeVar
from .linked_list import SinglyLinkedList

T = TypeVar("T")


class Queue(Generic[T]):
    def __init__(self) -> None:
        self._ll = SinglyLinkedList[T]()

    def __len__(self) -> int:
        return len(self._ll)

    def is_empty(self) -> bool:
        return len(self._ll) == 0

    def enqueue(self, x: T) -> None:
        self._ll.push_back(x)

    def dequeue(self) -> T:
        return self._ll.pop_front()

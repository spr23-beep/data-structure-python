"""
Singly linked list implementation.

This structure helped me really understand:
- pointer/reference updates
- edge cases (empty list, 1 element list, removing head/tail)
- why random access is O(n)

Invariants I maintain:
1) If size == 0: head == None and tail == None
2) If size > 0: head != None and tail != None
3) tail.next is always None
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Generic, Iterator, Optional, TypeVar

T = TypeVar("T")


@dataclass
class Node(Generic[T]):
    value: T
    next: Optional["Node[T]"] = None


class SinglyLinkedList(Generic[T]):
    def __init__(self) -> None:
        self._head: Optional[Node[T]] = None
        self._tail: Optional[Node[T]] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    def __iter__(self) -> Iterator[T]:
        curr = self._head
        while curr:
            yield curr.value
            curr = curr.next

    def __repr__(self) -> str:
        items = " -> ".join(repr(x) for x in self)
        return f"SinglyLinkedList({items})"

    # -------------------------
    # Core operations
    # -------------------------
    def push_front(self, value: T) -> None:
        """
        Insert at head.
        O(1).
        """
        node = Node(value=value, next=self._head)
        self._head = node

        if self._size == 0:
            self._tail = node

        self._size += 1
        self._check_invariants()

    def push_back(self, value: T) -> None:
        """
        Insert at tail.
        O(1) because we track tail pointer.
        """
        node = Node(value=value)

        if self._size == 0:
            self._head = self._tail = node
        else:
            assert self._tail is not None
            self._tail.next = node
            self._tail = node

        self._size += 1
        self._check_invariants()

    def pop_front(self) -> T:
        """
        Remove head and return it.
        O(1).
        """
        if self._size == 0 or self._head is None:
            raise IndexError("pop_front from empty list")

        val = self._head.value
        self._head = self._head.next
        self._size -= 1

        if self._size == 0:
            self._tail = None

        self._check_invariants()
        return val

    def remove(self, value: T) -> bool:
        """
        Remove first occurrence of 'value'.
        O(n) due to traversal.
        Returns True if removed, False if not found.
        """
        prev: Optional[Node[T]] = None
        curr = self._head

        while curr:
            if curr.value == value:
                # Removing head
                if prev is None:
                    self._head = curr.next
                else:
                    prev.next = curr.next

                # If removing tail, update tail
                if curr == self._tail:
                    self._tail = prev

                self._size -= 1
                if self._size == 0:
                    self._head = self._tail = None

                self._check_invariants()
                return True

            prev = curr
            curr = curr.next

        return False

    def find(self, value: T) -> int:
        """
        Return index of first occurrence, or -1 if not found.
        O(n).
        """
        idx = 0
        for x in self:
            if x == value:
                return idx
            idx += 1
        return -1

    def get(self, index: int) -> T:
        """
        Access by index (not what linked lists are best at).
        O(n) due to traversal.
        """
        if index < 0 or index >= self._size:
            raise IndexError("index out of bounds")

        curr = self._head
        for _ in range(index):
            assert curr is not None
            curr = curr.next

        assert curr is not None
        return curr.value

    # -------------------------
    # Helpers
    # -------------------------
    def _check_invariants(self) -> None:
        """
        In a real production library, this might be removed for performance.
        I keep it because it's a learning repo and it helped catch bugs.
        """
        if self._size == 0:
            assert self._head is None and self._tail is None
        else:
            assert self._head is not None and self._tail is not None
            assert self._tail.next is None

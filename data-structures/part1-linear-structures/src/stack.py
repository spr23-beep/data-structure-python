"""
A Stack (LIFO) built on top of DynamicArray.
I included this to show how an ADT can be layered on an implementation.

Core ops:
- push, pop, peek
"""

from typing import Generic, TypeVar
from .dynamic_array import DynamicArray

T = TypeVar("T")


class Stack(Generic[T]):
    def __init__(self) -> None:
        self._data = DynamicArray[T]()

    def __len__(self) -> int:
        return len(self._data)

    def is_empty(self) -> bool:
        return len(self._data) == 0

    def push(self, x: T) -> None:
        self._data.append(x)

    def pop(self) -> T:
        return self._data.pop()

    def peek(self) -> T:
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._data.get(len(self._data) - 1)

"""
A simple universal-style hash function for *integers*.

Theory connection:
Universal hashing is one formal way to justify expected O(1) behavior:
choose a hash function at random from a "good" family to avoid systematic collisions.

Hash form:
  h(x) = ((a*x + b) mod p) mod m
where p is a large prime and a,b are chosen randomly.
"""

from __future__ import annotations
import random


class UniversalIntHash:
    def __init__(self, m: int, p: int = 2_147_483_647) -> None:
        """
        m = number of buckets
        p = large prime (default is a common 32-bit prime)

        We choose random a in [1, p-1], b in [0, p-1].
        """
        if m <= 0:
            raise ValueError("m must be > 0")
        self.m = m
        self.p = p
        self.a = random.randint(1, p - 1)
        self.b = random.randint(0, p - 1)

    def __call__(self, x: int) -> int:
        return ((self.a * x + self.b) % self.p) % self.m


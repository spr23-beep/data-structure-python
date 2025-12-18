"""
My goal here was NOT to do deep probability theory.
Instead, I focused on the minimum that helps explain why we say:

- "Hash tables are expected O(1)"

Key idea:
- Expected value = long-run average outcome of a random process.

I also included small simulations because they made the theory feel real.
"""

from __future__ import annotations
import random
from typing import Dict, List, Tuple


def expected_value(distribution: Dict[float, float]) -> float:
    """
    Compute expected value of a discrete distribution.

    distribution: {outcome: probability}
    Example: fair die -> {1:1/6, 2:1/6, ..., 6:1/6}

    E[X] = sum(outcome * P(outcome))

    This function helped me connect "expected cost" to "expected time"
    in randomized data structures.
    """
    total_prob = sum(distribution.values())
    if abs(total_prob - 1.0) > 1e-9:
        raise ValueError(f"Probabilities must sum to 1. Got {total_prob}")

    return sum(x * p for x, p in distribution.items())


def simulate_coin_flips(trials: int = 10_000) -> float:
    """
    Simulate fair coin flips.
    Return proportion of heads.

    This is a basic check for probability intuition:
    more trials -> closer to 0.5.
    """
    heads = 0
    for _ in range(trials):
        if random.random() < 0.5:
            heads += 1
    return heads / trials


def simulate_bucket_collisions(n_keys: int, n_buckets: int, trials: int = 5_000) -> float:
    """
    A small simulation that *resembles* the collision idea in hashing:

    - Place n_keys uniformly at random into n_buckets.
    - Count how many collisions occur.
    (collision = inserting into a bucket that already has something)

    Return the average number of collisions over 'trials'.

    This helps build intuition:
    - more keys into same #buckets -> more collisions
    - keeping load factor low matters
    """
    if n_buckets <= 0:
        raise ValueError("n_buckets must be > 0")
    if n_keys < 0:
        raise ValueError("n_keys must be >= 0")

    total_collisions = 0
    for _ in range(trials):
        buckets = [0] * n_buckets
        collisions = 0
        for _ in range(n_keys):
            idx = random.randrange(n_buckets)
            if buckets[idx] > 0:
                collisions += 1
            buckets[idx] += 1
        total_collisions += collisions

    return total_collisions / trials



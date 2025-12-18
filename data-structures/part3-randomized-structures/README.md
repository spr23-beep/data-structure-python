# Data Structures (Part 3) — Randomized Data Structures (Python)
**Student:** Shaniee Raval  
**Independent Study:** Data Structures — Part 3 (Fall 2025)

This repository includes my Part 3 work focused on:
- **Probability basics** (the minimal tools I needed to understand “expected O(1)”)
- **Hash tables** (implemented from scratch using separate chaining + resizing)

---

## Contents
### 1) Probability Basics (src/probability_basics.py)
- expected value (weighted average)
- a couple of simulations to build intuition (coin flips, collision-like events)

### 2) Randomized Hashing Tools (src/universal_hash.py)
- a simple universal-style integer hash function:
  h(x) = ((a*x + b) mod p) mod m
This is not cryptographic; it’s here because it demonstrates why random choice can help spread keys.

### 3) Hash Table (src/hash_table.py)
- separate chaining (each bucket is a list of entries)
- load factor tracking
- resizing (rehashing) when the table gets too full

---

## Quick Start

Run demos:

```bash
python examples/probability_demo.py
python examples/hash_table_demo.py
python examples/collisions_demo.py
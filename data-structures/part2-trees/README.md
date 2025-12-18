# Data Structures (Part 2) — Python Implementations (BST + Heap)

**Student:** Shaniee Raval  
**Independent Study:** Data Structures — Part 2 (Fall 2025)

This repository contains my from-scratch implementations of two core tree-based data structures:

- **Binary Search Tree (BST)** — ordered tree structure (search / insert / delete)
- **Min Heap** — priority structure (fast access to minimum element)

I included a small **Priority Queue** wrapper over the heap because it demonstrates a real-world use case:
“give me the next most important task efficiently.”

---

## What I focused on while building these
### For BST
- maintaining the **BST invariant**
- handling deletion correctly (0 child, 1 child, 2 children)
- making traversal return **sorted order** (in-order traversal)

### For Heap
- understanding the **complete binary tree stored in an array**
- writing `sift_up` and `sift_down` correctly (these two functions basically *are* the heap)
- using it to implement a priority queue

---

## Quick Start

Run examples:

```bash
python examples/bst_demo.py
python examples/heap_demo.py
python examples/pq_demo.py
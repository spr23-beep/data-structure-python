"""
Binary Search Tree (BST) implementation.

Main idea:
A BST stores keys such that:
  - all keys in left subtree < node.key
  - all keys in right subtree > node.key

This provides ordered structure: inorder traversal yields sorted keys.
"""

from __future__ import annotations
from dataclasses import dataclass
from typing import Optional, List, Callable


@dataclass
class BSTNode:
    key: int
    left: Optional["BSTNode"] = None
    right: Optional["BSTNode"] = None


class BinarySearchTree:
    """
    A clean BST focused on correctness and clarity.
    Operations implemented:
      - insert
      - contains (search)
      - delete
      - inorder traversal (sorted order)
    """

    def __init__(self) -> None:
        self.root: Optional[BSTNode] = None
        self._size: int = 0

    def __len__(self) -> int:
        return self._size

    # -------------------------
    # Search
    # -------------------------
    def contains(self, key: int) -> bool:
        """
        Runtime: O(h) where h is tree height.
        """
        curr = self.root
        while curr is not None:
            if key == curr.key:
                return True
            curr = curr.left if key < curr.key else curr.right
        return False

    # -------------------------
    # Insert
    # -------------------------
    def insert(self, key: int) -> None:
        """
        Runtime: O(h)
        Duplicate policy: ignore duplicates (no-op).
        """
        inserted = False

        def _insert(node: Optional[BSTNode], k: int) -> BSTNode:
            nonlocal inserted
            if node is None:
                inserted = True
                return BSTNode(k)

            if k < node.key:
                node.left = _insert(node.left, k)
            elif k > node.key:
                node.right = _insert(node.right, k)
            else:
                # duplicate: do nothing
                pass
            return node

        self.root = _insert(self.root, key)
        if inserted:
            self._size += 1

    # -------------------------
    # Traversal
    # -------------------------
    def inorder(self) -> List[int]:
        """
        Inorder traversal visits nodes in sorted order (for BST).
        Runtime: O(n)
        """
        out: List[int] = []

        def _in(node: Optional[BSTNode]) -> None:
            if node is None:
                return
            _in(node.left)
            out.append(node.key)
            _in(node.right)

        _in(self.root)
        return out

    # -------------------------
    # Delete
    # -------------------------
    def delete(self, key: int) -> bool:
        """
        Delete key if present.
        Runtime: O(h)

        Returns True if the key was deleted, False if it was not found.
        """
        deleted = False

        def _delete(node: Optional[BSTNode], k: int) -> Optional[BSTNode]:
            nonlocal deleted
            if node is None:
                return None

            if k < node.key:
                node.left = _delete(node.left, k)
                return node
            if k > node.key:
                node.right = _delete(node.right, k)
                return node

            # Found node to delete
            deleted = True

            # Case 1: 0 children or Case 2: 1 child
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            # Case 3: 2 children
            # Replace with inorder successor (min in right subtree)
            successor = self._min_node(node.right)
            node.key = successor.key
            # Delete successor key from right subtree
            node.right = _delete(node.right, successor.key)
            # Deleted stays True, size handled outside
            return node

        self.root = _delete(self.root, key)
        if deleted:
            self._size -= 1
        return deleted

    def _min_node(self, node: BSTNode) -> BSTNode:
        """
        Minimum key in subtree is the leftmost node.
        Runtime: O(h)
        """
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    # -------------------------
    # Helpers
    # -------------------------
    def height(self) -> int:
        """
        Height is useful to visualize performance.
        Runtime: O(n)
        """
        def _h(node: Optional[BSTNode]) -> int:
            if node is None:
                return -1
            return 1 + max(_h(node.left), _h(node.right))
        return _h(self.root)


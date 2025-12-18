from src.bst import BinarySearchTree

if __name__ == "__main__":
    bst = BinarySearchTree()
    values = [8, 3, 10, 1, 6, 14, 4, 7, 13]

    for v in values:
        bst.insert(v)

    print("BST inorder (sorted):", bst.inorder())
    print("Contains 7?", bst.contains(7))
    print("Contains 99?", bst.contains(99))
    print("Height:", bst.height())

    print("\nDeleting 3 (node with two children)...")
    bst.delete(3)
    print("BST inorder:", bst.inorder())
    print("Height:", bst.height())


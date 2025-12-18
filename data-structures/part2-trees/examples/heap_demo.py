from src.min_heap import MinHeap

if __name__ == "__main__":
    h = MinHeap()
    for x in [5, 1, 9, 2, 7, 3]:
        h.push(x)

    print("Heap:", h)
    print("Peek min:", h.peek())

    print("\nPop all (should be sorted):")
    while not h.is_empty():
        print(h.pop(), end=" ")
    print()

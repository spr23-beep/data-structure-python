from src.priority_queue import PriorityQueue

if __name__ == "__main__":
    pq = PriorityQueue[str]()

    pq.push(2, "do laundry")
    pq.push(1, "submit assignment")
    pq.push(5, "watch YouTube")
    pq.push(3, "email professor")

    print("Peek:", pq.peek())

    print("\nPop in priority order:")
    while not pq.is_empty():
        pr, task = pq.pop()
        print(pr, "-", task)




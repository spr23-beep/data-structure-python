from src.dynamic_array import DynamicArray
from src.linked_list import SinglyLinkedList
from src.stack import Stack
from src.queue import Queue


def demo_dynamic_array():
    print("== DynamicArray Demo ==")
    arr = DynamicArray()

    for i in range(12):
        arr.append(i)

    print(arr)
    print("len:", len(arr))
    print("get(3):", arr.get(3))

    arr.insert(2, 999)
    print("after insert at index 2:", arr)

    removed = arr.remove_at(2)
    print("removed:", removed)
    print("after remove_at(2):", arr)

    print("debug:", arr.debug_state())
    print()


def demo_linked_list():
    print("== SinglyLinkedList Demo ==")
    ll = SinglyLinkedList()

    ll.push_front("b")
    ll.push_front("a")
    ll.push_back("c")

    print(ll)
    print("len:", len(ll))
    print("get(1):", ll.get(1))
    print("find('c'):", ll.find("c"))

    ll.remove("b")
    print("after remove('b'):", ll)

    print("pop_front:", ll.pop_front())
    print("after pop_front:", ll)
    print()


def demo_stack_queue():
    print("== Stack + Queue Demo ==")

    st = Stack[int]()
    st.push(10)
    st.push(20)
    print("stack pop:", st.pop())

    q = Queue[str]()
    q.enqueue("task1")
    q.enqueue("task2")
    print("queue dequeue:", q.dequeue())
    print("queue dequeue:", q.dequeue())
    print()


if __name__ == "__main__":
    demo_dynamic_array()
    demo_linked_list()
    demo_stack_queue()

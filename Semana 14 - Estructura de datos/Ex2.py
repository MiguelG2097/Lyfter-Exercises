class DoubleNode:
    def __init__(self, data, previous=None, next=None):
        self.data = data
        self.previous = previous
        self.next = next


class DoubleEndedQueue:
    def __init__(self):
        self.head = None
        self.tail = None

    def push_left(self, data):
        new_node = DoubleNode(data)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.next = self.head
        self.head.previous = new_node
        self.head = new_node

    def push_right(self, data):
        new_node = DoubleNode(data)

        if self.tail is None:
            self.head = new_node
            self.tail = new_node
            return

        new_node.previous = self.tail
        self.tail.next = new_node
        self.tail = new_node

    def pop_left(self):
        if self.head is None:
            print("Double Ended Queue is empty")
            return None

        removed_node = self.head

        if self.head == self.tail:
            self.head = None
            self.tail = None
            return removed_node.data

        self.head = self.head.next
        self.head.previous = None

        return removed_node.data

    def pop_right(self):
        if self.tail is None:
            print("Double Ended Queue is empty")
            return None

        removed_node = self.tail

        if self.head == self.tail:
            self.head = None
            self.tail = None
            return removed_node.data

        self.tail = self.tail.previous
        self.tail.next = None

        return removed_node.data

    def print_structure(self):
        current_node = self.head

        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next


deque = DoubleEndedQueue()

deque.push_left("Node A")
deque.push_right("Node B")
deque.push_left("Node C")
deque.push_right("Node D")

print("Complete Double Ended Queue :")
deque.print_structure()

print("Eliminating to the left:")
print(deque.pop_left())

print("Eliminating to the right:")
print(deque.pop_right())

print("Double Ended Queue after eliminating:")
deque.print_structure()
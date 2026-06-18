class Node:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next


class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node

    def pop(self):
        if self.top is None:
            print("El Stack está vacío")
            return None

        removed_node = self.top
        self.top = self.top.next

        return removed_node.data

    def print_structure(self):
        current_node = self.top

        while current_node is not None:
            print(current_node.data)
            current_node = current_node.next


stack = Stack()

stack.push("First node")
stack.push("Second node")
stack.push("Third node")

print("Complete Stack:")
stack.print_structure()

print("Node deleted:")
print(stack.pop())

print("Stack after pop:")
stack.print_structure()
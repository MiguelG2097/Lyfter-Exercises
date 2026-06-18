class TreeNode:
    def __init__(self, data, left=None, right=None):
        self.data = data
        self.left = left
        self.right = right


class BinaryTree:
    def __init__(self, root=None):
        self.root = root

    def print_structure(self):
        self.print_node(self.root)

    def print_node(self, current_node):
        if current_node is None:
            return

        print(current_node.data)

        self.print_node(current_node.left)
        self.print_node(current_node.right)


left_child = TreeNode("Left Child")
right_child = TreeNode("Right Child")

root_node = TreeNode("Root node", left_child, right_child)

tree = BinaryTree(root_node)

print("Binary Tree completed:")
tree.print_structure()
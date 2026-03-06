class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, value):
        if self.root == None:
            self.root = Node(value)
        else:
            self._insert(self.root, value)

    def _insert(self, node, value):
        if value < node.value:
            if node.left is None:
                node.left = Node(value)
            else:
                self._insert(node.left, value)
        else:
            if node.right is None:
                node.right = Node(value)
            else:
                self._insert(node.right, value)

    def display(self):
        self._display(self.root, "", "Root: ")

    def _display(self, node, indent, label):
        if node is None:
            return
        print(indent + label + str(node.value))
        if node.left or node.right:
            self._display(node.left, indent + "    ", "L── ")
            self._display(node.right, indent + "    ", "R── ")

    def is_valid_bst(self):
        return self._is_valid(self.root, float("-inf"), float("inf"))

    def _is_valid(self, node, min_val, max_val):
        if node is None:
            return True

        if node.value <= min_val or node.value >= max_val:
            return False

        return self._is_valid(node.left, min_val, node.value) and self._is_valid(
            node.right, node.value, max_val
        )


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

print("TREE:")
bst.display()

print("Valid BST?", bst.is_valid_bst())

# manually break the BST rule
bst.root.left.right.value = 12   # change 7 to 12 (violates rule!)
print("Valid BST?", bst.is_valid_bst())   # False

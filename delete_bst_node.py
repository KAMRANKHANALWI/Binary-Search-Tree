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

    def delete(self, value):
        self.root = self._delete(self.root, value)

    def _delete(self, node, value):
        if node is None:
            return None

        if value < node.value:
            node.left = self._delete(node.left, value)
        elif value > node.value:
            node.right = self._delete(node.right, value)
        else:
            # Case 1: No Children - (leaf)
            if node.left is None and node.right is None:
                return None
            # Case 2: One children (Left/Right)
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            # Case 3: Two children (Left & Right)
            else:
                # find inorder successor (smallest in right subtree)
                successor = self._min_node(node.right)
                # change node value with the inorder successor value
                node.value = successor.value
                # delete the inorder successor node from right subtree
                node.right = self._delete(node.right, successor.value)

        return node

    def _min_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

print("BEFORE:")
bst.display()

print("\nDeleting 3 (leaf)...")
bst.delete(3)
print("AFTER:")
bst.display()

print("\nDeleting 15 (one child)...")
bst.delete(15)
print("AFTER:")
bst.display()

print("\nDeleting 5 (two children)...")
bst.delete(5)
print("AFTER:")
bst.display()

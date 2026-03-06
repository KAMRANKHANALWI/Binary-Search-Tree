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

    def search(self, value):
        return self._search(self.root, value)

    def _search(self, node, value):
        if node is None:
            return False
        if value == node.value:
            return True
        elif value < node.value:
            return self._search(node.left, value)
        else:
            return self._search(node.right, value)

    def count(self):
        return self._count(self.root)

    def _count(self, node):
        if node is None:
            return 0

        return 1 + self._count(node.left) + self._count(node.right)


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

# print(bst.search(7))
# print(bst.search(77))
print(bst.count())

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

    def lca(self, p, q):
        return self._lca(self.root, p, q)

    def _lca(self, node, p, q):
        if node is None:
            return None

        if p < node.value and q < node.value:
            return self._lca(node.left, p, q)

        if p > node.value and q > node.value:
            return self._lca(node.right, p, q)

        return node.value


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

print("TREE:")
bst.display()

print("LCA(3,7):", bst.lca(3, 7))  # 5
print("LCA(3,20):", bst.lca(3, 20))  # 10
print("LCA(5,7):", bst.lca(5, 7))  # 5
print("LCA(15,20):", bst.lca(15, 20))  # 15

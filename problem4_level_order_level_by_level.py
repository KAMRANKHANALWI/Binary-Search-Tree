from collections import deque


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

    def level_order_traversals(self):
        if not self.root:
            return

        queue = deque([self.root])

        while queue:
            curr_level = []
            size = len(queue)

            for _ in range(size):
                node = queue.popleft()
                curr_level.append(node.value)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            print(curr_level)


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

print("TREE:")
bst.display()
print("LOLBL:")
bst.level_order_traversals()

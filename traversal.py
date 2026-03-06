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

    def inorder(self):
        return self._inorder(self.root)

    def _inorder(self, node):
        if node is None:
            return

        self._inorder(node.left)
        print(node.value, end=" ")
        self._inorder(node.right)

    def preorder(self):
        return self._preorder(self.root)

    def _preorder(self, node):
        if node is None:
            return

        print(node.value, end=" ")
        self._preorder(node.left)
        self._preorder(node.right)

    def postorder(self):
        return self._postorder(self.root)

    def _postorder(self, node):
        if node is None:
            return

        self._postorder(node.left)
        self._postorder(node.right)
        print(node.value, end=" ")

    def level_order(self):
        if not self.root:
            return
        queue = deque([self.root])

        while queue:
            node = queue.popleft()
            print(node.value, end=" ")
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

# print(bst.search(7))
# print(bst.search(77))
print("Inorder:     ", end="")
bst.inorder()
print()

print("Preorder:    ", end="")
bst.preorder()
print()

print("Postorder:   ", end="")
bst.postorder()
print()

print("Level Order: ", end="")
bst.level_order()
print()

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

    def find_min(self):
        return self._find_min(self.root)

    def _find_min(self, node):
        if node is None:        
            return None
    
        current = node
        while current.left is not None:
            current = current.left
        return current.value

    def find_max(self):
        return self._find_max(self.root)

    def _find_max(self, node):
        if node is None:        
            return None
    
        current = node
        while current.right is not None:
            current = current.right
        return current.value


bst = BinarySearchTree()

for val in [10, 5, 15, 3, 7, 20]:
    bst.insert(val)

print("TREE:")
bst.display()

print("Min: ", bst.find_min())
print("Max: ", bst.find_max())

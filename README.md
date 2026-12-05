# Binary-Search-Tree 🌳

DSA practice repository for Binary Search Tree (BST) — implemented from scratch in Python with detailed notes and dry runs.

---

## What is a BST?

A Binary Search Tree is a tree where every node follows one rule:

- Left child < Parent < Right child

This ordering makes search, insert, and delete efficient at O(log n) average.

```
        10
       /  \
      5    15
     / \     \
    3   7     20
```

---

## Core Implementation

### Node Class

Every node stores three things:

- `value` — the data
- `left` — pointer to left child (None by default)
- `right` — pointer to right child (None by default)

### Insert

- If tree is empty → new node becomes root
- If value < current node → go left
- If value > current node → go right
- Repeat recursively until empty spot found → place node there

### Search

- Start at root
- If value == current node → found! return True
- If value < current node → go left
- If value > current node → go right
- If None reached → not found, return False

---

## Traversals

Four ways to visit every node in a tree:

### Inorder (Left → Root → Right)

- Always produces **sorted output** for a BST
- Output: `3 5 7 10 15 20`

### Preorder (Root → Left → Right)

- Root printed first
- Useful for copying/cloning a tree
- Output: `10 5 3 7 15 20`

### Postorder (Left → Right → Root)

- Root printed last
- Useful for deleting a tree
- Output: `3 7 5 20 15 10`

### Level Order / BFS (Level by Level)

- Uses a queue instead of recursion
- Visits nodes level by level, top to bottom
- Output: `10 5 15 3 7 20`

---

## Operations

### Height

- Recursively find height of left and right subtrees
- Return `1 + max(left, right)` at each node
- Base case: None → return 0

```
height of tree above = 3
```

### Count Nodes

- Recursively count left + right + 1 (self)
- Base case: None → return 0

```
count of tree above = 6
```

### Delete (3 Cases)

The trickiest BST operation. Three cases handled:

**Case 1 — Leaf node (no children)**

- Simply return None → parent's pointer becomes None

**Case 2 — One child**

- Return the surviving child → parent bypasses deleted node

**Case 3 — Two children**

- Find inorder successor (smallest node in right subtree)
- Copy successor's value into current node
- Delete the successor from right subtree
- Inorder successor can only be a leaf or have one right child

### Display

- Pre-order traversal with indent and L──/R── labels
- Shows tree structure visually in terminal

```
Root: 10
    L── 5
        L── 3
        R── 7
    R── 15
        R── 20
```

---

## Classic BST Problems

### Problem 1 — Find Min & Max

- **Min** → keep going left until no left child
- **Max** → keep going right until no right child
- Both O(h) where h = height of tree

### Problem 2 — Check Valid BST

- Naive approach (check only direct children) is WRONG
- Correct approach: pass min/max boundaries down recursively
- Every node must satisfy `min < node.value < max`
- Going left → max becomes current node value
- Going right → min becomes current node value

### Problem 3 — Lowest Common Ancestor (LCA)

- LCA of p and q = deepest node that is ancestor of both
- BST approach: at each node check if p and q are on same or different sides
- Both left → go left
- Both right → go right
- Split (different sides or one equals current) → current node is LCA

### Problem 4 — Level Order Level by Level

- Extension of level order traversal
- Snapshot `size = len(queue)` before each level
- Process exactly `size` nodes → that's one complete level
- Print each level as a separate list

```
[10]
[5, 15]
[3, 7, 20]
```

---

## Key Concepts & Patterns

### Recursion pattern (used everywhere)

```python
def _operation(self, node, ...):
    if node is None:        # base case
        return ...
    # do something
    left  = self._operation(node.left, ...)
    right = self._operation(node.right, ...)
    return ...              # bubble result up
```

### Delete — cut & stitch pattern

```
CUTTING  → return None / return child / overwrite value
STITCHING → node.left = self._delete(node.left, value)
             node.right = self._delete(node.right, value)
             return node   ← passes subtree back up to parent
```

### Valid BST — boundary passing pattern

```
Every node gets a (min, max) range passed down
Going left  → max tightens to current node value
Going right → min tightens to current node value
Violation   → return False immediately
```

---

## Time Complexity

| Operation | Average  | Worst (unbalanced) |
| --------- | -------- | ------------------ |
| Insert    | O(log n) | O(n)               |
| Search    | O(log n) | O(n)               |
| Delete    | O(log n) | O(n)               |
| Traversal | O(n)     | O(n)               |
| Height    | O(n)     | O(n)               |

> Worst case O(n) happens when inserting sorted data → tree becomes a straight line. Balanced trees (AVL, Red-Black) fix this.

---

## Files

```
├── bst.py                                  — Node, Insert, Search
├── traversal.py                            — Inorder, Preorder, Postorder, Level Order
├── height.py                               — Height of BST
├── count_node.py                           — Count total nodes
├── delete_bst_node.py                      — Delete (all 3 cases)
├── problem1_find_min_max_in_bst.py         — Find Min & Max
├── problem2_check_if_a_tree_is_valid_bst.py — Check Valid BST
├── problem3_lowest_common_ancestor.py      — Lowest Common Ancestor
└── problem4_level_order_level_by_level.py  — Level Order Level by Level
```

---

## Language

Python 3

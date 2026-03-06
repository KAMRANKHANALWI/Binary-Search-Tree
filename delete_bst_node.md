## Delete `3` (Case 1 — leaf)

```
CALL STACK GROWING DOWN          RETURNING UP
════════════════════════════════════════════════

→ delete(3) called
  self.root = _delete(10, 3)
  │
  ├─ CALL 1: _delete(node=10, value=3)
  │   3 < 10 → go left
  │   node.left = _delete(node.left, 3) ← WAITING
  │   │
  │   ├─ CALL 2: _delete(node=5, value=3)
  │   │   3 < 5 → go left
  │   │   node.left = _delete(node.left, 3) ← WAITING
  │   │   │
  │   │   ├─ CALL 3: _delete(node=3, value=3)
  │   │   │   FOUND! leaf → Case 1
  │   │   │   ✂️ return None
  │   │   │
  │   │   ◄── node.left = None   🧵 STITCH (5 loses left)
  │   │       return node(5)
  │   │
  │   ◄── node.left = node(5)    🧵 STITCH (10 reconnects to 5)
  │       return node(10)
  │
  self.root = node(10) ✅

BEFORE          AFTER
   10              10
  /  \            /  \
 5    15          5   15
/ \     \          \    \
3  7    20          7   20
```

---

## Delete `15` (Case 2 — one child)

```
CALL STACK GROWING DOWN          RETURNING UP
════════════════════════════════════════════════

→ delete(15) called
  self.root = _delete(10, 15)
  │
  ├─ CALL 1: _delete(node=10, value=15)
  │   15 > 10 → go right
  │   node.right = _delete(node.right, 15) ← WAITING
  │   │
  │   ├─ CALL 2: _delete(node=15, value=15)
  │   │   FOUND! left is None → Case 2
  │   │   ✂️ return node.right → return node(20)
  │   │
  │   ◄── node.right = node(20)  🧵 STITCH (10 skips 15, points to 20)
  │       return node(10)
  │
  self.root = node(10) ✅

BEFORE          AFTER
   10              10
  /  \            /  \
 5    15          5   20
/ \     \        / \
3  7    20      3   7
```

---

## Delete `5` (Case 3 — two children)

```
CALL STACK GROWING DOWN               RETURNING UP
════════════════════════════════════════════════════

→ delete(5) called
  self.root = _delete(10, 5)
  │
  ├─ CALL 1: _delete(node=10, value=5)
  │   5 < 10 → go left
  │   node.left = _delete(node.left, 5) ← WAITING
  │   │
  │   ├─ CALL 2: _delete(node=5, value=5)
  │   │   FOUND! has two children → Case 3
  │   │   │
  │   │   ├─ _min_node(node.right)
  │   │   │   → go right to 7
  │   │   │   → 7 has no left child
  │   │   │   → successor = 7 ✅
  │   │   │
  │   │   ├─ node.value = 7  ✂️ SOFT CUT (5 becomes 7)
  │   │   │
  │   │   ├─ node.right = _delete(node.right, 7) ← WAITING
  │   │   │   │
  │   │   │   ├─ CALL 3: _delete(node=7, value=7)
  │   │   │   │   FOUND! leaf → Case 1
  │   │   │   │   ✂️ return None
  │   │   │   │
  │   │   ◄── node.right = None  🧵 STITCH (7 loses duplicate)
  │   │       return node(7→now value is 7, right=None)
  │   │
  │   ◄── node.left = node(7)    🧵 STITCH (10 reconnects to updated subtree)
  │       return node(10)
  │
  self.root = node(10) ✅

BEFORE          AFTER
   10              10
  /  \            /  \
 5    15          7   15
/ \     \        /      \
3  7    20      3       20
```

---

## One Cheatsheet to rule them all

```
┌─────────────────────────────────────────────────────┐
│                   _delete() ROLES                   │
├─────────────────┬───────────────────────────────────┤
│ NAVIGATION      │ value < node → go left            │
│                 │ value > node → go right           │
├─────────────────┼───────────────────────────────────┤
│ CUTTING         │ Case 1 → return None              │
│                 │ Case 2 → return surviving child   │
│                 │ Case 3 → overwrite value          │
├─────────────────┼───────────────────────────────────┤
│ STITCHING       │ node.left  = (what came back)     │
│                 │ node.right = (what came back)     │
├─────────────────┼───────────────────────────────────┤
│ PASSING BACK UP │ return node (every time)          │
└─────────────────┴───────────────────────────────────┘
```

That's the complete picture. Every call, every cut, every stitch. 
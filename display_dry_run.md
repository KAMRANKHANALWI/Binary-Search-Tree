## Dry Run — `display()` on tree with `[10, 5, 15, 3, 7, 20, 14]`

## Code:

```
def display(self):
        self._display(self.root, "", "Root: ")

def _display(self, node, indent, label):
    if node is None:
        return
    print(indent + label + str(node.value))
    if node.left or node.right:
        self._display(node.left, indent + "    ", "L── ")
        self._display(node.right, indent + "    ", "R── ")
```

```
        10
       /  \
      5    15
     / \   / \
    3   7 14  20
```

---

## The Call Stack — Full Picture

```
display() called
└── _display(node=10, indent="", label="Root: ")
```

---

### Call 1: `_display(node=10, indent="", label="Root: ")`

```
STACK: [Call1: _display(10)]

print("" + "Root: " + "10")
OUTPUT SO FAR:
Root: 10

node 10 has children → recurse left first
```

---

### Call 2: `_display(node=5, indent="    ", label="L── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)]

print("    " + "L── " + "5")
OUTPUT SO FAR:
Root: 10
    L── 5

node 5 has children → recurse left first
```

---

### Call 3: `_display(node=3, indent="        ", label="L── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)  WAITING...
        Call3: _display(3)]

print("        " + "L── " + "3")
OUTPUT SO FAR:
Root: 10
    L── 5
        L── 3

node 3 has NO children → recurse anyway (hits None twice)
```

---

### Call 4: `_display(node=None, ...)`

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)  WAITING...
        Call3: _display(3)  WAITING...
        Call4: _display(None)]

node is None → return ✅ pops off
```

### Call 5: `_display(node=None, ...)`

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)  WAITING...
        Call3: _display(3)  WAITING...
        Call5: _display(None)]

node is None → return ✅ pops off
```

### Call 3 finishes:

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)  WAITING...]
        Call3 done ✅ pops off
```

---

### Call 6: `_display(node=7, indent="        ", label="R── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call2: _display(5)  WAITING...
        Call6: _display(7)]

print("        " + "R── " + "7")
OUTPUT SO FAR:
Root: 10
    L── 5
        L── 3
        R── 7

node 7 has NO children → both recurse calls hit None → return
Call6 done ✅ pops off
```

### Call 2 finishes:

```
STACK: [Call1: _display(10) WAITING...]
        Call2 done ✅ pops off

# entire LEFT side of 10 is printed!
```

---

### Call 7: `_display(node=15, indent="    ", label="R── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call7: _display(15)]

print("    " + "R── " + "15")
OUTPUT SO FAR:
Root: 10
    L── 5
        L── 3
        R── 7
    R── 15

node 15 has children → recurse left first
```

---

### Call 8: `_display(node=14, indent="        ", label="L── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call7: _display(15) WAITING...
        Call8: _display(14)]

print("        " + "L── " + "14")
OUTPUT SO FAR:
Root: 10
    L── 5
        L── 3
        R── 7
    R── 15
        L── 14

node 14 has NO children → both None calls return
Call8 done ✅ pops off
```

---

### Call 9: `_display(node=20, indent="        ", label="R── ")`

```
STACK: [Call1: _display(10) WAITING...
        Call7: _display(15) WAITING...
        Call9: _display(20)]

print("        " + "R── " + "20")
OUTPUT SO FAR:
Root: 10
    L── 5
        L── 3
        R── 7
    R── 15
        L── 14
        R── 20

node 20 has NO children → both None calls return
Call9 done ✅ pops off
```

### Call 7 finishes:

```
STACK: [Call1: _display(10) WAITING...]
        Call7 done ✅ pops off
```

### Call 1 finishes:

```
STACK: []
Call1 done ✅ pops off — entire tree printed!
```

---

## Full Stack Timeline — visual

```
         STACK GROWS DOWN →              PRINTS
         ─────────────────────────────────────────
[C1: 10]                               Root: 10
[C1: 10][C2: 5]                            L── 5
[C1: 10][C2: 5][C3: 3]                         L── 3
[C1: 10][C2: 5][C3: 3][C4: None] → pop
[C1: 10][C2: 5][C3: 3][C5: None] → pop
[C1: 10][C2: 5] ← C3 done
[C1: 10][C2: 5][C6: 7]                         R── 7
[C1: 10][C2: 5] ← C6 done
[C1: 10] ← C2 done
[C1: 10][C7: 15]                           R── 15
[C1: 10][C7: 15][C8: 14]                       L── 14
[C1: 10][C7: 15] ← C8 done
[C1: 10][C7: 15][C9: 20]                       R── 20
[C1: 10][C7: 15] ← C9 done
[C1: 10] ← C7 done
[] ← C1 done ✅
```

---

## Final output

```
Root: 10
    L── 5
        L── 3
        R── 7
    R── 15
        L── 14
        R── 20
```

---

## The key insight

`display()` is secretly just **Pre-Order traversal** (Root → Left → Right) with extra indent and label arguments passed along. That's why root prints first, then left subtree fully, then right subtree fully. Every tree traversal follows this same stack pattern — go deep, come back up, go deep again. 
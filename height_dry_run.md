## Dry Run — `height()` on our tree

```
        10
       /  \
      5    15
     / \     \
    3   7     20
```

---

## Recursion Stack — Step by Step

I'll show the stack growing (calls being added) and shrinking (calls returning).

---

**Call `height(10)` → calls `_height(10)`**
```
Stack: [_height(10)]
  → needs left and right first, so calls _height(5)
```

**`_height(10)` calls `_height(5)`**
```
Stack: [_height(10), _height(5)]
  → needs left and right first, so calls _height(3)
```

**`_height(5)` calls `_height(3)`**
```
Stack: [_height(10), _height(5), _height(3)]
  → needs left and right first, so calls _height(None)
```

**`_height(3)` calls `_height(None)` — LEFT**
```
Stack: [_height(10), _height(5), _height(3), _height(None)]
  node is None → return 0 ✅ → pops off stack
```

**`_height(3)` calls `_height(None)` — RIGHT**
```
Stack: [_height(10), _height(5), _height(3), _height(None)]
  node is None → return 0 ✅ → pops off stack
```

**`_height(3)` now has both answers**
```
left = 0, right = 0
return 1 + max(0, 0) = 1 ✅ → pops off stack
```

---

**Back in `_height(5)` — left done, now calls `_height(7)`**
```
Stack: [_height(10), _height(5), _height(7)]
  → needs left and right, calls _height(None) twice
```

**`_height(7)` calls `_height(None)` — LEFT**
```
Stack: [_height(10), _height(5), _height(7), _height(None)]
  node is None → return 0 ✅ → pops off
```

**`_height(7)` calls `_height(None)` — RIGHT**
```
Stack: [_height(10), _height(5), _height(7), _height(None)]
  node is None → return 0 ✅ → pops off
```

**`_height(7)` now has both answers**
```
left = 0, right = 0
return 1 + max(0, 0) = 1 ✅ → pops off stack
```

---

**Back in `_height(5)` — both left and right done!**
```
left  = _height(3) = 1
right = _height(7) = 1
return 1 + max(1, 1) = 2 ✅ → pops off stack
```

---

**Back in `_height(10)` — left done, now calls `_height(15)`**
```
Stack: [_height(10), _height(15)]
  → calls _height(None) for left, _height(20) for right
```

**`_height(15)` calls `_height(None)` — LEFT**
```
Stack: [_height(10), _height(15), _height(None)]
  node is None → return 0 ✅ → pops off
```

**`_height(15)` calls `_height(20)` — RIGHT**
```
Stack: [_height(10), _height(15), _height(20)]
  → calls _height(None) twice
  both return 0
  return 1 + max(0,0) = 1 ✅ → pops off
```

**`_height(15)` now has both answers**
```
left  = 0
right = _height(20) = 1
return 1 + max(0, 1) = 2 ✅ → pops off stack
```

---

**Back in `_height(10)` — both left and right done!**
```
left  = _height(5)  = 2
right = _height(15) = 2
return 1 + max(2, 2) = 3 ✅ → pops off stack
```

---

## Final Answer: `3` ✅

---

## Summary Table

| Call | left | right | returns |
|---|---|---|---|
| `_height(3)` | 0 | 0 | 1 |
| `_height(7)` | 0 | 0 | 1 |
| `_height(5)` | 1 | 1 | 2 |
| `_height(20)` | 0 | 0 | 1 |
| `_height(15)` | 0 | 1 | 2 |
| `_height(10)` | 2 | 2 | **3** |

---

## The Golden Pattern

Every recursive call:
1. Goes **all the way down** to `None` first
2. Then **bubbles back up** returning values
3. Parent uses children's return values to compute its own

The stack grows going **down**, shrinks coming **back up**. 


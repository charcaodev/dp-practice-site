from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."
TREE_OUT = "Return the root of the resulting tree; it is shown in level order."

# ---------- local helpers ----------
def ins_list(vals):
    """BST (level-order list) built by inserting vals in order (iterative; equal values go right)."""
    root = None
    for v in vals:
        if root is None: root = TreeNode(v); continue
        t = root
        while True:
            if v < t.val:
                if t.left is None: t.left = TreeNode(v); break
                t = t.left
            else:
                if t.right is None: t.right = TreeNode(v); break
                t = t.right
    return tlist(root)

def preorder(a):
    out, st = [], [troot(a)]
    while st:
        n = st.pop()
        if n is None: continue
        out.append(n.val); st.append(n.right); st.append(n.left)
    return out

def allvals(a):
    return [v for v in a if v is not None]

def height(a):
    def h(nd): return 0 if nd is None else 1 + max(h(nd[1]), h(nd[2]))
    return h(build(a))

# ---------------- 230 ----------------
def kth(a, k):
    st, n = [], troot(a)
    while True:
        while n: st.append(n); n = n.left
        n = st.pop(); k -= 1
        if k == 0: return n.val
        n = n.right
def kth_b(a, k): return sorted(allvals(a))[k - 1]
def g230():
    a = rbst(ri(1, 12), 0, 30); return [a, ri(1, len(allvals(a)))]
check(kth, kth_b, g230)
def c230(n, lo, hi):
    a = rbst(n, lo, hi); return [a, ri(1, n)]
P(230, "kthSmallest", [["root", "TreeNode"], ["k", "number"]], "number",
f"""`root` is a binary search tree. Return the `k`-th smallest value stored in it (counting from 1).

{TREE_NOTE}

Constraints: 1 ≤ k ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁴.""", kth,
 [[[3, 1, 4, None, 2], 1], [[5, 3, 6, 2, 4, None, None, 1], 3], [[7], 1],
  [ins_list(range(1, 150)), 149], [ins_list(range(150, 0, -1)), 1]]
 + [c230(ri(1, 150), 0, 10000) for _ in range(5)] + [c230(1500, 0, 10000)])

# ---------------- 255 ----------------
def vpre(p):
    st, low = [], -1
    for v in p:
        if v < low: return False
        while st and st[-1] < v: low = st.pop()
        st.append(v)
    return True
def vpre_b(p): return preorder(ins_list(p)) == p
def g255():
    n = ri(1, 8)
    if R.random() < .5: return [preorder(rbst(n, 1, 12))]
    return [R.sample(range(1, 13), n)]
check(vpre, vpre_b, g255, 500)
def bad255(n):
    p = preorder(rbst(n, 1, 100000))
    while vpre(p):
        i, j = ri(0, n - 1), ri(0, n - 1); p[i], p[j] = p[j], p[i]
    return [p]
P(255, "verifyPreorder", [["preorder", "number[]"]], "boolean",
"""You are given an array of distinct integers. Return whether it could be the preorder traversal (node, then left subtree, then right subtree) of some binary search tree.

Constraints: 1 ≤ preorder.length ≤ 3000, 1 ≤ preorder[i] ≤ 10⁵, all values distinct.""", vpre,
 [[[5, 2, 1, 3, 6]], [[5, 2, 6, 1, 3]], [[1]], [[3, 1, 2]], [[2, 3, 1]], [list(range(1, 200))], [list(range(200, 0, -1))]]
 + [[preorder(rbst(ri(2, 150), 1, 100000))] for _ in range(3)] + [bad255(ri(3, 150)) for _ in range(3)]
 + [[preorder(rbst(3000, 1, 100000))], bad255(3000)])

# ---------------- 270 ----------------
def closest(a, t):
    n, best = troot(a), None
    while n:
        if best is None or (abs(n.val - t), n.val) < (abs(best - t), best): best = n.val
        n = n.left if t < n.val else n.right
    return best
def closest_b(a, t): return min(allvals(a), key=lambda v: (abs(v - t), v))
def tgt(lo, hi): return ri(lo, hi) + R.choice([0, 0.25, 0.5, 0.75])
check(closest, closest_b, lambda: [rbst(ri(1, 12), 0, 30), tgt(-3, 32)], 500)
P(270, "closestValue", [["root", "TreeNode"], ["target", "number"]], "number",
f"""`root` is a binary search tree with distinct values and `target` is a real number. Return the value in the tree closest to `target`. If two values are equally close, return the smaller one.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁵, −10 ≤ target ≤ 10⁵ + 10, target is a multiple of 0.25.""", closest,
 [[[4, 2, 5, 1, 3], 3.75], [[4, 2, 5, 1, 3], 3.5], [[1], 4.25], [[10, 5, 15], 12.5], [[10, 5, 15], -10]]
 + [[rbst(ri(1, 150), 0, 100000), tgt(-10, 100010)] for _ in range(5)] + [[rbst(1500, 0, 100000), tgt(0, 100000)]])

# ---------------- 272 ----------------
def closestk(a, t, k):
    s = []
    def ino(n):
        if n: ino(n.left); s.append(n.val); ino(n.right)
    ino(troot(a))
    win = deque()
    for v in s:
        if len(win) < k: win.append(v)
        elif abs(v - t) < abs(win[0] - t): win.popleft(); win.append(v)
        else: break
    return list(win)
def closestk_b(a, t, k): return sorted(sorted(allvals(a), key=lambda v: abs(v - t))[:k])
def tq(lo, hi): return ri(lo, hi) + R.choice([0.25, 0.75])
def g272():
    a = rbst(ri(1, 12), 0, 30); return [a, tq(-3, 32), ri(1, len(allvals(a)))]
check(lambda a, t, k: sorted(closestk(a, t, k)), closestk_b, g272, 500)
def c272(n, lo, hi):
    return [rbst(n, lo, hi), tq(lo - 5, hi + 5), ri(1, n)]
P(272, "closestKValues", [["root", "TreeNode"], ["target", "number"], ["k", "number"]], "number[]",
f"""`root` is a binary search tree with distinct values, `target` is a real number and `k` is at most the number of nodes. Return the `k` values in the tree closest to `target`, in any order. The test data guarantees that this set of `k` values is unique (no ties at the boundary).

{TREE_NOTE}

Constraints: 1 ≤ k ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁵, target = (an integer) + 0.25 or + 0.75, −5 < target < 10⁵ + 6.""", closestk,
 [[[4, 2, 5, 1, 3], 3.75, 2], [[8, 4, 12, 2, 6, 10, 14], 9.25, 3], [[1], 0.25, 1], [[8, 4, 12, 2, 6, 10, 14], 100.75, 7]]
 + [c272(ri(1, 150), 0, 100000) for _ in range(5)] + [c272(1500, 0, 100000)], cmp="sorted")

# ---------------- 285 ----------------
def succ(a, p):
    n, best = troot(a), -1
    while n:
        if n.val > p: best = n.val; n = n.left
        else: n = n.right
    return best
def succ_b(a, p):
    s = sorted(allvals(a)); i = s.index(p)
    return s[i + 1] if i + 1 < len(s) else -1
def g285():
    a = rbst(ri(1, 12), 0, 30); return [a, R.choice(allvals(a))]
check(succ, succ_b, g285, 500)
P(285, "inorderSuccessor", [["root", "TreeNode"], ["p", "number"]], "number",
f"""`root` is a binary search tree with distinct values, and `p` is the value of one of its nodes. Return the value of the node that comes right after `p` in an inorder traversal (the smallest value greater than `p`), or `-1` if `p` is the largest value.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁵, p is a value in the tree.""", succ,
 [[[2, 1, 3], 1], [[5, 3, 6, 2, 4, None, None, 1], 6], [[5, 3, 6, 2, 4, None, None, 1], 4], [[9], 9]]
 + [g285() for _ in range(2)] + [(lambda a: [a, R.choice(allvals(a))])(rbst(ri(1, 150), 0, 100000)) for _ in range(4)]
 + [(lambda a: [a, R.choice(allvals(a))])(rbst(1500, 0, 100000))])

# ---------------- 426 ----------------
def dll(a):
    head = prev = None
    def ino(n):
        nonlocal head, prev
        if not n: return
        ino(n.left)
        if prev: prev.right = n; n.left = prev
        else: head = n
        prev = n
        ino(n.right)
    ino(troot(a))
    if not head: return []
    head.left = prev; prev.right = head
    out, n = [], head
    out.append(n.val); n = n.right
    while n is not head: out.append(n.val); n = n.right
    out.append(n.val); n = n.left
    while n is not head: out.append(n.val); n = n.left
    return out
def dll_b(a):
    s = sorted(allvals(a))
    return s + s[:1] + s[1:][::-1] if s else []
check(dll, dll_b, lambda: [rbst(ri(1, 12), -20, 20) if R.random() < .9 else []])
P(426, "treeToDoublyList", [["root", "TreeNode"]], "number[]",
f"""`root` is a binary search tree with distinct values. Rearrange its nodes, without creating new ones, into a sorted circular doubly linked list: each node's `left` points to its predecessor and `right` to its successor, the smallest node's `left` points to the largest node and the largest node's `right` points to the smallest. The head of the list is the smallest node.

Since the judge cannot read a circular list directly, return a list of values: start at the head and follow `right` pointers, recording each value until you are back at the head (`n` values); then start at the head again and follow `left` pointers in the same way (`n` more values). For an empty tree return `[]`.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1200, −1000 ≤ val ≤ 1000.""", dll,
 [[[4, 2, 5, 1, 3]], [[2, 1, 3]], [[]], [[7]], [ins_list(range(-60, 60))]]
 + [[rbst(ri(1, 120), -1000, 1000)] for _ in range(4)] + [[rbst(1200, -1000, 1000)]])

# ---------------- 450 ----------------
def delnode(a, key):
    def d(n, key):
        if not n: return None
        if key < n.val: n.left = d(n.left, key); return n
        if key > n.val: n.right = d(n.right, key); return n
        if not n.left: return n.right
        if not n.right: return n.left
        s = n.right
        while s.left: s = s.left
        n.val = s.val; n.right = d(n.right, s.val); return n
    return tlist(d(troot(a), key))
def delnode_b(a, key):
    # independent: nested lists, physically move the successor node
    root = build(a)
    def find(t, par, side):
        while t and t[0] != key:
            par, side = t, (1 if key < t[0] else 2); t = t[side]
        return t, par, side
    t, par, side = find(root, None, 0)
    if t is None: return a if a else []
    if t[1] and t[2]:
        sp, s = t, t[2]
        while s[1]: sp, s = s, s[1]
        if sp is t: sp[2] = s[2]
        else: sp[1] = s[2]
        s[1], s[2] = t[1], t[2]
        rep = s
    else: rep = t[1] or t[2]
    if par is None: root = rep
    else: par[side] = rep
    out, q = [], deque([root])
    while q:
        x = q.popleft()
        if x is None: out.append(None); continue
        out.append(x[0]); q.append(x[1]); q.append(x[2])
    while out and out[-1] is None: out.pop()
    return out
def g450():
    a = rbst(ri(1, 12), 0, 20); return [a, ri(-1, 21)]
check(delnode, delnode_b, g450, 600)
def c450(n, lo, hi):
    a = rbst(n, lo, hi); return [a, R.choice(allvals(a)) if R.random() < .8 else ri(lo, hi)]
P(450, "deleteNode", [["root", "TreeNode"], ["key", "number"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Remove the node whose value is `key` (if there is none, leave the tree unchanged) using exactly this rule:

- If the node has no children, remove it.
- If it has one child, that child takes the node's place.
- If it has two children, find its inorder successor `s` (the leftmost node of its right subtree). Copy `s`'s value into the node, then remove `s` from the right subtree; `s` has no left child, so its right child (possibly `null`) takes `s`'s place.

{TREE_NOTE} {TREE_OUT}

Constraints: 0 ≤ nodes ≤ 800, 0 ≤ val ≤ 10⁵, 0 ≤ key ≤ 10⁵.""", delnode,
 [[[5, 3, 6, 2, 4, None, 7], 3], [[5, 3, 6, 2, 4, None, 7], 0], [[], 0],
  [[8, 4, 12, 2, 6, 10, 14, None, None, None, None, 9, 11], 8], [[1], 1], [[2, 1], 2]]
 + [c450(ri(1, 120), 0, 100000) for _ in range(5)] + [c450(800, 0, 100000)])

# ---------------- 501 ----------------
def mode(a):
    best, cnt, prev, out = 0, 0, None, []
    def ino(n):
        nonlocal best, cnt, prev, out
        if not n: return
        ino(n.left)
        cnt = cnt + 1 if n.val == prev else 1; prev = n.val
        if cnt > best: best = cnt; out = [n.val]
        elif cnt == best: out.append(n.val)
        ino(n.right)
    ino(troot(a)); return out
def mode_b(a):
    c = Counter(allvals(a)); m = max(c.values())
    return sorted(v for v in c if c[v] == m)
def dupbst(n, lo, hi): return ins_list(arr(n, lo, hi))
check(lambda a: sorted(mode(a)), mode_b, lambda: [dupbst(ri(1, 12), 0, 5)])
big501 = dupbst(3000, -500, 500)
assert height(big501) <= 1000
P(501, "findMode", [["root", "TreeNode"]], "number[]",
f"""`root` is a binary search tree that may contain repeated values: every value in a node's left subtree is less than or equal to the node's value, and every value in its right subtree is greater than or equal to it. Return all values that occur most often (the modes), in any order.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 3000, −10⁵ ≤ val ≤ 10⁵.""", mode,
 [[[2, 1, 2, None, None, None, 2]], [[4, 2, 6, 1, 3, 5, 7]], [[0]], [ins_list([3, 1, 3, 1, 5])]]
 + [[dupbst(ri(1, 150), -20, 20)] for _ in range(3)] + [[rbst(ri(1, 150), -100000, 100000)]]
 + [[dupbst(ri(1, 150), -100000, 100000)], [big501]], cmp="sorted")

# ---------------- 530 / 783 ----------------
def mindiff(a):
    best, prev = float("inf"), None
    st, n = [], troot(a)
    while st or n:
        while n: st.append(n); n = n.left
        n = st.pop()
        if prev is not None: best = min(best, n.val - prev)
        prev = n.val; n = n.right
    return best
def mindiff_b(a):
    v = allvals(a); return min(abs(x - y) for x, y in combinations(v, 2))
check(mindiff, mindiff_b, lambda: [rbst(ri(2, 12), 0, 50)])
P(530, "getMinimumDifference", [["root", "TreeNode"]], "number",
f"""`root` is a binary search tree with distinct values and at least two nodes. Return the smallest absolute difference between the values of any two different nodes.

{TREE_NOTE}

Constraints: 2 ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁵.""", mindiff,
 [[[4, 2, 6, 1, 3]], [[1, 0, 48, None, None, 12, 49]], [[10, 3]], [ins_list(range(0, 1000, 7))]]
 + [[rbst(ri(2, 150), 0, 100000)] for _ in range(5)] + [[rbst(1500, 0, 100000)]])
P(783, "minDiffInBST", [["root", "TreeNode"]], "number",
f"""Given a binary search tree with distinct values and at least two nodes, return the minimum difference between the values of any two different nodes.

{TREE_NOTE}

Constraints: 2 ≤ nodes ≤ 100, 0 ≤ val ≤ 10⁵.""", mindiff,
 [[[5, 2, 9, 1]], [[50, 20, 80, 10, 30, 70, 90]], [[0, None, 100000]]]
 + [[rbst(ri(2, 100), 0, 100000)] for _ in range(5)] + [[rbst(100, 0, 150)], [ins_list(range(100, 0, -1))]])

# ---------------- 538 ----------------
def greater(a):
    s = 0
    def f(n):
        nonlocal s
        if not n: return
        f(n.right); s += n.val; n.val = s; f(n.left)
    r = troot(a); f(r); return tlist(r)
def greater_b(a):
    v = allvals(a); return [None if x is None else sum(y for y in v if y >= x) for x in a]
check(greater, greater_b, lambda: [rbst(ri(1, 12), -20, 20) if R.random() < .9 else []])
P(538, "convertBST", [["root", "TreeNode"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Change every node's value to the sum of its original value and all original values in the tree that are greater than it. Keep the tree's shape and return its root.

{TREE_NOTE} {TREE_OUT}

Constraints: 0 ≤ nodes ≤ 800, −10⁴ ≤ val ≤ 10⁴.""", greater,
 [[[4, 2, 6, 1, 3, 5, 7]], [[0, None, 1]], [[]], [[-5, -8, 3]]]
 + [[rbst(ri(1, 120), -10000, 10000)] for _ in range(5)] + [[rbst(800, -10000, 10000)]])

# ---------------- 653 ----------------
def twosum(a, k):
    seen, st = set(), [troot(a)]
    while st:
        n = st.pop()
        if not n: continue
        if k - n.val in seen: return True
        seen.add(n.val); st.append(n.left); st.append(n.right)
    return False
def twosum_b(a, k): return any(x + y == k for x, y in combinations(allvals(a), 2))
check(twosum, twosum_b, lambda: [rbst(ri(1, 12), -15, 15), ri(-30, 30)], 500)
def c653(n, lo, hi, hit):
    a = rbst(n, lo, hi); v = allvals(a)
    return [a, sum(R.sample(v, 2)) if hit and n > 1 else ri(2 * lo, 2 * hi)]
P(653, "findTarget", [["root", "TreeNode"], ["k", "number"]], "boolean",
f"""`root` is a binary search tree with distinct values. Return whether two different nodes have values that add up to exactly `k`.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1500, −10⁴ ≤ val ≤ 10⁴, −10⁵ ≤ k ≤ 10⁵.""", twosum,
 [[[5, 3, 6, 2, 4, None, 7], 9], [[5, 3, 6, 2, 4, None, 7], 28], [[1], 2], [[2, 1, 3], 4], [[2, 1, 3], 6]]
 + [c653(ri(1, 150), -10000, 10000, i % 2) for i in range(5)] + [c653(1500, -10000, 10000, 1), [rbst(1500, 0, 10000), -1]])

# ---------------- 669 ----------------
def trim(a, lo, hi):
    def t(n):
        if not n: return None
        if n.val < lo: return t(n.right)
        if n.val > hi: return t(n.left)
        n.left = t(n.left); n.right = t(n.right); return n
    return tlist(t(troot(a)))
def trim_b(a, lo, hi): return ins_list([v for v in preorder(a) if lo <= v <= hi])
def g669():
    x, y = sorted([ri(-2, 32), ri(-2, 32)]); return [rbst(ri(1, 12), 0, 30), x, y]
check(trim, trim_b, g669, 500)
def c669(n, top):
    x, y = sorted([ri(0, top), ri(0, top)]); return [rbst(n, 0, top), x, y]
P(669, "trimBST", [["root", "TreeNode"], ["low", "number"], ["high", "number"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Remove every node whose value lies outside `[low, high]`, keeping the relative structure of the remaining nodes: if a kept node had a kept ancestor, its nearest kept ancestor becomes its parent, on the same side as before. The result is unique. Return its root (`null` if nothing is left).

{TREE_NOTE} {TREE_OUT}

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ val ≤ 10⁵, 0 ≤ low ≤ high ≤ 10⁵.""", trim,
 [[[1, 0, 2], 1, 2], [[3, 0, 4, None, 2, None, None, 1], 1, 3], [[5], 6, 9], [[5, 2, 8], 0, 100000]]
 + [c669(ri(1, 120), 100000) for _ in range(5)] + [c669(1000, 100000)])

# ---------------- 700 ----------------
def search(a, val):
    n = troot(a)
    while n and n.val != val: n = n.left if val < n.val else n.right
    return tlist(n)
def search_b(a, val):
    q = deque([troot(a)])
    while q:
        n = q.popleft()
        if not n: continue
        if n.val == val: return tlist(n)
        q.append(n.left); q.append(n.right)
    return []
check(search, search_b, lambda: [rbst(ri(1, 12), 0, 20), ri(-1, 21)], 500)
def c700(n, top):
    a = rbst(n, 1, top); return [a, R.choice(allvals(a)) if R.random() < .8 else ri(1, top)]
P(700, "searchBST", [["root", "TreeNode"], ["val", "number"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Find the node whose value is `val` and return it, which means returning the whole subtree rooted there. Return `null` if no node has that value.

{TREE_NOTE} The returned subtree is shown in level order.

Constraints: 1 ≤ nodes ≤ 1000, 1 ≤ val ≤ 10⁷ for nodes and for `val`.""", search,
 [[[4, 2, 7, 1, 3], 2], [[4, 2, 7, 1, 3], 5], [[9], 9], [[4, 2, 7, 1, 3], 4]]
 + [c700(ri(1, 150), 10**7) for _ in range(5)] + [c700(1000, 10**7)])

# ---------------- 701 ----------------
def insert(a, val):
    r = troot(a)
    if not r: return [val]
    n = r
    while True:
        if val < n.val:
            if not n.left: n.left = TreeNode(val); break
            n = n.left
        else:
            if not n.right: n.right = TreeNode(val); break
            n = n.right
    return tlist(r)
def insert_b(a, val): return ins_list(preorder(a) + [val])
def g701():
    v = R.sample(range(0, 25), ri(1, 12)); a = ins_list(v[1:]) if len(v) > 1 and R.random() < .95 else []
    return [a, v[0]]
check(insert, insert_b, g701, 500)
def c701(n, top):
    v = R.sample(range(0, top + 1), n + 1); R.shuffle(v); return [ins_list(v[1:]), v[0]]
P(701, "insertIntoBST", [["root", "TreeNode"], ["val", "number"]], "TreeNode",
f"""`root` is a binary search tree with distinct values, and `val` is not in the tree. Insert `val` as a new leaf: start at the root, go left when `val` is smaller than the current node and right when it is larger, and attach the new node at the first missing child you reach. Return the root (for an empty tree, the new node is the root).

{TREE_NOTE} {TREE_OUT}

Constraints: 0 ≤ nodes ≤ 900, 0 ≤ val ≤ 10⁸ for nodes and for `val`, `val` does not occur in the tree.""", insert,
 [[[4, 2, 7, 1, 3], 5], [[40, 20, 60, 10, 30, 50, 70], 25], [[], 5], [[10], 3]]
 + [c701(ri(1, 120), 10**8) for _ in range(5)] + [c701(900, 10**8)])

# ---------------- 776 ----------------
def split(a, target):
    def sp(n):
        if not n: return None, None
        if n.val <= target:
            l, r = sp(n.right); n.right = l; return n, r
        l, r = sp(n.left); n.left = r; return l, n
    s, b = sp(troot(a))
    return tlist(TreeNode(-1, s, b))
def split_b(a, target):
    p = preorder(a)
    s, b = troot(ins_list([v for v in p if v <= target])), troot(ins_list([v for v in p if v > target]))
    return tlist(TreeNode(-1, s, b))
check(split, split_b, lambda: [rbst(ri(1, 12), 0, 30) if R.random() < .95 else [], ri(-2, 32)], 500)
P(776, "splitBST", [["root", "TreeNode"], ["target", "number"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Split it into two binary search trees: one holding every node with value `≤ target`, the other holding every node with value `> target`. Reuse the existing nodes and keep as much structure as possible: if a node and its original parent end up in the same tree, that parent must still be its parent. (In general, each node's new parent is its nearest original ancestor that landed in the same tree, on the same side.) Either tree may be empty.

Because the judge reads a single tree, return a new node with value `-1` whose left child is the root of the `≤ target` tree and whose right child is the root of the `> target` tree.

{TREE_NOTE} {TREE_OUT}

Constraints: 0 ≤ nodes ≤ 900, 0 ≤ val ≤ 10⁶, 0 ≤ target ≤ 10⁶.""", split,
 [[[4, 2, 6, 1, 3, 5, 7], 2], [[1], 1], [[8, 3, 10, 1, 6, None, 14, None, None, 4, 7, 13], 6], [[], 5], [[5, 3, 8], 0]]
 + [[rbst(ri(1, 120), 0, 10**6), ri(0, 10**6)] for _ in range(5)] + [[rbst(900, 0, 10**6), ri(0, 10**6)]])

# ---------------- 897 ----------------
def incr(a):
    dummy = TreeNode(0); tail = dummy
    def ino(n):
        nonlocal tail
        if not n: return
        ino(n.left); n.left = None; tail.right = n; tail = n; ino(n.right)
    ino(troot(a)); return tlist(dummy.right)
def incr_b(a):
    s = sorted(allvals(a)); out = []
    for i, v in enumerate(s): out += [v] if i == 0 else [None, v]
    return out
check(incr, incr_b, lambda: [rbst(ri(1, 12), 0, 30)])
P(897, "increasingBST", [["root", "TreeNode"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Rearrange it so that the smallest node becomes the root and every node has no left child and only a right child, which is the next node in sorted order. Return the new root.

{TREE_NOTE} {TREE_OUT}

Constraints: 1 ≤ nodes ≤ 800, 0 ≤ val ≤ 1000.""", incr,
 [[[5, 3, 6, 2, 4, None, 8, 1, None, None, None, 7, 9]], [[5, 1, 7]], [[3]], [ins_list(range(50, 0, -1))]]
 + [[rbst(ri(1, 120), 0, 1000)] for _ in range(5)] + [[rbst(800, 0, 1000)]])

dump(__file__)

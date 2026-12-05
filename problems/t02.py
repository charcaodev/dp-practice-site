from pk import *

TNOTE = "Trees are `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

def dtree(n, lo, hi):
    """random tree shape with distinct values"""
    t = rtree(n, lo, hi)
    vals = R.sample(range(lo, hi + 1), sum(v is not None for v in t))
    it = iter(vals)
    return [None if v is None else next(it) for v in t]

def chain(n, lo, hi, side=None):
    root = cur = TreeNode(ri(lo, hi))
    for _ in range(n - 1):
        nd = TreeNode(ri(lo, hi))
        s = side or R.choice("lr")
        if s == "l": cur.left = nd
        else: cur.right = nd
        cur = nd
    return tlist(root)

def levels(a):
    r = troot(a); out = []
    q = [r] if r else []
    while q:
        out.append([n.val for n in q])
        q = [c for n in q for c in (n.left, n.right) if c]
    return out

def dfslevels(a):
    out = []
    def f(nd, d):
        if not nd: return
        if d == len(out): out.append([])
        out[d].append(nd[0]); f(nd[1], d + 1); f(nd[2], d + 1)
    f(build(a), 0); return out

def rtrees(k, nmax, lo, hi):
    return [[rtree(ri(1, nmax), lo, hi)] for _ in range(k)]

# ---------------- 429 N-ary Tree Level Order Traversal ----------------
def nary_gen(n, lo, hi):
    par = [-1] + [ri(0, i - 1) for i in range(1, n)]
    lab = [0] + R.sample(range(1, n), n - 1)
    ch = [[] for _ in range(n)]
    for i in range(1, n): ch[lab[par[i]]].append(lab[i])
    return [ch, arr(n, lo, hi)]

def naryLevel(children, vals):
    out, q = [], [0]
    while q:
        out.append([vals[u] for u in q])
        q = [v for u in q for v in children[u]]
    return out
def naryBrute(children, vals):
    out = []
    def f(u, d):
        if d == len(out): out.append([])
        out[d].append(vals[u])
        for v in children[u]: f(v, d + 1)
    f(0, 0); return out
check(naryLevel, naryBrute, lambda: nary_gen(ri(1, 12), 0, 9))
P(429, "levelOrder", [["children", "number[][]"], ["vals", "number[]"]], "number[][]",
"""A rooted tree has nodes `0` to `n - 1` with root `0`. Each node may have any number of children: `children[i]` lists the children of node `i` from left to right, and `vals[i]` is the value stored in node `i`.

Return the values level by level: the first list holds the root's value, the next list the values of its children from left to right, and so on, with each level read left to right.

Constraints: 1 ≤ n ≤ 1500, children describe a valid tree rooted at 0, 0 ≤ vals[i] ≤ 10⁴.""", naryLevel,
 [[[[1, 2, 3], [4, 5], [], [6], [], [], []], [1, 3, 2, 4, 5, 6, 7]], [[[]], [7]], [[[1], [2], [3], []], [5, 6, 7, 8]]]
 + [nary_gen(ri(2, 30), 0, 100) for _ in range(4)] + [nary_gen(ri(100, 300), 0, 10000) for _ in range(2)] + [nary_gen(1500, 0, 10000)])

# ---------------- 513 Find Bottom Left Tree Value ----------------
def bottomLeft(a):
    r = troot(a); q = deque([r]); ans = None
    while q:
        n = q.popleft(); ans = n.val
        if n.right: q.append(n.right)
        if n.left: q.append(n.left)
    return ans
def bottomLeftBrute(a):
    best = [-1, None]
    def f(nd, d):
        if not nd: return
        if d > best[0]: best[0], best[1] = d, nd[0]
        f(nd[1], d + 1); f(nd[2], d + 1)
    f(build(a), 0); return best[1]
check(bottomLeft, bottomLeftBrute, lambda: [rtree(ri(1, 15), 0, 20)])
P(513, "findBottomLeftValue", [["root", "TreeNode"]], "number",
"""Given a non-empty binary tree, look at its deepest level (the level farthest from the root) and return the value of the leftmost node on that level.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 1500, height ≤ 1000, −2³¹ ≤ val ≤ 2³¹ − 1.""", bottomLeft,
 [[[2, 1, 3]], [[1, 2, 3, 4, None, 5, 6, None, None, 7]], [[5]], [[1, None, 2, None, 3]], [[1, 2, 3, None, 4, 5]]]
 + rtrees(4, 120, -2**31, 2**31 - 1) + [[chain(900, -100, 100)], [rtree(1500, -10**6, 10**6)]])

# ---------------- 515 Find Largest Value in Each Tree Row ----------------
def largestValues(a):
    return [max(l) for l in levels(a)]
check(largestValues, lambda a: [max(l) for l in dfslevels(a)], lambda: [rtree(ri(1, 15), -9, 9)] if ri(0, 5) else [[]])
P(515, "largestValues", [["root", "TreeNode"]], "number[]",
"""Return a list whose `i`-th entry is the largest value on level `i` of the binary tree (the root is level 0). An empty tree gives an empty list.

""" + TNOTE + """

Constraints: 0 ≤ nodes ≤ 1500, −2³¹ ≤ val ≤ 2³¹ − 1.""", largestValues,
 [[[1, 3, 2, 5, 3, None, 9]], [[1, 2, 3]], [[]], [[-5]], [[-1, -2, -3, -4]]]
 + rtrees(4, 120, -2**31, 2**31 - 1) + [[chain(800, -1000, 1000)], [rtree(1500, -10**6, 10**6)]])

# ---------------- 545 Boundary of Binary Tree ----------------
def boundary(a):
    r = troot(a)
    leaf = lambda n: not n.left and not n.right
    if leaf(r): return [r.val]
    res = [r.val]
    n = r.left
    while n:
        if not leaf(n): res.append(n.val)
        n = n.left if n.left else n.right
    st = [r]
    while st:
        n = st.pop()
        if n is not r and leaf(n): res.append(n.val)
        if n.right: st.append(n.right)
        if n.left: st.append(n.left)
    right = []; n = r.right
    while n:
        if not leaf(n): right.append(n.val)
        n = n.right if n.right else n.left
    return res + right[::-1]
def boundaryBrute(a):
    t = build(a)
    leaf = lambda n: n[1] is None and n[2] is None
    if leaf(t): return [t[0]]
    L, M, Rr = [], [], []
    def f(n, lb, rb):
        if n is None: return
        if leaf(n): M.append(n[0]); return
        if lb: L.append(n[0])
        if rb: Rr.append(n[0])
        f(n[1], lb, rb and n[2] is None)
        f(n[2], lb and n[1] is None, rb)
    f(t[1], True, False); f(t[2], False, True)
    return [t[0]] + L + M + Rr[::-1]
check(boundary, boundaryBrute, lambda: [rtree(ri(1, 16), 0, 30)], 400)
P(545, "boundaryOfBinaryTree", [["root", "TreeNode"]], "number[]",
"""The boundary of a binary tree is the concatenation of four parts, in this order:

1. The root.
2. The left boundary: start at the root's left child (empty if there is none). Repeatedly move to the current node's left child if it has one, otherwise to its right child, until you reach a leaf. These nodes, excluding the final leaf, form the left boundary, top to bottom.
3. All leaves of the tree from left to right, not counting the root.
4. The right boundary, defined like the left boundary but starting at the root's right child and preferring right children; it is listed bottom to top, again excluding the leaf.

If the root itself is a leaf, the boundary is just the root. Return the values of the boundary nodes in this order.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 3000, −1000 ≤ val ≤ 1000.""", boundary,
 [[[1, None, 2, 3, 4]], [[1, 2, 3, 4, 5, 6, None, None, None, 7, 8, 9, 10]], [[1]], [[1, 2]], [[1, 2, None, 3, 4]]]
 + rtrees(4, 200, -1000, 1000) + [[chain(800, -1000, 1000)], [rtree(3000, -1000, 1000)]])

# ---------------- 637 Average of Levels in Binary Tree ----------------
def averages(a):
    return [round(sum(l) / len(l), 9) for l in levels(a)]
check(averages, lambda a: [round(sum(l) / len(l), 9) for l in dfslevels(a)], lambda: [rtree(ri(1, 15), -9, 9)])
P(637, "averageOfLevels", [["root", "TreeNode"]], "number[]",
"""Return the average of the node values on each level of a non-empty binary tree, from the root level downward. Answers within 10⁻⁵ of the true value are accepted.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 1500, −2³¹ ≤ val ≤ 2³¹ − 1.""", averages,
 [[[3, 9, 20, None, None, 15, 7]], [[2, 1, 4, 7]], [[6]], [[2147483647, 2147483647, 2147483647]]]
 + rtrees(4, 120, -2**31, 2**31 - 1) + [[chain(500, -1000, 1000)], [rtree(1500, -10**6, 10**6)]], cmp="float")

# ---------------- 655 Print Binary Tree ----------------
def printTree(a):
    t = build(a)
    def ht(n): return -1 if n is None else 1 + max(ht(n[1]), ht(n[2]))
    h = ht(t); m, w = h + 1, 2 ** (h + 1) - 1
    g = [[""] * w for _ in range(m)]
    q = deque([(t, 0, (w - 1) // 2)])
    while q:
        n, r, c = q.popleft()
        g[r][c] = str(n[0])
        if r < h:
            d = 2 ** (h - r - 1)
            if n[1]: q.append((n[1], r + 1, c - d))
            if n[2]: q.append((n[2], r + 1, c + d))
    return g
def printBrute(a):
    t = build(a)
    def ht(n): return 0 if n is None else 1 + max(ht(n[1]), ht(n[2]))
    m = ht(t); w = 2 ** m - 1
    g = [[""] * w for _ in range(m)]
    def f(n, r, lo, hi):
        if n is None: return
        mid = (lo + hi) // 2; g[r][mid] = str(n[0])
        f(n[1], r + 1, lo, mid - 1); f(n[2], r + 1, mid + 1, hi)
    f(t, 0, 0, w - 1); return g
def shallow(n, maxh, lo, hi):
    while True:
        t = rtree(n, lo, hi)
        if len(dfslevels(t)) <= maxh: return t
check(printTree, printBrute, lambda: [shallow(ri(1, 10), 5, -9, 9)])
P(655, "printTree", [["root", "TreeNode"]], "string[][]",
"""Draw a binary tree on a grid of strings. Let `h` be the tree's height counted in edges (a single node has height 0). The grid has `h + 1` rows and `2^(h+1) − 1` columns, and every cell starts as the empty string `""`.

Put the root's value (as a decimal string) in row 0, in the middle column `(cols − 1) / 2`. If a node is placed at row `r` and column `c`, put its left child at row `r + 1`, column `c − 2^(h−r−1)`, and its right child at row `r + 1`, column `c + 2^(h−r−1)`. Return the grid.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 60, height ≤ 7, −99 ≤ val ≤ 99.""", printTree,
 [[[1, 2]], [[1, 2, 3, None, 4]], [[5]], [[1, None, 2, None, 3]]]
 + [[shallow(ri(2, 12), 4, -99, 99)] for _ in range(4)] + [[shallow(ri(15, 30), 6, -99, 99)] for _ in range(2)] + [[shallow(60, 8, -99, 99)]])

# ---------------- 958 Check Completeness of a Binary Tree ----------------
def isComplete(a):
    q = deque([troot(a)]); gap = False
    while q:
        n = q.popleft()
        if n is None: gap = True; continue
        if gap: return False
        q.append(n.left); q.append(n.right)
    return True
def completeBrute(a):
    idx = []
    def f(n, i):
        if n: idx.append(i); f(n[1], 2 * i); f(n[2], 2 * i + 1)
    f(build(a), 1); return max(idx) == len(idx)
def comp_gen(n, lo, hi):
    t = arr(n, lo, hi)
    if ri(0, 1) and n > 2:
        k = ri(1, n - 1); t = t[:k] + [None] + t[k:]
    if ri(0, 3) == 0: t = rtree(n, lo, hi)
    while t and t[-1] is None: t.pop()
    return t
check(isComplete, completeBrute, lambda: [comp_gen(ri(1, 14), 1, 9)], 400)
P(958, "isCompleteTree", [["root", "TreeNode"]], "boolean",
"""A binary tree is complete when every level except possibly the last is completely filled, and the nodes of the last level are packed as far left as possible. Return whether the given non-empty tree is complete.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 1000.""", isComplete,
 [[[1, 2, 3, 4, 5, 6]], [[1, 2, 3, 4, 5, None, 7]], [[1]], [[1, None, 2]], [[1, 2]]]
 + [[comp_gen(ri(3, 100), 1, 1000)] for _ in range(5)] + [[arr(3000, 1, 1000)], [comp_gen(3000, 1, 1000)]])

# ---------------- 987 Vertical Order Traversal ----------------
def verticalTraversal(a):
    cols = defaultdict(list); q = deque([(troot(a), 0, 0)])
    while q:
        n, r, c = q.popleft(); cols[c].append((r, n.val))
        if n.left: q.append((n.left, r + 1, c - 1))
        if n.right: q.append((n.right, r + 1, c + 1))
    return [[v for _, v in sorted(cols[c])] for c in sorted(cols)]
def verticalBrute(a):
    pts = []
    def f(n, r, c):
        if n: pts.append((c, r, n[0])); f(n[1], r + 1, c - 1); f(n[2], r + 1, c + 1)
    f(build(a), 0, 0); pts.sort(); out = []
    for i, (c, r, v) in enumerate(pts):
        if i == 0 or pts[i - 1][0] != c: out.append([])
        out[-1].append(v)
    return out
check(verticalTraversal, verticalBrute, lambda: [rtree(ri(1, 15), 0, 5)])
P(987, "verticalTraversal", [["root", "TreeNode"]], "number[][]",
"""Place the root of a binary tree at row 0, column 0. A node at `(row, col)` has its left child at `(row + 1, col − 1)` and its right child at `(row + 1, col + 1)`.

Return one list per column, from the leftmost column to the rightmost. Within a column, list the values from top to bottom (by row); nodes sharing both row and column are listed in increasing order of value.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ val ≤ 1000.""", verticalTraversal,
 [[[3, 9, 20, None, None, 15, 7]], [[1, 2, 3, 4, 6, 5, 7]], [[1, 2, 3, 4, 5, 6, 7]], [[1]]]
 + rtrees(4, 100, 0, 1000) + [[rtree(1000, 0, 10)], [rtree(1000, 0, 1000)]])

# ---------------- 993 Cousins in Binary Tree ----------------
def isCousins(a, x, y):
    q = [(troot(a), None)]
    while q:
        found = {n.val: p for n, p in q}
        if x in found and y in found: return found[x] != found[y]
        if x in found or y in found: return False
        q = [(c, n.val) for n, _ in q for c in (n.left, n.right) if c]
    return False
def cousinsBrute(a, x, y):
    info = {}
    def f(n, d, p):
        if n: info[n[0]] = (d, p); f(n[1], d + 1, n[0]); f(n[2], d + 1, n[0])
    f(build(a), 0, None)
    return info[x][0] == info[y][0] and info[x][1] != info[y][1]
def cous_gen(n, hi):
    t = dtree(n, 1, hi); v = [u for u in t if u is not None]
    if len(v) < 2: t = [1, 2]; v = [1, 2]
    if ri(0, 1):
        lv = [l for l in levels(t) if len(l) >= 2]
        if lv:
            x, y = R.sample(R.choice(lv), 2); return [t, x, y]
    x, y = R.sample(v, 2); return [t, x, y]
check(isCousins, cousinsBrute, lambda: cous_gen(ri(2, 15), 30), 400)
P(993, "isCousins", [["root", "TreeNode"], ["x", "number"], ["y", "number"]], "boolean",
"""All node values in the binary tree are distinct. Two nodes are cousins when they are at the same depth but have different parents. Given the values `x` and `y` of two different nodes in the tree, return whether those nodes are cousins.

""" + TNOTE + """

Constraints: 2 ≤ nodes ≤ 100, 1 ≤ val ≤ 100, values distinct, x ≠ y and both appear in the tree.""", isCousins,
 [[[1, 2, 3, 4], 4, 3], [[1, 2, 3, None, 4, None, 5], 5, 4], [[1, 2, 3, None, 4], 2, 3], [[1, 2], 1, 2]]
 + [cous_gen(ri(5, 100), 100) for _ in range(8)])

# ---------------- 1161 Maximum Level Sum ----------------
def maxLevelSum(a):
    s = [sum(l) for l in levels(a)]; m = max(s)
    return s.index(m) + 1
check(maxLevelSum, lambda a: max(range(len(dfslevels(a))), key=lambda i: (sum(dfslevels(a)[i]), -i)) + 1,
      lambda: [rtree(ri(1, 15), -3, 3)])
P(1161, "maxLevelSum", [["root", "TreeNode"]], "number",
"""Number the levels of a non-empty binary tree starting from 1 at the root. Return the level whose node values have the largest sum; if several levels tie, return the smallest such level number.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 3000, −10⁵ ≤ val ≤ 10⁵.""", maxLevelSum,
 [[[1, 7, 0, 7, -8]], [[989, None, 10250, 98693, -89388, None, None, None, -32127]], [[-4]], [[1, 1, 0]]]
 + rtrees(4, 200, -100000, 100000) + [[rtree(400, -2, 2)], [chain(800, -10, 10)], [rtree(3000, -100000, 100000)]])

# ---------------- 1302 Deepest Leaves Sum ----------------
def deepestLeavesSum(a): return sum(levels(a)[-1])
check(deepestLeavesSum, lambda a: sum(dfslevels(a)[-1]), lambda: [rtree(ri(1, 15), 1, 9)])
P(1302, "deepestLeavesSum", [["root", "TreeNode"]], "number",
"""Return the sum of the values of the nodes on the deepest level of a non-empty binary tree.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 4000, 1 ≤ val ≤ 100.""", deepestLeavesSum,
 [[[1, 2, 3, 4, 5, None, 6, 7, None, None, None, None, 8]], [[6, 7, 8, 2, 7, 1, 3, 9, None, 1, 4, None, None, None, 5]], [[9]]]
 + rtrees(4, 300, 1, 100) + [[chain(900, 1, 100)], [arr(4000, 1, 100)], [rtree(4000, 1, 100)]])

# ---------------- 1602 Find Nearest Right Node ----------------
def findNearestRightNode(a, u):
    for l in levels(a):
        if u in l:
            i = l.index(u); return l[i + 1] if i + 1 < len(l) else -1
def nearestBrute(a, u):
    pos = {}
    def f(n, d, path):   # path: left-to-right order key
        if n: pos[n[0]] = (d, path); f(n[1], d + 1, path + "0"); f(n[2], d + 1, path + "1")
    f(build(a), 0, "")
    d, p = pos[u]
    cand = [(q, v) for v, (dd, q) in pos.items() if dd == d and q > p]
    return min(cand)[1] if cand else -1
def near_gen(n, hi):
    t = dtree(n, 1, hi); return [t, R.choice([v for v in t if v is not None])]
check(findNearestRightNode, nearestBrute, lambda: near_gen(ri(1, 15), 30), 400)
P(1602, "findNearestRightNode", [["root", "TreeNode"], ["u", "number"]], "number",
"""All node values in the binary tree are distinct, and `u` is the value of one of its nodes. Return the value of the node immediately to the right of that node on the same level (the next node met when reading that level from left to right). If it is the rightmost node of its level, return `-1`.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 10⁵, values distinct, u is in the tree.""", findNearestRightNode,
 [[[1, 2, 3, None, 4, 5, 6], 4], [[3, None, 4, 2], 2], [[1], 1], [[1, 2, 3, 4, None, None, 5], 4]]
 + [near_gen(ri(5, 300), 100000) for _ in range(5)] + [near_gen(3000, 100000), (lambda t: [t, t[1000]])(R.sample(range(1, 100001), 2000))])

# ---------------- 1609 Even Odd Tree ----------------
def isEvenOddTree(a):
    for i, l in enumerate(levels(a)):
        for j, v in enumerate(l):
            if i % 2 == 0 and (v % 2 == 0 or (j and v <= l[j - 1])): return False
            if i % 2 == 1 and (v % 2 == 1 or (j and v >= l[j - 1])): return False
    return True
def eoBrute(a):
    L = dfslevels(a)
    for i, l in enumerate(L):
        if i % 2 == 0 and not (all(v % 2 for v in l) and all(l[j] < l[j + 1] for j in range(len(l) - 1))): return False
        if i % 2 == 1 and not (all(v % 2 == 0 for v in l) and all(l[j] > l[j + 1] for j in range(len(l) - 1))): return False
    return True
def eo_gen(n, hi, bad=0.5):
    r = troot(rtree(n, 1, 1)); q = [r]; d = 0
    while q:
        k = len(q); step = max(2, (hi // (k + 1)) // 2 * 2)
        vals = sorted(R.sample(range(1, hi // 2), k)) if k < hi // 4 else list(range(1, k + 1))
        vals = [2 * v - 1 if d % 2 == 0 else 2 * v for v in vals]
        if d % 2: vals.reverse()
        for nd, v in zip(q, vals): nd.val = v
        q = [c for nd in q for c in (nd.left, nd.right) if c]; d += 1
    t = tlist(r)
    if R.random() < bad:
        idx = [i for i, v in enumerate(t) if v is not None]
        i = R.choice(idx); t[i] = t[i] + 1 if bad == 1 else max(1, t[i] + R.choice([-2, -1, 1, 2]))
    return t
check(isEvenOddTree, eoBrute, lambda: [eo_gen(ri(1, 15), 40)], 400)
check(isEvenOddTree, eoBrute, lambda: [rtree(ri(1, 6), 1, 6)], 400)
P(1609, "isEvenOddTree", [["root", "TreeNode"]], "boolean",
"""Number the levels of a binary tree from 0 at the root. The tree is Even-Odd when:

- on every even-numbered level, all values are odd and strictly increase from left to right;
- on every odd-numbered level, all values are even and strictly decrease from left to right.

Return whether the given non-empty tree is Even-Odd.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 1 ≤ val ≤ 10⁶.""", isEvenOddTree,
 [[[1, 10, 4, 3, None, 7, 9, 12, 8, 6, None, None, 2]], [[5, 4, 2, 3, 3, 7]], [[1]], [[2]], [[1, 4, 2, 3, 5]]]
 + [[eo_gen(ri(5, 200), 10**6, 0.5)] for _ in range(5)] + [[eo_gen(2000, 10**5, 0)], [eo_gen(2000, 10**5, 1)]])

# ---------------- 2415 Reverse Odd Levels ----------------
def perfect(d, lo, hi): return arr(2 ** (d + 1) - 1, lo, hi)
def reverseOddLevels(a):
    r = troot(a)
    def f(x, y, d):
        if not x: return
        if d % 2: x.val, y.val = y.val, x.val
        f(x.left, y.right, d + 1); f(x.right, y.left, d + 1)
    if r: f(r.left, r.right, 1)
    return tlist(r)
def revBrute(a):
    out, i, d = [], 0, 0
    while i < len(a):
        l = a[i:i + 2 ** d]; out += l[::-1] if d % 2 else l; i += 2 ** d; d += 1
    return out
check(reverseOddLevels, revBrute, lambda: [perfect(ri(0, 4), 0, 20)])
P(2415, "reverseOddLevels", [["root", "TreeNode"]], "TreeNode",
"""You are given a perfect binary tree (every internal node has two children and all leaves are at the same depth). Number the levels from 0 at the root. On every odd-numbered level, reverse the order of the node values (the shape of the tree stays the same). Return the root of the modified tree.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2¹¹ − 1, the tree is perfect, 0 ≤ val ≤ 10⁵.""", reverseOddLevels,
 [[[2, 3, 5, 8, 13, 21, 34]], [[7, 13, 11]], [[0, 1, 2, 0, 0, 0, 0, 1, 1, 1, 1, 2, 2, 2, 2]], [[4]]]
 + [[perfect(ri(1, 6), 0, 100000)] for _ in range(4)] + [[perfect(9, 0, 100000)], [perfect(10, 0, 100)]])

# ---------------- 2471 Minimum Operations to Sort by Level ----------------
def minimumOperations(a):
    tot = 0
    for l in levels(a):
        order = sorted(range(len(l)), key=lambda i: l[i]); seen = [False] * len(l); cycles = 0
        for i in range(len(l)):
            if not seen[i]:
                cycles += 1; j = i
                while not seen[j]: seen[j] = True; j = order[j]
        tot += len(l) - cycles
    return tot
def minOpsBrute(a):
    tot = 0
    for l in dfslevels(a):
        start, goal = tuple(l), tuple(sorted(l)); dist = {start: 0}; q = deque([start])
        while goal not in dist:
            s = q.popleft()
            for i in range(len(s)):
                for j in range(i + 1, len(s)):
                    t = list(s); t[i], t[j] = t[j], t[i]; t = tuple(t)
                    if t not in dist: dist[t] = dist[s] + 1; q.append(t)
        tot += dist[goal]
    return tot
def small_wide(n, hi):
    while True:
        t = dtree(n, 1, hi)
        if max(len(l) for l in levels(t)) <= 6: return t
check(minimumOperations, minOpsBrute, lambda: [small_wide(ri(1, 14), 40)], 200)
P(2471, "minimumOperations", [["root", "TreeNode"]], "number",
"""All node values in the binary tree are distinct. In one operation you pick two nodes on the same level and swap their values. Return the smallest number of operations needed so that every level's values are in strictly increasing order from left to right.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 4000, 1 ≤ val ≤ 10⁵, values distinct.""", minimumOperations,
 [[[1, 4, 3, 7, 6, 8, 5, None, None, None, None, 9, None, 10]], [[1, 3, 2, 7, 6, 5, 4]], [[1, 2, 3, 4, 5, 6]], [[9]]]
 + [[dtree(ri(5, 300), 1, 100000)] for _ in range(5)] + [[dtree(4000, 1, 100000)]])

# ---------------- 2583 Kth Largest Level Sum ----------------
def kthLargestLevelSum(a, k):
    s = sorted((sum(l) for l in levels(a)), reverse=True)
    return s[k - 1] if k <= len(s) else -1
def kthBrute(a, k):
    s = [sum(l) for l in dfslevels(a)]
    for v in s:
        if sum(w > v for w in s) < k <= sum(w >= v for w in s): return v
    return -1
check(kthLargestLevelSum, kthBrute, lambda: [rtree(ri(1, 15), 1, 5), ri(1, 7)])
P(2583, "kthLargestLevelSum", [["root", "TreeNode"], ["k", "number"]], "number",
"""The level sum of a binary tree level is the sum of the values on that level. Return the `k`-th largest level sum (counting equal sums separately, so it is the value at position `k` when all level sums are sorted from largest to smallest). If the tree has fewer than `k` levels, return `-1`.

""" + TNOTE + """

Constraints: 2 ≤ nodes ≤ 2500, 1 ≤ val ≤ 10⁶, 1 ≤ k ≤ min(nodes, 400).""", kthLargestLevelSum,
 [[[5, 8, 9, 2, 1, 3, 7, 4, 6], 2], [[1, 2, None, 3], 1], [[1, 2, 3], 3], [[3, 1, 2], 2]]
 + [[rtree(n, 1, 10**6), ri(1, 12)] for n in (ri(2, 200) for _ in range(5))] + [[chain(800, 1, 10), 400], [rtree(2500, 1, 10**6), 5]])

# ---------------- 2641 Cousins in Binary Tree II ----------------
def replaceValueInTree(a):
    r = troot(a); q = [r]
    if r: r.val = 0
    while q:
        nxt = []; tot = 0; fam = []
        for n in q:
            s = (n.left.val if n.left else 0) + (n.right.val if n.right else 0)
            tot += s; fam.append((n, s))
        for n, s in fam:
            for c in (n.left, n.right):
                if c: c.val = tot - s; nxt.append(c)
        q = nxt
    return tlist(r)
def replBrute(a):
    r = troot(a); info = []
    def f(n, d, p):
        if n: info.append((n, d, p, n.val)); f(n.left, d + 1, n); f(n.right, d + 1, n)
    f(r, 0, None)
    new = [sum(v2 for _, d2, p2, v2 in info if d2 == d and p2 is not p) for n, d, p, _ in info]
    for (n, *_), v in zip(info, new): n.val = v
    return tlist(r)
check(replaceValueInTree, replBrute, lambda: [rtree(ri(1, 15), 1, 9)])
P(2641, "replaceValueInTree", [["root", "TreeNode"]], "TreeNode",
"""Two nodes of a binary tree are cousins when they are at the same depth but have different parents. Replace every node's value with the sum of the original values of all its cousins (0 if it has none), and return the root of the modified tree.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 1500, 1 ≤ val ≤ 10⁴.""", replaceValueInTree,
 [[[5, 4, 9, 1, 10, None, 7]], [[3, 1, 2]], [[1, 2, 3, 4, 5, 6, 7]], [[8]]]
 + rtrees(4, 150, 1, 10000) + [[chain(500, 1, 10000)], [rtree(1500, 1, 1000)]])

# ---------------- 3157 Level with Minimum Sum ----------------
def minimumLevel(a):
    s = [sum(l) for l in levels(a)]; return s.index(min(s)) + 1
check(minimumLevel, lambda a: min(range(len(dfslevels(a))), key=lambda i: (sum(dfslevels(a)[i]), i)) + 1,
      lambda: [rtree(ri(1, 15), 1, 4)])
P(3157, "minimumLevel", [["root", "TreeNode"]], "number",
"""Number the levels of a non-empty binary tree starting from 1 at the root. Return the level whose node values have the smallest sum; if several levels tie, return the smallest such level number.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 1 ≤ val ≤ 10⁹.""", minimumLevel,
 [[[50, 6, 2, 30, 80, 7]], [[36, 17, 10, None, None, 24]], [[5, None, 5, None, 5]], [[7]]]
 + rtrees(4, 150, 1, 10**9) + [[rtree(400, 1, 3)], [chain(800, 1, 10)], [rtree(2000, 1, 10**5)]])

dump(__file__)

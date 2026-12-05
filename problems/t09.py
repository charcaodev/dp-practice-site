from pk import *

TIN = "Trees are `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."
TOUT = "Return the root of the tree you build; answers are shown in level order."

# ---------- local helpers ----------
def vals_of(a):
    out = []
    def f(nd):
        if nd: f(nd[1]); out.append(nd[0]); f(nd[2])
    f(build(a)); return out
def pre(t, o=None):
    o = [] if o is None else o
    if t: o.append(t.val); pre(t.left, o); pre(t.right, o)
    return o
def ino(t, o=None):
    o = [] if o is None else o
    if t: ino(t.left, o); o.append(t.val); ino(t.right, o)
    return o
def post(t, o=None):
    o = [] if o is None else o
    if t: post(t.left, o); post(t.right, o); o.append(t.val)
    return o
def shape(n, it):
    """random-shaped TreeNode tree with n nodes, values taken from iterator in preorder"""
    if n == 0: return None
    k = ri(0, n - 1); nd = TreeNode(next(it))
    nd.left = shape(k, it); nd.right = shape(n - 1 - k, it); return nd
def dtree(n, lo, hi):
    return shape(n, iter(R.sample(range(lo, hi + 1), n)))
def chain(vals, right=True):
    root = None
    for v in reversed(vals):
        nd = TreeNode(v)
        if right: nd.right = root
        else: nd.left = root
        root = nd
    return root
def bst_ins_list(vals):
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
    return root

# ---------------- 938 ----------------
def rsum(root, low, high):
    s = 0; st = [troot(root)]
    while st:
        t = st.pop()
        if not t: continue
        if low <= t.val <= high: s += t.val
        if t.val > low: st.append(t.left)
        if t.val < high: st.append(t.right)
    return s
def rsum_b(root, low, high): return sum(v for v in vals_of(root) if low <= v <= high)
def g938():
    t = rbst(ri(1, 12), 1, 30); a, b = sorted([ri(0, 31), ri(0, 31)]); return [t, a, b]
check(rsum, rsum_b, g938)
P(938, "rangeSumBST", [["root", "TreeNode"], ["low", "number"], ["high", "number"]], "number",
f"""`root` is a binary search tree with distinct values. Return the sum of every node value `v` with `low ≤ v ≤ high`.

{TIN}

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 10⁵, 1 ≤ low ≤ high ≤ 10⁵.""", rsum,
 [[[10, 5, 15, 3, 7, None, 18], 7, 15], [[8, 3, 12, 1, 6, 10, 14, None, 2], 2, 9], [[4], 5, 9],
  [[4], 4, 4], [[2, 1, 3], 1, 100000]]
 + [[rbst(ri(1, 300), 1, 1000), *sorted([ri(1, 1000), ri(1, 1000)])] for _ in range(4)]
 + [[rbst(3000, 1, 100000), 20000, 80000]])

# ---------------- 1038 ----------------
def gst(root):
    r = troot(root); acc = [0]
    def f(t):
        if not t: return
        f(t.right); acc[0] += t.val; t.val = acc[0]; f(t.left)
    f(r); return tlist(r)
def gst_b(root):
    vs = vals_of(root); mp = {v: sum(w for w in vs if w >= v) for v in vs}
    return [None if x is None else mp[x] for x in root]
check(gst, gst_b, lambda: [rbst(ri(1, 15), 0, 40)])
P(1038, "bstToGst", [["root", "TreeNode"]], "TreeNode",
f"""`root` is a binary search tree with distinct values. Change every node's value to the sum of all values in the tree that are greater than or equal to it (its own value included). The shape stays the same. Return the root.

{TIN} {TOUT}

Constraints: 1 ≤ nodes ≤ 1200, 0 ≤ val ≤ 10⁴.""", gst,
 [[[4, 1, 6, 0, 2, 5, 7, None, None, None, 3, None, None, None, 8]], [[1, None, 2]], [[5]],
  [[3, 2, None, 1]]] + [[rbst(ri(2, 100), 0, 1000)] for _ in range(4)] + [[rbst(1200, 0, 10000)]])

# ---------------- 1214 ----------------
def two_bst(r1, r2, target):
    s = set(vals_of(r1)); return any(target - v in s for v in vals_of(r2))
def two_bst_b(r1, r2, target): return any(a + b == target for a in vals_of(r1) for b in vals_of(r2))
def g1214():
    a, b = rbst(ri(1, 8), -10, 10), rbst(ri(1, 8), -10, 10); return [a, b, ri(-20, 20)]
check(two_bst, two_bst_b, g1214)
def c1214(hit):
    a, b = rbst(ri(20, 150), -10**9, 10**9), rbst(ri(300, 450), -10**9, 10**9)
    t = R.choice([x for x in a if x is not None]) + R.choice([x for x in b if x is not None]) if hit else ri(-10**9, 10**9)
    return [a, b, t]
P(1214, "twoSumBSTs", [["root1", "TreeNode"], ["root2", "TreeNode"], ["target", "number"]], "boolean",
f"""You get two binary search trees. Return whether you can pick one node from the first tree and one node from the second tree whose values add up to exactly `target`.

{TIN}

Constraints: 1 ≤ nodes in each tree ≤ 450, −10⁹ ≤ val, target ≤ 10⁹.""", two_bst,
 [[[2, 1, 4], [1, 0, 3], 5], [[0, -10, 10], [5, 1, 7, 0, 2], 18], [[3], [3], 6],
  [[3], [4], 6], [[-5, -8, 2], [5, 1, 9], -7]] + [c1214(i % 2 == 0) for i in range(5)])

# ---------------- 1305 ----------------
def all_el(r1, r2): return list(heapq.merge(vals_of(r1), vals_of(r2)))
def all_el_b(r1, r2): return sorted(x for x in r1 + r2 if x is not None)
check(all_el, all_el_b, lambda: [rbst(ri(0, 10), -20, 20), rbst(ri(0, 10), -20, 20)])
P(1305, "getAllElements", [["root1", "TreeNode"], ["root2", "TreeNode"]], "number[]",
f"""You get two binary search trees (each may be empty). Return every value from both trees in one list sorted in non-decreasing order. A value present in both trees appears twice.

{TIN}

Constraints: 0 ≤ nodes in each tree ≤ 900, −10⁵ ≤ val ≤ 10⁵.""", all_el,
 [[[2, 1, 4], [1, 0, 3]], [[1, None, 8], [8, 1]], [[], [5, 1, 7]],
  [[], []]] + [[rbst(ri(1, 80), -1000, 1000), rbst(ri(1, 80), -1000, 1000)] for _ in range(4)]
 + [[rbst(900, -100000, 100000), rbst(900, -100000, 100000)]])

# ---------------- balanced-from-sorted (108, 109, 1382) ----------------
def from_sorted(vs):
    def f(lo, hi):
        if lo > hi: return None
        m = (lo + hi) // 2
        return TreeNode(vs[m], f(lo, m - 1), f(m + 1, hi))
    return f(0, len(vs) - 1)
def nested_sorted(vs):
    if not vs: return None
    m = (len(vs) - 1) // 2
    return [vs[m], nested_sorted(vs[:m]), nested_sorted(vs[m + 1:])]
def nested_level(nd):
    out, q = [], [nd]
    i = 0
    while i < len(q):
        x = q[i]; i += 1
        if x is None: out.append(None); continue
        out.append(x[0]); q.append(x[1]); q.append(x[2])
    while out and out[-1] is None: out.pop()
    return out
RULE = "Build it like this: the root is the middle element of the sorted values (for an even count, the left one of the two middle elements, i.e. index `(n − 1) // 2`); the elements before it form the left subtree and the elements after it form the right subtree, each built by the same rule."

def bal(root): return tlist(from_sorted(vals_of(root)))
def bal_b(root): return nested_level(nested_sorted(sorted(x for x in root if x is not None)))
check(bal, bal_b, lambda: [rbst(ri(1, 20), 1, 50)])
P(1382, "balanceBST", [["root", "TreeNode"]], "TreeNode",
f"""`root` is a binary search tree with distinct values, possibly badly unbalanced. Return a height-balanced binary search tree holding the same values.

Many balanced trees are possible, so return exactly this one. {RULE}

{TIN} {TOUT}

Constraints: 1 ≤ nodes ≤ 800, 1 ≤ val ≤ 10⁵.""", bal,
 [[[1, None, 2, None, 3, None, 4]], [[2, 1, 3]], [[4, 3, None, 2, None, 1]], [[7]]]
 + [[tlist(chain(sorted(R.sample(range(1, 100001), ri(10, 50)))))]]
 + [[rbst(ri(2, 100), 1, 1000)] for _ in range(3)]
 + [[tlist(chain(sorted(R.sample(range(1, 100001), 800)), right=False))], [rbst(800, 1, 100000)]])

def arr2bst(nums): return tlist(from_sorted(nums))
def arr2bst_b(nums): return nested_level(nested_sorted(nums))
check(arr2bst, arr2bst_b, lambda: [sorted(R.sample(range(-30, 30), ri(1, 20)))])
P(108, "sortedArrayToBST", [["nums", "number[]"]], "TreeNode",
f"""`nums` is sorted in strictly increasing order. Turn it into a height-balanced binary search tree.

Several trees qualify, so return exactly this one. {RULE}

{TOUT}

Constraints: 1 ≤ nums.length ≤ 2000, −10⁴ ≤ nums[i] ≤ 10⁴.""", arr2bst,
 [[[-10, -3, 0, 5, 9]], [[1, 3]], [[1, 2, 3, 4, 5, 6, 7]], [[42]]]
 + [[sorted(R.sample(range(-10000, 10001), ri(2, 100)))] for _ in range(4)]
 + [[sorted(R.sample(range(-10000, 10001), 2000))]])

def list2bst(head):
    # simulate in-order construction walking the list once
    pos = [0]
    def f(lo, hi):
        if lo > hi: return None
        m = (lo + hi) // 2
        left = f(lo, m - 1); nd = TreeNode(head[pos[0]]); pos[0] += 1
        nd.left = left; nd.right = f(m + 1, hi); return nd
    return tlist(f(0, len(head) - 1))
check(list2bst, arr2bst_b, lambda: [sorted(arr(ri(0, 20), -10, 10))])
P(109, "sortedListToBST", [["head", "number[]"]], "TreeNode",
f"""A singly linked list sorted in non-decreasing order is given as the array `head` (its values from first to last). Turn it into a height-balanced binary search tree.

Several trees qualify, so return exactly this one. {RULE} Equal values keep their list order: the in-order traversal of your tree must read exactly the list.

{TOUT} An empty list gives an empty tree.

Constraints: 0 ≤ head.length ≤ 1800, −10⁵ ≤ head[i] ≤ 10⁵.""", list2bst,
 [[[-10, -3, 0, 5, 9]], [[]], [[1, 2, 2, 3]], [[0]]]
 + [[sorted(arr(ri(2, 100), -100, 100))] for _ in range(4)]
 + [[sorted(arr(1800, -100000, 100000))]])

# ---------------- 1902 ----------------
def bst_depth(order):
    keys = []; dep = {}; best = 0
    for v in order:
        i = bisect.bisect_left(keys, v)
        d = 1 + max(dep[keys[i - 1]] if i > 0 else 0, dep[keys[i]] if i < len(keys) else 0)
        dep[v] = d; keys.insert(i, v); best = max(best, d)
    return best
def bst_depth_b(order):
    def h(t): return 0 if t is None else 1 + max(h(t.left), h(t.right))
    return h(bst_ins_list(order))
def g1902():
    n = ri(1, 12); p = list(range(1, n + 1)); R.shuffle(p); return [p]
check(bst_depth, bst_depth_b, g1902)
def perm(n): p = list(range(1, n + 1)); R.shuffle(p); return p
P(1902, "maxDepthBST", [["order", "number[]"]], "number",
"""`order` is a permutation of `1..n`. Starting from an empty binary search tree, insert the values in the order given (the first value becomes the root; each later value walks down, going left when smaller than the current node and right when larger, until it finds an empty spot).

Return the depth of the finished tree, counting nodes on the longest root-to-leaf path (a single node has depth 1).

Constraints: 1 ≤ n ≤ 4000, `order` is a permutation of `1..n`.""", bst_depth,
 [[[2, 1, 4, 3]], [[2, 1, 3, 4]], [[1, 2, 3, 4]], [[1]], [[3, 1, 2, 5, 4]]]
 + [[perm(ri(10, 300))] for _ in range(3)] + [[list(range(2000, 0, -1))], [perm(4000)]])

# ---------------- 2476 ----------------
def closest(root, queries):
    vs = vals_of(root); out = []
    for q in queries:
        i = bisect.bisect_right(vs, q)
        lo = vs[i - 1] if i else -1
        j = bisect.bisect_left(vs, q)
        hi = vs[j] if j < len(vs) else -1
        out.append([lo, hi])
    return out
def closest_b(root, queries):
    vs = [x for x in root if x is not None]
    return [[max([v for v in vs if v <= q], default=-1), min([v for v in vs if v >= q], default=-1)] for q in queries]
check(closest, closest_b, lambda: [rbst(ri(1, 10), 1, 30), arr(ri(1, 8), 1, 31)])
P(2476, "closestNodes", [["root", "TreeNode"], ["queries", "number[]"]], "number[][]",
f"""`root` is a binary search tree with distinct positive values. For each query `q` return a pair `[lo, hi]`: `lo` is the largest value in the tree that is ≤ `q`, and `hi` is the smallest value in the tree that is ≥ `q`. Use `-1` for a side with no such value.

Return the pairs in query order.

{TIN}

Constraints: 2 ≤ nodes ≤ 1000, 1 ≤ val, queries[i] ≤ 10⁶, 1 ≤ queries.length ≤ 600.""", closest,
 [[[6, 2, 13, 1, 4, 9, 15, None, None, None, None, None, None, 14], [2, 5, 16]], [[4, None, 9], [3]], [[5, 1], [1, 5, 3, 7]]]
 + [[rbst(ri(2, 100), 1, 1000), arr(ri(1, 50), 1, 1000)] for _ in range(4)]
 + [[rbst(1000, 1, 10**6), arr(600, 1, 10**6)]])

# ---------------- 105 / 106 ----------------
def pre_in(preorder, inorder):
    idx = {v: i for i, v in enumerate(inorder)}; p = [0]
    def f(lo, hi):
        if lo > hi: return None
        v = preorder[p[0]]; p[0] += 1; m = idx[v]
        nd = TreeNode(v); nd.left = f(lo, m - 1); nd.right = f(m + 1, hi); return nd
    return tlist(f(0, len(inorder) - 1))
def pre_in_b(preorder, inorder):
    def f(pr, io):
        if not pr: return None
        m = io.index(pr[0])
        return [pr[0], f(pr[1:m + 1], io[:m]), f(pr[m + 1:], io[m + 1:])]
    return nested_level(f(preorder, inorder))
def g105():
    t = dtree(ri(1, 15), -20, 20); return [pre(t), ino(t)]
check(pre_in, pre_in_b, g105)
for _ in range(50):
    t = dtree(ri(1, 40), -100, 100); assert pre_in(pre(t), ino(t)) == tlist(t)
def c105(n):
    t = dtree(n, -3000, 3000); return [pre(t), ino(t)]
P(105, "buildTree", [["preorder", "number[]"], ["inorder", "number[]"]], "TreeNode",
f"""A binary tree with distinct values has preorder traversal `preorder` and inorder traversal `inorder`. Rebuild the tree and return its root.

{TOUT}

Constraints: 1 ≤ n ≤ 1300, both arrays have length n, −3000 ≤ val ≤ 3000, values are distinct, and the arrays come from the same tree.""", pre_in,
 [[[3, 9, 20, 15, 7], [9, 3, 15, 20, 7]], [[1, 2, 3], [3, 2, 1]], [[-1], [-1]],
  [[1, 2], [1, 2]]] + [c105(ri(2, 100)) for _ in range(4)] + [c105(1300)])

def in_post(inorder, postorder):
    idx = {v: i for i, v in enumerate(inorder)}; p = [len(postorder) - 1]
    def f(lo, hi):
        if lo > hi: return None
        v = postorder[p[0]]; p[0] -= 1; m = idx[v]
        nd = TreeNode(v); nd.right = f(m + 1, hi); nd.left = f(lo, m - 1); return nd
    return tlist(f(0, len(inorder) - 1))
def in_post_b(inorder, postorder):
    def f(io, po):
        if not po: return None
        m = io.index(po[-1])
        return [po[-1], f(io[:m], po[:m]), f(io[m + 1:], po[m:-1])]
    return nested_level(f(inorder, postorder))
def g106():
    t = dtree(ri(1, 15), -20, 20); return [ino(t), post(t)]
check(in_post, in_post_b, g106)
for _ in range(50):
    t = dtree(ri(1, 40), -100, 100); assert in_post(ino(t), post(t)) == tlist(t)
def c106(n):
    t = dtree(n, -3000, 3000); return [ino(t), post(t)]
P(106, "buildTree", [["inorder", "number[]"], ["postorder", "number[]"]], "TreeNode",
f"""A binary tree with distinct values has inorder traversal `inorder` and postorder traversal `postorder`. Rebuild the tree and return its root.

{TOUT}

Constraints: 1 ≤ n ≤ 1300, both arrays have length n, −3000 ≤ val ≤ 3000, values are distinct, and the arrays come from the same tree.""", in_post,
 [[[9, 3, 15, 20, 7], [9, 15, 7, 20, 3]], [[2, 1], [2, 1]], [[-1], [-1]],
  [[1, 2, 3], [3, 2, 1]]] + [c106(ri(2, 100)) for _ in range(4)] + [c106(1300)])

# ---------------- quad trees (427, 558) ----------------
QFMT = "A quad tree is written as a list of nodes in preorder: a node, then its four children in the order top-left, top-right, bottom-left, bottom-right, each written the same way. A leaf is written `[1, v]`, where `v` (0 or 1) is the value of every cell in its square; an internal node is written `[0, 0]`. A square becomes a leaf exactly when all its cells are equal; otherwise it is split into four equal quarters. So `[[0, 0], [1, 1], [1, 0], [1, 0], [1, 1]]` is the 2 × 2 grid `[[1, 0], [0, 1]]`."
def qbuild(grid):
    def f(r, c, s):
        if s == 1: return [[1, grid[r][c]]]
        h = s // 2
        ch = [f(r, c, h), f(r, c + h, h), f(r + h, c, h), f(r + h, c + h, h)]
        if all(len(x) == 1 for x in ch) and len({x[0][1] for x in ch}) == 1: return [[1, ch[0][0][1]]]
        out = [[0, 0]]
        for x in ch: out += x
        return out
    return f(0, 0, len(grid))
def qbuild_b(grid):
    def f(r, c, s):
        cells = {grid[i][j] for i in range(r, r + s) for j in range(c, c + s)}
        if len(cells) == 1: return [[1, cells.pop()]]
        h = s // 2; out = [[0, 0]]
        for dr, dc in ((0, 0), (0, h), (h, 0), (h, h)): out += f(r + dr, c + dc, h)
        return out
    return f(0, 0, len(grid))
def rquad(k, p=0.35):
    n = 1 << k; g = [[0] * n for _ in range(n)]
    def f(r, c, s):
        if s == 1 or R.random() < p:
            v = ri(0, 1)
            for i in range(r, r + s):
                for j in range(c, c + s): g[i][j] = v
            return
        h = s // 2
        for dr, dc in ((0, 0), (0, h), (h, 0), (h, h)): f(r + dr, c + dc, h)
    f(0, 0, n); return g
check(qbuild, qbuild_b, lambda: [rquad(ri(0, 4))])
check(qbuild, qbuild_b, lambda: [grid(*[1 << ri(0, 3)] * 2, 0, 1)])
P(427, "construct", [["grid", "number[][]"]], "number[][]",
f"""`grid` is an `n × n` matrix of 0s and 1s, where `n` is a power of two. Build its quad tree: the whole grid is the root square; a square whose cells are all equal is a leaf, and any other square is split into four equal quarters that become its children.

{QFMT}

Return the quad tree of `grid` in this format.

Constraints: n = 2ˣ with 0 ≤ x ≤ 6, grid[i][j] is 0 or 1.""", qbuild,
 [[[[0, 1], [1, 0]]], [[[1, 1, 0, 0], [1, 1, 0, 0], [1, 1, 1, 1], [1, 1, 1, 0]]], [[[1]]],
  [[[0] * 8 for _ in range(8)]], [[[1, 1], [1, 1]]]]
 + [[rquad(ri(2, 4))] for _ in range(4)] + [[rquad(5, 0.15)], [rquad(6, 0.25)]])

def qdecode(t, n):
    g = [[0] * n for _ in range(n)]; it = iter(t)
    def f(r, c, s):
        leaf, v = next(it)
        if leaf:
            for i in range(r, r + s):
                for j in range(c, c + s): g[i][j] = v
            return
        h = s // 2
        for dr, dc in ((0, 0), (0, h), (h, 0), (h, h)): f(r + dr, c + dc, h)
    f(0, 0, n); return g
def qdepth(t):
    it = iter(t)
    def f():
        leaf, _ = next(it)
        return 0 if leaf else 1 + max(f() for _ in range(4))
    return f()
def qor(a, b):
    def parse(t):
        it = iter(t)
        def f():
            leaf, v = next(it)
            return v if leaf else [f() for _ in range(4)]
        return f()
    def merge(x, y):
        if not isinstance(x, list): return 1 if x == 1 else y
        if not isinstance(y, list): return 1 if y == 1 else x
        ch = [merge(x[i], y[i]) for i in range(4)]
        if all(not isinstance(c, list) for c in ch) and len(set(ch)) == 1: return ch[0]
        return ch
    out = []
    def ser(x):
        if not isinstance(x, list): out.append([1, x]); return
        out.append([0, 0])
        for c in x: ser(c)
    ser(merge(parse(a), parse(b))); return out
def qor_b(a, b):
    n = 1 << max(qdepth(a), qdepth(b))
    ga, gb = qdecode(a, n), qdecode(b, n)
    return qbuild_b([[ga[i][j] | gb[i][j] for j in range(n)] for i in range(n)])
def g558():
    k = ri(0, 4); return [qbuild(rquad(k)), qbuild(rquad(k))]
check(qor, qor_b, g558, 400)
def c558(k, p=0.3):
    return [qbuild(rquad(k, p)), qbuild(rquad(k, p))]
P(558, "intersect", [["quadTree1", "number[][]"], ["quadTree2", "number[][]"]], "number[][]",
f"""Two `n × n` grids of 0s and 1s (same `n`, a power of two) are given as quad trees. Return the quad tree of the grid whose cell `(i, j)` is `grid1[i][j] OR grid2[i][j]`.

{QFMT}

Inputs are valid quad trees in this format (every square whose cells are all equal is a single leaf), and so must be your answer: merge four equal leaves into one leaf.

Constraints: n = 2ˣ with 0 ≤ x ≤ 6; each list describes a valid quad tree.""", qor,
 [[[[0, 0], [1, 1], [1, 1], [1, 0], [1, 0]], [[0, 0], [1, 0], [1, 1], [1, 1], [1, 0]]],
  [[[1, 0]], [[1, 0]]],
  [[[0, 0], [1, 1], [1, 0], [1, 0], [1, 1]], [[0, 0], [1, 0], [1, 1], [1, 1], [1, 0]]],
  [[[1, 1]], [[0, 0], [1, 0], [1, 1], [1, 0], [1, 0]]]]
 + [c558(ri(2, 4)) for _ in range(4)] + [c558(5, 0.2), c558(6, 0.4)])

# ---------------- 536 ----------------
def str2tree(s):
    i = [0]
    def num():
        j = i[0]
        if s[j] == '-': j += 1
        while j < len(s) and s[j].isdigit(): j += 1
        v = int(s[i[0]:j]); i[0] = j; return v
    def f():
        nd = TreeNode(num())
        if i[0] < len(s) and s[i[0]] == '(':
            i[0] += 1; nd.left = f(); i[0] += 1
        if i[0] < len(s) and s[i[0]] == '(':
            i[0] += 1; nd.right = f(); i[0] += 1
        return nd
    return tlist(f()) if s else []
def str2tree_b(s):
    st = []; root = None
    for m in re.finditer(r"-?\d+|[()]", s):
        tok = m.group()
        if tok == '(': continue
        if tok == ')': st.pop(); continue
        nd = TreeNode(int(tok))
        if st:
            if st[-1].left is None: st[-1].left = nd
            else: st[-1].right = nd
        else: root = nd
        st.append(nd)
    return tlist(root)
def lshape(n, lo, hi):
    if n == 0: return None
    nd = TreeNode(ri(lo, hi))
    if n > 1:
        k = ri(1, n - 1); nd.left = lshape(k, lo, hi); nd.right = lshape(n - 1 - k, lo, hi)
    return nd
def tostr(t):
    if t is None: return ""
    s = str(t.val)
    if t.left: s += "(" + tostr(t.left) + ")"
    if t.right: s += "(" + tostr(t.right) + ")"
    return s
def g536(): return [tostr(lshape(ri(0, 15), -30, 30))]
check(str2tree, str2tree_b, g536)
for _ in range(50):
    t = lshape(ri(1, 40), -100, 100); assert str2tree(tostr(t)) == tlist(t)
P(536, "str2tree", [["s", "string"]], "TreeNode",
f"""A binary tree is written as a string: a node is its integer value (possibly negative), followed by zero, one or two subtrees, each wrapped in parentheses. With two groups, the first is the left subtree and the second the right subtree; with only one group, it is the left subtree. For example `4(2(3)(1))(6(5))` has root 4 with children 2 and 6.

Rebuild the tree and return its root. The empty string is the empty tree.

{TOUT}

Constraints: 0 ≤ s.length ≤ 10⁴, −1000 ≤ val ≤ 1000, `s` is a valid encoding.""", str2tree,
 [["4(2(3)(1))(6(5))"], ["-7(3(-1))"], [""], ["0"], ["1(2(3(4)))"], ["5(6)(7(8)(9))"]]
 + [[tostr(lshape(ri(5, 100), -1000, 1000))] for _ in range(3)] + [[tostr(lshape(1500, -1000, 1000))]])

# ---------------- 654 ----------------
def maxtree(nums):
    st = []
    for v in nums:
        nd = TreeNode(v); last = None
        while st and st[-1].val < v: last = st.pop()
        nd.left = last
        if st: st[-1].right = nd
        st.append(nd)
    return tlist(st[0])
def maxtree_nested(nums):
    if not nums: return None
    m = nums.index(max(nums))
    return [nums[m], maxtree_nested(nums[:m]), maxtree_nested(nums[m + 1:])]
def maxtree_b(nums): return nested_level(maxtree_nested(nums))
check(maxtree, maxtree_b, lambda: [R.sample(range(0, 40), ri(1, 15))])
P(654, "constructMaximumBinaryTree", [["nums", "number[]"]], "TreeNode",
f"""`nums` holds distinct integers. Build a tree from it recursively: the root is the largest element; the elements to its left in the array form the left subtree and the elements to its right form the right subtree, each built the same way. An empty part gives no child.

{TOUT}

Constraints: 1 ≤ nums.length ≤ 1800, 0 ≤ nums[i] ≤ 10⁵, all distinct.""", maxtree,
 [[[3, 2, 1, 6, 0, 5]], [[3, 2, 1]], [[1, 4]], [[7]]]
 + [[R.sample(range(0, 1000), ri(2, 100))] for _ in range(4)] + [[R.sample(range(0, 100001), 1800)]])

# ---------------- 998 ----------------
def ins_max(root, val):
    r = troot(root)
    def f(t):
        if t is None or val > t.val: return TreeNode(val, t, None)
        t.right = f(t.right); return t
    return tlist(f(r))
def ins_max_b(root, val): return maxtree_b(vals_of(root) + [val])
def g998():
    vs = R.sample(range(1, 40), ri(2, 15)); return [maxtree(vs[1:]), vs[0]]
check(ins_max, ins_max_b, g998)
def c998(n, mode=0):
    vs = R.sample(range(1, 5001), n + 1)
    v = vs.pop() if mode == 0 else (max(vs) if mode == 1 else min(vs))
    vs.remove(v) if mode else None
    return [maxtree(vs), v]
P(998, "insertIntoMaxTree", [["root", "TreeNode"], ["val", "number"]], "TreeNode",
f"""A maximum tree is built from an array of distinct numbers: its root is the largest element, the part of the array left of it builds the left subtree and the part right of it builds the right subtree, recursively.

`root` is the maximum tree of some hidden array `a`. Return the maximum tree of `a` with `val` appended at the end. `val` differs from every value in the tree.

{TIN} {TOUT}

Constraints: 1 ≤ nodes ≤ 1300, 1 ≤ val, node values ≤ 5000, all distinct.""", ins_max,
 [[[4, 1, 3, None, None, 2], 5], [[5, 2, 4, None, 1], 3], [[5, 2, 3, None, 1], 4], [[1], 9]]
 + [c998(ri(5, 100)) for _ in range(3)] + [c998(100, 1), c998(100, 2), c998(1300)])

# ---------------- 889 ----------------
def pre_post(preorder, postorder):
    root = TreeNode(preorder[0]); st = [root]; j = 0
    for v in preorder[1:]:
        nd = TreeNode(v)
        while st[-1].val == postorder[j]: st.pop(); j += 1
        if st[-1].left is None: st[-1].left = nd
        else: st[-1].right = nd
        st.append(nd)
    return tlist(root)
def pre_post_b(preorder, postorder):
    def f(pr, po):
        if not pr: return None
        if len(pr) == 1: return [pr[0], None, None]
        k = po.index(pr[1]) + 1
        return [pr[0], f(pr[1:k + 1], po[:k]), f(pr[k + 1:], po[k:-1])]
    return nested_level(f(preorder, postorder))
def ptree(n):
    return shape(n, iter(R.sample(range(1, n + 1), n)))
def g889():
    t = ptree(ri(1, 15)); return [pre(t), post(t)]
check(pre_post, pre_post_b, g889)
for _ in range(100):
    t = ptree(ri(1, 30)); res = troot(pre_post(pre(t), post(t)))
    assert pre(res) == pre(t) and post(res) == post(t)
def c889(n):
    t = ptree(n); return [pre(t), post(t)]
P(889, "constructFromPrePost", [["preorder", "number[]"], ["postorder", "number[]"]], "TreeNode",
f"""A binary tree whose values are `1..n` (each once) has preorder traversal `preorder` and postorder traversal `postorder`. Return a tree with these two traversals.

These traversals cannot tell a lone left child from a lone right child, so use this rule: whenever a node has exactly one child, make it the left child. Under that rule the answer is unique.

{TOUT}

Constraints: 1 ≤ n ≤ 1400, both arrays are permutations of `1..n` and come from the same binary tree.""", pre_post,
 [[[1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1]], [[1, 2, 3], [3, 2, 1]], [[1], [1]],
  [[2, 1], [1, 2]]] + [c889(ri(5, 100)) for _ in range(4)] + [c889(1400)])

# ---------------- 1008 ----------------
def bst_pre(preorder):
    i = [0]
    def f(bound):
        if i[0] == len(preorder) or preorder[i[0]] > bound: return None
        nd = TreeNode(preorder[i[0]]); i[0] += 1
        nd.left = f(nd.val); nd.right = f(bound); return nd
    return tlist(f(float('inf')))
def bst_pre_b(preorder): return tlist(bst_ins_list(preorder))
def g1008():
    t = rbst(ri(1, 15), 1, 40); return [pre(troot(t))]
check(bst_pre, bst_pre_b, g1008)
def c1008(n, hi):
    return [pre(troot(rbst(n, 1, hi)))]
P(1008, "bstFromPreorder", [["preorder", "number[]"]], "TreeNode",
f"""`preorder` is the preorder traversal of a binary search tree with distinct values (every left descendant is smaller than its ancestor, every right descendant is larger). Rebuild the tree and return its root.

{TOUT}

Constraints: 1 ≤ preorder.length ≤ 1300, 1 ≤ preorder[i] ≤ 10⁵, all distinct, and some BST has this preorder.""", bst_pre,
 [[[8, 5, 1, 7, 10, 12]], [[1, 3]], [[4, 2, 1, 3, 6, 5, 7]], [[9]],
  [list(range(600, 0, -1))], [list(range(1, 601))]]
 + [c1008(ri(5, 100), 1000) for _ in range(3)] + [c1008(1300, 100000)])

dump(__file__)

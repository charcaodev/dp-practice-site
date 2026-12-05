from pk import *

TNOTE = "Trees are `TreeNode` objects with `val`, `left` and `right`. Test inputs are shown in level order."

# ---------- shared helpers ----------
def shape(n):
    """random binary tree shape with exactly n nodes (value 0), as a level-order list"""
    root = TreeNode(0); slots = [(root, 0), (root, 1)]
    for _ in range(n - 1):
        i = ri(0, len(slots) - 1); slots[i], slots[-1] = slots[-1], slots[i]
        nd, side = slots.pop(); c = TreeNode(0)
        if side: nd.right = c
        else: nd.left = c
        slots += [(c, 0), (c, 1)]
    return tlist(root)
def dtree(n, lo=0, hi=10**5):
    """random tree shape with distinct values"""
    shp = shape(n); k = sum(v is not None for v in shp)
    vals = iter(R.sample(range(lo, hi + 1), k))
    return [None if v is None else next(vals) for v in shp]
def ptree(n):
    """random tree shape with values a permutation of 1..k"""
    shp = shape(n); k = sum(v is not None for v in shp)
    p = list(range(1, k + 1)); R.shuffle(p); it = iter(p)
    return [None if v is None else next(it) for v in shp]
def chain(vals, pattern="R"):
    root = None; cur = None
    for i, v in enumerate(vals):
        nd = TreeNode(v)
        if root is None: root = nd
        else:
            side = pattern[i % len(pattern)]
            if side == "L": cur.left = nd
            else: cur.right = nd
        cur = nd
    return tlist(root)
def tvals(a): return [v for v in a if v is not None]
def tinfo(a):
    """brute helper: adj (undirected, by value), parent, depth, direction labels"""
    root = troot(a); adj = defaultdict(list); par = {}; dep = {}; lab = {}
    if root is None: return adj, par, dep, lab, None
    par[root.val] = None; dep[root.val] = 0; st = [root]
    while st:
        nd = st.pop(); adj[nd.val]
        for ch, s in ((nd.left, "L"), (nd.right, "R")):
            if ch:
                adj[nd.val].append(ch.val); adj[ch.val].append(nd.val)
                par[ch.val] = nd.val; dep[ch.val] = dep[nd.val] + 1
                lab[(nd.val, ch.val)] = s; lab[(ch.val, nd.val)] = "U"; st.append(ch)
    return adj, par, dep, lab, root.val
def bfs(adj, s):
    d = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in d: d[v] = d[u] + 1; q.append(v)
    return d
def anc(par, v):
    out = []
    while v is not None: out.append(v); v = par[v]
    return out
def rtree_edges(n, base=0):
    """random tree on n nodes labelled base..base+n-1"""
    p = list(range(n)); R.shuffle(p)
    return [[p[ri(0, i - 1)] + base, p[i] + base] for i in range(1, n)]
def gadj(n, edges, base=0):
    adj = defaultdict(list)
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    for i in range(base, base + n): adj[i]
    return adj

# ---------------- 1257 Smallest Common Region ----------------
def region(regions, region1, region2):
    par = {}
    for r in regions:
        for c in r[1:]: par[c] = r[0]
    seen = set(); x = region1
    while x is not None: seen.add(x); x = par.get(x)
    x = region2
    while x not in seen: x = par[x]
    return x
def region_b(regions, region1, region2):
    ch = defaultdict(list)
    for r in regions: ch[r[0]] += r[1:]
    def desc(x):
        out = {x}; st = [x]
        while st:
            for c in ch[st.pop()]: out.add(c); st.append(c)
        return out
    names = {x for r in regions for x in r}
    best = None
    for x in names:
        d = desc(x)
        if region1 in d and region2 in d and (best is None or len(d) < best[0]): best = (len(d), x)
    return best[1]
def gen_regions(n):
    names = set()
    while len(names) < n: names.add(word(ri(3, 7), "abcdefghijklmnopqrstuvwxyz").capitalize())
    names = list(names); R.shuffle(names)
    ch = defaultdict(list)
    for i in range(1, n): ch[names[ri(0, i - 1)]].append(names[i])
    regs = [[p] + c for p, c in ch.items()]; R.shuffle(regs)
    return regs, names
def regcase(n):
    regs, names = gen_regions(n)
    return [regs, R.choice(names), R.choice(names)]
check(region, region_b, lambda: regcase(ri(2, 12)), 300)
P(1257, "findSmallestRegion", [["regions", "string[][]"], ["region1", "string"], ["region2", "string"]], "string",
"""Regions are nested inside each other like a family tree. Each list `regions[i]` starts with a region and is followed by every region directly inside it. A region that contains another region (directly or through a chain) is larger than it. Every region name is unique, every region except one (the outermost) is directly inside exactly one other region, and each region starts at most one list.

A region counts as containing itself. Return the smallest region that contains both `region1` and `region2`.

Constraints: 2 ≤ total regions ≤ 1500, each name is 3 to 7 letters, `region1` and `region2` both appear in `regions` (they may be equal).""", region,
 [[[["World", "Asia", "Europe"], ["Asia", "Japan", "India"], ["Europe", "France"], ["France", "Paris", "Lyon"]], "Paris", "India"],
  [[["World", "Asia", "Europe"], ["Asia", "Japan", "India"], ["Europe", "France"], ["France", "Paris", "Lyon"]], "Lyon", "Europe"],
  [[["Earth", "Mars"]], "Mars", "Mars"]]
 + [regcase(ri(2, 40)) for _ in range(6)] + [regcase(1500)])

# ---------------- 1644 LCA II ----------------
def lca2(root, p, q):
    r = troot(root); cnt = [0]
    def f(nd):
        if not nd: return None
        l, rr = f(nd.left), f(nd.right)
        if nd.val == p or nd.val == q: cnt[0] += 1; return nd
        if l and rr: return nd
        return l or rr
    res = f(r)
    return res.val if cnt[0] == 2 else -1
def lca2_b(root, p, q):
    adj, par, dep, lab, rt = tinfo(root)
    if p not in par or q not in par: return -1
    a = set(anc(par, p))
    for x in anc(par, q):
        if x in a: return x
def lca2case(n):
    t = dtree(n, 0, 60); vs = tvals(t)
    p, q = R.sample(range(0, 61), 2) if R.random() < .3 else R.sample(vs, 2) if len(vs) >= 2 else (vs[0], vs[0] + 1)
    return [t, p, q]
check(lca2, lca2_b, lambda: lca2case(ri(1, 15)), 400)
big2 = dtree(800, 0, 10**5); bv = tvals(big2)
P(1644, "lowestCommonAncestor", [["root", "TreeNode"], ["p", "number"], ["q", "number"]], "number",
"""Given a binary tree with distinct values and two different values `p` and `q`, return the value of their lowest common ancestor: the deepest node that has both the node with value `p` and the node with value `q` in its subtree (a node is in its own subtree).

Unlike the usual version, `p` or `q` may not occur in the tree at all. If either one is missing, return `-1`.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 0 ≤ val ≤ 10⁵, values are distinct, 0 ≤ p, q ≤ 10⁵, p ≠ q.""", lca2,
 [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4],
  [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 10], [[1], 1, 2], [[1, 2], 2, 1]]
 + [lca2case(ri(2, 60)) for _ in range(5)]
 + [[big2] + R.sample(bv, 2), [dtree(500, 0, 10**5), bv[-1], next(v for v in range(100001) if v not in set(bv))]]
 + [[chain(list(range(1, 1001)), "LR"), 1000, 999], [chain(list(range(1, 1001))), 1000, 5000]])

# ---------------- 1650 LCA III ----------------
def lca3(parent, p, q):
    a, b = p, q
    while a != b:
        a = q if a == -1 else parent[a]
        b = p if b == -1 else parent[b]
    return a
def lca3_b(parent, p, q):
    seen = set(); x = p
    while x != -1: seen.add(x); x = parent[x]
    x = q
    while x not in seen: x = parent[x]
    return x
def par_case(n, deep=False):
    if deep:
        perm = list(range(n)); R.shuffle(perm); parent = [-1] * n
        for i in range(1, n): parent[perm[i]] = perm[i - 1] if R.random() < .97 or i < 2 else perm[i - 2]
        # keep binary: at most two children per node by construction (chain plus occasional sibling)
    else:
        shp = troot(shape(n)); order = []; q = deque([(shp, -1)])
        while q:
            nd, pi = q.popleft(); idx = len(order); order.append(pi)
            for c in (nd.left, nd.right):
                if c: q.append((c, idx))
        k = len(order); perm = list(range(k)); R.shuffle(perm); parent = [-1] * k
        for i in range(k): parent[perm[i]] = -1 if order[i] == -1 else perm[order[i]]
    m = len(parent)
    p, q = (R.sample(range(m), 2) if m >= 2 else (0, 0))
    return [parent, p, q]
check(lca3, lca3_b, lambda: par_case(ri(1, 15)), 400)
check(lca3, lca3_b, lambda: par_case(ri(3, 15), True), 200)
P(1650, "lowestCommonAncestor", [["parent", "number[]"], ["p", "number"], ["q", "number"]], "number",
"""A binary tree has nodes numbered `0` to `n − 1`, but you are not told the root or the children. You only know each node's parent pointer: `parent[i]` is the parent of node `i`, or `-1` if node `i` is the root.

Given two nodes `p` and `q`, return their lowest common ancestor: the deepest node that has both `p` and `q` in its subtree (a node is in its own subtree). Try to do it by walking only along parent pointers, using O(1) extra space.

Constraints: 1 ≤ n ≤ 3000, exactly one `parent[i]` is −1, the pointers form one binary tree of height at most 1000, 0 ≤ p, q < n (p may equal q).""", lca3,
 [[[-1, 0, 0, 1, 1, 2], 3, 4], [[-1, 0, 0, 1, 1, 2], 4, 5], [[1, -1, 0], 2, 1], [[-1], 0, 0]]
 + [par_case(ri(2, 50)) for _ in range(5)] + [par_case(3000), par_case(1000, True)])

# ---------------- 1676 LCA IV ----------------
def lca4(root, nodes):
    s = set(nodes)
    def f(nd):
        if not nd or nd.val in s: return nd
        l, r = f(nd.left), f(nd.right)
        return nd if l and r else (l or r)
    return f(troot(root)).val
def lca4_b(root, nodes):
    adj, par, dep, lab, rt = tinfo(root)
    common = None
    for v in nodes:
        a = set(anc(par, v)); common = a if common is None else common & a
    return max(common, key=lambda x: dep[x])
def lca4case(n):
    t = dtree(n, 0, 10**5); vs = tvals(t)
    return [t, R.sample(vs, ri(1, min(len(vs), 6)))]
check(lca4, lca4_b, lambda: lca4case(ri(1, 15)), 400)
big4 = dtree(900)
P(1676, "lowestCommonAncestor", [["root", "TreeNode"], ["nodes", "number[]"]], "number",
"""Given a binary tree with distinct values and a list `nodes` of values that all occur in the tree, return the value of the lowest common ancestor of all those nodes: the deepest node whose subtree contains every one of them (a node is in its own subtree).

""" + TNOTE + """

Constraints: 1 ≤ tree nodes ≤ 2000, 0 ≤ val ≤ 10⁵, values are distinct, 1 ≤ nodes.length ≤ tree nodes, the entries of `nodes` are distinct and all in the tree.""", lca4,
 [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [4, 7]], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [7, 6, 2, 4]],
  [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], [2]], [[1, 2, 3], [2, 3, 1]]]
 + [lca4case(ri(2, 60)) for _ in range(5)]
 + [[big4, R.sample(tvals(big4), 40)], (lambda t: [t, tvals(t)])(dtree(500)), [chain(list(range(1000))), [999, 500, 700]]])

# ---------------- 1740 Find Distance ----------------
def fdist(root, p, q):
    res = [0]
    def f(nd):  # returns depth below nd at which p/q found, or -1
        if not nd: return -1
        l, r = f(nd.left), f(nd.right)
        if nd.val in (p, q):
            if p == q: res[0] = 0; return -1
            if l >= 0 or r >= 0: res[0] = max(l, r) + 1; return -1
            return 0
        if l >= 0 and r >= 0: res[0] = l + r + 2; return -1
        if l >= 0: return l + 1
        if r >= 0: return r + 1
        return -1
    f(troot(root)); return res[0]
def fdist_b(root, p, q):
    adj = tinfo(root)[0]
    return bfs(adj, p)[q]
def fdcase(n):
    t = dtree(n, 0, 10**5); vs = tvals(t)
    return [t, R.choice(vs), R.choice(vs)]
check(fdist, fdist_b, lambda: fdcase(ri(1, 15)), 400)
big5 = dtree(2000)
P(1740, "findDistance", [["root", "TreeNode"], ["p", "number"], ["q", "number"]], "number",
"""Given a binary tree with distinct values and two values `p` and `q` that both occur in it, return the distance between their nodes: the number of edges on the path joining them.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 0 ≤ val ≤ 10⁵, values are distinct, p and q are in the tree (p may equal q).""", fdist,
 [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 0], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 7],
  [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 5], [[1, 2], 1, 2]]
 + [fdcase(ri(2, 60)) for _ in range(5)]
 + [[big5] + R.sample(tvals(big5), 2), [chain(list(range(1000)), "LLR"), 0, 999]])

# ---------------- 2096 Step-By-Step Directions ----------------
def steps(root, startValue, destValue):
    r = troot(root)
    # iterative DFS keeping parent links (avoids quadratic strings)
    par = {r.val: (None, "")}; st = [r]
    while st:
        nd = st.pop()
        for c, d in ((nd.left, "L"), (nd.right, "R")):
            if c: par[c.val] = (nd.val, d); st.append(c)
    def up(t):
        out = []
        while par[t][0] is not None: out.append(par[t][1]); t = par[t][0]
        return out[::-1]
    a, b = up(startValue), up(destValue); i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]: i += 1
    return "U" * (len(a) - i) + "".join(b[i:])
def steps_b(root, startValue, destValue):
    adj, par, dep, lab, rt = tinfo(root)
    prev = {startValue: None}; q = deque([startValue])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in prev: prev[v] = u; q.append(v)
    out = []; x = destValue
    while prev[x] is not None: out.append(lab[(prev[x], x)]); x = prev[x]
    return "".join(out[::-1])
def stcase(n):
    t = ptree(n); k = len(tvals(t))
    return [t] + R.sample(range(1, k + 1), 2)
check(steps, steps_b, lambda: stcase(ri(2, 15)), 400)
P(2096, "getDirections", [["root", "TreeNode"], ["startValue", "number"], ["destValue", "number"]], "string",
"""A binary tree has `n` nodes whose values are exactly `1` to `n`. Return the shortest route from the node with value `startValue` to the node with value `destValue` as a string of moves: `'L'` goes to the left child, `'R'` goes to the right child, and `'U'` goes to the parent. (In a tree this shortest route is unique.)

""" + TNOTE + """

Constraints: 2 ≤ n ≤ 2000, the values are a permutation of 1..n, 1 ≤ startValue, destValue ≤ n, startValue ≠ destValue.""", steps,
 [[[5, 1, 2, 3, None, 6, 4], 3, 6], [[2, 1], 2, 1], [[2, 1], 1, 2], [[1, 2, 3, 4, 5], 4, 5]]
 + [stcase(ri(2, 60)) for _ in range(5)]
 + [stcase(2000), [chain(list(range(1, 1001)), "LR"), 1000, 1]])

# ---------------- 2277 Closest Node to Path in Tree ----------------
def closest_path(n, edges, query):
    adj = gadj(n, edges); par = [-1] * n; dep = [0] * n; seen = [False] * n; seen[0] = True; q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; dep[v] = dep[u] + 1; q.append(v)
    def lca(a, b):
        while dep[a] > dep[b]: a = par[a]
        while dep[b] > dep[a]: b = par[b]
        while a != b: a = par[a]; b = par[b]
        return a
    out = []
    for s, e, x in query:
        out.append(max((lca(s, e), lca(s, x), lca(e, x)), key=lambda v: dep[v]))
    return out
def closest_path_b(n, edges, query):
    adj = gadj(n, edges); D = [bfs(adj, i) for i in range(n)]
    out = []
    for s, e, x in query:
        path = [v for v in range(n) if D[s][v] + D[v][e] == D[s][e]]
        out.append(min(path, key=lambda v: D[x][v]))
    return out
def cpcase(n, m):
    return [n, rtree_edges(n), [[ri(0, n - 1), ri(0, n - 1), ri(0, n - 1)] for _ in range(m)]]
check(closest_path, closest_path_b, lambda: cpcase(ri(1, 12), ri(1, 8)), 300)
def deep_edges(n):
    p = list(range(n)); R.shuffle(p)
    return [[p[i - 1] if R.random() < .9 else p[ri(0, i - 1)], p[i]] for i in range(1, n)]
P(2277, "closestNode", [["n", "number"], ["edges", "number[][]"], ["query", "number[][]"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n − 1`; `edges[i] = [u, v]` is an undirected edge. For each `query[i] = [start, end, node]`, look at the nodes on the unique path from `start` to `end` (both ends included) and find the one closest to `node` (fewest edges away). That node is unique.

Return an array whose `i`-th entry answers `query[i]`.

Constraints: 1 ≤ n ≤ 1000, edges.length = n − 1 and they form a tree, 1 ≤ query.length ≤ 1000, 0 ≤ start, end, node < n.""", closest_path,
 [[7, [[0, 1], [0, 2], [0, 3], [1, 4], [2, 5], [2, 6]], [[5, 3, 4], [5, 3, 6]]],
  [3, [[0, 1], [1, 2]], [[0, 1, 2]]], [3, [[0, 1], [1, 2]], [[0, 0, 0]]], [1, [], [[0, 0, 0]]]]
 + [cpcase(ri(2, 40), ri(1, 20)) for _ in range(5)]
 + [cpcase(1000, 500), [1000, deep_edges(1000), [[ri(0, 999), ri(0, 999), ri(0, 999)] for _ in range(300)]]])

# ---------------- 742 Closest Leaf ----------------
def cleaf(root, k):
    r = troot(root); INF = (10**9, 0)
    down = {}
    def f(nd):
        if not nd: return INF
        if not nd.left and not nd.right: res = (0, nd.val)
        else:
            a, b = f(nd.left), f(nd.right); m = min(a, b); res = (m[0] + 1, m[1])
        down[nd.val] = res; return res
    f(r)
    path = []
    def g(nd):
        if not nd: return False
        path.append(nd.val)
        if nd.val == k or g(nd.left) or g(nd.right): return True
        path.pop(); return False
    g(r)
    best = INF
    for i, v in enumerate(reversed(path)):
        best = min(best, (i + down[v][0], down[v][1]))
    return best[1]
def cleaf_b(root, k):
    adj, par, dep, lab, rt = tinfo(root)
    d = bfs(adj, k)
    leaves = [v for v in par if not any(par.get(c) == v for c in adj[v])]
    return min(leaves, key=lambda v: (d[v], v))
def clcase(n):
    t = dtree(n, 1, 1000); return [t, R.choice(tvals(t))]
check(cleaf, cleaf_b, lambda: clcase(ri(1, 15)), 400)
P(742, "findClosestLeaf", [["root", "TreeNode"], ["k", "number"]], "number",
"""Given a binary tree with distinct values and a value `k` that occurs in it, find the leaf nearest to the node with value `k`, where distance is the number of edges on the path between two nodes. A leaf is a node with no children (so the root is a leaf only if the tree has one node).

Return the value of that leaf. If several leaves are equally near, return the smallest of their values.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 1000, 1 ≤ val ≤ 1000, values are distinct, k is in the tree.""", cleaf,
 [[[1, 3, 2], 1], [[1], 1], [[1, 2, 3, 4, None, None, None, 5, None, 6], 2], [[1, 2, 3, None, 4, 5], 1]]
 + [clcase(ri(2, 60)) for _ in range(5)]
 + [clcase(1000), [chain(list(range(1, 1001))), 1]])

# ---------------- 863 All Nodes Distance K ----------------
def distk(root, target, k):
    r = troot(root); par = {}; st = [r]; byval = {}
    while st:
        nd = st.pop(); byval[nd.val] = nd
        for c in (nd.left, nd.right):
            if c: par[c] = nd; st.append(c)
    frontier = [byval[target]]; seen = {byval[target]}
    for _ in range(k):
        nxt = []
        for nd in frontier:
            for c in (nd.left, nd.right, par.get(nd)):
                if c and c not in seen: seen.add(c); nxt.append(c)
        frontier = nxt
    return sorted(nd.val for nd in frontier)
def distk_b(root, target, k):
    adj, par, dep, lab, rt = tinfo(root)
    ta = anc(par, target); out = []
    for v in par:
        va = set(anc(par, v)); l = next(x for x in ta if x in va)
        if dep[v] + dep[target] - 2 * dep[l] == k: out.append(v)
    return sorted(out)
def dkcase(n, kk=8):
    t = dtree(n, 0, 500); return [t, R.choice(tvals(t)), ri(0, kk)]
check(distk, distk_b, lambda: dkcase(ri(1, 15)), 400)
P(863, "distanceK", [["root", "TreeNode"], ["target", "number"], ["k", "number"]], "number[]",
"""Given a binary tree with distinct values, a value `target` that occurs in it, and an integer `k`, return the values of all nodes exactly `k` edges away from the node with value `target`. The answer may be in any order.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 500, 0 ≤ val ≤ 500, values are distinct, target is in the tree, 0 ≤ k ≤ 1000.""", distk,
 [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 2], [[1], 1, 3], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 3, 0]]
 + [dkcase(ri(2, 60)) for _ in range(5)]
 + [dkcase(500, 20), [chain(list(range(500)), "LR"), 250, 100], [chain(list(range(500))), 0, 1000]], cmp="sorted")

# ---------------- 2385 Infection Time ----------------
def infect(root, start):
    best = [0]
    def f(nd):  # returns (height, dist to start or -1)
        if not nd: return (-1, -1)
        (hl, dl), (hr, dr) = f(nd.left), f(nd.right)
        h = max(hl, hr) + 1
        if nd.val == start: best[0] = max(best[0], h); return (h, 0)
        if dl >= 0: best[0] = max(best[0], dl + 1 + hr + 1); return (h, dl + 1)
        if dr >= 0: best[0] = max(best[0], dr + 1 + hl + 1); return (h, dr + 1)
        return (h, -1)
    f(troot(root)); return best[0]
def infect_b(root, start):
    return max(bfs(tinfo(root)[0], start).values())
def incase(n):
    t = dtree(n, 1, 10**5); return [t, R.choice(tvals(t))]
check(infect, infect_b, lambda: incase(ri(1, 15)), 400)
P(2385, "amountOfTime", [["root", "TreeNode"], ["start", "number"]], "number",
"""A binary tree has distinct values. At minute 0, the node with value `start` becomes infected. Every minute after that, each uninfected node next to an infected node (its parent or a child) becomes infected.

Return the number of minutes until every node is infected.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 1 ≤ val ≤ 10⁵, values are distinct, start is in the tree.""", infect,
 [[[1, 5, 3, None, 4, 10, 6, 9, 2], 3], [[1], 1], [[1, 2, None, 3, None, 4], 4]]
 + [incase(ri(2, 60)) for _ in range(5)]
 + [incase(2000), [chain(list(range(1, 1001)), "LR"), 500]])

# ---------------- 3372 Target Nodes I ----------------
def tgt1(edges1, edges2, k):
    def counts(edges, lim):
        n = len(edges) + 1; adj = gadj(n, edges); out = []
        if lim < 0: return [0] * n
        for s in range(n):
            d = {s: 0}; q = deque([s]); c = 0
            while q:
                u = q.popleft(); c += 1
                if d[u] == lim: continue
                for v in adj[u]:
                    if v not in d: d[v] = d[u] + 1; q.append(v)
            out.append(c)
        return out
    best2 = max(counts(edges2, k - 1))
    return [c + best2 for c in counts(edges1, k)]
def tgt1_b(edges1, edges2, k):
    n, m = len(edges1) + 1, len(edges2) + 1; out = []
    for i in range(n):
        best = 0
        for u in range(n):
            for v in range(m):
                adj = gadj(n + m, edges1 + [[a + n, b + n] for a, b in edges2] + [[u, v + n]])
                best = max(best, sum(1 for x in bfs(adj, i).values() if x <= k))
        out.append(best)
    return out
def t1case(n, m, kk):
    return [rtree_edges(n), rtree_edges(m), ri(0, kk)]
check(tgt1, tgt1_b, lambda: t1case(ri(2, 6), ri(2, 6), 5), 120)
P(3372, "maxTargetNodes", [["edges1", "number[][]"], ["edges2", "number[][]"], ["k", "number"]], "number[]",
"""You have two separate undirected trees. The first has `n` nodes numbered `0` to `n − 1` with edges `edges1`; the second has `m` nodes numbered `0` to `m − 1` with edges `edges2`.

Node `v` is a *target* of node `u` if the path between them has at most `k` edges. Every node is a target of itself.

For each node `i` of the first tree, you may add exactly one edge joining any node of the first tree to any node of the second tree. Return an array whose `i`-th entry is the largest possible number of targets of node `i` in the joined tree. Each query is independent: the added edge is removed before the next one.

Constraints: 2 ≤ n, m ≤ 500, both edge lists form trees, 0 ≤ k ≤ 1000.""", tgt1,
 [[[[0, 1], [0, 2], [2, 3], [2, 4]], [[0, 1], [0, 2], [0, 3], [2, 7], [1, 4], [4, 5], [4, 6]], 2],
  [[[0, 1], [0, 2], [0, 3], [0, 4]], [[0, 1], [1, 2], [2, 3]], 1],
  [[[0, 1]], [[0, 1]], 0], [[[0, 1], [1, 2]], [[0, 1]], 1000]]
 + [t1case(ri(2, 30), ri(2, 30), 8) for _ in range(5)]
 + [t1case(400, 400, 6), [[[i - 1, i] for i in range(1, 300)], rtree_edges(300), 50]])

# ---------------- 3373 Target Nodes II ----------------
def tgt2(edges1, edges2):
    def col(edges):
        n = len(edges) + 1; adj = gadj(n, edges); c = [-1] * n; c[0] = 0; st = [0]
        while st:
            u = st.pop()
            for v in adj[u]:
                if c[v] < 0: c[v] = c[u] ^ 1; st.append(v)
        return c
    c1, c2 = col(edges1), col(edges2)
    o1 = sum(c1); o2 = sum(c2); best2 = max(o2, len(c2) - o2)
    return [(o1 if x else len(c1) - o1) + best2 for x in c1]
def tgt2_b(edges1, edges2):
    n, m = len(edges1) + 1, len(edges2) + 1; out = []
    for i in range(n):
        best = 0
        for u in range(n):
            for v in range(m):
                adj = gadj(n + m, edges1 + [[a + n, b + n] for a, b in edges2] + [[u, v + n]])
                best = max(best, sum(1 for x in bfs(adj, i).values() if x % 2 == 0))
        out.append(best)
    return out
check(tgt2, tgt2_b, lambda: [rtree_edges(ri(2, 6)), rtree_edges(ri(2, 6))], 120)
P(3373, "maxTargetNodes", [["edges1", "number[][]"], ["edges2", "number[][]"]], "number[]",
"""You have two separate undirected trees. The first has `n` nodes numbered `0` to `n − 1` with edges `edges1`; the second has `m` nodes numbered `0` to `m − 1` with edges `edges2`.

Node `v` is a *target* of node `u` if the path between them has an even number of edges. Every node is a target of itself.

For each node `i` of the first tree, you may add exactly one edge joining any node of the first tree to any node of the second tree. Return an array whose `i`-th entry is the largest possible number of targets of node `i` in the joined tree. Each query is independent: the added edge is removed before the next one.

Constraints: 2 ≤ n, m ≤ 1500, both edge lists form trees.""", tgt2,
 [[[[0, 1], [0, 2], [2, 3], [2, 4]], [[0, 1], [0, 2], [0, 3], [2, 7], [1, 4], [4, 5], [4, 6]]],
  [[[0, 1], [0, 2], [0, 3], [0, 4]], [[0, 1], [1, 2], [2, 3]]],
  [[[0, 1]], [[0, 1]]]]
 + [[rtree_edges(ri(2, 30)), rtree_edges(ri(2, 30))] for _ in range(5)]
 + [[rtree_edges(800), rtree_edges(700)], [[[i - 1, i] for i in range(1, 600)], [[0, i] for i in range(1, 500)]]])

# ---------------- 3558 Assign Edge Weights I ----------------
def eweights(edges):
    n = len(edges) + 1; adj = gadj(n, edges, 1)
    d = bfs(adj, 1); D = max(d.values())
    return pow(2, D - 1, MOD)
def eweights_b(edges):
    n = len(edges) + 1; adj = gadj(n, edges, 1)
    prev = {1: None}; q = deque([1]); last = 1
    while q:
        u = q.popleft(); last = u
        for v in adj[u]:
            if v not in prev: prev[v] = u; q.append(v)
    L = 0; x = last
    while prev[x] is not None: L += 1; x = prev[x]
    return sum(1 for w in product([1, 2], repeat=L) if sum(w) % 2 == 1) % MOD
check(eweights, eweights_b, lambda: [rtree_edges(ri(2, 12), 1)], 300)
P(3558, "assignEdgeWeights", [["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes numbered `1` to `n`, rooted at node `1`, with edges `edges[i] = [u, v]`. Every edge must be given a weight of either 1 or 2; the cost of a path is the sum of its edge weights.

Pick any node `x` of greatest depth (farthest from the root). Count the ways to assign weights to the edges on the path from node `1` to `x` so that the path's cost is odd. (Edges off that path are ignored. The count does not depend on which deepest node you pick.) Return the count modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 10⁵ (tests use n ≤ 1500), `edges` forms a tree on nodes 1..n.""", eweights,
 [[[[1, 2]]], [[[1, 2], [1, 3], [3, 4], [3, 5]]], [[[1, 2], [2, 3], [3, 4]]]]
 + [[rtree_edges(ri(2, 30), 1)] for _ in range(5)]
 + [[rtree_edges(1500, 1)], [[[i, i + 1] for i in range(1, 1500)]], [[[1, i] for i in range(2, 500)]]])

# ---------------- 3820 Pythagorean Distance Nodes ----------------
def pyth(n, edges, x, y, z):
    adj = gadj(n, edges); dx, dy, dz = bfs(adj, x), bfs(adj, y), bfs(adj, z); c = 0
    for u in range(n):
        a, b, cc = sorted((dx[u], dy[u], dz[u]))
        if a * a + b * b == cc * cc: c += 1
    return c
def pyth_b(n, edges, x, y, z):
    INF = 10**9; D = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for u, v in edges: D[u][v] = D[v][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]: D[i][j] = D[i][k] + D[k][j]
    c = 0
    for u in range(n):
        p, q, r = D[u][x], D[u][y], D[u][z]
        if p * p + q * q == r * r or p * p + r * r == q * q or q * q + r * r == p * p: c += 1
    return c
def pycase(n):
    return [n, rtree_edges(n)] + R.sample(range(n), 3)
check(pyth, pyth_b, lambda: pycase(ri(3, 14)), 300)
def pyline(n):
    return [n, [[i, i + 1] for i in range(n - 1)]] + R.sample(range(n), 3)
P(3820, "specialNodes", [["n", "number"], ["edges", "number[][]"], ["x", "number"], ["y", "number"], ["z", "number"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n − 1`; `edges[i] = [u, v]` is an edge of length 1. You are also given three different nodes `x`, `y` and `z`.

For a node `u`, let its distances (in edges) to `x`, `y` and `z`, sorted, be `a ≤ b ≤ c`. Node `u` is *special* if `a² + b² = c²`. Return the number of special nodes.

Constraints: 3 ≤ n ≤ 1500, `edges` forms a tree, x, y, z are distinct nodes.""", pyth,
 [[4, [[0, 1], [0, 2], [0, 3]], 1, 2, 3], [5, [[0, 1], [1, 2], [2, 3], [3, 4]], 0, 3, 4], [3, [[0, 1], [1, 2]], 0, 1, 2]]
 + [pycase(ri(3, 40)) for _ in range(5)] + [pyline(60), pycase(1500), pyline(1200)])

# ---------------- 98 Validate BST ----------------
def isbst(root):
    prev = [None]; ok = [True]
    def f(nd):
        if not nd or not ok[0]: return
        f(nd.left)
        if prev[0] is not None and nd.val <= prev[0]: ok[0] = False
        prev[0] = nd.val; f(nd.right)
    f(troot(root)); return ok[0]
def isbst_b(root):
    def sub(nd):
        if not nd: return []
        return [nd[0]] + sub(nd[1]) + sub(nd[2])
    def ok(nd):
        if not nd: return True
        return all(v < nd[0] for v in sub(nd[1])) and all(v > nd[0] for v in sub(nd[2])) and ok(nd[1]) and ok(nd[2])
    return ok(build(root))
def bstcase(n, lo=-20, hi=20):
    r = R.random()
    if r < .4: return [rbst(n, lo, hi)]
    if r < .7:
        t = rbst(n, lo, hi); idx = [i for i, v in enumerate(t) if v is not None]
        t[R.choice(idx)] = ri(lo, hi); return [t]
    return [rtree(n, lo, hi)]
check(isbst, isbst_b, lambda: bstcase(ri(1, 12)), 600)
bigb = rbst(500, -2**31, 2**31 - 1)
bad = bigb[:]; ii = [i for i, v in enumerate(bad) if v is not None][-1]; bad[ii] = bad[0]
P(98, "isValidBST", [["root", "TreeNode"]], "boolean",
"""Return whether a binary tree is a valid binary search tree: for every node, every value in its left subtree is strictly smaller than the node's value, and every value in its right subtree is strictly larger.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, −2³¹ ≤ val ≤ 2³¹ − 1.""", isbst,
 [[[2, 1, 3]], [[5, 1, 6, None, None, 3, 7]], [[2, 2]], [[1]], [[5, 4, 6, None, None, 3, 7]], [[-2**31, None, 2**31 - 1]]]
 + [bstcase(ri(2, 60), -100, 100) for _ in range(6)]
 + [[bigb], [bad], [chain(list(range(1000)))], [chain(list(range(1000, 0, -1)), "L")]])

# ---------------- 99 Recover BST ----------------
def recover(root):
    r = troot(root); prev = [None]; bad = []
    def f(nd):
        if not nd: return
        f(nd.left)
        if prev[0] and prev[0].val > nd.val: bad.append((prev[0], nd))
        prev[0] = nd; f(nd.right)
    f(r)
    a, b = bad[0][0], bad[-1][1]; a.val, b.val = b.val, a.val
    return tlist(r)
def recover_b(root):
    vals = sorted(v for v in root if v is not None)
    r = troot(root); it = iter(vals)
    def f(nd):
        if not nd: return
        f(nd.left); nd.val = next(it); f(nd.right)
    f(r); return tlist(r)
def swapped(n, lo=-50, hi=50):
    t = rbst(n, lo, hi); idx = [i for i, v in enumerate(t) if v is not None]
    i, j = R.sample(idx, 2); t[i], t[j] = t[j], t[i]; return [t]
check(recover, recover_b, lambda: swapped(ri(2, 15)), 400)
cb = chain(list(range(800))); ci = [i for i, v in enumerate(cb) if v is not None]
cb[ci[10]], cb[ci[11]] = cb[ci[11]], cb[ci[10]]
P(99, "recoverTree", [["root", "TreeNode"]], "TreeNode",
"""The values of exactly two nodes of a binary search tree (all values distinct) were swapped by mistake. Swap them back without changing the tree's shape, and return the root of the repaired tree.

""" + TNOTE + """ Your returned tree is compared in level order.

Constraints: 2 ≤ nodes ≤ 2000, −2³¹ ≤ val ≤ 2³¹ − 1, values are distinct, exactly two values are out of place.""", recover,
 [[[1, 3, None, None, 2]], [[3, 1, 4, None, None, 2]], [[1, 2]]]
 + [swapped(ri(2, 60), -1000, 1000) for _ in range(6)]
 + [swapped(600, -2**31, 2**31 - 1), [cb]])

# ---------------- 173 BST Iterator ----------------
def bstiter(root, ops):
    st = []; out = []
    def push(nd):
        while nd: st.append(nd); nd = nd.left
    push(troot(root))
    for op in ops:
        if op == "hasNext": out.append(1 if st else 0)
        else:
            nd = st.pop(); out.append(nd.val); push(nd.right)
    return out
def bstiter_b(root, ops):
    vals = sorted(v for v in root if v is not None); i = 0; out = []
    for op in ops:
        if op == "hasNext": out.append(1 if i < len(vals) else 0)
        else: out.append(vals[i]); i += 1
    return out
def itcase(n, lo=0, hi=10**6):
    t = rbst(n, lo, hi); ops = []; left = n
    while left or R.random() < .5:
        if left and R.random() < .6: ops.append("next"); left -= 1
        else: ops.append("hasNext")
        if not left and ops[-1] == "hasNext" and R.random() < .5: break
    return [t, ops or ["hasNext"]]
check(bstiter, bstiter_b, lambda: itcase(ri(1, 12), 0, 50), 400)
P(173, "bstIterator", [["root", "TreeNode"], ["ops", "string[]"]], "number[]",
"""Build an iterator over a binary search tree that returns its values in increasing order (in-order), one at a time. The iterator starts before the smallest value. Then the operations in `ops` are applied in order:

- `"next"`: move to the next value and output it. It is only called when a next value exists.
- `"hasNext"`: output `1` if a next value exists, otherwise `0`.

Return the list of outputs. Try to make each operation O(1) on average using O(height) memory, rather than listing all values up front.

""" + TNOTE + """

Constraints: 1 ≤ nodes ≤ 2000, 0 ≤ val ≤ 10⁶, values are distinct, 1 ≤ ops.length ≤ 5000.""", bstiter,
 [[[7, 3, 15, None, None, 9, 20], ["next", "next", "hasNext", "next", "hasNext", "next", "hasNext", "next", "hasNext"]],
  [[1], ["hasNext", "next", "hasNext"]], [[2, 1], ["next", "next"]]]
 + [itcase(ri(1, 40)) for _ in range(5)]
 + [itcase(600), [chain(list(range(600, 0, -1)), "L"), ["next"] * 600 + ["hasNext"]]])

dump(__file__)

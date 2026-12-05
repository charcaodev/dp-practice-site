from pk import *

# ---------- shared helpers ----------
def tadj(a):
    """level-order list -> (vals, adjacency) over node ids 0..n-1 in level order"""
    r = troot(a)
    if r is None: return [], []
    ids, q, vals = {}, deque([r]), []
    while q:
        n = q.popleft(); ids[id(n)] = len(vals); vals.append(n.val)
        for c in (n.left, n.right):
            if c: q.append(c)
    adj = [[] for _ in vals]; q = deque([r])
    while q:
        n = q.popleft()
        for c in (n.left, n.right):
            if c:
                adj[ids[id(n)]].append(ids[id(c)]); adj[ids[id(c)]].append(ids[id(n)]); q.append(c)
    return vals, adj

def bfs_par(adj, s):
    par = [-2] * len(adj); par[s] = -1; dist = [0] * len(adj); q = deque([s])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if par[v] == -2: par[v] = u; dist[v] = dist[u] + 1; q.append(v)
    return par, dist

def all_paths(adj):
    """yield every path (list of node ids) between pairs s <= t"""
    for s in range(len(adj)):
        par, _ = bfs_par(adj, s)
        for t in range(s, len(adj)):
            p = [t]
            while p[-1] != s: p.append(par[p[-1]])
            yield p

def chain(vals):
    """random-direction chain (height len(vals)) as a level-order list"""
    root = TreeNode(vals[0]); cur = root
    for v in vals[1:]:
        nd = TreeNode(v)
        if R.random() < .5: cur.left = nd
        else: cur.right = nd
        cur = nd
    return tlist(root)

def rparent(n):
    p = [-1] + [ri(max(0, i - 3) if R.random() < .3 else 0, i - 1) for i in range(1, n)]
    return p

def edges_of(par, shuffle=False):
    n = len(par); lab = list(range(n))
    if shuffle: R.shuffle(lab)
    e = [[lab[par[i]], lab[i]] for i in range(1, n)]
    for x in e:
        if R.random() < .5: x.reverse()
    R.shuffle(e); return e

TXT = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

# ---------- 2265 ----------
def avg_sub(a):
    cnt = [0]
    def f(n):
        if not n: return 0, 0
        s1, c1 = f(n.left); s2, c2 = f(n.right)
        s, c = s1 + s2 + n.val, c1 + c2 + 1
        if s // c == n.val: cnt[0] += 1
        return s, c
    f(troot(a)); return cnt[0]
def avg_sub_b(a):
    vals, adj = tadj(a); res = 0
    # subtree of node i (level-order ids): nodes whose path to 0 passes through i
    par, _ = bfs_par(adj, 0)
    for i in range(len(vals)):
        sub = []
        for j in range(len(vals)):
            k = j
            while k != -1 and k != i: k = par[k]
            if k == i: sub.append(vals[j])
        if sum(sub) // len(sub) == vals[i]: res += 1
    return res
check(avg_sub, avg_sub_b, lambda: [rtree(ri(1, 12), 0, 6)])
P(2265, "averageOfSubtree", [["root", "TreeNode"]], "number",
"""For each node, look at its subtree (the node and all its descendants) and take the average of their values, rounded down to an integer. Count the nodes whose own value equals that rounded-down average.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, 0 ≤ val ≤ 1000.""", avg_sub,
 [[[4, 8, 5, 0, 1, None, 6]], [[1]], [[2, 2, 4, None, None, 3]], [[0, 0, 0, 0]], [chain(list(range(1000, 0, -1)))]]
 + [[rtree(ri(1, 200), 0, 8)] for _ in range(4)] + [[rtree(3000, 0, 1000)], [rtree(3000, 0, 3)]])

# ---------- 2331 ----------
def rfull(n_int):
    """random full binary tree with n_int internal nodes (vals 2/3), leaves 0/1"""
    root = TreeNode(ri(0, 1)); leaves = [root]
    for _ in range(n_int):
        lf = leaves.pop(ri(0, len(leaves) - 1)) if R.random() < .7 else leaves.pop()
        lf.val = ri(2, 3); lf.left = TreeNode(ri(0, 1)); lf.right = TreeNode(ri(0, 1))
        leaves += [lf.left, lf.right]
    return tlist(root)
def evalt(a):
    def f(n):
        if not n.left: return n.val == 1
        return (f(n.left) or f(n.right)) if n.val == 2 else (f(n.left) and f(n.right))
    return f(troot(a))
def evalt_b(a):
    def s(n):
        if not n.left: return "True" if n.val else "False"
        return "(" + s(n.left) + (" or " if n.val == 2 else " and ") + s(n.right) + ")"
    return eval(s(troot(a)))
check(evalt, evalt_b, lambda: [rfull(ri(0, 8))])
P(2331, "evaluateTree", [["root", "TreeNode"]], "boolean",
"""Every node of a full binary tree (each node has zero or two children) holds 0, 1, 2 or 3. A leaf holds 0 (false) or 1 (true). An inner node holds 2 (OR) or 3 (AND) and its value is that operation applied to the values of its two children. Return the value of the root.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 2001, leaves hold 0 or 1, inner nodes hold 2 or 3.""", evalt,
 [[[2, 1, 3, None, None, 0, 1]], [[0]], [[3, 1, 2, None, None, 0, 1]], [[1]], [[3, 1, 1]], [[2, 0, 0]]]
 + [[rfull(ri(2, 60))] for _ in range(4)] + [[rfull(1000)], [rfull(700)]])

# ---------- 2689 ----------
def rrope(n):
    shape = troot(rtree(n, 0, 0))
    def f(nd):
        if not nd: return
        if nd.left or nd.right: nd.val = ""
        else: nd.val = word(ri(1, 5), "abcdefghij")
        f(nd.left); f(nd.right)
    f(shape); return tlist(shape)
def rope(a, k):
    root = troot(a); L = {}
    def ln(n):
        if not n: return 0
        L[id(n)] = len(n.val) if not (n.left or n.right) else ln(n.left) + ln(n.right)
        return L[id(n)]
    ln(root); n = root
    while n.left or n.right:
        ll = L[id(n.left)] if n.left else 0
        if k <= ll: n = n.left
        else: k -= ll; n = n.right
    return n.val[k - 1]
def rope_b(a, k):
    def s(n):
        if not n: return ""
        return n.val if not (n.left or n.right) else s(n.left) + s(n.right)
    return s(troot(a))[k - 1]
def rope_case(n):
    a = rrope(n); return [a, ri(1, len(rope_b(a, 1) and "".join(v for v in a if v)) )]
check(rope, rope_b, lambda: rope_case(ri(1, 10)))
P(2689, "getKthCharacter", [["root", "TreeNode"], ["k", "number"]], "string",
"""A rope tree stores a string in pieces. Each leaf holds a non-empty lowercase string. Each inner node holds the empty string `""` and stands for the string of its left child followed by the string of its right child (a missing child contributes nothing). The root stands for the whole string.

Return the `k`-th character (1-indexed) of the string the root stands for.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, leaf strings have length 1 to 5, 1 ≤ k ≤ total length.""", rope,
 [[["", "", "xyz", "ab", "c"], 4], [["leaf"], 2], [["", None, "", "q", "rs"], 3], [["", "abc"], 1], [["", "abc"], 3]]
 + [rope_case(ri(2, 200)) for _ in range(4)] + [rope_case(3000), rope_case(3000)])

# ---------- 2792 ----------
def great(a, k):
    cnt = [0]
    def f(n):
        if not n: return []
        m = sorted(f(n.left) + f(n.right) + [n.val])[:k]
        if len(m) == k and m[-1] < n.val: cnt[0] += 1
        return m
    f(troot(a)); return cnt[0]
def great_b(a, k):
    vals, adj = tadj(a); par, _ = bfs_par(adj, 0); res = 0
    for i in range(len(vals)):
        sub = []
        for j in range(len(vals)):
            x = j
            while x != -1 and x != i: x = par[x]
            if x == i: sub.append(vals[j])
        if len(sub) >= k and sum(v < vals[i] for v in sub) >= k: res += 1
    return res
check(great, great_b, lambda: [rtree(ri(1, 12), 1, 8), ri(1, 4)])
P(2792, "countGreatEnoughNodes", [["root", "TreeNode"], ["k", "number"]], "number",
"""Call a node great enough if both hold: its subtree (the node and all its descendants) has at least `k` nodes, and its value is strictly greater than the values of at least `k` nodes of its subtree. Return how many nodes are great enough.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 10⁴, 1 ≤ k ≤ 10.""", great,
 [[[7, 6, 5, 4, 3, 2, 1], 2], [[1, 2, 3], 1], [[3, 2, 2], 2], [[5], 1], [[4, 4, 4, 4, 4], 1]]
 + [[rtree(ri(1, 200), 1, 20), ri(1, 5)] for _ in range(4)]
 + [[chain(list(range(1000, 0, -1))), 10], [rtree(3000, 1, 10000), 10], [rtree(3000, 1, 10000), 3]])

# ---------- 3249 ----------
def good(edges):
    n = len(edges) + 1; adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    par = [-1] * n; order = [0]; seen = [False] * n; seen[0] = True
    for u in order:
        for v in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; order.append(v)
    sz = [1] * n; ch = [set() for _ in range(n)]; res = 0
    for u in reversed(order):
        if len(ch[u]) <= 1: res += 1
        if par[u] >= 0: sz[par[u]] += sz[u]; ch[par[u]].add(sz[u])
    return res
def good_b(edges):
    n = len(edges) + 1; adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    par, dist = bfs_par(adj, 0); res = 0
    def size(c):
        return sum(1 for j in range(n) if any(x == c for x in anc(j)))
    def anc(j):
        while j != -1: yield j; j = par[j]
    for u in range(n):
        kids = [v for v in adj[u] if par[v] == u]
        if len({size(c) for c in kids}) <= 1: res += 1
    return res
def sym_tree(depth, b):
    par = [-1]; frontier = [0]
    for _ in range(depth):
        nf = []
        for u in frontier:
            for _ in range(b): par.append(u); nf.append(len(par) - 1)
        frontier = nf
    return par
check(good, good_b, lambda: [edges_of(rparent(ri(2, 12)))])
P(3249, "countGoodNodes", [["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes labeled `0` to `n - 1` and is rooted at node 0; `edges[i] = [a, b]` joins `a` and `b`. A node is good if the subtrees rooted at its children all have the same number of nodes (a leaf, having no children, is good). Return the number of good nodes.

Constraints: 2 ≤ n ≤ 1500, edges form a valid tree.""", good,
 [[[[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]]], [[[0, 1], [1, 2], [2, 3], [0, 4]]], [[[0, 1], [0, 2], [2, 3]]], [[[1, 0]]]]
 + [[edges_of(sym_tree(5, 3))], [edges_of([-1] + list(range(499)))]]
 + [[edges_of(rparent(ri(2, 150)))] for _ in range(4)] + [[edges_of(rparent(1500))]])

# ---------- 3319 ----------
def kperf(a, k):
    sizes = []
    def f(n):  # returns height if perfect else -1 ; empty = 0
        if not n: return 0
        l, r = f(n.left), f(n.right)
        if l >= 0 and l == r: sizes.append(2 ** (l + 1) - 1); return l + 1
        return -1
    f(troot(a)); sizes.sort(reverse=True)
    return sizes[k - 1] if k <= len(sizes) else -1
def kperf_b(a, k):
    sizes = []
    def nodes(n): return 0 if not n else 1 + nodes(n.left) + nodes(n.right)
    def depths(n, d, out):
        if not n.left and not n.right: out.append(d); return True
        if not n.left or not n.right: return False
        return depths(n.left, d + 1, out) and depths(n.right, d + 1, out)
    def walk(n):
        if not n: return
        out = []
        if depths(n, 0, out) and len(set(out)) == 1: sizes.append(nodes(n))
        walk(n.left); walk(n.right)
    walk(troot(a)); sizes.sort(reverse=True)
    return sizes[k - 1] if k <= len(sizes) else -1
def perf(h): return [ri(1, 9) for _ in range(2 ** h - 1)]
check(kperf, kperf_b, lambda: [rtree(ri(1, 15), 1, 5), ri(1, 6)])
P(3319, "kthLargestPerfectSubtree", [["root", "TreeNode"], ["k", "number"]], "number",
"""A subtree (a node with all its descendants) is perfect if every inner node in it has two children and all its leaves are on the same level. A single node is a perfect subtree of size 1.

Take the sizes (node counts) of all perfect subtrees, one entry per node at which such a subtree is rooted, and sort them from largest to smallest. Return the `k`-th entry, or -1 if there are fewer than `k` perfect subtrees.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 1000, 1 ≤ k ≤ 1024.""", kperf,
 [[[5, 3, 6, 5, 2, 5, 7, 1, 8, None, None, 6, 8], 2], [[1, 2, 3, 4, 5, 6, 7], 1], [[1, 2, 3, None, 4], 3], [[1, 2], 3], [[9], 1]]
 + [[perf(11), 1], [perf(11), 1024], [perf(10), 600]]
 + [[rtree(ri(1, 300), 1, 1000), ri(1, 40)] for _ in range(4)] + [[rtree(3000, 1, 1000), 5]])

# ---------- 543 ----------
def diam(a):
    best = [0]
    def f(n):
        if not n: return 0
        l, r = f(n.left), f(n.right); best[0] = max(best[0], l + r); return 1 + max(l, r)
    f(troot(a)); return best[0]
def diam_b(a):
    _, adj = tadj(a); return max(max(bfs_par(adj, s)[1]) for s in range(len(adj)))
check(diam, diam_b, lambda: [rtree(ri(1, 15), 0, 5)])
P(543, "diameterOfBinaryTree", [["root", "TreeNode"]], "number",
"""Return the diameter of a binary tree: the number of edges on the longest path between any two nodes. The path need not pass through the root.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, −100 ≤ val ≤ 100.""", diam,
 [[[1, 2, 3, 4, 5]], [[1, 2]], [[1, 2, None, 3, 4, 5, None, None, 6, 7]], [[0]], [chain(arr(1000, -100, 100))]]
 + [[rtree(ri(1, 300), -100, 100)] for _ in range(4)] + [[rtree(3000, -100, 100)]])

# ---------- 549 ----------
def lcs2(a):
    best = [0]
    def f(n):  # (inc, dec): longest downward chain from n going +1 / -1
        if not n: return 0, 0
        inc = dec = 1
        for c in (n.left, n.right):
            if c:
                ci, cd = f(c)
                if c.val == n.val + 1: inc = max(inc, ci + 1)
                if c.val == n.val - 1: dec = max(dec, cd + 1)
        best[0] = max(best[0], inc + dec - 1); return inc, dec
    f(troot(a)); return best[0]
def lcs2_b(a):
    vals, adj = tadj(a); best = 0
    for p in all_paths(adj):
        d = [vals[p[i + 1]] - vals[p[i]] for i in range(len(p) - 1)]
        if all(x == 1 for x in d) or all(x == -1 for x in d): best = max(best, len(p))
    return best
check(lcs2, lcs2_b, lambda: [rtree(ri(1, 14), 0, 4)])
P(549, "longestConsecutive", [["root", "TreeNode"]], "number",
"""A path is a sequence of nodes where neighbours are joined by an edge; it may go up from a child to its parent and then down to the parent's other child. Return the number of nodes on the longest path whose values, read in order along the path, are consecutive integers that all increase by 1 or all decrease by 1 at each step (a single node counts as length 1).

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, −3·10⁴ ≤ val ≤ 3·10⁴.""", lcs2,
 [[[1, 2, 3]], [[2, 1, 3]], [[3, 2, 4, 1, None, None, 5]], [[7]], [[1, 2, 0, 3]], [chain(list(range(1000)))]]
 + [[rtree(ri(1, 300), 0, 4)] for _ in range(4)] + [[rtree(3000, 0, 3)], [rtree(1500, -30000, 30000)]])

# ---------- 687 ----------
def univ(a):
    best = [0]
    def f(n):
        if not n: return 0
        l, r = f(n.left), f(n.right)
        l = l + 1 if n.left and n.left.val == n.val else 0
        r = r + 1 if n.right and n.right.val == n.val else 0
        best[0] = max(best[0], l + r); return max(l, r)
    f(troot(a)); return best[0]
def univ_b(a):
    vals, adj = tadj(a); best = 0
    for p in all_paths(adj):
        if len({vals[x] for x in p}) == 1: best = max(best, len(p) - 1)
    return best
check(univ, univ_b, lambda: [rtree(ri(1, 14), 0, 2)])
P(687, "longestUnivaluePath", [["root", "TreeNode"]], "number",
"""Return the number of edges on the longest path in which every node has the same value. The path may pass through any node, not only the root. An empty tree has answer 0.

""" + TXT + """

Constraints: 0 ≤ nodes ≤ 3000, −1000 ≤ val ≤ 1000.""", univ,
 [[[5, 4, 5, 1, 1, None, 5]], [[1, 4, 5, 4, 4, None, 5]], [[]], [[3]], [chain([7] * 1000)]]
 + [[rtree(ri(1, 300), 0, 2)] for _ in range(4)] + [[rtree(3000, 0, 1)], [rtree(3000, -1000, 1000)]])

# ---------- 1522 ----------
def to_children(par):
    ch = [[] for _ in par]
    for i in range(1, len(par)): ch[par[i]].append(i)
    return ch
def ndiam(children):
    n = len(children); order = [0]
    for u in order: order += children[u]
    h = [0] * n; best = 0
    for u in reversed(order):
        a = b = 0
        for c in children[u]:
            x = h[c] + 1
            if x > a: a, b = x, a
            elif x > b: b = x
        h[u] = a; best = max(best, a + b)
    return best
def ndiam_b(children):
    n = len(children); adj = [[] for _ in range(n)]
    for u in range(n):
        for c in children[u]: adj[u].append(c); adj[c].append(u)
    return max(max(bfs_par(adj, s)[1]) for s in range(n))
check(ndiam, ndiam_b, lambda: [to_children(rparent(ri(1, 14)))])
P(1522, "diameter", [["children", "number[][]"]], "number",
"""An N-ary tree has nodes `0` to `n - 1` with root 0; `children[i]` lists the children of node `i`. Return its diameter: the number of edges on the longest path between any two nodes.

Constraints: 1 ≤ n ≤ 3000, tree depth ≤ 1000.""", ndiam,
 [[[[1, 2, 3], [4, 5], [], [6], [], [], []]], [[[]]], [[[1], [2], [3], []]], [to_children(sym_tree(1, 50))]]
 + [[to_children([-1] + list(range(999)))]]
 + [[to_children(rparent(ri(2, 300)))] for _ in range(4)] + [[to_children(rparent(3000))]])

# ---------- 3313 ----------
def lastm(edges):
    n = len(edges) + 1; adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    par = [-1] * n; order = [0]; seen = [False] * n; seen[0] = True
    for u in order:
        for v in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; order.append(v)
    # keys (-dist, idx): smaller is better
    down = [None] * n; top = [None] * n
    for u in reversed(order):
        b1 = b2 = (1, n); c1 = -1
        for v in adj[u]:
            if v != par[u]:
                k = (down[v][0] - 1, down[v][1])
                if k < b1: b2 = b1; b1 = k; c1 = v
                elif k < b2: b2 = k
        down[u] = min((0, u), b1); top[u] = (b1, b2, c1)
    up = [(1, n)] * n; ans = [0] * n
    for u in order:
        b1, b2, c1 = top[u]
        ans[u] = min(down[u], up[u])[1]
        for v in adj[u]:
            if v != par[u]:
                best = min((0, u), up[u], b2 if v == c1 else b1)
                up[v] = (best[0] - 1, best[1])
    return ans
def lastm_b(edges):
    n = len(edges) + 1; adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    res = []
    for s in range(n):
        d = bfs_par(adj, s)[1]; m = max(d); res.append(d.index(m))
    return res
check(lastm, lastm_b, lambda: [edges_of(rparent(ri(2, 14)), True)])
P(3313, "lastMarkedNodes", [["edges", "number[][]"]], "number[]",
"""An undirected tree has `n` nodes labeled `0` to `n - 1`; `edges[i] = [a, b]` joins `a` and `b`. For a start node `i`, mark node `i` at time 0. Every second after that, every unmarked node with a marked neighbour becomes marked.

Return an array whose `i`-th entry is the node marked last when starting from node `i`. If several nodes are marked at that last moment, give the smallest label among them.

Constraints: 2 ≤ n ≤ 1000, edges form a valid tree.""", lastm,
 [[[[0, 1], [0, 2]]], [[[0, 1]]], [[[0, 1], [0, 2], [2, 3], [2, 4]]], [[[0, 1], [1, 2], [2, 3], [3, 4]]]]
 + [[edges_of([-1] + list(range(399)), True)], [edges_of(sym_tree(3, 5), True)]]
 + [[edges_of(rparent(ri(2, 100)), True)] for _ in range(4)] + [[edges_of(rparent(1000), True)]])

# ---------- 663 ----------
def eqpart(a):
    root = troot(a); sums = []
    def f(n):
        if not n: return 0
        s = n.val + f(n.left) + f(n.right); sums.append(s); return s
    t = f(root); sums.pop()
    return t % 2 == 0 and t // 2 in sums
def eqpart_b(a):
    vals, adj = tadj(a); n = len(vals)
    for u in range(n):
        for v in adj[u]:
            if u < v:
                seen = {u}; st = [u]
                while st:
                    x = st.pop()
                    for y in adj[x]:
                        if y not in seen and not (x == u and y == v): seen.add(y); st.append(y)
                s = sum(vals[x] for x in seen)
                if 2 * s == sum(vals): return True
    return False
def eq_true(n, lo, hi):
    while True:
        a = rtree(max(n, 2), lo, hi); root = troot(a); nodes = []
        def f(nd):
            if not nd: return 0
            s = nd.val + f(nd.left) + f(nd.right); nodes.append((nd, s)); return s
        t = f(root); nd, s = R.choice(nodes[:-1]) if len(nodes) > 1 else (None, 0)
        if nd is None: continue
        root.val += 2 * s - t
        if -100000 <= root.val <= 100000: return tlist(root)
check(eqpart, eqpart_b, lambda: [rtree(ri(1, 10), -3, 3)])
check(eqpart, eqpart_b, lambda: [eq_true(ri(2, 10), -5, 5)], 100)
P(663, "checkEqualTree", [["root", "TreeNode"]], "boolean",
"""Return whether you can delete exactly one edge of the binary tree so that the two trees it splits into have equal sums of node values.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 3000, −10⁵ ≤ val ≤ 10⁵.""", eqpart,
 [[[5, 10, 10, None, None, 2, 3]], [[1, 2, 10, None, None, 2, 20]], [[0, -1, 1]], [[0]], [[0, 0]], [[1, -1]]]
 + [[eq_true(ri(2, 300), -100, 100)] for _ in range(3)] + [[rtree(ri(2, 300), -2, 2)] for _ in range(2)]
 + [[eq_true(3000, -1000, 1000)], [rtree(1500, -100000, 100000)]])

dump(__file__)

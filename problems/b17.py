from pk import *

# ---------------- helpers: general trees given as edge lists ----------------
def tedges(n, base=0, chain=0.0, w=None):
    """random tree on labels base..base+n-1; chain = chance a node hangs off the previous one (deep trees).
    w = (lo, hi) appends a weight to each edge."""
    lab = list(range(base, base + n)); R.shuffle(lab)
    out = []
    for i in range(1, n):
        p = i - 1 if R.random() < chain else ri(0, i - 1)
        e = [lab[p], lab[i]]
        if R.random() < .5: e.reverse()
        if w: e.append(ri(*w))
        out.append(e)
    R.shuffle(out)
    return out

def adjl(n, edges, base=0):
    g = [[] for _ in range(n + base)]
    for e in edges:
        u, v = e[0], e[1]; wt = e[2] if len(e) > 2 else 1
        g[u].append((v, wt)); g[v].append((u, wt))
    return g

def bfs(g, root):
    """order (parents before children), parent, parent-edge weight, depth, weighted depth"""
    N = len(g); par = [-1] * N; pw = [0] * N; dep = [0] * N; dist = [0] * N
    seen = [False] * N; seen[root] = True; order = [root]
    for u in order:
        for v, wt in g[u]:
            if not seen[v]:
                seen[v] = True; par[v] = u; pw[v] = wt; dep[v] = dep[u] + 1; dist[v] = dist[u] + wt; order.append(v)
    return order, par, pw, dep, dist

class LCA:
    def __init__(self, g, root):
        self.order, self.par, self.pw, self.dep, self.dist = bfs(g, root)
        N = len(g); LOG = max(1, N.bit_length())
        up = [[p if p >= 0 else root for p in self.par]]
        up[0][root] = root
        for _ in range(LOG - 1):
            prev = up[-1]; up.append([prev[prev[v]] for v in range(N)])
        self.up = up; self.LOG = LOG
    def lca(self, a, b):
        dep, up = self.dep, self.up
        if dep[a] < dep[b]: a, b = b, a
        d = dep[a] - dep[b]; j = 0
        while d:
            if d & 1: a = up[j][a]
            d >>= 1; j += 1
        if a == b: return a
        for j in range(self.LOG - 1, -1, -1):
            if up[j][a] != up[j][b]: a, b = up[j][a], up[j][b]
        return up[0][a]

def path_nodes(g, a, b):
    """explicit node path a..b by BFS (brute forces only)"""
    order, par, *_ = bfs(g, a)
    p = [b]
    while p[-1] != a: p.append(par[p[-1]])
    return p[::-1]

TREE_NOTE = "The tree is given as an edge list: each entry of `edges` joins two nodes."

# ---------------- 2538 ----------------
def maxout(n, edges, price):
    g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    w1 = [0] * n; w0 = [0] * n; ans = 0
    for u in reversed(order):
        a1, a0 = price[u], 0
        for v, _ in g[u]:
            if v == par[u]: continue
            ans = max(ans, a1 + w0[v], a0 + w1[v])
            a1 = max(a1, w1[v] + price[u]); a0 = max(a0, w0[v] + price[u])
        w1[u], w0[u] = a1, a0
    return ans
def maxout_b(n, edges, price):
    g = adjl(n, edges); best = 0
    for r in range(n):
        order, par, *_ = bfs(g, r); s = [0] * n
        for u in order: s[u] = price[u] + (s[par[u]] if par[u] >= 0 else 0)
        best = max(best, max(s) - price[r])
    return best
def g2538():
    n = ri(1, 9); return [n, tedges(n), arr(n, 1, 9)]
check(maxout, maxout_b, g2538)
P(2538, "maxOutput", [["n", "number"], ["edges", "number[][]"], ["price", "number[]"]], "number",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`, and node `i` has a positive price `price[i]`. """ + TREE_NOTE + """ The price sum of a path is the total price of all nodes on it (both ends included).

Pick any node as the root. Among all paths that start at the root, take the largest price sum minus the smallest price sum; that is the cost of this root. Return the largest cost over all choices of root.

Constraints: 1 ≤ n ≤ 1200, edges.length = n − 1, 1 ≤ price[i] ≤ 10⁵.""", maxout,
 [[6, [[0, 1], [1, 2], [1, 3], [3, 4], [3, 5]], [9, 8, 7, 6, 10, 5]], [3, [[0, 1], [1, 2]], [1, 1, 1]], [1, [], [5]],
  [2, [[0, 1]], [3, 100000]], [5, [[0, 1], [0, 2], [0, 3], [0, 4]], [10, 1, 2, 3, 4]]] +
 [[n, tedges(n, chain=c), arr(n, 1, 100000)] for n, c in [(10, 0), (50, .5), (300, 0), (400, .9), (1200, .3)]])

# ---------------- 2581 ----------------
def rootcount(edges, guesses, k):
    n = len(edges) + 1; g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    gs = set(map(tuple, guesses))
    c0 = sum(1 for v in range(1, n) if (par[v], v) in gs)
    cnt = [0] * n; cnt[0] = c0
    for u in order[1:]:
        p = par[u]; cnt[u] = cnt[p] - ((p, u) in gs) + ((u, p) in gs)
    return sum(1 for c in cnt if c >= k)
def rootcount_b(edges, guesses, k):
    n = len(edges) + 1; g = adjl(n, edges); res = 0
    for r in range(n):
        _, par, *_ = bfs(g, r)
        res += sum(1 for u, v in guesses if par[v] == u) >= k
    return res
def mkguess(edges, m):
    pool = [(u, v) for u, v in edges] + [(v, u) for u, v in edges]; R.shuffle(pool)
    return [list(x) for x in pool[:m]]
def g2581():
    n = ri(2, 9); e = tedges(n); gs = mkguess(e, ri(1, 2 * (n - 1))); return [e, gs, ri(0, len(gs))]
check(rootcount, rootcount_b, g2581)
def c2581(n, m, chain=0.3):
    e = tedges(n, chain=chain); gs = mkguess(e, m); return [e, gs, ri(0, m)]
P(2581, "rootCount", [["edges", "number[][]"], ["guesses", "number[][]"], ["k", "number"]], "number",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`, where `n = edges.length + 1`. """ + TREE_NOTE + """ Someone has picked a root but will not tell you which.

Each entry `[u, v]` of `guesses` is a guess that `u` is the parent of `v` in the rooted tree; there is always an edge between `u` and `v`, and no guess appears twice. Return how many nodes could be the root if at least `k` of the guesses are correct.

Constraints: 2 ≤ n ≤ 800, 1 ≤ guesses.length ≤ 800, 0 ≤ k ≤ guesses.length.""", rootcount,
 [[[[0, 1], [1, 2], [1, 3], [4, 2]], [[1, 3], [0, 1], [1, 0], [2, 4]], 3], [[[0, 1], [1, 2], [2, 3], [3, 4]], [[1, 0], [3, 4], [2, 1], [3, 2]], 1],
  [[[0, 1]], [[0, 1]], 1], [[[0, 1], [0, 2]], [[0, 1], [0, 2]], 0], [[[0, 1], [1, 2]], [[1, 0], [1, 2]], 2]] +
 [c2581(n, m) for n, m in [(10, 12), (40, 40), (150, 150), (400, 400)]] + [c2581(800, 800, .9)])

# ---------------- 2646 ----------------
def mintrips(n, edges, price, trips):
    g = adjl(n, edges); order, par, _, dep, _ = bfs(g, 0); cnt = [0] * n
    for a, b in trips:
        while a != b:
            if dep[a] < dep[b]: a, b = b, a
            cnt[a] += 1; a = par[a]
        cnt[a] += 1
    full = [0] * n; half = [0] * n
    for u in reversed(order):
        f, h = cnt[u] * price[u], cnt[u] * price[u] // 2
        for v, _ in g[u]:
            if v != par[u]: f += min(full[v], half[v]); h += full[v]
        full[u], half[u] = f, h
    return min(full[0], half[0])
def mintrips_b(n, edges, price, trips):
    g = adjl(n, edges); best = None
    paths = [path_nodes(g, a, b) for a, b in trips]
    for m in range(1 << n):
        if any((m >> u & 1) and (m >> v & 1) for u, v in edges): continue
        tot = sum(price[x] // 2 if m >> x & 1 else price[x] for p in paths for x in p)
        best = tot if best is None else min(best, tot)
    return best
def mktrips(n, m): return [[ri(0, n - 1), ri(0, n - 1)] for _ in range(m)]
def g2646():
    n = ri(1, 9); return [n, tedges(n), [2 * x for x in arr(n, 1, 6)], mktrips(n, ri(1, 5))]
check(mintrips, mintrips_b, g2646)
P(2646, "minimumTotalPrice", [["n", "number"], ["edges", "number[][]"], ["price", "number[]"], ["trips", "number[][]"]], "number",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`, and node `i` has an even price `price[i]`. """ + TREE_NOTE + """ The price of a path is the total price of all nodes on it, ends included.

Each entry `[start, end]` of `trips` is a trip along the unique path from `start` to `end`. Before any trip, you may pick a set of nodes, no two of them joined by an edge, and halve each of their prices. Return the smallest possible total price of all the trips.

Constraints: 1 ≤ n ≤ 1000, edges.length = n − 1, price[i] is even, 2 ≤ price[i] ≤ 1000, 1 ≤ trips.length ≤ 100.""", mintrips,
 [[4, [[0, 1], [1, 2], [1, 3]], [2, 2, 10, 6], [[0, 3], [2, 1], [2, 3]]], [2, [[0, 1]], [2, 2], [[0, 0]]], [5, [[0, 1], [1, 2], [2, 3], [3, 4]], [4, 8, 4, 8, 4], [[0, 4]]],
  [1, [], [6], [[0, 0], [0, 0]]], [3, [[0, 1], [0, 2]], [100, 2, 2], [[1, 2], [1, 1], [2, 0]]]] +
 [[n, tedges(n, chain=c), [2 * x for x in arr(n, 1, 500)], mktrips(n, m)] for n, c, m in [(10, 0, 5), (50, .5, 30), (300, .2, 100), (1000, .3, 30), (600, .97, 15)]])

# ---------------- 2673 ----------------
def minincr(n, cost):
    c = [0] + cost[:]; ans = 0
    for i in range(n // 2, 0, -1):
        l, r = c[2 * i], c[2 * i + 1]; ans += abs(l - r); c[i] += max(l, r)
    return ans
def minincr_b(n, cost):
    c = [0] + cost
    @lru_cache(None)
    def f(i, need):
        if need < c[i]: return 10**9
        if 2 * i > n: return need - c[i]
        return min(x + f(2 * i, need - c[i] - x) + f(2 * i + 1, need - c[i] - x) for x in range(need - c[i] + 1))
    def mx(i): return c[i] + (max(mx(2 * i), mx(2 * i + 1)) if 2 * i <= n else 0)
    M = mx(1); return min(f(1, T) for T in range(M, M + 3))
def g2673():
    n = (1 << ri(1, 3)) - 1; return [n, arr(n, 1, 4)]
check(minincr, minincr_b, g2673, 100)
P(2673, "minIncrements", [["n", "number"], ["cost", "number[]"]], "number",
"""A perfect binary tree has `n` nodes numbered `1` to `n`; node `i` has children `2i` and `2i + 1`, and the leaves are the nodes with no children. Node `i` has cost `cost[i − 1]`.

You may increase the cost of any node by 1, as many times as you like. Return the fewest increases needed so that every path from the root to a leaf has the same total cost.

Constraints: 3 ≤ n ≤ 2¹³ − 1, n + 1 is a power of 2, 1 ≤ cost[i] ≤ 10⁴.""", minincr,
 [[7, [1, 5, 2, 2, 3, 3, 1]], [3, [5, 3, 3]], [7, [1, 1, 1, 1, 1, 1, 1]], [3, [1, 1, 10000]], [15, list(range(1, 16))]] +
 [[n, arr(n, 1, 10000)] for n in [7, 31, 255, 1023, 4095]])

# ---------------- 2846 ----------------
def minopq(n, edges, queries):
    g = adjl(n, edges); L = LCA(g, 0); cnt = [None] * n; cnt[0] = [0] * 27
    for u in L.order[1:]:
        c = cnt[L.par[u]][:]; c[L.pw[u]] += 1; cnt[u] = c
    res = []
    for a, b in queries:
        l = L.lca(a, b); ca, cb, cl = cnt[a], cnt[b], cnt[l]
        fr = [ca[w] + cb[w] - 2 * cl[w] for w in range(27)]
        res.append(sum(fr) - max(fr))
    return res
def minopq_b(n, edges, queries):
    g = adjl(n, edges); wt = {}
    for u, v, w in edges: wt[u, v] = wt[v, u] = w
    res = []
    for a, b in queries:
        p = path_nodes(g, a, b); ws = [wt[p[i], p[i + 1]] for i in range(len(p) - 1)]
        res.append(len(ws) - (max(Counter(ws).values()) if ws else 0))
    return res
def mkq(n, m, base=0): return [[ri(base, base + n - 1), ri(base, base + n - 1)] for _ in range(m)]
def g2846():
    n = ri(1, 9); return [n, tedges(n, w=(1, 3)), mkq(n, 5)]
check(minopq, minopq_b, g2846)
P(2846, "minOperationsQueries", [["n", "number"], ["edges", "number[][]"], ["queries", "number[][]"]], "number[]",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`. Each entry `[u, v, w]` of `edges` joins `u` and `v` with an edge of weight `w`.

For each query `[a, b]`, find the fewest edges whose weight must be changed (to any value) so that all edges on the path from `a` to `b` have equal weight. Queries are independent: the tree is unchanged between them. Return the answers in query order.

Constraints: 1 ≤ n ≤ 1000, 1 ≤ w ≤ 26, 1 ≤ queries.length ≤ 150.""", minopq,
 [[7, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 2], [4, 5, 2], [5, 6, 2]], [[0, 3], [3, 6], [2, 6], [0, 6]]], [3, [[0, 1, 5], [0, 2, 7]], [[1, 2], [0, 0], [1, 1]]], [1, [], [[0, 0]]],
  [5, [[0, 1, 3], [0, 2, 3], [0, 3, 3], [0, 4, 3]], [[1, 2], [3, 4], [0, 4]]]] +
 [[n, tedges(n, chain=c, w=(1, hi)), mkq(n, m)] for n, c, hi, m in [(10, 0, 3, 10), (100, .5, 5, 50), (300, .2, 26, 100), (1000, .95, 4, 150), (700, .3, 26, 150)]])

# ---------------- 2858 ----------------
def minrev(n, edges):
    g = [[] for _ in range(n)]
    for u, v in edges: g[u].append((v, 0)); g[v].append((u, 1))
    order, par, pw, _, _ = bfs(g, 0)
    ans = [0] * n; ans[0] = sum(pw)
    for u in order[1:]: ans[u] = ans[par[u]] + (1 if pw[u] == 0 else -1)
    return ans
def minrev_b(n, edges):
    g = adjl(n, edges); res = []
    for r in range(n):
        _, par, *_ = bfs(g, r); res.append(sum(1 for u, v in edges if par[u] == v))
    return res
def g2858():
    n = ri(2, 9); return [n, tedges(n)]
check(minrev, minrev_b, g2858)
P(2858, "minEdgeReversals", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""A graph has `n` nodes labelled `0` to `n − 1` and directed edges: `[u, v]` in `edges` is an edge from `u` to `v`. If the directions were ignored, the graph would be a tree.

Reversing an edge flips its direction. For every node `i`, find the fewest reversals needed so that, starting at `i`, you can reach every other node by following edges forwards. Each node is considered on its own. Return the answers as an array.

Constraints: 2 ≤ n ≤ 1500, edges.length = n − 1.""", minrev,
 [[4, [[2, 0], [2, 1], [1, 3]]], [3, [[1, 2], [2, 0]]], [2, [[0, 1]]], [5, [[1, 0], [2, 0], [3, 0], [4, 0]]], [4, [[0, 1], [2, 1], [2, 3]]]] +
 [[n, tedges(n, chain=c)] for n, c in [(10, 0), (100, .5), (600, .2), (1500, .95)]])

# ---------------- 2867 ----------------
def cntpaths(n, edges):
    isp = [False, False] + [True] * (n - 1)
    for i in range(2, int(n ** .5) + 1):
        if isp[i]:
            for j in range(i * i, n + 1, i): isp[j] = False
    dsu = list(range(n + 1))
    def find(x):
        while dsu[x] != x: dsu[x] = dsu[dsu[x]]; x = dsu[x]
        return x
    for u, v in edges:
        if not isp[u] and not isp[v]: dsu[find(u)] = find(v)
    sz = Counter(find(x) for x in range(1, n + 1) if not isp[x])
    g = adjl(n, edges, 1); ans = 0
    for p in range(1, n + 1):
        if not isp[p]: continue
        tot = 0
        for v, _ in g[p]:
            if isp[v]: continue
            s = sz[find(v)]; ans += s + tot * s; tot += s
    return ans
def cntpaths_b(n, edges):
    g = adjl(n, edges, 1); isp = lambda x: x > 1 and all(x % d for d in range(2, x)); res = 0
    for a in range(1, n + 1):
        for b in range(a + 1, n + 1):
            res += sum(map(isp, path_nodes(g, a, b))) == 1
    return res
def g2867():
    n = ri(1, 12); return [n, tedges(n, 1)]
check(cntpaths, cntpaths_b, g2867)
P(2867, "countPaths", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes labelled `1` to `n`. """ + TREE_NOTE + """

For two different nodes `a` and `b`, look at the labels of all nodes on the path between them (ends included). The pair is valid if exactly one of those labels is a prime number. The pairs `(a, b)` and `(b, a)` are the same pair. Return the number of valid pairs.

Constraints: 1 ≤ n ≤ 1200, edges.length = n − 1.""", cntpaths,
 [[5, [[1, 2], [1, 3], [2, 4], [2, 5]]], [6, [[1, 2], [1, 3], [2, 4], [3, 5], [3, 6]]], [1, []], [2, [[1, 2]]], [3, [[2, 1], [1, 3]]]] +
 [[n, tedges(n, 1, chain=c)] for n, c in [(10, 0), (100, .5), (600, .2), (1200, .95), (1000, 0)]])

# ---------------- 2920 ----------------
def maxpts(edges, coins, k):
    n = len(coins); g = adjl(n, edges); order, par, *_ = bfs(g, 0); H = 15
    dp = [None] * n
    for u in reversed(order):
        s = [0] * (H + 1)
        for v, _ in g[u]:
            if v != par[u]:
                dv = dp[v]
                for j in range(H + 1): s[j] += dv[j]
        dp[u] = [max((coins[u] >> j) - k + s[j], (coins[u] >> (j + 1)) + s[min(j + 1, H)]) for j in range(H + 1)]
    return dp[0][0]
def maxpts_b(edges, coins, k):
    n = len(coins); g = adjl(n, edges); order, par, *_ = bfs(g, 0); best = None
    for m in range(1 << n):
        h = [0] * n; tot = 0
        for u in order:
            if par[u] >= 0: h[u] += h[par[u]]
            c = coins[u] >> h[u]
            if m >> u & 1: tot += c // 2; h[u] += 1
            else: tot += c - k
        best = tot if best is None else max(best, tot)
    return best
def g2920():
    n = ri(1, 9); return [tedges(n), arr(n, 0, 40), ri(0, 20)]
check(maxpts, maxpts_b, g2920)
P(2920, "maximumPoints", [["edges", "number[][]"], ["coins", "number[]"], ["k", "number"]], "number",
"""An undirected tree has `n = coins.length` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` holds `coins[i]` coins.

You collect the coins of every node, but a node may be collected only after all of its ancestors. When collecting node `i` you choose one of two ways:
1. gain `coins[i] − k` points (this may be negative), or
2. gain `⌊coins[i] / 2⌋` points, and every node in the subtree of `i` (including `i`) has its coin count halved, rounding down.

Return the most points you can end with.

Constraints: 1 ≤ n ≤ 1500, edges.length = n − 1, 0 ≤ coins[i] ≤ 10⁴, 0 ≤ k ≤ 10⁴.""", maxpts,
 [[[[0, 1], [1, 2], [2, 3]], [10, 10, 3, 3], 5], [[[0, 1], [0, 2]], [8, 4, 4], 0], [[], [7], 10],
  [[[0, 1], [0, 2], [1, 3]], [10000, 10000, 10000, 10000], 10000], [[[0, 1], [1, 2], [2, 3], [3, 4]], [0, 0, 0, 0, 100], 3]] +
 [[tedges(n, chain=c), arr(n, 0, 10000), ri(0, 10000)] for n, c in [(10, 0), (100, .5), (500, .2), (1500, .9)]])

# ---------------- 2925 ----------------
def healthy(edges, values):
    n = len(values); g = adjl(n, edges); order, par, *_ = bfs(g, 0); keep = [0] * n
    for u in reversed(order):
        s = sum(keep[v] for v, _ in g[u] if v != par[u])
        keep[u] = values[u] if s == 0 else min(values[u], s)
    return sum(values) - keep[0]
def healthy_b(edges, values):
    n = len(values); g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    leaves = [u for u in range(n) if all(v == par[u] for v, _ in g[u])]
    best = 0
    for m in range(1 << n):
        ok = True
        for l in leaves:
            x, s = l, 0
            while x >= 0: s += 0 if m >> x & 1 else values[x]; x = par[x]
            if s == 0: ok = False; break
        if ok: best = max(best, sum(values[x] for x in range(n) if m >> x & 1))
    return best
def g2925():
    n = ri(2, 10); return [tedges(n), arr(n, 1, 9)]
check(healthy, healthy_b, g2925)
P(2925, "maximumScoreAfterOperations", [["edges", "number[][]"], ["values", "number[]"]], "number",
"""An undirected tree has `n = values.length` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` has a positive value `values[i]`.

An operation picks a node `i`, adds `values[i]` to your score and sets `values[i]` to 0. The tree is healthy if, for every leaf, the sum of values on the path from the root to that leaf is not zero. Return the largest score you can get using any number of operations while keeping the tree healthy.

Constraints: 2 ≤ n ≤ 1000, edges.length = n − 1, 1 ≤ values[i] ≤ 10⁹.""", healthy,
 [[[[0, 1], [0, 2], [0, 3], [2, 4], [4, 5]], [5, 2, 5, 2, 1, 1]], [[[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]], [20, 10, 9, 7, 4, 3, 5]], [[[0, 1]], [3, 7]],
  [[[0, 1], [1, 2], [2, 3]], [1, 1, 1, 1]], [[[0, 1], [0, 2], [0, 3]], [1, 10**9, 10**9, 10**9]]] +
 [[tedges(n, chain=c), arr(n, 1, hi)] for n, c, hi in [(10, 0, 10), (100, .5, 1000), (500, .2, 10**9), (1000, .95, 100), (500, .1, 10**9)]])

# ---------------- 2973 ----------------
def coins3(edges, cost):
    n = len(cost); g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    bag = [None] * n; ans = [1] * n
    for u in reversed(order):
        vals = [cost[u]]
        for v, _ in g[u]:
            if v != par[u]: vals += bag[v]
        vals.sort()
        if len(vals) > 5: vals = vals[:2] + vals[-3:]
        bag[u] = vals
        if len(vals) >= 3: ans[u] = max(0, vals[-1] * vals[-2] * vals[-3], vals[0] * vals[1] * vals[-1])
    return ans
def coins3_b(edges, cost):
    n = len(cost); g = adjl(n, edges); order, par, *_ = bfs(g, 0); res = []
    for u in range(n):
        sub = []; st = [u]
        while st:
            x = st.pop(); sub.append(cost[x]); st += [v for v, _ in g[x] if v != par[x]]
        res.append(1 if len(sub) < 3 else max(0, max(a * b * c for a, b, c in combinations(sub, 3))))
    return res
def nz(n, m): return [R.choice([-1, 1]) * ri(1, m) for _ in range(n)]
def g2973():
    n = ri(1, 9); return [tedges(n), nz(n, 9)]
check(coins3, coins3_b, g2973)
P(2973, "placedCoins", [["edges", "number[][]"], ["cost", "number[]"]], "number[]",
"""An undirected tree has `n = cost.length` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` has a non-zero integer `cost[i]`.

For every node `i`, decide how many coins to place on it:
- if the subtree of `i` (including `i`) has fewer than 3 nodes, place 1 coin;
- otherwise, take the largest product of the costs of 3 different nodes in its subtree, and place that many coins, or 0 coins if that product is negative.

Return the number of coins placed on each node.

Constraints: 1 ≤ n ≤ 700, edges.length = n − 1, 1 ≤ |cost[i]| ≤ 10⁴.""", coins3,
 [[[[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]], [1, 2, 3, 4, 5, 6]], [[[0, 1], [0, 2], [1, 3], [1, 4], [1, 5], [2, 6], [2, 7], [2, 8]], [1, 4, 2, 3, 5, 7, 8, -4, 2]], [[[0, 1], [0, 2]], [1, 2, -2]],
  [[], [-5]], [[[0, 1], [1, 2], [2, 3]], [-1, -2, -3, -4]]] +
 [[tedges(n, chain=c), nz(n, 10000)] for n, c in [(10, 0), (100, .5), (300, .2), (700, .95)]])

# ---------------- 3004 ----------------
def samecol(edges, colors):
    n = len(colors); g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    sz = [1] * n; ok = [True] * n; best = 0
    for u in reversed(order):
        if ok[u]: best = max(best, sz[u])
        p = par[u]
        if p >= 0:
            sz[p] += sz[u]
            if not ok[u] or colors[u] != colors[p]: ok[p] = False
    return best
def samecol_b(edges, colors):
    n = len(colors); g = adjl(n, edges); order, par, *_ = bfs(g, 0); best = 0
    for u in range(n):
        sub = []; st = [u]
        while st:
            x = st.pop(); sub.append(x); st += [v for v, _ in g[x] if v != par[x]]
        if len({colors[x] for x in sub}) == 1: best = max(best, len(sub))
    return best
def g3004():
    n = ri(1, 10); return [tedges(n), arr(n, 1, 2)]
check(samecol, samecol_b, g3004)
P(3004, "maximumSubtreeSize", [["edges", "number[][]"], ["colors", "number[]"]], "number",
"""An undirected tree has `n = colors.length` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` has colour `colors[i]`.

Find a node `v` whose whole subtree (`v` and all its descendants) has a single colour, choosing `v` to make that subtree as large as possible. Return the number of nodes in it.

Constraints: 1 ≤ n ≤ 1000, edges.length = n − 1, 1 ≤ colors[i] ≤ 10⁵.""", samecol,
 [[[[0, 1], [0, 2], [0, 3]], [1, 1, 2, 3]], [[[0, 1], [0, 2], [0, 3]], [1, 1, 1, 1]], [[[0, 1], [1, 2], [2, 3]], [1, 2, 2, 2]],
  [[], [7]], [[[0, 1], [1, 2]], [1, 2, 3]]] +
 [[tedges(n, chain=c), arr(n, 1, hi)] for n, c, hi in [(10, 0, 2), (100, .5, 2), (800, .2, 2), (1000, .95, 2), (600, .3, 1)]])

# ---------------- 3068 ----------------
def xorsum(nums, k, edges):
    tot = 0; cnt = 0; loss = 10**18
    for x in nums:
        y = x ^ k; tot += max(x, y); cnt += y > x; loss = min(loss, abs(x - y))
    return tot if cnt % 2 == 0 else tot - loss
def xorsum_b(nums, k, edges):
    n = len(nums); best = 0
    for m in range(1 << len(edges)):
        a = nums[:]
        for i, (u, v) in enumerate(edges):
            if m >> i & 1: a[u] ^= k; a[v] ^= k
        best = max(best, sum(a))
    return best
def g3068():
    n = ri(2, 9); return [arr(n, 0, 15), ri(1, 15), tedges(n)]
check(xorsum, xorsum_b, g3068)
P(3068, "maximumValueSum", [["nums", "number[]"], ["k", "number"], ["edges", "number[][]"]], "number",
"""An undirected tree has `n = nums.length` nodes labelled `0` to `n − 1`, and node `i` has value `nums[i]`. """ + TREE_NOTE + """

An operation picks any edge `[u, v]` and replaces both `nums[u]` and `nums[v]` with their bitwise XOR with `k`. Using any number of operations (including none), return the largest possible sum of all node values.

Constraints: 2 ≤ n ≤ 1000, edges.length = n − 1, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", xorsum,
 [[[1, 2, 1], 3, [[0, 1], [0, 2]]], [[2, 3], 7, [[0, 1]]], [[7, 7, 7, 7, 7, 7], 3, [[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]]],
  [[0, 0, 0], 5, [[0, 1], [1, 2]]], [[5, 9], 1, [[1, 0]]]] +
 [[arr(n, 0, 10**9), ri(1, 10**9), tedges(n)] for n in [10, 100, 500, 1000]])

# ---------------- 3241 ----------------
def marktime(edges):
    n = len(edges) + 1; g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    w = [1 if x % 2 else 2 for x in range(n)]
    d1 = [0] * n; d2 = [0] * n; via = [-1] * n
    for u in reversed(order):
        for v, _ in g[u]:
            if v == par[u]: continue
            c = d1[v] + w[v]
            if c > d1[u]: d2[u] = d1[u]; d1[u] = c; via[u] = v
            elif c > d2[u]: d2[u] = c
    up = [0] * n
    for u in order[1:]:
        p = par[u]; other = d2[p] if via[p] == u else d1[p]
        up[u] = w[p] + max(up[p], other)
    return [max(d1[u], up[u]) for u in range(n)]
def marktime_b(edges):
    n = len(edges) + 1; g = adjl(n, edges); res = []
    for s in range(n):
        t = [None] * n; t[s] = 0; pq = [(0, s)]
        while pq:
            d, u = heapq.heappop(pq)
            if d > t[u]: continue
            for v, _ in g[u]:
                nd = d + (1 if v % 2 else 2)
                if t[v] is None or nd < t[v]: t[v] = nd; heapq.heappush(pq, (nd, v))
        res.append(max(t))
    return res
def g3241():
    return [tedges(ri(2, 10))]
check(marktime, marktime_b, g3241)
P(3241, "timeTaken", [["edges", "number[][]"]], "number[]",
"""An undirected tree has `n = edges.length + 1` nodes labelled `0` to `n − 1`. """ + TREE_NOTE + """ All nodes start unmarked.

If you mark node `i` at time `t = 0`, marking then spreads:
- an odd-labelled node becomes marked at time `t` if some neighbour was marked at time `t − 1`;
- an even-labelled node becomes marked at time `t` if some neighbour was marked at time `t − 2`.

For each node `i`, find the time at which every node is marked when only `i` is marked at time 0. Each start is considered on its own. Return the answers as an array.

Constraints: 2 ≤ n ≤ 1500, edges.length = n − 1.""", marktime,
 [[[[0, 1], [0, 2]]], [[[0, 1]]], [[[2, 4], [0, 1], [2, 3], [0, 2]]], [[[0, 1], [1, 2], [2, 3], [3, 4]]], [[[0, 1], [0, 2], [0, 3], [0, 4]]]] +
 [[tedges(n, chain=c)] for n, c in [(10, 0), (100, .5), (600, .2), (1500, .95)]])

# ---------------- 3367 ----------------
def keepk(edges, k):
    n = len(edges) + 1; g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    full = [0] * n; part = [0] * n   # part: at most k-1 child edges (edge to parent kept)
    for u in reversed(order):
        base = 0; gains = []
        for v, w in g[u]:
            if v == par[u]: continue
            base += full[v]; d = part[v] + w - full[v]
            if d > 0: gains.append(d)
        gains.sort(reverse=True)
        full[u] = base + sum(gains[:k]); part[u] = base + sum(gains[:k - 1])
    return full[0]
def keepk_b(edges, k):
    n = len(edges) + 1; best = 0
    for m in range(1 << len(edges)):
        deg = [0] * n; s = 0
        for i, (u, v, w) in enumerate(edges):
            if m >> i & 1: deg[u] += 1; deg[v] += 1; s += w
        if max(deg) <= k: best = max(best, s)
    return best
def g3367():
    n = ri(2, 10); return [tedges(n, w=(1, 9)), ri(1, 4)]
check(keepk, keepk_b, g3367)
P(3367, "maximizeSumOfWeights", [["edges", "number[][]"], ["k", "number"]], "number",
"""An undirected tree has `n = edges.length + 1` nodes labelled `0` to `n − 1`. Each entry `[u, v, w]` of `edges` joins `u` and `v` with an edge of weight `w`.

Remove any set of edges (possibly none) so that every node touches at most `k` of the remaining edges. Return the largest possible total weight of the remaining edges.

Constraints: 2 ≤ n ≤ 800, edges.length = n − 1, 1 ≤ k ≤ n − 1, 1 ≤ w ≤ 10⁶.""", keepk,
 [[[[0, 1, 4], [0, 2, 2], [2, 3, 12], [2, 4, 6]], 2], [[[0, 1, 5], [1, 2, 10], [0, 3, 15], [3, 4, 20], [3, 5, 5], [0, 6, 10]], 3], [[[0, 1, 7]], 1],
  [[[0, 1, 1], [0, 2, 2], [0, 3, 3], [0, 4, 4]], 1], [[[0, 1, 5], [1, 2, 5], [2, 3, 5]], 1]] +
 [[tedges(n, chain=c, w=(1, 10**6)), k] for n, c, k in [(10, 0, 2), (100, .5, 1), (500, .2, 3), (800, .95, 1), (600, 0, 2)]])

# ---------------- 3544 ----------------
def invsum(edges, nums, k):
    n = len(nums); g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    # f[u][s][d]: best sum of subtree u, s = 1 if an odd number of ancestors are inverted, d = edges to nearest inverted ancestor (capped at k)
    f = [None] * n
    for u in reversed(order):
        kids = [v for v, _ in g[u] if v != par[u]]
        cur = [[0] * (k + 1) for _ in range(2)]
        for s in range(2):
            for d in range(1, k + 1):
                nd = min(d + 1, k)
                best = (-nums[u] if s else nums[u]) + sum(f[v][s][nd] for v in kids)
                if d == k:
                    t = s ^ 1
                    best = max(best, (-nums[u] if t else nums[u]) + sum(f[v][t][1] for v in kids))
                cur[s][d] = best
        f[u] = cur
    return f[0][0][k]
def invsum_b(edges, nums, k):
    n = len(nums); g = adjl(n, edges); order, par, _, dep, _ = bfs(g, 0); best = None
    anc = [[] for _ in range(n)]
    for u in order[1:]: anc[u] = anc[par[u]] + [par[u]]
    for m in range(1 << n):
        if any(m >> u & 1 and m >> a & 1 and dep[u] - dep[a] < k for u in range(n) for a in anc[u]): continue
        tot = sum(nums[u] * (-1) ** ((m >> u & 1) + sum(m >> a & 1 for a in anc[u])) for u in range(n))
        best = tot if best is None else max(best, tot)
    return best
def g3544():
    n = ri(2, 9); return [tedges(n, chain=.5), arr(n, -9, 9), ri(1, 4)]
check(invsum, invsum_b, g3544)
P(3544, "subtreeInversionSum", [["edges", "number[][]"], ["nums", "number[]"], ["k", "number"]], "number",
"""An undirected tree has `n = nums.length` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` has value `nums[i]`.

Inverting a node multiplies the value of every node in its subtree (itself included) by −1. You may invert any set of nodes, all at once, with one rule: if two inverted nodes are such that one is an ancestor of the other, they must be at least `k` edges apart. A node inside several inverted subtrees is multiplied by −1 once for each of them. Return the largest possible sum of all node values.

Constraints: 2 ≤ n ≤ 800, edges.length = n − 1, −5·10⁴ ≤ nums[i] ≤ 5·10⁴, 1 ≤ k ≤ 50.""", invsum,
 [[[[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]], [4, -8, -6, 3, 7, -2, 5], 2], [[[0, 1], [1, 2], [2, 3], [3, 4]], [-1, 3, -2, 4, -5], 2], [[[0, 1], [0, 2]], [0, -1, -2], 3],
  [[[0, 1], [1, 2]], [-5, 5, -5], 1], [[[0, 1], [1, 2], [2, 3]], [-1, -1, -1, -1], 4]] +
 [[tedges(n, chain=c), arr(n, -50000, 50000), k] for n, c, k in [(10, .3, 2), (100, .5, 3), (400, .2, 10), (800, .95, 50), (500, .5, 5)]])

# ---------------- 3553 ----------------
def steiner3(edges, queries):
    n = len(edges) + 1; L = LCA(adjl(n, edges), 0); D = L.dist
    def d(a, b): return D[a] + D[b] - 2 * D[L.lca(a, b)]
    return [(d(a, b) + d(b, c) + d(a, c)) // 2 for a, b, c in queries]
def steiner3_b(edges, queries):
    n = len(edges) + 1; g = adjl(n, edges); wt = {}
    for u, v, w in edges: wt[frozenset((u, v))] = w
    res = []
    for a, b, c in queries:
        es = set()
        for x in (a, b):
            p = path_nodes(g, x, c); es |= {frozenset((p[i], p[i + 1])) for i in range(len(p) - 1)}
        res.append(sum(wt[e] for e in es))
    return res
def q3(n, m):
    out = []
    for _ in range(m):
        out.append(R.sample(range(n), 3) if n >= 3 else [ri(0, n - 1) for _ in range(3)])
    return out
def g3553():
    n = ri(3, 10); return [tedges(n, w=(1, 9)), q3(n, 5)]
check(steiner3, steiner3_b, g3553)
P(3553, "minimumWeight", [["edges", "number[][]"], ["queries", "number[][]"]], "number[]",
"""An undirected tree has `n = edges.length + 1` nodes labelled `0` to `n − 1`. Each entry `[u, v, w]` of `edges` joins `u` and `v` with an edge of weight `w`.

For each query `[src1, src2, dest]` (three different nodes), find a connected set of edges in which both `src1` and `src2` can reach `dest`, with the smallest possible total weight, and return that weight. Return the answers in query order.

Constraints: 3 ≤ n ≤ 800, 1 ≤ w ≤ 10⁴, 1 ≤ queries.length ≤ 100.""", steiner3,
 [[[[0, 1, 2], [1, 2, 3], [1, 3, 5], [1, 4, 4], [2, 5, 6]], [[2, 3, 4], [0, 2, 5]]], [[[1, 0, 8], [0, 2, 7]], [[0, 1, 2]]], [[[0, 1, 1], [1, 2, 1], [2, 3, 1]], [[0, 3, 1], [0, 1, 3], [1, 2, 0]]],
  [[[0, 1, 10000], [0, 2, 10000], [0, 3, 10000]], [[1, 2, 3], [3, 1, 0]]]] +
 [[tedges(n, chain=c, w=(1, 10000)), q3(n, m)] for n, c, m in [(10, 0, 10), (100, .5, 30), (400, .2, 80), (800, .95, 100), (600, .3, 100)]])

# ---------------- 3559 ----------------
def oddways(edges, queries):
    n = len(edges) + 1; L = LCA(adjl(n, edges, 1), 1); dep = L.dep; res = []
    for u, v in queries:
        ln = dep[u] + dep[v] - 2 * dep[L.lca(u, v)]
        res.append(pow(2, ln - 1, MOD) if ln else 0)
    return res
def oddways_b(edges, queries):
    n = len(edges) + 1; g = adjl(n, edges, 1); res = []
    for u, v in queries:
        ln = len(path_nodes(g, u, v)) - 1
        res.append(sum(1 for ws in product((1, 2), repeat=ln) if sum(ws) % 2) % MOD)
    return res
def g3559():
    n = ri(2, 9); return [tedges(n, 1), mkq(n, 5, 1)]
check(oddways, oddways_b, g3559)
P(3559, "assignEdgeWeights", [["edges", "number[][]"], ["queries", "number[][]"]], "number[]",
"""An undirected tree has `n = edges.length + 1` nodes labelled `1` to `n`. """ + TREE_NOTE + """

For each query `[u, v]`, consider only the edges on the path between `u` and `v`. Each of those edges is given weight 1 or 2. Count the ways to assign these weights so that the total weight of the path is odd (a path with no edges has total 0). Return the counts in query order, each modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 1000, edges.length = n − 1, 1 ≤ queries.length ≤ 100, 1 ≤ u, v ≤ n.""", oddways,
 [[[[1, 2]], [[1, 1], [1, 2]]], [[[1, 2], [1, 3], [3, 4], [3, 5]], [[1, 4], [3, 4], [2, 5]]], [[[1, 2], [2, 3]], [[3, 3], [1, 3]]]] +
 [[tedges(n, 1, chain=c), mkq(n, m, 1)] for n, c, m in [(10, 0, 10), (100, .5, 30), (400, .2, 80), (1000, .98, 100), (800, .3, 100)]])

# ---------------- 3562 ----------------
def stocks(n, present, future, hierarchy, budget):
    kids = [[] for _ in range(n + 1)]
    for u, v in hierarchy: kids[u].append(v)
    order = [1]
    for u in order: order += kids[u]
    NEG = -10**9
    dp = [None] * (n + 1)   # dp[u][pb][b]: best profit in subtree u spending exactly b, pb = boss bought
    def merge(A, B):
        C = [NEG] * (budget + 1)
        for i, a in enumerate(A):
            if a == NEG: continue
            for j in range(budget + 1 - i):
                if B[j] != NEG and a + B[j] > C[i + j]: C[i + j] = a + B[j]
        return C
    for u in reversed(order):
        A0 = [0] + [NEG] * budget; A1 = A0[:]
        for v in kids[u]: A0 = merge(A0, dp[v][0]); A1 = merge(A1, dp[v][1])
        res = []
        for pb in (0, 1):
            c = present[u - 1] // 2 if pb else present[u - 1]; gain = future[u - 1] - c
            r = A0[:]
            for b in range(c, budget + 1):
                if A1[b - c] != NEG: r[b] = max(r[b], A1[b - c] + gain)
            res.append(r)
        dp[u] = res
    return max(dp[1][0])
def stocks_b(n, present, future, hierarchy, budget):
    boss = [0] * (n + 1)
    for u, v in hierarchy: boss[v] = u
    best = 0
    for m in range(1 << n):
        cost = prof = 0
        for i in range(1, n + 1):
            if m >> (i - 1) & 1:
                c = present[i - 1] // 2 if boss[i] and m >> (boss[i] - 1) & 1 else present[i - 1]
                cost += c; prof += future[i - 1] - c
        if cost <= budget: best = max(best, prof)
    return best
def hier(n, chain=0.0):
    out = []
    for i in range(2, n + 1): out.append([i - 1 if R.random() < chain else ri(1, i - 1), i])
    lab = [1] + R.sample(range(2, n + 1), n - 1); lab = [0] + lab
    out = [[lab[u], lab[v]] for u, v in out]; R.shuffle(out); return out
def g3562():
    n = ri(1, 9); return [n, arr(n, 1, 10), arr(n, 1, 10), hier(n), ri(1, 20)]
check(stocks, stocks_b, g3562)
P(3562, "maxProfit", [["n", "number"], ["present", "number[]"], ["future", "number[]"], ["hierarchy", "number[][]"], ["budget", "number"]], "number",
"""A company has `n` employees numbered `1` to `n`; employee 1 is the CEO. Each entry `[u, v]` of `hierarchy` says `u` is the direct boss of `v`, and every employee except the CEO has exactly one direct boss.

Each employee may buy their company stock at most once. Employee `i` normally pays `present[i − 1]` and can later sell it for `future[i − 1]`. If an employee's direct boss also buys, the employee pays only `⌊present[i − 1] / 2⌋` instead. The total amount paid may not exceed `budget`, and sale proceeds cannot be used to pay. Return the largest possible total profit (sale prices minus amounts paid).

Constraints: 1 ≤ n ≤ 80, 1 ≤ present[i], future[i] ≤ 50, 1 ≤ budget ≤ 80.""", stocks,
 [[2, [1, 2], [4, 3], [[1, 2]], 3], [2, [3, 4], [5, 8], [[1, 2]], 4], [3, [4, 6, 8], [7, 9, 11], [[1, 2], [1, 3]], 10],
  [1, [5], [3], [], 10], [3, [5, 2, 3], [8, 5, 6], [[1, 2], [2, 3]], 7]] +
 [[n, arr(n, 1, 50), arr(n, 1, 50), hier(n, c), b] for n, c, b in [(10, 0, 30), (30, .5, 50), (60, .2, 80), (80, .9, 80)]])

# ---------------- 3575 ----------------
def dmask(x):
    m = 0
    for ch in str(x):
        b = 1 << int(ch)
        if m & b: return -1
        m |= b
    return m
def goodsub(vals, par):
    n = len(vals); kids = [[] for _ in range(n)]
    for i in range(1, n): kids[par[i]].append(i)
    order = [0]
    for u in order: order += kids[u]
    items = [None] * n; total = 0
    for u in reversed(order):
        it = {}
        for v in kids[u]:
            for m, x in items[v].items():
                if it.get(m, 0) < x: it[m] = x
        m = dmask(vals[u])
        if m >= 0 and it.get(m, 0) < vals[u]: it[m] = vals[u]
        items[u] = it
        dp = [-1] * 1024; dp[0] = 0
        for m, x in it.items():
            comp = 1023 ^ m; s = comp
            while True:
                if dp[s] >= 0 and dp[s] + x > dp[s | m]: dp[s | m] = dp[s] + x
                if s == 0: break
                s = (s - 1) & comp
        total += max(dp)
    return total % MOD
def goodsub_b(vals, par):
    n = len(vals); tot = 0
    for u in range(n):
        sub = [v for v in range(n) if any(x == u for x in iter_anc(v, par))]
        best = 0
        for r in range(1, len(sub) + 1):
            for c in combinations(sub, r):
                s = "".join(str(vals[x]) for x in c)
                if len(set(s)) == len(s): best = max(best, sum(vals[x] for x in c))
        tot += best
    return tot % MOD
def iter_anc(v, par):
    while v != -1: yield v; v = par[v]
def rpar(n, chain=0.0): return [-1] + [i - 1 if R.random() < chain else ri(0, i - 1) for i in range(1, n)]
def rv(): return int("".join(map(str, R.sample(range(10), ri(1, 4))))) or ri(1, 9)
def g3575():
    n = ri(1, 8); return [[R.choice([rv(), ri(1, 300)]) for _ in range(n)], rpar(n)]
check(goodsub, goodsub_b, g3575)
def big3575(n, c): return [[R.choice([rv(), ri(1, 10**9)]) for _ in range(n)], rpar(n, c)]
P(3575, "goodSubtreeSum", [["vals", "number[]"], ["par", "number[]"]], "number",
"""A tree has `n = vals.length` nodes labelled `0` to `n − 1`, rooted at node 0; `par[i]` is the parent of node `i`, and `par[0] = −1`. Node `i` has a positive value `vals[i]`.

A set of nodes is good if, writing all their values in decimal, no digit 0–9 appears more than once in total. (So a value with a repeated digit can never be chosen.) The score of a set is the sum of its values; the empty set has score 0.

For each node `u`, let `best[u]` be the largest score of a good set made only of nodes in the subtree of `u` (`u` and its descendants; the set need not be connected). Return the sum of `best[u]` over all nodes, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 300, 1 ≤ vals[i] ≤ 10⁹.""", goodsub,
 [[[2, 3], [-1, 0]], [[1, 5, 2], [-1, 0, 0]], [[34, 1, 2], [-1, 0, 1]], [[11, 22, 3], [-1, 0, 0]], [[3], [-1]], [[123, 456, 789, 10], [-1, 0, 1, 2]]] +
 [big3575(n, c) for n, c in [(10, 0), (40, .5), (150, .2), (300, .9), (300, 0)]])

# ---------------- 3585 ----------------
def wmedian(n, edges, queries):
    g = adjl(n, edges); L = LCA(g, 0); D = L.dist; up = L.up; res = []
    for u, v in queries:
        l = L.lca(u, v); T = D[u] + D[v] - 2 * D[l]
        if 2 * (D[u] - D[l]) >= T:
            # deepest-to-shallowest along u side: first x (from u) with 2*(D[u]-D[x]) >= T
            if 2 * 0 >= T: res.append(u); continue
            x = u
            for j in range(L.LOG - 1, -1, -1):
                y = up[j][x]
                if L.dep[y] >= L.dep[l] and 2 * (D[u] - D[y]) < T: x = y
            res.append(L.par[x])
        else:
            # first x on l..v with 2*(D[u] - 2D[l] + D[x]) >= T: shallowest ancestor of v satisfying it
            x = v
            for j in range(L.LOG - 1, -1, -1):
                y = up[j][x]
                if L.dep[y] > L.dep[l] and 2 * (D[u] - 2 * D[l] + D[y]) >= T: x = y
            res.append(x)
    return res
def wmedian_b(n, edges, queries):
    g = adjl(n, edges); wt = {}
    for a, b, w in edges: wt[a, b] = wt[b, a] = w
    res = []
    for u, v in queries:
        p = path_nodes(g, u, v); T = sum(wt[p[i], p[i + 1]] for i in range(len(p) - 1)); s = 0
        for i, x in enumerate(p):
            if i: s += wt[p[i - 1], x]
            if 2 * s >= T: res.append(x); break
    return res
def g3585():
    n = ri(1, 10); return [n, tedges(n, w=(1, 9)), mkq(n, 6)]
check(wmedian, wmedian_b, g3585, 400)
P(3585, "findMedian", [["n", "number"], ["edges", "number[][]"], ["queries", "number[][]"]], "number[]",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`. Each entry `[u, v, w]` of `edges` joins `u` and `v` with an edge of weight `w`.

For a query `[u, v]`, walk the path from `u` to `v` and let `T` be its total weight. The weighted median is the first node `x` on this walk (starting with `u` itself) such that the total weight walked from `u` to `x` is at least `T / 2`. Return the weighted median of each query, in order.

Constraints: 1 ≤ n ≤ 800, 1 ≤ w ≤ 10⁹, 1 ≤ queries.length ≤ 100.""", wmedian,
 [[2, [[0, 1, 7]], [[1, 0], [0, 1]]], [3, [[0, 1, 2], [2, 0, 4]], [[0, 1], [2, 0], [1, 2]]], [5, [[0, 1, 2], [0, 2, 5], [1, 3, 1], [2, 4, 3]], [[3, 4], [1, 2], [2, 3]]],
  [1, [], [[0, 0]]], [4, [[0, 1, 1], [1, 2, 1], [2, 3, 1]], [[0, 3], [3, 0], [1, 1], [0, 2]]]] +
 [[n, tedges(n, chain=c, w=(1, hi)), mkq(n, m)] for n, c, hi, m in [(10, 0, 9, 10), (100, .5, 100, 30), (400, .2, 10**9, 80), (800, .95, 5, 100), (400, .3, 10**9, 100)]])

# ---------------- 3593 ----------------
def eqleaf(n, edges, cost):
    g = adjl(n, edges); order, par, *_ = bfs(g, 0); best = [0] * n; ans = 0
    for u in reversed(order):
        ch = [best[v] for v, _ in g[u] if v != par[u]]
        if ch:
            m = max(ch); ans += sum(1 for x in ch if x < m)
        else: m = 0
        best[u] = cost[u] + m
    return ans
def eqleaf_b(n, edges, cost):
    g = adjl(n, edges); order, par, *_ = bfs(g, 0)
    best = n
    for S in range(1 << n):
        c = bin(S).count("1")
        if c >= best: continue
        st = [None] * n; ok = True   # (flexible?, value)
        for u in reversed(order):
            ch = [st[v] for v, _ in g[u] if v != par[u]]
            fixed = {x for f, x in ch if not f}; lb = max([x for f, x in ch if f], default=0)
            if len(fixed) > 1 or (fixed and min(fixed) < lb): ok = False; break
            if fixed: s = (False, fixed.pop())
            elif ch: s = (True, lb)
            else: s = (False, 0)
            st[u] = (True, s[1] + cost[u]) if S >> u & 1 else (s[0], s[1] + cost[u])
        if ok: best = c
    return best
def g3593():
    n = ri(2, 9); return [n, tedges(n), arr(n, 1, 4)]
check(eqleaf, eqleaf_b, g3593)
P(3593, "minIncrease", [["n", "number"], ["edges", "number[][]"], ["cost", "number[]"]], "number",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`, rooted at node 0. """ + TREE_NOTE + """ Node `i` has cost `cost[i]`, and the score of a path is the sum of the costs of its nodes.

You may increase the cost of any nodes, each by any non-negative amount. Make all paths from the root to a leaf have the same score while changing as few nodes as possible. Return the number of nodes whose cost is increased.

Constraints: 2 ≤ n ≤ 1000, edges.length = n − 1, 1 ≤ cost[i] ≤ 10⁹.""", eqleaf,
 [[3, [[0, 1], [0, 2]], [2, 1, 3]], [3, [[0, 1], [1, 2]], [5, 1, 4]], [5, [[0, 4], [0, 1], [1, 2], [1, 3]], [3, 4, 1, 1, 7]],
  [4, [[0, 1], [0, 2], [0, 3]], [1, 2, 2, 2]], [5, [[0, 1], [0, 2], [1, 3], [2, 4]], [1, 1, 2, 3, 2]]] +
 [[n, tedges(n, chain=c), arr(n, 1, hi)] for n, c, hi in [(10, 0, 5), (100, .5, 3), (500, .2, 10**9), (1000, .95, 2), (700, .3, 4)]])

# ---------------- 3772 ----------------
def subscore(n, edges, good):
    g = adjl(n, edges); order, par, *_ = bfs(g, 0); val = [1 if x else -1 for x in good]
    down = val[:]
    for u in reversed(order):
        if par[u] >= 0: down[par[u]] += max(0, down[u])
    ans = [0] * n; ans[0] = down[0]
    for u in order[1:]:
        p = par[u]; rest = ans[p] - max(0, down[u])
        ans[u] = down[u] + max(0, rest)
    return ans
def subscore_b(n, edges, good):
    g = adjl(n, edges); res = [-10**9] * n
    for m in range(1, 1 << n):
        nodes = [u for u in range(n) if m >> u & 1]; seen = {nodes[0]}; st = [nodes[0]]
        while st:
            x = st.pop()
            for v, _ in g[x]:
                if m >> v & 1 and v not in seen: seen.add(v); st.append(v)
        if len(seen) != len(nodes): continue
        s = sum(1 if good[u] else -1 for u in nodes)
        for u in nodes: res[u] = max(res[u], s)
    return res
def g3772():
    n = ri(2, 10); return [n, tedges(n), arr(n, 0, 1)]
check(subscore, subscore_b, g3772)
P(3772, "maxSubgraphScore", [["n", "number"], ["edges", "number[][]"], ["good", "number[]"]], "number[]",
"""An undirected tree has `n` nodes labelled `0` to `n − 1`. """ + TREE_NOTE + """ Node `i` is good if `good[i] = 1` and bad if `good[i] = 0`.

The score of a connected set of nodes is the number of good nodes in it minus the number of bad nodes. For every node `i`, find the largest score of a connected set that contains `i`. Return the answers as an array.

Constraints: 2 ≤ n ≤ 900, edges.length = n − 1, good[i] is 0 or 1.""", subscore,
 [[3, [[0, 1], [1, 2]], [1, 0, 1]], [5, [[1, 0], [1, 2], [1, 3], [3, 4]], [0, 1, 0, 1, 1]], [2, [[0, 1]], [0, 0]],
  [4, [[0, 1], [0, 2], [0, 3]], [0, 1, 1, 1]], [4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1, 1]]] +
 [[n, tedges(n, chain=c), [1 if R.random() < p else 0 for _ in range(n)]] for n, c, p in [(10, 0, .5), (100, .5, .4), (500, .2, .5), (900, .95, .5), (500, .3, .3)]])

dump(__file__)

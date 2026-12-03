from pk import *

def rgraph(n, m, base=0):
    """random simple undirected graph on base..base+n-1 with up to m distinct edges"""
    es = set(); tries = 0
    while len(es) < m and tries < 20 * m + 20:
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a == b: continue
        es.add((min(a, b), max(a, b)))
    out = [[a + base, b + base] if R.random() < .5 else [b + base, a + base] for a, b in es]
    R.shuffle(out)
    return out

def rconn(n, extra):
    es = set()
    for i in range(1, n): es.add((ri(0, i - 1), i))
    tries = 0
    while len(es) < n - 1 + extra and tries < 50 * (extra + 1):
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: es.add((min(a, b), max(a, b)))
    perm = list(range(n)); R.shuffle(perm)
    out = [[perm[a], perm[b]] for a, b in es]; R.shuffle(out)
    return out

class DSU:
    def __init__(s, n): s.p = list(range(n))
    def find(s, x):
        p = s.p
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    def union(s, a, b):
        a, b = s.find(a), s.find(b)
        if a == b: return False
        s.p[a] = b; return True

def comps_bfs(n, edges):
    adj = [[] for _ in range(n)]
    for e in edges: adj[e[0]].append(e[1]); adj[e[1]].append(e[0])
    seen = [False] * n; c = 0
    for s in range(n):
        if seen[s]: continue
        c += 1; seen[s] = True; st = [s]
        while st:
            u = st.pop()
            for v in adj[u]:
                if not seen[v]: seen[v] = True; st.append(v)
    return c

# ---------------- 3607 Power Grid Maintenance ----------------
def pq(c, connections, queries):
    d = DSU(c + 1)
    for a, b in connections: d.union(a, b)
    heaps = defaultdict(list)
    for x in range(1, c + 1): heaps[d.find(x)].append(x)   # already sorted -> valid heap
    on = [True] * (c + 1); res = []
    for t, x in queries:
        if t == 2: on[x] = False; continue
        if on[x]: res.append(x); continue
        h = heaps[d.find(x)]
        while h and not on[h[0]]: heapq.heappop(h)
        res.append(h[0] if h else -1)
    return res
def pq_b(c, connections, queries):
    adj = defaultdict(list)
    for a, b in connections: adj[a].append(b); adj[b].append(a)
    on = [True] * (c + 1); res = []
    for t, x in queries:
        if t == 2: on[x] = False; continue
        if on[x]: res.append(x); continue
        seen = {x}; st = [x]
        while st:
            u = st.pop()
            for v in adj[u]:
                if v not in seen: seen.add(v); st.append(v)
        cand = [v for v in seen if on[v]]
        res.append(min(cand) if cand else -1)
    return res
def pq_gen(c, m, q):
    conns = rgraph(c, m, 1)
    qs = [[1 if R.random() < .5 else 2, ri(1, c)] for _ in range(q)]
    if not any(t == 1 for t, _ in qs): qs.append([1, ri(1, c)])
    return [c, conns, qs]
check(pq, pq_b, lambda: pq_gen(ri(1, 8), ri(0, 8), ri(1, 12)), 400)
P(3607, "processQueries", [["c", "number"], ["connections", "number[][]"], ["queries", "number[][]"]], "number[]",
"""There are `c` power stations numbered `1` to `c`. Each `connections[i] = [u, v]` is an undirected cable between stations `u` and `v`. Stations that are linked by cables, directly or through other stations, form one power grid. At the start every station is online.

Process `queries` in order:
- `[1, x]`: a maintenance check is sent to station `x`. If `x` is online, it handles the check itself and the answer is `x`. Otherwise the answer is the smallest id of an online station in the same grid as `x`, or `-1` if that grid has no online station.
- `[2, x]`: station `x` goes offline for good. Its cables stay in place, so the grids never change.

Return the answers to the type-1 queries, in order.

Constraints: 1 ≤ c ≤ 800, 0 ≤ connections.length ≤ 800, 1 ≤ u, v ≤ c, u ≠ v, no cable is listed twice, 1 ≤ queries.length ≤ 1200, queries[i] is [1, x] or [2, x] with 1 ≤ x ≤ c, and at least one query has type 1.""", pq,
 [[4, [[1, 2], [3, 4]], [[2, 1], [1, 1], [2, 2], [1, 2], [1, 4]]],
  [6, [[1, 3], [3, 5], [2, 4]], [[2, 3], [1, 3], [2, 1], [1, 3], [1, 5], [2, 5], [1, 1], [1, 6]]],
  [1, [], [[1, 1], [2, 1], [1, 1], [2, 1], [1, 1]]],
  [5, [[1, 2], [2, 3], [3, 4], [4, 5]], [[1, 3], [2, 1], [1, 1], [2, 2], [1, 2]]],
  [3, [], [[1, 1], [2, 1], [1, 1]]]] +
 [pq_gen(ri(5, 30), ri(0, 30), ri(10, 40)) for _ in range(5)] + [pq_gen(800, 800, 1200), pq_gen(600, 200, 800)])

# ---------------- 3608 Minimum Time for K Connected Components ----------------
def mt(n, edges, k):
    def comps(t):
        d = DSU(n); c = n
        for u, v, w in edges:
            if w > t and d.union(u, v): c -= 1
        return c
    cand = sorted(set([0] + [e[2] for e in edges]))
    lo, hi = 0, len(cand) - 1          # comps(cand[hi]) == n >= k
    while lo < hi:
        mid = (lo + hi) // 2
        if comps(cand[mid]) >= k: hi = mid
        else: lo = mid + 1
    return cand[lo]
def mt_b(n, edges, k):
    t = 0
    while comps_bfs(n, [e for e in edges if e[2] > t]) < k: t += 1
    return t
def mt_gen(n, m, tmax):
    es = rgraph(n, m)
    return [n, [[a, b, ri(1, tmax)] for a, b in es], ri(1, n)]
check(mt, mt_b, lambda: mt_gen(ri(1, 7), ri(0, 10), ri(1, 9)), 400)
P(3608, "minTime", [["n", "number"], ["edges", "number[][]"], ["k", "number"]], "number",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`. Each `edges[i] = [u, v, time]` is an edge between `u` and `v` that disappears at moment `time`: at moment `t`, every edge with `time ≤ t` has been removed and the rest are still present.

Return the smallest integer `t ≥ 0` such that, at moment `t`, the graph has at least `k` connected components.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1200, 0 ≤ u, v < n, u ≠ v, no pair of nodes has more than one edge, 1 ≤ time ≤ 10⁹, 1 ≤ k ≤ n.""", mt,
 [[4, [[0, 1, 5], [1, 2, 2], [2, 3, 7]], 3], [4, [[0, 1, 5], [1, 2, 2], [2, 3, 7], [3, 0, 4]], 2], [3, [[0, 1, 6]], 1],
  [2, [[0, 1, 3]], 2], [3, [[0, 1, 2], [1, 2, 4]], 3], [3, [[0, 2, 5]], 2], [1, [], 1], [5, [], 5]] +
 [mt_gen(ri(3, 20), ri(0, 30), R.choice([5, 10**9])) for _ in range(5)] +
 [mt_gen(1000, 1200, 10**9), mt_gen(500, 700, 50)])

# ---------------- 3613 Minimize Maximum Component Cost ----------------
def mc(n, edges, k):
    if n <= k: return 0
    d = DSU(n); c = n
    for u, v, w in sorted(edges, key=lambda e: e[2]):
        if d.union(u, v):
            c -= 1
            if c <= k: return w
    return 0
def mc_b(n, edges, k):
    # try each threshold: keep all edges of weight <= T; components must be <= k
    for T in sorted(set([0] + [e[2] for e in edges])):
        if comps_bfs(n, [e for e in edges if e[2] <= T]) <= k: return T
def mc_gen(n, extra, wmax):
    return [n, [[a, b, ri(1, wmax)] for a, b in rconn(n, extra)], ri(1, n)]
check(mc, mc_b, lambda: mc_gen(ri(1, 8), ri(0, 8), ri(1, 9)), 400)
P(3613, "minCost", [["n", "number"], ["edges", "number[][]"], ["k", "number"]], "number",
"""A connected undirected graph has `n` nodes numbered `0` to `n - 1`, and each `edges[i] = [u, v, w]` is an edge of weight `w`.

You may delete any set of edges, as long as the graph that remains has at most `k` connected components. The cost of a component is the largest weight among its remaining edges, or `0` if it has none. Return the smallest possible value of the largest component cost.

Constraints: 1 ≤ n ≤ 1000, n - 1 ≤ edges.length ≤ 1500, 0 ≤ u, v < n, u ≠ v, no pair of nodes has more than one edge, 1 ≤ w ≤ 10⁶, 1 ≤ k ≤ n, the graph is connected.""", mc,
 [[4, [[0, 1, 7], [1, 2, 1], [2, 3, 3]], 2], [3, [[0, 1, 2], [1, 2, 9], [0, 2, 4]], 1], [3, [[0, 1, 5], [1, 2, 5]], 3],
  [5, [[0, 1, 4], [1, 2, 3], [1, 3, 2], [3, 4, 6]], 2], [4, [[0, 1, 5], [1, 2, 5], [2, 3, 5]], 1], [1, [], 1]] +
 [mc_gen(ri(3, 25), ri(0, 20), R.choice([10, 10**6])) for _ in range(5)] +
 [mc_gen(1000, 500, 10**6), mc_gen(700, 300, 20)])

# ---------------- 3650 Minimum Cost Path with Edge Reversals ----------------
def mcr(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, 2 * w))
    dist = [float("inf")] * n; dist[0] = 0; h = [(0, 0)]
    while h:
        d, u = heapq.heappop(h)
        if d > dist[u]: continue
        if u == n - 1: return d
        for v, w in adj[u]:
            if d + w < dist[v]: dist[v] = d + w; heapq.heappush(h, (d + w, v))
    return -1
def mcr_b(n, edges):
    # exact model: state (node, set of nodes whose switch is used)
    out = [[] for _ in range(n)]; inc = [[] for _ in range(n)]
    for u, v, w in edges: out[u].append((v, w)); inc[v].append((u, w))
    best = {(0, 0): 0}; h = [(0, 0, 0)]
    while h:
        d, u, m = heapq.heappop(h)
        if best.get((u, m)) != d: continue
        if u == n - 1: return d
        moves = [(v, w, m) for v, w in out[u]]
        if not m >> u & 1: moves += [(v, 2 * w, m | 1 << u) for v, w in inc[u]]
        for v, w, m2 in moves:
            if d + w < best.get((v, m2), float("inf")): best[(v, m2)] = d + w; heapq.heappush(h, (d + w, v, m2))
    return -1
def mcr_gen(n, m, wmax):
    es = set(); tries = 0
    while len(es) < m and tries < 20 * m:
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: es.add((a, b))
    out = [[a, b, ri(1, wmax)] for a, b in es]; R.shuffle(out)
    return [n, out]
check(mcr, mcr_b, lambda: mcr_gen(ri(2, 7), ri(1, 12), ri(1, 9)), 400)
P(3650, "minCost", [["n", "number"], ["edges", "number[][]"]], "number",
"""A directed graph has `n` nodes numbered `0` to `n - 1`, and each `edges[i] = [u, v, w]` is an edge from `u` to `v` that costs `w` to traverse.

Every node has a one-time switch. While you stand at a node `u` (including node `0` at the start) whose switch has not been used yet, you may use it to flip one edge `v → u` that points into `u` so that it points `u → v`, and then immediately walk along it to `v`, paying `2 * w`. The flip only lasts for that one move.

Starting at node `0`, return the minimum total cost to reach node `n - 1`, or `-1` if it cannot be reached.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ edges.length ≤ 2000, 0 ≤ u, v < n, u ≠ v, 1 ≤ w ≤ 1000.""", mcr,
 [[3, [[0, 1, 4], [2, 1, 3]]], [3, [[0, 1, 1], [1, 2, 10], [2, 0, 4]]], [3, [[1, 0, 2]]],
  [4, [[0, 1, 3], [3, 1, 1], [2, 3, 4], [0, 2, 2]]], [4, [[0, 2, 1], [2, 1, 1], [1, 3, 1], [2, 3, 3]]], [2, [[0, 1, 1000]]]] +
 [mcr_gen(ri(3, 20), ri(1, 40), ri(1, 1000)) for _ in range(5)] +
 [mcr_gen(1000, 2000, 1000), mcr_gen(800, 800, 10)])

# ---------------- 3710 Maximum Partition Factor ----------------
def mpf(points):
    n = len(points)
    if n == 2: return 0
    pr = sorted((abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]), i, j)
                for i in range(n) for j in range(i + 1, n))
    par = list(range(n)); par_x = [0] * n     # parity DSU
    def find(x):
        p = 0
        while par[x] != x: p ^= par_x[x]; x = par[x]
        return x, p
    for d, i, j in pr:
        (a, pa), (b, pb) = find(i), find(j)
        if a == b:
            if pa == pb: return d
        else: par[a] = b; par_x[a] = pa ^ pb ^ 1
    return 0
def mpf_b(points):
    n = len(points); best = 0
    dist = lambda p, q: abs(p[0] - q[0]) + abs(p[1] - q[1])
    for mask in range(1, (1 << n) - 1):
        ds = [dist(points[i], points[j]) for i in range(n) for j in range(i + 1, n) if (mask >> i & 1) == (mask >> j & 1)]
        best = max(best, min(ds) if ds else 0)
    return best
def mpf_gen(n, lim):
    return [[[ri(-lim, lim), ri(-lim, lim)] for _ in range(n)]]
check(mpf, mpf_b, lambda: mpf_gen(ri(2, 8), R.choice([2, 5, 100])), 400)
P(3710, "maxPartitionFactor", [["points", "number[][]"]], "number",
"""You are given `n` points on a plane, `points[i] = [x, y]`. Split them into exactly two groups, each with at least one point. The partition factor of a split is the smallest Manhattan distance `|x1 - x2| + |y1 - y2|` between two points that are in the same group. If neither group contains two points, the factor is `0`.

Return the largest partition factor over all splits.

Constraints: 2 ≤ points.length ≤ 250, -10⁸ ≤ x, y ≤ 10⁸. Points may coincide.""", mpf,
 [[[[0, 0], [1, 0], [5, 0], [6, 0]]], [[[0, 0], [3, 3], [-2, 1]]], [[[4, 4], [-7, 2]]],
  [[[0, 0], [0, 2], [2, 0], [2, 2]]], [[[0, 0], [0, 1], [10, 0]]], [[[1, 1], [1, 1], [1, 1]]]] +
 [mpf_gen(ri(3, 30), R.choice([3, 50, 10**8])) for _ in range(5)] +
 [mpf_gen(250, 10**8), mpf_gen(200, 20)])

# ---------------- 3812 Minimum Edge Toggles on a Tree ----------------
def mf(n, edges, start, target):
    adj = [[] for _ in range(n)]
    for i, (u, v) in enumerate(edges): adj[u].append((v, i)); adj[v].append((u, i))
    odd = [int(a != b) for a, b in zip(start, target)]
    if sum(odd) % 2: return [-1]
    order = [0]; par = [(-1, -1)] * n; seen = [False] * n; seen[0] = True
    for u in order:
        for v, i in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = (u, i); order.append(v)
    res = []
    for u in reversed(order[1:]):
        if odd[u]:
            p, i = par[u]; res.append(i); odd[p] ^= 1
    return sorted(res)
def mf_b(n, edges, start, target):
    goal = [int(a != b) for a, b in zip(start, target)]
    best = None
    for mask in range(1 << len(edges)):
        t = [0] * n; used = []
        for i, (u, v) in enumerate(edges):
            if mask >> i & 1: t[u] ^= 1; t[v] ^= 1; used.append(i)
        if t == goal and (best is None or len(used) < len(best)): best = used
    return best if best is not None else [-1]
def mf_gen(n):
    perm = list(range(n)); R.shuffle(perm)
    es = [[perm[ri(0, i - 1)], perm[i]] for i in range(1, n)]
    for e in es:
        if R.random() < .5: e.reverse()
    R.shuffle(es)
    s = word(n, "01"); t = word(n, "01")
    return [n, es, s, t]
check(mf, mf_b, lambda: mf_gen(ri(2, 9)), 400)
P(3812, "minimumFlips", [["n", "number"], ["edges", "number[][]"], ["start", "string"], ["target", "string"]], "number[]",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`, with `edges[i] = [u, v]`. Node `j` holds the bit `start[j]`. One operation picks an edge `i` and flips the bits of both of its endpoints.

Find a shortest sequence of operations that turns `start` into `target`, and return the indices of the edges it uses in increasing order (in a shortest sequence each edge is used at most once, and the set of edges is unique). If it cannot be done, return `[-1]`.

Constraints: 2 ≤ n ≤ 1500, edges.length = n - 1, the edges form a tree, start.length = target.length = n, start and target consist of '0' and '1'.""", mf,
 [[4, [[0, 1], [1, 2], [1, 3]], "0000", "0011"], [3, [[0, 1], [0, 2]], "111", "111"], [3, [[1, 0], [1, 2]], "000", "100"],
  [3, [[0, 1], [1, 2]], "010", "100"], [7, [[0, 1], [1, 2], [2, 3], [3, 4], [3, 5], [1, 6]], "0011000", "0010001"],
  [2, [[0, 1]], "00", "01"], [2, [[0, 1]], "01", "10"]] +
 [mf_gen(ri(3, 30)) for _ in range(5)] + [mf_gen(1500)])

# ---------------- 3887 Edges Added With Even Cycles ----------------
def ea(n, edges):
    par = list(range(n)); px = [0] * n
    def find(x):
        p = 0
        while par[x] != x: p ^= px[x]; x = par[x]
        return x, p
    cnt = 0
    for u, v, w in edges:
        (a, pa), (b, pb) = find(u), find(v)
        if a != b: par[a] = b; px[a] = pa ^ pb ^ w; cnt += 1
        elif pa ^ pb == w: cnt += 1
    return cnt
def ea_b(n, edges):
    kept = []
    def ok(es):   # every cycle even <=> consistent potentials
        adj = [[] for _ in range(n)]
        for u, v, w in es: adj[u].append((v, w)); adj[v].append((u, w))
        lab = [-1] * n
        for s in range(n):
            if lab[s] >= 0: continue
            lab[s] = 0; q = deque([s])
            while q:
                u = q.popleft()
                for v, w in adj[u]:
                    if lab[v] < 0: lab[v] = lab[u] ^ w; q.append(v)
                    elif lab[v] != lab[u] ^ w: return False
        return True
    for e in edges:
        if ok(kept + [e]): kept.append(e)
    return len(kept)
def ea_gen(n, m):
    es = [[a, b] if a < b else [b, a] for a, b in rgraph(n, m)]
    return [n, [[a, b, ri(0, 1)] for a, b in es]]
check(ea, ea_b, lambda: ea_gen(ri(3, 7), ri(1, 15)), 400)
P(3887, "numberOfEdgesAdded", [["n", "number"], ["edges", "number[][]"]], "number",
"""There are `n` nodes numbered `0` to `n - 1` and no edges at first. Go through `edges` in order; each `edges[i] = [u, v, w]` is an undirected edge whose weight `w` is `0` or `1`. Add the edge only if, after adding it, every cycle in the graph has an even total weight; otherwise skip it.

Return how many edges are added.

Constraints: 3 ≤ n ≤ 1000, 1 ≤ edges.length ≤ 2000, 0 ≤ u < v < n, w is 0 or 1, no pair of nodes appears twice.""", ea,
 [[4, [[0, 1, 1], [2, 3, 0], [1, 2, 1], [0, 3, 1], [0, 2, 0]]], [3, [[0, 1, 0], [1, 2, 0], [0, 2, 0]]], [4, [[0, 1, 1], [1, 2, 0], [0, 2, 0], [2, 3, 1]]],
  [3, [[0, 1, 1], [1, 2, 1], [0, 2, 1]]], [3, [[0, 1, 1], [1, 2, 1], [0, 2, 0]]], [5, [[0, 4, 1]]]] +
 [ea_gen(ri(3, 20), ri(1, 40)) for _ in range(5)] + [ea_gen(1000, 2000), ea_gen(60, 1000)])

dump(__file__)

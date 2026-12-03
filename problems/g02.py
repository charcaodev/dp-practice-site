from pk import *

def rgraph(n, m, base=0):
    """random simple undirected graph, n nodes, up to m edges, labels base..base+n-1"""
    s = set()
    mx = n * (n - 1) // 2
    m = min(m, mx)
    while len(s) < m:
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v: s.add((min(u, v), max(u, v)))
    out = [[u + base, v + base] if R.random() < .5 else [v + base, u + base] for u, v in s]
    R.shuffle(out)
    return out

def rtree_edges(n, base=0):
    p = list(range(n)); R.shuffle(p)
    return [[p[ri(0, i - 1)] + base, p[i] + base] for i in range(1, n)]

def bip_graph(n, m, base=1):
    side = [ri(0, 1) for _ in range(n)]
    s = set(); tries = 0
    while len(s) < m and tries < 50 * m:
        tries += 1
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and side[u] != side[v]: s.add((min(u, v), max(u, v)))
    return [[u + base, v + base] for u, v in s]

# ---------------- 886 Possible Bipartition ----------------
def bipart(n, dislikes):
    g = [[] for _ in range(n + 1)]
    for a, b in dislikes: g[a].append(b); g[b].append(a)
    col = [-1] * (n + 1)
    for s in range(1, n + 1):
        if col[s] != -1: continue
        col[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in g[u]:
                if col[v] == -1: col[v] = col[u] ^ 1; q.append(v)
                elif col[v] == col[u]: return False
    return True
def bipart_b(n, dislikes):
    for m in range(1 << n):
        if all((m >> (a - 1) & 1) != (m >> (b - 1) & 1) for a, b in dislikes): return True
    return False
check(bipart, bipart_b, lambda: (lambda n: [n, rgraph(n, ri(0, n * 2), 1)])(ri(1, 8)), 300)
check(bipart, bipart_b, lambda: (lambda n: [n, bip_graph(n, ri(0, 10))])(ri(2, 8)), 100)
P(886, "possibleBipartition", [["n", "number"], ["dislikes", "number[][]"]], "boolean",
"""There are `n` people labeled `1` to `n`. Each pair `[a, b]` in `dislikes` means person `a` and person `b` dislike each other (the relation is symmetric).

Return `true` if the people can be split into two groups (either group may be empty) so that no two people who dislike each other are in the same group, and `false` otherwise.

Constraints: 1 ≤ n ≤ 500, 0 ≤ dislikes.length ≤ 1000, dislikes[i] = [a, b] with 1 ≤ a, b ≤ n and a ≠ b, all pairs distinct.""", bipart,
 [[5, [[1, 2], [2, 3], [4, 5], [3, 4]]], [5, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]]], [5, [[1, 3], [2, 4]]],
  [1, []], [2, [[1, 2]]], [6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]]]] +
 [[n, rgraph(n, ri(n // 2, n), 1)] for n in (10, 30, 50)] +
 [[n, bip_graph(n, ri(n, 3 * n))] for n in (20, 60)] +
 [[500, bip_graph(500, 900)], [500, [[i, i + 1] for i in range(1, 500)] + [[1, 499]]]])

# ---------------- 1042 Flower Planting With No Adjacent ----------------
def garden(n, paths):
    g = [[] for _ in range(n + 1)]
    for a, b in paths: g[a].append(b); g[b].append(a)
    c = [0] * (n + 1)
    for u in range(1, n + 1):
        used = {c[v] for v in g[u]}
        c[u] = min(k for k in range(1, 5) if k not in used)
    return c[1:]
def garden_b(n, paths):
    for t in product(range(1, 5), repeat=n):
        if all(t[a - 1] != t[b - 1] for a, b in paths): return list(t)
def deg3(n, m, base=1):
    deg = [0] * n; s = set(); tries = 0
    while len(s) < m and tries < 30 * m + 30:
        tries += 1
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and deg[u] < 3 and deg[v] < 3 and (min(u, v), max(u, v)) not in s:
            s.add((min(u, v), max(u, v))); deg[u] += 1; deg[v] += 1
    out = [[u + base, v + base] for u, v in s]; R.shuffle(out); return out
check(garden, garden_b, lambda: (lambda n: [n, deg3(n, ri(0, 2 * n))])(ri(1, 7)), 200)
P(1042, "gardenNoAdj", [["n", "number"], ["paths", "number[][]"]], "number[]",
"""There are `n` gardens labeled `1` to `n`. Each `paths[i] = [x, y]` is a two-way path between gardens `x` and `y`. Every garden touches at most 3 paths.

Plant one of 4 flower types (numbered `1` to `4`) in every garden so that any two gardens joined by a path get different types. Such a planting always exists.

Return the planting as an array `answer` where `answer[i]` is the type in garden `i + 1`. Many plantings may be valid; return the lexicographically smallest one.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ paths.length ≤ 1500, paths[i] = [x, y] with 1 ≤ x, y ≤ n and x ≠ y, no repeated paths, every garden has at most 3 paths.""", garden,
 [[5, [[2, 3], [1, 3], [1, 2], [3, 4]]], [3, [[2, 3]]], [6, [[1, 4], [4, 5], [5, 1], [1, 6], [2, 6]]],
  [1, []], [5, []], [6, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 1]]]] +
 [[n, deg3(n, ri(n, 3 * n // 2))] for n in (10, 40, 100)] + [[1000, deg3(1000, 1400)]])

# ---------------- 2493 Divide Nodes Into the Maximum Number of Groups ----------------
def magnif(n, edges):
    g = [[] for _ in range(n + 1)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    comp = [0] * (n + 1); cid = 0
    for s in range(1, n + 1):
        if comp[s]: continue
        cid += 1; comp[s] = cid; st = [s]
        while st:
            u = st.pop()
            for v in g[u]:
                if not comp[v]: comp[v] = cid; st.append(v)
    best = [0] * (cid + 1)
    for s in range(1, n + 1):
        d = [-1] * (n + 1); d[s] = 0; q = deque([s]); far = 0
        while q:
            u = q.popleft(); far = max(far, d[u])
            for v in g[u]:
                if d[v] == -1: d[v] = d[u] + 1; q.append(v)
                elif d[v] == d[u]: return -1
        best[comp[s]] = max(best[comp[s]], far + 1)
    return sum(best)
def magnif_b(n, edges):
    res = -1
    for t in product(range(1, n + 1), repeat=n):
        m = max(t)
        if set(t) != set(range(1, m + 1)) or m <= res: continue
        if all(abs(t[a - 1] - t[b - 1]) == 1 for a, b in edges): res = m
    return res
check(magnif, magnif_b, lambda: (lambda n: [n, rgraph(n, ri(0, n + 1), 1)])(ri(1, 6)), 150)
P(2493, "magnificentSets", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes labeled `1` to `n`; `edges[i] = [a, b]` joins `a` and `b`. The graph may be disconnected.

Split all nodes into `m` groups numbered `1` to `m` (each node in exactly one group, every group non-empty) so that for every edge `[a, b]`, if `a` is in group `x` and `b` is in group `y`, then `|x - y| = 1`.

Return the largest possible `m`, or `-1` if no such split exists.

Constraints: 1 ≤ n ≤ 300, 0 ≤ edges.length ≤ 2000, edges[i] = [a, b] with 1 ≤ a, b ≤ n and a ≠ b, no repeated edges.""", magnif,
 [[5, [[1, 2], [2, 3], [3, 4], [2, 5]]], [5, [[1, 2], [2, 3], [3, 4], [4, 5], [5, 1]]], [5, [[1, 3], [4, 5]]],
  [1, []], [5, []], [4, [[1, 2], [2, 3], [3, 4], [4, 1]]]] +
 [[n, bip_graph(n, ri(n // 2, 2 * n))] for n in (10, 30, 80)] +
 [[n, rgraph(n, n, 1)] for n in (20,)] +
 [[300, [[i, i + 1] for i in range(1, 300)]], [300, bip_graph(300, 600)]])

# ---------------- 1059 All Paths from Source Lead to Destination ----------------
def leads(n, edges, source, destination):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b)
    st = [0] * n  # 0 new, 1 on stack, 2 done-ok
    stack = [(source, 0)]
    st[source] = 1
    while stack:
        u, i = stack.pop()
        if i == 0 and not g[u] and u != destination: return False
        if i < len(g[u]):
            stack.append((u, i + 1)); v = g[u][i]
            if st[v] == 1: return False
            if st[v] == 0: st[v] = 1; stack.append((v, 0))
        else: st[u] = 2
    return True
def leads_b(n, edges, source, destination):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b)
    seen = {source}; q = [source]
    while q:
        u = q.pop()
        for v in g[u]:
            if v not in seen: seen.add(v); q.append(v)
    if any(not g[u] and u != destination for u in seen): return False
    # all walks of length n from source: a cycle reachable iff some walk of length n exists
    cur = {source}
    for _ in range(n):
        cur = {v for u in cur for v in g[u]}
    return not cur
def rdg(n, m, cyc):
    out = []
    for _ in range(m):
        u, v = ri(0, n - 1), ri(0, n - 1)
        if not cyc and u >= v:
            if u == v: continue
            u, v = v, u
        out.append([u, v])
    return out
check(leads, leads_b, lambda: (lambda n: [n, rdg(n, ri(0, 2 * n), R.random() < .4), ri(0, n - 1), ri(0, n - 1)])(ri(1, 6)), 400)
def leads_case(n, m, cyc):
    p = list(range(n)); R.shuffle(p)
    e = [[p[u], p[v]] for u, v in rdg(n, m, cyc)]
    return [n, e, p[0], p[n - 1]]
def leads_true(n):
    p = list(range(n)); R.shuffle(p)
    e = [[p[i], p[ri(i + 1, n - 1)]] for i in range(n - 1)] + [[p[i], p[ri(i + 1, n - 1)]] for i in range(n - 1)]
    return [n, e, p[0], p[n - 1]]
P(1059, "leadsToDestination", [["n", "number"], ["edges", "number[][]"], ["source", "number"], ["destination", "number"]], "boolean",
"""A directed graph has `n` nodes labeled `0` to `n - 1`; `edges[i] = [a, b]` is an edge from `a` to `b`. Edges may repeat and self-loops may occur.

Return `true` if every path starting at `source` eventually ends at `destination`, that is: at least one path from `source` reaches `destination`, every node reachable from `source` that has no outgoing edges is `destination`, and no path from `source` can go on forever (no cycle is reachable). Otherwise return `false`.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 2000, 0 ≤ a, b, source, destination ≤ n - 1.""", leads,
 [[4, [[2, 0], [2, 1], [0, 3], [1, 3]], 2, 3], [3, [[0, 1], [1, 2]], 0, 1], [4, [[1, 0], [1, 2], [2, 3], [3, 2], [2, 0]], 1, 0],
  [1, [], 0, 0], [1, [[0, 0]], 0, 0], [2, [[0, 1], [1, 1]], 0, 1], [3, [[0, 1], [1, 2], [2, 0]], 1, 1]] +
 [leads_true(n) for n in (10, 50)] + [leads_case(n, n, False) for n in (10, 40)] + [leads_case(20, 30, True)] +
 [leads_true(700), (lambda c: [c[0], c[1] + [[c[3], c[2]]], c[2], c[3]])(leads_true(700))])

# ---------------- 2204 Distance to a Cycle in Undirected Graph ----------------
def dcycle(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    deg = [len(x) for x in g]
    q = deque(i for i in range(n) if deg[i] == 1); rem = [False] * n
    while q:
        u = q.popleft(); rem[u] = True
        for v in g[u]:
            deg[v] -= 1
            if deg[v] == 1: q.append(v)
    d = [-1] * n; q = deque()
    for i in range(n):
        if not rem[i]: d[i] = 0; q.append(i)
    while q:
        u = q.popleft()
        for v in g[u]:
            if d[v] == -1: d[v] = d[u] + 1; q.append(v)
    return d
def dcycle_b(n, edges):
    def conn(skip):
        g = [[] for _ in range(n)]
        for j, (a, b) in enumerate(edges):
            if j != skip: g[a].append(b); g[b].append(a)
        seen = {0}; st = [0]
        while st:
            u = st.pop()
            for v in g[u]:
                if v not in seen: seen.add(v); st.append(v)
        return len(seen) == n
    cyc = set()
    for j, (a, b) in enumerate(edges):
        if conn(j): cyc |= {a, b}
    res = []
    for s in range(n):
        if s in cyc: res.append(0); continue
        dist = {s: 0}; q = deque([s])
        g = [[] for _ in range(n)]
        for a, b in edges: g[a].append(b); g[b].append(a)
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in dist: dist[v] = dist[u] + 1; q.append(v)
        res.append(min(dist[c] for c in cyc))
    return res
def unicyc(n):
    e = rtree_edges(n); have = {(min(a, b), max(a, b)) for a, b in e}
    while True:
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and (min(u, v), max(u, v)) not in have: break
    e.append([u, v]); R.shuffle(e); return e
check(dcycle, dcycle_b, lambda: (lambda n: [n, unicyc(n)])(ri(3, 9)), 200)
def path_cycle(n):
    # long tail attached to a triangle
    return [[0, 1], [1, 2], [2, 0]] + [[i, i + 1] for i in range(2, n - 1)]
P(2204, "distanceToCycle", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""A connected undirected graph has `n` nodes labeled `0` to `n - 1` and exactly `n` edges, so it contains exactly one cycle. `edges[i] = [a, b]` joins `a` and `b`; there are no self-loops or repeated edges.

The distance between two nodes is the fewest edges on a path between them. Return an array `answer` of length `n` where `answer[i]` is the smallest distance from node `i` to any node on the cycle.

Constraints: 3 ≤ n ≤ 1100, edges.length = n, 0 ≤ a, b ≤ n - 1, a ≠ b.""", dcycle,
 [[6, [[0, 3], [3, 4], [4, 0], [1, 3], [2, 1], [5, 4]]], [3, [[0, 1], [1, 2], [2, 0]]], [6, [[0, 1], [1, 2], [2, 0], [2, 3], [3, 4], [4, 5]]],
  [5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]]]] +
 [[n, unicyc(n)] for n in (8, 15, 40, 100)] + [[1000, path_cycle(1000)], [1100, unicyc(1100)]])

# ---------------- 2359 Find Closest Node to Given Two Nodes ----------------
def closest(edges, node1, node2):
    n = len(edges)
    def dist(s):
        d = [-1] * n; k = 0
        while s != -1 and d[s] == -1: d[s] = k; k += 1; s = edges[s]
        return d
    a, b = dist(node1), dist(node2)
    best, ans = None, -1
    for i in range(n):
        if a[i] >= 0 and b[i] >= 0:
            m = max(a[i], b[i])
            if best is None or m < best: best, ans = m, i
    return ans
def closest_b(edges, node1, node2):
    n = len(edges)
    INF = float("inf")
    d = [[INF] * n for _ in range(n)]
    for i in range(n):
        d[i][i] = 0
        if edges[i] != -1 and edges[i] != i: d[i][edges[i]] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]: d[i][j] = d[i][k] + d[k][j]
    c = [(max(d[node1][i], d[node2][i]), i) for i in range(n) if d[node1][i] < INF and d[node2][i] < INF]
    return min(c)[1] if c else -1
def fgraph(n, pnone=.1):
    return [-1 if R.random() < pnone else (lambda v: v if v != i else (i + 1) % n if n > 1 else -1)(ri(0, n - 1)) for i in range(n)]
check(closest, closest_b, lambda: (lambda n: [fgraph(n, .2), ri(0, n - 1), ri(0, n - 1)])(ri(1, 8)), 300)
def longchain(n):
    p = list(range(n)); R.shuffle(p); e = [-1] * n
    for i in range(n - 1): e[p[i]] = p[i + 1]
    return e, p
_e, _p = longchain(2500)
P(2359, "closestMeetingNode", [["edges", "number[]"], ["node1", "number"], ["node2", "number"]], "number",
"""A directed graph has `n` nodes labeled `0` to `n - 1`, and each node has at most one outgoing edge: `edges[i]` is the node that `i` points to, or `-1` if `i` has none. The graph may contain cycles. Self-loops do not occur.

For a node `x` reachable from both `node1` and `node2`, let its cost be the larger of the two distances (fewest edges) `node1 → x` and `node2 → x`. Return the reachable node with the smallest cost; if several tie, return the smallest index. Return `-1` if no node is reachable from both.

Constraints: 2 ≤ n ≤ 2500, -1 ≤ edges[i] ≤ n - 1, edges[i] ≠ i, 0 ≤ node1, node2 ≤ n - 1.""", closest,
 [[[2, 3, 3, -1], 0, 1], [[-1, 2, 0], 1, 0], [[1, 0, 3, -1], 0, 2], [[1, -1], 1, 1], [[1, 2, 0], 0, 2], [[1, 2, 3, 0], 0, 2]] +
 [(lambda e: [e, ri(0, len(e) - 1), ri(0, len(e) - 1)])(fgraph(n, .05)) for n in (10, 50, 300, 600)] +
 [[_e, _p[0], _p[1]], [fgraph(2500, .0), 0, 1]])

# ---------------- 2360 Longest Cycle in a Graph ----------------
def lcycle(edges):
    n = len(edges); when = [0] * n; t = 1; best = -1
    for s in range(n):
        if when[s]: continue
        start = t; u = s
        while u != -1 and not when[u]: when[u] = t; t += 1; u = edges[u]
        if u != -1 and when[u] >= start: best = max(best, t - when[u])
    return best
def lcycle_b(edges):
    n = len(edges); best = -1
    for s in range(n):
        u = edges[s]; k = 1
        while u != -1 and u != s and k <= n: u = edges[u]; k += 1
        if u == s: best = max(best, k)
    return best
check(lcycle, lcycle_b, lambda: [fgraph(ri(2, 9), .2)], 400)
def bigcyc(n, L):
    p = list(range(n)); R.shuffle(p); e = [-1] * n
    for i in range(L): e[p[i]] = p[(i + 1) % L]
    for i in range(L, n): e[p[i]] = p[ri(0, i - 1)]
    return e
P(2360, "longestCycle", [["edges", "number[]"]], "number",
"""A directed graph has `n` nodes labeled `0` to `n - 1`, and each node has at most one outgoing edge: `edges[i]` is the node that `i` points to, or `-1` if `i` has none. Self-loops do not occur.

Return the length (number of nodes) of the longest cycle in the graph, or `-1` if there is no cycle.

Constraints: 2 ≤ n ≤ 3000, -1 ≤ edges[i] ≤ n - 1, edges[i] ≠ i.""", lcycle,
 [[[1, 2, 0, 0, 3, 4]], [[-1, 0, 1, 2]], [[1, 0, 3, 4, 2]], [[-1, -1]], [[1, 0]], [[1, 2, 0, 4, 5, 6, 3]]] +
 [[fgraph(n, .05)] for n in (10, 50, 500)] + [[bigcyc(3000, 2000)], [longchain(3000)[0]]])

# ---------------- 2608 Shortest Cycle in a Graph ----------------
def shortcyc(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    best = float("inf")
    for s in range(n):
        d = [-1] * n; par = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            if 2 * d[u] + 1 >= best: break
            for v in g[u]:
                if d[v] == -1: d[v] = d[u] + 1; par[v] = u; q.append(v)
                elif par[u] != v: best = min(best, d[u] + d[v] + 1)
    return -1 if best == float("inf") else best
def shortcyc_b(n, edges):
    best = float("inf")
    for j, (a, b) in enumerate(edges):
        g = [[] for _ in range(n)]
        for k, (x, y) in enumerate(edges):
            if k != j: g[x].append(y); g[y].append(x)
        d = {a: 0}; q = deque([a])
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in d: d[v] = d[u] + 1; q.append(v)
        if b in d: best = min(best, d[b] + 1)
    return -1 if best == float("inf") else best
check(shortcyc, shortcyc_b, lambda: (lambda n: [n, rgraph(n, ri(0, n + 3))])(ri(2, 9)), 400)
def ring_tree(n, L):
    e = [[i, (i + 1) % L] for i in range(L)] + [[ri(0, i - 1), i] for i in range(L, n)]
    return e
P(2608, "findShortestCycle", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes labeled `0` to `n - 1`; `edges[i] = [a, b]` joins `a` and `b`. There are no self-loops and no repeated edges.

A cycle is a path that starts and ends at the same node and uses each edge at most once (and has at least 3 edges). Return the number of edges in the shortest cycle, or `-1` if the graph has no cycle.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ edges.length ≤ 1000, 0 ≤ a, b ≤ n - 1, a ≠ b.""", shortcyc,
 [[6, [[0, 1], [1, 2], [2, 3], [3, 0], [3, 4], [4, 5], [5, 3]]], [5, [[0, 1], [1, 2], [3, 4]]], [6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [0, 3]]],
  [2, [[0, 1]]], [5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]]], [4, [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2], [1, 3]]]] +
 [[n, rgraph(n, ri(n - 1, n + 2))] for n in (10, 30, 100)] + [[n, rtree_edges(n)] for n in (50,)] +
 [[1000, ring_tree(1000, 1000)], [1000, ring_tree(1000, 600)]])

# ---------------- 277 Find the Celebrity ----------------
def celeb(graph):
    n = len(graph); c = 0
    for i in range(1, n):
        if graph[c][i]: c = i
    for i in range(n):
        if i != c and (graph[c][i] or not graph[i][c]): return -1
    return c
def celeb_b(graph):
    n = len(graph)
    for c in range(n):
        if all(graph[i][c] for i in range(n)) and all(not graph[c][i] for i in range(n) if i != c): return c
    return -1
def cgraph(n, has, p=.5):
    g = [[1 if i == j else int(R.random() < p) for j in range(n)] for i in range(n)]
    if has:
        c = ri(0, n - 1)
        for i in range(n):
            g[i][c] = 1
            if i != c: g[c][i] = 0
        if R.random() < .3 and n > 1:  # near-miss: break one condition
            i = R.choice([x for x in range(n) if x != c])
            if R.random() < .5: g[i][c] = 0
            else: g[c][i] = 1
    return g
check(celeb, celeb_b, lambda: [cgraph(ri(2, 7), R.random() < .6)], 400)
P(277, "findCelebrity", [["graph", "number[][]"]], "number",
"""There are `n` people labeled `0` to `n - 1`. `graph[i][j] = 1` means person `i` knows person `j`, and `0` means they do not; everyone knows themselves (`graph[i][i] = 1`). In the original problem this matrix is hidden behind a `knows(a, b)` call; here you receive it directly.

A celebrity is someone whom all other `n - 1` people know, but who knows none of them. Return the celebrity's label, or `-1` if there is none (there is at most one).

Constraints: 2 ≤ n ≤ 70, graph[i][j] is 0 or 1, graph[i][i] = 1.""", celeb,
 [[[[1, 0, 1, 0], [0, 1, 1, 1], [0, 0, 1, 0], [1, 0, 1, 1]]], [[[1, 1, 0], [0, 1, 1], [1, 0, 1]]], [[[1, 0], [1, 1]]],
  [[[1, 1], [1, 1]]], [[[1, 0], [0, 1]]], [cgraph(5, True, .3)]] +
 [[cgraph(n, R.random() < .6)] for n in (8, 20, 50)] + [[cgraph(70, True, .5)], [cgraph(70, False, .5)]])

# ---------------- 997 Find the Town Judge ----------------
def judge(n, trust):
    sc = [0] * (n + 1)
    for a, b in trust: sc[a] -= 1; sc[b] += 1
    for i in range(1, n + 1):
        if sc[i] == n - 1: return i
    return -1
def judge_b(n, trust):
    s = {tuple(t) for t in trust}
    for j in range(1, n + 1):
        if all((j, i) not in s for i in range(1, n + 1)) and all((i, j) in s for i in range(1, n + 1) if i != j): return j
    return -1
def tcase(n, has, p=.3):
    s = set()
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if a != b and R.random() < p: s.add((a, b))
    if has:
        j = ri(1, n)
        s = {(a, b) for a, b in s if a != j} | {(i, j) for i in range(1, n + 1) if i != j}
        if R.random() < .3 and n > 1: s.discard(next(iter(sorted(s))))
    out = [list(t) for t in s]; R.shuffle(out); return out
check(judge, judge_b, lambda: (lambda n: [n, tcase(n, R.random() < .6)])(ri(1, 6)), 400)
P(997, "findJudge", [["n", "number"], ["trust", "number[][]"]], "number",
"""A town has `n` people labeled `1` to `n`. Each `trust[i] = [a, b]` means person `a` trusts person `b`.

The town judge, if one exists, trusts nobody, and is trusted by every other person. Return the judge's label, or `-1` if no one fits.

Constraints: 1 ≤ n ≤ 600, 0 ≤ trust.length ≤ 1500, trust[i] = [a, b] with 1 ≤ a, b ≤ n and a ≠ b, all pairs distinct.""", judge,
 [[4, [[1, 2], [3, 2], [4, 2], [3, 1]]], [3, [[1, 2], [2, 3]]], [2, []], [1, []], [2, [[1, 2]]], [4, [[1, 3], [2, 3], [4, 3], [1, 2]]]] +
 [[n, tcase(n, R.random() < .6)] for n in (5, 10, 40)] + [[600, tcase(600, True, .001)], [600, tcase(600, False, .002)]])

# ---------------- 1557 Minimum Number of Vertices to Reach All Nodes ----------------
def minverts(n, edges):
    indeg = [0] * n
    for a, b in edges: indeg[b] += 1
    return [i for i in range(n) if indeg[i] == 0]
def minverts_b(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b)
    reach = []
    for s in range(n):
        seen = {s}; st = [s]
        while st:
            u = st.pop()
            for v in g[u]:
                if v not in seen: seen.add(v); st.append(v)
        reach.append(seen)
    for k in range(n + 1):
        for c in combinations(range(n), k):
            if len(set().union(*[reach[i] for i in c])) == n: return list(c)
def rdag(n, m):
    p = list(range(n)); R.shuffle(p); s = set()
    tries = 0
    while len(s) < m and tries < 20 * m:
        tries += 1
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u < v: s.add((p[u], p[v]))
    out = [list(t) for t in s]; R.shuffle(out); return out
check(minverts, minverts_b, lambda: (lambda n: [n, rdag(n, ri(1, 2 * n))])(ri(2, 7)), 200)
P(1557, "findSmallestSetOfVertices", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""A directed acyclic graph has `n` nodes labeled `0` to `n - 1`; `edges[i] = [a, b]` is an edge from `a` to `b`.

Find the smallest set of nodes from which every node in the graph is reachable (a node reaches itself). This set is unique. Return its nodes in any order.

Constraints: 2 ≤ n ≤ 1500, 1 ≤ edges.length ≤ 1500, 0 ≤ a, b ≤ n - 1, all pairs distinct.""", minverts,
 [[6, [[1, 0], [1, 2], [4, 2], [4, 3], [3, 5]]], [4, [[0, 1], [1, 2], [2, 3]]], [5, [[3, 0], [3, 1], [2, 4]]],
  [2, [[1, 0]]], [4, [[0, 1]]], [5, [[0, 1], [0, 2], [0, 3], [0, 4]]]] +
 [[n, rdag(n, ri(n // 2, 2 * n))] for n in (10, 50, 300)] + [[1500, rdag(1500, 1200)]], cmp="sorted")

# ---------------- 1615 Maximal Network Rank ----------------
def netrank(n, roads):
    deg = [0] * n; adj = set()
    for a, b in roads: deg[a] += 1; deg[b] += 1; adj.add((a, b)); adj.add((b, a))
    return max(deg[i] + deg[j] - ((i, j) in adj) for i in range(n) for j in range(i + 1, n))
def netrank_b(n, roads):
    return max(sum(1 for a, b in roads if a in (i, j) or b in (i, j)) for i in range(n) for j in range(i + 1, n))
check(netrank, netrank_b, lambda: (lambda n: [n, rgraph(n, ri(0, n * 2))])(ri(2, 8)), 300)
P(1615, "maximalNetworkRank", [["n", "number"], ["roads", "number[][]"]], "number",
"""There are `n` cities labeled `0` to `n - 1`, and `roads[i] = [a, b]` is a two-way road between `a` and `b` (at most one road per pair).

The network rank of two different cities is the number of distinct roads touching at least one of them; a road between the two counts once. Return the largest network rank over all pairs of different cities.

Constraints: 2 ≤ n ≤ 100, 0 ≤ roads.length ≤ n·(n - 1)/2, 0 ≤ a, b ≤ n - 1, a ≠ b.""", netrank,
 [[5, [[0, 1], [0, 2], [0, 3], [1, 4], [2, 4]]], [4, [[0, 1], [1, 2], [2, 3], [3, 0]]], [3, []],
  [2, [[0, 1]]], [4, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]], [5, [[0, 1], [2, 3]]]] +
 [[n, rgraph(n, ri(0, 2 * n))] for n in (10, 30, 60)] + [[100, rgraph(100, 1500)], [100, rgraph(100, 300)]])

# ---------------- 1761 Minimum Degree of a Connected Trio ----------------
def trio(n, edges):
    adj = [set() for _ in range(n + 1)]
    for a, b in edges: adj[a].add(b); adj[b].add(a)
    deg = [len(s) for s in adj]; best = float("inf")
    for a, b in edges:
        for c in adj[a] & adj[b]:
            best = min(best, deg[a] + deg[b] + deg[c] - 6)
    return -1 if best == float("inf") else best
def trio_b(n, edges):
    s = {(min(a, b), max(a, b)) for a, b in edges}
    best = -1
    for a, b, c in combinations(range(1, n + 1), 3):
        if (a, b) in s and (a, c) in s and (b, c) in s:
            d = sum(1 for x, y in s if (x in (a, b, c)) != (y in (a, b, c)))
            best = d if best == -1 else min(best, d)
    return best
check(trio, trio_b, lambda: (lambda n: [n, rgraph(n, ri(0, n * 2), 1)])(ri(2, 8)), 300)
P(1761, "minTrioDegree", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes labeled `1` to `n`; `edges[i] = [a, b]` joins `a` and `b`, with no repeated edges.

A connected trio is a set of three nodes where every two are joined by an edge. Its degree is the number of edges with exactly one endpoint in the trio. Return the smallest degree of any connected trio, or `-1` if there is none.

Constraints: 2 ≤ n ≤ 400, 1 ≤ edges.length ≤ 1500, 1 ≤ a, b ≤ n, a ≠ b.""", trio,
 [[6, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 3], [5, 6]]], [4, [[1, 2], [2, 3], [3, 4], [4, 1]]], [4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]],
  [2, [[1, 2]]], [3, [[1, 2], [2, 3], [1, 3]]], [5, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 3]]]] +
 [[n, rgraph(n, ri(n, 3 * n), 1)] for n in (10, 30, 80)] + [[400, rgraph(400, 1500, 1)], [400, rgraph(400, 600, 1)]])

dump(__file__)

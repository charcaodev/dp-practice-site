from pk import *

INF = float("inf")

def dijk(n, adj, src):
    d = [INF] * n; d[src] = 0; pq = [(0, src)]
    while pq:
        du, u = heapq.heappop(pq)
        if du > d[u]: continue
        for v, w in adj[u]:
            if du + w < d[v]: d[v] = du + w; heapq.heappush(pq, (d[v], v))
    return d

def floyd(n, edges, directed):
    d = [[INF] * n for _ in range(n)]
    for i in range(n): d[i][i] = 0
    for e in edges:
        u, v, w = e[0], e[1], e[2]
        d[u][v] = min(d[u][v], w)
        if not directed: d[v][u] = min(d[v][u], w)
    for k in range(n):
        for i in range(n):
            dik = d[i][k]
            if dik == INF: continue
            for j in range(n):
                if dik + d[k][j] < d[i][j]: d[i][j] = dik + d[k][j]
    return d

def conn_edges(n, extra, lo, hi, base=0):
    """random connected simple undirected graph, weights in [lo, hi]"""
    es = {}
    for i in range(1, n): es[(ri(0, i - 1), i)] = ri(lo, hi)
    for _ in range(extra):
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a == b: continue
        a, b = min(a, b), max(a, b)
        if (a, b) not in es: es[(a, b)] = ri(lo, hi)
    perm = list(range(n)); R.shuffle(perm)
    return [[perm[a] + base, perm[b] + base, w] for (a, b), w in es.items()]

def rand_edges(n, m, lo, hi, directed=True):
    out = []
    for _ in range(m):
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: out.append([a, b, ri(lo, hi)])
    return out

# ---------------- 1810 Minimum Path Cost in a Hidden Grid ----------------
def hidden(grid, r1, c1, r2, c2):
    m, n = len(grid), len(grid[0])
    d = [[INF] * n for _ in range(m)]; d[r1][c1] = 0; pq = [(0, r1, c1)]
    while pq:
        dv, r, c = heapq.heappop(pq)
        if (r, c) == (r2, c2): return dv
        if dv > d[r][c]: continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0 and dv + grid[nr][nc] < d[nr][nc]:
                d[nr][nc] = dv + grid[nr][nc]; heapq.heappush(pq, (d[nr][nc], nr, nc))
    return -1
def hidden_b(grid, r1, c1, r2, c2):
    m, n = len(grid), len(grid[0]); d = {(r1, c1): 0}
    for _ in range(m * n):
        for (r, c), dv in list(d.items()):
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] > 0:
                    if dv + grid[nr][nc] < d.get((nr, nc), INF): d[(nr, nc)] = dv + grid[nr][nc]
    return d.get((r2, c2), -1)
def gen_hidden(m, n, zero_p, hi):
    g = [[0 if R.random() < zero_p else ri(1, hi) for _ in range(n)] for _ in range(m)]
    while True:
        r1, c1, r2, c2 = ri(0, m - 1), ri(0, n - 1), ri(0, m - 1), ri(0, n - 1)
        if (r1, c1) != (r2, c2): break
    if g[r1][c1] == 0: g[r1][c1] = ri(1, hi)
    if g[r2][c2] == 0: g[r2][c2] = ri(1, hi)
    return [g, r1, c1, r2, c2]
check(hidden, hidden_b, lambda: gen_hidden(ri(1, 4), ri(2, 4), 0.3, 5), 300)
P(1810, "findShortestPath", [["grid", "number[][]"], ["r1", "number"], ["c1", "number"], ["r2", "number"], ["c2", "number"]], "number",
"""A robot is in an `m x n` grid. `grid[i][j] == 0` means the cell is blocked; otherwise `grid[i][j]` is the cost paid each time the robot moves into that cell. The robot moves up, down, left or right, and never leaves the grid or enters a blocked cell. It starts at `(r1, c1)` (whose cost is not paid at the start) and must reach `(r2, c2)`.

The original problem hides the grid behind an interactive API; here you receive the grid directly.

Return the minimum total cost to reach the target, or −1 if it cannot be reached.

Constraints: 1 ≤ m, n ≤ 60, 0 ≤ grid[i][j] ≤ 100, the start and target are different open cells.""", hidden,
 [[[[2, 3], [1, 1]], 0, 0, 1, 1], [[[1, 0, 5], [4, 0, 1], [1, 1, 1]], 0, 0, 0, 2], [[[3, 0, 2]], 0, 0, 0, 2],
  [[[1, 7]], 0, 1, 0, 0], [[[5, 5], [5, 5]], 1, 1, 0, 0]] +
 [gen_hidden(ri(3, 8), ri(3, 8), 0.25, 9) for _ in range(4)] +
 [gen_hidden(40, 40, 0.2, 100), gen_hidden(50, 50, 0.35, 100)])

# ---------------- 2093 Minimum Cost to Reach City With Discounts ----------------
def discounts(n, highways, discounts):
    adj = [[] for _ in range(n)]
    for a, b, t in highways: adj[a].append((b, t)); adj[b].append((a, t))
    K = discounts
    d = [[INF] * (K + 1) for _ in range(n)]; d[0][0] = 0; pq = [(0, 0, 0)]
    while pq:
        dv, u, k = heapq.heappop(pq)
        if u == n - 1: return dv
        if dv > d[u][k]: continue
        for v, t in adj[u]:
            if dv + t < d[v][k]: d[v][k] = dv + t; heapq.heappush(pq, (d[v][k], v, k))
            if k < K and dv + t // 2 < d[v][k + 1]: d[v][k + 1] = dv + t // 2; heapq.heappush(pq, (d[v][k + 1], v, k + 1))
    return -1
def discounts_b(n, highways, discounts):
    d = {(0, 0): 0}
    for _ in range(n * (discounts + 1) + 2):
        for (u, k), dv in list(d.items()):
            for a, b, t in highways:
                for x, y in ((a, b), (b, a)):
                    if x != u: continue
                    if dv + t < d.get((y, k), INF): d[(y, k)] = dv + t
                    if k < discounts and dv + t // 2 < d.get((y, k + 1), INF): d[(y, k + 1)] = dv + t // 2
    best = min((v for (u, k), v in d.items() if u == n - 1), default=INF)
    return -1 if best == INF else best
def gen_disc(n, m, hi, K):
    es = {}
    for _ in range(m):
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b and (min(a, b), max(a, b)) not in es: es[(min(a, b), max(a, b))] = ri(0, hi)
    return [n, [[a, b, t] for (a, b), t in es.items()], ri(0, K)]
check(discounts, discounts_b, lambda: gen_disc(ri(2, 5), ri(0, 7), 20, 3), 300)
P(2093, "minimumCost", [["n", "number"], ["highways", "number[][]"], ["discounts", "number"]], "number",
"""There are `n` cities numbered `0` to `n − 1`. `highways[i] = [a, b, toll]` is an undirected highway between `a` and `b` that costs `toll` to use. You hold `discounts` coupons. Using one coupon on a highway lets you pay `toll / 2` (integer division) for that single use; at most one coupon may be used per highway use, and each coupon is used up once spent.

Return the minimum total cost to travel from city `0` to city `n − 1`, or −1 if it is unreachable.

Constraints: 2 ≤ n ≤ 1000, 0 ≤ highways.length ≤ 1000, 0 ≤ toll ≤ 10⁵, no duplicate highways or self-loops, 0 ≤ discounts ≤ 50.""", discounts,
 [[4, [[0, 1, 10], [1, 3, 8], [0, 2, 3], [2, 3, 30]], 1], [4, [[0, 1, 5], [2, 3, 5]], 2], [3, [[0, 1, 7], [1, 2, 9], [0, 2, 20]], 0],
  [2, [[0, 1, 1]], 5], [2, [], 0]] +
 [gen_disc(ri(5, 10), ri(8, 20), 50, 4) for _ in range(4)] +
 [[400, conn_edges(400, 600, 0, 10**5), 20], gen_disc(1000, 1000, 10**5, 50)])

# ---------------- 2203 Minimum Weighted Subgraph With the Required Paths ----------------
def subgraph(n, edges, src1, src2, dest):
    f = [[] for _ in range(n)]; r = [[] for _ in range(n)]
    for a, b, w in edges: f[a].append((b, w)); r[b].append((a, w))
    d1, d2, d3 = dijk(n, f, src1), dijk(n, f, src2), dijk(n, r, dest)
    best = min(d1[v] + d2[v] + d3[v] for v in range(n))
    return -1 if best == INF else best
def subgraph_b(n, edges, src1, src2, dest):
    m = len(edges); best = INF
    for mask in range(1 << m):
        S = [edges[i] for i in range(m) if mask >> i & 1]
        w = sum(e[2] for e in S)
        if w >= best: continue
        def rch(s):
            seen = {s}; st = [s]
            while st:
                u = st.pop()
                for a, b, _ in S:
                    if a == u and b not in seen: seen.add(b); st.append(b)
            return seen
        if dest in rch(src1) and dest in rch(src2): best = w
    return -1 if best == INF else best
def gen_sub(n, m, hi):
    s = R.sample(range(n), 3)
    return [n, rand_edges(n, m, 1, hi), s[0], s[1], s[2]]
check(subgraph, subgraph_b, lambda: gen_sub(ri(3, 5), ri(0, 8), 9), 300)
P(2203, "minimumWeight", [["n", "number"], ["edges", "number[][]"], ["src1", "number"], ["src2", "number"], ["dest", "number"]], "number",
"""A weighted directed graph has nodes `0` to `n − 1`; `edges[i] = [from, to, weight]` (parallel edges are allowed). Pick a subset of the edges such that `dest` can be reached from `src1` and from `src2` using only the picked edges.

Return the minimum possible total weight of the picked edges, or −1 if no such subset exists.

Constraints: 3 ≤ n ≤ 600, 0 ≤ edges.length ≤ 1100, 1 ≤ weight ≤ 10⁵, no self-loops, src1, src2 and dest are pairwise distinct.""", subgraph,
 [[5, [[0, 2, 2], [1, 2, 3], [2, 4, 5], [0, 4, 6]], 0, 1, 4], [3, [[0, 1, 1], [2, 1, 1]], 0, 1, 2], [4, [[0, 3, 4], [1, 0, 1], [1, 3, 9]], 0, 1, 3],
  [3, [], 0, 1, 2], [3, [[0, 2, 7], [1, 2, 7], [0, 2, 3]], 0, 1, 2]] +
 [gen_sub(ri(5, 10), ri(10, 30), 20) for _ in range(4)] +
 [gen_sub(600, 1050, 10**5), gen_sub(300, 900, 100)])

# ---------------- 2473 Minimum Cost to Buy Apples ----------------
def apples(n, roads, appleCost, k):
    adj = [[] for _ in range(n)]
    for a, b, c in roads: adj[a - 1].append((b - 1, c * (k + 1))); adj[b - 1].append((a - 1, c * (k + 1)))
    d = appleCost[:]; pq = [(d[i], i) for i in range(n)]; heapq.heapify(pq)
    while pq:
        dv, u = heapq.heappop(pq)
        if dv > d[u]: continue
        for v, w in adj[u]:
            if dv + w < d[v]: d[v] = dv + w; heapq.heappush(pq, (d[v], v))
    return d
def apples_b(n, roads, appleCost, k):
    d = floyd(n, [[a - 1, b - 1, c] for a, b, c in roads], False)
    return [min(appleCost[j] + (k + 1) * d[i][j] for j in range(n)) for i in range(n)]
def gen_apple(n, extra, hi, ahi, khi):
    return [n, conn_edges(n, extra, 1, hi, 1), arr(n, 1, ahi), ri(1, khi)]
check(apples, apples_b, lambda: gen_apple(ri(1, 6), ri(0, 6), 10, 30, 5), 300)
P(2473, "minCost", [["n", "number"], ["roads", "number[][]"], ["appleCost", "number[]"], ["k", "number"]], "number[]",
"""There are `n` cities numbered `1` to `n`, connected by undirected roads `roads[i] = [a, b, cost]`. The apple in city `i` costs `appleCost[i − 1]`.

Starting from a city, you travel to some city (possibly the same one), buy exactly one apple there, and return to the starting city. Every road cost on the way back is multiplied by `k`.

Return an array whose `i`-th entry (0-indexed) is the minimum total cost when starting from city `i + 1`.

Constraints: 1 ≤ n ≤ 500, 0 ≤ roads.length ≤ 1000, 1 ≤ cost ≤ 10⁵, 1 ≤ appleCost[i] ≤ 10⁵, 1 ≤ k ≤ 100, no duplicate roads, the cities are connected.""", apples,
 [[3, [[1, 2, 2], [2, 3, 1]], [20, 9, 1], 2], [2, [[1, 2, 5]], [1, 100], 1], [1, [], [7], 3],
  [4, [[1, 2, 1], [2, 3, 1], [3, 4, 1]], [5, 5, 5, 5], 100]] +
 [gen_apple(ri(5, 10), ri(3, 10), 20, 100, 5) for _ in range(4)] +
 [gen_apple(500, 350, 10**5, 10**5, 100), gen_apple(300, 350, 50, 10**5, 3)])

# ---------------- 2577 Minimum Time to Visit a Cell In a Grid ----------------
def mintime(grid):
    m, n = len(grid), len(grid[0])
    if grid[0][1] > 1 and grid[1][0] > 1: return -1
    d = [[INF] * n for _ in range(m)]; d[0][0] = 0; pq = [(0, 0, 0)]
    while pq:
        t, r, c = heapq.heappop(pq)
        if (r, c) == (m - 1, n - 1): return t
        if t > d[r][c]: continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n:
                nt = t + 1
                if grid[nr][nc] > nt: nt = grid[nr][nc] + ((grid[nr][nc] - nt) % 2)
                if nt < d[nr][nc]: d[nr][nc] = nt; heapq.heappush(pq, (nt, nr, nc))
def mintime_b(grid):
    m, n = len(grid), len(grid[0]); cur = {(0, 0)}
    for t in range(1, 200):
        nxt = set()
        for r, c in cur:
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] <= t: nxt.add((nr, nc))
        cur = nxt
        if (m - 1, n - 1) in cur: return t
        if not cur: return -1
    return -1
def gen_mt(m, n, hi):
    g = grid(m, n, 0, hi); g[0][0] = 0
    if R.random() < 0.8:
        r, c = R.choice(((0, 1), (1, 0))); g[r][c] = ri(0, 1)
    return [g]
check(mintime, mintime_b, lambda: gen_mt(ri(2, 4), ri(2, 4), 12), 400)
P(2577, "minimumTime", [["grid", "number[][]"]], "number",
"""You are given an `m x n` grid of non-negative integers; `grid[r][c]` is the earliest time at which cell `(r, c)` may be entered. You stand at `(0, 0)` at time `0`. Each second you must move to an adjacent cell (up, down, left or right); you may not stay in place. Moving into `(r, c)` at time `t` is allowed only if `t ≥ grid[r][c]`.

Return the earliest time you can be in the bottom-right cell, or −1 if that is impossible.

Constraints: 2 ≤ m, n ≤ 50, 0 ≤ grid[i][j] ≤ 10⁵, grid[0][0] = 0.""", mintime,
 [[[[0, 1, 3], [5, 2, 4], [6, 8, 4]]], [[[0, 2, 4], [3, 2, 1]]], [[[0, 4], [3, 1]]],
  [[[0, 0], [0, 0]]], [[[0, 1], [1, 9]]], [[[0, 1], [1, 2], [1, 1]]]] +
 [gen_mt(ri(3, 6), ri(3, 6), 15) for _ in range(4)] +
 [gen_mt(50, 50, 200), [[[0] + [1] * 39] + grid(39, 40, 0, 10**5)]])

# ---------------- 2642 Design Graph With Shortest Path Calculator ----------------
def graphops(n, edges, queries):
    adj = [[] for _ in range(n)]
    for a, b, w in edges: adj[a].append((b, w))
    out = []
    for q in queries:
        if q[0] == 0: adj[q[1]].append((q[2], q[3]))
        else:
            s, t = q[1], q[2]
            d = [INF] * n; d[s] = 0; pq = [(0, s)]; ans = -1
            while pq:
                dv, u = heapq.heappop(pq)
                if u == t: ans = dv; break
                if dv > d[u]: continue
                for v, w in adj[u]:
                    if dv + w < d[v]: d[v] = dv + w; heapq.heappush(pq, (d[v], v))
            out.append(ans)
    return out
def graphops_b(n, edges, queries):
    es = [e[:] for e in edges]; out = []
    for q in queries:
        if q[0] == 0: es.append(q[1:])
        else:
            d = floyd(n, es, True)[q[1]][q[2]]; out.append(-1 if d == INF else d)
    return out
def gen_go(n, m, nq, hi):
    seen = set(); es = []
    def new_edge():
        for _ in range(50):
            a, b = ri(0, n - 1), ri(0, n - 1)
            if a != b and (a, b) not in seen: seen.add((a, b)); return [a, b, ri(1, hi)]
    for _ in range(m):
        e = new_edge()
        if e: es.append(e)
    qs = []
    for _ in range(nq):
        if R.random() < 0.3:
            e = new_edge()
            if e: qs.append([0] + e); continue
        qs.append([1, ri(0, n - 1), ri(0, n - 1)])
    return [n, es, qs]
check(graphops, graphops_b, lambda: gen_go(ri(1, 5), ri(0, 8), ri(1, 8), 10), 300)
P(2642, "graphQueries", [["n", "number"], ["edges", "number[][]"], ["queries", "number[][]"]], "number[]",
"""A weighted directed graph has nodes `0` to `n − 1` and initial edges `edges[i] = [from, to, cost]`. Process `queries` in order:

- `[0, from, to, cost]`: add the directed edge `from → to` with weight `cost`.
- `[1, node1, node2]`: report the minimum total cost of a path from `node1` to `node2` in the current graph, or −1 if there is none (the cost from a node to itself is 0).

This replaces a class with `addEdge` and `shortestPath` methods. Return the answers to the type-1 queries in order.

Constraints: 1 ≤ n ≤ 100, 0 ≤ edges.length ≤ n·(n − 1), 1 ≤ cost ≤ 10⁶, 1 ≤ queries.length ≤ 100, no edge is ever repeated and there are no self-loops.""", graphops,
 [[4, [[0, 2, 5], [0, 1, 2], [1, 2, 1], [3, 0, 3]], [[1, 3, 2], [1, 0, 3], [0, 1, 3, 4], [1, 0, 3]]], [2, [], [[1, 0, 1], [0, 0, 1, 7], [1, 0, 1], [1, 1, 1]]],
  [3, [[0, 1, 9]], [[1, 1, 0], [1, 0, 1], [0, 0, 2, 1], [0, 2, 1, 1], [1, 0, 1]]], [1, [], [[1, 0, 0]]]] +
 [gen_go(ri(5, 10), ri(5, 20), ri(5, 12), 30) for _ in range(4)] +
 [gen_go(100, 1500, 100, 10**6), gen_go(100, 300, 100, 100)])

# ---------------- 2662 Minimum Cost of a Path With Special Roads ----------------
def special(start, target, specialRoads):
    pts = [tuple(start), tuple(target)]
    for x1, y1, x2, y2, c in specialRoads: pts += [(x1, y1), (x2, y2)]
    pts = list(set(pts)); idx = {p: i for i, p in enumerate(pts)}; n = len(pts)
    sp = defaultdict(list)
    for x1, y1, x2, y2, c in specialRoads: sp[idx[(x1, y1)]].append((idx[(x2, y2)], c))
    d = [INF] * n; s = idx[tuple(start)]; d[s] = 0; done = [False] * n
    for _ in range(n):   # dense Dijkstra
        u = min((i for i in range(n) if not done[i]), key=lambda i: d[i])
        done[u] = True; ux, uy = pts[u]
        for v in range(n):
            if not done[v]:
                w = d[u] + abs(pts[v][0] - ux) + abs(pts[v][1] - uy)
                if w < d[v]: d[v] = w
        for v, c in sp[u]:
            if d[u] + c < d[v]: d[v] = d[u] + c
    return d[idx[tuple(target)]]
def special_b(start, target, specialRoads):
    pts = [tuple(start), tuple(target)]
    for x1, y1, x2, y2, c in specialRoads: pts += [(x1, y1), (x2, y2)]
    best = INF
    for k in range(len(specialRoads) + 1):
        for seq in permutations(specialRoads, k):
            cur = tuple(start); cost = 0
            for x1, y1, x2, y2, c in seq:
                cost += abs(cur[0] - x1) + abs(cur[1] - y1) + c; cur = (x2, y2)
            cost += abs(cur[0] - target[0]) + abs(cur[1] - target[1])
            best = min(best, cost)
    return best
def gen_sp(m, hi, chi):
    s = [ri(1, hi), ri(1, hi)]; t = [ri(s[0], hi), ri(s[1], hi)]
    rs = []
    for _ in range(m):
        x1, y1 = ri(s[0], t[0]), ri(s[1], t[1]); x2, y2 = ri(s[0], t[0]), ri(s[1], t[1])
        rs.append([x1, y1, x2, y2, ri(1, chi)])
    return [s, t, rs]
check(special, special_b, lambda: gen_sp(ri(0, 4), 12, 15), 300)
P(2662, "minimumCost", [["start", "number[]"], ["target", "number[]"], ["specialRoads", "number[][]"]], "number",
"""You are on a 2D plane at point `start = [sx, sy]` and want to reach `target = [tx, ty]`, where `sx ≤ tx` and `sy ≤ ty`. Moving from `(x1, y1)` to `(x2, y2)` normally costs `|x2 − x1| + |y2 − y1|`. Each `specialRoads[i] = [x1, y1, x2, y2, cost]` lets you go from `(x1, y1)` to `(x2, y2)` (one direction only) for `cost`; special roads may be used any number of times.

Return the minimum cost to reach `target`.

Constraints: 1 ≤ sx ≤ tx ≤ 10⁵, 1 ≤ sy ≤ ty ≤ 10⁵, 0 ≤ specialRoads.length ≤ 200, every special road endpoint lies in the rectangle spanned by start and target, 1 ≤ cost ≤ 10⁵.""", special,
 [[[1, 1], [6, 6], [[1, 2, 5, 6, 2], [2, 2, 5, 5, 4]]], [[2, 3], [9, 9], [[2, 3, 9, 9, 20]]], [[1, 1], [10, 4], [[1, 1, 5, 2, 1], [6, 2, 10, 4, 1]]],
  [[3, 3], [3, 3], []], [[1, 1], [2, 2], [[1, 1, 2, 2, 5]]]] +
 [gen_sp(ri(3, 10), 50, 40) for _ in range(4)] +
 [gen_sp(200, 10**5, 10**5), gen_sp(150, 1000, 300)])

# ---------------- 2699 Modify Graph Edge Weights (feasibility) ----------------
def modify(n, edges, source, destination, target):
    def sp(fill):
        adj = [[] for _ in range(n)]
        for a, b, w in edges:
            if w == -1:
                if fill is None: continue
                w = fill
            adj[a].append((b, w)); adj[b].append((a, w))
        return dijk(n, adj, source)[destination]
    return sp(1) <= target <= sp(None)
def modify_b(n, edges, source, destination, target):
    free = [i for i, e in enumerate(edges) if e[2] == -1]
    for ws in product(range(1, target + 2), repeat=len(free)):
        es = [e[:] for e in edges]
        for i, w in zip(free, ws): es[i][2] = w
        if floyd(n, es, False)[source][destination] == target: return True
    return False
def gen_mod(n, extra, hi, pfree, tlo, thi):
    es = conn_edges(n, extra, 1, hi)
    for e in es:
        if R.random() < pfree: e[2] = -1
    s, d = R.sample(range(n), 2)
    return [n, es, s, d, ri(tlo, thi)]
check(modify, modify_b, lambda: gen_mod(ri(2, 4), ri(0, 3), 6, 0.4, 1, 10), 300)
P(2699, "canModifyWeights", [["n", "number"], ["edges", "number[][]"], ["source", "number"], ["destination", "number"], ["target", "number"]], "boolean",
"""A connected undirected graph has nodes `0` to `n − 1` and edges `edges[i] = [a, b, w]`. An edge with `w = −1` has an unknown weight that you must set to some integer in `[1, 2·10⁹]`; all other weights are fixed and positive.

Return `true` if you can choose the unknown weights so that the shortest distance from `source` to `destination` is exactly `target`, and `false` otherwise. (Many weight assignments may work; only feasibility is asked.)

Constraints: 2 ≤ n ≤ 100, n − 1 ≤ edges.length ≤ n·(n − 1)/2, w = −1 or 1 ≤ w ≤ 10⁷, no self-loops or duplicate edges, source ≠ destination, 1 ≤ target ≤ 10⁹.""", modify,
 [[4, [[0, 1, -1], [1, 2, 3], [0, 3, 10], [3, 2, 2]], 0, 2, 7], [3, [[0, 1, 2], [1, 2, 2], [0, 2, -1]], 0, 2, 5], [3, [[0, 1, -1], [1, 2, -1]], 0, 2, 1],
  [2, [[0, 1, 5]], 0, 1, 5], [2, [[0, 1, -1]], 1, 0, 10**9], [3, [[0, 1, 4], [1, 2, -1], [0, 2, 3]], 0, 2, 3]] +
 [gen_mod(ri(5, 10), ri(3, 10), 10, 0.4, 5, 40) for _ in range(4)] +
 [gen_mod(100, 400, 10**7, 0.5, 10**6, 10**8), gen_mod(100, 300, 1000, 0.3, 1000, 20000)])

# ---------------- 2714 Find Shortest Path with K Hops ----------------
def khops(n, edges, s, d, k):
    adj = [[] for _ in range(n)]
    for a, b, w in edges: adj[a].append((b, w)); adj[b].append((a, w))
    dist = [[INF] * (k + 1) for _ in range(n)]; dist[s][0] = 0; pq = [(0, s, 0)]
    while pq:
        dv, u, j = heapq.heappop(pq)
        if u == d: return dv
        if dv > dist[u][j]: continue
        for v, w in adj[u]:
            if dv + w < dist[v][j]: dist[v][j] = dv + w; heapq.heappush(pq, (dv + w, v, j))
            if j < k and dv < dist[v][j + 1]: dist[v][j + 1] = dv; heapq.heappush(pq, (dv, v, j + 1))
    return -1
def khops_b(n, edges, s, d, k):
    best = INF; m = len(edges)
    for c in range(min(k, m) + 1):
        for S in combinations(range(m), c):
            es = [[a, b, 0 if i in S else w] for i, (a, b, w) in enumerate(edges)]
            best = min(best, floyd(n, es, False)[s][d])
    return best
def gen_kh(n, extra, hi, kk):
    s, d = R.sample(range(n), 2)
    return [n, conn_edges(n, extra, 1, hi), s, d, ri(0, kk)]
check(khops, khops_b, lambda: gen_kh(ri(2, 5), ri(0, 4), 20, 3), 300)
P(2714, "shortestPathWithHops", [["n", "number"], ["edges", "number[][]"], ["s", "number"], ["d", "number"], ["k", "number"]], "number",
"""A connected undirected graph has nodes `0` to `n − 1` and weighted edges `edges[i] = [u, v, w]`. Before travelling you may choose at most `k` edges and treat their weights as `0`.

Return the minimum possible distance from node `s` to node `d`.

Constraints: 2 ≤ n ≤ 500, n − 1 ≤ edges.length ≤ 1000, 1 ≤ w ≤ 10⁶, 0 ≤ k ≤ n − 1, s ≠ d, no self-loops or duplicate edges.""", khops,
 [[4, [[0, 1, 4], [0, 2, 2], [2, 3, 5], [1, 3, 9]], 0, 3, 1], [3, [[0, 1, 7], [1, 2, 3]], 0, 2, 0], [5, [[0, 1, 1], [1, 2, 10], [2, 3, 10], [3, 4, 1], [0, 4, 100]], 0, 4, 2],
  [2, [[0, 1, 9]], 1, 0, 1], [3, [[0, 1, 5], [1, 2, 5], [0, 2, 8]], 0, 2, 0]] +
 [gen_kh(ri(6, 12), ri(3, 12), 50, 2) for _ in range(4)] +
 [gen_kh(500, 400, 10**6, 30), gen_kh(300, 500, 1000, 6)])

# ---------------- 2737 Find the Closest Marked Node ----------------
def marked(n, edges, s, marked):
    adj = [[] for _ in range(n)]
    for a, b, w in edges: adj[a].append((b, w))
    d = dijk(n, adj, s); best = min(d[x] for x in marked)
    return -1 if best == INF else best
def marked_b(n, edges, s, marked):
    d = floyd(n, edges, True)[s]; best = min(d[x] for x in marked)
    return -1 if best == INF else best
def gen_mk(n, m, hi, c):
    s = ri(0, n - 1); mk = R.sample([x for x in range(n) if x != s], min(c, n - 1))
    return [n, rand_edges(n, m, 1, hi), s, mk]
check(marked, marked_b, lambda: gen_mk(ri(2, 6), ri(0, 10), 10, ri(1, 3)), 300)
P(2737, "minimumDistance", [["n", "number"], ["edges", "number[][]"], ["s", "number"], ["marked", "number[]"]], "number",
"""A weighted directed graph has nodes `0` to `n − 1`; `edges[i] = [u, v, w]` is an edge from `u` to `v` of weight `w` (parallel edges may exist). Given a start node `s` and a list of distinct `marked` nodes, return the minimum distance from `s` to any marked node, or −1 if no marked node is reachable.

Constraints: 2 ≤ n ≤ 500, 1 ≤ edges.length ≤ 1100, 1 ≤ w ≤ 10⁶, no self-loops, 1 ≤ marked.length ≤ n − 1, s is not marked.""", marked,
 [[4, [[0, 1, 1], [1, 2, 3], [0, 3, 5], [2, 3, 1]], 0, [2, 3]], [3, [[1, 0, 4]], 0, [1, 2]], [5, [[0, 1, 2], [0, 2, 9], [1, 2, 3], [2, 4, 1], [3, 4, 1]], 0, [4]],
  [2, [[0, 1, 10], [0, 1, 3]], 0, [1]], [3, [[0, 1, 1], [1, 0, 1]], 1, [2]]] +
 [gen_mk(ri(5, 12), ri(5, 25), 30, ri(1, 4)) for _ in range(4)] +
 [gen_mk(500, 1100, 10**6, 5), gen_mk(300, 900, 1000, 50)])

# ---------------- 332 Reconstruct Itinerary ----------------
def itinerary(tickets):
    g = defaultdict(list)
    for a, b in sorted(tickets, reverse=True): g[a].append(b)
    st = ["JFK"]; out = []
    while st:
        if g[st[-1]]: st.append(g[st[-1]].pop())
        else: out.append(st.pop())
    return out[::-1]
def itinerary_b(tickets):
    best = None
    for p in set(permutations(map(tuple, tickets))):
        if p[0][0] != "JFK" or any(p[i][1] != p[i + 1][0] for i in range(len(p) - 1)): continue
        route = ["JFK"] + [b for _, b in p]
        if best is None or route < best: best = route
    return best
def gen_it(m, names):
    cur = "JFK"; ts = []
    for _ in range(m):
        nx = R.choice(names); ts.append([cur, nx]); cur = nx
    R.shuffle(ts); return [ts]
SMALL = ["JFK", "ATL", "SFO", "LAX", "MUC"]
def rand_names(c):
    s = {"JFK"}
    while len(s) < c: s.add(word(3, "ABCDEFGHIJKLMNOPQRSTUVWXYZ"))
    return sorted(s)
check(itinerary, itinerary_b, lambda: gen_it(ri(1, 6), SMALL[:ri(2, 5)]), 200)
P(332, "findItinerary", [["tickets", "string[][]"]], "string[]",
"""Each `tickets[i] = [from, to]` is a one-way flight between airports named by three capital letters. Starting at `"JFK"`, use every ticket exactly once to form one trip. At least one such trip exists. If several exist, return the one whose list of airports is lexicographically smallest (compare airport names as strings, position by position).

Return the airports in the order visited.

Constraints: 1 ≤ tickets.length ≤ 300, from ≠ to is not required, all names are 3 uppercase letters.""", itinerary,
 [[[["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "JFK"]]], [[["MUC", "LHR"], ["JFK", "MUC"], ["LHR", "SFO"]]], [[["JFK", "AAA"], ["JFK", "BBB"], ["BBB", "JFK"]]],
  [[["JFK", "JFK"]]], [[["JFK", "ATL"], ["ATL", "JFK"], ["JFK", "ATL"], ["ATL", "JFK"]]]] +
 [gen_it(ri(6, 15), SMALL) for _ in range(4)] +
 [gen_it(300, rand_names(20)), gen_it(300, SMALL)])

# ---------------- 753 Cracking the Safe (lexicographically smallest) ----------------
def crack(n, k):
    a = [0] * (k * n + 1); seq = []
    def gen(t, p):
        if t > n:
            if n % p == 0: seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]; gen(t + 1, p)
            for j in range(a[t - p] + 1, k): a[t] = j; gen(t + 1, t)
    gen(1, 1)
    s = "".join(map(str, seq)); return (s * n)[:len(s) + n - 1]
def crack_b(n, k):
    L = k ** n + n - 1; cur = []; seen = set()
    def go():
        if len(cur) == L: return True
        for c in "0123456789"[:k]:
            cur.append(c); w = None
            if len(cur) >= n:
                w = "".join(cur[-n:])
                if w in seen: cur.pop(); continue
                seen.add(w)
            if go(): return True
            if w is not None: seen.discard(w)
            cur.pop()
        return False
    go(); return "".join(cur)
for nn in range(1, 5):
    for kk in range(1, 6):
        if kk ** nn <= 300: assert crack(nn, kk) == crack_b(nn, kk), (nn, kk)
P(753, "crackSafe", [["n", "number"], ["k", "number"]], "string",
"""A safe's password is a string of `n` digits, each in `0` to `k − 1`. Typing digits into the safe, it opens as soon as the last `n` digits typed equal the password.

Among the shortest strings that would open the safe whatever the password is (that is, that contain every possible password as a contiguous substring), return the lexicographically smallest one.

Constraints: 1 ≤ n ≤ 4, 1 ≤ k ≤ 10, kⁿ ≤ 4096.""", crack,
 [[1, 2], [2, 2], [2, 3], [1, 1], [4, 1], [3, 2], [1, 10], [3, 3], [2, 10], [4, 4], [3, 10], [4, 8]])

# ---------------- 2097 Valid Arrangement of Pairs (lexicographically smallest) ----------------
def arrange(pairs):
    g = defaultdict(list); deg = Counter()
    for a, b in sorted(pairs, reverse=True): g[a].append(b); deg[a] += 1; deg[b] -= 1
    starts = [u for u in deg if deg[u] == 1]
    s = starts[0] if starts else min(a for a, _ in pairs)
    st = [s]; out = []
    while st:
        if g[st[-1]]: st.append(g[st[-1]].pop())
        else: out.append(st.pop())
    out.reverse()
    return [[out[i], out[i + 1]] for i in range(len(out) - 1)]
def arrange_b(pairs):
    best = None
    for p in set(permutations(map(tuple, pairs))):
        if all(p[i][1] == p[i + 1][0] for i in range(len(p) - 1)):
            q = [list(x) for x in p]
            if best is None or q < best: best = q
    return best
def gen_ar(m, hi):
    cur = ri(0, hi); ps = []
    for _ in range(m):
        nx = ri(0, hi)
        while nx == cur and hi > 0: nx = ri(0, hi)
        ps.append([cur, nx]); cur = nx
    R.shuffle(ps); return [ps]
check(arrange, arrange_b, lambda: gen_ar(ri(1, 6), ri(1, 4)), 200)
P(2097, "validArrangement", [["pairs", "number[][]"]], "number[][]",
"""Each `pairs[i] = [start, end]`. An arrangement of all pairs is *valid* if, for every `i ≥ 1`, the `end` of pair `i − 1` equals the `start` of pair `i`. A valid arrangement is guaranteed to exist.

Several may exist, so return the lexicographically smallest valid arrangement: compare arrangements pair by pair, and pairs by `start` then `end`, as numbers.

Constraints: 1 ≤ pairs.length ≤ 1000, 0 ≤ start, end ≤ 10⁹, start ≠ end, pairs may repeat.""", arrange,
 [[[[5, 1], [4, 5], [1, 4]]], [[[1, 3], [3, 2], [2, 1]]], [[[1, 2], [1, 3], [2, 1]]],
  [[[7, 9]]], [[[1, 2], [2, 1], [1, 2], [2, 1]]]] +
 [gen_ar(ri(6, 15), 6) for _ in range(4)] +
 [gen_ar(800, 40), gen_ar(300, 10**9)])

# ---------------- 130 Surrounded Regions ----------------
def surround(board):
    m, n = len(board), len(board[0]); b = [row[:] for row in board]
    st = [(r, c) for r in range(m) for c in range(n) if (r in (0, m - 1) or c in (0, n - 1)) and b[r][c] == "O"]
    for r, c in st: b[r][c] = "S"
    while st:
        r, c = st.pop()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and b[nr][nc] == "O": b[nr][nc] = "S"; st.append((nr, nc))
    return [["O" if x == "S" else "X" for x in row] for row in b]
def surround_b(board):
    m, n = len(board), len(board[0])
    safe = [[board[r][c] == "O" and (r in (0, m - 1) or c in (0, n - 1)) for c in range(n)] for r in range(m)]
    ch = True
    while ch:
        ch = False
        for r in range(m):
            for c in range(n):
                if board[r][c] == "O" and not safe[r][c] and any(0 <= r + dr < m and 0 <= c + dc < n and safe[r + dr][c + dc] for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1))):
                    safe[r][c] = True; ch = True
    return [["O" if safe[r][c] else "X" for c in range(n)] for r in range(m)]
def gen_b(m, n, p):
    return [[["O" if R.random() < p else "X" for _ in range(n)] for _ in range(m)]]
check(surround, surround_b, lambda: gen_b(ri(1, 6), ri(1, 6), 0.5), 300)
P(130, "solve", [["board", "string[][]"]], "string[][]",
"""`board` is an `m x n` grid of `"X"` and `"O"`. A region is a maximal group of `"O"` cells connected up, down, left or right. A region is *surrounded* if none of its cells lies on the border of the board.

Replace every `"O"` in every surrounded region with `"X"` and return the resulting board.

Constraints: 1 ≤ m, n ≤ 60, board[i][j] is "X" or "O".""", surround,
 [[[["X", "X", "X", "X"], ["X", "O", "O", "X"], ["X", "X", "O", "X"], ["X", "O", "X", "X"]]], [[["O", "O"], ["O", "O"]]], [[["X", "X", "X"], ["X", "O", "X"], ["X", "O", "X"]]],
  [[["X"]]], [[["O"]]]] +
 [gen_b(ri(3, 8), ri(3, 8), 0.5) for _ in range(4)] +
 [gen_b(40, 40, 0.55), gen_b(40, 45, 0.4)])

dump(__file__)

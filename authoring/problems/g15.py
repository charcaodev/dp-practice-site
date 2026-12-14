from pk import *
from collections import deque

D4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
INF = float("inf")

def rgraph(n, m, connected=False):
    """random undirected simple graph on 0..n-1, about m edges, as sorted pairs [u, v] with u < v"""
    es = set()
    if connected:
        for i in range(1, n): es.add((ri(0, i - 1), i))
    tries = 0
    while len(es) < m and tries < 20 * (m + 1):
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: es.add((min(a, b), max(a, b)))
    perm = list(range(n)); R.shuffle(perm)
    out = [sorted([perm[a], perm[b]]) for a, b in es]
    R.shuffle(out)
    return out

# ---------------- 3898 degrees from adjacency matrix ----------------
def degrees(matrix):
    return [sum(row) for row in matrix]
def degrees_b(matrix):
    n = len(matrix); d = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if matrix[i][j]: d[i] += 1; d[j] += 1
    return d
def adjmat(n, p):
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            if R.random() < p: a[i][j] = a[j][i] = 1
    return a
check(degrees, degrees_b, lambda: [adjmat(ri(1, 8), R.random())])
P(3898, "findDegrees", [["matrix", "number[][]"]], "number[]",
"""An undirected simple graph on vertices `0 .. n-1` is given as an `n x n` adjacency matrix: `matrix[i][j] = 1` if vertices `i` and `j` are joined by an edge and `0` otherwise. The matrix is symmetric and its diagonal is all zeros.

Return an array whose `i`-th entry is the degree of vertex `i` (the number of edges touching it).

Constraints: 1 ≤ n ≤ 100, matrix[i][j] ∈ {0, 1}, matrix[i][j] = matrix[j][i], matrix[i][i] = 0.""", degrees,
 [[[[0, 1, 0, 1], [1, 0, 1, 1], [0, 1, 0, 0], [1, 1, 0, 0]]], [[[0, 0], [0, 0]]], [[[0]]],
  [[[0, 1, 1], [1, 0, 1], [1, 1, 0]]], [[[0, 1, 0], [1, 0, 0], [0, 0, 0]]],
  [[[0 if i == j else 1 for j in range(30)] for i in range(30)]]]
 + [[adjmat(ri(2, 20), R.random())] for _ in range(5)] + [[adjmat(100, 0.1)]])

# ---------------- 3910 connected induced subgraphs with even sum ----------------
def evenSub(nums, edges):
    n = len(nums); adj = [0] * n
    for u, v in edges: adj[u] |= 1 << v; adj[v] |= 1 << u
    cnt = 0
    for mask in range(1, 1 << n):
        s = 0
        for i in range(n):
            if mask >> i & 1: s += nums[i]
        if s & 1: continue
        low = mask & -mask; seen = low; frontier = low
        while frontier:
            b = frontier & -frontier; frontier ^= b
            i = b.bit_length() - 1
            nb = adj[i] & mask & ~seen
            seen |= nb; frontier |= nb
        if seen == mask: cnt += 1
    return cnt
def evenSub_b(nums, edges):
    n = len(nums); cnt = 0
    for r in range(1, n + 1):
        for sub in combinations(range(n), r):
            if sum(nums[i] for i in sub) % 2: continue
            par = {i: i for i in sub}
            def f(x):
                while par[x] != x: x = par[x]
                return x
            for u, v in edges:
                if u in par and v in par: par[f(u)] = f(v)
            if len({f(i) for i in sub}) == 1: cnt += 1
    return cnt
def es_gen(n):
    return [arr(n, 0, 1), rgraph(n, ri(0, n * (n - 1) // 2))]
check(evenSub, evenSub_b, lambda: es_gen(ri(1, 7)), 300)
P(3910, "evenSumSubgraphs", [["nums", "number[]"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes numbered `0 .. n-1`, where `n = nums.length`. Each node `i` carries the value `nums[i]`, which is `0` or `1`. `edges[j] = [u, v]` is an undirected edge between `u` and `v`.

Choose a non-empty set `S` of nodes and keep only the edges whose both ends are in `S`. Count the sets `S` for which this subgraph is connected and the sum of `nums[i]` over `i` in `S` is even.

Constraints: 1 ≤ n ≤ 13, nums[i] ∈ {0, 1}, 0 ≤ edges.length ≤ n(n-1)/2, edges[j] = [u, v] with 0 ≤ u < v < n, no duplicate edges.""", evenSub,
 [[[0, 1, 1, 0], [[0, 1], [1, 2], [2, 3]]], [[1], []], [[0, 0, 0], [[0, 1], [0, 2], [1, 2]]],
  [[1, 0, 1], [[0, 1], [1, 2]]], [[0] * 13, []], [[1] * 13, []],
  [[0] * 13, [[i, j] for i in range(13) for j in range(i + 1, 13)]],
  [[1] * 13, [[i, i + 1] for i in range(12)]]]
 + [es_gen(ri(5, 10)) for _ in range(3)] + [es_gen(13) for _ in range(2)])
assert evenSub([1, 0, 1], [[0, 1], [1, 2]]) == 2
assert evenSub([0, 0, 0], [[0, 1], [0, 2], [1, 2]]) == 7

# ---------------- 3924 minimum threshold ----------------
def minThr(n, edges, source, target, k):
    if source == target: return 0
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    def heavy(T):
        d = [INF] * n; d[source] = 0; dq = deque([source])
        while dq:
            u = dq.popleft()
            for v, w in adj[u]:
                c = d[u] + (w > T)
                if c < d[v]:
                    d[v] = c
                    if w > T: dq.append(v)
                    else: dq.appendleft(v)
        return d[target]
    ws = sorted({0} | {w for _, _, w in edges})
    if heavy(ws[-1]) == INF: return -1
    lo, hi = 0, len(ws) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if heavy(ws[mid]) <= k: hi = mid
        else: lo = mid + 1
    return ws[lo]
def minThr_b(n, edges, source, target, k):
    if source == target: return 0
    for T in range(0, max([w for _, _, w in edges] + [0]) + 1):
        # Bellman-Ford on number of heavy edges
        d = [INF] * n; d[source] = 0
        for _ in range(n):
            for u, v, w in edges:
                c = 1 if w > T else 0
                if d[u] + c < d[v]: d[v] = d[u] + c
                if d[v] + c < d[u]: d[u] = d[v] + c
        if d[target] == INF: return -1
        if d[target] <= k: return T
    return -1
def mt_gen(n, m, W, conn=False):
    es = [[u, v, ri(1, W)] for u, v in rgraph(n, m, conn)]
    return [n, es, ri(0, n - 1), ri(0, n - 1), ri(0, len(es))]
check(minThr, minThr_b, lambda: mt_gen(ri(1, 7), ri(0, 10), 12), 300)
P(3924, "minimumThreshold", [["n", "number"], ["edges", "number[][]"], ["source", "number"], ["target", "number"], ["k", "number"]], "number",
"""An undirected weighted graph has `n` nodes numbered `0 .. n-1`; `edges[i] = [u, v, w]` joins `u` and `v` with weight `w`.

Pick an integer threshold `T ≥ 0`. An edge is *light* if its weight is at most `T` and *heavy* otherwise. Return the smallest `T` for which some path from `source` to `target` uses at most `k` heavy edges. If `target` cannot be reached from `source` at all, return `-1`. If `source == target`, the answer is `0`.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1000, 0 ≤ u, v < n, u ≠ v, no duplicate edges, 1 ≤ w ≤ 10⁹, 0 ≤ source, target < n, 0 ≤ k ≤ edges.length.""", minThr,
 [[5, [[0, 1, 9], [1, 4, 2], [0, 2, 3], [2, 3, 6], [3, 4, 4]], 0, 4, 1],
  [4, [[0, 1, 5], [2, 3, 1]], 0, 3, 2],
  [3, [[0, 1, 7], [1, 2, 8]], 2, 2, 0],
  [6, [[0, 1, 5], [1, 2, 3], [3, 4, 4], [4, 5, 1], [1, 4, 2]], 0, 3, 1],
  [6, [[0, 1, 3], [1, 2, 4], [3, 4, 5], [4, 5, 6]], 0, 4, 1],
  [4, [[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 0, 2]], 0, 0, 0],
  [1, [], 0, 0, 0],
  [3, [[0, 1, 10**9], [1, 2, 10**9]], 0, 2, 2],
  [3, [[0, 1, 10**9], [1, 2, 1]], 0, 2, 0]]
 + [mt_gen(ri(10, 60), ri(10, 120), 10**9, True) for _ in range(3)]
 + [mt_gen(1000, 1000, 10**9, True), mt_gen(800, 1000, 50, False)])

# ---------------- 3928 buy apples with tax on the way back ----------------
def dij(n, adj, s):
    d = [INF] * n; d[s] = 0; h = [(0, s)]
    while h:
        du, u = heapq.heappop(h)
        if du > d[u]: continue
        for v, w in adj[u]:
            if du + w < d[v]: d[v] = du + w; heapq.heappush(h, (d[v], v))
    return d
def apples(n, prices, roads):
    a1 = [[] for _ in range(n)]; a2 = [[] for _ in range(n)]
    for u, v, c, t in roads:
        a1[u].append((v, c)); a1[v].append((u, c))
        a2[u].append((v, c * t)); a2[v].append((u, c * t))
    res = []
    for i in range(n):
        d1, d2 = dij(n, a1, i), dij(n, a2, i)
        res.append(min(prices[j] + d1[j] + d2[j] for j in range(n) if d1[j] < INF))
    return res
def apples_b(n, prices, roads):
    def fw(f):
        d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
        for u, v, c, t in roads:
            w = f(c, t); d[u][v] = min(d[u][v], w); d[v][u] = min(d[v][u], w)
        for m in range(n):
            for i in range(n):
                for j in range(n):
                    if d[i][m] + d[m][j] < d[i][j]: d[i][j] = d[i][m] + d[m][j]
        return d
    A, B = fw(lambda c, t: c), fw(lambda c, t: c * t)
    return [min(prices[j] + A[i][j] + B[j][i] for j in range(n)) for i in range(n)]
def ap_gen(n, m, P_, C, Tx):
    return [n, arr(n, 1, P_), [[u, v, ri(1, C), ri(1, Tx)] for u, v in rgraph(n, m)]]
check(apples, apples_b, lambda: ap_gen(ri(1, 7), ri(0, 12), 60, 10, 6), 300)
assert apples(3, [100, 1, 1000], [[0, 1, 1, 100], [0, 2, 5, 1], [2, 1, 5, 1]]) == [12, 1, 11]
P(3928, "minCost", [["n", "number"], ["prices", "number[]"], ["roads", "number[][]"]], "number[]",
"""There are `n` cities numbered `0 .. n-1`, each with an apple shop; an apple costs `prices[i]` in city `i`. `roads[j] = [u, v, cost, tax]` is an undirected road between `u` and `v`.

Travelling along a road empty-handed costs `cost`. Travelling along it while carrying an apple costs `cost * tax`.

For every city `i`, someone starting in `i` wants to end up back in `i` holding one apple. They may buy it in `i` itself, or travel (empty-handed) to some other city `j`, buy it there for `prices[j]`, and travel back to `i` carrying it. The route out and the route back may be different. Return an array whose `i`-th entry is the minimum total cost for city `i`.

Constraints: 1 ≤ n ≤ 100, prices.length = n, 1 ≤ prices[i] ≤ 10⁹, 0 ≤ roads.length ≤ min(n(n-1)/2, 300), u ≠ v, at most one road between any two cities, 1 ≤ cost ≤ 10⁹, 1 ≤ tax ≤ 100.""", apples,
 [[3, [100, 1, 1000], [[0, 1, 1, 100], [0, 2, 5, 1], [2, 1, 5, 1]]],
  [4, [20, 5, 9, 2], [[0, 1, 2, 3], [1, 2, 1, 1], [2, 3, 4, 2]]],
  [2, [7, 1], []],
  [2, [8, 3], [[0, 1, 1, 2]]],
  [3, [9, 4, 6], [[0, 1, 1, 3], [1, 2, 4, 2]]],
  [3, [10, 11, 1], [[0, 2, 1, 3], [1, 2, 3, 4], [0, 1, 5, 2]]],
  [1, [42], []],
  [3, [10**9, 10**9, 1], [[0, 1, 10**9, 100], [1, 2, 10**9, 100]]]]
 + [ap_gen(ri(5, 30), ri(5, 60), 10**4, 100, 5) for _ in range(3)]
 + [ap_gen(100, 300, 10**9, 10**6, 100), ap_gen(100, 250, 10**6, 1000, 3)])

# ---------------- 3970 shortest path with bounded label runs ----------------
def labPath(n, edges, labels, k):
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w))
    d = {(0, 1): 0}; h = [(0, 0, 1)]
    while h:
        du, u, r = heapq.heappop(h)
        if du > d[(u, r)]: continue
        if u == n - 1: return du
        for v, w in adj[u]:
            nr = r + 1 if labels[v] == labels[u] else 1
            if nr > k: continue
            if du + w < d.get((v, nr), INF):
                d[(v, nr)] = du + w; heapq.heappush(h, (du + w, v, nr))
    return -1
def labPath_b(n, edges, labels, k):
    d = [[INF] * (k + 1) for _ in range(n)]; d[0][1] = 0
    changed = True
    while changed:
        changed = False
        for u, v, w in edges:
            for r in range(1, k + 1):
                if d[u][r] == INF: continue
                nr = r + 1 if labels[v] == labels[u] else 1
                if nr <= k and d[u][r] + w < d[v][nr]: d[v][nr] = d[u][r] + w; changed = True
    b = min(d[n - 1])
    return -1 if b == INF else b
def lp_gen(n, m, W, abc, K):
    es = []; seen = set()
    for _ in range(m):
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and (u, v) not in seen: seen.add((u, v)); es.append([u, v, ri(1, W)])
    return [n, es, word(n, abc), ri(1, K)]
check(labPath, labPath_b, lambda: lp_gen(ri(1, 7), ri(0, 15), 9, "ab", 3), 400)
P(3970, "shortestPath", [["n", "number"], ["edges", "number[][]"], ["labels", "string"], ["k", "number"]], "number",
"""A directed weighted graph has `n` nodes numbered `0 .. n-1`; `edges[i] = [u, v, w]` is an edge from `u` to `v` with weight `w`. Node `i` is labelled with the character `labels[i]`.

Find a path from node `0` to node `n-1` (nodes and edges may be repeated) such that, reading the labels of the nodes along the path in order, no character appears more than `k` times in a row. Return the minimum total weight of such a path, or `-1` if none exists. When `n = 1`, the path consisting of node `0` alone costs `0`.

Constraints: 1 ≤ n ≤ 500, 0 ≤ edges.length ≤ 1000, u ≠ v, no duplicate directed edges, 1 ≤ w ≤ 10⁴, labels has length n and consists of lowercase letters, 1 ≤ k ≤ 50.""", labPath,
 [[4, [[0, 1, 1], [1, 3, 1], [0, 2, 2], [2, 3, 2]], "aaba", 1],
  [4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [1, 0, 1], [0, 3, 10]], "aaab", 2],
  [2, [[1, 0, 5]], "ab", 3],
  [3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 1],
  [3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]], "aab", 2],
  [3, [[0, 1, 1], [1, 2, 1]], "aaa", 2],
  [1, [], "z", 1],
  [5, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [3, 4, 1]], "aaaaa", 5]]
 + [lp_gen(ri(5, 40), ri(10, 120), 20, "ab", 3) for _ in range(3)]
 + [lp_gen(500, 1000, 10**4, "ab", 4), lp_gen(400, 900, 100, "abc", 50)])

# ---------------- 4003 grid walk with alternating move rule ----------------
def altWalk(m, n, penalty):
    d = [[INF] * (m * n) for _ in range(2)]  # d[p][cell], p = parity of the next action (0: odd action)
    d[0][0] = 1; h = [(1, 0, 0)]
    T = m * n - 1
    while h:
        du, p, c = heapq.heappop(h)
        if du > d[p][c]: continue
        if c == T: return du
        i, j = divmod(c, n); q = p ^ 1
        nd = du + penalty[i][j]
        if nd < d[q][c]: d[q][c] = nd; heapq.heappush(h, (nd, q, c))
        for di, dj in D4:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n:
                fwd = di + dj > 0
                good = fwd if p == 0 else not fwd
                nd = du + (a + 1) * (b + 1) + (0 if good else penalty[i][j])
                cc = a * n + b
                if nd < d[q][cc]: d[q][cc] = nd; heapq.heappush(h, (nd, q, cc))
    return -1
def altWalk_b(m, n, penalty):
    st = [(i, j, p) for i in range(m) for j in range(n) for p in range(2)]
    d = {s: INF for s in st}; d[(0, 0, 0)] = 1
    changed = True
    while changed:
        changed = False
        for (i, j, p) in st:
            if d[(i, j, p)] == INF: continue
            moves = [((i, j, 1 - p), penalty[i][j])]
            for di, dj in D4:
                a, b = i + di, j + dj
                if 0 <= a < m and 0 <= b < n:
                    good = (di + dj > 0) == (p == 0)
                    moves.append(((a, b, 1 - p), (a + 1) * (b + 1) + (0 if good else penalty[i][j])))
            for s, w in moves:
                if d[(i, j, p)] + w < d[s]: d[s] = d[(i, j, p)] + w; changed = True
    return min(d[(m - 1, n - 1, 0)], d[(m - 1, n - 1, 1)])
def aw_gen(m, n, P_):
    return [m, n, grid(m, n, 0, P_)]
check(altWalk, altWalk_b, lambda: aw_gen(ri(1, 4), ri(1, 4), ri(0, 12)), 300)
P(4003, "minCost", [["m", "number"], ["n", "number"], ["penalty", "number[][]"]], "number",
"""You walk on an `m x n` grid. Entering cell `(i, j)` (0-indexed) costs `(i + 1) * (j + 1)`. You start in `(0, 0)` and pay `1` for it.

You then perform actions numbered `1, 2, 3, ...`. Each action either moves you to a cell sharing a side with your current one, or keeps you where you are (waiting). On odd-numbered actions the expected moves are right or down; on even-numbered actions they are left or up.

- A move in an expected direction costs the entry cost of the destination cell.
- A move in any other direction costs the entry cost of the destination plus `penalty[i][j]`, where `(i, j)` is the cell you leave.
- Waiting in `(i, j)` costs `penalty[i][j]`.

Every action, including waiting, advances the action number. Return the minimum total cost to reach `(m-1, n-1)`.

Constraints: 1 ≤ m, n ≤ 50, penalty is m x n, 0 ≤ penalty[i][j] ≤ 10⁵.""", altWalk,
 [[1, 3, [[4, 1, 6]]],
  [2, 2, [[0, 0], [0, 0]]],
  [3, 2, [[2, 9], [1, 0], [7, 3]]],
  [2, 2, [[5, 3], [1, 4]]],
  [2, 2, [[0, 7], [3, 2]]],
  [2, 3, [[8, 0, 9], [7, 4, 1]]],
  [1, 1, [[5]]],
  [3, 3, [[10**5] * 3 for _ in range(3)]]]
 + [aw_gen(ri(3, 10), ri(3, 10), ri(0, 20)) for _ in range(3)]
 + [aw_gen(50, 50, 10**5), aw_gen(40, 50, 3)])
assert altWalk(1, 3, [[4, 1, 6]]) == 7  # right (2), wait at (0,1) (1), right (3)
assert [altWalk(2, 2, [[5, 3], [1, 4]]), altWalk(2, 2, [[0, 7], [3, 2]]), altWalk(2, 3, [[8, 0, 9], [7, 4, 1]])] == [8, 7, 12]
assert [degrees([[0,1,1],[1,0,1],[1,1,0]]), degrees([[0,1,0],[1,0,0],[0,0,0]]), degrees([[0]])] == [[2,2,2],[1,1,0],[0]]
assert evenSub([1], []) == 0
assert [minThr(6, [[0,1,5],[1,2,3],[3,4,4],[4,5,1],[1,4,2]], 0, 3, 1), minThr(6, [[0,1,3],[1,2,4],[3,4,5],[4,5,6]], 0, 4, 1), minThr(4, [[0,1,2],[1,2,2],[2,3,2],[3,0,2]], 0, 0, 0)] == [4, -1, 0]
assert [apples(2, [8,3], [[0,1,1,2]]), apples(3, [9,4,6], [[0,1,1,3],[1,2,4,2]]), apples(3, [10,11,1], [[0,2,1,3],[1,2,3,4],[0,1,5,2]])] == [[6,3],[8,4,6],[5,11,1]]
assert [labPath(3, [[0,1,1],[1,2,1],[0,2,3]], "aab", 1), labPath(3, [[0,1,1],[1,2,1],[0,2,3]], "aab", 2), labPath(3, [[0,1,1],[1,2,1]], "aaa", 2)] == [3, 2, -1]

# ---------------- 4046 grid path with at most k turns ----------------
def turns(grid_, k):
    m, n = len(grid_), len(grid_[0])
    if m == 1 and n == 1: return grid_[0][0]
    # state: (cell, dir, turns used)
    d = {}; h = []
    for dr, (di, dj) in enumerate(D4):
        a, b = di, dj
        if 0 <= a < m and 0 <= b < n:
            c = grid_[0][0] + grid_[a][b]
            if c < d.get((a, b, dr, 0), INF): d[(a, b, dr, 0)] = c; heapq.heappush(h, (c, a, b, dr, 0))
    while h:
        du, i, j, dr, t = heapq.heappop(h)
        if du > d[(i, j, dr, t)]: continue
        if i == m - 1 and j == n - 1: return du
        for nd_, (di, dj) in enumerate(D4):
            a, b = i + di, j + dj
            nt = t + (nd_ != dr)
            if nt > k or not (0 <= a < m and 0 <= b < n): continue
            c = du + grid_[a][b]; key = (a, b, nd_, nt)
            if c < d.get(key, INF): d[key] = c; heapq.heappush(h, (c, a, b, nd_, nt))
    return -1
def turns_b(grid_, k):
    m, n = len(grid_), len(grid_[0])
    if m == 1 and n == 1: return grid_[0][0]
    # segment DP: best[s][cell][dir] = min cost ending at cell with s straight segments, last dir
    cur = {}
    for dr, (di, dj) in enumerate(D4):
        a, b, c = 0, 0, grid_[0][0]
        while True:
            a, b = a + di, b + dj
            if not (0 <= a < m and 0 <= b < n): break
            c += grid_[a][b]
            cur[(a, b, dr)] = min(cur.get((a, b, dr), INF), c)
    best = min([v for (a, b, _), v in cur.items() if (a, b) == (m - 1, n - 1)] + [INF])
    for _ in range(k):
        nxt = {}
        for (i, j, dr), c0 in cur.items():
            for nd_, (di, dj) in enumerate(D4):
                if nd_ == dr: continue
                a, b, c = i, j, c0
                while True:
                    a, b = a + di, b + dj
                    if not (0 <= a < m and 0 <= b < n): break
                    c += grid_[a][b]
                    if c < nxt.get((a, b, nd_), INF): nxt[(a, b, nd_)] = c
        # turns may also be "spent" later, so keep it as pure next layer
        cur = nxt
        best = min([best] + [v for (a, b, _), v in cur.items() if (a, b) == (m - 1, n - 1)])
    return -1 if best == INF else best
def tg_gen(m, n, V):
    return [grid(m, n, 0, V), ri(0, min(m, n) - 1)]
check(turns, turns_b, lambda: tg_gen(ri(1, 5), ri(1, 5), ri(0, 9)), 400)
P(4046, "minCost", [["grid", "number[][]"], ["k", "number"]], "number",
"""You start in the top-left cell `(0, 0)` of an `m x n` grid of non-negative integers and want to reach the bottom-right cell `(m-1, n-1)`, moving one step at a time up, down, left or right and staying inside the grid. The cost of a walk is the sum of the values of all cells it visits, counting the start and the end, and counting a cell again each time it is revisited.

A *turn* happens whenever two consecutive moves go in different directions (reversing direction is also a turn). Return the minimum cost of a walk with at most `k` turns, or `-1` if no such walk exists. For a `1 x 1` grid the answer is `grid[0][0]`.

Constraints: 1 ≤ m, n ≤ 20, 0 ≤ grid[i][j] ≤ 1000, 0 ≤ k < min(m, n).""", turns,
 [[[[1, 5, 1], [2, 8, 1], [3, 3, 1]], 1],
  [[[0, 9, 9], [0, 9, 9], [0, 0, 0]], 1],
  [[[5, 1, 1], [1, 1, 1]], 0],
  [[[2, 7, 3], [1, 4, 5]], 1],
  [[[4, 1, 9], [3, 2, 5], [4, 8, 6]], 2],
  [[[1, 9], [3, 4]], 0],
  [[[7]], 0],
  [[[3, 0, 2, 6]], 0],
  [[[0] * 20 for _ in range(20)], 19]]
 + [tg_gen(ri(3, 10), ri(3, 10), 1000) for _ in range(3)]
 + [tg_gen(20, 20, 1000), [grid(20, 20, 0, 1000), 19]])

assert [turns([[2,7,3],[1,4,5]], 1), turns([[4,1,9],[3,2,5],[4,8,6]], 2), turns([[1,9],[3,4]], 0)] == [12, 20, -1]

dump(__file__)

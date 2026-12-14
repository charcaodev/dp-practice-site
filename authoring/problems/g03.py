from pk import *

def rsimple(n, m, base=0):
    """random simple undirected graph: n nodes, up to m distinct edges, labels base..base+n-1"""
    m = min(m, n * (n - 1) // 2); s = set()
    while len(s) < m:
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: s.add((min(a, b), max(a, b)))
    out = [[a + base, b + base] for a, b in s]; R.shuffle(out); return out

def rconn(n, extra, base=0):
    """random connected simple graph: a random tree plus extra edges"""
    perm = list(range(n)); R.shuffle(perm)
    s = set()
    for i in range(1, n):
        a, b = perm[ri(0, i - 1)], perm[i]; s.add((min(a, b), max(a, b)))
    tgt = min(n * (n - 1) // 2, len(s) + extra)
    while len(s) < tgt:
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: s.add((min(a, b), max(a, b)))
    out = [[a + base, b + base] if R.random() < .5 else [b + base, a + base] for a, b in s]
    R.shuffle(out); return out

# ---------------- 1782 Count Pairs Of Nodes ----------------
def cpairs(n, edges, queries):
    deg = [0] * (n + 1); sh = Counter()
    for u, v in edges:
        deg[u] += 1; deg[v] += 1; sh[(min(u, v), max(u, v))] += 1
    sd = sorted(deg[1:]); res = []
    for q in queries:
        i, j, c = 0, n - 1, 0
        while i < j:
            if sd[i] + sd[j] > q: c += j - i; j -= 1
            else: i += 1
        for (u, v), k in sh.items():
            if deg[u] + deg[v] > q and deg[u] + deg[v] - k <= q: c -= 1
        res.append(c)
    return res
def cpairs_b(n, edges, queries):
    res = []
    for q in queries:
        c = 0
        for a in range(1, n + 1):
            for b in range(a + 1, n + 1):
                c += sum(1 for u, v in edges if u in (a, b) or v in (a, b)) > q
        res.append(c)
    return res
def g1782(n, m, nq):
    e = []
    for _ in range(m):
        u, v = R.sample(range(1, n + 1), 2); e.append([u, v])
    return [n, e, [ri(0, m - 1) for _ in range(nq)]]
check(cpairs, cpairs_b, lambda: g1782(ri(2, 7), ri(1, 10), ri(1, 4)))
P(1782, "countPairs", [["n", "number"], ["edges", "number[][]"], ["queries", "number[]"]], "number[]",
"""An undirected graph has `n` nodes labeled `1` to `n`. Each `edges[i] = [u, v]` is an edge between `u` and `v`; the same pair may be joined by several edges, and there are no self-loops.

For two distinct nodes `a` and `b`, let `incident(a, b)` be the number of edges that touch `a` or `b` (an edge touching both counts once).

For each `queries[j]`, count the pairs `a < b` with `incident(a, b) > queries[j]`. Return the counts in query order.

Constraints: 2 ≤ n ≤ 2000, 1 ≤ edges.length ≤ 2000, 1 ≤ u, v ≤ n, u ≠ v, 1 ≤ queries.length ≤ 20, 0 ≤ queries[j] < edges.length.""",
 cpairs,
 [[4, [[1, 3], [3, 4], [1, 3], [2, 4]], [1, 2]],
  [3, [[1, 2], [1, 2], [1, 2]], [0, 2, 1]],
  [5, [[1, 5], [1, 5], [3, 4], [2, 5], [1, 3], [5, 1], [2, 3], [2, 5]], [1, 2, 3, 4, 5]],
  [2, [[1, 2]], [0]]] +
 [g1782(ri(5, 30), ri(5, 60), 5) for _ in range(4)] +
 [g1782(2000, 2000, 20), g1782(60, 2000, 20)])

# ---------------- 1791 Find Center of Star Graph ----------------
def center(edges):
    a, b = edges[0]
    return a if a in edges[1] else b
def center_b(edges):
    return Counter(x for e in edges for x in e).most_common(1)[0][0]
def g1791(n):
    c = ri(1, n); others = [x for x in range(1, n + 1) if x != c]; R.shuffle(others)
    return [[[c, o] if R.random() < .5 else [o, c] for o in others]]
check(center, center_b, lambda: g1791(ri(3, 10)))
P(1791, "findCenter", [["edges", "number[][]"]], "number",
"""An undirected star graph has `n` nodes labeled `1` to `n`: one center node is joined by an edge to every other node, and there are no other edges. You get its `n - 1` edges as `edges[i] = [u, v]` in arbitrary order. Return the center.

Constraints: 3 ≤ n ≤ 2000, edges.length = n - 1, the edges form a star.""", center,
 [[[[1, 2], [3, 2]]], [[[4, 1], [1, 2], [3, 1]]], [[[2, 5], [5, 3], [1, 5], [5, 4]]]] +
 [g1791(ri(3, 10)) for _ in range(4)] + [g1791(2000), g1791(1500)])

# ---------------- 2077 Paths in Maze That Lead to Same Room ----------------
def tri(n, corridors):
    adj = [set() for _ in range(n + 1)]
    for u, v in corridors: adj[u].add(v); adj[v].add(u)
    c = 0
    for u, v in corridors:
        a, b = min(u, v), max(u, v)
        c += sum(1 for w in adj[a] & adj[b] if w > b)
    return c
def tri_b(n, corridors):
    s = {(min(u, v), max(u, v)) for u, v in corridors}
    return sum(1 for a, b, c in combinations(range(1, n + 1), 3) if (a, b) in s and (b, c) in s and (a, c) in s)
check(tri, tri_b, lambda: (lambda n: [n, rsimple(n, ri(1, n * (n - 1) // 2), 1)])(ri(2, 8)))
P(2077, "numberOfPaths", [["n", "number"], ["corridors", "number[][]"]], "number",
"""A maze has `n` rooms labeled `1` to `n`. Each `corridors[i] = [u, v]` is a two-way corridor between rooms `u` and `v`; no corridor is listed twice and none joins a room to itself.

The *confusion score* of the maze is the number of distinct cycles of length 3, that is, the number of unordered sets of three rooms that are pairwise joined by corridors. Return it.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ corridors.length ≤ 2000, 1 ≤ u, v ≤ n, u ≠ v, no duplicate corridors.""", tri,
 [[5, [[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 3]]], [4, [[1, 2], [3, 4]]], [4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]]] +
 [(lambda n: [n, rsimple(n, ri(1, n * (n - 1) // 2), 1)])(ri(3, 12)) for _ in range(4)] +
 [[1000, rsimple(1000, 2000, 1)], [80, rsimple(80, 1500, 1)]])

# ---------------- 2242 Maximum Score of a Node Sequence ----------------
def seq4(scores, edges):
    n = len(scores); top = [[] for _ in range(n)]
    for u, v in edges:
        top[u].append(v); top[v].append(u)
    for i in range(n):
        top[i] = heapq.nlargest(3, top[i], key=lambda x: scores[x])
    best = -1
    for a, b in edges:
        for c in top[a]:
            if c == b: continue
            for d in top[b]:
                if d != a and d != c:
                    best = max(best, scores[a] + scores[b] + scores[c] + scores[d])
    return best
def seq4_b(scores, edges):
    s = {(u, v) for u, v in edges} | {(v, u) for u, v in edges}; best = -1
    for p in permutations(range(len(scores)), 4):
        if all((p[i], p[i + 1]) in s for i in range(3)): best = max(best, sum(scores[x] for x in p))
    return best
def g2242(n, m, hi):
    return [arr(n, 1, hi), rsimple(n, m)]
check(seq4, seq4_b, lambda: (lambda n: g2242(n, ri(1, n * (n - 1) // 2), 20))(ri(4, 7)))
P(2242, "maximumScore", [["scores", "number[]"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes labeled `0` to `n - 1`, where `n = scores.length`; node `i` has score `scores[i]`. Each `edges[i] = [u, v]` is an edge; there are no duplicate edges or self-loops.

A valid sequence is four distinct nodes `p0, p1, p2, p3` such that each consecutive pair is joined by an edge. Its score is the sum of the four node scores. Return the largest score of a valid sequence, or `-1` if none exists.

Constraints: 4 ≤ n ≤ 1000, 1 ≤ scores[i] ≤ 10⁸, 1 ≤ edges.length ≤ 1500, no duplicate edges or self-loops.""", seq4,
 [[[3, 7, 1, 6, 2], [[0, 1], [1, 2], [2, 3], [3, 4], [0, 4], [1, 3]]],
  [[4, 6, 5, 3], [[0, 1], [0, 2], [0, 3]]],
  [[1, 1, 1, 1], [[0, 1], [1, 2], [2, 3]]],
  [[4, 4, 4, 4, 4], [[0, 1], [0, 2], [0, 3], [0, 4]]]] +
 [(lambda n: g2242(n, ri(3, 15), 100))(ri(5, 10)) for _ in range(3)] +
 [g2242(1000, 1500, 10**8), g2242(200, 1200, 10**8)])

# ---------------- 2285 Maximum Total Importance of Roads ----------------
def imp(n, roads):
    deg = [0] * n
    for u, v in roads: deg[u] += 1; deg[v] += 1
    return sum(d * (i + 1) for i, d in enumerate(sorted(deg)))
def imp_b(n, roads):
    return max(sum(p[u] + p[v] for u, v in roads) for p in permutations(range(1, n + 1)))
check(imp, imp_b, lambda: (lambda n: [n, rsimple(n, ri(1, n * (n - 1) // 2))])(ri(2, 6)))
P(2285, "maximumImportance", [["n", "number"], ["roads", "number[][]"]], "number",
"""There are `n` cities labeled `0` to `n - 1`, and each `roads[i] = [u, v]` is a two-way road between two different cities; no road is listed twice.

Assign each city a distinct integer value from `1` to `n` (every value used exactly once). The importance of a road is the sum of the values of its two cities. Return the largest possible total importance over all roads.

Constraints: 2 ≤ n ≤ 2000, 1 ≤ roads.length ≤ 1500, u ≠ v, no duplicate roads.""", imp,
 [[4, [[0, 1], [1, 2], [1, 3]]], [5, [[0, 4], [1, 2], [2, 4], [4, 3]]], [2, [[0, 1]]]] +
 [(lambda n: [n, rsimple(n, ri(1, n * (n - 1) // 2))])(ri(3, 15)) for _ in range(4)] +
 [[2000, rsimple(2000, 1500)], [100, rsimple(100, 1200)]])

# ---------------- 2374 Node With Highest Edge Score ----------------
def escore(edges):
    sc = [0] * len(edges)
    for i, t in enumerate(edges): sc[t] += i
    return sc.index(max(sc))
def escore_b(edges):
    n = len(edges); best = None
    for v in range(n):
        s = sum(i for i in range(n) if edges[i] == v)
        if best is None or s > best[0]: best = (s, v)
    return best[1]
def g2374(n):
    return [[R.choice([j for j in range(n) if j != i]) for i in range(n)]]
check(escore, escore_b, lambda: g2374(ri(2, 9)))
P(2374, "edgeScore", [["edges", "number[]"]], "number",
"""A directed graph has `n` nodes labeled `0` to `n - 1`, and every node has exactly one outgoing edge: node `i` points to `edges[i]`.

The edge score of a node `v` is the sum of the labels of all nodes `i` with `edges[i] = v`. Return the node with the largest edge score; if several tie, return the smallest label.

Constraints: 2 ≤ n ≤ 3000, 0 ≤ edges[i] < n, edges[i] ≠ i.""", escore,
 [[[3, 3, 0, 0, 2]], [[1, 2, 0]], [[1, 0]]] +
 [g2374(ri(3, 12)) for _ in range(4)] + [[[(i + 1) % 3000 for i in range(3000)]], g2374(3000)])

# ---------------- 2497 Maximum Star Sum of a Graph ----------------
def star(vals, edges, k):
    nb = [[] for _ in vals]
    for u, v in edges: nb[u].append(vals[v]); nb[v].append(vals[u])
    best = -10**18
    for i, x in enumerate(vals):
        best = max(best, x + sum(y for y in heapq.nlargest(k, nb[i]) if y > 0))
    return best
def star_b(vals, edges, k):
    n = len(vals); best = -10**18
    for c in range(n):
        ns = [v if u == c else u for u, v in edges if c in (u, v)]
        for r in range(0, min(k, len(ns)) + 1):
            for s in combinations(ns, r): best = max(best, vals[c] + sum(vals[x] for x in s))
    return best
def g2497(n, m, k, lo=-10, hi=10):
    return [arr(n, lo, hi), rsimple(n, m), k]
check(star, star_b, lambda: (lambda n: g2497(n, ri(0, n * (n - 1) // 2), ri(0, n - 1)))(ri(1, 7)))
P(2497, "maxStarSum", [["vals", "number[]"], ["edges", "number[][]"], ["k", "number"]], "number",
"""An undirected graph has `n` nodes labeled `0` to `n - 1`, where node `i` has value `vals[i]`. Each `edges[i] = [u, v]` is an edge; there are no duplicate edges or self-loops.

A star is a center node together with some (possibly zero) of its neighbors. Its star sum is the sum of the values of the center and the chosen neighbors. Return the largest star sum of a star that uses at most `k` neighbors.

Constraints: 1 ≤ n ≤ 1000, -10⁴ ≤ vals[i] ≤ 10⁴, 0 ≤ edges.length ≤ 1200, 0 ≤ k ≤ n - 1.""", star,
 [[[2, -4, 5, 1, 3], [[0, 1], [0, 2], [0, 3], [2, 4]], 2],
  [[-5], [], 0],
  [[-3, -2, 7, 1], [[0, 1], [0, 2], [0, 3]], 1],
  [[-1, -2, -3], [[0, 1], [1, 2]], 2]] +
 [(lambda n: g2497(n, ri(0, 20), ri(0, n - 1)))(ri(2, 10)) for _ in range(3)] +
 [g2497(1000, 1200, 3, -10**4, 10**4), g2497(100, 1200, 50, -10**4, 10**4)])

# ---------------- 2508 Add Edges to Make Degrees of All Nodes Even ----------------
def evdeg(n, edges):
    adj = [set() for _ in range(n + 1)]
    for u, v in edges: adj[u].add(v); adj[v].add(u)
    odd = [i for i in range(1, n + 1) if len(adj[i]) % 2]
    if not odd: return True
    if len(odd) == 2:
        a, b = odd
        if b not in adj[a]: return True
        return any(c not in adj[a] and c not in adj[b] for c in range(1, n + 1) if c != a and c != b)
    if len(odd) == 4:
        a, b, c, d = odd
        for (p, q), (r, s) in (((a, b), (c, d)), ((a, c), (b, d)), ((a, d), (b, c))):
            if q not in adj[p] and s not in adj[r]: return True
    return False
def evdeg_b(n, edges):
    s = {(min(u, v), max(u, v)) for u, v in edges}
    cand = [e for e in combinations(range(1, n + 1), 2) if e not in s]
    for r in range(3):
        for add in combinations(cand, r):
            deg = [0] * (n + 1)
            for u, v in list(s) + list(add): deg[u] += 1; deg[v] += 1
            if all(d % 2 == 0 for d in deg): return True
    return False
check(evdeg, evdeg_b, lambda: (lambda n: [n, rsimple(n, ri(0, n * (n - 1) // 2), 1)])(ri(3, 7)), 300)
P(2508, "isPossible", [["n", "number"], ["edges", "number[][]"]], "boolean",
"""An undirected graph has `n` nodes labeled `1` to `n`, with edges `edges[i] = [u, v]`; there are no duplicate edges or self-loops.

You may add at most two new edges. A new edge must join two different nodes that are not already joined. Return `true` if you can make the degree of every node even, otherwise `false`.

Constraints: 3 ≤ n ≤ 1500, 0 ≤ edges.length ≤ 1500, 1 ≤ u, v ≤ n, u ≠ v, no duplicate edges.""", evdeg,
 [[4, [[1, 2], [2, 3]]],
  [4, [[1, 2], [1, 3], [1, 4], [2, 3]]],
  [5, [[1, 2], [3, 4]]],
  [4, [[1, 2], [1, 3], [1, 4]]],
  [3, [[1, 2]]], [3, []], [4, [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]],
  [5, [[1, 2], [1, 3], [1, 4], [1, 5], [2, 3], [2, 4], [2, 5], [3, 4], [3, 5]]],
  [6, [[1, 2], [3, 4], [5, 6]]],
  [1500, [[1, 2], [1, 3]] + [[i, i + 1] for i in range(4, 1499)]],
  [1500, rsimple(1500, 1500, 1)]] +
 [(lambda n: [n, rsimple(n, ri(0, 10), 1)])(ri(4, 8)) for _ in range(4)])

# ---------------- maze helpers ----------------
DIRS = {"d": (1, 0), "l": (0, -1), "r": (0, 1), "u": (-1, 0)}
def roll(maze, r, c, dr, dc, hole=None):
    m, n = len(maze), len(maze[0]); d = 0
    while 0 <= r + dr < m and 0 <= c + dc < n and maze[r + dr][c + dc] == 0:
        r += dr; c += dc; d += 1
        if hole is not None and (r, c) == hole: break
    return r, c, d
def rmaze(m, n, p=0.3):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
    empt = [(i, j) for i in range(m) for j in range(n) if g[i][j] == 0]
    while len(empt) < 2:
        i, j = ri(0, m - 1), ri(0, n - 1); g[i][j] = 0
        empt = [(i, j) for i in range(m) for j in range(n) if g[i][j] == 0]
    a, b = R.sample(empt, 2)
    return [g, list(a), list(b)]

# ---------------- 499 The Maze III ----------------
def maze3(maze, ball, hole):
    """greedy: shortest distance to hole from every cell, then pick the smallest letter on a shortest route"""
    m, n = len(maze), len(maze[0]); H = tuple(hole)
    radj = defaultdict(list); out = {}
    for i in range(m):
        for j in range(n):
            if maze[i][j] or (i, j) == H: continue
            out[(i, j)] = []
            for ch, (dr, dc) in DIRS.items():
                r, c, d = roll(maze, i, j, dr, dc, H)
                if d: out[(i, j)].append((ch, (r, c), d)); radj[(r, c)].append(((i, j), d))
    dist = {H: 0}; pq = [(0, H)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v, w in radj[u]:
            if d + w < dist.get(v, 10**18): dist[v] = d + w; heapq.heappush(pq, (d + w, v))
    u = tuple(ball)
    if u not in dist: return "impossible"
    s = []
    while u != H:
        for ch, v, d in out[u]:          # letters in increasing order
            if v in dist and d + dist[v] == dist[u]:
                s.append(ch); u = v; break
    return "".join(s)
def maze3_b(maze, ball, hole):
    H = tuple(hole); best = {tuple(ball): (0, "")}; pq = [(0, "", tuple(ball))]
    while pq:
        d, p, u = heapq.heappop(pq)
        if u == H: return p
        if best.get(u) != (d, p): continue
        for ch, (dr, dc) in DIRS.items():
            r, c, w = roll(maze, u[0], u[1], dr, dc, H)
            if w and (d + w, p + ch) < best.get((r, c), (10**18, "")):
                best[(r, c)] = (d + w, p + ch); heapq.heappush(pq, (d + w, p + ch, (r, c)))
    return "impossible"
check(maze3, maze3_b, lambda: rmaze(ri(1, 6), ri(2, 6)), 400)
P(499, "findShortestWay", [["maze", "number[][]"], ["ball", "number[]"], ["hole", "number[]"]], "string",
"""A ball sits in a maze given as a grid of `0` (empty) and `1` (wall); everything outside the grid is wall. The ball can be pushed up (`u`), down (`d`), left (`l`) or right (`r`); it then rolls in that direction until the next cell is a wall, and only then can it be pushed again. A push that moves the ball zero cells is not allowed. If the ball rolls onto the hole, it drops in immediately and stops.

The distance of a route is the number of cells the ball moves over (the start cell not counted, the hole counted). Return the string of pushes that gets the ball from `ball = [row, col]` into `hole = [row, col]` with the smallest distance; among routes with that distance return the lexicographically smallest string. Return `"impossible"` if the ball cannot reach the hole.

Constraints: 1 ≤ rows, cols ≤ 30, rows × cols ≥ 2, maze[i][j] is 0 or 1, ball and hole are different empty cells.""", maze3,
 [[[[0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]], [3, 0], [0, 1]],
  [[[0, 1, 0], [0, 1, 0], [0, 0, 0]], [0, 0], [1, 2]],
  [[[0, 0, 0], [0, 1, 0], [0, 0, 0]], [0, 0], [2, 2]],
  [[[0, 0]], [0, 0], [0, 1]]] +
 [rmaze(ri(3, 8), ri(3, 8)) for _ in range(4)] +
 [rmaze(30, 30, 0.25), rmaze(30, 30, 0.1)])

# ---------------- 505 The Maze II ----------------
def maze2(maze, start, destination):
    m, n = len(maze), len(maze[0]); S, D = tuple(start), tuple(destination)
    dist = {S: 0}; pq = [(0, S)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == D: return d
        if d > dist[u]: continue
        for dr, dc in DIRS.values():
            r, c, w = roll(maze, u[0], u[1], dr, dc)
            if w and d + w < dist.get((r, c), 10**18):
                dist[(r, c)] = d + w; heapq.heappush(pq, (d + w, (r, c)))
    return -1
def maze2_b(maze, start, destination):
    dist = {tuple(start): 0}; changed = True
    while changed:
        changed = False
        for u, d in list(dist.items()):
            for dr, dc in DIRS.values():
                r, c, w = roll(maze, u[0], u[1], dr, dc)
                if w and d + w < dist.get((r, c), 10**18): dist[(r, c)] = d + w; changed = True
    return dist.get(tuple(destination), -1)
check(maze2, maze2_b, lambda: rmaze(ri(1, 6), ri(2, 6)), 400)
P(505, "shortestDistance", [["maze", "number[][]"], ["start", "number[]"], ["destination", "number[]"]], "number",
"""A ball sits in a maze given as a grid of `0` (empty) and `1` (wall); everything outside the grid is wall. The ball can be pushed up, down, left or right; it then rolls in that direction until the next cell is a wall, and only then can it be pushed again.

The distance travelled is the number of cells the ball moves over (the start cell not counted). Return the shortest distance for the ball to start at `start = [row, col]` and come to rest at `destination = [row, col]`, or `-1` if it cannot stop there.

Constraints: 1 ≤ rows, cols ≤ 30, rows × cols ≥ 2, maze[i][j] is 0 or 1, start and destination are different empty cells.""", maze2,
 [[[[0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]], [3, 0], [0, 2]],
  [[[0, 0, 0, 1], [1, 0, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]], [3, 0], [1, 1]],
  [[[0, 0, 0], [0, 1, 0], [0, 0, 0]], [0, 0], [2, 2]],
  [[[0, 0, 0]], [0, 0], [0, 1]]] +
 [rmaze(ri(3, 8), ri(3, 8)) for _ in range(4)] +
 [rmaze(30, 30, 0.25), rmaze(30, 30, 0.1)])

# ---------------- 743 Network Delay Time ----------------
def ndelay(times, n, k):
    adj = defaultdict(list)
    for u, v, w in times: adj[u].append((v, w))
    dist = {}; pq = [(0, k)]
    while pq:
        d, u = heapq.heappop(pq)
        if u in dist: continue
        dist[u] = d
        for v, w in adj[u]:
            if v not in dist: heapq.heappush(pq, (d + w, v))
    return max(dist.values()) if len(dist) == n else -1
def ndelay_b(times, n, k):
    INF = 10**18; d = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(n + 1): d[i][i] = 0
    for u, v, w in times: d[u][v] = min(d[u][v], w)
    for x in range(1, n + 1):
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if d[i][x] + d[x][j] < d[i][j]: d[i][j] = d[i][x] + d[x][j]
    r = max(d[k][1:]); return -1 if r >= INF else r
def g743(n, m, hi):
    s = set()
    m = min(m, n * (n - 1))
    while len(s) < m:
        u, v = ri(1, n), ri(1, n)
        if u != v: s.add((u, v))
    return [[[u, v, ri(0, hi)] for u, v in s], n, ri(1, n)]
check(ndelay, ndelay_b, lambda: (lambda n: g743(n, ri(1, n * (n - 1)), 10))(ri(2, 6)))
P(743, "networkDelayTime", [["times", "number[][]"], ["n", "number"], ["k", "number"]], "number",
"""A network has `n` nodes labeled `1` to `n`. Each `times[i] = [u, v, w]` is a directed link: a signal sent from `u` reaches `v` after `w` time units. No ordered pair `(u, v)` appears twice.

A signal is sent from node `k` at time 0 and travels along every link. Return the time at which the last node receives it, or `-1` if some node never does.

Constraints: 1 ≤ n ≤ 100, 1 ≤ k ≤ n, 1 ≤ times.length ≤ 2000, u ≠ v, 0 ≤ w ≤ 100.""", ndelay,
 [[[[1, 2, 3], [1, 3, 7], [2, 3, 2], [3, 4, 1]], 4, 1], [[[2, 1, 4]], 3, 2], [[[1, 2, 5], [1, 3, 1], [3, 2, 2]], 3, 1]] +
 [(lambda n: g743(n, ri(n, 3 * n), 20))(ri(2, 10)) for _ in range(4)] +
 [[[[i, i + 1, 100] for i in range(1, 100)], 100, 1], g743(100, 2000, 100), g743(100, 300, 100)])

# ---------------- 882 Reachable Nodes In Subdivided Graph ----------------
def subdiv(edges, maxMoves, n):
    adj = defaultdict(list)
    for u, v, c in edges: adj[u].append((v, c + 1)); adj[v].append((u, c + 1))
    dist = {}; pq = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if u in dist: continue
        dist[u] = d
        for v, w in adj[u]:
            if v not in dist and d + w <= maxMoves: heapq.heappush(pq, (d + w, v))
    res = len(dist)
    for u, v, c in edges:
        a = max(0, maxMoves - dist[u]) if u in dist else 0
        b = max(0, maxMoves - dist[v]) if v in dist else 0
        res += min(c, a + b)
    return res
def subdiv_b(edges, maxMoves, n):
    adj = defaultdict(list); nxt = n
    for u, v, c in edges:
        chain = [u] + list(range(nxt, nxt + c)) + [v]; nxt += c
        for a, b in zip(chain, chain[1:]): adj[a].append(b); adj[b].append(a)
    seen = {0}; q = deque([(0, 0)])
    while q:
        u, d = q.popleft()
        if d == maxMoves: continue
        for v in adj[u]:
            if v not in seen: seen.add(v); q.append((v, d + 1))
    return len(seen)
def g882(n, m, cmax, mv):
    e = rsimple(n, m)
    return [[[u, v, ri(0, cmax)] for u, v in e], mv, n]
check(subdiv, subdiv_b, lambda: (lambda n: g882(n, ri(0, n * (n - 1) // 2), 4, ri(0, 10)))(ri(1, 6)), 300)
P(882, "reachableNodes", [["edges", "number[][]"], ["maxMoves", "number"], ["n", "number"]], "number",
"""An undirected graph has `n` nodes labeled `0` to `n - 1`. Each `edges[i] = [u, v, cnt]` is an edge that gets subdivided: it is replaced by a path from `u` to `v` through `cnt` new nodes (so `cnt + 1` edges; `cnt = 0` leaves the edge as it is). There are no duplicate edges or self-loops.

In the new graph, a node is reachable if its distance from node `0` is at most `maxMoves` (each edge has length 1). Return the number of reachable nodes, counting both original and new ones.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1200, 0 ≤ cnt ≤ 10⁴, 0 ≤ maxMoves ≤ 10⁹.""", subdiv,
 [[[[0, 1, 2], [1, 2, 1]], 4, 3],
  [[[0, 1, 5], [0, 2, 0]], 3, 3],
  [[[1, 2, 4], [2, 3, 1]], 9, 4],
  [[], 5, 1], [[[0, 1, 3]], 0, 2]] +
 [(lambda n: g882(n, ri(1, 15), 10, ri(0, 30)))(ri(3, 8)) for _ in range(3)] +
 [g882(1000, 1200, 10**4, 30000), g882(300, 1000, 100, 10**9)])

# ---------------- 1514 Path with Maximum Probability ----------------
def maxprob(n, edges, succProb, start, end):
    adj = defaultdict(list)
    for (u, v), p in zip(edges, succProb): adj[u].append((v, p)); adj[v].append((u, p))
    best = [0.0] * n; best[start] = 1.0; pq = [(-1.0, start)]
    while pq:
        p, u = heapq.heappop(pq); p = -p
        if u == end: return round(p, 9)
        if p < best[u]: continue
        for v, q in adj[u]:
            if p * q > best[v]: best[v] = p * q; heapq.heappush(pq, (-p * q, v))
    return 0.0
def maxprob_b(n, edges, succProb, start, end):
    best = [0.0] * n; best[start] = 1.0
    for _ in range(n):
        for (u, v), p in zip(edges, succProb):
            if best[u] * p > best[v]: best[v] = best[u] * p
            if best[v] * p > best[u]: best[u] = best[v] * p
    return round(best[end], 9)
def g1514(n, m):
    e = rsimple(n, m); a, b = R.sample(range(n), 2)
    return [n, e, [ri(0, 100) / 100 for _ in e], a, b]
for _ in range(300):
    a = (lambda n: g1514(n, ri(0, n * (n - 1) // 2)))(ri(2, 7))
    assert abs(maxprob(*a) - maxprob_b(*a)) < 1e-8, a
P(1514, "maxProbability", [["n", "number"], ["edges", "number[][]"], ["succProb", "number[]"], ["start", "number"], ["end", "number"]], "number",
"""An undirected graph has `n` nodes labeled `0` to `n - 1`. Edge `edges[i] = [u, v]` is traversed successfully with probability `succProb[i]`; there are no duplicate edges or self-loops.

The success probability of a path is the product of the probabilities of its edges. Return the largest success probability of a path from `start` to `end`, or `0` if no path exists. Answers within 10⁻⁵ of the correct value are accepted.

Constraints: 2 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1200, 0 ≤ succProb[i] ≤ 1, start ≠ end.""", maxprob,
 [[3, [[0, 1], [1, 2], [0, 2]], [0.9, 0.8, 0.7], 0, 2],
  [3, [[0, 1], [1, 2], [0, 2]], [0.5, 0.4, 0.25], 0, 2],
  [4, [[0, 1], [2, 3]], [0.5, 0.5], 0, 3],
  [2, [], [], 1, 0], [4, [[0, 1], [1, 2], [2, 3]], [1, 1, 1], 3, 0]] +
 [(lambda n: g1514(n, ri(1, 15)))(ri(3, 8)) for _ in range(3)] +
 [g1514(1000, 1200), g1514(200, 1000)], cmp="float")

dump(__file__)

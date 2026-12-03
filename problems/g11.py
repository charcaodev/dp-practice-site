from pk import *

INF = float("inf")

def rconn(n, extra, lo, hi):
    """random connected undirected weighted graph on 0..n-1"""
    es = [[ri(0, i - 1), i, ri(lo, hi)] for i in range(1, n)]
    for _ in range(extra):
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v: es.append([u, v, ri(lo, hi)])
    p = list(range(n)); R.shuffle(p)
    es = [[p[u], p[v], w] for u, v, w in es]; R.shuffle(es)
    return es

def rgraph(n, m, lo, hi):
    """random (maybe disconnected) undirected weighted graph, no self loops"""
    es = []
    for _ in range(m):
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v: es.append([u, v, ri(lo, hi)])
    return es

def rtreeE(n):
    es = [[ri(0, i - 1), i] for i in range(1, n)]
    p = list(range(n)); R.shuffle(p)
    es = [[p[u], p[v]] for u, v in es]; R.shuffle(es)
    return es

# ---------------- 2924 Find Champion II ----------------
def champ(n, edges):
    indeg = [0] * n
    for u, v in edges: indeg[v] += 1
    z = [i for i in range(n) if indeg[i] == 0]
    return z[0] if len(z) == 1 else -1
def champ_b(n, edges):
    reach = [[False] * n for _ in range(n)]
    for u, v in edges: reach[u][v] = True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]: reach[i][j] = True
    c = [a for a in range(n) if not any(reach[b][a] for b in range(n))]
    return c[0] if len(c) == 1 else -1
def rdag(n, p):
    perm = list(range(n)); R.shuffle(perm)
    es = [[perm[i], perm[j]] for i in range(n) for j in range(i + 1, n) if R.random() < p]
    R.shuffle(es); return es
def rdag_m(n, m):
    perm = list(range(n)); R.shuffle(perm); s = set()
    while len(s) < m:
        i, j = sorted(R.sample(range(n), 2)); s.add((perm[i], perm[j]))
    es = [list(e) for e in s]; R.shuffle(es); return es
check(champ, champ_b, lambda: (lambda n: [n, rdag(n, R.random())])(ri(1, 7)))
P(2924, "findChampion", [["n", "number"], ["edges", "number[][]"]], "number",
"""There are `n` teams numbered `0` to `n - 1`. Each `edges[i] = [u, v]` is a directed edge saying team `u` is stronger than team `v`. Strength is transitive: if `a` is stronger than `b` and `b` is stronger than `c`, then `a` is stronger than `c`. The edges form a directed acyclic graph.

A team is the champion if no other team is stronger than it. Return the champion if exactly one team qualifies, otherwise return `-1`.

Constraints: 1 ≤ n ≤ 100, 0 ≤ edges.length ≤ n·(n - 1)/2, 0 ≤ u, v < n, u ≠ v, no repeated edges, the graph has no cycles.""", champ,
 [[3, [[0, 1], [1, 2]]], [4, [[0, 2], [1, 3], [1, 2]]], [1, []], [2, []], [2, [[1, 0]]],
  [5, [[2, 0], [2, 1], [2, 3], [3, 4]]]] +
 [(lambda n: [n, rdag(n, R.random() * 0.3)])(ri(5, 30)) for _ in range(3)] +
 [[100, [[0, i] for i in range(1, 100)]], [100, rdag_m(100, 300)], [100, rdag(100, 0.2)]])

# ---------------- 2959 Number of Possible Sets of Closing Branches ----------------
def closing(n, maxDistance, roads):
    W = [[INF] * n for _ in range(n)]
    for u, v, w in roads:
        if w < W[u][v]: W[u][v] = W[v][u] = w
    cnt = 0
    for mask in range(1 << n):
        nodes = [i for i in range(n) if mask >> i & 1]
        d = {i: {j: (0 if i == j else W[i][j]) for j in nodes} for i in nodes}
        for k in nodes:
            dk = d[k]
            for i in nodes:
                di = d[i]; dik = di[k]
                if dik == INF: continue
                for j in nodes:
                    t = dik + dk[j]
                    if t < di[j]: di[j] = t
        if all(d[i][j] <= maxDistance for i in nodes for j in nodes): cnt += 1
    return cnt
def closing_b(n, maxDistance, roads):
    cnt = 0
    for mask in range(1 << n):
        nodes = [i for i in range(n) if mask >> i & 1]
        ok = True
        for s in nodes:     # Bellman-Ford from each kept node
            dist = {i: INF for i in nodes}; dist[s] = 0
            for _ in range(len(nodes)):
                for u, v, w in roads:
                    if u in dist and v in dist:
                        if dist[u] + w < dist[v]: dist[v] = dist[u] + w
                        if dist[v] + w < dist[u]: dist[u] = dist[v] + w
            if any(x > maxDistance for x in dist.values()): ok = False; break
        cnt += ok
    return cnt
check(closing, closing_b, lambda: (lambda n: [n, ri(1, 12), rgraph(n, ri(0, 8), 1, 6)])(ri(1, 5)), 150)
P(2959, "numberOfSets", [["n", "number"], ["maxDistance", "number"], ["roads", "number[][]"]], "number",
"""A company has `n` branches numbered `0` to `n - 1`, connected by undirected roads: `roads[i] = [u, v, w]` is a road of length `w` between `u` and `v`. Several roads may join the same pair of branches.

The company may close any set of branches (possibly none, possibly all). After closing, the roads touching a closed branch can no longer be used. The remaining branches must satisfy: for every two remaining branches, the shortest distance between them using only roads between remaining branches is at most `maxDistance`.

Return how many sets of closed branches satisfy this. (Keeping zero or one branch always satisfies it.)

Constraints: 1 ≤ n ≤ 10, 1 ≤ maxDistance ≤ 10⁵, 0 ≤ roads.length ≤ 1000, 0 ≤ u, v < n, u ≠ v, 1 ≤ w ≤ 1000.""", closing,
 [[3, 5, [[0, 1, 2], [1, 2, 10], [0, 2, 10]]], [3, 5, [[0, 1, 20], [0, 1, 10], [1, 2, 2], [0, 2, 2]]], [1, 10, []],
  [4, 1, []], [2, 3, [[0, 1, 3], [0, 1, 4]]], [5, 100000, rconn(5, 4, 1, 1000)]] +
 [(lambda n: [n, ri(5, 40), rgraph(n, ri(n, 3 * n), 1, 20)])(ri(4, 8)) for _ in range(3)] +
 [[10, ri(40, 80), rconn(10, 30, 1, 30)], [10, 1000, rgraph(10, 1000, 100, 1000)]])

# ---------------- 2976 Minimum Cost to Convert String I ----------------
def convcost(source, target, original, changed, cost):
    d = [[0 if i == j else INF for j in range(26)] for i in range(26)]
    for a, b, c in zip(original, changed, cost):
        a, b = ord(a) - 97, ord(b) - 97
        if c < d[a][b]: d[a][b] = c
    for k in range(26):
        dk = d[k]
        for i in range(26):
            di = d[i]; x = di[k]
            if x == INF: continue
            for j in range(26):
                if x + dk[j] < di[j]: di[j] = x + dk[j]
    t = 0
    for a, b in zip(source, target):
        c = d[ord(a) - 97][ord(b) - 97]
        if c == INF: return -1
        t += c
    return t
def convcost_b(source, target, original, changed, cost):
    def dij(s):
        dist = {s: 0}; pq = [(0, s)]
        while pq:
            dd, u = heapq.heappop(pq)
            if dd > dist[u]: continue
            for a, b, c in zip(original, changed, cost):
                if a == u and dd + c < dist.get(b, INF):
                    dist[b] = dd + c; heapq.heappush(pq, (dist[b], b))
        return dist
    t = 0
    for a, b in zip(source, target):
        c = dij(a).get(b, INF)
        if c == INF: return -1
        t += c
    return t
def gconv(L, m, abc, hi):
    o, c = [], []
    for _ in range(m):
        x, y = R.sample(abc, 2); o.append(x); c.append(y)
    return [word(L, abc), word(L, abc), o, c, arr(m, 1, hi)]
check(convcost, convcost_b, lambda: gconv(ri(1, 5), ri(1, 8), "abcde", 10))
P(2976, "minimumCost", [["source", "string"], ["target", "string"], ["original", "string[]"], ["changed", "string[]"], ["cost", "number[]"]], "number",
"""You are given two strings `source` and `target` of equal length, made of lowercase letters, and three arrays of equal length `original`, `changed` (single lowercase letters) and `cost`.

In one operation you may pick any position of the current string holding the letter `original[j]` and replace it with `changed[j]`, paying `cost[j]`. Rules may be used any number of times, at any position.

Return the minimum total cost to turn `source` into `target`, or `-1` if it cannot be done.

Constraints: 1 ≤ source.length = target.length ≤ 3000, 1 ≤ original.length = changed.length = cost.length ≤ 1000, original[j] ≠ changed[j], 1 ≤ cost[j] ≤ 10⁶.""", convcost,
 [["abcd", "acbe", ["a", "b", "c", "c", "e", "d"], ["b", "c", "b", "e", "b", "e"], [2, 5, 5, 1, 2, 20]],
  ["aaaa", "bbbb", ["a", "c"], ["c", "b"], [1, 2]],
  ["abc", "abd", ["a"], ["e"], [10000]],
  ["z", "z", ["a"], ["b"], [1]],
  ["ab", "ba", ["a", "b", "a"], ["b", "a", "b"], [5, 3, 2]]] +
 [gconv(ri(5, 30), ri(3, 30), "abcdefgh", 100) for _ in range(3)] +
 [gconv(3000, 1000, "abcdefghijklmnopqrstuvwxyz", 10**6), gconv(3000, 60, "abcdefghij", 10**6)])

# ---------------- 3015 / 3017 Count the Number of Houses at a Certain Distance ----------------
def houses_bfs(n, x, y):
    adj = [[] for _ in range(n + 1)]
    for i in range(1, n): adj[i].append(i + 1); adj[i + 1].append(i)
    if x != y: adj[x].append(y); adj[y].append(x)
    res = [0] * n
    for s in range(1, n + 1):
        d = [-1] * (n + 1); d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if d[v] < 0: d[v] = d[u] + 1; q.append(v)
        for t in range(1, n + 1):
            if t != s: res[d[t] - 1] += 1
    return res
def houses_fast(n, x, y):
    if x > y: x, y = y, x
    diff = [0] * (2 * n + 5)
    def add(lo, hi):
        if lo <= hi: diff[lo] += 1; diff[hi + 1] -= 1
    if y - x <= 1:
        for i in range(1, n + 1): add(1, i - 1); add(1, n - i)
    else:
        L = y - x + 1; lenA = L // 2; lenB = (L - 1) // 2   # arms of cycle seen from one cycle node
        def tail(i, x, y):   # i < x, houses mirrored so the tail is on the left
            a, b = x - 1, n - y; p = x - i
            add(1, i - 1); add(1, p)
            add(p + 1, p + lenA); add(p + 1, p + lenB)
            add(p + 2, p + 1 + b)
        for i in range(1, x): tail(i, x, y)
        for i in range(y + 1, n + 1): tail(n + 1 - i, n + 1 - y, n + 1 - x)
        for i in range(x, y + 1):
            c = i - x; dx = min(c, L - c); dy = min(L - 1 - c, c + 1)
            add(1, lenA); add(1, lenB)
            add(dx + 1, dx + x - 1); add(dy + 1, dy + n - y)
    res = []; cur = 0
    for k in range(1, n + 1): cur += diff[k]; res.append(cur)
    return res
check(houses_fast, houses_bfs, lambda: (lambda n: [n, ri(1, n), ri(1, n)])(ri(2, 14)), 400)
HTXT = """There are `n` houses numbered `1` to `n` along a street. For every `1 ≤ i < n` a road of length 1 joins house `i` and house `i + 1`. One more road of length 1 joins house `x` and house `y` (if `x = y` it adds nothing). Roads can be used in both directions.

For every `k` from `1` to `n`, count the ordered pairs of distinct houses `(a, b)` whose shortest distance is exactly `k`. Return these counts as an array `result` of length `n`, where `result[k - 1]` is the count for `k`.

"""
P(3015, "countOfPairs", [["n", "number"], ["x", "number"], ["y", "number"]], "number[]",
 HTXT + "Constraints: 2 ≤ n ≤ 100, 1 ≤ x, y ≤ n.", houses_bfs,
 [[3, 1, 3], [5, 2, 4], [4, 1, 1], [2, 1, 2], [2, 2, 2], [6, 5, 1], [100, 1, 100], [100, 30, 70], [100, 99, 3]] +
 [(lambda n: [n, ri(1, n), ri(1, n)])(ri(5, 60)) for _ in range(3)])
P(3017, "countOfPairs", [["n", "number"], ["x", "number"], ["y", "number"]], "number[]",
 HTXT + "Constraints: 2 ≤ n ≤ 3000, 1 ≤ x, y ≤ n.", houses_fast,
 [[3, 1, 3], [5, 2, 4], [4, 1, 1], [2, 1, 2], [2, 2, 2], [6, 5, 1], [3000, 1, 3000], [3000, 1000, 1500], [2500, 2400, 7]] +
 [(lambda n: [n, ri(1, n), ri(1, n)])(ri(5, 300)) for _ in range(3)])

# ---------------- 3108 Minimum Cost Walk in Weighted Graph ----------------
def walk(n, edges, query):
    p = list(range(n))
    def f(a):
        while p[a] != a: p[a] = p[p[a]]; a = p[a]
        return a
    for u, v, w in edges: p[f(u)] = f(v)
    andv = {}
    for u, v, w in edges:
        r = f(u); andv[r] = andv.get(r, w) & w
    out = []
    for s, t in query:
        a, b = f(s), f(t)
        out.append(andv[a] if a == b else -1)
    return out
def walk_b(n, edges, query):
    out = []
    for s, t in query:     # BFS over (node, and-so-far), states start after first edge
        seen = set(); q = deque()
        for u, v, w in edges:
            for a, b in ((u, v), (v, u)):
                if a == s and (b, w) not in seen: seen.add((b, w)); q.append((b, w))
        while q:
            u, c = q.popleft()
            for a, b, w in edges:
                for x, y in ((a, b), (b, a)):
                    if x == u and (y, c & w) not in seen: seen.add((y, c & w)); q.append((y, c & w))
        vals = [c for node, c in seen if node == t]
        out.append(min(vals) if vals else -1)
    return out
def gwalk(n, m, hi, q):
    es = rgraph(n, m, 0, hi)
    return [n, es, [R.sample(range(n), 2) for _ in range(q)]]
check(walk, walk_b, lambda: gwalk(ri(2, 6), ri(0, 6), 15, ri(1, 4)), 150)
P(3108, "minimumCost", [["n", "number"], ["edges", "number[][]"], ["query", "number[][]"]], "number[]",
"""An undirected weighted graph has `n` nodes numbered `0` to `n - 1`; `edges[i] = [u, v, w]` joins `u` and `v` with weight `w`.

A walk is a sequence of edges where each edge starts at the node the previous one ended at; nodes and edges may repeat. The cost of a walk is the bitwise AND of the weights of all edges in it (counted once each, repeats do not change the AND).

For each `query[i] = [s, t]`, return the minimum cost of a walk from `s` to `t`, or `-1` if no walk exists. Return the answers as an array.

Constraints: 2 ≤ n ≤ 300, 0 ≤ edges.length ≤ 600, 0 ≤ u, v < n, u ≠ v, 0 ≤ w ≤ 10⁵, 1 ≤ query.length ≤ 300, s ≠ t.""", walk,
 [[5, [[0, 1, 7], [1, 3, 7], [1, 2, 1]], [[0, 3], [3, 4]]], [3, [[0, 2, 7], [0, 1, 15], [1, 2, 6], [1, 2, 1]], [[1, 2]]],
  [4, [[0, 1, 12], [2, 3, 5]], [[0, 1], [1, 0], [2, 3], [0, 3]]], [2, [], [[0, 1]]], [2, [[0, 1, 0]], [[1, 0]]]] +
 [gwalk(ri(4, 20), ri(2, 25), 63, 6) for _ in range(3)] +
 [gwalk(300, 500, 10**5, 300), gwalk(300, 600, 10**5, 200)])

# ---------------- 3112 Minimum Time to Visit Disappearing Nodes ----------------
def disappear_ref(n, edges, disappear):
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    dist = [INF] * n; dist[0] = 0; pq = [(0, 0)]
    while pq:
        d, u = heapq.heappop(pq)
        if d > dist[u]: continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v] and nd < disappear[v]: dist[v] = nd; heapq.heappush(pq, (nd, v))
    return [-1 if d == INF else d for d in dist]
def disappear_b(n, edges, disappear):
    dist = [INF] * n; dist[0] = 0
    for _ in range(n + 1):
        for u, v, w in edges:
            for a, b in ((u, v), (v, u)):
                if dist[a] + w < dist[b] and dist[a] + w < disappear[b]: dist[b] = dist[a] + w
    return [-1 if d == INF else d for d in dist]
def gdis(n, m, hi, dhi, conn=True):
    es = rconn(n, m, 1, hi) if conn else rgraph(n, m, 1, hi)
    return [n, es, arr(n, 1, dhi)]
check(disappear_ref, disappear_b, lambda: gdis(ri(1, 7), ri(0, 6), 6, 15, R.random() < .5), 200)
P(3112, "minimumTime", [["n", "number"], ["edges", "number[][]"], ["disappear", "number[]"]], "number[]",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`; `edges[i] = [u, v, length]` is an edge taking `length` units of time to traverse. There may be several edges between the same pair of nodes.

You start at node `0` at time `0`. Node `i` disappears at time `disappear[i]`: from that moment on you cannot be at it, so you may only arrive at node `i` at a time strictly less than `disappear[i]`.

Return an array `answer` where `answer[i]` is the earliest time you can reach node `i`, or `-1` if it cannot be reached.

Constraints: 1 ≤ n ≤ 800, 0 ≤ edges.length ≤ 1000, 0 ≤ u, v < n, u ≠ v, 1 ≤ length ≤ 10⁵, 1 ≤ disappear[i] ≤ 10⁵.""", disappear_ref,
 [[3, [[0, 1, 2], [1, 2, 1], [0, 2, 4]], [1, 1, 5]], [3, [[0, 1, 2], [1, 2, 1], [0, 2, 4]], [1, 3, 5]],
  [4, [[0, 1, 1], [2, 3, 1]], [5, 5, 5, 5]], [1, [], [1]], [2, [[0, 1, 5], [0, 1, 3]], [1, 4]]] +
 [gdis(ri(5, 20), ri(0, 20), 10, 40, R.random() < .7) for _ in range(3)] +
 [gdis(800, 200, 1000, 10**5), gdis(300, 400, 10**5, 10**5, False)])

# ---------------- 3123 Find Edges in Shortest Paths ----------------
def spedges(n, edges):
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    def dij(s):
        d = [INF] * n; d[s] = 0; pq = [(0, s)]
        while pq:
            x, u = heapq.heappop(pq)
            if x > d[u]: continue
            for v, w in adj[u]:
                if x + w < d[v]: d[v] = x + w; heapq.heappush(pq, (d[v], v))
        return d
    a, b = dij(0), dij(n - 1); D = a[n - 1]
    if D == INF: return [False] * len(edges)
    return [a[u] + w + b[v] == D or a[v] + w + b[u] == D for u, v, w in edges]
def spedges_b(n, edges):
    paths = []
    def dfs(u, seen, used, length):
        if u == n - 1: paths.append((length, set(used))); return
        for i, (x, y, w) in enumerate(edges):
            for a, b in ((x, y), (y, x)):
                if a == u and b not in seen:
                    seen.add(b); used.append(i); dfs(b, seen, used, length + w); used.pop(); seen.discard(b)
    dfs(0, {0}, [], 0)
    if not paths: return [False] * len(edges)
    D = min(p[0] for p in paths)
    on = set().union(*[p[1] for p in paths if p[0] == D])
    return [i in on for i in range(len(edges))]
def gsp(n, m, hi, conn=True):
    return [n, rconn(n, m, 1, hi) if conn else rgraph(n, m, 1, hi)]
check(spedges, spedges_b, lambda: gsp(ri(2, 6), ri(0, 5), 4, R.random() < .7), 200)
P(3123, "findAnswer", [["n", "number"], ["edges", "number[][]"]], "boolean[]",
"""An undirected weighted graph has `n` nodes numbered `0` to `n - 1`; `edges[i] = [u, v, w]` joins `u` and `v` with weight `w`. The graph may be disconnected.

Return a boolean array `answer` of the same length as `edges`, where `answer[i]` is `true` if edge `i` lies on at least one shortest path from node `0` to node `n - 1`. If node `n - 1` cannot be reached from node `0`, every entry is `false`.

Constraints: 2 ≤ n ≤ 800, 1 ≤ edges.length ≤ 1100, 0 ≤ u, v < n, u ≠ v, 1 ≤ w ≤ 10⁵.""", spedges,
 [[5, [[0, 1, 2], [1, 4, 3], [0, 2, 1], [2, 4, 4], [2, 3, 1], [3, 4, 1]]], [3, [[0, 1, 1], [1, 2, 1], [0, 2, 3]]],
  [4, [[0, 1, 1], [2, 3, 1]]], [2, [[0, 1, 7]]], [3, [[0, 2, 2], [0, 1, 1], [1, 2, 1], [0, 2, 5]]]] +
 [gsp(ri(5, 20), ri(3, 20), 3) for _ in range(3)] +
 [gsp(800, 300, 5), [400, rgraph(400, 600, 1, 10**5)]])

# ---------------- 3203 Find Minimum Diameter After Merging Two Trees ----------------
def mdiam(edges1, edges2):
    def diam(es):
        n = len(es) + 1; adj = [[] for _ in range(n)]
        for u, v in es: adj[u].append(v); adj[v].append(u)
        def bfs(s):
            d = [-1] * n; d[s] = 0; q = deque([s])
            while q:
                u = q.popleft()
                for v in adj[u]:
                    if d[v] < 0: d[v] = d[u] + 1; q.append(v)
            m = max(range(n), key=lambda i: d[i]); return m, d[m]
        return bfs(bfs(0)[0])[1]
    a, b = diam(edges1), diam(edges2)
    return max(a, b, (a + 1) // 2 + (b + 1) // 2 + 1)
def mdiam_b(edges1, edges2):
    n, m = len(edges1) + 1, len(edges2) + 1; best = INF
    for i in range(n):
        for j in range(m):
            es = [list(e) for e in edges1] + [[u + n, v + n] for u, v in edges2] + [[i, j + n]]
            N = n + m; d = [[INF] * N for _ in range(N)]
            for k in range(N): d[k][k] = 0
            for u, v in es: d[u][v] = d[v][u] = 1
            for k in range(N):
                for x in range(N):
                    for y in range(N):
                        if d[x][k] + d[k][y] < d[x][y]: d[x][y] = d[x][k] + d[k][y]
            best = min(best, max(max(r) for r in d))
    return best
check(mdiam, mdiam_b, lambda: [rtreeE(ri(1, 5)), rtreeE(ri(1, 5))], 120)
def chain(n): return [[i, i + 1] for i in range(n - 1)]
P(3203, "minimumDiameterAfterMerge", [["edges1", "number[][]"], ["edges2", "number[][]"]], "number",
"""You are given two undirected trees. The first has `n` nodes numbered `0` to `n - 1` and edge list `edges1` (length `n - 1`); the second has `m` nodes numbered `0` to `m - 1` and edge list `edges2` (length `m - 1`).

Connect them into one tree by adding exactly one edge between some node of the first tree and some node of the second. Return the smallest possible diameter of the resulting tree, where the diameter is the number of edges on the longest path between any two nodes.

Constraints: 1 ≤ n, m ≤ 1200, edges1 and edges2 each describe a valid tree.""", mdiam,
 [[[[0, 1], [0, 2], [0, 3]], [[0, 1]]], [chain(5), chain(4)], [[], []], [[], chain(6)],
  [[[0, 1], [0, 2], [0, 3], [2, 4], [2, 5], [3, 6], [2, 7]], [[0, 1], [0, 2], [0, 3], [2, 4], [2, 5], [3, 6], [2, 7]]]] +
 [[rtreeE(ri(2, 15)), rtreeE(ri(2, 15))] for _ in range(3)] +
 [[rtreeE(1200), rtreeE(1000)], [chain(600), [[0, i] for i in range(1, 400)]]])

# ---------------- 3243 / 3244 Shortest Distance After Road Addition Queries ----------------
def roads_bfs(n, queries):
    adj = [[i + 1] for i in range(n - 1)] + [[]]; out = []
    for u, v in queries:
        adj[u].append(v)
        d = [-1] * n; d[0] = 0; q = deque([0])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if d[y] < 0: d[y] = d[x] + 1; q.append(y)
        out.append(d[n - 1])
    return out
def roads_dp(n, queries):
    radj = [[] for _ in range(n)]; out = []
    for u, v in queries:
        radj[v].append(u)
        d = [0] * n
        for i in range(1, n): d[i] = min([d[i - 1]] + [d[j] for j in radj[i]]) + 1
        out.append(d[n - 1])
    return out
def roads_fast(n, queries):
    nxt = list(range(1, n + 1)); alive = [True] * n; cnt = n - 1; out = []
    for u, v in queries:
        if alive[u] and nxt[u] < v:
            j = nxt[u]
            while j < v: alive[j] = False; cnt -= 1; j = nxt[j]
            nxt[u] = v
        out.append(cnt)
    return out
def gq_any(n, q):
    s = set()
    while len(s) < q:
        u = ri(0, n - 3); v = ri(u + 2, n - 1); s.add((u, v))
    out = [list(e) for e in s]; R.shuffle(out); return out
def gq_nc(n, q, tries=None):
    ivs = []; s = set()
    for _ in range(tries or 4 * q):
        if len(ivs) >= q: break
        u = ri(0, n - 3); v = ri(u + 2, min(n - 1, u + 2 + R.choice([2, 10, n])))
        if (u, v) in s: continue
        if any(a < u < b < v or u < a < v < b for a, b in ivs): continue
        ivs.append((u, v)); s.add((u, v))
    out = [list(e) for e in ivs]; R.shuffle(out); return out
check(roads_bfs, roads_dp, lambda: (lambda n: [n, gq_any(n, ri(1, min(6, (n - 1) * (n - 2) // 2)))])(ri(3, 9)), 200)
check(roads_fast, roads_bfs, lambda: (lambda n: [n, gq_nc(n, ri(1, 6))])(ri(3, 12)), 300)
RTXT = """There are `n` cities numbered `0` to `n - 1`. Initially there is a one-way road from city `i` to city `i + 1` for every `0 ≤ i < n - 1`.

Each `queries[i] = [u, v]` adds a new one-way road from `u` to `v`, with `u < v` and `v - u > 1`. After each query, find the length (number of roads) of the shortest path from city `0` to city `n - 1`. Return these lengths as an array, one per query.

"""
P(3243, "shortestDistanceAfterQueries", [["n", "number"], ["queries", "number[][]"]], "number[]",
 RTXT + "Constraints: 3 ≤ n ≤ 500, 1 ≤ queries.length ≤ 500, no road is added twice.", roads_bfs,
 [[5, [[2, 4], [0, 2], [0, 4]]], [4, [[0, 3], [0, 2]]], [6, [[1, 3], [2, 5], [0, 2]]], [3, [[0, 2]]],
  [7, [[3, 6], [0, 4], [1, 5]]]] +
 [(lambda n: [n, gq_any(n, ri(3, 12))])(ri(6, 20)) for _ in range(3)] +
 [[500, gq_any(500, 300)], [300, gq_any(300, 400)]])
P(3244, "shortestDistanceAfterQueries", [["n", "number"], ["queries", "number[][]"]], "number[]",
 RTXT + "The queries never cross: there are no two queries `[a, b]` and `[c, d]` with `a < c < b < d`.\n\n"
 "Constraints: 3 ≤ n ≤ 10⁵, 1 ≤ queries.length ≤ 1000, no road is added twice.", roads_fast,
 [[5, [[2, 4], [0, 2], [0, 4]]], [4, [[0, 3], [0, 2]]], [8, [[1, 3], [4, 6], [0, 7], [2, 5]]], [3, [[0, 2]]],
  [6, [[0, 5]]]] +
 [(lambda n: [n, gq_nc(n, ri(3, 12))])(ri(6, 30)) for _ in range(3)] +
 [[100000, gq_nc(100000, 1000)], [100000, [[i, i + 2] for i in range(0, 1200, 2)] + [[0, 99999]]]])

# ---------------- 3286 Find a Safe Walk Through a Grid ----------------
def safewalk(grid, health):
    m, n = len(grid), len(grid[0])
    d = [[INF] * n for _ in range(m)]; d[0][0] = grid[0][0]; dq = deque([(0, 0)])
    while dq:
        r, c = dq.popleft()
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n:
                nd = d[r][c] + grid[nr][nc]
                if nd < d[nr][nc]:
                    d[nr][nc] = nd
                    if grid[nr][nc]: dq.append((nr, nc))
                    else: dq.appendleft((nr, nc))
    return d[m - 1][n - 1] < health
def safewalk_b(grid, health):
    m, n = len(grid), len(grid[0])
    h0 = health - grid[0][0]
    if h0 < 1: return False
    seen = {(0, 0, h0)}; q = deque(seen)
    while q:
        r, c, h = q.popleft()
        if (r, c) == (m - 1, n - 1): return True
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n:
                nh = h - grid[nr][nc]
                if nh >= 1 and (nr, nc, nh) not in seen: seen.add((nr, nc, nh)); q.append((nr, nc, nh))
    return False
def gsw(m, n, p):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
    return [g, ri(1, m + n)]
check(safewalk, safewalk_b, lambda: (lambda m, n: gsw(m, n, R.random()) if m * n >= 2 else gsw(1, 2, .5))(ri(1, 5), ri(1, 5)), 300)
P(3286, "findSafeWalk", [["grid", "number[][]"], ["health", "number"]], "boolean",
"""You are given an `m x n` binary grid and an integer `health`. You start at the top-left cell `(0, 0)` and want to reach the bottom-right cell `(m - 1, n - 1)`, moving one step at a time up, down, left or right within the grid.

Every cell you are on that holds `1` (including the start and the final cell) lowers your health by 1. Your health must stay positive the whole time.

Return `true` if you can reach the final cell with health at least 1, otherwise `false`.

Constraints: 1 ≤ m, n ≤ 50, 2 ≤ m·n, grid[i][j] is 0 or 1, 1 ≤ health ≤ m + n.""", safewalk,
 [[[[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]], 1], [[[0, 1, 1], [1, 1, 0], [1, 1, 0]], 3],
  [[[1, 1, 1], [1, 0, 1], [1, 1, 1]], 5], [[[1, 1]], 2], [[[1, 0]], 1], [[[0], [0]], 1]] +
 [gsw(ri(3, 10), ri(3, 10), R.random()) for _ in range(3)] +
 [gsw(50, 50, 0.5), [[[0] * 50 for _ in range(50)], 1], gsw(50, 50, 0.3)])

dump(__file__)

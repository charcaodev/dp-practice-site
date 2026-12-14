from pk import *

# ---------------- 1584 Min Cost to Connect All Points ----------------
def mincost(points):
    n = len(points); INF = float("inf")
    d = [INF] * n; d[0] = 0; used = [False] * n; tot = 0
    for _ in range(n):
        u = -1; best = INF
        for i in range(n):
            if not used[i] and d[i] < best: best = d[i]; u = i
        used[u] = True; tot += best; ux, uy = points[u]
        for i in range(n):
            if not used[i]:
                c = abs(points[i][0] - ux) + abs(points[i][1] - uy)
                if c < d[i]: d[i] = c
    return tot
def mincost_b(points):   # Kruskal over all pairs
    n = len(points); p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    es = sorted((abs(a[0] - b[0]) + abs(a[1] - b[1]), i, j) for (i, a), (j, b) in combinations(enumerate(points), 2))
    tot = 0
    for c, i, j in es:
        a, b = f(i), f(j)
        if a != b: p[a] = b; tot += c
    return tot
def pts(n, lo, hi):
    s = set()
    while len(s) < n: s.add((ri(lo, hi), ri(lo, hi)))
    return [list(x) for x in s]
check(mincost, mincost_b, lambda: [pts(ri(1, 8), -10, 10)], 300)
assert mincost([[0, 0], [3, 0], [3, 4]]) == 7
P(1584, "minCostConnectPoints", [["points", "number[][]"]], "number",
"""You are given `n` distinct points on a plane, `points[i] = [x, y]`. Joining two points `[a, b]` and `[c, d]` costs their Manhattan distance `|a - c| + |b - d|`.

Return the minimum total cost of joins needed so that every pair of points is connected by some chain of joins.

Constraints: 1 ≤ n ≤ 400, -10⁶ ≤ x, y ≤ 10⁶, all points are distinct.""", mincost,
 [[[[0, 0], [3, 0], [3, 4]]], [[[1, 1], [-2, 5], [4, -1], [0, 0]]], [[[7, 7]]],
  [[[0, 0], [1, 1]]], [[[-1000000, -1000000], [1000000, 1000000]]], [[[i, 0] for i in range(10)]]] +
 [[pts(ri(5, 30), -50, 50)] for _ in range(4)] + [[pts(400, -10**6, 10**6)], [pts(300, 0, 20)]])

# ---------------- 3528 Unit Conversion I ----------------
def unitconv(conversions):
    n = len(conversions) + 1; g = [[] for _ in range(n)]
    for s, t, f in conversions: g[s].append((t, f))
    res = [0] * n; res[0] = 1; st = [0]
    while st:
        u = st.pop()
        for v, f in g[u]: res[v] = res[u] * f % MOD; st.append(v)
    return res
def unitconv_b(conversions):
    n = len(conversions) + 1; par = {t: (s, f) for s, t, f in conversions}; out = []
    for i in range(n):
        x = 1; c = i
        while c != 0: s, f = par[c]; x *= f; c = s
        out.append(x % MOD)
    return out
def gconv(n, hi):
    lab = list(range(1, n)); R.shuffle(lab); lab = [0] + lab
    e = [[lab[ri(0, i - 1)], lab[i], ri(1, hi)] for i in range(1, n)]
    R.shuffle(e); return e
check(unitconv, unitconv_b, lambda: [gconv(ri(2, 9), ri(1, 10**9))], 300)
assert unitconv([[0, 1, 2], [1, 2, 3]]) == [1, 2, 6]
assert unitconv([[0, 1, 2], [0, 2, 3], [1, 3, 4], [1, 4, 5], [2, 5, 2], [4, 6, 3], [5, 7, 4]]) == [1, 2, 3, 8, 10, 6, 30, 24]
P(3528, "baseUnitConversions", [["conversions", "number[][]"]], "number[]",
"""There are `n` kinds of units, numbered `0` to `n - 1`. You get `n - 1` rules `conversions[i] = [source, target, factor]`, each saying that one unit of kind `source` equals `factor` units of kind `target`. Starting from kind `0` and applying rules forward, every kind can be reached in exactly one way.

Return an array whose `i`-th entry is how many units of kind `i` equal one unit of kind `0`, modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 1000, conversions.length = n - 1, 0 ≤ source, target ≤ n - 1, 1 ≤ factor ≤ 10⁹; the rules form a tree directed away from kind 0.""", unitconv,
 [[[[0, 1, 4], [1, 2, 5]]], [[[0, 2, 3], [0, 1, 2], [2, 3, 10]]], [[[0, 1, 1]]],
  [[[0, 1, 2], [0, 2, 3], [1, 3, 4], [1, 4, 5], [2, 5, 2], [4, 6, 3], [5, 7, 4]]], [[[0, 1, 2], [1, 2, 3]]],
  [[[i, i + 1, 10**9] for i in range(30)]]] +
 [[gconv(ri(3, 20), ri(1, 100))] for _ in range(3)] + [[gconv(700, 10**9)], [[[0, i, 10**9 - i] for i in range(1, 500)]]])

# ---------------- 3532 Path Existence Queries in a Graph I ----------------
def pathq(n, nums, maxDiff, queries):
    comp = [0] * n
    for i in range(1, n): comp[i] = comp[i - 1] + (nums[i] - nums[i - 1] > maxDiff)
    return [comp[u] == comp[v] for u, v in queries]
def pathq_b(n, nums, maxDiff, queries):
    out = []
    for u, v in queries:
        seen = {u}; dq = deque([u])
        while dq:
            x = dq.popleft()
            for y in range(n):
                if y not in seen and abs(nums[x] - nums[y]) <= maxDiff: seen.add(y); dq.append(y)
        out.append(v in seen)
    return out
def gpq(n, hi, md, q):
    return [n, sorted(arr(n, 0, hi)), md, [[ri(0, n - 1), ri(0, n - 1)] for _ in range(q)]]
check(pathq, pathq_b, lambda: gpq(ri(1, 8), ri(0, 20), ri(0, 5), ri(1, 6)), 300)
assert pathq(2, [1, 3], 1, [[0, 0], [0, 1]]) == [True, False]
assert pathq(4, [2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]) == [False, False, True, True]
P(3532, "pathExistenceQueries", [["n", "number"], ["nums", "number[]"], ["maxDiff", "number"], ["queries", "number[][]"]], "boolean[]",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`. Node `i` carries the value `nums[i]`, and `nums` is sorted in non-decreasing order. Nodes `i` and `j` are joined by an edge exactly when `|nums[i] - nums[j]| ≤ maxDiff`.

For each query `[u, v]`, report whether some path connects `u` and `v` (a node is always connected to itself).

Constraints: 1 ≤ n ≤ 1000, 0 ≤ nums[i] ≤ 10⁵, nums is non-decreasing, 0 ≤ maxDiff ≤ 10⁵, 1 ≤ queries.length ≤ 1000, 0 ≤ u, v ≤ n - 1.""", pathq,
 [[3, [1, 2, 6], 2, [[0, 1], [1, 2], [2, 2]]], [5, [0, 3, 3, 4, 9], 1, [[1, 3], [0, 1], [3, 4], [2, 1]]], [1, [7], 0, [[0, 0]]],
  [2, [1, 3], 1, [[0, 0], [0, 1]]], [4, [2, 5, 6, 8], 2, [[0, 1], [0, 2], [1, 3], [2, 3]]],
  [4, [5, 5, 5, 5], 0, [[0, 3], [1, 2]]], [3, [0, 50000, 100000], 100000, [[0, 2]]]] +
 [gpq(ri(5, 20), 40, ri(0, 4), 8) for _ in range(3)] + [gpq(1000, 100000, 150, 700), gpq(600, 100000, 0, 500)])

# ---------------- 3547 Maximum Sum of Edge Values in a Graph ----------------
def maxscore(n, edges):
    dq = deque()
    for v in range(n, 0, -1):
        if (n - v) % 2: dq.appendleft(v)
        else: dq.append(v)
    a = list(dq); s = sum(a[i] * a[i + 1] for i in range(n - 1))
    if len(edges) == n: s += a[0] * a[-1]
    return s
def maxscore_b(n, edges):
    best = 0
    for p in permutations(range(1, n + 1)):
        best = max(best, sum(p[u] * p[v] for u, v in edges))
    return best
def gcyc(n, cyc):
    lab = list(range(n)); R.shuffle(lab)
    e = [[lab[i], lab[i + 1]] for i in range(n - 1)]
    if cyc and n >= 3: e.append([lab[-1], lab[0]])
    e = [x if R.random() < .5 else x[::-1] for x in e]; R.shuffle(e); return [n, e]
for n_ in range(2, 9):
    for c_ in (False, True):
        for _ in range(3):
            a_ = gcyc(n_, c_); assert maxscore(*a_) == maxscore_b(*a_), a_
assert maxscore(4, [[0, 1], [1, 2], [2, 3]]) == 23
assert maxscore(6, [[0, 3], [4, 5], [2, 0], [1, 3], [2, 4], [1, 5]]) == 82
P(3547, "maxScore", [["n", "number"], ["edges", "number[][]"]], "number",
"""A connected undirected graph has `n` nodes numbered `0` to `n - 1` and edges `edges[i] = [a, b]`. Every node has at most two neighbours, so the graph is either a single path or a single cycle.

Write the numbers `1, 2, ..., n` on the nodes, each number on exactly one node. An edge is worth the product of the two numbers on its ends, and the score is the sum of all edge values. Return the largest score you can get.

Constraints: 2 ≤ n ≤ 1500, n - 1 ≤ edges.length ≤ n, no self-loops or repeated edges, the graph is connected and every node has degree at most 2.""", maxscore,
 [[3, [[0, 1], [1, 2]]], [4, [[0, 1], [1, 2], [2, 3], [3, 0]]], [5, [[2, 0], [0, 4], [4, 1], [1, 3]]],
  [2, [[0, 1]]], [3, [[0, 1], [1, 2], [2, 0]]], [4, [[0, 1], [1, 2], [2, 3]]], [6, [[0, 3], [4, 5], [2, 0], [1, 3], [2, 4], [1, 5]]]] +
 [gcyc(ri(5, 30), R.random() < .5) for _ in range(3)] + [gcyc(1500, True), gcyc(1200, False)])

# ---------------- 3594 Minimum Time to Transport All Individuals ----------------
def crossing(n, k, m, time, mul, brute=False):
    full = (1 << n) - 1; INF = float("inf")
    def moves(mask, st):   # (cost, newmask, newstage) from state where `mask` people still at camp
        out = []
        idx = [i for i in range(n) if mask >> i & 1]
        for sz in range(1, min(k, len(idx)) + 1):
            for grp in combinations(idx, sz):
                d = max(time[i] for i in grp) * mul[st]
                s2 = (st + int(math.floor(d)) % m) % m
                nm = mask
                for i in grp: nm ^= 1 << i
                if nm == 0: out.append((d, 0, s2)); continue
                for r in range(n):
                    if not nm >> r & 1:
                        rt = time[r] * mul[s2]
                        out.append((d + rt, nm | 1 << r, (s2 + int(math.floor(rt)) % m) % m))
        return out
    if not brute:   # half-step states: (cost, camp mask, stage, boat at far side?)
        groups = {}
        def grps(mask):
            if mask not in groups:
                idx = [i for i in range(n) if mask >> i & 1]; g = []
                for sz in range(1, min(k, len(idx)) + 1):
                    for grp in combinations(idx, sz):
                        b = 0
                        for i in grp: b |= 1 << i
                        g.append((max(time[i] for i in grp), b))
                groups[mask] = g
            return groups[mask]
        dist = {(full, 0, 0): 0.0}; pq = [(0.0, full, 0, 0)]
        while pq:
            c, mask, st, far = heapq.heappop(pq)
            if c > dist[(mask, st, far)]: continue
            if mask == 0: return round(c, 9)
            if far:
                for r in range(n):
                    if not mask >> r & 1:
                        rt = time[r] * mul[st]; key = (mask | 1 << r, (st + int(rt) % m) % m, 0)
                        if c + rt < dist.get(key, INF): dist[key] = c + rt; heapq.heappush(pq, (c + rt,) + key)
            else:
                ms = mul[st]
                for t, b in grps(mask):
                    d = t * ms; key = (mask ^ b, (st + int(d) % m) % m, 1)
                    if c + d < dist.get(key, INF): dist[key] = c + d; heapq.heappush(pq, (c + d,) + key)
        return -1.0
    dist = {(full, 0): 0.0}; changed = True
    while changed:
        changed = False
        for (mask, st), c in list(dist.items()):
            if mask == 0: continue
            for w, nm, s2 in moves(mask, st):
                if c + w < dist.get((nm, s2), INF) - 1e-12: dist[(nm, s2)] = c + w; changed = True
    ends = [c for (mask, st), c in dist.items() if mask == 0]
    return round(min(ends), 9) if ends else -1.0
def river(n, k, m, time, mul): return crossing(n, k, m, time, mul)
def gcross(n, k, m):
    return [n, k, m, arr(n, 1, 100), [round(R.uniform(0.5, 2.0), 2) for _ in range(m)]]
for _ in range(150):
    a_ = gcross(ri(1, 5), ri(1, 4), ri(1, 5))
    x_, y_ = crossing(*a_), crossing(*a_, brute=True)
    assert abs(x_ - y_) < 1e-6, (a_, x_, y_)
assert crossing(1, 1, 2, [5], [1.0, 1.3]) == 5.0
assert abs(crossing(3, 2, 3, [2, 5, 8], [1.0, 1.5, 0.75]) - 14.5) < 1e-9
assert crossing(2, 1, 2, [10, 10], [2.0, 2.0]) == -1.0
P(3594, "minTime", [["n", "number"], ["k", "number"], ["m", "number"], ["time", "number[]"], ["mul", "number[]"]], "number",
"""`n` people at a camp must all cross a river in one boat that holds at most `k` people. Person `i` has rowing strength `time[i]`. The trip conditions cycle through `m` stages `0` to `m - 1`; the current stage starts at `0`.

A crossing works like this. A group of people currently at the camp (at least one, at most `k`) takes the boat to the other side, which takes `d = max(time of the group) * mul[j]`, where `j` is the current stage. The stage then advances by `floor(d) % m` (wrapping modulo `m`). If anyone is still at the camp, exactly one person on the far side must row the boat back alone; with `r` the person and `j` the stage at that moment, this takes `t = time[r] * mul[j]`, and the stage advances by `floor(t) % m`. Times add up.

Return the minimum total time to get everyone across, or `-1` if it cannot be done. Answers within 10⁻⁵ are accepted.

Constraints: 1 ≤ n ≤ 12, 1 ≤ k ≤ 5, 1 ≤ m ≤ 5, 1 ≤ time[i] ≤ 100, 0.5 ≤ mul[j] ≤ 2.0.""", river,
 [[2, 2, 2, [4, 9], [1.0, 0.5]], [3, 2, 2, [3, 6, 4], [1.5, 1.0]], [2, 1, 1, [1, 1], [1.0]],
  [1, 1, 2, [5], [1.0, 1.3]], [3, 2, 3, [2, 5, 8], [1.0, 1.5, 0.75]], [2, 1, 2, [10, 10], [2.0, 2.0]],
  [1, 5, 5, [100], [2.0, 0.5, 1.0, 1.0, 1.0]], [5, 5, 3, [7, 7, 7, 7, 7], [0.5, 1.75, 1.2]]] +
 [gcross(ri(3, 7), ri(2, 4), ri(1, 5)) for _ in range(3)] + [gcross(12, 2, 5), gcross(10, 4, 5), gcross(9, 5, 5)], cmp="float")

# ---------------- 3600 Maximize Spanning Tree Stability with Upgrades ----------------
def stab(n, edges, k):
    def ok(x):
        p = list(range(n))
        def f(a):
            while p[a] != a: p[a] = p[p[a]]; a = p[a]
            return a
        comps = n
        for u, v, s, mu in edges:
            if mu:
                if s < x: return False
                a, b = f(u), f(v)
                if a == b: return False
                p[a] = b; comps -= 1
        for u, v, s, mu in edges:
            if not mu and s >= x:
                a, b = f(u), f(v)
                if a != b: p[a] = b; comps -= 1
        up = 0
        for u, v, s, mu in edges:
            if not mu and s < x <= 2 * s:
                a, b = f(u), f(v)
                if a != b: p[a] = b; comps -= 1; up += 1
        return comps == 1 and up <= k
    lo, hi = 0, 2 * max(s for _, _, s, _ in edges)   # ok(0) iff a valid tree exists
    if not ok(0): return -1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def stab_b(n, edges, k):
    best = -1
    for sub in combinations(range(len(edges)), n - 1):
        if any(e[3] and i not in sub for i, e in enumerate(edges)): continue
        p = list(range(n))
        def f(a):
            while p[a] != a: a = p[a]
            return a
        good = True
        for i in sub:
            a, b = f(edges[i][0]), f(edges[i][1])
            if a == b: good = False; break
            p[a] = b
        if not good: continue
        must = [edges[i][2] for i in sub if edges[i][3]]
        opt = sorted(edges[i][2] for i in sub if not edges[i][3])
        opt = [2 * s for s in opt[:k]] + opt[k:]
        best = max(best, min(must + opt))
    return best
def gstab(n, m, hi, pm):
    allp = list(combinations(range(n), 2)); R.shuffle(allp)
    return [n, [[u, v, ri(1, hi), int(R.random() < pm)] for u, v in allp[:m]], ri(0, n)]
def gstab_big(n, extra, hi):
    e = {}
    for i in range(1, n): e[(ri(0, i - 1), i)] = 1
    while len(e) < n - 1 + extra:
        u, v = sorted(R.sample(range(n), 2))
        e.setdefault((u, v), 0)
    must = [x for x in e if e[x]]; R.shuffle(must); keep = set(must[: n // 10])
    return [n, [[u, v, ri(1, hi), int((u, v) in keep)] for (u, v) in e], ri(0, n // 3)]
check(stab, stab_b, lambda: (lambda n: gstab(n, ri(1, n * (n - 1) // 2), 20, .25))(ri(2, 6)), 400)
assert stab(3, [[0, 1, 2, 1], [1, 2, 3, 0]], 1) == 2
assert stab(3, [[0, 1, 4, 0], [1, 2, 3, 0], [0, 2, 1, 0]], 2) == 6
assert stab(3, [[0, 1, 1, 1], [1, 2, 1, 1], [2, 0, 1, 1]], 0) == -1
P(3600, "maxStability", [["n", "number"], ["edges", "number[][]"], ["k", "number"]], "number",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`. Each `edges[i] = [u, v, s, must]` joins `u` and `v` with strength `s`. If `must = 1` the edge has to be part of your spanning tree and cannot be upgraded; if `must = 0` it is optional.

You may perform at most `k` upgrades; an upgrade doubles the strength of one optional edge that you put in the tree, and each edge can be upgraded at most once. The stability of a spanning tree is the smallest strength among its edges after upgrades.

Return the maximum stability of a spanning tree that contains every mandatory edge, or `-1` if no such tree exists (for example, the graph is disconnected or the mandatory edges form a cycle).

Constraints: 2 ≤ n ≤ 1000, 1 ≤ edges.length ≤ 1500, 0 ≤ u, v ≤ n - 1, u ≠ v, no repeated edges, 1 ≤ s ≤ 10⁵, must ∈ {0, 1}, 0 ≤ k ≤ n.""", stab,
 [[3, [[0, 1, 5, 0], [1, 2, 3, 0], [0, 2, 4, 1]], 1], [4, [[0, 1, 6, 0], [1, 2, 2, 0], [2, 3, 7, 0], [0, 3, 1, 0]], 0],
  [3, [[0, 1, 8, 1], [1, 2, 8, 1], [0, 2, 9, 1]], 3],
  [3, [[0, 1, 2, 1], [1, 2, 3, 0]], 1], [3, [[0, 1, 4, 0], [1, 2, 3, 0], [0, 2, 1, 0]], 2],
  [3, [[0, 1, 1, 1], [1, 2, 1, 1], [2, 0, 1, 1]], 0], [4, [[0, 1, 5, 0], [2, 3, 5, 0]], 4], [2, [[0, 1, 100000, 0]], 2]] +
 [gstab(ri(4, 9), ri(4, 15), 30, .2) for _ in range(3)] + [gstab_big(800, 400, 100000), gstab_big(500, 300, 50)])

# ---------------- 3604 Minimum Time to Reach Destination in Directed Graph ----------------
def reach(n, edges):
    g = [[] for _ in range(n)]
    for u, v, s, e in edges: g[u].append((v, s, e))
    INF = float("inf"); d = [INF] * n; d[0] = 0; pq = [(0, 0)]
    while pq:
        t, u = heapq.heappop(pq)
        if t > d[u]: continue
        if u == n - 1: return t
        for v, s, e in g[u]:
            if t <= e:
                nt = max(t, s) + 1
                if nt < d[v]: d[v] = nt; heapq.heappush(pq, (nt, v))
    return -1
def reach_b(n, edges):   # simulate time step by step
    at = {0}; T = max([e for _, _, _, e in edges], default=0) + 2
    for t in range(T + 1):
        if n - 1 in at: return t
        nxt = set(at)
        for u, v, s, e in edges:
            if u in at and s <= t <= e: nxt.add(v)
        at = nxt
    return -1
def greach(n, m, hi):
    e = []
    for _ in range(m):
        u, v = R.sample(range(n), 2) if n > 1 else (0, 0)
        if u == v: continue
        s = ri(0, hi); e.append([u, v, s, ri(s, hi)])
    return [n, e]
check(reach, reach_b, lambda: greach(ri(1, 6), ri(0, 10), ri(0, 12)), 400)
assert reach(3, [[0, 1, 0, 1], [1, 2, 2, 5]]) == 3
assert reach(4, [[0, 1, 0, 3], [1, 3, 7, 8], [0, 2, 1, 5], [2, 3, 4, 7]]) == 5
assert reach(3, [[1, 0, 1, 3], [1, 2, 3, 5]]) == -1
def greach_big(n, m, hi):
    e = [[i, i + 1, ri(0, hi // 2), 0] for i in range(n - 1)]
    for x in e: x[3] = x[2] + ri(0, hi // 2)
    return [n, e + greach(n, m, hi)[1]]
P(3604, "minTime", [["n", "number"], ["edges", "number[][]"]], "number",
"""A directed graph has `n` nodes numbered `0` to `n - 1`. Each `edges[i] = [u, v, start, end]` is an edge from `u` to `v` that you may begin traversing only at an integer time `t` with `start ≤ t ≤ end`; traversing it takes exactly 1 unit of time.

You are at node `0` at time `0`, and you may wait at any node for any amount of time. Return the earliest time you can be at node `n - 1`, or `-1` if it is unreachable.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1000, 0 ≤ u, v ≤ n - 1, u ≠ v, 0 ≤ start ≤ end ≤ 10⁹.""", reach,
 [[3, [[0, 2, 4, 6], [0, 1, 0, 0], [1, 2, 1, 1]]], [4, [[0, 1, 2, 2], [1, 3, 0, 2], [0, 2, 0, 9], [2, 3, 5, 5]]], [2, [[1, 0, 0, 5]]],
  [3, [[0, 1, 0, 1], [1, 2, 2, 5]]], [4, [[0, 1, 0, 3], [1, 3, 7, 8], [0, 2, 1, 5], [2, 3, 4, 7]]], [3, [[1, 0, 1, 3], [1, 2, 3, 5]]],
  [1, []], [2, [[0, 1, 1000000000, 1000000000]]]] +
 [greach(ri(4, 10), ri(5, 20), 15) for _ in range(3)] + [greach_big(400, 300, 10**9), greach(800, 900, 50)])

dump(__file__)

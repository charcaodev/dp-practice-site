from pk import *

ABC = "abcdefghijklmnopqrstuvwxyz"

# ---------------- helpers ----------------
def rconn(n, extra, wlo=None, whi=None, base=0):
    """random connected simple undirected graph on base..base+n-1"""
    perm = list(range(n)); R.shuffle(perm)
    es = set()
    for i in range(1, n):
        a, b = perm[ri(0, i - 1)], perm[i]
        es.add((min(a, b), max(a, b)))
    tries = 0
    while len(es) < n - 1 + extra and tries < 50 * (extra + 1):
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: es.add((min(a, b), max(a, b)))
    es = list(es); R.shuffle(es)
    out = []
    for a, b in es:
        if R.random() < .5: a, b = b, a
        e = [a + base, b + base]
        if wlo is not None: e.append(ri(wlo, whi))
        out.append(e)
    return out

def rsimple(n, m, base=0):
    es = set()
    while len(es) < m:
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: es.add((min(a, b), max(a, b)))
    return [[a + base, b + base] for a, b in es]

class DSU:
    def __init__(s, n): s.p = list(range(n))
    def f(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b):
        a, b = s.f(a), s.f(b)
        if a == b: return False
        s.p[a] = b; return True

def connected(n, edges, base=0):
    d = DSU(n + base)
    for e in edges: d.u(e[0], e[1])
    return len({d.f(i) for i in range(base, n + base)}) == 1

# ---------------- 1153 String Transforms Into Another String ----------------
def conv_k(s1, s2, k):
    if s1 == s2: return True
    m = {}
    for a, b in zip(s1, s2):
        if m.setdefault(a, b) != b: return False
    return len(set(s2)) < k
def canConvert(str1, str2): return conv_k(str1, str2, 26)
def conv_b(s1, s2, k):
    letters = ABC[:k]; seen = {s1}; q = deque([s1])
    while q:
        s = q.popleft()
        if s == s2: return True
        for c in set(s):
            for d in letters:
                if d != c:
                    t = s.replace(c, d)
                    if t not in seen: seen.add(t); q.append(t)
    return False
for k in (2, 3, 4):
    check(lambda a, b: conv_k(a, b, k), lambda a, b: conv_b(a, b, k),
          lambda: (lambda L: [word(L, ABC[:k]), word(L, ABC[:k])])(ri(1, 5)), 150)
def gen1153(L, nd, ok=True):
    src = R.sample(ABC, nd); s1 = "".join(R.choice(src) for _ in range(L))
    mp = {c: R.choice(ABC) for c in src}
    s2 = "".join(mp[c] for c in s1)
    if not ok:
        i = ri(0, L - 1); s2 = s2[:i] + R.choice(ABC) + s2[i + 1:]
    return [s1, s2]
P(1153, "canConvert", [["str1", "string"], ["str2", "string"]], "boolean",
"""You are given two strings `str1` and `str2` of equal length. In one *conversion* you pick a lowercase letter `x` and a lowercase letter `y` and replace **every** occurrence of `x` in the current string with `y`.

Return `true` if `str1` can be turned into `str2` using zero or more conversions, otherwise `false`.

Constraints: 1 ≤ str1.length = str2.length ≤ 5000; both consist of lowercase English letters.""", canConvert,
 [["aabcc", "ccdee"], ["leet", "code"], ["abcdefghijklmnopqrstuvwxyz", "bcdefghijklmnopqrstuvwxyza"],
  ["a", "a"], ["z", "a"], ["abcdefghijklmnopqrstuvwxyz", "abcdefghijklmnopqrstuvwxyz"],
  ["abcdefghijklmnopqrstuvwxyz", "bcdefghijklmnopqrstuvwxyzz"], ["ab", "ba"], ["aa", "ab"]] +
 [gen1153(ri(5, 50), ri(1, 10), R.random() < .6) for _ in range(4)] +
 [gen1153(5000, 26), gen1153(4000, 20, False), gen1153(3000, 15)])

# ---------------- 2307 Check for Contradictions in Equations ----------------
def checkContradictions(equations, values):
    idx = {}; par = []; w = []          # w[x] = value(x) / value(par[x])
    def get(s):
        if s not in idx: idx[s] = len(par); par.append(len(par)); w.append(1.0)
        return idx[s]
    def find(x):
        path = []
        while par[x] != x: path.append(x); x = par[x]
        root = x; acc = 1.0
        for y in reversed(path):
            acc *= w[y]; w[y] = acc; par[y] = root
        return root
    for (a, b), v in zip(equations, values):
        x, y = get(a), get(b)
        rx, ry = find(x), find(y)
        if rx == ry:
            if abs(w[x] / w[y] - v) > 1e-5: return True
        else:
            par[rx] = ry; w[rx] = v * w[y] / w[x]
    return False
def contra_b(equations, values):
    g = defaultdict(list)
    for (a, b), v in zip(equations, values):
        g[a].append((b, 1 / v)); g[b].append((a, v))   # val[b] = val[a] / v
    val = {}
    for s in g:
        if s in val: continue
        val[s] = 1.0; q = deque([s])
        while q:
            x = q.popleft()
            for y, f in g[x]:
                if y not in val: val[y] = val[x] * f; q.append(y)
    return any(abs(val[a] / val[b] - v) > 1e-5 for (a, b), v in zip(equations, values))
def gen2307(nv, m, bad):
    names = list({word(ri(1, 3), "xyzab") for _ in range(nv * 3)})[:nv]
    if len(names) < 2: names = ["a", "b"]
    k = {s: ri(0, 3) for s in names}
    eqs, vals = [], []
    for _ in range(m):
        a, b = R.sample(names, 2)
        eqs.append([a, b]); vals.append(2.0 ** (k[a] - k[b]))
    if bad:
        i = ri(0, m - 1); vals[i] = R.choice([v for v in (0.125, 0.25, 0.5, 1.0, 2.0, 4.0, 8.0) if v != vals[i]])
    return [eqs, vals]
check(checkContradictions, contra_b, lambda: gen2307(ri(2, 6), ri(1, 8), R.random() < .5), 300)
P(2307, "checkContradictions", [["equations", "string[][]"], ["values", "number[]"]], "boolean",
"""Each `equations[i] = [A, B]` together with `values[i]` states that `A / B = values[i]`, where `A` and `B` are names of positive real variables.

Return `true` if the equations contradict each other, otherwise `false`. Two derived values for the same ratio are considered different (a contradiction) when they differ by more than 10⁻⁵.

Constraints: 1 ≤ equations.length ≤ 900, values.length = equations.length, A ≠ B, names are 1 to 3 lowercase letters, 0 < values[i] ≤ 10.""", checkContradictions,
 [[[["a", "b"], ["b", "c"], ["a", "c"]], [2.0, 4.0, 8.0]],
  [[["a", "b"], ["b", "c"], ["a", "c"]], [2.0, 4.0, 4.0]],
  [[["x", "y"], ["y", "x"]], [0.5, 2.0]],
  [[["p", "q"]], [3.0]], [[["p", "q"], ["q", "p"]], [3.0, 3.0]],
  [[["a", "b"], ["c", "d"], ["a", "c"], ["b", "d"]], [2.0, 2.0, 1.0, 1.0]],
  [[["a", "b"], ["c", "d"], ["a", "c"], ["b", "d"]], [2.0, 4.0, 1.0, 1.0]]] +
 [gen2307(ri(3, 10), ri(3, 15), R.random() < .5) for _ in range(3)] +
 [gen2307(200, 900, False), gen2307(200, 900, True)])

# ---------------- 1820 Maximum Number of Accepted Invitations ----------------
def bip_match(adj, nr, nc):
    mt = [-1] * nc
    def aug(u, seen):
        for v in adj[u]:
            if not seen[v]:
                seen[v] = True
                if mt[v] == -1 or aug(mt[v], seen): mt[v] = u; return True
        return False
    return sum(aug(u, [False] * nc) for u in range(nr))
def maximumInvitations(grid):
    m, n = len(grid), len(grid[0])
    return bip_match([[j for j in range(n) if grid[i][j]] for i in range(m)], m, n)
def inv_b(grid):
    n = len(grid[0])
    @lru_cache(None)
    def go(i, mask):
        if i == len(grid): return 0
        best = go(i + 1, mask)
        for j in range(n):
            if grid[i][j] and not mask >> j & 1: best = max(best, 1 + go(i + 1, mask | 1 << j))
        return best
    return go(0, 0)
check(maximumInvitations, inv_b, lambda: [grid(ri(1, 6), ri(1, 6), 0, 1)], 300)
def sparse(r, c, p): return [[1 if R.random() < p else 0 for _ in range(c)] for _ in range(r)]
P(1820, "maximumInvitations", [["grid", "number[][]"]], "number",
"""There are `m` boys and `n` girls at a party. `grid[i][j] = 1` means boy `i` may invite girl `j`. Each boy can invite at most one girl and each girl can accept at most one invitation.

Return the maximum number of invitations that can be accepted.

Constraints: 1 ≤ m, n ≤ 60, grid[i][j] is 0 or 1.""", maximumInvitations,
 [[[[1, 1, 1], [1, 0, 1], [0, 0, 1]]], [[[1, 0, 1, 0], [1, 0, 0, 0], [0, 0, 1, 0], [1, 1, 1, 0]]], [[[0, 1], [0, 1]]],
  [[[0]]], [[[1]]], [[[1] * 5 for _ in range(5)]]] +
 [[grid(ri(2, 8), ri(2, 8), 0, 1)] for _ in range(3)] +
 [[sparse(60, 60, .03)], [sparse(60, 50, .1)], [sparse(50, 60, .5)]])

# ---------------- 2123 Minimum Operations to Remove Adjacent Ones in Matrix ----------------
def minimumOperations(grid):
    m, n = len(grid), len(grid[0])
    black = [(i, j) for i in range(m) for j in range(n) if grid[i][j] and (i + j) % 2 == 0]
    white = {}
    for i in range(m):
        for j in range(n):
            if grid[i][j] and (i + j) % 2: white[(i, j)] = len(white)
    adj = []
    for i, j in black:
        adj.append([white[(x, y)] for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)) if (x, y) in white])
    return bip_match(adj, len(black), len(white))
def ops_b(grid):
    m, n = len(grid), len(grid[0])
    ones = [(i, j) for i in range(m) for j in range(n) if grid[i][j]]
    best = len(ones)
    for mask in range(1 << len(ones)):
        keep = {ones[k] for k in range(len(ones)) if mask >> k & 1}
        if all((i + 1, j) not in keep and (i, j + 1) not in keep for i, j in keep):
            best = min(best, len(ones) - len(keep))
    return best
check(minimumOperations, ops_b, lambda: [grid(ri(1, 3), ri(1, 4), 0, 1)], 300)
P(2123, "minimumOperations", [["grid", "number[][]"]], "number",
"""You are given a binary matrix `grid`. In one operation you may change any `1` into a `0`.

Return the minimum number of operations needed so that no two cells containing `1` share an edge (are 4-directionally adjacent).

Constraints: 1 ≤ m, n ≤ 60 where m × n is the grid size, grid[i][j] is 0 or 1.""", minimumOperations,
 [[[[1, 1, 0], [0, 1, 1], [1, 1, 1]]], [[[0, 0, 0], [0, 0, 0]]], [[[1, 1, 1, 1]]],
  [[[1]]], [[[1] * 4 for _ in range(4)]], [[[0, 1], [1, 0]]]] +
 [[grid(ri(2, 8), ri(2, 8), 0, 1)] for _ in range(3)] +
 [[grid(40, 40, 0, 1)], [sparse(60, 60, .3)], [[[1] * 30 for _ in range(30)]]])

# ---------------- 1135 Connecting Cities With Minimum Cost ----------------
def minimumCost(n, connections):
    d = DSU(n + 1); tot = cnt = 0
    for a, b, c in sorted(connections, key=lambda e: e[2]):
        if d.u(a, b): tot += c; cnt += 1
    return tot if cnt == n - 1 else -1
def mc_b(n, connections):
    best = -1
    for sub in combinations(connections, n - 1):
        if connected(n, sub, 1):
            c = sum(e[2] for e in sub)
            if best == -1 or c < best: best = c
    return best
def gen1135(n, m, conn=True):
    if conn: es = rconn(n, m - (n - 1), 1, 20, 1)
    else: es = [e + [ri(1, 20)] for e in rsimple(n, m, 1)]
    return [n, es]
def small1135():
    n = ri(1, 5)
    if n == 1: return [1, []]
    m = ri(1, min(7, n * (n - 1) // 2))
    return gen1135(n, max(m, n - 1), True) if R.random() < .6 else gen1135(n, m, False)
check(minimumCost, mc_b, small1135, 300)
P(1135, "minimumCost", [["n", "number"], ["connections", "number[][]"]], "number",
"""There are `n` cities labelled `1` to `n`. Each `connections[i] = [x, y, cost]` describes a two-way road that can be built between cities `x` and `y` for `cost`.

Return the minimum total cost of roads to build so that every pair of cities is connected by some path. Return `-1` if that is impossible.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ connections.length ≤ 1400, 1 ≤ x, y ≤ n, x ≠ y, no pair of cities appears twice, 1 ≤ cost ≤ 10⁵.""", minimumCost,
 [[3, [[1, 2, 5], [1, 3, 6], [2, 3, 1]]], [4, [[1, 2, 3], [3, 4, 4]]], [4, [[1, 2, 1], [2, 3, 2], [3, 4, 3], [1, 4, 1], [2, 4, 5]]],
  [1, []], [2, [[2, 1, 7]]], [3, [[1, 2, 1]]]] +
 [gen1135(ri(3, 10), ri(5, 15)) for _ in range(3)] +
 [[1000, rconn(1000, 400, 1, 10**5, 1)], [1000, [e + [ri(1, 10**5)] for e in rsimple(1000, 1000, 1)]]])

# ---------------- 1168 Optimize Water Distribution in a Village ----------------
def minCostToSupplyWater(n, wells, pipes):
    es = [(w, 0, i + 1) for i, w in enumerate(wells)] + [(c, a, b) for a, b, c in pipes]
    d = DSU(n + 1); tot = 0
    for c, a, b in sorted(es):
        if d.u(a, b): tot += c
    return tot
def water_b(n, wells, pipes):
    items = [(0, i + 1, w) for i, w in enumerate(wells)] + [tuple(p) for p in pipes]
    best = None
    for mask in range(1 << len(items)):
        sub = [items[k] for k in range(len(items)) if mask >> k & 1]
        if connected(n + 1, sub):
            c = sum(e[2] for e in sub)
            if best is None or c < best: best = c
    return best
def gen1168(n, m, wmax=30, pmax=30):
    pipes = [[a, b, ri(0, pmax)] for a, b in rsimple(n, m, 1)] if n > 1 else []
    if pipes and R.random() < .3: pipes.append(list(pipes[0][:2]) + [ri(0, pmax)])   # parallel pipe
    return [n, arr(n, 0, wmax), pipes]
check(minCostToSupplyWater, water_b, lambda: (lambda n: gen1168(n, ri(0, min(4, n * (n - 1) // 2)), 10, 10))(ri(1, 4)), 200)
P(1168, "minCostToSupplyWater", [["n", "number"], ["wells", "number[]"], ["pipes", "number[][]"]], "number",
"""A village has `n` houses labelled `1` to `n`. Every house needs water. House `i` can get water either by digging its own well for `wells[i - 1]`, or by being connected through pipes to a house that has water. Each `pipes[j] = [h1, h2, cost]` is a two-way pipe that can be laid between houses `h1` and `h2` for `cost`; the same pair may appear more than once with different costs.

Return the minimum total cost to supply water to every house.

Constraints: 1 ≤ n ≤ 1000, wells.length = n, 0 ≤ wells[i] ≤ 10⁵, 0 ≤ pipes.length ≤ 1300, 1 ≤ h1, h2 ≤ n, h1 ≠ h2, 0 ≤ cost ≤ 10⁵.""", minCostToSupplyWater,
 [[3, [1, 2, 2], [[1, 2, 1], [2, 3, 1]]], [2, [1, 1], [[1, 2, 1], [1, 2, 2]]], [4, [10, 3, 8, 9], [[1, 2, 2], [3, 4, 20]]],
  [1, [5], []], [2, [0, 0], [[1, 2, 5]]], [3, [100, 100, 100], [[1, 2, 0], [2, 3, 0]]]] +
 [gen1168(ri(3, 10), ri(2, 12)) for _ in range(3)] +
 [gen1168(1000, 1200, 10**5, 10**5), gen1168(800, 500, 10**5, 10**5)])

# ---------------- 1489 Critical and Pseudo-Critical Edges in MST ----------------
def findCriticalAndPseudoCriticalEdges(n, edges):
    order = sorted(range(len(edges)), key=lambda i: edges[i][2])
    def mst(skip=-1, force=-1):
        d = DSU(n); tot = cnt = 0
        if force >= 0:
            a, b, w = edges[force]; d.u(a, b); tot += w; cnt = 1
        for i in order:
            if i == skip: continue
            a, b, w = edges[i]
            if d.u(a, b): tot += w; cnt += 1
        return tot if cnt == n - 1 else float("inf")
    base = mst(); crit, pseudo = [], []
    for i in range(len(edges)):
        if mst(skip=i) > base: crit.append(i)
        elif mst(force=i) == base: pseudo.append(i)
    return [crit, pseudo]
def crit_b(n, edges):
    trees = []
    for sub in combinations(range(len(edges)), n - 1):
        if connected(n, [edges[i] for i in sub]): trees.append((sum(edges[i][2] for i in sub), set(sub)))
    best = min(t[0] for t in trees)
    msts = [s for c, s in trees if c == best]
    crit = [i for i in range(len(edges)) if all(i in s for s in msts)]
    pseudo = [i for i in range(len(edges)) if i not in crit and any(i in s for s in msts)]
    return [crit, pseudo]
def gen1489(n, extra, wmax):
    return [n, [[a, b, w] for a, b, w in rconn(n, extra, 1, wmax)]]
check(findCriticalAndPseudoCriticalEdges, crit_b, lambda: gen1489(ri(2, 6), ri(0, 4), ri(1, 4)), 300)
P(1489, "findCriticalAndPseudoCriticalEdges", [["n", "number"], ["edges", "number[][]"]], "number[][]",
"""You are given a connected undirected weighted graph with `n` nodes labelled `0` to `n - 1`. Edge `i` is `edges[i] = [a, b, weight]`.

An edge is *critical* if removing it from the graph makes the weight of a minimum spanning tree (MST) increase, or makes a spanning tree impossible. An edge is *pseudo-critical* if it is not critical but belongs to at least one MST.

Return `[critical, pseudo]`, where `critical` lists the indices of all critical edges and `pseudo` lists the indices of all pseudo-critical edges, **each list in increasing order**.

Constraints: 2 ≤ n ≤ 100, n - 1 ≤ edges.length ≤ 200, 0 ≤ a, b < n, a ≠ b, no pair of nodes is joined twice, 1 ≤ weight ≤ 1000, the graph is connected.""", findCriticalAndPseudoCriticalEdges,
 [[5, [[0, 1, 1], [1, 2, 1], [2, 3, 2], [0, 3, 2], [0, 4, 3], [3, 4, 3], [1, 4, 6]]],
  [4, [[0, 1, 1], [1, 2, 1], [2, 3, 1], [0, 3, 1]]],
  [3, [[0, 1, 2], [1, 2, 3], [0, 2, 5]]],
  [2, [[0, 1, 7]]], [3, [[0, 1, 4], [1, 2, 4], [0, 2, 4]]], [4, [[0, 1, 1], [1, 2, 2], [2, 3, 3]]]] +
 [gen1489(ri(4, 10), ri(2, 10), ri(2, 6)) for _ in range(3)] +
 [gen1489(100, 101, 20), gen1489(100, 101, 1000), gen1489(60, 60, 5)])

# ---------------- 1192 Critical Connections in a Network ----------------
def criticalConnections(n, connections):
    g = [[] for _ in range(n)]
    for i, (a, b) in enumerate(connections): g[a].append((b, i)); g[b].append((a, i))
    tin = [-1] * n; low = [0] * n; t = 0; res = []
    for s in range(n):
        if tin[s] != -1: continue
        tin[s] = low[s] = t; t += 1
        st = [(s, -1, 0)]
        while st:
            u, pe, k = st[-1]
            if k < len(g[u]):
                st[-1] = (u, pe, k + 1)
                v, ei = g[u][k]
                if ei == pe: continue
                if tin[v] == -1:
                    tin[v] = low[v] = t; t += 1; st.append((v, ei, 0))
                else: low[u] = min(low[u], tin[v])
            else:
                st.pop()
                if st:
                    p = st[-1][0]; low[p] = min(low[p], low[u])
                    if low[u] > tin[p]: res.append([min(p, u), max(p, u)])
    return res
def bridges_b(n, connections):
    return [[min(a, b), max(a, b)] for i, (a, b) in enumerate(connections)
            if not connected(n, connections[:i] + connections[i + 1:])]
check(lambda n, c: sorted(criticalConnections(n, c)), lambda n, c: sorted(bridges_b(n, c)),
      lambda: (lambda n: [n, rconn(n, ri(0, n))])(ri(2, 8)), 300)
P(1192, "criticalConnections", [["n", "number"], ["connections", "number[][]"]], "number[][]",
"""There are `n` servers labelled `0` to `n - 1`, joined by undirected connections `connections[i] = [a, b]`; the network is connected. A connection is *critical* if removing it leaves some server unable to reach some other server.

Return all critical connections. Write each one as `[smaller, larger]` (smaller label first); the connections themselves may be returned in any order.

Constraints: 2 ≤ n ≤ 800, n - 1 ≤ connections.length ≤ 1000, a ≠ b, no connection is repeated, the network is connected.""", criticalConnections,
 [[4, [[0, 1], [1, 2], [2, 0], [1, 3]]], [2, [[1, 0]]], [6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3], [2, 3]]],
  [5, [[0, 1], [1, 2], [2, 3], [3, 4]]], [4, [[0, 1], [1, 2], [2, 3], [3, 0]]], [5, [[0, 1], [0, 2], [0, 3], [0, 4]]]] +
 [(lambda n: [n, rconn(n, ri(0, n // 2))])(ri(5, 15)) for _ in range(3)] +
 [[800, rconn(800, 150)], [600, rconn(600, 300)], [500, [[i, i + 1] for i in range(499)]]], cmp="sorted")

# ---------------- 207 / 210 Course Schedule ----------------
def gen_dag(n, m, cyc=False):
    lab = list(range(n)); R.shuffle(lab); es = set()
    tries = 0
    while len(es) < m and tries < 5 * m + 10:
        tries += 1
        a, b = sorted(R.sample(range(n), 2)) if n > 1 else (0, 0)
        if a != b: es.add((lab[b], lab[a]))   # lab[a] must come before lab[b]
    es = [list(e) for e in es]
    if cyc and n > 1:
        a, b = sorted(R.sample(range(n), 2))
        # make a path a..b and add back edge to force a cycle
        for x in range(a, b): es.append([lab[x + 1], lab[x]])
        es.append([lab[a], lab[b]])
    R.shuffle(es)
    uniq = []; seen = set()
    for e in es:
        if tuple(e) not in seen: seen.add(tuple(e)); uniq.append(e)
    return [n, uniq]
def findOrder(numCourses, prerequisites):
    g = [[] for _ in range(numCourses)]; deg = [0] * numCourses
    for a, b in prerequisites: g[b].append(a); deg[a] += 1
    h = [i for i in range(numCourses) if deg[i] == 0]; heapq.heapify(h); out = []
    while h:
        u = heapq.heappop(h); out.append(u)
        for v in g[u]:
            deg[v] -= 1
            if deg[v] == 0: heapq.heappush(h, v)
    return out if len(out) == numCourses else []
def canFinish(numCourses, prerequisites):
    return len(findOrder(numCourses, prerequisites)) == numCourses
def order_b(n, pre):
    for p in permutations(range(n)):
        pos = {v: i for i, v in enumerate(p)}
        if all(pos[b] < pos[a] for a, b in pre): return list(p)
    return []
def finish_b(n, pre):
    reach = [[False] * n for _ in range(n)]
    for a, b in pre: reach[b][a] = True
    for k in range(n):
        for i in range(n):
            if reach[i][k]:
                for j in range(n):
                    if reach[k][j]: reach[i][j] = True
    return not any(reach[i][i] for i in range(n))
gsmall = lambda: (lambda n: gen_dag(n, ri(0, n * 2), R.random() < .3))(ri(1, 6))
check(findOrder, order_b, gsmall, 300)
check(canFinish, finish_b, gsmall, 300)
P(207, "canFinish", [["numCourses", "number"], ["prerequisites", "number[][]"]], "boolean",
"""There are `numCourses` courses labelled `0` to `numCourses - 1`. Each `prerequisites[i] = [a, b]` means course `b` must be taken before course `a` (a directed edge from `b` to `a`).

Return `true` if it is possible to take all the courses, otherwise `false`.

Constraints: 1 ≤ numCourses ≤ 1000, 0 ≤ prerequisites.length ≤ 2000, a ≠ b, no pair appears twice.""", canFinish,
 [[2, [[1, 0]]], [2, [[1, 0], [0, 1]]], [4, [[1, 0], [2, 1], [3, 2], [1, 3]]],
  [1, []], [3, []], [3, [[1, 0], [2, 0], [2, 1]]]] +
 [gen_dag(ri(4, 10), ri(3, 15), R.random() < .5) for _ in range(3)] +
 [gen_dag(1000, 1500), gen_dag(1000, 1200, True), [1000, [[i + 1, i] for i in range(999)] + [[0, 999]]]])
P(210, "findOrder", [["numCourses", "number"], ["prerequisites", "number[][]"]], "number[]",
"""There are `numCourses` courses labelled `0` to `numCourses - 1`. Each `prerequisites[i] = [a, b]` means course `b` must be taken before course `a`.

Return an order in which all courses can be taken. Many orders may be valid: return the **lexicographically smallest** valid order (compare orders as sequences of numbers, first position first). If no valid order exists, return an empty array.

Constraints: 1 ≤ numCourses ≤ 1000, 0 ≤ prerequisites.length ≤ 2000, a ≠ b, no pair appears twice.""", findOrder,
 [[4, [[1, 0], [2, 0], [3, 1], [3, 2]]], [3, [[0, 2], [1, 0], [2, 1]]], [3, [[0, 2]]],
  [1, []], [5, []], [2, [[0, 1]]]] +
 [gen_dag(ri(4, 10), ri(3, 15), R.random() < .3) for _ in range(3)] +
 [gen_dag(1000, 1400), gen_dag(500, 300), gen_dag(800, 1200, True)])

# ---------------- 269 Alien Dictionary ----------------
def alienOrder(words):
    letters = sorted(set("".join(words)))
    g = {c: set() for c in letters}; deg = {c: 0 for c in letters}
    for w1, w2 in zip(words, words[1:]):
        for x, y in zip(w1, w2):
            if x != y:
                if y not in g[x]: g[x].add(y); deg[y] += 1
                break
        else:
            if len(w1) > len(w2): return ""
    h = [c for c in letters if deg[c] == 0]; heapq.heapify(h); out = []
    while h:
        c = heapq.heappop(h); out.append(c)
        for d in g[c]:
            deg[d] -= 1
            if deg[d] == 0: heapq.heappush(h, d)
    return "".join(out) if len(out) == len(letters) else ""
def alien_b(words):
    letters = sorted(set("".join(words)))
    for p in permutations(letters):
        rk = {c: i for i, c in enumerate(p)}
        keys = [[rk[c] for c in w] for w in words]
        if all(a <= b for a, b in zip(keys, keys[1:])): return "".join(p)
    return ""
def gen269(nw, maxlen, nl, bad=False, pool=None):
    pool = pool or ABC
    order = R.sample(pool, nl); rk = {c: i for i, c in enumerate(order)}
    ws = [word(ri(1, maxlen), order) for _ in range(nw)]
    ws.sort(key=lambda w: [rk[c] for c in w])
    if bad and nw > 1:
        i = ri(0, nw - 2); ws[i], ws[i + 1] = ws[i + 1], ws[i]
    return [ws]
check(alienOrder, alien_b, lambda: gen269(ri(1, 6), ri(1, 4), ri(1, 5), R.random() < .3, "abcdef"), 400)
P(269, "alienOrder", [["words", "string[]"]], "string",
"""An alien language uses a subset of the lowercase English letters, but in an unknown order. You are given a list `words` that is claimed to be sorted lexicographically by the alien alphabet (a word that is a proper prefix of another comes first).

Return a string containing every distinct letter that appears in `words` exactly once, arranged in an order consistent with the sorted list. If no consistent order exists, return `""`. If several orders are consistent, return the one that is **lexicographically smallest in the ordinary English alphabet**.

Constraints: 1 ≤ words.length ≤ 300, 1 ≤ words[i].length ≤ 30, words[i] consists of lowercase English letters.""", alienOrder,
 [[["wrt", "wrf", "er", "ett", "rftt"]], [["z", "x", "z"]], [["abc", "ab"]],
  [["z"]], [["ba", "ba"]], [["ca", "cb", "d"]], [["b", "a"]]] +
 [gen269(ri(3, 10), 4, ri(3, 8), R.random() < .4) for _ in range(3)] +
 [gen269(300, 30, 26), gen269(300, 10, 20, True), gen269(300, 30, 26, True)])

# ---------------- 444 Sequence Reconstruction ----------------
def sequenceReconstruction(nums, sequences):
    n = len(nums); g = [set() for _ in range(n + 1)]; deg = [0] * (n + 1)
    for s in sequences:
        for a, b in zip(s, s[1:]):
            if b not in g[a]: g[a].add(b); deg[b] += 1
    q = [i for i in range(1, n + 1) if deg[i] == 0]; out = []
    while q:
        if len(q) > 1: return False
        u = q.pop(); out.append(u)
        for v in g[u]:
            deg[v] -= 1
            if deg[v] == 0: q.append(v)
    return out == nums
def is_sub(s, p):
    it = iter(p); return all(x in it for x in s)
def seq_b(nums, sequences):
    n = len(nums)
    if {x for s in sequences for x in s} != set(range(1, n + 1)): return False
    good = [p for p in permutations(range(1, n + 1)) if all(is_sub(s, p) for s in sequences)]
    return good == [tuple(nums)]
def gen444(n, k, maxl, chain=False):
    nums = list(range(1, n + 1)); R.shuffle(nums); seqs = []
    for _ in range(k):
        L = ri(1, min(maxl, n)); idx = sorted(R.sample(range(n), L)); seqs.append([nums[i] for i in idx])
    if chain:
        i = 0
        while i < n - 1:
            j = min(n, i + ri(2, maxl)); seqs.append(nums[i:j]); i = j - 1
        R.shuffle(seqs)
    return [nums, seqs]
check(sequenceReconstruction, seq_b, lambda: gen444(ri(1, 6), ri(1, 5), 4, R.random() < .5), 300)
big = gen444(700, 80, 20, True); big2 = gen444(700, 80, 20, True)
x = ri(0, len(big2[1]) - 1)
while len(big2[1][x]) < 2: x = ri(0, len(big2[1]) - 1)
big2[1][x] = big2[1][x][:1]    # break one link: likely ambiguous now
P(444, "sequenceReconstruction", [["nums", "number[]"], ["sequences", "number[][]"]], "boolean",
"""`nums` is a permutation of the integers `1` to `n`, and every `sequences[i]` is a subsequence of `nums`. A *supersequence* of `sequences` is a sequence that contains every `sequences[i]` as a subsequence.

Return `true` if `nums` is the only shortest supersequence of `sequences`, otherwise `false`.

Constraints: 1 ≤ n ≤ 700, 1 ≤ sequences.length ≤ 200, 1 ≤ sequences[i].length ≤ 20, total length of all sequences ≤ 3000.""", sequenceReconstruction,
 [[[1, 2, 3], [[1, 2], [1, 3]]], [[1, 2, 3], [[1, 2], [1, 3], [2, 3]]], [[2, 1, 3], [[2, 1]]],
  [[1], [[1]]], [[1, 2], [[1], [2]]], [[3, 1, 2], [[3, 1, 2]]]] +
 [gen444(ri(4, 10), ri(2, 6), 4, R.random() < .5) for _ in range(3)] +
 [big, big2, gen444(700, 150, 20)])

dump(__file__)

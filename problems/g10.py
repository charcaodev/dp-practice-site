from pk import *

class DSU:
    def __init__(s, n): s.p = list(range(n)); s.sz = [1] * n
    def find(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def union(s, a, b):
        a, b = s.find(a), s.find(b)
        if a == b: return False
        if s.sz[a] < s.sz[b]: a, b = b, a
        s.p[b] = a; s.sz[a] += s.sz[b]; return True

def comps(n, edges):
    """component label per node via BFS (brute helper)"""
    g = [[] for _ in range(n)]
    for e in edges: g[e[0]].append(e[1]); g[e[1]].append(e[0])
    lab = [-1] * n; c = 0
    for s in range(n):
        if lab[s] >= 0: continue
        lab[s] = c; q = [s]
        for u in q:
            for v in g[u]:
                if lab[v] < 0: lab[v] = c; q.append(v)
        c += 1
    return lab

def rgraph(n, m, w=None, base=0):
    """random edge list (may be disconnected), no self loops"""
    out = []
    for _ in range(m):
        a = ri(0, n - 1); b = ri(0, n - 1)
        while b == a: b = ri(0, n - 1)
        e = [a + base, b + base]
        if w: e.append(ri(*w))
        out.append(e)
    return out

def rtree_edges(n, w=None, base=0):
    perm = list(range(n)); R.shuffle(perm)
    out = []
    for i in range(1, n):
        e = [perm[ri(0, i - 1)] + base, perm[i] + base]
        if w: e.append(ri(*w))
        out.append(e)
    return out

# ---------------- 990 Satisfiability of Equality Equations ----------------
def eqs(equations):
    d = DSU(26)
    for e in equations:
        if e[1] == "=": d.union(ord(e[0]) - 97, ord(e[3]) - 97)
    return all(d.find(ord(e[0]) - 97) != d.find(ord(e[3]) - 97) for e in equations if e[1] == "!")
def eqs_b(equations):
    vs = sorted({e[0] for e in equations} | {e[3] for e in equations})
    for asg in product(range(len(vs)), repeat=len(vs)):
        a = dict(zip(vs, asg))
        if all((a[e[0]] == a[e[3]]) == (e[1] == "=") for e in equations): return True
    return False
def geq(k, letters="abcd"):
    return [R.choice(letters) + R.choice(["==", "!="]) + R.choice(letters) for _ in range(k)]
check(eqs, eqs_b, lambda: [geq(ri(1, 6))], 300)
P(990, "equationsPossible", [["equations", "string[]"]], "boolean",
"""Each string in `equations` has length 4 and looks like `x==y` or `x!=y`, where `x` and `y` are lowercase letters standing for integer variables (the same letter is the same variable).

Return `true` if integers can be assigned to the variables so that every equation holds at once, otherwise `false`.

Constraints: 1 ≤ equations.length ≤ 500, equations[i][1] is '=' or '!', equations[i][2] is '=', equations[i][0] and equations[i][3] are lowercase letters.""", eqs,
 [[["p==q", "q==r", "p!=r"]], [["m==n", "n!=k"]], [["z!=z"]], [["a==a"]], [["a==b", "b==c", "c==d", "d==e", "e!=a"]],
  [["x!=y", "y!=x", "x==x"]]] + [[geq(ri(3, 10))] for _ in range(4)] +
 [[geq(500, "abcdefghijklmnopqrstuvwxyz")], [[R.choice("abcdefghij") + "==" + R.choice("abcdefghij") for _ in range(300)] + ["k!=a"]]])

# ---------------- 1319 Number of Operations to Make Network Connected ----------------
def netconn(n, connections):
    if len(connections) < n - 1: return -1
    d = DSU(n); c = n
    for a, b in connections: c -= d.union(a, b)
    return c - 1
def netconn_b(n, connections):
    if len(connections) < n - 1: return -1
    return max(comps(n, connections)) + 1 - 1
def gnet(n, m):
    s = set()
    while len(s) < m:
        a, b = sorted(R.sample(range(n), 2)); s.add((a, b))
    return [list(e) for e in s]
check(netconn, netconn_b, lambda: (lambda n: [n, gnet(n, ri(0, n * (n - 1) // 2))])(ri(2, 7)), 300)
P(1319, "makeConnected", [["n", "number"], ["connections", "number[][]"]], "number",
"""There are `n` computers numbered `0` to `n - 1` and a list of undirected cables `connections[i] = [a, b]`, each joining two computers. No pair is joined twice. In one operation you may unplug any existing cable and plug it between any two computers.

Return the fewest operations needed so that every computer can reach every other through cables, or `-1` if it cannot be done.

Constraints: 1 ≤ n ≤ 10⁵, 0 ≤ connections.length ≤ min(n·(n − 1)/2, 10⁵), 0 ≤ a, b < n, a ≠ b, no repeated pairs.""", netconn,
 [[5, [[0, 1], [1, 2], [0, 2], [3, 4]]], [6, [[0, 1], [1, 2], [2, 0]]], [7, [[0, 1], [0, 2], [1, 2], [3, 4], [3, 5], [4, 5]]],
  [1, []], [2, []], [3, [[0, 1], [1, 2]]], [4, [[0, 1], [0, 2], [0, 3], [1, 2], [2, 3]]]] +
 [(lambda n: [n, gnet(n, ri(n - 3, 2 * n))])(ri(5, 12)) for _ in range(4)] +
 [[100000, gnet(1500, 1000)], [2000, gnet(2000, 2000)]])

# ---------------- 1579 Remove Max Number of Edges to Keep Graph Fully Traversable ----------------
def maxremove(n, edges):
    a, b = DSU(n + 1), DSU(n + 1); used = 0
    for t, u, v in edges:
        if t == 3 and a.union(u, v): b.union(u, v); used += 1
    for t, u, v in edges:
        if t == 1 and a.union(u, v): used += 1
        if t == 2 and b.union(u, v): used += 1
    if a.sz[a.find(1)] != n or b.sz[b.find(1)] != n: return -1
    return len(edges) - used
def maxremove_b(n, edges):
    m = len(edges); best = -1
    for mask in range(1 << m):
        keep = [edges[i] for i in range(m) if mask >> i & 1]
        if len(keep) < n - 1: continue
        ok = all(max(comps(n, [[u - 1, v - 1] for t, u, v in keep if t in (3, who)])) == 0 for who in (1, 2))
        if ok: best = max(best, m - len(keep))
    return best
def gtyped(n, m):
    s = set()
    while len(s) < m:
        u, v = sorted(R.sample(range(1, n + 1), 2)); s.add((ri(1, 3), u, v))
    out = [list(e) for e in s]; R.shuffle(out); return out
check(maxremove, maxremove_b, lambda: (lambda n: [n, gtyped(n, ri(1, min(9, 3 * n * (n - 1) // 2)))])(ri(2, 5)), 200)
P(1579, "maxNumEdgesToRemove", [["n", "number"], ["edges", "number[][]"]], "number",
"""A graph has `n` nodes numbered `1` to `n` and undirected edges `edges[i] = [type, u, v]`. An edge of type 1 can be used only by Alice, type 2 only by Bob, and type 3 by both.

Remove as many edges as possible such that afterwards Alice can still travel between any two nodes using her usable edges, and so can Bob using his. Return the largest number of edges you can remove, or `-1` if Alice or Bob cannot traverse the whole graph even with all edges present.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ edges.length ≤ min(10⁵, 3·n·(n − 1)/2), 1 ≤ type ≤ 3, 1 ≤ u < v ≤ n, all triples are distinct.""", maxremove,
 [[4, [[3, 1, 2], [3, 2, 3], [1, 1, 3], [1, 2, 4], [1, 1, 2], [2, 3, 4]]], [4, [[3, 1, 2], [3, 2, 3], [1, 1, 4], [2, 1, 4]]],
  [4, [[3, 2, 3], [1, 1, 2], [2, 3, 4]]], [2, [[1, 1, 2], [2, 1, 2], [3, 1, 2]]], [2, [[3, 1, 2]]],
  [3, [[1, 1, 2], [1, 2, 3], [2, 1, 3]]]] +
 [(lambda n: [n, gtyped(n, ri(n, 3 * n))])(ri(4, 10)) for _ in range(4)] +
 [[700, [[3] + sorted(e) for e in rtree_edges(700, base=1)] + [list(e) for e in {(t, *sorted(R.sample(range(1, 701), 2))) for t in [1, 2] * 300}]]] +
 [[800, gtyped(800, 1500)]])

# ---------------- 1632 Rank Transform of a Matrix ----------------
def mrank(matrix):
    m, n = len(matrix), len(matrix[0])
    byv = defaultdict(list)
    for i in range(m):
        for j in range(n): byv[matrix[i][j]].append((i, j))
    rmax = [0] * m; cmax = [0] * n; ans = [[0] * n for _ in range(m)]
    for v in sorted(byv):
        par = {}
        def f(x):
            par.setdefault(x, x)
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        for i, j in byv[v]: par[f(i)] = f(~j)
        best = {}
        for i, j in byv[v]:
            r = f(i); best[r] = max(best.get(r, 0), rmax[i], cmax[j])
        for i, j in byv[v]:
            ans[i][j] = best[f(i)] + 1
        for i, j in byv[v]:
            rmax[i] = cmax[j] = ans[i][j]
    return ans
def mrank_b(matrix):
    m, n = len(matrix), len(matrix[0]); N = m * n
    d = DSU(N)
    cells = [(i, j) for i in range(m) for j in range(n)]
    for a in range(N):
        for b in range(N):
            (i, j), (k, l) = cells[a], cells[b]
            if (i == k or j == l) and matrix[i][j] == matrix[k][l]: d.union(a, b)
    pred = defaultdict(set)
    for a in range(N):
        for b in range(N):
            (i, j), (k, l) = cells[a], cells[b]
            if (i == k or j == l) and matrix[i][j] < matrix[k][l]: pred[d.find(b)].add(d.find(a))
    @lru_cache(None)
    def rk(g): return 1 + max((rk(p) for p in pred[g]), default=0)
    return [[rk(d.find(i * n + j)) for j in range(n)] for i in range(m)]
check(mrank, mrank_b, lambda: [grid(ri(1, 4), ri(1, 4), -3, 3)], 300)
P(1632, "matrixRankTransform", [["matrix", "number[][]"]], "number[][]",
"""Given an `m × n` integer matrix, return a matrix `answer` of the same shape where `answer[i][j]` is the *rank* of `matrix[i][j]`. Ranks are positive integers chosen so that:

- For any two cells in the same row or the same column: if their values are equal their ranks are equal, and if one value is smaller its rank is smaller.
- Subject to the rule above, every rank is as small as possible.

These rules determine the ranks uniquely.

Constraints: 1 ≤ m, n ≤ 40, −10⁹ ≤ matrix[i][j] ≤ 10⁹.""", mrank,
 [[[[5, 1], [2, 2]]], [[[3, 3], [3, 3]]], [[[10, 4, 7], [4, 9, 1], [8, 2, 10]]], [[[42]]], [[[1, 2, 3, 4, 5]]],
  [[[-1000000000], [1000000000], [0]]]] +
 [[grid(ri(2, 6), ri(2, 6), -5, 5)] for _ in range(4)] +
 [[grid(30, 30, -10**9, 10**9)], [grid(40, 40, 1, 20)]])

# ---------------- 1697 Checking Existence of Edge Length Limited Paths ----------------
def limpaths(n, edgeList, queries):
    es = sorted(edgeList, key=lambda e: e[2]); d = DSU(n); ans = [False] * len(queries); k = 0
    for qi in sorted(range(len(queries)), key=lambda i: queries[i][2]):
        p, q, lim = queries[qi]
        while k < len(es) and es[k][2] < lim: d.union(es[k][0], es[k][1]); k += 1
        ans[qi] = d.find(p) == d.find(q)
    return ans
def limpaths_b(n, edgeList, queries):
    out = []
    for p, q, lim in queries:
        lab = comps(n, [e for e in edgeList if e[2] < lim]); out.append(lab[p] == lab[q])
    return out
def gq(n, k, wmax):
    out = []
    for _ in range(k):
        a, b = R.sample(range(n), 2); out.append([a, b, ri(1, wmax)])
    return out
check(limpaths, limpaths_b, lambda: (lambda n: [n, rgraph(n, ri(0, 8), (1, 6)), gq(n, ri(1, 5), 7)])(ri(2, 6)), 300)
P(1697, "distanceLimitedPathsExist", [["n", "number"], ["edgeList", "number[][]"], ["queries", "number[][]"]], "boolean[]",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`. Each `edgeList[i] = [u, v, d]` is an edge between `u` and `v` of length `d`; there may be several edges between the same two nodes.

For each query `[p, q, limit]`, decide whether some path from `p` to `q` uses only edges whose lengths are all **strictly less** than `limit`. Return the answers in query order.

Constraints: 2 ≤ n ≤ 10⁵, 1 ≤ edgeList.length, queries.length ≤ 10⁵, 0 ≤ u, v, p, q < n, u ≠ v, p ≠ q, 1 ≤ d, limit ≤ 10⁹.""", limpaths,
 [[4, [[0, 1, 3], [1, 2, 5], [2, 3, 2], [0, 3, 9]], [[0, 2, 6], [0, 2, 5], [3, 1, 4], [0, 3, 10]]],
  [3, [[0, 1, 4], [0, 1, 1]], [[0, 1, 2], [1, 2, 100]]],
  [5, [[0, 1, 7], [1, 2, 7], [3, 4, 1]], [[0, 2, 7], [0, 2, 8], [3, 4, 2], [2, 3, 100]]],
  [2, [[0, 1, 1]], [[0, 1, 1], [1, 0, 2]]]] +
 [(lambda n: [n, rgraph(n, ri(n // 2, 2 * n), (1, 20)), gq(n, ri(3, 10), 22)])(ri(4, 12)) for _ in range(4)] +
 [(lambda n: [n, rgraph(n, 550, (1, 10**9)), gq(n, 550, 10**9)])(600), [100000, rgraph(300, 400, (1, 50)), gq(300, 300, 52)]])

# ---------------- 1724 Checking Existence of Edge Length Limited Paths II ----------------
def limpaths2(n, edgeList, queries):
    # online: minimum spanning forest, then answer each query by the max edge on the forest path (binary lifting)
    d = DSU(n); g = [[] for _ in range(n)]
    for u, v, w in sorted(edgeList, key=lambda e: e[2]):
        if d.union(u, v): g[u].append((v, w)); g[v].append((u, w))
    LOG = max(1, n.bit_length()); up = [[-1] * n for _ in range(LOG)]; mx = [[0] * n for _ in range(LOG)]
    depth = [-1] * n
    for s in range(n):
        if depth[s] >= 0: continue
        depth[s] = 0; st = [s]
        while st:
            u = st.pop()
            for v, w in g[u]:
                if depth[v] < 0: depth[v] = depth[u] + 1; up[0][v] = u; mx[0][v] = w; st.append(v)
    for k in range(1, LOG):
        for v in range(n):
            a = up[k - 1][v]
            if a >= 0: up[k][v] = up[k - 1][a]; mx[k][v] = max(mx[k - 1][v], mx[k - 1][a])
    out = []
    for p, q, lim in queries:
        if d.find(p) != d.find(q): out.append(False); continue
        best = 0
        if depth[p] < depth[q]: p, q = q, p
        diff = depth[p] - depth[q]; k = 0
        while diff:
            if diff & 1: best = max(best, mx[k][p]); p = up[k][p]
            diff >>= 1; k += 1
        if p != q:
            for k in range(LOG - 1, -1, -1):
                if up[k][p] != up[k][q]:
                    best = max(best, mx[k][p], mx[k][q]); p = up[k][p]; q = up[k][q]
            best = max(best, mx[0][p], mx[0][q])
        out.append(best < lim)
    return out
check(limpaths2, limpaths_b, lambda: (lambda n: [n, rgraph(n, ri(0, 10), (1, 6)), gq(n, ri(1, 5), 7)])(ri(2, 8)), 400)
P(1724, "distanceLimitedPathsExist", [["n", "number"], ["edgeList", "number[][]"], ["queries", "number[][]"]], "boolean[]",
"""Originally a class built once from an undirected graph and then asked queries one at a time; here it is a single function.

The graph has `n` nodes numbered `0` to `n - 1`, and each `edgeList[i] = [u, v, d]` is an edge between `u` and `v` of length `d` (several edges may join the same pair). For each query `[p, q, limit]`, return `true` if there is a path from `p` to `q` all of whose edges have length **strictly less** than `limit`, otherwise `false`. Return the answers in query order.

Constraints: 2 ≤ n ≤ 10⁴, 0 ≤ edgeList.length ≤ 10⁴, 1 ≤ queries.length ≤ 10⁴, 0 ≤ u, v, p, q < n, u ≠ v, p ≠ q, 1 ≤ d, limit ≤ 10⁹.""", limpaths2,
 [[6, [[0, 2, 4], [0, 3, 2], [1, 2, 3], [2, 3, 1], [4, 5, 5]], [[2, 3, 2], [1, 3, 3], [2, 0, 3], [0, 5, 6]]],
  [3, [], [[0, 1, 5], [1, 2, 1]]], [4, [[0, 1, 2], [1, 2, 2], [2, 3, 8], [0, 3, 6]], [[0, 3, 7], [0, 3, 6], [1, 3, 9], [0, 2, 3]]],
  [2, [[0, 1, 5], [1, 0, 3]], [[0, 1, 4], [0, 1, 3]]]] +
 [(lambda n: [n, rgraph(n, ri(n // 2, 2 * n), (1, 20)), gq(n, ri(3, 10), 22)])(ri(4, 12)) for _ in range(4)] +
 [(lambda n: [n, rgraph(n, 550, (1, 10**9)), gq(n, 550, 10**9)])(800), [10000, rgraph(400, 500, (1, 30)), gq(400, 300, 32)]])

# ---------------- 2076 Process Restricted Friend Requests ----------------
def friends(n, restrictions, requests):
    d = DSU(n); out = []
    for u, v in requests:
        a, b = d.find(u), d.find(v)
        if a == b: out.append(True); continue
        ok = True
        for x, y in restrictions:
            fx, fy = d.find(x), d.find(y)
            if (fx == a and fy == b) or (fx == b and fy == a): ok = False; break
        if ok: d.union(a, b)
        out.append(ok)
    return out
def friends_b(n, restrictions, requests):
    acc = []; out = []
    for u, v in requests:
        lab = comps(n, acc + [[u, v]])
        ok = all(lab[x] != lab[y] for x, y in restrictions)
        if ok: acc.append([u, v])
        out.append(ok)
    return out
def gpairs(n, k):
    return [R.sample(range(n), 2) for _ in range(k)]
check(friends, friends_b, lambda: (lambda n: [n, gpairs(n, ri(0, 3)), gpairs(n, ri(1, 8))])(ri(2, 7)), 300)
P(2076, "friendRequests", [["n", "number"], ["restrictions", "number[][]"], ["requests", "number[][]"]], "boolean[]",
"""There are `n` people numbered `0` to `n - 1`. Friendship is transitive: friends of friends (and so on) count as indirect friends. Each `restrictions[i] = [x, y]` says `x` and `y` must never become friends, directly or indirectly.

The `requests[j] = [u, v]` are processed in order. A request succeeds if accepting it (making `u` and `v` direct friends) would not make any restricted pair friends; successful requests take effect immediately, failed ones change nothing. A request between people who are already friends succeeds. Return, for each request in order, whether it succeeds.

Constraints: 2 ≤ n ≤ 1000, 0 ≤ restrictions.length ≤ 1000, 1 ≤ requests.length ≤ 1000, x ≠ y, u ≠ v, all indices in [0, n − 1].""", friends,
 [[3, [[0, 1]], [[0, 2], [2, 1]]], [4, [[0, 3]], [[1, 2], [0, 1], [2, 3], [3, 0]]], [5, [[0, 1], [1, 2], [2, 3]], [[0, 4], [1, 2], [3, 1], [3, 4]]],
  [2, [], [[0, 1], [1, 0]]], [2, [[1, 0]], [[0, 1], [0, 1]]], [6, [[0, 5]], [[0, 1], [1, 2], [3, 4], [4, 5], [2, 3], [1, 0]]]] +
 [(lambda n: [n, gpairs(n, ri(1, 6)), gpairs(n, ri(5, 15))])(ri(4, 12)) for _ in range(4)] +
 [[1000, gpairs(1000, 700), gpairs(1000, 1000)], [200, gpairs(200, 300), gpairs(200, 600)]])

# ---------------- 2092 Find All People With Secret ----------------
def secret(n, meetings, firstPerson):
    d = DSU(n); d.union(0, firstPerson)
    ms = sorted(meetings, key=lambda m: m[2]); i = 0
    while i < len(ms):
        j = i
        while j < len(ms) and ms[j][2] == ms[i][2]: j += 1
        for x, y, _ in ms[i:j]: d.union(x, y)
        for x, y, _ in ms[i:j]:
            for z in (x, y):
                if d.find(z) != d.find(0): d.p[z] = z; d.sz[z] = 1
        i = j
    r = d.find(0)
    return [p for p in range(n) if d.find(p) == r]
def secret_b(n, meetings, firstPerson):
    know = [False] * n; know[0] = know[firstPerson] = True
    for t in sorted({m[2] for m in meetings}):
        ch = True
        while ch:
            ch = False
            for x, y, tt in meetings:
                if tt == t and know[x] != know[y]: know[x] = know[y] = True; ch = True
    return [p for p in range(n) if know[p]]
def gmeet(n, k, tmax):
    return [R.sample(range(n), 2) + [ri(1, tmax)] for _ in range(k)]
check(lambda *a: sorted(secret(*a)), secret_b, lambda: (lambda n: [n, gmeet(n, ri(1, 10), 4), ri(1, n - 1)])(ri(2, 8)), 300)
P(2092, "findAllPeople", [["n", "number"], ["meetings", "number[][]"], ["firstPerson", "number"]], "number[]",
"""There are `n` people numbered `0` to `n - 1`. At time 0, person `0` tells a secret to `firstPerson`. Each `meetings[i] = [x, y, time]` means `x` and `y` meet at that time. Whenever a person who knows the secret is in a meeting, the other person learns it at that moment. Sharing is instant: a person may attend several meetings at the same time and pass on a secret learned in one of them to the others at that same time.

Return all people who know the secret after every meeting has taken place, in any order.

Constraints: 2 ≤ n ≤ 10⁵, 1 ≤ meetings.length ≤ 10⁵, 0 ≤ x, y < n, x ≠ y, 1 ≤ time ≤ 10⁵, 1 ≤ firstPerson < n.""", secret,
 [[5, [[1, 2, 4], [2, 3, 2], [3, 4, 4], [0, 4, 9]], 1], [6, [[2, 3, 3], [1, 2, 3], [4, 5, 1], [3, 4, 3]], 1],
  [4, [[0, 2, 5], [2, 3, 5], [1, 3, 2]], 3], [2, [[0, 1, 1]], 1], [3, [[1, 2, 1], [1, 2, 1]], 1], [4, [[2, 3, 1]], 1]] +
 [(lambda n: [n, gmeet(n, ri(5, 20), 6), ri(1, n - 1)])(ri(5, 15)) for _ in range(4)] +
 [[100000, gmeet(2000, 1500, 50), 1], [1500, gmeet(1500, 1200, 1000), 7]], cmp="sorted")

# ---------------- 2316 Count Unreachable Pairs of Nodes in an Undirected Graph ----------------
def unreach(n, edges):
    d = DSU(n)
    for a, b in edges: d.union(a, b)
    tot = 0; seen = 0
    for v in range(n):
        if d.find(v) == v: tot += d.sz[v] * seen; seen += d.sz[v]
    return tot
def unreach_b(n, edges):
    lab = comps(n, edges)
    return sum(lab[i] != lab[j] for i in range(n) for j in range(i + 1, n))
check(unreach, unreach_b, lambda: (lambda n: [n, gnet(n, ri(0, n * (n - 1) // 2))])(ri(2, 9)), 300)
P(2316, "countPairs", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes numbered `0` to `n - 1` and edges `edges[i] = [a, b]` (no repeated edges). Return the number of unordered pairs of distinct nodes that cannot reach each other.

Constraints: 1 ≤ n ≤ 10⁵, 0 ≤ edges.length ≤ 2·10⁵, a ≠ b, no repeated edges.""", unreach,
 [[3, [[0, 1], [0, 2], [1, 2]]], [6, [[0, 2], [0, 4], [1, 5]]], [4, [[2, 3]]], [1, []], [5, []], [2, [[1, 0]]]] +
 [(lambda n: [n, gnet(n, ri(0, n))])(ri(5, 15)) for _ in range(4)] +
 [[100000, gnet(2000, 1300)], [3000, gnet(3000, 2000)]])

# ---------------- 2421 Number of Good Paths ----------------
def goodpaths(vals, edges):
    n = len(vals); g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    d = DSU(n); byv = defaultdict(list)
    for i, v in enumerate(vals): byv[v].append(i)
    tot = 0
    for v in sorted(byv):
        for u in byv[v]:
            for w in g[u]:
                if vals[w] <= v: d.union(u, w)
        c = Counter(d.find(u) for u in byv[v])
        tot += sum(k * (k + 1) // 2 for k in c.values())
    return tot
def goodpaths_b(vals, edges):
    n = len(vals); g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    tot = 0
    for s in range(n):
        par = {s: -1}; q = [s]
        for u in q:
            for w in g[u]:
                if w not in par: par[w] = u; q.append(w)
        for t in range(s, n):
            if vals[t] != vals[s]: continue
            x = t; ok = True
            while x != -1:
                if vals[x] > vals[s]: ok = False
                x = par[x]
            tot += ok
    return tot
check(goodpaths, goodpaths_b, lambda: (lambda n: [arr(n, 1, 3), rtree_edges(n)])(ri(1, 9)), 300)
P(2421, "numberOfGoodPaths", [["vals", "number[]"], ["edges", "number[][]"]], "number",
"""A tree has `n` nodes numbered `0` to `n - 1`; node `i` carries the value `vals[i]`, and `edges` lists its `n - 1` undirected edges.

A *good path* is a simple path whose two end nodes have the same value and on which no node has a larger value than the ends. A single node is a good path, and a path and its reverse count once. Return the number of good paths.

Constraints: 1 ≤ n ≤ 3·10⁴, 0 ≤ vals[i] ≤ 10⁵, edges form a tree.""", goodpaths,
 [[[2, 1, 2, 3, 2], [[0, 1], [1, 2], [1, 3], [3, 4]]], [[4, 4, 4], [[0, 1], [1, 2]]], [[5], []], [[1, 3, 1], [[0, 1], [1, 2]]],
  [[3, 1, 1, 3], [[0, 1], [1, 2], [2, 3]]], [[7, 7], [[1, 0]]]] +
 [(lambda n: [arr(n, 1, 4), rtree_edges(n)])(ri(6, 15)) for _ in range(4)] +
 [(lambda n: [arr(n, 0, 5), rtree_edges(n)])(1500), (lambda n: [arr(n, 0, 100000), rtree_edges(n)])(800)])

# ---------------- 2492 Minimum Score of a Path Between Two Cities ----------------
def minscore(n, roads):
    d = DSU(n + 1)
    for a, b, _ in roads: d.union(a, b)
    r = d.find(1)
    return min(w for a, b, w in roads if d.find(a) == r)
def minscore_b(n, roads):
    g = defaultdict(list)
    for a, b, w in roads: g[a].append((b, w)); g[b].append((a, w))
    seen = set(); st = [(1, 10**18)]
    while st:
        s = st.pop()
        if s in seen: continue
        seen.add(s)
        for v, w in g[s[0]]: st.append((v, min(s[1], w)))
    return min(m for u, m in seen if u == n)
def groads(n, m, wmax):
    base = [[e[0], e[1], ri(1, wmax)] for e in rtree_edges(n, base=1)]
    # path from 1 to n guaranteed by tree on all nodes; optionally drop a piece by using a disconnected extra part
    return base + [e for e in rgraph(n, m, (1, wmax), base=1)]
def groads_split(n, k, wmax):
    """component containing 1 and n is nodes 1..k plus n; rest separate"""
    a = list(range(1, k + 1)) + [n]; b = [x for x in range(1, n + 1) if x not in a]
    out = []
    for grp in (a, b):
        for i in range(1, len(grp)): out.append([grp[ri(0, i - 1)], grp[i], ri(1, wmax)])
    return out
check(minscore, minscore_b, lambda: (lambda n: [n, groads_split(n, ri(1, n - 1), 9) + rgraph(n, 0, None)])(ri(2, 7)), 300)
check(minscore, minscore_b, lambda: (lambda n: [n, groads(n, ri(0, 4), 9)])(ri(2, 6)), 200)
P(2492, "minScore", [["n", "number"], ["roads", "number[][]"]], "number",
"""There are `n` cities numbered `1` to `n` and undirected roads `roads[i] = [a, b, distance]`. The graph may be disconnected, but there is at least one path between city `1` and city `n`.

The *score* of a path is the smallest distance among the roads it uses. A path may revisit roads and cities, including cities `1` and `n`. Return the minimum score of any path from city `1` to city `n`.

Constraints: 2 ≤ n ≤ 10⁵, 1 ≤ roads.length ≤ 10⁵, a ≠ b, 1 ≤ distance ≤ 10⁴, no repeated pairs of cities.""", minscore,
 [[4, [[1, 2, 8], [2, 4, 6], [2, 3, 3]]],
  [5, [[1, 5, 9], [2, 3, 1], [3, 4, 2]]], [3, [[1, 2, 5], [2, 3, 7], [1, 3, 6]]], [2, [[1, 2, 10000]]],
  [6, [[1, 6, 4], [6, 2, 4], [3, 4, 1], [4, 5, 1]]], [4, [[1, 4, 9], [3, 2, 1]]]] +
 [(lambda n: [n, groads_split(n, ri(1, n - 1), 50)])(ri(5, 15)) for _ in range(4)] +
 [[100000, [[1, 100000, 5000]] + [[i, i + 1, ri(5001, 10**4)] for i in range(2, 1000)] + [[1000, 1001, 1]]],
  (lambda n: [n, groads_split(n, 700, 10**4)])(1500)])

# ---------------- 1368 Minimum Cost to Make at Least One Valid Path in a Grid ----------------
DIRS = {1: (0, 1), 2: (0, -1), 3: (1, 0), 4: (-1, 0)}
def signcost(grid):
    m, n = len(grid), len(grid[0]); INF = 10**9
    dist = [[INF] * n for _ in range(m)]; dist[0][0] = 0; dq = deque([(0, 0, 0)])
    while dq:
        d, i, j = dq.popleft()
        if d > dist[i][j]: continue
        for s, (di, dj) in DIRS.items():
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n:
                nd = d + (grid[i][j] != s)
                if nd < dist[a][b]:
                    dist[a][b] = nd
                    if nd == d: dq.appendleft((nd, a, b))
                    else: dq.append((nd, a, b))
    return dist[m - 1][n - 1]
def signcost_b(grid):
    m, n = len(grid), len(grid[0]); INF = 10**9
    dist = [[INF] * n for _ in range(m)]; dist[0][0] = 0
    for _ in range(m * n):
        for i in range(m):
            for j in range(n):
                for s, (di, dj) in DIRS.items():
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n:
                        dist[a][b] = min(dist[a][b], dist[i][j] + (grid[i][j] != s))
    return dist[m - 1][n - 1]
check(signcost, signcost_b, lambda: [grid(ri(1, 4), ri(1, 4), 1, 4)], 200)
P(1368, "minCost", [["grid", "number[][]"]], "number",
"""Each cell of an `m × n` grid holds a sign pointing to a neighbour: 1 means right, 2 left, 3 down, 4 up. Standing on a cell, you move to the cell its sign points at (a sign may point outside the grid).

You may change the sign of any cell, at a cost of 1 per cell, and each cell's sign can be changed at most once. Return the minimum total cost so that following the signs from the top-left cell `(0, 0)` reaches the bottom-right cell `(m - 1, n - 1)`.

Constraints: 1 ≤ m, n ≤ 100, 1 ≤ grid[i][j] ≤ 4.""", signcost,
 [[[[1, 1, 3], [2, 2, 2], [4, 4, 1]]], [[[1, 3], [4, 1]]], [[[2, 2, 2], [2, 2, 2]]], [[[4]]], [[[3], [3], [3]]], [[[2, 4, 4, 4]]]] +
 [[grid(ri(2, 7), ri(2, 7), 1, 4)] for _ in range(4)] +
 [[grid(60, 60, 1, 4)], [grid(100, 30, 1, 4)]])

# ---------------- 2290 Minimum Obstacle Removal to Reach Corner ----------------
def obst(grid):
    m, n = len(grid), len(grid[0]); INF = 10**9
    dist = [[INF] * n for _ in range(m)]; dist[0][0] = 0; dq = deque([(0, 0, 0)])
    while dq:
        d, i, j = dq.popleft()
        if d > dist[i][j]: continue
        for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)):
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and d + grid[a][b] < dist[a][b]:
                dist[a][b] = d + grid[a][b]
                (dq.append if grid[a][b] else dq.appendleft)((dist[a][b], a, b))
    return dist[m - 1][n - 1]
def obst_b(grid):
    m, n = len(grid), len(grid[0]); INF = 10**9
    dist = [[INF] * n for _ in range(m)]; dist[0][0] = 0; pq = [(0, 0, 0)]
    while pq:
        d, i, j = heapq.heappop(pq)
        if d > dist[i][j]: continue
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n and d + grid[a][b] < dist[a][b]:
                dist[a][b] = d + grid[a][b]; heapq.heappush(pq, (dist[a][b], a, b))
    return dist[m - 1][n - 1]
def gobst(m, n):
    g = grid(m, n, 0, 1); g[0][0] = 0; g[m - 1][n - 1] = 0; return g
check(obst, obst_b, lambda: [gobst(ri(1, 6), ri(1, 6))], 300)
P(2290, "minimumObstacles", [["grid", "number[][]"]], "number",
"""In an `m × n` grid each cell is `0` (empty) or `1` (an obstacle you may remove). You start at the top-left cell and may move up, down, left or right through empty cells. Return the minimum number of obstacles to remove so that you can reach the bottom-right cell. Both corner cells are empty.

Constraints: 1 ≤ m, n ≤ 10⁵, 2 ≤ m·n ≤ 10⁵, grid[i][j] is 0 or 1, grid[0][0] = grid[m − 1][n − 1] = 0.""", obst,
 [[[[0, 1, 1], [1, 1, 0], [1, 1, 0]]], [[[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]]], [[[0, 1, 1, 1, 0]]], [[[0, 0]]],
  [[[0], [1], [1], [0]]], [[[0, 1], [1, 0]]]] +
 [[gobst(ri(2, 7), ri(2, 7))] for _ in range(4)] +
 [[gobst(80, 80)], [gobst(2, 3000)]])

dump(__file__)

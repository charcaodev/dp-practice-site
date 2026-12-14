from pk import *
from bisect import bisect_right

# ---------------- 4068 Maximum Earnings From Meetings With Idle Gaps ----------------
def earn(meetings):
    ms = sorted(meetings, key=lambda m: m[1])
    ends = [m[1] for m in ms]
    NEG = float("-inf"); pm = [NEG]   # pm[k]: max of dp[j] - end_j over the first k meetings
    best = NEG
    for s, e, r in ms:
        k = bisect_right(ends, s)
        v = r + max(0, pm[k] + s)
        best = max(best, v)
        pm.append(max(pm[-1], v - e))
    return best
def earn_b(meetings):
    n = len(meetings); best = None
    for m in range(1, 1 << n):
        S = sorted(meetings[i] for i in range(n) if m >> i & 1)
        if any(a[1] > b[0] for a, b in zip(S, S[1:])): continue
        v = sum(x[2] for x in S) + sum(b[0] - a[1] for a, b in zip(S, S[1:]))
        if best is None or v > best: best = v
    return best
def rmeet(n, T, rv):
    out = []
    for _ in range(n):
        s = ri(0, T - 1); out.append([s, ri(s + 1, min(T, s + max(1, T // 4))), ri(1, rv)])
    return out
check(earn, earn_b, lambda: [rmeet(ri(1, 9), ri(2, 15), 6)], 300)
P(4068, "maxEarnings", [["meetings", "number[][]"]], "number",
"""Each `meetings[i] = [start_i, end_i, revenue_i]` occupies the half-open time interval `[start_i, end_i)`. Pick a non-empty set of meetings whose intervals do not overlap (one may start exactly when another ends).

You earn the revenue of every picked meeting. In addition, ordering the picked meetings by time, for each pair of consecutive picked meetings you earn the idle time between them: the later one's start minus the earlier one's end.

Return the largest total you can earn.

Constraints: 1 ≤ meetings.length ≤ 800, 0 ≤ start_i < end_i ≤ 10⁹, 1 ≤ revenue_i ≤ 10⁹.""", earn,
 [[[[2, 5, 4], [6, 8, 3]]], [[[3, 5, 4], [4, 7, 8], [8, 10, 3]]], [[[1, 2, 2], [4, 5, 2], [7, 9, 3]]],
  [[[0, 10, 1]]], [[[0, 5, 3], [0, 5, 7], [5, 9, 1]]], [[[0, 100, 50], [10, 20, 1], [80, 90, 1]]]] +
 [[rmeet(ri(10, 40), 100, 50)] for _ in range(3)] +
 [[rmeet(800, 10**9, 10**9)], [rmeet(500, 5000, 100)]])

# ---------------- 4100 Minimum Cost Balanced Path in a Tree ----------------
def balpath(edges, values):
    n = len(values); adj = [[] for _ in range(n)]
    for u, v, c in edges: adj[u].append((v, c)); adj[v].append((u, c))
    p = [bin(x).count("1") & 1 for x in values]
    INF = float("inf")
    par = [-1] * n; pc = [0] * n; order = []; seen = [False] * n; seen[0] = True; st = [0]
    while st:
        u = st.pop(); order.append(u)
        for v, c in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; pc[v] = c; st.append(v)
    down = [[INF, INF] for _ in range(n)]
    for u in range(n): down[u][p[u]] = 0
    best = INF
    for v in reversed(order):
        u = par[v]
        if u < 0: continue
        c = pc[v]; du = down[u]; dv = down[v]
        for b in (0, 1):                      # path parity of u-part equals that of v-part -> XOR 0
            if du[b] + dv[b] + c < best: best = du[b] + dv[b] + c
        for b in (0, 1):
            nb = b ^ p[u]
            if dv[b] + c < du[nb]: du[nb] = dv[b] + c
    return -1 if best == INF else best
def balpath_b(edges, values):
    n = len(values); adj = [[] for _ in range(n)]
    for u, v, c in edges: adj[u].append((v, c)); adj[v].append((u, c))
    best = None
    for s in range(n):
        st = [(s, -1, 0, values[s])]
        while st:
            u, f, d, x = st.pop()
            if u != s and bin(x).count("1") % 2 == 0 and (best is None or d < best): best = d
            for v, c in adj[u]:
                if v != f: st.append((v, u, d + c, x ^ values[v]))
    return -1 if best is None else best
def rtreew(n, cmax): return [[ri(0, i - 1), i, ri(1, cmax)] for i in range(1, n)]
check(balpath, balpath_b, lambda: (lambda n: [rtreew(n, 9), arr(n, 1, 15)])(ri(2, 10)), 400)
P(4100, "minCost", [["edges", "number[][]"], ["values", "number[]"]], "number",
"""A tree has `n` nodes numbered `0` to `n − 1`; `edges[i] = [u, v, c]` joins `u` and `v` with cost `c`, and node `i` holds `values[i]`.

A path between two different nodes is *balanced* if the bitwise XOR of the values of all nodes on it, both endpoints included, has an even number of set bits. Its cost is the sum of its edge costs.

Return the smallest cost of a balanced path, or −1 if there is none.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ c ≤ 10⁹, 1 ≤ values[i] ≤ 10⁹.""", balpath,
 [[[[0, 1, 4], [0, 2, 6], [0, 3, 3], [3, 4, 5]], [3, 1, 7, 1, 3]], [[[0, 1, 5], [1, 2, 10]], [1, 7, 3]],
  [[[0, 1, 5], [0, 2, 7], [0, 3, 9]], [1, 3, 5, 9]],
  [[[0, 1, 1]], [1, 2]], [[[0, 1, 2]], [3, 5]], [[[0, 1, 3], [1, 2, 4], [2, 3, 5]], [1, 1, 1, 1]]] +
 [(lambda n: [rtreew(n, 100), arr(n, 1, 1000)])(ri(10, 40)) for _ in range(3)] +
 [(lambda n: [rtreew(n, 10**9), [R.choice([1, 2, 4, 8, 16]) for _ in range(n)]])(500),
  (lambda n: [[[i - 1, i, ri(1, 10**9)] for i in range(1, n)], arr(n, 1, 10**9)])(400)])

# ---------------- 4108 Minimum Cost to Connect Red Nodes ----------------
def redconn(n, colors, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    par = [-1] * n; order = []; seen = [False] * n; seen[0] = True; st = [0]
    while st:
        u = st.pop(); order.append(u)
        for v in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; st.append(v)
    sz = [1] * n
    for u in reversed(order):
        if par[u] >= 0: sz[par[u]] += sz[u]
    f = [0] * n; g = [0] * n
    for u in range(n):
        f[u] = 0 if colors[u] == "R" else sz[u]
        g[u] = sz[u] if colors[u] == "R" else 0
    for u in reversed(order):
        p = par[u]
        if p >= 0: f[p] += min(f[u], g[u]); g[p] += g[u]
    return min(g[0], min(g[0] - g[u] + f[u] for u in range(n)))
def redconn_b(n, colors, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    par = [-1] * n; order = []; seen = [False] * n; seen[0] = True; st = [0]
    while st:
        u = st.pop(); order.append(u)
        for v in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; st.append(v)
    sz = [1] * n
    for u in reversed(order):
        if par[u] >= 0: sz[par[u]] += sz[u]
    best = None
    for m in range(1 << n):
        cost = sum(sz[i] for i in range(n) if (m >> i & 1) != (colors[i] == "R"))
        reds = [i for i in range(n) if m >> i & 1]
        if reds:
            vis = {reds[0]}; st = [reds[0]]
            while st:
                u = st.pop()
                for v in adj[u]:
                    if m >> v & 1 and v not in vis: vis.add(v); st.append(v)
            if len(vis) != len(reds): continue
        if best is None or cost < best: best = cost
    return best
def rtree_e(n): return [[ri(0, i - 1), i] for i in range(1, n)]
check(redconn, redconn_b, lambda: (lambda n: [n, word(n, "RB"), rtree_e(n)])(ri(1, 10)), 400)
P(4108, "minCost", [["n", "number"], ["colors", "string"], ["edges", "number[][]"]], "number",
"""A tree has `n` nodes numbered `0` to `n − 1` and is rooted at node 0; `edges[i] = [u, v]` is an edge. Node `i` is red if `colors[i] == 'R'` and blue if it is `'B'`.

You may flip the colour of any nodes (red to blue or blue to red). Flipping node `u` changes only `u` itself and costs the number of nodes in the subtree of `u` (including `u`). Each node is flipped at most once.

After the flips, the red nodes must form a single connected part of the tree (having no red nodes at all is also fine). Return the minimum total cost.

Constraints: 1 ≤ n ≤ 1800, `colors` consists of 'R' and 'B'.""", redconn,
 [[3, "RBR", [[0, 1], [1, 2]]], [3, "RBR", [[0, 1], [0, 2]]], [4, "BRRR", [[0, 1], [0, 2], [0, 3]]], [3, "BBB", [[0, 1], [1, 2]]],
  [1, "R", []], [5, "RRRRR", [[0, 1], [1, 2], [2, 3], [3, 4]]], [5, "RBBBR", [[0, 1], [1, 2], [2, 3], [3, 4]]]] +
 [(lambda n: [n, word(n, "RB"), rtree_e(n)])(ri(10, 40)) for _ in range(3)] +
 [(lambda n: [n, word(n, "RBB"), rtree_e(n)])(1800), (lambda n: [n, word(n, "RRB"), [[i - 1, i] for i in range(1, n)]])(1500)])

dump(__file__)

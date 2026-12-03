from pk import *

# ---------------- shared helpers ----------------
def rtree_edges(n, base=0):
    """random tree on nodes base..base+n-1, shuffled labels and edge order"""
    lab = list(range(base, base + n)); R.shuffle(lab)
    e = [[lab[ri(0, i - 1)], lab[i]] for i in range(1, n)]
    R.shuffle(e)
    return [[b, a] if R.random() < .5 else [a, b] for a, b in e]
def adj_of(n, edges, base=0):
    g = [[] for _ in range(n + base)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    return g
def tree_order(n, g, root=0):
    par = [-1] * n; order = [root]; seen = [False] * n; seen[root] = True
    for u in order:
        for v in g[u]:
            if not seen[v]: seen[v] = True; par[v] = u; order.append(v)
    return par, order
def rand_graph(n, m):
    s = set()
    while len(s) < m:
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: s.add((min(a, b), max(a, b)))
    e = [list(p) for p in s]; R.shuffle(e); return e
def comps_bfs(n, edges):
    g = adj_of(n, edges); seen = [False] * n; c = 0
    for s in range(n):
        if seen[s]: continue
        c += 1; seen[s] = True; st = [s]
        while st:
            u = st.pop()
            for v in g[u]:
                if not seen[v]: seen[v] = True; st.append(v)
    return c

# ---------------- 2246 Longest Path With Different Adjacent Characters ----------------
def lpath(parent, s):
    n = len(parent); kids = [[] for _ in range(n)]
    for i in range(1, n): kids[parent[i]].append(i)
    order = [0]
    for u in order: order.extend(kids[u])
    down = [1] * n; best = 1
    for u in reversed(order):
        a = b = 0
        for v in kids[u]:
            if s[v] != s[u]:
                d = down[v]
                if d > a: a, b = d, a
                elif d > b: b = d
        down[u] = a + 1; best = max(best, a + b + 1)
    return best
def lpath_b(parent, s):
    n = len(parent); g = [[] for _ in range(n)]
    for i in range(1, n): g[i].append(parent[i]); g[parent[i]].append(i)
    best = 1
    for src in range(n):
        par = {src: -1}; q = [src]
        for u in q:
            for v in g[u]:
                if v not in par: par[v] = u; q.append(v)
        for dst in range(n):
            path = [dst]
            while path[-1] != src: path.append(par[path[-1]])
            if all(s[a] != s[b] for a, b in zip(path, path[1:])): best = max(best, len(path))
    return best
def gen_parent(n):
    return [-1] + [ri(0, i - 1) for i in range(1, n)]
check(lpath, lpath_b, lambda: (lambda n: [gen_parent(n), word(n, "ab" if R.random() < .5 else "abc")])(ri(1, 9)))
assert lpath([-1, 0, 0, 1, 1, 2], "abacbe") == 3
P(2246, "longestPath", [["parent", "number[]"], ["s", "string"]], "number",
"""A tree has `n` nodes numbered `0` to `n - 1`, rooted at node `0`. It is given by the array `parent`, where `parent[i]` is the parent of node `i` and `parent[0] = -1`. Node `i` is labelled with the character `s[i]`.

Return the number of nodes on the longest path in the tree in which no two neighbouring nodes on the path carry the same character. A path is a sequence of distinct nodes where consecutive nodes are joined by an edge; it need not pass through the root, and a single node counts as a path.

Constraints: 1 ≤ n ≤ 2000, parent.length = s.length = n, parent[0] = -1, 0 ≤ parent[i] < i for i ≥ 1, s consists of lowercase English letters.""", lpath,
 [[[-1, 0, 0, 1, 1, 2], "abacbe"], [[-1, 0, 0, 0], "aabc"], [[-1, 0, 1], "aaa"], [[-1], "z"],
  [[-1] + list(range(9)), "ababababab"], [[-1, 0, 0, 0, 0], "abbbb"]] +
 [(lambda n: [gen_parent(n), word(n, "abc")])(ri(10, 60)) for _ in range(3)] +
 [[[-1] + [ri(max(0, i - 3), i - 1) for i in range(1, 2000)], word(2000, "abcd")],
  [gen_parent(2000), word(2000, "ab")]])

# ---------------- 2467 Most Profitable Path in a Tree ----------------
def profit(edges, bob, amount):
    n = len(amount); g = adj_of(n, edges)
    par, order = tree_order(n, g)
    bt = [n + 5] * n; u = bob; t = 0
    while u != -1: bt[u] = t; t += 1; u = par[u]
    best = None; val = [0] * n
    depth = [0] * n
    for u in order[1:]: depth[u] = depth[par[u]] + 1
    for u in order:
        a = amount[u]
        if depth[u] < bt[u]: gain = a
        elif depth[u] == bt[u]: gain = a // 2
        else: gain = 0
        val[u] = gain + (val[par[u]] if u else 0)
        if u and len(g[u]) == 1:
            best = val[u] if best is None or val[u] > best else best
    return best
def profit_b(edges, bob, amount):
    n = len(amount); g = adj_of(n, edges)
    def path(a, b):
        prev = {a: None}; q = [a]
        for x in q:
            for y in g[x]:
                if y not in prev: prev[y] = x; q.append(y)
        p = [b]
        while p[-1] != a: p.append(prev[p[-1]])
        return p[::-1]
    bp = path(bob, 0); best = -10**18
    for leaf in range(1, n):
        if len(g[leaf]) != 1: continue
        ap = path(0, leaf); opened = set(); inc = 0
        for t in range(len(ap)):
            x = ap[t]; y = bp[t] if t < len(bp) else None
            if x == y:
                if x not in opened: inc += amount[x] // 2
                opened.add(x)
            else:
                if x not in opened: inc += amount[x]
                opened.add(x)
                if y is not None: opened.add(y)
        best = max(best, inc)
    return best
def gen_profit(n, hi):
    return [rtree_edges(n), ri(1, n - 1), [2 * ri(-hi, hi) for _ in range(n)]]
check(profit, profit_b, lambda: gen_profit(ri(2, 9), 10))
assert profit([[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]) == 6
P(2467, "mostProfitablePath", [["edges", "number[][]"], ["bob", "number"], ["amount", "number[]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`, given by its `n - 1` edges. Each node has a gate; `amount[i]` is even, and opening the gate at node `i` costs `-amount[i]` if `amount[i]` is negative, or pays out `amount[i]` if it is positive.

Alice starts at node `0` and Bob at node `bob`. Every second, both move one edge at the same time: Alice walks towards some leaf of her choice (a leaf is a node other than `0` with exactly one neighbour) and stops when she reaches it; Bob walks along the unique path towards node `0` and stops there.

Whenever someone arrives at a node (including their starting node at time 0) whose gate is still closed, they open it. If Alice reaches a node alone and its gate is closed, she gets the full `amount`; if the gate was already opened by Bob earlier, she gets nothing; if both arrive at the same moment, they share it and Alice gets exactly half. Alice's net income is the sum of what she gets (payouts positive, costs negative).

Return the maximum net income Alice can achieve by choosing her leaf.

Constraints: 2 ≤ n ≤ 1000, edges form a tree, 1 ≤ bob < n, amount.length = n, amount[i] is even, -10⁴ ≤ amount[i] ≤ 10⁴.""", profit,
 [[[[0, 1], [1, 2], [1, 3], [3, 4]], 3, [-2, 4, 2, -4, 6]], [[[0, 1]], 1, [-7000, 7000]], [[[0, 1], [0, 2], [2, 3]], 3, [10, -4, 8, 6]],
  [[[0, 1], [1, 2], [2, 3], [3, 4]], 4, [2, 2, 2, 2, 2]], [[[0, 1], [0, 2]], 2, [-10, -20, 100]]] +
 [gen_profit(ri(5, 40), 50) for _ in range(4)] +
 [[[[i, i + 1] for i in range(999)], 999, [2 * ri(-5000, 5000) for _ in range(1000)]], gen_profit(800, 5000)])

# ---------------- 2477 Minimum Fuel Cost to Report to the Capital ----------------
def fuel(roads, seats):
    n = len(roads) + 1; g = adj_of(n, roads)
    par, order = tree_order(n, g); sz = [1] * n; ans = 0
    for u in reversed(order[1:]):
        ans += (sz[u] + seats - 1) // seats; sz[par[u]] += sz[u]
    return ans
def fuel_b(roads, seats):
    n = len(roads) + 1; ans = 0
    for i, (a, b) in enumerate(roads):
        rest = roads[:i] + roads[i + 1:]; g = adj_of(n, rest)
        seen = {a}; st = [a]
        while st:
            u = st.pop()
            for v in g[u]:
                if v not in seen: seen.add(v); st.append(v)
        side = len(seen) if 0 not in seen else n - len(seen)
        ans += -(-side // seats)
    return ans
check(fuel, fuel_b, lambda: [rtree_edges(ri(1, 9)), ri(1, 4)])
P(2477, "minimumFuelCost", [["roads", "number[][]"], ["seats", "number"]], "number",
"""A country has `n` cities numbered `0` to `n - 1` connected by `n - 1` bidirectional roads forming a tree; `roads` lists them. City `0` is the capital. Every other city has one representative who must travel to the capital, and every city has a car with `seats` seats.

A representative may drive their own car or ride in another car that passes through their city; cars can pick people up along the way. Driving a car across one road costs one litre of fuel, no matter how many people are in it.

Return the minimum total fuel needed for all representatives to reach the capital.

Constraints: 1 ≤ n ≤ 1500, roads.length = n - 1, roads form a tree, 1 ≤ seats ≤ 10⁵.""", fuel,
 [[[[0, 1], [0, 2], [0, 3]], 5], [[[3, 1], [3, 2], [1, 0], [0, 4], [0, 5], [4, 6]], 2], [[], 1],
  [[[0, 1]], 3], [[[i, i + 1] for i in range(9)], 1]] +
 [[rtree_edges(ri(5, 50)), ri(1, 6)] for _ in range(4)] +
 [[rtree_edges(1500), 3], [[[i, i + 1] for i in range(999)], 100000]])

# ---------------- 2479 Maximum XOR of Two Non-Overlapping Subtrees ----------------
def maxxor(n, edges, values):
    g = adj_of(n, edges); par, order = tree_order(n, g)
    sm = values[:]
    for u in reversed(order[1:]): sm[par[u]] += sm[u]
    B = 46; nxt = [[0, 0]]; best = 0; has = False
    def ins(x):
        c = 0
        for b in range(B, -1, -1):
            k = x >> b & 1
            if not nxt[c][k]: nxt.append([0, 0]); nxt[c][k] = len(nxt) - 1
            c = nxt[c][k]
    def qry(x):
        c = 0; r = 0
        for b in range(B, -1, -1):
            k = (x >> b & 1) ^ 1
            if nxt[c][k]: r |= 1 << b; c = nxt[c][k]
            else: c = nxt[c][k ^ 1]
        return r
    kids = [[] for _ in range(n)]
    for u in order[1:]: kids[par[u]].append(u)
    st = [(0, 0)]
    while st:
        u, i = st.pop()
        if i == 0 and has: best = max(best, qry(sm[u]))
        if i < len(kids[u]): st.append((u, i + 1)); st.append((kids[u][i], 0))
        else: ins(sm[u]); has = True
    return best
def maxxor_b(n, edges, values):
    g = adj_of(n, edges); par, order = tree_order(n, g)
    sm = values[:]
    for u in reversed(order[1:]): sm[par[u]] += sm[u]
    anc = []
    for u in range(n):
        a = set(); x = u
        while x != -1: a.add(x); x = par[x]
        anc.append(a)
    best = 0
    for u in range(n):
        for v in range(u + 1, n):
            if u not in anc[v] and v not in anc[u]: best = max(best, sm[u] ^ sm[v])
    return best
check(maxxor, maxxor_b, lambda: (lambda n: [n, rtree_edges(n), arr(n, 1, 20)])(ri(2, 10)))
assert maxxor(3, [[0, 1], [1, 2]], [4, 6, 1]) == 0
P(2479, "maxXor", [["n", "number"], ["edges", "number[][]"], ["values", "number[]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`, given by its edges, and is rooted at node `0`. Node `i` has value `values[i]`. The subtree of a node consists of that node and all its descendants, and its sum is the total of their values.

Choose two subtrees that share no node (equivalently, two nodes neither of which is an ancestor of the other) and take the bitwise XOR of their sums. Return the largest XOR you can obtain, or `0` if no two disjoint subtrees exist.

Constraints: 2 ≤ n ≤ 1000, edges form a tree, 1 ≤ values[i] ≤ 10⁹.""", maxxor,
 [[6, [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5]], [2, 8, 3, 6, 2, 5]], [3, [[0, 1], [1, 2]], [4, 6, 1]], [4, [[0, 1], [0, 2], [0, 3]], [1, 2, 4, 8]],
  [2, [[0, 1]], [5, 5]], [3, [[0, 1], [0, 2]], [10**9, 10**9, 10**9]]] +
 [(lambda n: [n, rtree_edges(n), arr(n, 1, 1000)])(ri(5, 40)) for _ in range(3)] +
 [(lambda n: [n, rtree_edges(n), arr(n, 1, 10**9)])(ri(20, 60)) for _ in range(2)] +
 [[1000, rtree_edges(1000), arr(1000, 1, 10**9)]])

# ---------------- 2603 Collect Coins in a Tree ----------------
def coins_f(coins, edges):
    n = len(coins); g = [set() for _ in range(n)]
    for a, b in edges: g[a].add(b); g[b].add(a)
    alive = n; dead = [False] * n
    q = deque(u for u in range(n) if len(g[u]) == 1 and not coins[u])
    while q:
        u = q.popleft()
        if dead[u] or len(g[u]) != 1 or coins[u]: continue
        dead[u] = True; alive -= 1
        v = g[u].pop(); g[v].discard(u)
        if len(g[v]) == 1 and not coins[v]: q.append(v)
    for _ in range(2):
        leaves = [u for u in range(n) if not dead[u] and len(g[u]) <= 1]
        for u in leaves:
            dead[u] = True; alive -= 1
            for v in g[u]: g[v].discard(u)
            g[u].clear()
    return max(0, 2 * (alive - 1))
def coins_b(coins, edges):
    n = len(coins); g = adj_of(n, edges)
    dist = []
    for s in range(n):
        d = [-1] * n; d[s] = 0; q = [s]
        for u in q:
            for v in g[u]:
                if d[v] < 0: d[v] = d[u] + 1; q.append(v)
        dist.append(d)
    cs = [c for c in range(n) if coins[c]]
    best = None
    for m in range(1 << n):
        S = [u for u in range(n) if m >> u & 1]
        if not all(any(dist[u][c] <= 2 for u in S) for c in cs): continue
        if not S: cost = 0
        else:
            cost = 0
            for a, b in edges:  # edge needed if S has vertices on both sides
                sa = sum(1 for u in S if dist[u][a] < dist[u][b])
                if 0 < sa < len(S): cost += 2
        best = cost if best is None else min(best, cost)
    return best
check(coins_f, coins_b, lambda: (lambda n: [arr(n, 0, 1), rtree_edges(n)])(ri(1, 9)), 150)
assert coins_f([1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]) == 2
P(2603, "collectTheCoins", [["coins", "number[]"], ["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`, given by its edges. `coins[i]` is `1` if node `i` holds a coin and `0` otherwise.

You start at a node of your choice. At any time you may collect every coin at distance at most 2 (in edges) from your current node, or move to a neighbouring node. You must collect all coins and then return to the starting node.

Return the minimum number of edge traversals needed (an edge walked several times counts each time).

Constraints: 1 ≤ n ≤ 1000, coins.length = n, coins[i] is 0 or 1, edges form a tree.""", coins_f,
 [[[1, 0, 0, 0, 0, 1], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]], [[0, 0, 0, 1, 1, 0, 0, 1], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [5, 6], [5, 7]]],
  [[1, 0, 1], [[0, 1], [1, 2]]], [[1], []], [[0, 0, 0, 0], [[0, 1], [1, 2], [2, 3]]], [[1, 1, 1, 1, 1, 1, 1], [[i, i + 1] for i in range(6)]]] +
 [(lambda n: [arr(n, 0, 1), rtree_edges(n)])(ri(8, 40)) for _ in range(3)] +
 [[[1 if R.random() < .05 else 0 for _ in range(1000)], rtree_edges(1000)], [arr(1000, 0, 1), [[i, i + 1] for i in range(999)]]])

# ---------------- 261 Graph Valid Tree ----------------
def vtree(n, edges):
    if len(edges) != n - 1: return False
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        p[ra] = rb
    return True
def vtree_b(n, edges):
    return comps_bfs(n, edges) == 1 and len(edges) == n - 1
def gen_vt(n):
    t = R.random()
    if t < .4 or n == 1: return [n, rtree_edges(n)]
    if t < .7: e = rtree_edges(n); e.pop(ri(0, len(e) - 1)); return [n, e]
    return [n, rand_graph(n, min(n * (n - 1) // 2, ri(1, n)))]
check(vtree, vtree_b, lambda: gen_vt(ri(1, 8)))
big = rtree_edges(1500); big2 = [[i, i + 1] for i in range(1198)] + [[1198, 0]]; R.shuffle(big2)
P(261, "validTree", [["n", "number"], ["edges", "number[][]"]], "boolean",
"""You are given `n` nodes labelled `0` to `n - 1` and a list of undirected edges, with no repeated edge and no self-loop. Return `true` if these edges form a valid tree (connected and without cycles) and `false` otherwise.

Constraints: 1 ≤ n ≤ 1500, 0 ≤ edges.length ≤ 1500, edges[i] = [a, b] with 0 ≤ a, b < n and a ≠ b, no duplicate edges.""", vtree,
 [[5, [[0, 1], [0, 2], [0, 3], [1, 4]]], [5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]], [4, [[0, 1], [2, 3]]], [1, []], [2, []],
  [4, [[0, 1], [1, 2], [2, 0]]]] + [gen_vt(ri(5, 30)) for _ in range(4)] +
 [[1500, big], [1200, big2]])

# ---------------- 305 Number of Islands II ----------------
def islands2(m, n, positions):
    p = {}; cnt = 0; out = []
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for r, c in positions:
        k = r * n + c
        if k not in p:
            p[k] = k; cnt += 1
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                rr, cc = r + dr, c + dc
                if 0 <= rr < m and 0 <= cc < n and rr * n + cc in p:
                    a, b = f(k), f(rr * n + cc)
                    if a != b: p[a] = b; cnt -= 1
        out.append(cnt)
    return out
def islands2_b(m, n, positions):
    land = set(); out = []
    for r, c in positions:
        land.add((r, c)); seen = set(); cnt = 0
        for s in land:
            if s in seen: continue
            cnt += 1; seen.add(s); st = [s]
            while st:
                a, b = st.pop()
                for x in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                    if x in land and x not in seen: seen.add(x); st.append(x)
        out.append(cnt)
    return out
def gen_isl(m, n, k): return [m, n, [[ri(0, m - 1), ri(0, n - 1)] for _ in range(k)]]
check(islands2, islands2_b, lambda: gen_isl(ri(1, 5), ri(1, 5), ri(1, 12)))
P(305, "numIslands2", [["m", "number"], ["n", "number"], ["positions", "number[][]"]], "number[]",
"""An `m x n` grid starts as all water. The operations in `positions` turn cells into land one at a time: `positions[i] = [r, c]` makes cell `(r, c)` land (if it is already land, nothing changes).

An island is a maximal group of land cells connected horizontally or vertically. Return an array whose `i`-th entry is the number of islands after the first `i + 1` operations.

Constraints: 1 ≤ m, n ≤ 1000, 1 ≤ m·n ≤ 10⁴, 1 ≤ positions.length ≤ 1500, 0 ≤ r < m, 0 ≤ c < n.""", islands2,
 [[3, 3, [[0, 0], [0, 1], [1, 2], [2, 1], [1, 1]]], [1, 1, [[0, 0], [0, 0]]], [2, 2, [[0, 0], [1, 1], [0, 1], [1, 0]]],
  [1, 5, [[0, 0], [0, 2], [0, 4], [0, 1], [0, 3]]], [3, 3, [[1, 1], [1, 1], [0, 0]]]] +
 [gen_isl(ri(2, 10), ri(2, 10), ri(5, 40)) for _ in range(4)] +
 [gen_isl(40, 40, 1500), gen_isl(30, 50, 1500)])

# ---------------- 323 Number of Connected Components in an Undirected Graph ----------------
def ncomp(n, edges):
    p = list(range(n)); c = n
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra != rb: p[ra] = rb; c -= 1
    return c
check(ncomp, comps_bfs, lambda: (lambda n: [n, rand_graph(n, ri(0, n * (n - 1) // 2))] if n > 1 else [1, []])(ri(1, 9)))
P(323, "countComponents", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` nodes labelled `0` to `n - 1`; `edges[i] = [a, b]` is an edge between `a` and `b`. Return the number of connected components.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1500, a ≠ b, no duplicate edges.""", ncomp,
 [[5, [[0, 1], [1, 2], [3, 4]]], [5, [[0, 1], [1, 2], [2, 3], [3, 4]]], [4, []], [1, []], [3, [[0, 1], [1, 2], [0, 2]]]] +
 [(lambda n: [n, rand_graph(n, ri(0, n))])(ri(5, 40)) for _ in range(4)] +
 [[1000, rand_graph(1000, 800)], [1000, rand_graph(1000, 1500)]])

# ---------------- 547 Number of Provinces ----------------
def provinces(isConnected):
    n = len(isConnected)
    return ncomp(n, [[i, j] for i in range(n) for j in range(i + 1, n) if isConnected[i][j]])
def provinces_b(isConnected):
    n = len(isConnected); r = [[bool(x) for x in row] for row in isConnected]
    for k in range(n):
        for i in range(n):
            if r[i][k]:
                for j in range(n):
                    if r[k][j]: r[i][j] = True
    return len({tuple(row) for row in r})
def gen_prov(n, p):
    a = [[0] * n for _ in range(n)]
    for i in range(n):
        a[i][i] = 1
        for j in range(i + 1, n):
            if R.random() < p: a[i][j] = a[j][i] = 1
    return [a]
check(provinces, provinces_b, lambda: gen_prov(ri(1, 8), R.random() * .5))
P(547, "findCircleNum", [["isConnected", "number[][]"]], "number",
"""There are `n` cities. `isConnected` is an `n x n` matrix where `isConnected[i][j] = 1` if cities `i` and `j` are directly connected and `0` otherwise. Connection is transitive: if `a` is connected to `b` and `b` to `c`, then `a` is indirectly connected to `c`. A province is a maximal group of cities that are directly or indirectly connected.

Return the number of provinces.

Constraints: 1 ≤ n ≤ 80, isConnected[i][j] is 0 or 1, isConnected[i][i] = 1, isConnected[i][j] = isConnected[j][i].""", provinces,
 [[[[1, 1, 0], [1, 1, 0], [0, 0, 1]]], [[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], [[[1, 0, 0, 1], [0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1]]],
  [[[1]]], [[[1] * 5 for _ in range(5)]]] +
 [gen_prov(ri(5, 15), .15) for _ in range(3)] + [gen_prov(80, .01), gen_prov(80, .03)])

# ---------------- 684 Redundant Connection ----------------
def redund(edges):
    n = len(edges); p = list(range(n + 1))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb: return [a, b]
        p[ra] = rb
def redund_b(edges):
    n = len(edges)
    for i in range(n - 1, -1, -1):
        rest = [[a - 1, b - 1] for a, b in edges[:i] + edges[i + 1:]]
        if comps_bfs(n, rest) == 1: return edges[i]
def gen_red(n):
    e = rtree_edges(n, 1); s = {tuple(sorted(x)) for x in e}
    while True:
        a, b = ri(1, n), ri(1, n)
        if a != b and (min(a, b), max(a, b)) not in s: break
    e.insert(ri(0, len(e)), [a, b]); return [e]
check(redund, redund_b, lambda: gen_red(ri(3, 9)))
P(684, "findRedundantConnection", [["edges", "number[][]"]], "number[]",
"""A graph started as a tree on the `n` nodes `1` to `n`; then one extra undirected edge between two different nodes, not already joined, was added. The resulting `n` edges are given in `edges`.

Return an edge whose removal leaves a tree on all `n` nodes. If several edges qualify, return the one that appears last in `edges`, in the same form as it is given.

Constraints: 3 ≤ n ≤ 1000, edges.length = n, 1 ≤ a, b ≤ n, a ≠ b, no repeated edges, the graph is connected.""", redund,
 [[[[1, 2], [1, 3], [2, 3]]], [[[1, 2], [2, 3], [3, 4], [1, 4], [1, 5]]], [[[1, 4], [3, 4], [1, 3], [1, 2], [4, 5]]]] +
 [gen_red(ri(4, 30)) for _ in range(5)] + [gen_red(1000), [[[i, i + 1] for i in range(1, 1000)] + [[1000, 1]]]])

# ---------------- 685 Redundant Connection II ----------------
def redund2(edges):
    n = len(edges); par = [0] * (n + 1); c1 = c2 = None
    for a, b in edges:
        if par[b]: c1 = [par[b], b]; c2 = [a, b]
        else: par[b] = a
    p = list(range(n + 1))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges:
        if c2 is not None and [a, b] == c2: continue
        ra, rb = f(a), f(b)
        if ra == rb: return c1 if c1 else [a, b]
        p[ra] = rb
    return c2
def is_rooted(n, es):
    ind = [0] * (n + 1); g = [[] for _ in range(n + 1)]
    for a, b in es: ind[b] += 1; g[a].append(b)
    roots = [v for v in range(1, n + 1) if ind[v] == 0]
    if len(roots) != 1 or any(ind[v] > 1 for v in range(1, n + 1)): return False
    seen = {roots[0]}; st = [roots[0]]
    while st:
        u = st.pop()
        for v in g[u]:
            if v not in seen: seen.add(v); st.append(v)
    return len(seen) == n
def redund2_b(edges):
    n = len(edges)
    for i in range(n - 1, -1, -1):
        if is_rooted(n, edges[:i] + edges[i + 1:]): return edges[i]
def gen_red2(n):
    lab = list(range(1, n + 1)); R.shuffle(lab)
    e = [[lab[ri(0, i - 1)], lab[i]] for i in range(1, n)]; s = {tuple(sorted(x)) for x in e}
    while True:
        a, b = ri(1, n), ri(1, n)
        if a != b and (min(a, b), max(a, b)) not in s: break
    e.append([a, b]); R.shuffle(e); return [e]
check(redund2, redund2_b, lambda: gen_red2(ri(3, 9)), 400)
P(685, "findRedundantDirectedConnection", [["edges", "number[][]"]], "number[]",
"""A rooted tree is a directed graph with exactly one root (a node with no incoming edge) from which every node is reachable, where every other node has exactly one parent.

A rooted tree on the nodes `1` to `n` had one extra directed edge `[u, v]` added (with `u ≠ v`, joining two nodes not already joined by an edge). The `n` resulting directed edges are given in `edges`; `[u, v]` means `u` is a parent of `v`.

Return an edge whose removal leaves a rooted tree on all `n` nodes. If several edges qualify, return the one that appears last in `edges`.

Constraints: 3 ≤ n ≤ 1000, edges.length = n, 1 ≤ u, v ≤ n, u ≠ v.""", redund2,
 [[[[1, 2], [1, 3], [2, 3]]], [[[1, 2], [2, 3], [3, 4], [4, 1], [1, 5]]], [[[2, 1], [3, 1], [4, 2], [1, 4]]]] +
 [gen_red2(ri(4, 30)) for _ in range(5)] + [gen_red2(1000), gen_red2(1000)])

# ---------------- 765 Couples Holding Hands ----------------
def couples(row):
    pos = {v: i for i, v in enumerate(row)}; row = row[:]; s = 0
    for i in range(0, len(row), 2):
        want = row[i] ^ 1
        if row[i + 1] != want:
            j = pos[want]; x = row[i + 1]
            row[i + 1], row[j] = want, x; pos[x] = j; pos[want] = i + 1; s += 1
    return s
def couples_b(row):
    start = tuple(row); n = len(row)
    def done(t): return all(t[i] ^ 1 == t[i + 1] for i in range(0, n, 2))
    d = {start: 0}; q = deque([start])
    while q:
        t = q.popleft()
        if done(t): return d[t]
        for i in range(n):
            for j in range(i + 1, n):
                l = list(t); l[i], l[j] = l[j], l[i]; u = tuple(l)
                if u not in d: d[u] = d[t] + 1; q.append(u)
check(couples, couples_b, lambda: (lambda k: [R.sample(range(2 * k), 2 * k)])(ri(1, 3)), 150)
P(765, "minSwapsCouples", [["row", "number[]"]], "number",
"""`2n` people sit in a row of `2n` seats; `row[i]` is the person in seat `i`. People `2k` and `2k + 1` are a couple. Seats `2j` and `2j + 1` form a pair of adjacent seats.

In one swap you pick any two people and exchange their seats. Return the minimum number of swaps so that every couple sits in the same pair of seats.

Constraints: 1 ≤ n ≤ 3000, row is a permutation of 0 to 2n - 1.""", couples,
 [[[0, 2, 1, 3]], [[3, 2, 0, 1]], [[0, 3, 2, 5, 4, 1]], [[1, 0]], [[0, 2, 4, 6, 1, 3, 5, 7]]] +
 [(lambda k: [R.sample(range(2 * k), 2 * k)])(ri(3, 30)) for _ in range(4)] +
 [[R.sample(range(6000), 6000)]])

# ---------------- 924 Minimize Malware Spread ----------------
def malware(graph, initial):
    n = len(graph); comp = [-1] * n; sz = []
    for s in range(n):
        if comp[s] >= 0: continue
        c = len(sz); comp[s] = c; st = [s]; k = 0
        while st:
            u = st.pop(); k += 1
            for v in range(n):
                if graph[u][v] and comp[v] < 0: comp[v] = c; st.append(v)
        sz.append(k)
    cnt = Counter(comp[u] for u in initial)
    best, bi = -1, None
    for u in sorted(initial):
        save = sz[comp[u]] if cnt[comp[u]] == 1 else 0
        if save > best: best, bi = save, u
    return bi
def malware_b(graph, initial):
    n = len(graph); res = None
    for r in sorted(initial):
        inf = set(x for x in initial if x != r); st = list(inf)
        while st:
            u = st.pop()
            for v in range(n):
                if graph[u][v] and v not in inf: inf.add(v); st.append(v)
        if res is None or len(inf) < res[0]: res = (len(inf), r)
    return res[1]
def gen_mal(n, p, k):
    g = gen_prov(n, p)[0]
    return [g, R.sample(range(n), min(n, k))]
check(malware, malware_b, lambda: (lambda n: gen_mal(n, R.random() * .4, ri(1, n)))(ri(2, 8)))
P(924, "minMalwareSpread", [["graph", "number[][]"], ["initial", "number[]"]], "number",
"""A network of `n` nodes is given as an adjacency matrix `graph` (`graph[i][j] = 1` means nodes `i` and `j` are directly linked). The nodes in `initial` are infected with malware. Infection spreads: whenever an infected node is linked to an uninfected node, that node becomes infected too, until nothing changes. Let `M` be the final number of infected nodes.

You remove exactly one node from `initial` (it is no longer infected at the start, though it may still be infected by spreading). Return the node whose removal makes `M` as small as possible; if several do, return the one with the smallest index.

Constraints: 2 ≤ n ≤ 60, graph[i][j] is 0 or 1, graph[i][i] = 1, graph[i][j] = graph[j][i], 1 ≤ initial.length ≤ n, initial has distinct values in [0, n - 1].""", malware,
 [[[[1, 1, 0], [1, 1, 0], [0, 0, 1]], [0, 1]], [[[1, 0, 0], [0, 1, 0], [0, 0, 1]], [0, 2]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]], [1, 2]],
  [[[1, 0, 0, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]], [3, 1]], [[[1, 1], [1, 1]], [1]]] +
 [gen_mal(ri(6, 20), .1, ri(1, 5)) for _ in range(4)] + [gen_mal(60, .02, 8), gen_mal(60, .015, 20)])

# ---------------- 947 Most Stones Removed with Same Row or Column ----------------
def stones(st):
    p = {}
    def f(x):
        p.setdefault(x, x)
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for x, y in st:
        a, b = f(x), f(~y)
        if a != b: p[a] = b
    return len(st) - len({f(x) for x, _ in st})
def stones_b(st):
    n = len(st); e = [[i, j] for i in range(n) for j in range(i + 1, n) if st[i][0] == st[j][0] or st[i][1] == st[j][1]]
    return n - comps_bfs(n, e)
def gen_st(k, hi):
    s = set()
    while len(s) < k: s.add((ri(0, hi), ri(0, hi)))
    return [[list(t) for t in s]]
check(stones, stones_b, lambda: (lambda h: gen_st(ri(1, min(10, (h + 1) ** 2)), h))(ri(0, 5)))
P(947, "removeStones", [["stones", "number[][]"]], "number",
"""Stones lie on distinct integer points of a 2D plane; `stones[i] = [x, y]`. A stone may be removed if at least one other stone still on the plane shares its row (same `x`) or its column (same `y`). Stones are removed one at a time.

Return the largest number of stones that can be removed.

Constraints: 1 ≤ stones.length ≤ 1000, 0 ≤ x, y ≤ 10⁴, all points are distinct.""", stones,
 [[[[0, 0], [0, 1], [1, 0], [1, 2], [2, 1], [2, 2]]], [[[0, 0], [0, 2], [1, 1], [2, 0], [2, 2]]], [[[0, 0]]], [[[1, 1], [2, 2], [3, 3]]],
  [[[5, i] for i in range(6)]]] +
 [gen_st(ri(5, 30), 8) for _ in range(4)] + [gen_st(1000, 10**4), gen_st(1000, 60)])

dump(__file__)

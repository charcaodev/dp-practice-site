from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

# ---------- helpers ----------
def tedges(n):
    """random tree on 0..n-1 as an undirected edge list, labels shuffled"""
    p = list(range(n)); R.shuffle(p)
    es = [[p[ri(0, i - 1)], p[i]] for i in range(1, n)]
    for e in es:
        if R.random() < .5: e.reverse()
    R.shuffle(es); return es

def tparents(n):
    """random parent array with parent[0] = -1"""
    lab = [0] + R.sample(range(1, n), n - 1); par = [-1] * n
    for i in range(1, n): par[lab[i]] = lab[ri(0, i - 1)]
    return par

def adjof(n, edges):
    g = [[] for _ in range(n)]
    for e in edges: g[e[0]].append(e[1]); g[e[1]].append(e[0])
    return g

def order(g, root=0):
    par = [-1] * len(g); seen = [False] * len(g); seen[root] = True; od = [root]
    for u in od:
        for v in g[u]:
            if not seen[v]: seen[v] = True; par[v] = u; od.append(v)
    return od, par

def comps(n, edges):
    """connected components (lists of nodes)"""
    g = adjof(n, edges); seen = [False] * n; out = []
    for s in range(n):
        if seen[s]: continue
        seen[s] = True; c = [s]
        for u in c:
            for v in g[u]:
                if not seen[v]: seen[v] = True; c.append(v)
        out.append(c)
    return out

def flat(a):
    """level-order list -> (vals, edges) with node 0 the root"""
    vals, edges = [], []
    r = build(a)
    if r is None: return vals, edges
    st = [(r, -1)]
    while st:
        nd, p = st.pop(); i = len(vals); vals.append(nd[0])
        if p >= 0: edges.append([p, i])
        for c in (nd[1], nd[2]):
            if c: st.append((c, i))
    return vals, edges

def cnt(a): return sum(1 for v in a if v is not None)

def dtree(n, lo, hi):
    """random binary tree (level order) with distinct values"""
    a = rtree(n, 0, 0); vals = iter(R.sample(range(lo, hi + 1), cnt(a)))
    return [None if v is None else next(vals) for v in a]

# ---------------- 979 Distribute Coins in Binary Tree ----------------
def coins(a):
    ans = [0]
    def f(nd):
        if not nd: return 0
        e = f(nd[1]) + f(nd[2]) + nd[0] - 1
        ans[0] += abs(e); return e
    f(build(a)); return ans[0]
def coins_b(a):
    vals, edges = flat(a); n = len(vals); g = adjof(n, edges)
    start, goal = tuple(vals), tuple([1] * n); d = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if s == goal: return d[s]
        for u in range(n):
            if s[u] == 0: continue
            for v in g[u]:
                t = list(s); t[u] -= 1; t[v] += 1; t = tuple(t)
                if t not in d: d[t] = d[s] + 1; q.append(t)
def coin_tree(n):
    a = rtree(n, 0, 0); k = cnt(a); c = [0] * k
    for _ in range(k): c[ri(0, k - 1)] += 1
    it = iter(c); return [None if v is None else next(it) for v in a]
check(coins, coins_b, lambda: [coin_tree(ri(1, 6))], 150)
assert coins([3, 0, 0]) == 2 and coins([0, 3, 0]) == 3
P(979, "distributeCoins", [["root", "TreeNode"]], "number",
f"""A binary tree has `n` nodes, and `node.val` is the number of coins sitting on that node. There are exactly `n` coins in total.

In one move you take a single coin from a node and place it on an adjacent node (its parent or one of its children). Return the fewest moves needed so that every node holds exactly one coin.

{TREE_NOTE}

Constraints: 1 ≤ n ≤ 100, 0 ≤ node.val ≤ n, the values sum to n.""", coins,
 [[[3, 0, 0]], [[0, 3, 0]], [[1, 0, 0, None, 3]], [[1]], [[1, 1, 1, 1, 1]], [[0, 0, None, 0, None, 4]]]
 + [[coin_tree(ri(2, 30))] for _ in range(4)] + [[coin_tree(100)], [coin_tree(100)]])

# ---------------- 1145 Binary Tree Coloring Game ----------------
def color(a, n, x):
    root = troot(a); st = [root]; node = None
    while st:
        nd = st.pop()
        if nd.val == x: node = nd; break
        st += [c for c in (nd.left, nd.right) if c]
    def size(nd):
        if not nd: return 0
        return 1 + size(nd.left) + size(nd.right)
    l, r = size(node.left), size(node.right)
    return max(l, r, n - 1 - l - r) > n // 2
def color_b(a, n, x):
    vals, edges = flat(a); g = adjof(n, edges); xi = vals.index(x)
    def moves(col, who):
        return sorted({v for u in range(n) if col[u] == who for v in g[u] if col[v] == 0})
    @lru_cache(None)
    def blue_wins(col, turn):   # turn 1 = red (player 1), 2 = blue (player 2)
        m = moves(col, turn)
        if not m:
            if not moves(col, 3 - turn): return col.count(2) > col.count(1)
            return blue_wins(col, 3 - turn)
        res = []
        for v in m:
            t = list(col); t[v] = turn; res.append(blue_wins(tuple(t), 3 - turn))
        return any(res) if turn == 2 else all(res)
    for y in range(n):
        if y == xi: continue
        col = [0] * n; col[xi] = 1; col[y] = 2
        if blue_wins(tuple(col), 1): return True
    return False
def odd_tree(lo, hi):
    while True:
        a = rtree(ri(lo, hi), 0, 0); k = cnt(a)
        if k % 2 == 1: break
    vals = iter(R.sample(range(1, k + 1), k))
    a = [None if v is None else next(vals) for v in a]
    return [a, k, R.choice([v for v in a if v is not None])]
check(color, color_b, lambda: odd_tree(1, 9), 200)
P(1145, "btreeGameWinningMove", [["root", "TreeNode"], ["n", "number"], ["x", "number"]], "boolean",
f"""A binary tree has `n` nodes (`n` is odd) with the distinct values `1` to `n`. Two players play a game on it.

Player 1 first colours the node with value `x` red. Then player 2 colours any other node blue; call its value `y`. After that the players alternate, starting with player 1. On a turn, a player picks one node of their own colour and colours one uncoloured neighbour of it (its parent or a child) with their colour. A player with no possible move passes. When both players pass in a row the game ends, and whoever coloured more nodes wins.

You are player 2. Return `true` if you can choose `y` so that you win no matter how player 1 plays, otherwise `false`.

{TREE_NOTE}

Constraints: 1 ≤ n ≤ 100, n is odd, values are 1..n and distinct, 1 ≤ x ≤ n.""", color,
 [[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], 11, 3], [[1, 2, 3], 3, 1], [[1, 2, 3], 3, 2], [[1], 1, 1],
  [[1, 2, None, 3, None, 4, None, 5], 5, 3], [[1, 2, None, 3, None, 4, None, 5], 5, 2]]
 + [odd_tree(5, 40) for _ in range(4)] + [odd_tree(90, 100) for _ in range(2)])

# ---------------- 1339 Maximum Product of Splitted Binary Tree ----------------
def mprod(a):
    sums = []
    def f(nd):
        if not nd: return 0
        s = nd[0] + f(nd[1]) + f(nd[2]); sums.append(s); return s
    t = f(build(a))
    return max(s * (t - s) for s in sums) % MOD
def mprod_b(a):
    vals, edges = flat(a); n = len(vals); best = 0
    for i in range(len(edges)):
        cs = comps(n, edges[:i] + edges[i + 1:])
        best = max(best, sum(vals[u] for u in cs[0]) * sum(vals[u] for u in cs[1]))
    return best % MOD
check(mprod, mprod_b, lambda: [rtree(ri(2, 9), 1, 20)], 200)
P(1339, "maxProduct", [["root", "TreeNode"]], "number",
f"""Cut exactly one edge of a binary tree, splitting it into two subtrees. Multiply the sum of the node values of one part by the sum of the other. Return the largest product you can get, taken modulo 10⁹ + 7 (maximise the true product first, then take the remainder).

{TREE_NOTE}

Constraints: 2 ≤ nodes ≤ 2000, 1 ≤ node.val ≤ 10⁴.""", mprod,
 [[[1, 2, 3, 4, 5, 6]], [[1, None, 2, 3, 4, None, None, 5, 6]], [[2, 3]], [[1, 1]], [[10000, 10000, 10000, 10000]]]
 + [[rtree(ri(2, 40), 1, 100)] for _ in range(3)] + [[rtree(3000, 9000, 10000)], [rtree(2000, 1, 10000)]])

# ---------------- 1443 Minimum Time to Collect All Apples in a Tree ----------------
def apples(n, edges, hasApple):
    od, par = order(adjof(n, edges)); need = hasApple[:]; ans = 0
    for u in reversed(od):
        if u and need[u]: ans += 2; need[par[u]] = True
    return ans
def apples_b(n, edges, hasApple):
    ans = 0
    for i in range(len(edges)):
        c = [x for x in comps(n, edges[:i] + edges[i + 1:]) if 0 not in x][0]
        if any(hasApple[u] for u in c): ans += 2
    return ans
def apple_case(n, p):
    return [n, tedges(n), [R.random() < p for _ in range(n)]]
check(apples, apples_b, lambda: apple_case(ri(1, 9), R.random()), 200)
P(1443, "minTime", [["n", "number"], ["edges", "number[][]"], ["hasApple", "boolean[]"]], "number",
"""An undirected tree has `n` vertices numbered `0` to `n - 1`, joined by `edges[i] = [a, b]`. Some vertices hold an apple: `hasApple[i]` tells whether vertex `i` does. Walking along one edge takes one second.

Starting at vertex `0`, you must pick up every apple and come back to vertex `0`. Return the least number of seconds this takes.

Constraints: 1 ≤ n ≤ 1000, edges.length == n - 1, the edges form a tree, hasApple.length == n.""", apples,
 [[7, [[0, 1], [0, 2], [1, 4], [1, 5], [2, 3], [2, 6]], [False, False, True, False, True, True, False]],
  [4, [[0, 1], [1, 2], [0, 3]], [False, False, True, False]], [3, [[0, 1], [0, 2]], [False, False, False]],
  [1, [], [True]], [2, [[1, 0]], [True, True]], apple_case(30, 1.0)]
 + [apple_case(ri(5, 60), R.random()) for _ in range(3)] + [apple_case(1000, 0.01), apple_case(800, 0.3)])

# ---------------- 2049 Count Nodes With the Highest Score ----------------
def hscore(parents):
    n = len(parents); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[parents[i]].append(i)
    od = [0]
    for u in od: od += ch[u]
    sz = [1] * n
    for u in reversed(od[1:]): sz[parents[u]] += sz[u]
    sc = []
    for u in range(n):
        p = max(1, n - sz[u])
        for c in ch[u]: p *= sz[c]
        sc.append(p)
    return sc.count(max(sc))
def hscore_b(parents):
    n = len(parents); sc = []
    for u in range(n):
        es = [[i, parents[i]] for i in range(1, n) if i != u and parents[i] != u]
        p = 1
        for c in comps(n, es):
            if u not in c: p *= len(c)
        sc.append(p)
    return sc.count(max(sc))
check(hscore, hscore_b, lambda: [tparents(ri(2, 9))], 200)
P(2049, "countHighestScoreNodes", [["parents", "number[]"]], "number",
"""A rooted tree has `n` nodes numbered `0` to `n - 1`, with root `0`. `parents[i]` is the parent of node `i`, and `parents[0] = -1`.

The score of a node is found by deleting that node together with every edge touching it: the tree falls apart into one or more non-empty pieces, and the score is the product of their sizes (the score is 1 if nothing is left). Return how many nodes share the highest score.

Constraints: 2 ≤ n ≤ 3000, parents[0] = -1, the array describes a valid tree rooted at 0.""", hscore,
 [[[-1, 2, 0, 2, 0]], [[-1, 2, 0]], [[-1, 0]], [[-1, 0, 1, 2, 3, 4]], [[-1, 0, 0, 0, 0, 0, 0]]]
 + [[tparents(ri(3, 60))] for _ in range(3)] + [[tparents(3000)], [[-1] + list(range(1999))]])

# ---------------- 2322 Minimum Score After Removals on a Tree ----------------
def mscore(nums, edges):
    n = len(nums); od, par = order(adjof(n, edges))
    x = nums[:]; tin = [0] * n; tout = [0] * n
    for u in reversed(od[1:]): x[par[u]] ^= x[u]
    ch = [[] for _ in range(n)]
    for u in od[1:]: ch[par[u]].append(u)
    t = 0; st = [(0, 0)]
    while st:
        u, s = st.pop()
        if s == 0:
            tin[u] = t; t += 1; st.append((u, 1)); st += [(c, 0) for c in ch[u]]
        else: tout[u] = t
    T = x[0]; best = 1 << 40
    for i in range(1, n):
        for j in range(i + 1, n):
            if tin[i] <= tin[j] < tout[i]: a, b, c = x[j], x[i] ^ x[j], T ^ x[i]
            elif tin[j] <= tin[i] < tout[j]: a, b, c = x[i], x[j] ^ x[i], T ^ x[j]
            else: a, b, c = x[i], x[j], T ^ x[i] ^ x[j]
            s = max(a, b, c) - min(a, b, c)
            if s < best: best = s
    return best
def mscore_b(nums, edges):
    n = len(nums); best = 1 << 40
    for i, j in combinations(range(len(edges)), 2):
        es = [e for k, e in enumerate(edges) if k != i and k != j]
        xs = [reduce(lambda a, b: a ^ b, (nums[u] for u in c)) for c in comps(n, es)]
        best = min(best, max(xs) - min(xs))
    return best
check(mscore, mscore_b, lambda: (lambda n: [arr(n, 1, 30), tedges(n)])(ri(3, 9)), 200)
P(2322, "minimumScore", [["nums", "number[]"], ["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`; node `i` carries the value `nums[i]` and `edges[i] = [a, b]` are its edges.

Remove two different edges, which leaves three connected pieces. For each piece take the XOR of all its node values; the score of the removal is the largest of the three XORs minus the smallest. Return the minimum score over all ways to choose the two edges.

Constraints: 3 ≤ n ≤ 500, 1 ≤ nums[i] ≤ 10⁸, edges.length == n - 1, the edges form a tree.""", mscore,
 [[[1, 5, 5, 4, 11], [[0, 1], [1, 2], [1, 3], [3, 4]]], [[5, 5, 2, 4, 4, 2], [[0, 1], [1, 2], [5, 2], [4, 3], [1, 3]]],
  [[1, 2, 3], [[0, 1], [1, 2]]], [[7, 7, 7, 7], [[0, 1], [0, 2], [0, 3]]]]
 + [(lambda n: [arr(n, 1, 100), tedges(n)])(ri(4, 40)) for _ in range(3)]
 + [(lambda n: [arr(n, 1, 10**8), tedges(n)])(n) for n in (300, 500)])

# ---------------- 2440 Create Components With Same Value ----------------
def compval(nums, edges):
    n = len(nums); od, par = order(adjof(n, edges)); tot = sum(nums)
    for k in range(n, 0, -1):
        if tot % k: continue
        t = tot // k; s = nums[:]; ok = True
        for u in reversed(od):
            if s[u] > t: ok = False; break
            if s[u] < t and u: s[par[u]] += s[u]
        if ok and s[0] == t: return k - 1
def compval_b(nums, edges):
    n = len(nums); m = len(edges); best = 0
    for mask in range(1 << m):
        es = [e for i, e in enumerate(edges) if not mask >> i & 1]
        if len({sum(nums[u] for u in c) for c in comps(n, es)}) == 1: best = max(best, bin(mask).count("1"))
    return best
check(compval, compval_b, lambda: (lambda n: [arr(n, 1, 3), tedges(n)])(ri(1, 9)), 200)
def eqcase(k, size, lo, hi):
    """tree made of k blobs that each sum to the same value, glued together"""
    tgt = None; parts = []
    for _ in range(k):
        m = ri(1, size); v = arr(m, lo, hi)
        parts.append(v)
    tgt = max(sum(v) for v in parts)
    for v in parts: v[0] += tgt - sum(v)
    nums = []; edges = []; roots = []
    for v in parts:
        base = len(nums); nums += v; roots.append(base)
        for i in range(1, len(v)): edges.append([base + ri(0, i - 1), base + i])
    for i in range(1, k): edges.append([roots[ri(0, i - 1)] + ri(0, 0), roots[i]])
    n = len(nums); p = list(range(n)); R.shuffle(p)
    return [[nums[p.index(i)] for i in range(n)], [[p[a], p[b]] for a, b in edges]]
check(compval, compval_b, lambda: eqcase(ri(1, 3), 3, 1, 3), 100)
P(2440, "componentValue", [["nums", "number[]"], ["edges", "number[][]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`; node `i` has the positive value `nums[i]` and `edges[i] = [a, b]` are its edges.

You may delete any number of edges. Each remaining connected piece has a value equal to the sum of its nodes' values. Return the largest number of edges you can delete so that all pieces end up with the same value.

Constraints: 1 ≤ n ≤ 1500, 1 ≤ nums[i] ≤ 50, edges.length == n - 1, the edges form a tree.""", compval,
 [[[6, 2, 2, 2, 6], [[0, 1], [1, 2], [1, 3], [3, 4]]], [[2], []], [[3, 1, 2], [[0, 1], [1, 2]]],
  [[1, 1, 1, 1], [[0, 1], [0, 2], [0, 3]]], [[5, 5], [[0, 1]]]]
 + [eqcase(ri(2, 8), 6, 1, 10) for _ in range(3)] + [(lambda n: [arr(n, 1, 3), tedges(n)])(30)]
 + [eqcase(250, 5, 1, 10), (lambda n: [[1] * n, [[i, i + 1] for i in range(n - 1)]])(1500)])

# ---------------- 2872 Maximum Number of K-Divisible Components ----------------
def kdiv(n, edges, values, k):
    od, par = order(adjof(n, edges)); s = values[:]; ans = 0
    for u in reversed(od):
        if s[u] % k == 0: ans += 1
        elif u: s[par[u]] += s[u]
    return ans
def kdiv_b(n, edges, values, k):
    best = 0
    for mask in range(1 << len(edges)):
        cs = comps(n, [e for i, e in enumerate(edges) if not mask >> i & 1])
        if all(sum(values[u] for u in c) % k == 0 for c in cs): best = max(best, len(cs))
    return best
def kcase(n, hi, k):
    v = arr(n, 0, hi); r = sum(v) % k
    if v[0] >= r: v[0] -= r
    else: v[0] += k - r
    return [n, tedges(n), v, k]
check(kdiv, kdiv_b, lambda: kcase(ri(1, 9), 6, ri(1, 4)), 200)
P(2872, "maxKDivisibleComponents", [["n", "number"], ["edges", "number[][]"], ["values", "number[]"], ["k", "number"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1`, edges `edges[i] = [a, b]`, and node values `values[i]`. The sum of all values is divisible by `k`.

You may delete any set of edges (possibly none). A split is valid if every resulting connected piece has a value sum divisible by `k`. Return the largest number of pieces in a valid split.

Constraints: 1 ≤ n ≤ 1200, edges.length == n - 1, the edges form a tree, 0 ≤ values[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹, sum(values) is divisible by k.""", kdiv,
 [[5, [[0, 2], [1, 2], [1, 3], [2, 4]], [1, 8, 1, 4, 4], 6], [4, [[0, 1], [1, 2], [2, 3]], [3, 0, 6, 3], 3],
  [1, [], [7], 7], [3, [[0, 1], [0, 2]], [0, 0, 0], 5], [4, [[0, 1], [0, 2], [0, 3]], [1, 2, 3, 4], 10]]
 + [kcase(ri(5, 50), 10, ri(1, 6)) for _ in range(3)] + [kcase(30, 10**9 - 10**6, 10**6)]
 + [kcase(1200, 20, 3), kcase(800, 10**6, 7)])

# ---------------- 3786 Total Sum of Interaction Cost in Tree Groups ----------------
def icost(n, edges, group):
    od, par = order(adjof(n, edges)); G = max(group) + 1
    tot = [0] * G
    for g in group: tot[g] += 1
    c = [None] * n; ans = 0
    for u in reversed(od):
        cu = c[u] or [0] * G; cu[group[u]] += 1
        if u:
            ans += sum(cu[g] * (tot[g] - cu[g]) for g in range(G) if cu[g])
            p = par[u]
            if c[p] is None: c[p] = cu
            else:
                cp = c[p]
                for g in range(G): cp[g] += cu[g]
        c[u] = None
    return ans
def icost_b(n, edges, group):
    g = adjof(n, edges); ans = 0
    for s in range(n):
        d = [-1] * n; d[s] = 0; q = [s]
        for u in q:
            for v in g[u]:
                if d[v] < 0: d[v] = d[u] + 1; q.append(v)
        ans += sum(d[t] for t in range(s + 1, n) if group[t] == group[s])
    return ans
check(icost, icost_b, lambda: (lambda n: [n, tedges(n), arr(n, 1, ri(1, 4))])(ri(1, 12)), 200)
P(3786, "interactionCosts", [["n", "number"], ["edges", "number[][]"], ["group", "number[]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1` and edges `edges[i] = [a, b]`. Every node belongs to a group: `group[i]` is the group label of node `i`.

For two different nodes in the same group, their interaction cost is the number of edges on the path between them. Return the sum of interaction costs over all unordered pairs of distinct nodes that share a group.

Constraints: 1 ≤ n ≤ 1500, edges.length == n - 1, the edges form a tree, 1 ≤ group[i] ≤ 20.""", icost,
 [[3, [[0, 1], [1, 2]], [1, 1, 1]], [4, [[0, 1], [0, 2], [0, 3]], [1, 2, 2, 2]], [2, [[0, 1]], [1, 2]],
  [1, [], [5]], [5, [[0, 1], [1, 2], [2, 3], [3, 4]], [3, 1, 3, 1, 3]]]
 + [(lambda n: [n, tedges(n), arr(n, 1, ri(1, 20))])(ri(5, 60)) for _ in range(3)]
 + [[1500, tedges(1500), arr(1500, 1, 20)], [1000, [[i, i + 1] for i in range(999)], arr(1000, 1, 3)]])

# ---------------- 437 Path Sum III ----------------
def psum3(a, targetSum):
    seen = Counter({0: 1}); ans = [0]
    def f(nd, s):
        if not nd: return
        s += nd[0]; ans[0] += seen[s - targetSum]
        seen[s] += 1; f(nd[1], s); f(nd[2], s); seen[s] -= 1
    f(build(a), 0); return ans[0]
def psum3_b(a, targetSum):
    ans = 0
    def down(nd, s):
        nonlocal ans
        if not nd: return
        s += nd[0]; ans += s == targetSum; down(nd[1], s); down(nd[2], s)
    def every(nd):
        if not nd: return
        down(nd, 0); every(nd[1]); every(nd[2])
    every(build(a)); return ans
check(psum3, psum3_b, lambda: [rtree(ri(1, 12), -3, 3), ri(-4, 4)], 200)
check(psum3, psum3_b, lambda: [[] if R.random() < .05 else rtree(ri(1, 12), -3, 3), ri(-4, 4)], 50)
P(437, "pathSum", [["root", "TreeNode"], ["targetSum", "number"]], "number",
f"""Count the paths in a binary tree whose node values add up to `targetSum`. A path may start at any node and end at any node below it, but it must go only downwards (from parents to children). A single node counts as a path.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1000, −1000 ≤ node.val ≤ 1000, −1000 ≤ targetSum ≤ 1000.""", psum3,
 [[[10, 5, -3, 3, 2, None, 11, 3, -2, None, 1], 8], [[1, -1, 1, 1, -1], 0], [[], 0], [[5], 5], [[0, 0, 0, 0], 0]]
 + [[rtree(ri(10, 80), -3, 3), ri(-3, 3)] for _ in range(3)] + [[rtree(1000, -5, 5), 0], [rtree(1000, -1000, 1000), 500]])

# ---------------- 1530 Number of Good Leaf Nodes Pairs ----------------
def goodleaf(a, distance):
    ans = [0]
    def f(nd):
        if not nd: return [0] * (distance + 1)
        if not nd[1] and not nd[2]:
            c = [0] * (distance + 1); c[1] = 1; return c
        l, r = f(nd[1]), f(nd[2])
        for i in range(1, distance + 1):
            for j in range(1, distance + 1 - i): ans[0] += l[i] * r[j]
        c = [0] * (distance + 1)
        for i in range(1, distance): c[i + 1] = l[i] + r[i]
        return c
    f(build(a)); return ans[0]
def goodleaf_b(a, distance):
    vals, edges = flat(a); n = len(vals); g = adjof(n, edges)
    leaves = [u for u in range(1, n) if len(g[u]) == 1]; ans = 0
    for s in leaves:
        d = [-1] * n; d[s] = 0; q = [s]
        for u in q:
            for v in g[u]:
                if d[v] < 0: d[v] = d[u] + 1; q.append(v)
        ans += sum(1 for t in leaves if t > s and d[t] <= distance)
    return ans
check(goodleaf, goodleaf_b, lambda: [rtree(ri(1, 14), 1, 9), ri(1, 6)], 200)
P(1530, "countPairs", [["root", "TreeNode"], ["distance", "number"]], "number",
f"""A pair of different leaves of a binary tree is good if the path between them has at most `distance` edges. Return the number of good leaf pairs.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 2000, 1 ≤ node.val ≤ 100, 1 ≤ distance ≤ 10.""", goodleaf,
 [[[1, 2, 3, None, 4], 3], [[1, 2, 3, 4, 5, 6, 7], 3], [[7], 4], [[1, 2, 3, 4, 5, 6, 7], 2], [[1, 2, 3], 1]]
 + [[rtree(ri(10, 80), 1, 100), ri(1, 10)] for _ in range(3)] + [[rtree(2000, 1, 100), 10], [rtree(1500, 1, 100), 6]])

# ---------------- 2791 Count Paths That Can Form a Palindrome in a Tree ----------------
def palpaths(parent, s):
    n = len(parent); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[parent[i]].append(i)
    m = [0] * n; od = [0]
    for u in od:
        for v in ch[u]: m[v] = m[u] ^ (1 << (ord(s[v]) - 97)); od.append(v)
    seen = Counter(); ans = 0
    for x in m:
        ans += seen[x] + sum(seen[x ^ (1 << b)] for b in range(26))
        seen[x] += 1
    return ans
def palpaths_b(parent, s):
    n = len(parent); dep = [0] * n
    def d(u): return 0 if u == 0 else 1 + d(parent[u])
    dep = [d(u) for u in range(n)]; ans = 0
    for u in range(n):
        for v in range(u + 1, n):
            a, b, cs = u, v, []
            while a != b:
                if dep[a] >= dep[b]: cs.append(s[a]); a = parent[a]
                else: cs.append(s[b]); b = parent[b]
            ans += sum(c % 2 for c in Counter(cs).values()) <= 1
    return ans
def palcase(n, abc):
    return [tparents(n), word(n, abc)]
check(palpaths, palpaths_b, lambda: palcase(ri(1, 9), "abc"[:ri(1, 3)]), 200)
P(2791, "countPalindromePaths", [["parent", "number[]"], ["s", "string"]], "number",
"""A tree has `n` nodes numbered `0` to `n - 1` and is rooted at node `0`. `parent[i]` is the parent of node `i` (`parent[0] = -1`). The edge between `i` and `parent[i]` is labelled with the character `s[i]`; `s[0]` belongs to no edge and is ignored.

Count the pairs of nodes `(u, v)` with `u < v` such that the characters on the edges of the path from `u` to `v` can be rearranged to form a palindrome (an empty path counts as one).

Constraints: 1 ≤ n ≤ 3000, parent.length == s.length == n, parent[0] = -1, the array describes a valid tree, s consists of lowercase English letters.""", palpaths,
 [[[-1, 0, 0, 1, 1, 2], "acaabc"], [[-1, 0, 0, 0, 0], "aaaaa"], [[-1], "z"], [[-1, 0, 1, 2], "zabc"], [[-1, 0, 1], "xab"]]
 + [palcase(ri(10, 60), "abcd") for _ in range(3)] + [palcase(3000, "abcdefghijklmnopqrstuvwxyz"), palcase(3000, "ab")])

# ---------------- 3067 Count Pairs of Connectable Servers ----------------
def servers(edges, signalSpeed):
    n = len(edges) + 1; g = [[] for _ in range(n)]
    for a, b, w in edges: g[a].append((b, w)); g[b].append((a, w))
    res = []
    for c in range(n):
        tot = 0; sq = 0
        for v0, w0 in g[c]:
            k = 0; st = [(v0, c, w0)]
            while st:
                u, p, d = st.pop()
                if d % signalSpeed == 0: k += 1
                for v, w in g[u]:
                    if v != p: st.append((v, u, d + w))
            tot += k; sq += k * k
        res.append((tot * tot - sq) // 2)
    return res
def servers_b(edges, signalSpeed):
    n = len(edges) + 1; g = [[] for _ in range(n)]
    for i, (a, b, w) in enumerate(edges): g[a].append((b, w, i)); g[b].append((a, w, i))
    res = []
    for c in range(n):
        par = [None] * n; dist = [0] * n; par[c] = (-1, -1); q = [c]
        for u in q:
            for v, w, i in g[u]:
                if par[v] is None: par[v] = (u, i); dist[v] = dist[u] + w; q.append(v)
        def path(x):
            out = set()
            while x != c: out.add(par[x][1]); x = par[x][0]
            return out
        k = 0
        for a in range(n):
            for b in range(a + 1, n):
                if c in (a, b) or dist[a] % signalSpeed or dist[b] % signalSpeed: continue
                k += not (path(a) & path(b))
        res.append(k)
    return res
def srvcase(n, wmax, sp):
    return [[[a, b, ri(1, wmax)] for a, b in tedges(n)], sp]
check(servers, servers_b, lambda: srvcase(ri(2, 9), 4, ri(1, 3)), 200)
P(3067, "countPairsOfConnectableServers", [["edges", "number[][]"], ["signalSpeed", "number"]], "number[]",
"""An unrooted weighted tree has `n` servers numbered `0` to `n - 1`, where `n = edges.length + 1`; `edges[i] = [a, b, w]` is a link of weight `w` between servers `a` and `b`. You are also given `signalSpeed`.

Servers `a` and `b` (with `a < b`) are connectable through server `c` when `a ≠ c`, `b ≠ c`, the path distance from `c` to `a` and the path distance from `c` to `b` are both divisible by `signalSpeed`, and those two paths share no edge.

Return an array `count` of length `n` where `count[c]` is the number of connectable pairs through server `c`.

Constraints: 2 ≤ n ≤ 300, 1 ≤ w ≤ 10⁶, 1 ≤ signalSpeed ≤ 10⁶, the edges form a tree.""", servers,
 [[[[0, 1, 1], [1, 2, 5], [2, 3, 13], [3, 4, 9], [4, 5, 2]], 1], [[[0, 6, 3], [6, 5, 3], [0, 3, 1], [3, 2, 7], [3, 1, 6], [3, 4, 2]], 3],
  [[[0, 1, 4]], 2], [[[0, 1, 2], [0, 2, 2], [0, 3, 2]], 2], [[[0, 1, 1], [0, 2, 1], [0, 3, 1]], 2]]
 + [srvcase(ri(5, 40), 6, ri(1, 4)) for _ in range(3)] + [srvcase(300, 10, 2), srvcase(250, 10**6, 10**6)])

# ---------------- LCA helpers ----------------
def root_path(a, v):
    """list of values from the root to the node with value v (generic search)"""
    def f(nd):
        if not nd: return None
        if nd[0] == v: return [v]
        for c in (nd[1], nd[2]):
            r = f(c)
            if r: return [nd[0]] + r
        return None
    return f(build(a))
def lca_b(a, p, q):
    x, y = root_path(a, p), root_path(a, q); ans = None
    for i, j in zip(x, y):
        if i != j: break
        ans = i
    return ans
def two(a):
    vs = [v for v in a if v is not None]
    return R.sample(vs, 2)

# ---------------- 235 LCA of a BST ----------------
def lca_bst(a, p, q):
    nd = build(a)
    while True:
        if p < nd[0] and q < nd[0]: nd = nd[1]
        elif p > nd[0] and q > nd[0]: nd = nd[2]
        else: return nd[0]
def bstcase(n, lo, hi):
    a = rbst(n, lo, hi); return [a] + two(a)
check(lca_bst, lca_b, lambda: bstcase(ri(2, 12), 0, 20), 200)
P(235, "lowestCommonAncestor", [["root", "TreeNode"], ["p", "number"], ["q", "number"]], "number",
f"""You are given a binary search tree with distinct values and two different values `p` and `q` that both appear in it. Return the value of their lowest common ancestor: the deepest node that has both of them in its subtree (a node is in its own subtree).

{TREE_NOTE}

Constraints: 2 ≤ nodes ≤ 1500, −10⁹ ≤ node.val ≤ 10⁹, all values distinct, p ≠ q, both are in the tree.""", lca_bst,
 [[[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8], [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4], [[2, 1], 2, 1],
  [[6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5], [[1, None, 2, None, 3, None, 4], 4, 3]]
 + [bstcase(ri(5, 60), 0, 100) for _ in range(3)] + [bstcase(1000, -10**9, 10**9), bstcase(1500, 0, 5000)])

# ---------------- 236 LCA of a Binary Tree ----------------
def lca_bt(a, p, q):
    def f(nd):
        if not nd: return None
        if nd[0] in (p, q): return nd[0]
        l, r = f(nd[1]), f(nd[2])
        if l is not None and r is not None: return nd[0]
        return l if l is not None else r
    return f(build(a))
def btcase(n, lo, hi):
    while True:
        a = dtree(n, lo, hi)
        if cnt(a) >= 2: return [a] + two(a)
check(lca_bt, lca_b, lambda: btcase(ri(2, 12), 0, 20), 300)
P(236, "lowestCommonAncestor", [["root", "TreeNode"], ["p", "number"], ["q", "number"]], "number",
f"""You are given a binary tree with distinct values and two different values `p` and `q` that both appear in it. Return the value of their lowest common ancestor: the deepest node that has both of them in its subtree (a node is in its own subtree, so it may be `p` or `q` itself).

{TREE_NOTE}

Constraints: 2 ≤ nodes ≤ 2000, −10⁹ ≤ node.val ≤ 10⁹, all values distinct, p ≠ q, both are in the tree.""", lca_bt,
 [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 1], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 5, 4], [[1, 2], 1, 2],
  [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7, 8]]
 + [btcase(ri(5, 60), 0, 100) for _ in range(4)] + [btcase(1500, -10**9, 10**9), btcase(2000, 0, 5000)])

# ---------------- 865 / 1123 deepest-node LCA ----------------
def deepest(a):
    def f(nd):
        if not nd: return 0, None
        dl, l = f(nd.left); dr, r = f(nd.right)
        if dl > dr: return dl + 1, l
        if dr > dl: return dr + 1, r
        return dl + 1, nd
    return tlist(f(troot(a))[1])
def deepest_b(a):
    root = troot(a); info = []   # (node, depth, ancestor ids)
    st = [(root, 0, ())]
    while st:
        nd, d, anc = st.pop(); anc = anc + (id(nd),); info.append((nd, d, anc))
        st += [(c, d + 1, anc) for c in (nd.left, nd.right) if c]
    D = max(d for _, d, _ in info); deep = [anc for _, d, anc in info if d == D]
    best = max((x for x in info if all(id(x[0]) in anc for anc in deep)), key=lambda x: x[1])
    return tlist(best[0])
check(deepest, deepest_b, lambda: [dtree(ri(1, 14), 0, 30)], 300)
deep_cases = ([[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]], [[1]], [[0, 1, 3, None, 2]], [[1, 2, 3]], [[1, 2, None, 3, 4]]]
 + [[dtree(ri(5, 60), 0, 500)] for _ in range(3)] + [[dtree(500, 0, 500)], [dtree(1000, 0, 1000)]])
P(865, "subtreeWithAllDeepest", [["root", "TreeNode"]], "TreeNode",
f"""The depth of a node is its distance from the root. Among all subtrees of the binary tree that contain every node of the greatest depth, return the smallest one, that is, return the root of that subtree. (A subtree is a node together with all of its descendants.)

Your function returns a `TreeNode`; it is shown in level order.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ node.val ≤ 1000, all values distinct.""", deepest, deep_cases)
P(1123, "lcaDeepestLeaves", [["root", "TreeNode"]], "TreeNode",
f"""The depth of the root is 0, and each child is one deeper than its parent. Find the deepest leaves of the binary tree (the leaves of greatest depth) and return their lowest common ancestor: the deepest node whose subtree contains all of them. If there is only one deepest leaf, that leaf is the answer.

Your function returns that node as a `TreeNode` (it and everything below it are shown in level order).

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ node.val ≤ 1000, all values distinct.""", deepest,
 [[[1, 2, 3, 4, None, None, 5, None, 6]], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4]], [[1, 2, 3, 4]]] + deep_cases[1:])

dump(__file__)

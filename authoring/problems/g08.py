from pk import *
from collections import deque, defaultdict

# ---------- shared generators ----------
def tree_edges(n, base=0):
    """random tree on n nodes, relabelled, labels start at base"""
    p = list(range(n)); R.shuffle(p)
    e = [[p[ri(0, i - 1)] + base, p[i] + base] for i in range(1, n)]
    for x in e:
        if R.random() < .5: x.reverse()
    R.shuffle(e)
    return e

def rand_graph(n, m):
    """random simple undirected graph with up to m edges (maybe disconnected)"""
    s = set()
    for _ in range(m * 3):
        if len(s) >= m or n < 2: break
        a, b = R.sample(range(n), 2)
        s.add((min(a, b), max(a, b)))
    e = [list(x) if R.random() < .5 else [x[1], x[0]] for x in s]
    R.shuffle(e)
    return e

def adj_of(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    return g

# ---------------- 841 Keys and Rooms ----------------
def rooms_ok(rooms):
    seen = {0}; st = [0]
    while st:
        for k in rooms[st.pop()]:
            if k not in seen: seen.add(k); st.append(k)
    return len(seen) == len(rooms)
def rooms_b(rooms):
    have = {0}
    while True:
        nxt = have | {k for r in have for k in rooms[r]}
        if nxt == have: return len(have) == len(rooms)
        have = nxt
def gen_rooms(n, tot, chain=False):
    rooms = [[] for _ in range(n)]
    if chain:
        p = list(range(1, n)); R.shuffle(p); p = [0] + p
        for i in range(n - 1): rooms[p[i]].append(p[i + 1])
        tot -= n - 1
    for _ in range(max(0, tot)):
        rooms[ri(0, n - 1)].append(ri(0, n - 1))
    return [sorted(set(r)) for r in rooms]
check(rooms_ok, rooms_b, lambda: [gen_rooms(ri(2, 6), ri(0, 10), R.random() < .3)], 300)
P(841, "canVisitAllRooms", [["rooms", "number[][]"]], "boolean",
"""There are `n` rooms numbered `0` to `n - 1`. Room `0` is open; every other room starts locked. Entering room `i` gives you all the keys listed in `rooms[i]`, where a key with number `k` unlocks room `k`. Keys can be used any number of times and you may move between unlocked rooms freely.

Return `true` if you can eventually enter every room, otherwise `false`.

Constraints: 2 ≤ n ≤ 1000, total number of keys ≤ 3000, 0 ≤ rooms[i][j] < n, the keys within one room are distinct.""", rooms_ok,
 [[[[1], [2], [3], []]], [[[1, 2], [0], [], [2]]], [[[2], [], [1]]],
  [[[], [0]]], [[[1], [0]]], [[[0], [1]]]] +
 [[gen_rooms(ri(5, 30), ri(5, 60), R.random() < .5)] for _ in range(6)] +
 [[gen_rooms(1000, 2900, True)], [gen_rooms(1000, 2500)]])

# ---------------- 928 Minimize Malware Spread II ----------------
def malware2(graph, initial):
    n = len(graph); ini = set(initial)
    comp = [-1] * n; sizes = []
    for s in range(n):
        if s in ini or comp[s] != -1: continue
        c = len(sizes); comp[s] = c; st = [s]; sz = 0
        while st:
            u = st.pop(); sz += 1
            for v in range(n):
                if graph[u][v] and v not in ini and comp[v] == -1: comp[v] = c; st.append(v)
        sizes.append(sz)
    who = defaultdict(set)
    for i in initial:
        for v in range(n):
            if graph[i][v] and v not in ini: who[comp[v]].add(i)
    gain = defaultdict(int)
    for c, s in who.items():
        if len(s) == 1: gain[next(iter(s))] += sizes[c]
    return min(initial, key=lambda i: (-gain[i], i))
def malware2_b(graph, initial):
    n = len(graph); best = None
    for rem in initial:
        inf = {i for i in initial if i != rem}; q = list(inf)
        while q:
            u = q.pop()
            for v in range(n):
                if v != rem and graph[u][v] and v not in inf: inf.add(v); q.append(v)
        key = (len(inf), rem)
        if best is None or key < best: best = key
    return best[1]
def gen_mal(n, m, k):
    g = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
    for a, b in rand_graph(n, m): g[a][b] = g[b][a] = 1
    return [g, R.sample(range(n), k)]
check(malware2, malware2_b, lambda: (lambda n: gen_mal(n, ri(0, n * 2), ri(1, n - 1)))(ri(2, 8)), 300)
P(928, "minMalwareSpread", [["graph", "number[][]"], ["initial", "number[]"]], "number",
"""A network of `n` nodes is given as an `n x n` adjacency matrix: `graph[i][j] == 1` means nodes `i` and `j` are directly connected (the matrix is symmetric and `graph[i][i] == 1`). The nodes listed in `initial` are infected with malware. Malware spreads along connections: any node connected to an infected node becomes infected, and this repeats until nothing changes.

You must delete exactly one node from `initial`: that node and all its connections are removed from the network entirely. Return the node whose removal makes the final number of infected nodes smallest. If several nodes tie, return the smallest index.

Constraints: 2 ≤ n ≤ 60, graph[i][j] is 0 or 1, graph[i][j] == graph[j][i], graph[i][i] == 1, 1 ≤ initial.length < n, the values of initial are distinct and in [0, n - 1].""", malware2,
 [[[[1, 1, 0], [1, 1, 0], [0, 0, 1]], [0, 1]],
  [[[1, 1, 0, 0], [1, 1, 1, 0], [0, 1, 1, 1], [0, 0, 1, 1]], [0, 2]],
  [[[1, 1, 0, 0, 0], [1, 1, 0, 0, 0], [0, 0, 1, 1, 1], [0, 0, 1, 1, 0], [0, 0, 1, 0, 1]], [3, 0, 2]],
  [[[1, 0], [0, 1]], [1]], [[[1, 1], [1, 1]], [1]]] +
 [gen_mal(n, ri(n // 2, n * 2), ri(1, max(1, n // 4))) for n in (8, 12, 20, 30)] +
 [gen_mal(60, 70, 6), gen_mal(60, 40, 10)])

# ---------------- 1298 Maximum Candies You Can Get from Boxes ----------------
def candies_ref(status, candies, keys, containedBoxes, initialBoxes):
    n = len(status); have = [False] * n; key = [False] * n; opened = [False] * n
    q = deque(); tot = 0
    def push(b):
        if have[b] and not opened[b] and (status[b] or key[b]): opened[b] = True; q.append(b)
    for b in initialBoxes: have[b] = True; push(b)
    while q:
        b = q.popleft(); tot += candies[b]
        for k in keys[b]: key[k] = True; push(k)
        for c in containedBoxes[b]: have[c] = True; push(c)
    return tot
def candies_b(status, candies, keys, containedBoxes, initialBoxes):
    have = set(initialBoxes); ks = set(); opened = set()
    while True:
        new = [b for b in have if b not in opened and (status[b] or b in ks)]
        if not new: return sum(candies[b] for b in opened)
        for b in new:
            opened.add(b); ks.update(keys[b]); have.update(containedBoxes[b])
def gen_boxes(n, popen=.5, kprob=.5, kmax=3):
    p = list(range(n)); R.shuffle(p)
    cont = [[] for _ in range(n)]; tops = []
    for i, b in enumerate(p):
        if i == 0 or R.random() < .25: tops.append(b)
        else: cont[p[ri(0, i - 1)]].append(b)
    status = [1 if R.random() < popen else 0 for _ in range(n)]
    candies = arr(n, 0, 1000)
    keys = [sorted(set(R.sample(range(n), ri(1, min(kmax, n))))) if R.random() < kprob else [] for _ in range(n)]
    init = [b for b in tops if R.random() < .7] or tops[:1]
    R.shuffle(init)
    return [status, candies, keys, [sorted(c) for c in cont], init]
check(candies_ref, candies_b, lambda: gen_boxes(ri(1, 7), R.random(), R.random()), 300)
P(1298, "maxCandies", [["status", "number[]"], ["candies", "number[]"], ["keys", "number[][]"], ["containedBoxes", "number[][]"], ["initialBoxes", "number[]"]], "number",
"""There are `n` boxes numbered `0` to `n - 1`. For box `i`:
- `status[i]` is `1` if the box is open and `0` if it is locked,
- `candies[i]` is the number of candies inside,
- `keys[i]` lists the boxes whose keys are inside it,
- `containedBoxes[i]` lists the boxes found inside it.

You start owning the boxes in `initialBoxes`. You may open any box you own that is open or for which you hold a key. Opening a box gives you its candies, its keys and the boxes inside it. Return the maximum total number of candies you can collect.

Constraints: 1 ≤ n ≤ 800, status[i] is 0 or 1, 0 ≤ candies[i] ≤ 1000, values in keys[i] are distinct and in [0, n - 1], every box is inside at most one other box and the containment has no cycles, initialBoxes are distinct and not inside any box, total number of keys ≤ 2400.""", candies_ref,
 [[[1, 0, 1, 0], [7, 5, 4, 100], [[], [], [1], []], [[1, 2], [3], [], []], [0]],
  [[0, 1, 1], [3, 2, 9], [[], [0], []], [[], [], []], [1, 0]],
  [[1, 0, 0], [1, 2, 3], [[2], [], []], [[1], [], []], [0]],
  [[0], [50], [[]], [[]], [0]], [[1], [0], [[]], [[]], [0]], [[1, 1], [4, 6], [[], []], [[], []], [1]]] +
 [gen_boxes(ri(10, 40), R.random(), R.random()) for _ in range(4)] +
 [gen_boxes(800, .3, .6, 3), gen_boxes(600, .1, .9, 2)])

# ---------------- 1361 Validate Binary Tree Nodes ----------------
def vbt(n, leftChild, rightChild):
    indeg = [0] * n
    for c in leftChild + rightChild:
        if c != -1:
            indeg[c] += 1
            if indeg[c] > 1: return False
    roots = [i for i in range(n) if indeg[i] == 0]
    if len(roots) != 1: return False
    seen = {roots[0]}; st = [roots[0]]
    while st:
        u = st.pop()
        for c in (leftChild[u], rightChild[u]):
            if c != -1:
                if c in seen: return False
                seen.add(c); st.append(c)
    return len(seen) == n
def vbt_b(n, leftChild, rightChild):
    if sum(c != -1 for c in leftChild + rightChild) != n - 1: return False
    for r in range(n):
        seen = [r]; ok = True; st = [r]
        while st and ok:
            u = st.pop()
            for c in (leftChild[u], rightChild[u]):
                if c != -1:
                    if c in seen: ok = False; break
                    seen.append(c); st.append(c)
        if ok and len(seen) == n: return True
    return False
def gen_vbt(n, bad):
    p = list(range(n)); R.shuffle(p)
    L = [-1] * n; Rt = [-1] * n; slots = [(p[0], 0), (p[0], 1)]
    for i in range(1, n):
        par, side = slots.pop(ri(0, len(slots) - 1))
        (L if side == 0 else Rt)[par] = p[i]
        slots += [(p[i], 0), (p[i], 1)]
    for _ in range(bad):
        t = R.choice([L, Rt]); t[ri(0, n - 1)] = ri(-1, n - 1)
    return [n, L, Rt]
check(vbt, vbt_b, lambda: gen_vbt(ri(1, 7), R.choice([0, 0, 1, 2])), 400)
P(1361, "validateBinaryTreeNodes", [["n", "number"], ["leftChild", "number[]"], ["rightChild", "number[]"]], "boolean",
"""There are `n` nodes numbered `0` to `n - 1`. Node `i` has left child `leftChild[i]` and right child `rightChild[i]`, where `-1` means no child. Node values carry no meaning; only the links matter.

Return `true` if these links form exactly one valid binary tree that contains all `n` nodes (one root, every other node with exactly one parent, no cycles, everything reachable from the root), otherwise `false`.

Constraints: 1 ≤ n ≤ 2000, leftChild.length == rightChild.length == n, -1 ≤ leftChild[i], rightChild[i] ≤ n - 1.""", vbt,
 [[4, [1, -1, 3, -1], [2, -1, -1, -1]], [4, [1, -1, 3, -1], [2, 3, -1, -1]], [3, [1, 0, -1], [-1, -1, -1]],
  [1, [-1], [-1]], [2, [-1, -1], [-1, -1]], [2, [1, 0], [-1, -1]], [3, [-1, -1, 0], [-1, -1, 1]], [1, [0], [-1]]] +
 [gen_vbt(ri(5, 30), R.choice([0, 1])) for _ in range(5)] +
 [gen_vbt(2000, 0), gen_vbt(2000, 1)])

# ---------------- 1466 Reorder Routes to Make All Paths Lead to City Zero ----------------
def reorder(n, connections):
    g = [[] for _ in range(n)]
    for a, b in connections: g[a].append((b, 1)); g[b].append((a, 0))
    seen = [False] * n; seen[0] = True; st = [0]; c = 0
    while st:
        u = st.pop()
        for v, w in g[u]:
            if not seen[v]: seen[v] = True; c += w; st.append(v)
    return c
def reorder_b(n, connections):
    g = adj_of(n, connections); d = [-1] * n; d[0] = 0; q = deque([0])
    while q:
        u = q.popleft()
        for v in g[u]:
            if d[v] < 0: d[v] = d[u] + 1; q.append(v)
    return sum(d[a] < d[b] for a, b in connections)
check(reorder, reorder_b, lambda: (lambda n: [n, tree_edges(n)])(ri(2, 9)), 300)
P(1466, "minReorder", [["n", "number"], ["connections", "number[][]"]], "number",
"""There are `n` cities numbered `0` to `n - 1` and `n - 1` one-way roads; `connections[i] = [a, b]` is a road from `a` to `b`. Ignoring direction, the roads connect all cities as a tree.

Return the minimum number of roads whose direction must be flipped so that every city can reach city `0`.

Constraints: 2 ≤ n ≤ 2500, connections.length == n - 1, 0 ≤ a, b ≤ n - 1, a ≠ b, the roads form a tree when direction is ignored.""", reorder,
 [[5, [[0, 1], [1, 2], [3, 2], [4, 0]]], [4, [[1, 0], [2, 0], [3, 2]]], [3, [[0, 1], [0, 2]]],
  [2, [[1, 0]]], [2, [[0, 1]]], [6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]]]] +
 [(lambda n: [n, tree_edges(n)])(ri(5, 50)) for _ in range(4)] + [[2500, tree_edges(2500)]])

# ---------------- 1971 Find if Path Exists in Graph ----------------
def valid_path(n, edges, source, destination):
    g = adj_of(n, edges); seen = {source}; st = [source]
    while st:
        u = st.pop()
        if u == destination: return True
        for v in g[u]:
            if v not in seen: seen.add(v); st.append(v)
    return False
def valid_path_b(n, edges, source, destination):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in edges: p[f(a)] = f(b)
    return f(source) == f(destination)
check(valid_path, valid_path_b, lambda: (lambda n: [n, rand_graph(n, ri(0, n)), ri(0, n - 1), ri(0, n - 1)])(ri(1, 8)), 300)
P(1971, "validPath", [["n", "number"], ["edges", "number[][]"], ["source", "number"], ["destination", "number"]], "boolean",
"""An undirected graph has `n` vertices numbered `0` to `n - 1` and the edges in `edges`, where `edges[i] = [u, v]` joins `u` and `v`. There are no self-loops or repeated edges.

Return `true` if there is a path from `source` to `destination`, otherwise `false`. A vertex always has a path to itself.

Constraints: 1 ≤ n ≤ 2000, 0 ≤ edges.length ≤ 1500, 0 ≤ u, v ≤ n - 1, u ≠ v, 0 ≤ source, destination ≤ n - 1.""", valid_path,
 [[3, [[0, 1], [1, 2], [2, 0]], 0, 2], [6, [[0, 1], [0, 2], [3, 5], [5, 4], [4, 3]], 0, 5], [1, [], 0, 0],
  [2, [], 0, 1], [2, [[0, 1]], 1, 0], [4, [[0, 1], [2, 3]], 3, 2]] +
 [(lambda n: [n, rand_graph(n, ri(n // 3, n)), ri(0, n - 1), ri(0, n - 1)])(ri(10, 40)) for _ in range(4)] +
 [[2000, rand_graph(2000, 1000), 0, 1999], [1500, [[i, i + 1] for i in range(1499)], 0, 1499]])

# ---------------- 2065 Maximum Path Quality of a Graph ----------------
def mpq(values, edges, maxTime):
    n = len(values); g = [[] for _ in range(n)]
    for a, b, t in edges: g[a].append((b, t)); g[b].append((a, t))
    dist = [float("inf")] * n; dist[0] = 0; h = [(0, 0)]
    while h:
        d, u = heapq.heappop(h)
        if d > dist[u]: continue
        for v, t in g[u]:
            if d + t < dist[v]: dist[v] = d + t; heapq.heappush(h, (d + t, v))
    cnt = [0] * n; cnt[0] = 1; best = 0
    def go(u, time, q):
        nonlocal best
        if u == 0 and q > best: best = q
        for v, t in g[u]:
            nt = time + t
            if nt + dist[v] <= maxTime:
                cnt[v] += 1
                go(v, nt, q + (values[v] if cnt[v] == 1 else 0))
                cnt[v] -= 1
    go(0, 0, values[0])
    return best
def mpq_b(values, edges, maxTime):
    n = len(values); g = [[] for _ in range(n)]
    for a, b, t in edges: g[a].append((b, t)); g[b].append((a, t))
    seen = {(0, 1, 0)}; q = [(0, 1, 0)]; best = 0
    while q:
        u, m, tm = q.pop()
        if u == 0: best = max(best, sum(values[i] for i in range(n) if m >> i & 1))
        for v, t in g[u]:
            s = (v, m | 1 << v, tm + t)
            if tm + t <= maxTime and s not in seen: seen.add(s); q.append(s)
    return best
def gen_mpq(n, m, tlo, thi, mt, vmax=10**8):
    deg = [0] * n; s = set(); e = []
    for _ in range(m * 4):
        if len(e) >= m or n < 2: break
        a, b = R.sample(range(n), 2)
        if (min(a, b), max(a, b)) in s or deg[a] >= 4 or deg[b] >= 4: continue
        s.add((min(a, b), max(a, b))); deg[a] += 1; deg[b] += 1; e.append([a, b, ri(tlo, thi)])
    return [arr(n, 0, vmax), e, mt]
check(mpq, mpq_b, lambda: (lambda n: gen_mpq(n, ri(0, 2 * n), 10, 40, ri(10, 70), 20))(ri(1, 7)), 200)
P(2065, "maximalPathQuality", [["values", "number[]"], ["edges", "number[][]"], ["maxTime", "number"]], "number",
"""An undirected graph has `n` nodes numbered `0` to `n - 1`; node `i` is worth `values[i]`. Each `edges[j] = [u, v, time]` joins `u` and `v` and takes `time` seconds to walk along in either direction.

A valid walk starts at node `0`, ends at node `0`, and takes at most `maxTime` seconds in total. Nodes and edges may be repeated. The quality of a walk is the sum of the values of the distinct nodes it visits (each node counts once). Return the maximum quality of a valid walk. The walk that never leaves node `0` is always valid.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ values[i] ≤ 10⁸, 0 ≤ edges.length ≤ 2000, 10 ≤ time ≤ 100, 10 ≤ maxTime ≤ 100, no repeated edges or self-loops, every node has at most 4 edges.""", mpq,
 [[[0, 32, 10, 43], [[0, 1, 10], [1, 2, 15], [0, 3, 10]], 49], [[5, 10, 15, 20], [[0, 1, 10], [1, 2, 10], [0, 3, 10]], 30],
  [[1, 2, 3, 4], [[0, 1, 10], [1, 2, 11], [2, 3, 12], [1, 3, 13]], 50], [[7], [], 10], [[3, 100], [[0, 1, 60]], 100],
  [[3, 100], [[0, 1, 51]], 100]] +
 [gen_mpq(ri(5, 12), ri(5, 20), 10, 30, ri(40, 100)) for _ in range(3)] +
 [gen_mpq(1000, 2000, 10, 100, 100), gen_mpq(30, 60, 10, 12, 100)])

# ---------------- 2101 Detonate the Maximum Bombs ----------------
def bombs_ref(bombs):
    n = len(bombs)
    g = [[j for j in range(n) if j != i and (bombs[i][0] - bombs[j][0]) ** 2 + (bombs[i][1] - bombs[j][1]) ** 2 <= bombs[i][2] ** 2] for i in range(n)]
    best = 0
    for s in range(n):
        seen = [False] * n; seen[s] = True; st = [s]; c = 1
        while st:
            for v in g[st.pop()]:
                if not seen[v]: seen[v] = True; c += 1; st.append(v)
        best = max(best, c)
    return best
def bombs_b(bombs):
    n = len(bombs)
    r = [[i == j or (x1 - x2) ** 2 + (y1 - y2) ** 2 <= r1 * r1 for j, (x2, y2, _) in enumerate(bombs)] for i, (x1, y1, r1) in enumerate(bombs)]
    for k in range(n):
        for i in range(n):
            if r[i][k]:
                for j in range(n):
                    if r[k][j]: r[i][j] = True
    return max(sum(row) for row in r)
def gen_bombs(n, cmax, rmax):
    return [[[ri(1, cmax), ri(1, cmax), ri(1, rmax)] for _ in range(n)]]
check(bombs_ref, bombs_b, lambda: gen_bombs(ri(1, 8), 20, 10), 300)
P(2101, "maximumDetonation", [["bombs", "number[][]"]], "number",
"""Each bomb is given as `bombs[i] = [x, y, r]`: it sits at point `(x, y)` and, when it explodes, sets off every bomb whose center lies within distance `r` of `(x, y)` (on the boundary counts). Those bombs explode in turn and set off further bombs.

You may detonate exactly one bomb by hand. Return the largest number of bombs that can end up exploding.

Constraints: 1 ≤ bombs.length ≤ 100, 1 ≤ x, y, r ≤ 10⁵.""", bombs_ref,
 [[[[2, 1, 3], [6, 1, 4]]], [[[1, 1, 5], [10, 10, 5]]], [[[1, 2, 3], [2, 3, 1], [3, 4, 2], [4, 5, 3], [5, 6, 4]]],
  [[[5, 5, 1]]], [[[1, 1, 3], [4, 5, 5]]], [[[1, 1, 100000], [1, 1, 1], [100000, 100000, 1]]]] +
 [gen_bombs(ri(10, 40), 100, 30) for _ in range(3)] +
 [gen_bombs(100, 1000, 150), gen_bombs(100, 100000, 100000), [[[i * 3 + 1, 1, 3] for i in range(100)]]])

# ---------------- 2368 Reachable Nodes With Restrictions ----------------
def reach_r(n, edges, restricted):
    bad = set(restricted); g = adj_of(n, edges); seen = {0}; st = [0]
    while st:
        for v in g[st.pop()]:
            if v not in seen and v not in bad: seen.add(v); st.append(v)
    return len(seen)
def reach_r_b(n, edges, restricted):
    bad = set(restricted); p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in edges:
        if a not in bad and b not in bad: p[f(a)] = f(b)
    return sum(f(i) == f(0) for i in range(n))
def gen_rr(n, k):
    return [n, tree_edges(n), R.sample(range(1, n), min(k, n - 1))]
check(reach_r, reach_r_b, lambda: (lambda n: gen_rr(n, ri(1, n - 1)))(ri(2, 9)), 300)
P(2368, "reachableNodes", [["n", "number"], ["edges", "number[][]"], ["restricted", "number[]"]], "number",
"""An undirected tree has `n` nodes numbered `0` to `n - 1` and edges `edges[i] = [a, b]`. The nodes in `restricted` may not be visited.

Starting at node `0` (which is never restricted), return how many nodes you can reach, counting node `0` itself.

Constraints: 2 ≤ n ≤ 2500, edges.length == n - 1, the edges form a tree, 1 ≤ restricted.length < n, the values of restricted are distinct and in [1, n - 1].""", reach_r,
 [[7, [[0, 1], [1, 2], [3, 1], [4, 0], [0, 5], [5, 6]], [4, 5]], [5, [[0, 1], [0, 2], [2, 3], [3, 4]], [3]], [3, [[0, 1], [1, 2]], [2]],
  [2, [[1, 0]], [1]], [4, [[0, 1], [0, 2], [0, 3]], [1, 2, 3]]] +
 [gen_rr(n, ri(1, n // 3)) for n in (10, 25, 60)] + [gen_rr(2500, 20)])

# ---------------- 2685 Count the Number of Complete Components ----------------
def complete_cc(n, edges):
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in edges: p[f(a)] = f(b)
    nodes = Counter(f(i) for i in range(n)); ec = Counter(f(a) for a, b in edges)
    return sum(ec[r] == k * (k - 1) // 2 for r, k in nodes.items())
def complete_cc_b(n, edges):
    E = {frozenset(e) for e in edges}; g = adj_of(n, edges); seen = set(); c = 0
    for s in range(n):
        if s in seen: continue
        comp = [s]; seen.add(s); i = 0
        while i < len(comp):
            for v in g[comp[i]]:
                if v not in seen: seen.add(v); comp.append(v)
            i += 1
        c += all(frozenset((a, b)) in E for a, b in combinations(comp, 2))
    return c
def gen_cc(n, cliques):
    p = list(range(n)); R.shuffle(p); e = []; i = 0
    while i < n:
        k = ri(1, 5); grp = p[i:i + k]; i += k
        if R.random() < cliques: e += [list(x) for x in combinations(grp, 2)]
        else: e += [[grp[j - 1], grp[j]] for j in range(1, len(grp))]
    R.shuffle(e)
    return [n, e]
check(complete_cc, complete_cc_b, lambda: R.choice([gen_cc(ri(1, 8), .5), (lambda n: [n, rand_graph(n, ri(0, 10))])(ri(1, 7))]), 300)
P(2685, "countCompleteComponents", [["n", "number"], ["edges", "number[][]"]], "number",
"""An undirected graph has `n` vertices numbered `0` to `n - 1` and edges `edges[i] = [a, b]`, with no self-loops or repeated edges.

A connected component is complete if every pair of distinct vertices in it is joined by an edge (a single vertex counts as complete). Return the number of complete connected components.

Constraints: 1 ≤ n ≤ 50, 0 ≤ edges.length ≤ n·(n - 1)/2, 0 ≤ a, b ≤ n - 1, a ≠ b, no repeated edges.""", complete_cc,
 [[6, [[0, 1], [0, 2], [1, 2], [3, 4]]], [6, [[0, 1], [0, 2], [1, 2], [3, 4], [3, 5]]], [3, []],
  [1, []], [4, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]]], [4, [[0, 1], [1, 2], [2, 3], [3, 0]]]] +
 [gen_cc(ri(10, 50), R.random()) for _ in range(4)] +
 [[50, [list(x) for x in combinations(range(50), 2)]], [50, rand_graph(50, 40)]])

# ---------------- 310 Minimum Height Trees ----------------
def mht(n, edges):
    if n <= 2: return list(range(n))
    g = [set() for _ in range(n)]
    for a, b in edges: g[a].add(b); g[b].add(a)
    leaves = [i for i in range(n) if len(g[i]) == 1]; left = n
    while left > 2:
        left -= len(leaves); nxt = []
        for u in leaves:
            v = g[u].pop(); g[v].discard(u)
            if len(g[v]) == 1: nxt.append(v)
        leaves = nxt
    return sorted(leaves)
def mht_b(n, edges):
    g = adj_of(n, edges)
    def h(r):
        d = {r: 0}; q = deque([r])
        while q:
            u = q.popleft()
            for v in g[u]:
                if v not in d: d[v] = d[u] + 1; q.append(v)
        return max(d.values())
    hs = [h(r) for r in range(n)]; m = min(hs)
    return [r for r in range(n) if hs[r] == m]
check(mht, mht_b, lambda: (lambda n: [n, tree_edges(n)])(ri(1, 10)), 300)
P(310, "findMinHeightTrees", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""An undirected tree has `n` nodes numbered `0` to `n - 1` and edges `edges[i] = [a, b]`. Choosing any node as the root gives a rooted tree whose height is the number of edges on the longest path from the root down to a leaf.

Return all nodes that, when chosen as the root, give the smallest possible height. The order of the returned nodes does not matter.

Constraints: 1 ≤ n ≤ 2000, edges.length == n - 1, the edges form a tree.""", mht,
 [[4, [[1, 0], [1, 2], [1, 3]]], [6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]], [1, []],
  [2, [[0, 1]]], [4, [[0, 1], [1, 2], [2, 3]]], [5, [[0, 1], [1, 2], [2, 3], [3, 4]]]] +
 [(lambda n: [n, tree_edges(n)])(ri(5, 60)) for _ in range(4)] +
 [[2000, tree_edges(2000)], [1000, [[i, i + 1] for i in range(999)]]], cmp="sorted")

# ---------------- 1245 Tree Diameter ----------------
def diameter(edges):
    n = len(edges) + 1; g = adj_of(n, edges)
    def far(s):
        d = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in g[u]:
                if d[v] < 0: d[v] = d[u] + 1; q.append(v)
        m = max(range(n), key=lambda i: d[i]); return m, d[m]
    return far(far(0)[0])[1]
def diameter_b(edges):
    n = len(edges) + 1; INF = 10**9
    d = [[0 if i == j else INF for j in range(n)] for i in range(n)]
    for a, b in edges: d[a][b] = d[b][a] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]: d[i][j] = d[i][k] + d[k][j]
    return max(max(r) for r in d)
check(diameter, diameter_b, lambda: [tree_edges(ri(1, 10))], 300)
P(1245, "treeDiameter", [["edges", "number[][]"]], "number",
"""An undirected tree has `n = edges.length + 1` nodes numbered `0` to `n - 1`, and `edges[i] = [a, b]` joins `a` and `b`.

Return the diameter of the tree: the number of edges on the longest simple path between any two nodes.

Constraints: 0 ≤ edges.length < 2000, the edges form a tree on nodes 0 to edges.length.""", diameter,
 [[[[0, 1], [0, 2]]], [[[0, 1], [1, 2], [2, 3], [1, 4], [4, 5]]], [[]],
  [[[1, 0]]], [[[0, 1], [0, 2], [0, 3], [0, 4]]], [[[0, 1], [1, 2], [2, 3], [3, 4]]]] +
 [[tree_edges(ri(5, 60))] for _ in range(4)] + [[tree_edges(2000)], [[[i, i + 1] for i in range(999)]]])

# ---------------- 1377 Frog Position After T Seconds ----------------
def frog(n, edges, t, target):
    g = adj_of(n + 1, edges)
    st = [(1, 0, 0, 1.0)]
    while st:
        u, par, tm, p = st.pop()
        kids = [v for v in g[u] if v != par]
        if u == target:
            return round(p, 9) if tm == t or (tm < t and not kids) else 0.0
        if tm < t:
            for v in kids: st.append((v, u, tm + 1, p / len(kids)))
    return 0.0
def frog_b(n, edges, t, target):
    g = adj_of(n + 1, edges)
    par = [0] * (n + 1); order = [1]; seen = {1}
    for u in order:
        for v in g[u]:
            if v not in seen: seen.add(v); par[v] = u; order.append(v)
    dist = [0.0] * (n + 1); dist[1] = 1.0
    for _ in range(t):
        nd = [0.0] * (n + 1)
        for u in range(1, n + 1):
            if dist[u] == 0: continue
            kids = [v for v in g[u] if par[v] == u]
            if kids:
                for v in kids: nd[v] += dist[u] / len(kids)
            else: nd[u] += dist[u]
        dist = nd
    return round(dist[target], 9)
def gen_frog(n, t):
    return [n, tree_edges(n, 1), t, ri(1, n)]
check(frog, frog_b, lambda: gen_frog(ri(1, 9), ri(1, 6)), 400)
P(1377, "frogPosition", [["n", "number"], ["edges", "number[][]"], ["t", "number"], ["target", "number"]], "number",
"""An undirected tree has `n` vertices numbered `1` to `n` with edges `edges[i] = [a, b]`. A frog starts on vertex `1` at time 0. Every second it jumps to one of the neighboring vertices it has never visited, choosing uniformly at random among them. If no unvisited neighbor exists, it stays where it is forever.

Return the probability that the frog is on vertex `target` after exactly `t` seconds. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ n ≤ 100, edges.length == n - 1, the edges form a tree, 1 ≤ t ≤ 50, 1 ≤ target ≤ n.""", frog,
 [[7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 2, 4], [7, [[1, 2], [1, 3], [1, 7], [2, 4], [2, 6], [3, 5]], 1, 7],
  [3, [[1, 2], [2, 3]], 1, 3], [1, [], 5, 1], [2, [[1, 2]], 3, 2], [2, [[1, 2]], 1, 1],
  [4, [[1, 2], [1, 3], [3, 4]], 5, 4], [4, [[1, 2], [1, 3], [1, 4]], 1, 1]] +
 [gen_frog(ri(10, 40), ri(1, 10)) for _ in range(4)] + [gen_frog(100, 50), [100, [[i, i + 1] for i in range(1, 100)], 50, 51]], cmp="float")

# ---------------- 1719 Number Of Ways To Reconstruct A Tree ----------------
def ways(pairs):
    adj = defaultdict(set)
    for a, b in pairs: adj[a].add(b); adj[b].add(a)
    n = len(adj)
    root = next((x for x in adj if len(adj[x]) == n - 1), None)
    if root is None: return 0
    res = 1
    for x in adj:
        if x == root: continue
        dx = len(adj[x]); par = None
        for y in adj[x]:
            if len(adj[y]) >= dx and (par is None or len(adj[y]) < len(adj[par])): par = y
        if par is None: return 0
        for y in adj[x]:
            if y != par and y not in adj[par]: return 0
        if len(adj[par]) == dx: res = 2
    return res
def ways_b(pairs):
    want = {(min(a, b), max(a, b)) for a, b in pairs}
    V = sorted({v for p in pairs for v in p}); k = len(V); cnt = 0
    for ps in product(range(-1, k), repeat=k):
        if sum(p == -1 for p in ps) != 1 or any(ps[i] == i for i in range(k)): continue
        got = set(); ok = True
        for i in range(k):
            u = ps[i]; steps = 0
            while u != -1 and steps <= k:
                got.add((min(V[i], V[u]), max(V[i], V[u]))); u = ps[u]; steps += 1
            if steps > k: ok = False; break
        if ok and got == want: cnt += 1
    return min(cnt, 2)
def gen_ways(k, noise, vmax=500, shape=.5):
    labels = R.sample(range(1, vmax + 1), k)
    par = [-1] + [ri(0, i - 1) if R.random() < shape else i - 1 for i in range(1, k)]
    s = set()
    for i in range(1, k):
        u = par[i]
        while u != -1:
            a, b = labels[i], labels[u]; s.add((min(a, b), max(a, b))); u = par[u]
    s = list(s)
    for _ in range(noise):
        if s and R.random() < .5: s.pop(ri(0, len(s) - 1))
        else:
            a, b = R.sample(labels, 2); s.append((min(a, b), max(a, b)))
    s = sorted(set(s)); R.shuffle(s)
    return [[list(x) for x in s]] if s else [[[labels[0], labels[1]]]]
def ways_tree(par, noise, extra=False):
    """ancestor pairs of the tree given by parent array par (par[0] = -1), relabelled"""
    par = list(par); par[0] = -1; k = len(par)
    if extra: par.append(k - 1); k += 1          # one node with a single child -> ambiguous
    labels = R.sample(range(1, 501), k); s = set()
    for i in range(1, k):
        u = par[i]
        while u != -1:
            a, b = labels[i], labels[u]; s.add((min(a, b), max(a, b))); u = par[u]
    s = sorted(s)
    for _ in range(noise): s.pop(ri(0, len(s) - 1))
    R.shuffle(s)
    return [[list(x) for x in s]]
check(ways, ways_b, lambda: gen_ways(ri(2, 5), R.choice([0, 0, 1, 2]), 9, R.random()), 400)
P(1719, "checkWays", [["pairs", "number[][]"]], "number",
"""You are given `pairs`, where `pairs[i] = [x, y]` with `x < y`, and no pair repeats. Consider rooted trees (any number of children per node) whose node set is exactly the set of values appearing in `pairs`, such that for every two nodes `x` and `y`, the pair `[x, y]` appears in `pairs` if and only if one of them is an ancestor of the other.

Return `0` if no such tree exists, `1` if exactly one exists, and `2` if more than one exists. Two trees differ if some node has a different parent.

Constraints: 1 ≤ pairs.length ≤ 2000, 1 ≤ x < y ≤ 500, all pairs are distinct.""", ways,
 [[[[1, 2], [2, 3]]], [[[1, 2], [2, 3], [1, 3]]], [[[1, 2], [2, 3], [2, 4], [1, 5]]],
  [[[3, 7]]], [[[1, 2], [1, 3], [1, 4], [2, 3]]], [[[1, 2], [3, 4]]], [[[1, 2], [1, 3], [2, 3], [3, 4], [1, 4]]]] +
 [gen_ways(ri(5, 15), ri(0, 1)) for _ in range(4)] +
 [ways_tree([(i - 1) // 2 for i in range(127)], 0), ways_tree([(i - 1) // 3 for i in range(120)], 1), ways_tree([(i - 1) // 3 for i in range(120)], 0, True), gen_ways(150, 0, 500, .97), gen_ways(50, 0, 500, .2)])

dump(__file__)

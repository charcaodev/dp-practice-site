from pk import *

def rdag_edges(n, m):
    """m distinct directed edges, random (may contain cycles)"""
    s = set()
    while len(s) < m:
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: s.add((a, b))
    return [list(e) for e in s]

# ---------------- 3310 Remove Methods From Project ----------------
def remmeth(n, k, invocations):
    g = [[] for _ in range(n)]
    for a, b in invocations: g[a].append(b)
    sus = [False] * n; sus[k] = True; st = [k]
    while st:
        u = st.pop()
        for v in g[u]:
            if not sus[v]: sus[v] = True; st.append(v)
    for a, b in invocations:
        if not sus[a] and sus[b]: return list(range(n))
    return [i for i in range(n) if not sus[i]]
def remmeth_b(n, k, invocations):
    reach = [[i == j for j in range(n)] for i in range(n)]
    for a, b in invocations: reach[a][b] = True
    for m in range(n):
        for i in range(n):
            for j in range(n):
                if reach[i][m] and reach[m][j]: reach[i][j] = True
    S = {j for j in range(n) if reach[k][j]}
    if any(a not in S and b in S for a, b in invocations): return list(range(n))
    return sorted(set(range(n)) - S)
def g3310(n, m): return [n, ri(0, n - 1), rdag_edges(n, min(m, n * (n - 1)))]
check(remmeth, remmeth_b, lambda: g3310(ri(1, 6), ri(0, 8)), 300)
def g3310_tree_ok(n):   # suspicious part closed: a chain hanging off k with no outside callers
    k = ri(0, n - 1); others = [i for i in range(n) if i != k]; R.shuffle(others)
    grp = [k] + others[: n // 3]; rest = others[n // 3:]
    e = [[grp[i - 1], grp[i]] for i in range(1, len(grp))]
    e += [[rest[ri(0, i - 1)], rest[i]] for i in range(1, len(rest))]
    e += [[x, ri(0, n - 1)] for x in grp[:3] if True]
    e = [x for x in e if x[0] != x[1]]
    e = [list(t) for t in {tuple(x) for x in e}]
    return [n, k, e]
assert sorted(remmeth(4, 1, [[1, 2], [0, 1], [3, 2]])) == [0, 1, 2, 3]
assert remmeth(5, 0, [[1, 2], [0, 2], [0, 1], [3, 4]]) == [3, 4]
P(3310, "remainingMethods", [["n", "number"], ["k", "number"], ["invocations", "number[][]"]], "number[]",
"""A project has `n` methods numbered `0` to `n - 1`. Each `invocations[i] = [a, b]` means method `a` calls method `b` (a directed edge).

Method `k` has a bug. Every method that `k` can reach by following calls (directly or through other methods), together with `k` itself, is *suspicious*. You want to delete all suspicious methods, but only if no non-suspicious method calls a suspicious one; if some does, delete nothing.

Return the methods that remain, in any order.

Constraints: 1 ≤ n ≤ 700, 0 ≤ k ≤ n - 1, 0 ≤ invocations.length ≤ 1000, invocations[i] = [a, b] with 0 ≤ a, b ≤ n - 1 and a ≠ b, no invocation repeats.""", remmeth,
 [[4, 1, [[1, 2], [0, 1], [3, 2]]], [5, 0, [[1, 2], [0, 2], [0, 1], [3, 4]]], [3, 2, [[1, 2], [0, 1], [2, 0]]],
  [1, 0, []], [2, 1, [[0, 1]]], [2, 0, [[0, 1]]]] +
 [g3310(ri(5, 15), ri(3, 20)) for _ in range(3)] + [g3310_tree_ok(ri(8, 20)) for _ in range(3)] +
 [g3310(700, 700), g3310_tree_ok(700)], cmp="sorted")

# ---------------- 3341 / 3342 Find Minimum Time to Reach Last Room ----------------
def mintime(mt, alt):
    n, m = len(mt), len(mt[0]); INF = float("inf")
    d = [[INF] * m for _ in range(n)]; d[0][0] = 0; pq = [(0, 0, 0)]
    while pq:
        t, i, j = heapq.heappop(pq)
        if t > d[i][j]: continue
        if i == n - 1 and j == m - 1: return t
        c = (1 + (i + j) % 2) if alt else 1
        for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= x < n and 0 <= y < m:
                nt = max(t, mt[x][y]) + c
                if nt < d[x][y]: d[x][y] = nt; heapq.heappush(pq, (nt, x, y))
def mintime_b(mt, alt):
    n, m = len(mt), len(mt[0]); INF = float("inf")
    d = {(0, 0, 0): 0}   # state (i, j, parity of moves made)
    changed = True
    while changed:
        changed = False
        for (i, j, p), t in list(d.items()):
            c = (1 + p) if alt else 1
            for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= x < n and 0 <= y < m:
                    nt = max(t, mt[x][y]) + c; key = (x, y, 1 - p)
                    if nt < d.get(key, INF): d[key] = nt; changed = True
    return min(v for (i, j, p), v in d.items() if i == n - 1 and j == m - 1)
def gmt(n, m, hi):
    g = grid(n, m, 0, hi); g[0][0] = 0; return g
check(lambda g: mintime(g, False), lambda g: mintime_b(g, False), lambda: [gmt(ri(2, 4), ri(2, 4), ri(0, 12))], 200)
check(lambda g: mintime(g, True), lambda g: mintime_b(g, True), lambda: [gmt(ri(2, 4), ri(2, 4), ri(0, 12))], 200)
assert mintime([[0, 4], [4, 4]], False) == 6 and mintime([[0, 4], [4, 4]], True) == 7
ROOM_CASES = [[[[0, 4], [4, 4]]], [[[0, 0, 0], [0, 0, 0]]], [[[0, 1], [1, 2]]], [[[0, 5]] * 1 + [[3, 1]]],
  [[[0, 10**9], [10**9, 10**9]]], [[[0] * 6 for _ in range(6)]]] + \
 [[gmt(ri(2, 8), ri(2, 8), ri(0, 30))] for _ in range(4)] + [[gmt(40, 50, 99)], [gmt(50, 2, 10**9)]]
def mt1(moveTime): return mintime(moveTime, False)
def mt2(moveTime): return mintime(moveTime, True)
P(3341, "minTimeToReach", [["moveTime", "number[][]"]], "number",
"""A dungeon is an `n x m` grid of rooms. You are in room `(0, 0)` at time `0` and want to reach room `(n - 1, m - 1)`. Each second-long move goes to an edge-adjacent room. You may start moving into room `(i, j)` only at a time `t ≥ moveTime[i][j]`; you can wait as long as you like.

Return the earliest time at which you can be in room `(n - 1, m - 1)`.

Constraints: 2 ≤ n, m ≤ 50, 0 ≤ moveTime[i][j] ≤ 10⁹, moveTime[0][0] = 0.""", mt1, ROOM_CASES)
P(3342, "minTimeToReach", [["moveTime", "number[][]"]], "number",
"""A dungeon is an `n x m` grid of rooms. You are in room `(0, 0)` at time `0` and want to reach room `(n - 1, m - 1)`, moving each time to an edge-adjacent room. You may start moving into room `(i, j)` only at a time `t ≥ moveTime[i][j]`; you can wait as long as you like.

Moves alternate in duration: your first move takes 1 second, the second 2 seconds, the third 1 second, the fourth 2 seconds, and so on.

Return the earliest time at which you can be in room `(n - 1, m - 1)`.

Constraints: 2 ≤ n, m ≤ 50, 0 ≤ moveTime[i][j] ≤ 10⁹, moveTime[0][0] = 0.""", mt2, ROOM_CASES)

# ---------------- 3377 Digit Operations to Make Two Integers Equal ----------------
SIEVE = bytearray([1]) * 10000; SIEVE[0] = SIEVE[1] = 0
for i in range(2, 100):
    if SIEVE[i]: SIEVE[i * i::i] = bytearray(len(SIEVE[i * i::i]))
def _nbrs(x, L, lead0):
    s = str(x) if lead0 == "var" else str(x).zfill(L); out = []
    for i, ch in enumerate(s):
        d = int(ch)
        for nd in (d - 1, d + 1):
            if 0 <= nd <= 9 and (lead0 or i > 0 or nd > 0 or L == 1 and False):
                if not lead0 and i == 0 and nd == 0: continue
                out.append(int(s[:i] + str(nd) + s[i + 1:]))
    return out
def digops_v(n, m, lead0):
    L = len(str(n))
    if SIEVE[n] or SIEVE[m]: return -1
    d = {n: n}; pq = [(n, n)]
    while pq:
        c, x = heapq.heappop(pq)
        if c > d[x]: continue
        if x == m: return c
        for y in _nbrs(x, L, lead0):
            if not SIEVE[y] and c + y < d.get(y, float("inf")):
                d[y] = c + y; heapq.heappush(pq, (c + y, y))
    return -1
def digops(n, m): return digops_v(n, m, False)
def digops_b(n, m):   # Bellman-Ford over all same-width numbers
    L = len(str(n))
    if SIEVE[n] or SIEVE[m]: return -1
    lo = 10 ** (L - 1) if L > 1 else 1
    INF = float("inf"); d = {x: INF for x in range(lo, 10 ** L)}; d[n] = n
    for _ in range(len(d)):
        ch = False
        for x in d:
            if d[x] == INF or SIEVE[x]: continue
            for y in _nbrs(x, L, False):
                if not SIEVE[y] and d[x] + y < d[y]: d[y] = d[x] + y; ch = True
        if not ch: break
    return -1 if d[m] == INF else d[m]
def g3377(L):
    while True:
        lo = 10 ** (L - 1) if L > 1 else 1
        a, b = ri(lo, 10 ** L - 1), ri(lo, 10 ** L - 1)
        if digops_v(a, b, False) == digops_v(a, b, True) == digops_v(a, b, "var"): return [a, b]
check(digops, digops_b, lambda: g3377(ri(1, 2)), 150)
assert digops(10, 12) == 85 and digops(4, 8) == -1 and digops(6, 2) == -1
cases3377 = [[10, 12], [4, 8], [6, 2], [1, 1], [4, 4], [9, 9], [20, 30]]
for c in cases3377: assert digops_v(*c, False) == digops_v(*c, True) == digops_v(*c, "var")
P(3377, "minOperations", [["n", "number"], ["m", "number"]], "number",
"""You are given two integers `n` and `m` with the same number of digits. You may repeat these operations on `n`:

- pick a digit of `n` that is not 9 and increase it by 1;
- pick a digit of `n` that is not 0 and decrease it by 1.

`n` keeps its number of digits (its leading digit never becomes 0), and `n` must never be a prime number: not at the start and not after any operation.

The cost of a transformation is the sum of all values `n` takes, including its original value and its final value. Return the minimum cost to turn `n` into `m`, or `-1` if it cannot be done.

Constraints: 1 ≤ n, m < 10⁴, n and m have the same number of digits.""", digops,
 cases3377 + [g3377(ri(2, 4)) for _ in range(5)] + [g3377(4) for _ in range(3)])

# ---------------- 3383 Minimum Runes to Add to Cast Spell ----------------
def runes(n, crystals, flowFrom, flowTo):
    g = [[] for _ in range(n)]
    for a, b in zip(flowFrom, flowTo): g[a].append(b)
    # iterative Tarjan
    idx = [0] * n; low = [0] * n; on = [False] * n; comp = [-1] * n; seen = [False] * n
    st = []; cnt = 1; nc = 0
    for s in range(n):
        if seen[s]: continue
        work = [(s, 0)]
        while work:
            u, i = work.pop()
            if i == 0:
                seen[u] = True; idx[u] = low[u] = cnt; cnt += 1; st.append(u); on[u] = True
            if i < len(g[u]):
                work.append((u, i + 1)); v = g[u][i]
                if not seen[v]: work.append((v, 0))
                elif on[v]: low[u] = min(low[u], idx[v])
                continue
            if low[u] == idx[u]:
                while True:
                    w = st.pop(); on[w] = False; comp[w] = nc
                    if w == u: break
                nc += 1
            if work: p = work[-1][0]; low[p] = min(low[p], low[u])
    indeg = [0] * nc; has = [False] * nc
    for a, b in zip(flowFrom, flowTo):
        if comp[a] != comp[b]: indeg[comp[b]] += 1
    for c in crystals: has[comp[c]] = True
    return sum(1 for c in range(nc) if indeg[c] == 0 and not has[c])
def runes_b(n, crystals, flowFrom, flowTo):
    E = list(zip(flowFrom, flowTo)); cand = [(a, b) for a in range(n) for b in range(n) if a != b]
    def ok(es):
        g = [[] for _ in range(n)]
        for a, b in es: g[a].append(b)
        vis = set(crystals); st = list(crystals)
        while st:
            u = st.pop()
            for v in g[u]:
                if v not in vis: vis.add(v); st.append(v)
        return len(vis) == n
    for k in range(n + 1):
        for extra in combinations(cand, k):
            if ok(E + list(extra)): return k
def g3383(n, m, nc):
    e = rdag_edges(n, min(m, n * (n - 1)))
    return [n, R.sample(range(n), nc), [a for a, b in e], [b for a, b in e]]
check(runes, runes_b, lambda: g3383(ri(2, 5), ri(0, 7), 1), 150)
assert runes(5, [0], [0, 1, 2, 3], [1, 2, 3, 0]) == 1
P(3383, "minRunesToAdd", [["n", "number"], ["crystals", "number[]"], ["flowFrom", "number[]"], ["flowTo", "number[]"]], "number",
"""There are `n` focus points numbered `0` to `n - 1`. The points listed in `crystals` hold a magic crystal. There are directed runes: rune `i` carries magic from `flowFrom[i]` to `flowTo[i]`.

A point receives magic if it holds a crystal or if magic flows into it along a rune from a point that receives magic. Return the minimum number of new directed runes (each between two distinct points) that must be added so that every point receives magic.

Constraints: 2 ≤ n ≤ 800, 1 ≤ crystals.length ≤ n, crystals are distinct, 0 ≤ flowFrom.length = flowTo.length ≤ 800, flowFrom[i] ≠ flowTo[i], no rune repeats.""", runes,
 [[5, [0], [0, 1, 2, 3], [1, 2, 3, 0]], [6, [3, 5], [0, 1, 2, 3, 5], [1, 2, 0, 4, 0]], [4, [1], [], []],
  [2, [0, 1], [], []], [3, [2], [0, 1], [1, 0]]] +
 [g3383(ri(6, 15), ri(3, 25), ri(1, 3)) for _ in range(4)] + [g3383(800, 600, 5), g3383(800, 800, 1), g3383(200, 600, 2)])

# ---------------- 3385 Minimum Time to Break Locks II ----------------
def locks(strength):
    n = len(strength); INF = float("inf")
    cost = [[(s + j) // (j + 1) for j in range(n)] for s in strength]   # lock i broken j-th
    u = [0] * (n + 1); v = [0] * (n + 1); p = [0] * (n + 1); way = [0] * (n + 1)
    for i in range(1, n + 1):
        p[0] = i; j0 = 0; minv = [INF] * (n + 1); used = [False] * (n + 1)
        while True:
            used[j0] = True; i0 = p[j0]; delta = INF; j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if cur < minv[j]: minv[j] = cur; way[j] = j0
                    if minv[j] < delta: delta = minv[j]; j1 = j
            for j in range(n + 1):
                if used[j]: u[p[j]] += delta; v[j] -= delta
                else: minv[j] -= delta
            j0 = j1
            if p[j0] == 0: break
        while j0:
            j1 = way[j0]; p[j0] = p[j1]; j0 = j1
    return -v[0]
def locks_b(strength):
    return min(sum((s + j) // (j + 1) for j, s in enumerate(pm)) for pm in permutations(strength))
check(locks, locks_b, lambda: [arr(ri(1, 6), 1, 30)], 200)
assert locks([3, 4, 1]) == 4
P(3385, "findMinimumTime", [["strength", "number[]"]], "number",
"""You must break `n` locks, in any order you choose; lock `i` needs energy at least `strength[i]`.

A sword starts with energy `0` and factor `X = 1`. Each minute, its energy grows by `X`. As soon as the energy is at least the strength of the lock you are working on, you break it (at the end of that minute); then the energy resets to `0` and `X` increases by 1.

Return the minimum total number of minutes needed to break all the locks.

Constraints: 1 ≤ n ≤ 40, 1 ≤ strength[i] ≤ 10⁶.""", locks,
 [[[3, 4, 1]], [[2, 5, 4]], [[7, 3, 6, 18]], [[1]], [[10**6]], [[5, 5, 5, 5, 5]]] +
 [[arr(ri(5, 10), 1, 50)] for _ in range(3)] + [[arr(40, 1, 10**6)], [arr(40, 1, 100)]])

# ---------------- 3387 Maximize Amount After Two Days of Conversions ----------------
def _rates(init, pairs, rates):
    g = defaultdict(list)
    for (a, b), r in zip(pairs, rates): g[a].append((b, r)); g[b].append((a, 1 / r))
    val = {init: 1.0}; st = [init]
    while st:
        u = st.pop()
        for v, r in g[u]:
            if v not in val: val[v] = val[u] * r; st.append(v)
    return val
def twoday(initialCurrency, pairs1, rates1, pairs2, rates2):
    a = _rates(initialCurrency, pairs1, rates1); b = _rates(initialCurrency, pairs2, rates2)
    return round(max(a[c] / b[c] for c in a if c in b), 9)
def twoday_b(initialCurrency, pairs1, rates1, pairs2, rates2):
    def relax(start, pairs, rates):
        best = dict(start)
        for _ in range(30):
            for (x, y), r in zip(pairs, rates):
                for u, v, q in ((x, y, r), (y, x, 1 / r)):
                    if u in best and best[u] * q > best.get(v, 0) * (1 + 1e-12): best[v] = best[u] * q
        return best
    d1 = relax({initialCurrency: 1.0}, pairs1, rates1)
    d2 = relax(d1, pairs2, rates2)
    return round(d2[initialCurrency], 9)
CUR = ["USD", "EUR", "JPY", "GBP", "CHF", "CAD", "AUD", "NZD", "SEK", "NOK", "INR", "BRL", "MXN", "KRW"]
def _forest(cs, m):
    cs = cs[:]; R.shuffle(cs); pairs, rates = [], []
    lv = {c: R.uniform(0, 1) for c in cs}
    edges = [(cs[ri(0, i - 1)], cs[i]) for i in range(1, len(cs))]
    R.shuffle(edges)
    for x, y in edges[:m]:
        # rate x -> y = round to 1 decimal in [1, 10]; consistent because forest
        r = round(R.uniform(1.0, 10.0), 1)
        if R.random() < .5: x, y = y, x
        pairs.append([x, y]); rates.append(r)
    return pairs, rates
def g3387(k1, k2, m1, m2):
    init = R.choice(CUR[:4])
    c1 = [init] + R.sample([c for c in CUR if c != init], k1)
    c2 = [init] + R.sample([c for c in CUR if c != init], k2)
    p1, r1 = _forest(c1, m1); p2, r2 = _forest(c2, m2)
    return [init, p1, r1, p2, r2]
def _close(a, b): return abs(a - b) <= 1e-6 * max(1, abs(a))
for _ in range(200):
    t = g3387(ri(1, 4), ri(1, 4), ri(1, 4), ri(1, 4))
    assert _close(twoday(*t), twoday_b(*t)), t
assert _close(twoday("EUR", [["EUR", "USD"], ["USD", "JPY"]], [2.0, 3.0], [["JPY", "USD"], ["USD", "CHF"], ["CHF", "EUR"]], [4.0, 5.0, 6.0]), 720.0)
P(3387, "maxAmount", [["initialCurrency", "string"], ["pairs1", "string[][]"], ["rates1", "number[]"], ["pairs2", "string[][]"], ["rates2", "number[]"]], "number",
"""You hold `1.0` unit of `initialCurrency`. On day 1 you may perform any number of conversions (possibly none) using `pairs1`/`rates1`; then on day 2 any number of conversions using `pairs2`/`rates2`.

`pairs1[i] = [s, t]` means that on day 1 you can turn each unit of `s` into `rates1[i]` units of `t`, and each unit of `t` into `1 / rates1[i]` units of `s`. Day 2 works the same way with `pairs2` and `rates2`.

Within each day the rates are consistent: the conversion graph of a day has no cycles, so there is no way to make money by converting in a loop on a single day.

Return the largest amount of `initialCurrency` you can hold at the end of day 2 (answers within 10⁻⁶ relative error are accepted).

Constraints: currency names are 3 uppercase letters, 1 ≤ pairs1.length, pairs2.length ≤ 13, 1.0 ≤ rates1[i], rates2[i] ≤ 10.0, each day's pairs form a forest.""", twoday,
 [["EUR", [["EUR", "USD"], ["USD", "JPY"]], [2.0, 3.0], [["JPY", "USD"], ["USD", "CHF"], ["CHF", "EUR"]], [4.0, 5.0, 6.0]],
  ["NGN", [["NGN", "EUR"]], [9.0], [["NGN", "EUR"]], [6.0]],
  ["USD", [["USD", "EUR"]], [1.0], [["EUR", "JPY"]], [10.0]],
  ["USD", [["EUR", "JPY"]], [2.5], [["USD", "GBP"]], [3.0]],
  ["USD", [["USD", "EUR"]], [2.0], [["EUR", "USD"]], [2.0]]] +
 [g3387(ri(2, 5), ri(2, 5), ri(1, 5), ri(1, 5)) for _ in range(4)] + [g3387(13, 13, 13, 13), g3387(13, 10, 9, 13)], cmp="float")

# ---------------- 3419 Minimize the Maximum Edge Weight of Graph ----------------
def minmaxw(n, edges, threshold):
    rg = [[] for _ in range(n)]
    for a, b, w in edges: rg[b].append((a, w))
    d = [float("inf")] * n; d[0] = 0; pq = [(0, 0)]
    while pq:
        c, u = heapq.heappop(pq)
        if c > d[u]: continue
        for v, w in rg[u]:
            nc = max(c, w)
            if nc < d[v]: d[v] = nc; heapq.heappush(pq, (nc, v))
    r = max(d)
    return -1 if r == float("inf") else r
def minmaxw_b(n, edges, threshold):
    best = -1
    for lim in sorted({w for _, _, w in edges}, reverse=True):
        rg = [[] for _ in range(n)]
        for a, b, w in edges:
            if w <= lim: rg[b].append(a)
        vis = {0}; q = [0]
        for u in q:
            for v in rg[u]:
                if v not in vis: vis.add(v); q.append(v)
        if len(vis) == n: best = lim
        else: break
    return best if n > 1 else 0
def g3419(n, m, hi):
    e = [[a, b, ri(1, hi)] for a, b in rdag_edges(n, min(m, n * (n - 1)))]
    return [n, e, ri(1, n - 1)]
def g3419c(n, extra, hi):   # every node can reach 0
    e = []
    for i in range(1, n): e.append([i, ri(0, i - 1), ri(1, hi)])
    for _ in range(extra):
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a != b: e.append([a, b, ri(1, hi)])
    perm = list(range(1, n)); R.shuffle(perm); perm = [0] + perm
    return [n, [[perm[a], perm[b], w] for a, b, w in e], ri(1, n - 1)]
check(minmaxw, minmaxw_b, lambda: g3419(ri(2, 6), ri(1, 14), 9), 300)
check(minmaxw, minmaxw_b, lambda: g3419c(ri(2, 6), ri(0, 6), 9), 200)
P(3419, "minMaxWeight", [["n", "number"], ["edges", "number[][]"], ["threshold", "number"]], "number",
"""A directed weighted graph has `n` nodes numbered `0` to `n - 1`; `edges[i] = [a, b, w]` is an edge from `a` to `b` with weight `w`.

Remove some edges (possibly none) so that:

- node `0` can be reached from every other node;
- the largest weight among the remaining edges is as small as possible;
- every node has at most `threshold` outgoing edges left.

Return that smallest possible maximum edge weight, or `-1` if node `0` cannot be reached from every node.

Constraints: 2 ≤ n ≤ 500, 1 ≤ threshold ≤ n - 1, 1 ≤ edges.length ≤ 800, a ≠ b, 1 ≤ w ≤ 10⁶.""", minmaxw,
 [[5, [[1, 0, 1], [2, 0, 2], [3, 0, 1], [4, 3, 1], [2, 1, 1]], 2], [5, [[0, 1, 1], [0, 2, 2], [0, 3, 1], [0, 4, 1]], 1],
  [4, [[1, 2, 3], [2, 0, 7], [3, 0, 9], [3, 1, 4]], 1], [2, [[1, 0, 5]], 1], [3, [[1, 0, 1], [2, 1, 2], [2, 0, 3]], 2]] +
 [g3419(ri(4, 10), ri(8, 30), 20) for _ in range(2)] + [g3419c(ri(5, 12), ri(3, 12), 30) for _ in range(3)] +
 [g3419c(500, 300, 10**6), g3419(300, 600, 10**6)])

# ---------------- 3435 Frequencies of Shortest Supersequences ----------------
def scsfreq(words):
    letters = sorted({c for w in words for c in w}); k = len(letters); pos = {c: i for i, c in enumerate(letters)}
    pred = [0] * k; dbl = 0
    for w in words:
        a, b = pos[w[0]], pos[w[1]]
        if a == b: dbl |= 1 << a
        else: pred[b] |= 1 << a
    full = (1 << k) - 1; free = full & ~dbl
    acyc = bytearray(1 << k); acyc[0] = 1
    best = -1; res = []
    for S in range(1, 1 << k):
        if S & dbl: continue
        T = S
        while T:
            lb = T & -T; v = lb.bit_length() - 1; T ^= lb
            if not (pred[v] & S) and acyc[S ^ lb]: acyc[S] = 1; break
    for S in range(1 << k):
        if S & ~free or not acyc[S]: continue
        c = bin(S).count("1")
        if c > best: best = c; res = []
        if c == best: res.append(S)
    out = []
    for S in res:
        f = [0] * 26
        for i, ch in enumerate(letters): f[ord(ch) - 97] = 1 if S >> i & 1 else 2
        out.append(f)
    return sorted(out)
def scsfreq_b(words):
    letters = sorted({c for w in words for c in w})
    def sub(w, s):
        i = s.find(w[0]); return i >= 0 and s.find(w[1], i + 1) >= 0
    for L in range(len(letters), 2 * len(letters) + 1):
        got = set()
        for t in product(letters, repeat=L):
            s = "".join(t)
            if all(sub(w, s) for w in words):
                f = [0] * 26
                for ch in s: f[ord(ch) - 97] += 1
                got.add(tuple(f))
        if got: return sorted(list(x) for x in got)
def g3435(k, m):
    ls = R.sample("abcdefghijklmnopqrstuvwxyz", k)
    allw = [a + b for a in ls for b in ls]
    return [R.sample(allw, min(m, len(allw)))]
check(scsfreq, scsfreq_b, lambda: g3435(ri(1, 3), ri(1, 6)), 150)
check(scsfreq, scsfreq_b, lambda: g3435(4, ri(3, 8)), 20)
assert scsfreq(["ab", "ba"]) == sorted([[1, 2] + [0] * 24, [2, 1] + [0] * 24])
assert scsfreq(["aa", "ac"]) == [[2, 0, 1] + [0] * 23]
P(3435, "supersequences", [["words", "string[]"]], "number[][]",
"""You are given distinct two-letter lowercase `words`. A *shortest common supersequence* (SCS) is a shortest string that contains every word as a subsequence.

For each SCS, take its frequency array: 26 integers counting `'a'` through `'z'`. Return all distinct frequency arrays that come from some SCS, in any order. (Two SCSs that are permutations of each other give the same array and are reported once.)

Constraints: 1 ≤ words.length ≤ 256, words[i].length = 2, words are distinct, at most 13 distinct letters appear in all of words.""", scsfreq,
 [[["ab", "ba"]], [["aa", "ac"]], [["xy", "yz", "zx"]], [["ab"]], [["qq"]], [["ab", "bc", "ca", "aa"]]] +
 [g3435(ri(3, 6), ri(3, 15)) for _ in range(3)] + [g3435(8, 20), g3435(13, 26), g3435(13, 60), g3435(12, 144)], cmp="sorted")

# ---------------- 3481 Apply Substitutions ----------------
def applysub(replacements, text):
    mp = dict((k, v) for k, v in replacements); memo = {}
    def ex(s):
        out = []; i = 0
        while i < len(s):
            if s[i] == "%":
                k = s[i + 1]
                if k not in memo: memo[k] = ex(mp[k])
                out.append(memo[k]); i += 3
            else: out.append(s[i]); i += 1
        return "".join(out)
    return ex(text)
def applysub_b(replacements, text):
    while "%" in text:
        for k, v in replacements: text = text.replace("%" + k + "%", v)
    return text
def g3481(nk, tl):
    keys = R.sample("ABCDEFGHIJKLMNOPQRSTUVWXYZ", nk); reps = []
    def piece(allowed, L):
        s = ""
        while len(s) < L:
            if allowed and R.random() < .4: s += "%" + R.choice(allowed) + "%"
            else: s += R.choice("abcxyz")
        return s
    for i, k in enumerate(keys): reps.append([k, piece(keys[:i], ri(1, 8))])
    R.shuffle(reps)
    return [reps, piece(keys, tl)]
check(applysub, applysub_b, lambda: g3481(ri(1, 4), ri(1, 10)), 200)
assert applysub([["A", "ab"], ["B", "%A%c"]], "%B%_%A%") == "abc_ab"
P(3481, "applySubstitutions", [["replacements", "string[][]"], ["text", "string"]], "string",
"""Each `replacements[i] = [key, value]` maps a single uppercase letter `key` to a string `value`. A *placeholder* is written `%X%` where `X` is a key. `value`s may themselves contain placeholders.

Replace every placeholder in `text` with its key's value, and keep replacing placeholders inside the inserted values until none remain. The references among keys never form a cycle. Return the final string.

Constraints: 1 ≤ replacements.length ≤ 10, keys are distinct uppercase letters, every value has 1 to 8 characters (counting each placeholder as written), text has 1 to 40 characters, values and text contain only lowercase letters, `_` and placeholders of existing keys.""", applysub,
 [[[["A", "ab"], ["B", "%A%c"]], "%B%_%A%"], [[["A", "bce"], ["B", "ace"], ["C", "abc%B%"]], "%A%_%B%_%C%"], [[["X", "q"]], "plain"],
  [[["A", "x"]], "%A%"], [[["A", "%B%%B%"], ["B", "%C%%C%"], ["C", "%D%%D%"], ["D", "%E%%E%"], ["E", "%F%%F%"], ["F", "zz"]], "%A%%A%"]] +
 [g3481(ri(2, 6), ri(5, 20)) for _ in range(4)] + [g3481(10, 40), g3481(10, 40)])

# ---------------- 3493 Properties Graph ----------------
def propg(properties, k):
    n = len(properties); S = [set(r) for r in properties]; par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i in range(n):
        for j in range(i + 1, n):
            if len(S[i] & S[j]) >= k: par[f(i)] = f(j)
    return sum(1 for i in range(n) if f(i) == i)
def propg_b(properties, k):
    n = len(properties)
    adj = [[i == j or len(set(properties[i]) & set(properties[j])) >= k for j in range(n)] for i in range(n)]
    for m in range(n):
        for i in range(n):
            for j in range(n):
                if adj[i][m] and adj[m][j]: adj[i][j] = True
    return len({tuple(r) for r in adj})
check(propg, propg_b, lambda: (lambda m: [grid(ri(1, 6), m, 1, 6), ri(1, m)])(ri(1, 4)), 300)
P(3493, "numberOfComponents", [["properties", "number[][]"], ["k", "number"]], "number",
"""`properties` is an `n x m` integer array. Let `common(a, b)` be the number of distinct integers that appear both in `properties[a]` and in `properties[b]`.

Build an undirected graph on nodes `0` to `n - 1` with an edge between `i` and `j` (i ≠ j) whenever `common(i, j) ≥ k`. Return the number of connected components.

Constraints: 1 ≤ n ≤ 60, 1 ≤ m ≤ 60, 1 ≤ properties[i][j] ≤ 100, 1 ≤ k ≤ m.""", propg,
 [[[[1, 2], [1, 1], [3, 4], [4, 5], [5, 6], [7, 7]], 1], [[[1, 2, 3], [2, 3, 4], [4, 3, 5]], 2], [[[1, 1], [1, 1]], 2],
  [[[5]], 1], [[[1], [2], [3]], 1], [[[7, 7, 7]] * 4, 1]] +
 [(lambda m: [grid(ri(5, 15), m, 1, 10), ri(1, m)])(ri(2, 6)) for _ in range(3)] +
 [[grid(60, 60, 1, 100), 22], [grid(60, 40, 1, 60), 12], [grid(50, 50, 1, 100), 50]])

dump(__file__)

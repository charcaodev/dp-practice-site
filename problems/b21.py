from pk import *
from fractions import Fraction

def checkf(ref, brute, gen, n=200, tol=1e-9):
    for _ in range(n):
        a = gen()
        x, y = ref(*json.loads(json.dumps(a))), brute(*json.loads(json.dumps(a)))
        assert abs(x - y) < tol, f"mismatch on {a}: ref={x} brute={y}"

def ugraph(n, m, wlo=1, whi=10, connected=True):
    """random simple undirected weighted edges [u, v, w] (0-indexed)"""
    s = set(); out = []
    if connected:
        p = list(range(n)); R.shuffle(p)
        for i in range(1, n):
            u, v = p[i], p[ri(0, i - 1)]
            s.add((min(u, v), max(u, v))); out.append([u, v, ri(wlo, whi)])
    tries = 0
    while len(out) < m and tries < 20 * m + 50:
        tries += 1
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and (min(u, v), max(u, v)) not in s:
            s.add((min(u, v), max(u, v))); out.append([u, v, ri(wlo, whi)])
    R.shuffle(out)
    return out

def dag(n, m, wlo=1, whi=10):
    """random DAG edges [u, v, w] with distinct (u, v)"""
    p = list(range(n)); R.shuffle(p); s = set(); out = []
    tries = 0
    while len(out) < m and tries < 20 * m + 50:
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a == b: continue
        if a > b: a, b = b, a
        u, v = p[a], p[b]
        if (u, v) not in s: s.add((u, v)); out.append([u, v, ri(wlo, whi)])
    return out

# ---------------- 568 Maximum Vacation Days ----------------
def vac(flights, days):
    n, k = len(days), len(days[0])
    NEG = -1
    cur = [NEG] * n; cur[0] = 0
    for w in range(k):
        nxt = [NEG] * n
        for i in range(n):
            if cur[i] < 0: continue
            for j in range(n):
                if i == j or flights[i][j]:
                    v = cur[i] + days[j][w]
                    if v > nxt[j]: nxt[j] = v
        cur = nxt
    return max(cur)
def vac_b(flights, days):
    n, k = len(days), len(days[0]); best = 0
    for seq in product(range(n), repeat=k):
        c = 0; tot = 0; ok = True
        for w, j in enumerate(seq):
            if j != c and not flights[c][j]: ok = False; break
            c = j; tot += days[j][w]
        if ok: best = max(best, tot)
    return best
def gvac(n, k, hi=7):
    f = [[0 if i == j else ri(0, 1) for j in range(n)] for i in range(n)]
    return [f, grid(n, k, 0, hi)]
check(vac, vac_b, lambda: gvac(ri(1, 3), ri(1, 4)))
P(568, "maxVacationDays", [["flights", "number[][]"], ["days", "number[][]"]], "number",
"""There are `n` cities numbered `0` to `n − 1` and you travel for `k` weeks, starting in city `0`. `flights[i][j] = 1` means there is a direct flight from city `i` to city `j` (`flights[i][i]` is always `0`). At the very start of each week, including week 0, you may take at most one flight (or stay where you are). You then spend that whole week in the city you are in and get `days[i][w]` vacation days if that city is `i` and the week is `w`.

Return the most vacation days you can collect over all `k` weeks.

Constraints: 1 ≤ n, k ≤ 30, flights[i][j] ∈ {0, 1}, flights[i][i] = 0, 0 ≤ days[i][w] ≤ 7.""", vac,
 [[[[0, 1, 1], [1, 0, 1], [1, 1, 0]], [[1, 3, 1], [6, 0, 3], [3, 3, 3]]],
  [[[0, 0, 0], [0, 0, 0], [0, 0, 0]], [[1, 1, 1], [7, 7, 7], [7, 7, 7]]],
  [[[0, 1], [0, 0]], [[0, 5, 0], [4, 1, 7]]],
  [[[0]], [[3, 0, 7]]]] + [gvac(ri(1, 8), ri(1, 8)) for _ in range(4)] + [gvac(30, 30), gvac(25, 30)])

# ---------------- 773 Sliding Puzzle ----------------
def slide(board):
    s = "".join(map(str, board[0] + board[1])); goal = "123450"
    nb = [[1, 3], [0, 2, 4], [1, 5], [0, 4], [1, 3, 5], [2, 4]]
    dist = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        if u == goal: return dist[u]
        z = u.index("0")
        for t in nb[z]:
            l = list(u); l[z], l[t] = l[t], l[z]; v = "".join(l)
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
    return -1
assert slide([[1, 2, 3], [4, 0, 5]]) == 1
assert slide([[1, 2, 3], [5, 4, 0]]) == -1
assert slide([[4, 1, 2], [5, 0, 3]]) == 5
assert slide([[1, 2, 3], [4, 5, 0]]) == 0
assert sum(slide([list(p[:3]), list(p[3:])]) >= 0 for p in permutations(range(6))) == 360
def gsl():
    p = list(range(6)); R.shuffle(p); return [[p[:3], p[3:]]]
P(773, "slidingPuzzle", [["board", "number[][]"]], "number",
"""A `2 × 3` board holds the tiles `1` to `5` and one empty square, written as `0`. A move slides a tile that is directly above, below, left or right of the empty square into it (equivalently, swaps `0` with a neighbour).

Return the fewest moves that turn the board into `[[1,2,3],[4,5,0]]`, or `-1` if that is impossible.

Constraints: board is 2 × 3 and contains each of 0, 1, 2, 3, 4, 5 exactly once.""", slide,
 [[[[1, 2, 3], [4, 0, 5]]], [[[1, 2, 3], [5, 4, 0]]], [[[4, 1, 2], [5, 0, 3]]], [[[1, 2, 3], [4, 5, 0]]],
  [[[3, 2, 4], [1, 5, 0]]], [[[0, 5, 4], [3, 2, 1]]]] + [gsl() for _ in range(6)])

# ---------------- 1024 Video Stitching ----------------
def stitch(clips, time):
    reach = [0] * (time + 1)
    for s, e in clips:
        if s <= time: reach[s] = max(reach[s], e)
    cnt = cur = far = 0
    for i in range(time):
        far = max(far, reach[i])
        if i == cur:
            if far <= i: return -1
            cnt += 1; cur = far
        if cur >= time: return cnt
    return cnt if cur >= time else -1
def stitch_b(clips, time):
    best = -1
    for m in range(1, len(clips) + 1):
        for sub in combinations(clips, m):
            c = 0
            for s, e in sorted(sub):
                if s <= c: c = max(c, e)
            if c >= time: return m
    return best
def gst(n, T, top):
    out = []
    for _ in range(n):
        a = ri(0, top); b = ri(a, min(top, a + ri(0, top // 2 + 1))); out.append([a, b])
    return [out, T]
check(stitch, stitch_b, lambda: gst(ri(1, 7), ri(1, 10), 12))
P(1024, "videoStitching", [["clips", "number[][]"], ["time", "number"]], "number",
"""Each `clips[i] = [start, end]` is a recording of the interval from second `start` to second `end`. Clips may be cut into smaller pieces freely, and clips may overlap.

Return the fewest clips needed so that, after cutting, they cover the whole interval `[0, time]`, or `-1` if it cannot be covered.

Constraints: 1 ≤ clips.length ≤ 100, 0 ≤ start ≤ end ≤ 100, 1 ≤ time ≤ 100.""", stitch,
 [[[[0, 2], [4, 6], [8, 10], [1, 9], [1, 5], [5, 9]], 10], [[[0, 1], [1, 2]], 5], [[[0, 4], [2, 8]], 5],
  [[[0, 0]], 1], [[[5, 7], [0, 5]], 6], [[[0, 100]], 100]] + [gst(ri(5, 100), ri(1, 100), 100) for _ in range(3)] + [[[[0, 5]] + [[a, min(100, a + ri(1, 9))] for a in arr(99, 0, 99)], 100] for _ in range(3)])

# ---------------- 1227 Airplane Seat Assignment Probability ----------------
def seat(n):
    return 1.0 if n == 1 else 0.5
def seat_b(n):
    def go(i, free):
        if i == n: return Fraction(1)
        if i > 0 and i in free: return go(i + 1, free - {i})
        if i == n - 1: return Fraction(int(free == {n - 1}))
        return sum(go(i + 1, free - {s}) for s in free) / len(free)
    return float(go(0, frozenset(range(n))))
for n in range(1, 8): assert abs(seat(n) - seat_b(n)) < 1e-12
P(1227, "nthPersonGetsNthSeat", [["n", "number"]], "number",
"""`n` passengers board a plane with exactly `n` seats, one at a time; passenger `i` holds a ticket for seat `i`. The first passenger has lost the ticket and sits in a seat chosen uniformly at random. Every later passenger sits in their own seat if it is free, and otherwise picks a free seat uniformly at random.

Return the probability that the last passenger ends up in their own seat. Answers within 10⁻⁵ are accepted.

Constraints: 1 ≤ n ≤ 10⁵.""", seat,
 [[1], [2], [3], [4], [10], [1000], [99999], [100000]], cmp="float")

# ---------------- 1230 Toss Strange Coins ----------------
def coins(prob, target):
    dp = [1.0] + [0.0] * target
    for p in prob:
        for j in range(target, 0, -1): dp[j] = dp[j] * (1 - p) + dp[j - 1] * p
        dp[0] *= 1 - p
    return round(dp[target], 9)
def coins_b(prob, target):
    t = 0.0
    for bits in product([0, 1], repeat=len(prob)):
        if sum(bits) == target:
            q = 1.0
            for b, p in zip(bits, prob): q *= p if b else 1 - p
            t += q
    return t
def gco(n): return [[round(R.random(), 2) for _ in range(n)], ri(0, n)]
checkf(coins, coins_b, lambda: gco(ri(1, 8)), tol=1e-8)
P(1230, "probabilityOfHeads", [["prob", "number[]"], ["target", "number"]], "number",
"""Coin `i` lands heads with probability `prob[i]`. All coins are tossed once, independently. Return the probability that exactly `target` of them show heads. Answers within 10⁻⁵ are accepted.

Constraints: 1 ≤ prob.length ≤ 1000, 0 ≤ prob[i] ≤ 1, 0 ≤ target ≤ prob.length.""", coins,
 [[[0.4], 1], [[0.5, 0.5, 0.5, 0.5, 0.5], 0], [[0.2, 0.8, 0.5], 2], [[1, 1, 0], 2], [[1, 1, 0], 3], [[0.3], 0]]
 + [gco(ri(1, 50)) for _ in range(3)] + [[[round(R.random(), 3) for _ in range(1000)], 500], [[round(R.random(), 3) for _ in range(800)], 120]], cmp="float")

# ---------------- 1334 City With Smallest Number of Neighbours ----------------
def city(n, edges, thr):
    INF = float("inf"); d = [[INF] * n for _ in range(n)]
    for i in range(n): d[i][i] = 0
    for u, v, w in edges:
        if w < d[u][v]: d[u][v] = d[v][u] = w
    for k in range(n):
        dk = d[k]
        for i in range(n):
            dik = d[i][k]
            if dik == INF: continue
            di = d[i]
            for j in range(n):
                if dik + dk[j] < di[j]: di[j] = dik + dk[j]
    best = None; bc = None
    for i in range(n):
        c = sum(1 for j in range(n) if j != i and d[i][j] <= thr)
        if bc is None or c <= bc: bc = c; best = i
    return best
def city_b(n, edges, thr):
    adj = defaultdict(list)
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    cnts = []
    for s in range(n):
        dist = {s: 0}; h = [(0, s)]
        while h:
            du, u = heapq.heappop(h)
            if du > dist[u]: continue
            for v, w in adj[u]:
                if du + w < dist.get(v, 1e18): dist[v] = du + w; heapq.heappush(h, (du + w, v))
        cnts.append(sum(1 for v, x in dist.items() if v != s and x <= thr))
    m = min(cnts); return max(i for i in range(n) if cnts[i] == m)
def gcity(n, m, wh, th):
    return [n, ugraph(n, m, 1, wh, connected=R.random() < 0.6), ri(1, th)]
check(city, city_b, lambda: gcity(ri(2, 7), ri(0, 12), 10, 20))
P(1334, "findTheCity", [["n", "number"], ["edges", "number[][]"], ["distanceThreshold", "number"]], "number",
"""There are `n` cities numbered `0` to `n − 1`. Each `edges[i] = [from, to, weight]` is a road usable in both directions with length `weight`. A city is a neighbour of city `i` if the shortest road distance between them is at most `distanceThreshold`.

Return the city with the fewest neighbours. If several cities tie, return the one with the largest number.

Constraints: 2 ≤ n ≤ 100, 1 ≤ edges.length ≤ n·(n − 1)/2, 1 ≤ weight, distanceThreshold ≤ 10⁴, there is at most one road between any pair of cities.""", city,
 [[4, [[0, 1, 3], [1, 2, 1], [1, 3, 4], [2, 3, 1]], 4], [5, [[0, 1, 2], [0, 4, 8], [1, 2, 3], [1, 4, 2], [2, 3, 1], [3, 4, 1]], 2],
  [2, [[0, 1, 5]], 4], [3, [[0, 1, 1], [1, 2, 1]], 10]]
 + [[n, ugraph(n, ri(n - 1, 3 * n), 1, 100), ri(1, 300)] for n in (6, 12, 25, 40)] + [[100, ugraph(100, 400, 1, 10000), 8000]])

# ---------------- 1467 Two Boxes Same Distinct Colours ----------------
def boxes(balls):
    half = sum(balls) // 2
    dp = {(0, 0): 1}   # (balls in box 1, distinct1 - distinct2) -> weighted ways
    for b in balls:
        nd = defaultdict(int)
        for (c, df), w in dp.items():
            for t in range(b + 1):
                if c + t > half: break
                nd[(c + t, df + (t > 0) - (t < b))] += w * math.comb(b, t)
        dp = nd
    allc = sum(w for (c, _), w in dp.items() if c == half)
    return round(dp.get((half, 0), 0) / allc, 9)
def boxes_b(balls):
    lab = [c for c, b in enumerate(balls) for _ in range(b)]; h = len(lab) // 2
    g = a = 0
    for p in permutations(lab):
        a += 1
        if len(set(p[:h])) == len(set(p[h:])): g += 1
    return g / a
def gbox(k, hi):
    while True:
        b = arr(k, 1, hi)
        if sum(b) % 2 == 0: return [b]
checkf(boxes, boxes_b, lambda: gbox(ri(1, 3), 3), n=60, tol=1e-8)
P(1467, "getProbability", [["balls", "number[]"]], "number",
"""There are `k` colours and `balls[i]` balls of colour `i`; the total number of balls `2n` is even. The balls are shuffled uniformly at random, then the first `n` go into box 1 and the remaining `n` into box 2. The two boxes are different.

Return the probability that both boxes contain the same number of distinct colours. Answers within 10⁻⁵ are accepted.

Constraints: 1 ≤ balls.length ≤ 8, 1 ≤ balls[i] ≤ 6, sum(balls) is even.""", boxes,
 [[[1, 1]], [[2, 1, 1]], [[1, 2, 1, 2]], [[3, 2, 1]], [[6, 6, 6, 6, 6, 6, 6, 6]], [[2]]] + [gbox(ri(2, 8), 6) for _ in range(5)], cmp="float")

# ---------------- 1548 Most Similar Path ----------------
def simpath(n, roads, names, targetPath):
    adj = [[] for _ in range(n)]
    for a, b in roads: adj[a].append(b); adj[b].append(a)
    dp = [int(names[v] != targetPath[0]) for v in range(n)]
    for t in targetPath[1:]:
        dp = [min(dp[u] for u in adj[v]) + (names[v] != t) if adj[v] else 10**9 for v in range(n)]
    return min(dp)
def simpath_b(n, roads, names, targetPath):
    adj = [set() for _ in range(n)]
    for a, b in roads: adj[a].add(b); adj[b].add(a)
    best = 10**9
    for p in product(range(n), repeat=len(targetPath)):
        if all(p[i + 1] in adj[p[i]] for i in range(len(p) - 1)):
            best = min(best, sum(names[v] != t for v, t in zip(p, targetPath)))
    return best
NM = ["ATL", "PEK", "LAX", "DXB", "HND", "ORD", "CDG", "AMS"]
def gsim(n, m, L, pool=4):
    names = [R.choice(NM[:pool]) for _ in range(n)]
    return [n, [[u, v] for u, v, _ in ugraph(n, m)], names, [R.choice(NM[:pool]) for _ in range(L)]]
check(simpath, simpath_b, lambda: gsim(ri(2, 5), ri(1, 7), ri(1, 4)))
P(1548, "mostSimilar", [["n", "number"], ["roads", "number[][]"], ["names", "string[]"], ["targetPath", "string[]"]], "number",
"""There are `n` cities numbered `0` to `n − 1`; city `i` is called `names[i]` (names may repeat). Each `roads[j] = [a, b]` is a two-way road, and every city can reach every other. A path is a sequence of cities in which each pair of consecutive cities is joined by a road (cities may repeat).

Choose a path with exactly as many cities as `targetPath` has entries. Its distance is the number of positions `i` where the name of the path's `i`-th city differs from `targetPath[i]`. Return the smallest possible distance.

Constraints: 2 ≤ n ≤ 100, n − 1 ≤ roads.length ≤ 300, no duplicate roads, each name is 3 uppercase letters, 1 ≤ targetPath.length ≤ 100.""", simpath,
 [[5, [[0, 2], [0, 3], [1, 2], [1, 3], [1, 4], [2, 4]], ["ATL", "PEK", "LAX", "DXB", "HND"], ["ATL", "DXB", "HND", "LAX"]],
  [4, [[1, 0], [2, 0], [3, 0], [2, 1], [3, 1], [3, 2]], ["ATL", "PEK", "LAX", "DXB"], ["ABC", "DEF", "GHI", "JKL", "MNO"]],
  [3, [[0, 1], [1, 2]], ["AMS", "CDG", "AMS"], ["AMS", "AMS", "CDG"]],
  [2, [[0, 1]], ["ORD", "ORD"], ["ORD"]]]
 + [gsim(ri(3, 12), ri(3, 25), ri(2, 15), 8) for _ in range(4)] + [gsim(100, 300, 100, 8), gsim(60, 120, 100, 3)])

# ---------------- 1575 Count All Possible Routes ----------------
def routes(locations, start, finish, fuel):
    n = len(locations)
    dp = [[0] * n for _ in range(fuel + 1)]   # dp[f][i]: routes from i to finish with f fuel left
    for f in range(fuel + 1):
        row = dp[f]
        for i in range(n):
            s = 1 if i == finish else 0
            li = locations[i]
            for j in range(n):
                if j != i:
                    c = abs(li - locations[j])
                    if c <= f: s += dp[f - c][j]
            row[i] = s % MOD
    return dp[fuel][start]
def routes_b(locations, start, finish, fuel):
    n = len(locations)
    def go(i, f):
        r = 1 if i == finish else 0
        for j in range(n):
            if j != i and abs(locations[i] - locations[j]) <= f: r += go(j, f - abs(locations[i] - locations[j]))
        return r
    return go(start, fuel) % MOD
def grt(n, top, fuel):
    loc = R.sample(range(1, top + 1), n)
    return [loc, ri(0, n - 1), ri(0, n - 1), fuel]
check(routes, routes_b, lambda: grt(ri(2, 4), 8, ri(1, 7)))
P(1575, "countRoutes", [["locations", "number[]"], ["start", "number"], ["finish", "number"], ["fuel", "number"]], "number",
"""City `i` lies at position `locations[i]` on a line (all positions differ). You start in city `start` with `fuel` units of fuel. Moving from city `i` to any other city `j` uses `|locations[i] − locations[j]|` fuel, and fuel may never go negative. You may visit any city, including `start` and `finish`, any number of times.

Return how many different routes start at `start` and end at `finish`, modulo 10⁹ + 7. A route is a sequence of cities, so two routes differ if their sequences differ; the route that makes no move counts when `start = finish`.

Constraints: 2 ≤ locations.length ≤ 100, 1 ≤ locations[i] ≤ 10⁹, 0 ≤ start, finish < locations.length, 1 ≤ fuel ≤ 200.""", routes,
 [[[2, 3, 6, 8, 4], 1, 3, 5], [[4, 3, 1], 1, 0, 6], [[5, 2, 1], 0, 2, 3], [[1, 2], 0, 0, 1], [[1, 1000000000], 0, 1, 200]]
 + [grt(ri(3, 10), 30, ri(5, 60)) for _ in range(3)] + [grt(40, 200, 200), grt(25, 60, 200)])

# ---------------- 1786 Restricted Paths ----------------
def dijk(n, adj, s):
    d = [float("inf")] * (n + 1); d[s] = 0; h = [(0, s)]
    while h:
        du, u = heapq.heappop(h)
        if du > d[u]: continue
        for v, w in adj[u]:
            if du + w < d[v]: d[v] = du + w; heapq.heappush(h, (du + w, v))
    return d
def restr(n, edges):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    d = dijk(n, adj, n)
    ways = [0] * (n + 1); ways[n] = 1
    for u in sorted(range(1, n + 1), key=lambda x: d[x]):
        if u == n: continue
        ways[u] = sum(ways[v] for v, _ in adj[u] if d[v] < d[u]) % MOD
    return ways[1]
def restr_b(n, edges):
    adj = [[] for _ in range(n + 1)]
    for u, v, w in edges: adj[u].append((v, w)); adj[v].append((u, w))
    d = dijk(n, adj, n)
    def go(u):
        if u == n: return 1
        return sum(go(v) for v, _ in adj[u] if d[v] < d[u])
    return go(1) % MOD
def grs(n, m, wh=10):
    return [n, [[u + 1, v + 1, w] for u, v, w in ugraph(n, m, 1, wh)]]
check(restr, restr_b, lambda: grs(ri(1, 7), ri(0, 14), 5))
P(1786, "countRestrictedPaths", [["n", "number"], ["edges", "number[][]"]], "number",
"""A connected undirected graph has nodes `1` to `n`; each `edges[i] = [u, v, w]` joins `u` and `v` with weight `w`. Let `dist(x)` be the shortest-path distance from node `x` to node `n`.

A restricted path goes from node `1` to node `n` along edges such that `dist` strictly decreases at every step. Return the number of restricted paths, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 500, n − 1 ≤ edges.length ≤ 1000, 1 ≤ w ≤ 10⁵, no self-loops and at most one edge between any pair of nodes.""", restr,
 [[5, [[1, 2, 3], [1, 3, 3], [2, 3, 1], [1, 4, 2], [5, 2, 2], [3, 5, 1], [5, 4, 10]]],
  [7, [[1, 3, 1], [4, 1, 2], [7, 3, 4], [2, 5, 3], [5, 6, 1], [6, 7, 2], [7, 5, 3], [2, 6, 4]]],
  [3, [[1, 2, 1], [2, 3, 1], [1, 3, 2]]], [1, []], [2, [[1, 2, 7]]]]
 + [grs(ri(4, 30), ri(10, 80), 6) for _ in range(3)] + [grs(400, 800, 1), grs(300, 700, 100000), grs(300, 600, 2)])
_g = [[r * 12 + c + 1, r * 12 + c + 2, 1] for r in range(12) for c in range(11)] + [[r * 12 + c + 1, r * 12 + c + 13, 1] for r in range(11) for c in range(12)]
OUT[1786]["tests"].append([[144, _g], restr(144, _g)])
assert OUT[1786]["tests"][-1][1] == math.comb(22, 11)

# ---------------- 1857 Largest Color Value ----------------
def color(colors, edges):
    n = len(colors); adj = [[] for _ in range(n)]; indeg = [0] * n
    for u, v in edges: adj[u].append(v); indeg[v] += 1
    cnt = [[0] * 26 for _ in range(n)]
    q = deque(i for i in range(n) if indeg[i] == 0); seen = 0; best = 0
    while q:
        u = q.popleft(); seen += 1
        cu = cnt[u]; cu[ord(colors[u]) - 97] += 1
        best = max(best, max(cu))
        for v in adj[u]:
            cv = cnt[v]
            for c in range(26):
                if cu[c] > cv[c]: cv[c] = cu[c]
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return best if seen == n else -1
def color_b(colors, edges):
    n = len(colors); adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v)
    st = [0] * n
    def cyc(u):
        st[u] = 1
        for v in adj[u]:
            if st[v] == 1 or (st[v] == 0 and cyc(v)): return True
        st[u] = 2; return False
    if any(st[i] == 0 and cyc(i) for i in range(n)): return -1
    best = 0
    def go(u, c):
        nonlocal best
        c = c + colors[u]; best = max(best, max(Counter(c).values()))
        for v in adj[u]: go(v, c)
    for i in range(n): go(i, "")
    return best
def gcol(n, m, cyc=False, abc="abc"):
    e = [[u, v] for u, v, _ in dag(n, m)]
    if cyc and n >= 1:
        u, v = ri(0, n - 1), ri(0, n - 1); e.append([u, v])
    R.shuffle(e); return [word(n, abc), e]
check(color, color_b, lambda: gcol(ri(1, 6), ri(0, 8), R.random() < 0.3))
P(1857, "largestPathValue", [["colors", "string"], ["edges", "number[][]"]], "number",
"""A directed graph has `n` nodes numbered `0` to `n − 1`; node `i` has colour `colors[i]` (a lowercase letter) and each `edges[j] = [a, b]` is an edge from `a` to `b`. The colour value of a path is the count of the most frequent colour among the nodes on it.

Return the largest colour value over all paths in the graph, or `-1` if the graph contains a cycle.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ edges.length ≤ 1500, colors is lowercase letters, edges may include self-loops.""", color,
 [["abaca", [[0, 1], [0, 2], [2, 3], [3, 4]]], ["a", [[0, 0]]], ["abcab", [[0, 1], [1, 2], [2, 3], [3, 4]]],
  ["z", []], ["ab", [[0, 1], [1, 0]]]] + [gcol(ri(5, 40), ri(4, 80), False) for _ in range(3)]
 + [gcol(30, 50, True)] + [gcol(800, 1200, False, "abcde"), gcol(500, 1000, False, "xyz")])

# ---------------- 1928 Minimum Cost in Time ----------------
def mintime(maxTime, edges, fees):
    n = len(fees); INF = float("inf")
    dp = [[INF] * n for _ in range(maxTime + 1)]; dp[0][0] = fees[0]
    for t in range(1, maxTime + 1):
        row = dp[t]
        for x, y, w in edges:
            if w <= t:
                a = dp[t - w][x] + fees[y]
                if a < row[y]: row[y] = a
                b = dp[t - w][y] + fees[x]
                if b < row[x]: row[x] = b
    r = min(dp[t][n - 1] for t in range(maxTime + 1))
    return -1 if r == INF else r
def mintime_b(maxTime, edges, fees):
    n = len(fees); best = [INF := float("inf")]
    adj = [[] for _ in range(n)]
    for x, y, w in edges: adj[x].append((y, w)); adj[y].append((x, w))
    def go(u, t, c, vis):
        if u == n - 1: best[0] = min(best[0], c)
        for v, w in adj[u]:
            if t + w <= maxTime and v not in vis: go(v, t + w, c + fees[v], vis | {v})
    go(0, 0, fees[0], {0})
    return -1 if best[0] == INF else best[0]
def gmt(n, m, wh, T, multi=True):
    e = ugraph(n, m, 1, wh, connected=R.random() < 0.8)
    if multi and e:
        for _ in range(ri(0, 2)):
            u, v, _ = R.choice(e); e.append([u, v, ri(1, wh)])
    return [T, e, arr(n, 1, 20)]
check(mintime, mintime_b, lambda: gmt(ri(2, 6), ri(1, 9), 6, ri(1, 15)))
P(1928, "minCost", [["maxTime", "number"], ["edges", "number[][]"], ["passingFees", "number[]"]], "number",
"""There are `n` cities numbered `0` to `n − 1`, where `n = passingFees.length`. Each `edges[i] = [x, y, time]` is a two-way road taking `time` minutes; two cities may be joined by several roads. Every time you are in city `j` (including the start and the end) you pay `passingFees[j]`.

Starting at city `0`, you must reach city `n − 1` within at most `maxTime` minutes in total. Return the smallest total fee for such a trip, or `-1` if it cannot be done.

Constraints: 2 ≤ n ≤ 200, n − 1 ≤ edges.length ≤ 400, 1 ≤ time ≤ 50, 1 ≤ maxTime ≤ 200, 1 ≤ passingFees[j] ≤ 1000, no road joins a city to itself.""", mintime,
 [[30, [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]], [5, 1, 2, 20, 20, 3]],
  [29, [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]], [5, 1, 2, 20, 20, 3]],
  [25, [[0, 1, 10], [1, 2, 10], [2, 5, 10], [0, 3, 1], [3, 4, 10], [4, 5, 15]], [5, 1, 2, 20, 20, 3]],
  [5, [[0, 1, 5], [0, 1, 3]], [4, 9]], [2, [[0, 1, 3]], [1, 1]]]
 + [[ri(5, 60), ugraph(n, ri(n - 1, 2 * n), 1, 20), arr(n, 1, 1000)] for n in (6, 15, 30)]
 + [[200, ugraph(200, 400, 1, 50), arr(200, 1, 1000)], [150, ugraph(120, 300, 1, 10), arr(120, 1, 1000)]])

# ---------------- 1976 Number of Ways to Arrive ----------------
def ways(n, roads):
    adj = [[] for _ in range(n)]
    for u, v, w in roads: adj[u].append((v, w)); adj[v].append((u, w))
    d = [float("inf")] * n; c = [0] * n; d[0] = 0; c[0] = 1; h = [(0, 0)]
    while h:
        du, u = heapq.heappop(h)
        if du > d[u]: continue
        for v, w in adj[u]:
            if du + w < d[v]: d[v] = du + w; c[v] = c[u]; heapq.heappush(h, (d[v], v))
            elif du + w == d[v]: c[v] = (c[v] + c[u]) % MOD
    return c[n - 1]
def ways_b(n, roads):
    adj = [[] for _ in range(n)]
    for u, v, w in roads: adj[u].append((v, w)); adj[v].append((u, w))
    ls = []
    def go(u, t, vis):
        if u == n - 1: ls.append(t); return
        for v, w in adj[u]:
            if v not in vis: go(v, t + w, vis | {v})
    go(0, 0, {0}); m = min(ls)
    return ls.count(m) % MOD
check(ways, ways_b, lambda: (lambda n: [n, ugraph(n, ri(n - 1, 10), 1, 3)])(ri(1, 6)))
P(1976, "countPaths", [["n", "number"], ["roads", "number[][]"]], "number",
"""A city has `n` intersections numbered `0` to `n − 1`. Each `roads[i] = [u, v, time]` is a two-way road taking `time` minutes; every intersection can reach every other and there is at most one road between any pair.

Return how many different routes go from intersection `0` to intersection `n − 1` in the shortest possible total time, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 200, n − 1 ≤ roads.length ≤ n·(n − 1)/2, 1 ≤ time ≤ 10⁹.""", ways,
 [[7, [[0, 6, 7], [0, 1, 2], [1, 2, 3], [1, 3, 3], [6, 3, 3], [3, 5, 1], [6, 5, 1], [2, 5, 1], [0, 4, 5], [4, 6, 2]]],
  [2, [[1, 0, 10]]], [4, [[0, 1, 1], [0, 2, 1], [1, 3, 1], [2, 3, 1]]], [1, []]]
 + [[n, ugraph(n, ri(n - 1, 3 * n), 1, 3)] for n in (8, 20, 50)]
 + [[200, ugraph(200, 2000, 1, 2)], [200, ugraph(200, 600, 1, 1000000000)]])
# a grid-like graph with very many shortest paths
_g = []; _W = 14
for _r in range(_W):
    for _c in range(_W):
        u = _r * _W + _c
        if _c + 1 < _W: _g.append([u, u + 1, 1])
        if _r + 1 < _W: _g.append([u, u + _W, 1])
OUT[1976]["tests"].append([[_W * _W, _g], ways(_W * _W, _g)])
assert OUT[1976]["tests"][-1][1] == math.comb(26, 13) % MOD

# ---------------- 2050 Parallel Courses III ----------------
def courses(n, relations, time):
    adj = [[] for _ in range(n + 1)]; indeg = [0] * (n + 1)
    for a, b in relations: adj[a].append(b); indeg[b] += 1
    fin = [0] * (n + 1); start = [0] * (n + 1)
    q = deque(i for i in range(1, n + 1) if indeg[i] == 0)
    while q:
        u = q.popleft(); fin[u] = start[u] + time[u - 1]
        for v in adj[u]:
            start[v] = max(start[v], fin[u]); indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return max(fin)
def courses_b(n, relations, time):
    fin = [0] * (n + 1)
    for _ in range(n + 1):
        for i in range(1, n + 1):
            fin[i] = max([fin[a] for a, b in relations if b == i] + [0]) + time[i - 1]
    return max(fin)
def gcr(n, m, th):
    return [n, [[u + 1, v + 1] for u, v, _ in dag(n, m)], arr(n, 1, th)]
check(courses, courses_b, lambda: gcr(ri(1, 6), ri(0, 10), 9))
P(2050, "minimumTime", [["n", "number"], ["relations", "number[][]"], ["time", "number[]"]], "number",
"""There are `n` courses numbered `1` to `n`; course `i` takes `time[i − 1]` months. Each `relations[j] = [prev, next]` says course `prev` must be finished before course `next` can begin. Any number of courses may be taken at the same time, and a course can start as soon as all its prerequisites are done. The prerequisites contain no cycle.

Return the fewest months needed to finish every course.

Constraints: 1 ≤ n ≤ 1200, 0 ≤ relations.length ≤ 1500, 1 ≤ time[i] ≤ 10⁴, all relations are distinct.""", courses,
 [[3, [[1, 3], [2, 3]], [3, 2, 5]], [5, [[1, 5], [2, 5], [3, 5], [3, 4], [4, 5]], [1, 2, 3, 4, 5]], [1, [], [7]],
  [4, [], [3, 9, 1, 2]], [4, [[1, 2], [2, 3], [3, 4]], [10000, 10000, 10000, 10000]]]
 + [gcr(ri(5, 40), ri(3, 80), 100) for _ in range(3)] + [gcr(1200, 1500, 10000), gcr(800, 800, 10)])

# ---------------- 2127 Maximum Employees at a Meeting ----------------
def invite(fav):
    n = len(fav); indeg = [0] * n
    for f in fav: indeg[f] += 1
    depth = [1] * n; q = deque(i for i in range(n) if indeg[i] == 0); gone = [False] * n
    while q:
        u = q.popleft(); gone[u] = True; v = fav[u]
        depth[v] = max(depth[v], depth[u] + 1); indeg[v] -= 1
        if indeg[v] == 0: q.append(v)
    big = 0; pairs = 0
    for i in range(n):
        if gone[i]: continue
        L = 0; j = i
        while not gone[j]: gone[j] = True; j = fav[j]; L += 1
        if L == 2: pairs += depth[i] + depth[fav[i]]
        else: big = max(big, L)
    return max(big, pairs)
def invite_b(fav):
    n = len(fav); best = 0
    for m in range(2, n + 1):
        for sub in combinations(range(n), m):
            for p in permutations(sub[1:]):
                c = (sub[0],) + p
                if all(fav[c[i]] in (c[i - 1], c[(i + 1) % m]) for i in range(m)): best = m; break
            if best == m: break
    return best
def ginv(n):
    return [[R.choice([j for j in range(n) if j != i]) for i in range(n)]]
check(invite, invite_b, lambda: ginv(ri(2, 6)), n=150)
P(2127, "maximumInvitations", [["favorite", "number[]"]], "number",
"""A company has `n` employees numbered `0` to `n − 1`, and employee `i`'s favourite colleague is `favorite[i]` (never themselves). Some employees are invited to sit around one large round table. An employee only attends if they sit directly next to their favourite colleague.

Return the largest number of employees that can be invited.

Constraints: 2 ≤ n ≤ 10⁵, 0 ≤ favorite[i] < n, favorite[i] ≠ i.""", invite,
 [[[2, 2, 1, 2]], [[1, 2, 0]], [[3, 0, 1, 4, 1]], [[1, 0]], [[1, 0, 3, 2, 3, 2]]] + [ginv(ri(3, 12)) for _ in range(3)]
 + [ginv(3000), [[(i + 1) % 2000 for i in range(2000)]], [[i ^ 1 if i < 4 else (i - 2 if i % 2 == 0 else i - 2) for i in range(1000)]]])

# ---------------- 2836 Ball Passing Game ----------------
def ballpass(receiver, k):
    n = len(receiver); nxt = receiver[:]; sm = receiver[:]
    pos = list(range(n)); tot = list(range(n))
    while k:
        if k & 1:
            tot = [tot[i] + sm[pos[i]] for i in range(n)]; pos = [nxt[pos[i]] for i in range(n)]
        k >>= 1
        if k:
            sm = [sm[i] + sm[nxt[i]] for i in range(n)]; nxt = [nxt[nxt[i]] for i in range(n)]
    return max(tot)
def ballpass_b(receiver, k):
    best = 0
    for x in range(len(receiver)):
        s = x; c = x
        for _ in range(k): c = receiver[c]; s += c
        best = max(best, s)
    return best
check(ballpass, ballpass_b, lambda: (lambda n: [arr(n, 0, n - 1), ri(1, 20)])(ri(1, 6)))
P(2836, "getMaxFunctionValue", [["receiver", "number[]"], ["k", "number"]], "number",
"""`n` players are numbered `0` to `n − 1`, and whoever holds the ball always passes it to `receiver[i]` (possibly themselves). You choose a starting player `x`, who holds the ball first, and the ball is then passed exactly `k` times. The score is the sum of the ids of every holder: `x` plus the ids of the `k` receivers (repeats count each time).

Return the largest possible score.

Constraints: 1 ≤ receiver.length ≤ 2000, 0 ≤ receiver[i] < receiver.length, 1 ≤ k ≤ 10¹⁰.""", ballpass,
 [[[2, 0, 1], 4], [[1, 1, 1, 2, 3], 3], [[0], 10000000000], [[1, 0], 1], [[3, 3, 3, 3], 5]]
 + [(lambda n: [arr(n, 0, n - 1), ri(1, 50)])(ri(2, 15)) for _ in range(3)]
 + [[arr(2000, 0, 1999), 10000000000], [arr(1500, 0, 1499), ri(10**6, 10**9)], [[(i + 1) % 2000 for i in range(2000)], 9999999999]])

# ---------------- 2876 Count Visited Nodes ----------------
def visited(edges):
    n = len(edges); ans = [0] * n; state = [0] * n
    for s in range(n):
        if state[s]: continue
        path = []; idx = {}; u = s
        while state[u] == 0 and u not in idx:
            idx[u] = len(path); path.append(u); u = edges[u]
        if u in idx:
            L = len(path) - idx[u]
            for v in path[idx[u]:]: ans[v] = L; state[v] = 1
            path = path[:idx[u]]
            base = L
        else:
            base = ans[u]
        for v in reversed(path):
            base += 1; ans[v] = base; state[v] = 1
    return ans
def visited_b(edges):
    out = []
    for s in range(len(edges)):
        seen = set(); u = s
        while u not in seen: seen.add(u); u = edges[u]
        out.append(len(seen))
    return out
def gvis(n): return [[R.choice([j for j in range(n) if j != i]) if n < 50 else (lambda j: j if j != i else (i + 1) % n)(ri(0, n - 1)) for i in range(n)]]
check(visited, visited_b, lambda: gvis(ri(2, 8)))
P(2876, "countVisitedNodes", [["edges", "number[]"]], "number[]",
"""A directed graph has `n` nodes numbered `0` to `n − 1`, and node `i` has exactly one outgoing edge, to `edges[i]` (never to itself). Starting at a node, you keep following edges until you reach a node you have already visited.

Return an array whose `i`-th entry is the number of distinct nodes visited when starting from node `i`.

Constraints: 2 ≤ n ≤ 1500, 0 ≤ edges[i] < n, edges[i] ≠ i.""", visited,
 [[[1, 2, 0, 0]], [[1, 2, 3, 4, 0]], [[1, 0]], [[1, 0, 1, 2, 3]]] + [gvis(ri(3, 20)) for _ in range(3)]
 + [gvis(1500), [[i + 1 for i in range(1499)] + [1498]]])

# ---------------- 2977 Minimum Cost to Convert String II ----------------
def conv(source, target, original, changed, cost):
    INF = float("inf"); ids = {}; bylen = defaultdict(list)
    for s in original + changed:
        if s not in ids: ids[s] = len(ids); bylen[len(s)].append(s)
    m = len(ids); d = {}
    for L, strs in bylen.items():
        loc = {s: i for i, s in enumerate(strs)}; k = len(strs)
        g = [[INF] * k for _ in range(k)]
        for i in range(k): g[i][i] = 0
        for a, b, c in zip(original, changed, cost):
            if len(a) == L and c < g[loc[a]][loc[b]]: g[loc[a]][loc[b]] = c
        for t in range(k):
            gt = g[t]
            for i in range(k):
                git = g[i][t]
                if git == INF: continue
                gi = g[i]
                for j in range(k):
                    if git + gt[j] < gi[j]: gi[j] = git + gt[j]
        d[L] = (loc, g)
    n = len(source); dp = [INF] * (n + 1); dp[0] = 0
    for i in range(n):
        if dp[i] == INF: continue
        if source[i] == target[i] and dp[i] < dp[i + 1]: dp[i + 1] = dp[i]
        for L, (loc, g) in d.items():
            if i + L > n: continue
            a = loc.get(source[i:i + L]); b = loc.get(target[i:i + L])
            if a is not None and b is not None and g[a][b] < INF:
                if dp[i] + g[a][b] < dp[i + L]: dp[i + L] = dp[i] + g[a][b]
    return -1 if dp[n] == INF else dp[n]
def conv_b(source, target, original, changed, cost):
    def chain(a, b):   # Bellman-Ford over strings reachable by whole-string rules
        if a == b: return 0
        dist = {a: 0}
        for _ in range(len(original) + 1):
            for x, y, c in zip(original, changed, cost):
                if x in dist and dist[x] + c < dist.get(y, 1e18): dist[y] = dist[x] + c
        return dist.get(b, None)
    n = len(source)
    @lru_cache(None)
    def f(i):
        if i == n: return 0
        best = None
        for j in range(i + 1, n + 1):
            c = chain(source[i:j], target[i:j])
            if c is None: continue
            if c == 0 and j - i > 1: continue   # equal multi-char block = several free single-char blocks
            r = f(j)
            if r is not None and (best is None or c + r < best): best = c + r
        return best
    r = f(0); return -1 if r is None else r
def gconv(n, k, abc="ab", maxL=3):
    src = word(n, abc); tgt = word(n, abc)
    o, c, w = [], [], []
    for _ in range(k):
        L = ri(1, min(maxL, n))
        if R.random() < 0.5:
            i = ri(0, n - L); a = src[i:i + L] if R.random() < 0.5 else word(L, abc)
            b = tgt[i:i + L] if R.random() < 0.7 else word(L, abc)
        else:
            a, b = word(L, abc), word(L, abc)
        if a != b: o.append(a); c.append(b); w.append(ri(1, 20))
    if not o: o, c, w = ["a"], ["b"], [1]
    return [src, tgt, o, c, w]
def mkconv(n):
    """solvable case: pieces of length 1-4, each converted by a rule chain or left equal"""
    src = tgt = ""; o, c, w = [], [], []
    while len(src) < n:
        L = ri(1, 4); a = word(L, "abc"); b = word(L, "abc")
        src += a; tgt += b
        if a != b and (a, b) not in zip(o, c):
            if R.random() < 0.5: o.append(a); c.append(b); w.append(ri(1, 50))
            else:
                m = word(L, "xyz"); o += [a, m]; c += [m, b]; w += [ri(1, 20), ri(1, 20)]
    return [src, tgt, o[:100], c[:100], w[:100]]
check(conv, conv_b, lambda: gconv(ri(1, 5), ri(1, 6)), n=300)
P(2977, "minimumCost", [["source", "string"], ["target", "string"], ["original", "string[]"], ["changed", "string[]"], ["cost", "number[]"]], "number",
"""You are given two strings `source` and `target` of equal length `n`, and rules `original[i] → changed[i]` with price `cost[i]` (the two strings of a rule have equal length). One operation picks a substring of `source` that currently equals some `original[i]` and replaces it with `changed[i]`, paying `cost[i]`.

The substrings you operate on must be compatible: for any two operations, their index ranges are either completely disjoint or exactly the same range. Return the minimum total price to turn `source` into `target`, or `-1` if impossible.

Constraints: 1 ≤ n ≤ 300, 1 ≤ original.length = changed.length = cost.length ≤ 100, 1 ≤ original[i].length = changed[i].length ≤ n, original[i] ≠ changed[i], 1 ≤ cost[i] ≤ 10⁶, all strings are lowercase letters.""", conv,
 [["abcd", "acbe", ["a", "b", "c", "c", "e", "d"], ["b", "c", "b", "e", "b", "e"], [2, 5, 5, 1, 2, 20]],
  ["abcdefgh", "acdeeghh", ["bcd", "fgh", "thh"], ["cde", "thh", "ghh"], [1, 3, 5]],
  ["abcdefgh", "addddddd", ["bcd", "defgh"], ["ddd", "ddddd"], [100, 1578]],
  ["a", "a", ["a"], ["b"], [3]], ["ab", "ba", ["ab", "ba"], ["ba", "ab"], [4, 1]], ["ab", "ba", ["a", "b"], ["b", "a"], [1, 1]]]
 + [gconv(ri(4, 20), ri(3, 15), "abc", 4) for _ in range(3)]
 + [gconv(300, 100, "ab", 6), gconv(250, 100, "abc", 12), mkconv(300)])

# ---------------- 2998 Make X and Y Equal ----------------
def xy(x, y):
    @lru_cache(None)
    def f(v):
        if v <= y: return y - v
        r = v - y
        for d in (5, 11):
            m = v % d
            r = min(r, m + 1 + f(v // d), d - m + 1 + f(v // d + 1))
        return r
    return f(x)
def xy_b(x, y):
    lim = 2 * max(x, y) + 20; dist = {x: 0}; q = deque([x])
    while q:
        u = q.popleft()
        if u == y: return dist[u]
        nb = [u - 1, u + 1] + ([u // 11] if u % 11 == 0 else []) + ([u // 5] if u % 5 == 0 else [])
        for v in nb:
            if 1 <= v <= lim and v not in dist: dist[v] = dist[u] + 1; q.append(v)
check(xy, xy_b, lambda: [ri(1, 400), ri(1, 400)], n=150)
P(2998, "minimumOperationsToMakeEqual", [["x", "number"], ["y", "number"]], "number",
"""You are given two positive integers `x` and `y`. In one operation you may change `x` in one of four ways: divide it by 11 (only if it is a multiple of 11), divide it by 5 (only if it is a multiple of 5), subtract 1, or add 1.

Return the fewest operations that make `x` equal to `y`.

Constraints: 1 ≤ x, y ≤ 10⁴.""", xy,
 [[26, 1], [54, 2], [25, 30], [1, 1], [10000, 1], [1, 10000], [9999, 37], [5000, 4999], [7321, 12]])

# ---------------- 3332 Maximum Points Tourist ----------------
def tourist(n, k, stay, travel):
    cur = [0] * n
    for d in range(k):
        s = stay[d]
        cur = [max(cur[j] + s[j], max(cur[i] + travel[i][j] for i in range(n) if i != j) if n > 1 else -1) for j in range(n)]
    return max(cur)
def tourist_b(n, k, stay, travel):
    best = 0
    for start in range(n):
        for seq in product(range(n), repeat=k):
            c = start; t = 0
            for d, j in enumerate(seq):
                t += stay[d][c] if j == c else travel[c][j]; c = j
            best = max(best, t)
    return best
def gtour(n, k, hi=20):
    tr = [[0 if i == j else ri(1, hi) for j in range(n)] for i in range(n)]
    return [n, k, grid(k, n, 1, hi), tr]
check(tourist, tourist_b, lambda: gtour(ri(1, 3), ri(1, 4)))
P(3332, "maxScore", [["n", "number"], ["k", "number"], ["stayScore", "number[][]"], ["travelScore", "number[][]"]], "number",
"""A tourist visits a country with `n` cities numbered `0` to `n − 1` for exactly `k` days (days `0` to `k − 1`) and may begin in any city. On day `i`, while in city `curr`, the tourist either stays and earns `stayScore[i][curr]` points, or moves to another city `dest` and earns `travelScore[curr][dest]` points.

Return the most points the tourist can earn.

Constraints: 1 ≤ n ≤ 40, 1 ≤ k ≤ 40, stayScore is k × n, travelScore is n × n, travelScore[i][i] = 0, 1 ≤ other scores ≤ 100.""", tourist,
 [[2, 1, [[2, 3]], [[0, 2], [1, 0]]], [3, 2, [[3, 4, 2], [2, 1, 2]], [[0, 2, 1], [2, 0, 4], [3, 2, 0]]], [1, 3, [[5], [1], [7]], [[0]]],
  [2, 3, [[1, 1], [1, 1], [1, 1]], [[0, 9], [9, 0]]]] + [gtour(ri(2, 10), ri(1, 10), 100) for _ in range(3)] + [gtour(40, 40, 100), gtour(30, 40, 100)])

# ---------------- 3534 Path Existence Queries II ----------------
def pathq(n, nums, maxDiff, queries):
    order = sorted(range(n), key=lambda i: nums[i]); pos = [0] * n
    for p, i in enumerate(order): pos[i] = p
    vals = [nums[i] for i in order]
    far = [bisect.bisect_right(vals, vals[p] + maxDiff) - 1 for p in range(n)]
    up = [far]
    for _ in range(18): prev = up[-1]; up.append([prev[prev[p]] for p in range(n)])
    out = []
    for u, v in queries:
        a, b = sorted((pos[u], pos[v]))
        if a == b: out.append(0); continue
        if up[-1][a] < b: out.append(-1); continue
        ans = 0
        for j in range(len(up) - 1, -1, -1):
            if up[j][a] < b: a = up[j][a]; ans += 1 << j
        out.append(ans + 1)
    return out
def pathq_b(n, nums, maxDiff, queries):
    out = []
    for u, v in queries:
        dist = {u: 0}; q = deque([u])
        while q:
            x = q.popleft()
            for y in range(n):
                if y not in dist and abs(nums[x] - nums[y]) <= maxDiff: dist[y] = dist[x] + 1; q.append(y)
        out.append(dist.get(v, -1))
    return out
def gpq(n, top, md, qn):
    return [n, arr(n, 0, top), md, [[ri(0, n - 1), ri(0, n - 1)] for _ in range(qn)]]
check(pathq, pathq_b, lambda: gpq(ri(1, 8), 20, ri(0, 6), 6))
P(3534, "pathExistenceQueries", [["n", "number"], ["nums", "number[]"], ["maxDiff", "number"], ["queries", "number[][]"]], "number[]",
"""A graph has `n` nodes numbered `0` to `n − 1`, where node `i` carries the value `nums[i]`. There is an undirected edge between nodes `i` and `j` exactly when `|nums[i] − nums[j]| ≤ maxDiff`.

For each query `[u, v]`, find the fewest edges on a path from `u` to `v` (`0` when `u = v`), or `-1` if no path exists. Return the answers in query order.

Constraints: 1 ≤ n ≤ 800, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ maxDiff ≤ 10⁹, 1 ≤ queries.length ≤ 800, 0 ≤ u, v < n.""", pathq,
 [[5, [1, 8, 3, 4, 2], 3, [[0, 3], [2, 4]]], [5, [5, 3, 1, 9, 10], 2, [[0, 1], [0, 2], [2, 3], [4, 3]]], [3, [3, 6, 1], 1, [[0, 0], [0, 1], [1, 2]]],
  [1, [7], 0, [[0, 0]]], [4, [2, 2, 2, 2], 0, [[0, 3], [1, 2]]]] + [gpq(ri(5, 30), 100, ri(0, 15), 10) for _ in range(3)]
 + [gpq(800, 10**9, 5 * 10**6, 800), gpq(800, 100000, 1000, 600)])

# ---------------- 3543 Maximum Weighted K-Edge Path ----------------
def kedge(n, edges, k, t):
    mask = (1 << t) - 1
    cur = [1] * n
    for _ in range(k):
        nxt = [0] * n
        for u, v, w in edges:
            if cur[u]: nxt[v] |= (cur[u] << w) & mask
        cur = nxt
    allb = 0
    for b in cur: allb |= b
    return allb.bit_length() - 1 if allb else -1
def kedge_b(n, edges, k, t):
    adj = [[] for _ in range(n)]
    for u, v, w in edges: adj[u].append((v, w))
    best = -1
    def go(u, e, s):
        nonlocal best
        if e == k:
            if s < t: best = max(best, s)
            return
        for v, w in adj[u]: go(v, e + 1, s + w)
    for i in range(n): go(i, 0, 0)
    return best
def gke(n, m, k, t, wh=10):
    return [n, dag(n, m, 0, wh), k, t]
check(kedge, kedge_b, lambda: gke(ri(1, 6), ri(0, 10), ri(1, 4), ri(1, 30)))
P(3543, "maxWeight", [["n", "number"], ["edges", "number[][]"], ["k", "number"], ["t", "number"]], "number",
"""A directed acyclic graph has `n` nodes numbered `0` to `n − 1`; each `edges[i] = [u, v, w]` is an edge from `u` to `v` with weight `w`. Consider every path that uses exactly `k` edges and whose total weight is strictly less than `t`.

Return the largest total weight among those paths, or `-1` if there is none.

Constraints: 1 ≤ n ≤ 300, 0 ≤ edges.length ≤ 300, 0 ≤ w ≤ 10, 1 ≤ k ≤ 300, 1 ≤ t ≤ 600, no duplicate edges.""", kedge,
 [[3, [[0, 1, 1], [1, 2, 2]], 2, 4], [3, [[0, 1, 2], [0, 2, 3]], 1, 3], [3, [[0, 1, 6], [1, 2, 8]], 1, 6], [2, [], 1, 5],
  [4, [[0, 1, 0], [1, 2, 0], [2, 3, 0]], 3, 1]] + [gke(ri(4, 20), ri(3, 40), ri(1, 5), ri(1, 50)) for _ in range(3)]
 + [[300, [[i, i + 1, ri(0, 3)] for i in range(299)], 299, 600], gke(300, 300, 3, 600), gke(150, 300, 6, 40)])

# ---------------- 3620 Network Recovery Pathways ----------------
def recover(edges, online, k):
    n = len(online)
    es = [(u, v, c) for u, v, c in edges if online[u] and online[v]]
    adj = [[] for _ in range(n)]; indeg = [0] * n
    for u, v, c in es: adj[u].append((v, c)); indeg[v] += 1
    q = deque(i for i in range(n) if indeg[i] == 0); topo = []
    while q:
        u = q.popleft(); topo.append(u)
        for v, _ in adj[u]:
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    def ok(x):
        INF = float("inf"); d = [INF] * n; d[0] = 0
        for u in topo:
            if d[u] == INF: continue
            for v, c in adj[u]:
                if c >= x and d[u] + c < d[v]: d[v] = d[u] + c
        return d[n - 1] <= k
    cands = sorted(set(c for _, _, c in es))
    if not cands or not ok(cands[0]): return -1
    lo, hi = 0, len(cands) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(cands[mid]): lo = mid
        else: hi = mid - 1
    return cands[lo]
def recover_b(edges, online, k):
    n = len(online); adj = [[] for _ in range(n)]
    for u, v, c in edges: adj[u].append((v, c))
    best = -1
    def go(u, s, mn):
        nonlocal best
        if u == n - 1:
            if s <= k: best = max(best, mn)
            return
        for v, c in adj[u]:
            if online[v]: go(v, s + c, min(mn, c))
    go(0, 0, float("inf"))
    return best
def grec(n, m, ch, k):
    on = [True] + [R.random() < 0.8 for _ in range(n - 2)] + [True]
    p = list(range(1, n - 1)); R.shuffle(p); p = [0] + p + [n - 1]
    s = set(); e = []
    tries = 0
    while len(e) < m and tries < 20 * m + 50:
        tries += 1
        a = ri(0, n - 2); b = min(n - 1, a + ri(1, 6)) if R.random() < 0.8 else ri(a + 1, n - 1)
        if (p[a], p[b]) not in s: s.add((p[a], p[b])); e.append([p[a], p[b], ri(0, ch)])
    return [e, on, k]
check(recover, recover_b, lambda: grec(ri(2, 7), ri(1, 12), 10, ri(0, 40)))
P(3620, "findMaxPathScore", [["edges", "number[][]"], ["online", "boolean[]"], ["k", "number"]], "number",
"""A network has `n` nodes numbered `0` to `n − 1`, where `n = online.length`; `online[i]` tells whether node `i` is working (nodes `0` and `n − 1` always are). Each `edges[i] = [u, v, cost]` is a one-way link from `u` to `v`, and the links contain no cycle.

A path from node `0` to node `n − 1` is valid if every node on it is online and the sum of its link costs is at most `k`. The score of a path is the smallest cost among its links. Return the largest score of any valid path, or `-1` if there is no valid path.

Constraints: 2 ≤ n ≤ 500, 0 ≤ edges.length ≤ 1000, 0 ≤ cost ≤ 10⁹, 0 ≤ k ≤ 5·10¹³, no duplicate links, online[0] = online[n − 1] = true.""", recover,
 [[[[0, 1, 5], [1, 3, 10], [0, 2, 3], [2, 3, 4]], [True, True, True, True], 10],
  [[[0, 1, 7], [1, 4, 5], [0, 2, 6], [2, 3, 6], [3, 4, 2], [2, 4, 6]], [True, True, True, False, True], 12],
  [[[0, 1, 4], [1, 2, 4]], [True, False, True], 100],
  [[[0, 1, 0]], [True, True], 0], [[], [True, True], 5]]
 + [grec(ri(4, 15), ri(5, 40), 50, ri(10, 200)) for _ in range(3)]
 + [grec(500, 1000, 10**9, 5 * 10**13), grec(400, 800, 1000, 20000)])

dump(__file__)

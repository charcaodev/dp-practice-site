from pk import *

def pc(x): return bin(x).count("1")

# ---------------- 1255 ----------------
def score_words(words, letters, score):
    have = [0] * 26
    for c in letters: have[ord(c) - 97] += 1
    wc = []
    for w in words:
        c = [0] * 26
        for ch in w: c[ord(ch) - 97] += 1
        wc.append((c, sum(score[ord(ch) - 97] for ch in w)))
    best = 0
    def go(i, cur):
        nonlocal best
        if i == len(wc): best = max(best, cur); return
        go(i + 1, cur)
        c, s = wc[i]
        if all(c[j] <= have[j] for j in range(26)):
            for j in range(26): have[j] -= c[j]
            go(i + 1, cur + s)
            for j in range(26): have[j] += c[j]
    go(0, 0)
    return best
def score_brute(words, letters, score):
    best = 0; L = Counter(letters)
    for m in range(1 << len(words)):
        c = Counter()
        for i in range(len(words)):
            if m >> i & 1: c += Counter(words[i])
        if all(c[x] <= L[x] for x in c): best = max(best, sum(score[ord(x) - 97] * v for x, v in c.items()))
    return best
def g1255(nw, wl, nl, abc):
    return [[word(ri(1, wl), abc) for _ in range(nw)], list(word(nl, abc)), arr(26, 0, 10)]
check(score_words, score_brute, lambda: g1255(ri(1, 6), 4, ri(1, 12), "abcd"))
P(1255, "maxScoreWords", [["words", "string[]"], ["letters", "string[]"], ["score", "number[]"]], "number",
"""You have a pool of single letters `letters` (a letter may appear several times; each copy can be used once) and a list of `words`. Choose some of the words, each at most once, so that all the chosen words together can be spelled from the pool. A letter `c` is worth `score[c - 'a']` points; a chosen word is worth the sum of its letters' points. Return the highest possible total worth of a valid choice (choosing nothing is worth 0).

Constraints: 1 ≤ words.length ≤ 14, 1 ≤ words[i].length ≤ 15, 1 ≤ letters.length ≤ 100, each letters[i] is a single lowercase letter, words contain only lowercase letters, score.length = 26, 0 ≤ score[i] ≤ 10.""", score_words,
 [[["dog", "cat", "dad", "good"], list("aadddgoo"), [1, 0, 9, 5, 0, 0, 3, 0, 0, 0, 0, 0, 0, 0, 2] + [0] * 11],
  [["xxxz", "ax", "bx", "cx"], list("zabcxxx"), [4, 4, 4] + [0] * 20 + [5, 0, 10]],
  [["leet"], list("let"), [0] * 4 + [1] + [0] * 6 + [1] + [0] * 7 + [1] + [0] * 6],
  [["a"], ["a"], [0] * 26], [["abc"], list("ab"), [5] * 26]] +
 [g1255(ri(5, 14), ri(2, 15), ri(20, 100), "abcdefghij") for _ in range(4)] +
 [g1255(14, 6, 100, "abcde"), g1255(14, 15, 100, "abcdefghijklmnopqrstuvwxyz")])

# ---------------- 1349 ----------------
def students(seats):
    m, n = len(seats), len(seats[0])
    avail = [sum(1 << j for j in range(n) if seats[i][j] == ".") for i in range(m)]
    dp = {0: 0}
    for i in range(m):
        nd = {}
        for cur in range(1 << n):
            if cur & ~avail[i] or cur & (cur << 1): continue
            c = pc(cur); b = -1
            for p, v in dp.items():
                if cur & (p << 1) or cur & (p >> 1): continue
                if v > b: b = v
            if b >= 0: nd[cur] = b + c
        dp = nd
    return max(dp.values())
def students_brute(seats):
    m, n = len(seats), len(seats[0])
    cells = [(i, j) for i in range(m) for j in range(n) if seats[i][j] == "."]
    best = 0
    for msk in range(1 << len(cells)):
        S = {cells[t] for t in range(len(cells)) if msk >> t & 1}
        if all((i, j + 1) not in S and (i - 1, j - 1) not in S and (i - 1, j + 1) not in S for i, j in S):
            best = max(best, len(S))
    return best
def g1349(m, n, p=.7): return [[("." if R.random() < p else "#") for _ in range(n)] for _ in range(m)]
check(students, students_brute, lambda: [g1349(ri(1, 4), ri(1, 4))])
P(1349, "maxStudents", [["seats", "string[][]"]], "number",
"""A classroom is an `m × n` grid where `seats[i][j]` is `"."` for a usable seat and `"#"` for a broken one. A student seated at `(i, j)` can see the answers of anyone at `(i, j−1)`, `(i, j+1)`, `(i−1, j−1)` and `(i−1, j+1)` (left, right, and the two front diagonals). Seat students only on usable seats so that no student can see another's answers. Return the largest number of students you can seat.

Constraints: 1 ≤ m, n ≤ 8, seats[i][j] is "." or "#".""", students,
 [[[list("#.##.#"), list(".####."), list("#.##.#")]], [[list(".#"), list("##"), list("#."), list("##"), list(".#")]],
  [[list("#...#"), list(".#.#."), list("..#.."), list(".#.#."), list("#...#")]],
  [[["#"]]], [[["."]]], [[list("........")] * 8]] + [[g1349(ri(1, 8), ri(1, 8))] for _ in range(4)] + [[g1349(8, 8, .85)] for _ in range(2)])

# ---------------- 1434 ----------------
def hats_ways(hats):
    n = len(hats); who = defaultdict(list)
    for p, hs in enumerate(hats):
        for h in hs: who[h].append(p)
    dp = [0] * (1 << n); dp[0] = 1
    for h in range(1, 41):
        if h not in who: continue
        nd = dp[:]
        for m in range(1 << n):
            if dp[m]:
                for p in who[h]:
                    if not m >> p & 1: nd[m | 1 << p] = (nd[m | 1 << p] + dp[m]) % MOD
        dp = nd
    return dp[-1]
def hats_brute(hats):
    def go(i, used):
        if i == len(hats): return 1
        return sum(go(i + 1, used | {h}) for h in hats[i] if h not in used)
    return go(0, frozenset()) % MOD
def g1434(n, top, mx): return [R.sample(range(1, top + 1), ri(1, mx)) for _ in range(n)]
check(hats_ways, hats_brute, lambda: [g1434(ri(1, 5), 8, 5)])
P(1434, "numberWays", [["hats", "number[][]"]], "number",
"""There are 40 kinds of hats, labelled 1 to 40, and `n` people. Person `i` is willing to wear only the hats listed in `hats[i]`. Count the ways to give every person exactly one hat they like so that no two people wear the same kind of hat. Two ways differ if some person wears a different hat. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10, 1 ≤ hats[i].length ≤ 40, 1 ≤ hats[i][j] ≤ 40, the values in each hats[i] are distinct.""", hats_ways,
 [[[[3, 4], [4, 5], [5]]], [[[3, 5, 1], [3, 5]]], [[[1, 2, 3, 4]] * 4], [[[7]]], [[[1], [1]]]] +
 [[g1434(ri(2, 8), 40, 10)] for _ in range(3)] + [[g1434(10, 40, 40)], [[list(range(1, 41))] * 10], [g1434(10, 15, 8)]])

# ---------------- 1494 ----------------
def courses(n, relations, k):
    pre = [0] * n
    for a, b in relations: pre[b - 1] |= 1 << (a - 1)
    INF = 99; full = (1 << n) - 1
    dp = [INF] * (1 << n); dp[0] = 0
    for m in range(1 << n):
        if dp[m] == INF: continue
        av = [i for i in range(n) if not m >> i & 1 and pre[i] & m == pre[i]]
        if len(av) <= k:
            t = m
            for i in av: t |= 1 << i
            if dp[m] + 1 < dp[t]: dp[t] = dp[m] + 1
        else:
            for c in combinations(av, k):
                t = m
                for i in c: t |= 1 << i
                if dp[m] + 1 < dp[t]: dp[t] = dp[m] + 1
    return dp[full]
def courses_brute(n, relations, k):
    pre = [0] * n
    for a, b in relations: pre[b - 1] |= 1 << (a - 1)
    dist = {0: 0}; q = deque([0])
    while q:
        m = q.popleft()
        if m == (1 << n) - 1: return dist[m]
        av = [i for i in range(n) if not m >> i & 1 and pre[i] & m == pre[i]]
        for s in range(1, k + 1):
            for c in combinations(av, s):
                t = m | sum(1 << i for i in c)
                if t not in dist: dist[t] = dist[m] + 1; q.append(t)
def g1494(n, p):
    perm = list(range(1, n + 1)); R.shuffle(perm)
    rel = [[perm[i], perm[j]] for i in range(n) for j in range(i + 1, n) if R.random() < p]
    return [n, rel, ri(1, n)]
check(courses, courses_brute, lambda: g1494(ri(1, 7), .25))
P(1494, "minNumberOfSemesters", [["n", "number"], ["relations", "number[][]"], ["k", "number"]], "number",
"""There are `n` courses numbered 1 to `n`. Each pair `[a, b]` in `relations` means course `a` must be completed in an earlier semester than course `b`. In one semester you may take at most `k` courses, and only courses whose prerequisites were all completed in earlier semesters. The prerequisite graph has no cycles. Return the fewest semesters needed to complete every course.

Constraints: 1 ≤ n ≤ 15, 1 ≤ k ≤ n, 0 ≤ relations.length ≤ n·(n−1)/2, relations[i] = [a, b] with 1 ≤ a, b ≤ n and a ≠ b, all pairs distinct, no cycles.""", courses,
 [[4, [[2, 1], [3, 1], [1, 4]], 2], [5, [[2, 1], [3, 1], [4, 1], [1, 5]], 2], [6, [], 4], [1, [], 1],
  [12, [[1, 2], [1, 3], [7, 5], [7, 6], [4, 8], [8, 9], [9, 10], [10, 11], [11, 12]], 2]] +
 [g1494(ri(5, 12), R.choice([.1, .2, .3])) for _ in range(3)] + [g1494(15, .08), g1494(15, 0.15), [15, [], 7]])

# ---------------- 1595 ----------------
def connect_cost(cost):
    s1, s2 = len(cost), len(cost[0]); INF = float("inf")
    colmin = [min(cost[i][j] for i in range(s1)) for j in range(s2)]
    dp = [INF] * (1 << s2); dp[0] = 0
    for i in range(s1):
        nd = [INF] * (1 << s2); row = cost[i]
        for m in range(1 << s2):
            v = dp[m]
            if v == INF: continue
            for j in range(s2):
                t = m | 1 << j; w = v + row[j]
                if w < nd[t]: nd[t] = w
        dp = nd
    return min(dp[m] + sum(colmin[j] for j in range(s2) if not m >> j & 1) for m in range(1 << s2) if dp[m] < INF)
def connect_brute(cost):
    s1, s2 = len(cost), len(cost[0]); E = [(i, j) for i in range(s1) for j in range(s2)]; best = None
    for m in range(1 << len(E)):
        ch = [E[t] for t in range(len(E)) if m >> t & 1]
        if {i for i, _ in ch} == set(range(s1)) and {j for _, j in ch} == set(range(s2)):
            c = sum(cost[i][j] for i, j in ch)
            if best is None or c < best: best = c
    return best
def g1595(a, b, hi=100): return [grid(a, b, 0, hi)]
def g1595s():
    b = ri(1, 3); a = ri(b, 3)
    while a * b > 9: a -= 1
    return g1595(max(a, b), b, 9)
check(connect_cost, connect_brute, g1595s)
P(1595, "connectTwoGroups", [["cost", "number[][]"]], "number",
"""There are two groups of points: the first has `size1` points and the second has `size2` points, with `size1 ≥ size2`. Linking point `i` of the first group with point `j` of the second costs `cost[i][j]`. Choose a set of links so that every point in both groups has at least one link. Return the smallest possible total cost.

Constraints: 1 ≤ size2 ≤ size1 ≤ 12, size2 ≤ 8, 0 ≤ cost[i][j] ≤ 100.""", connect_cost,
 [[[[15, 96], [36, 2]]], [[[1, 3, 5], [4, 1, 1], [1, 5, 3]]], [[[2, 5, 1], [3, 4, 7], [8, 1, 2], [6, 2, 4], [3, 8, 8]]],
  [[[7]]], [[[0, 0], [0, 0], [0, 0]]]] + [g1595(ri(2, 8), ri(1, 2)) for _ in range(1)] +
 [g1595(a, ri(1, a)) for a in (5, 7)] + [g1595(12, 8), g1595(10, 8)])

# ---------------- 1617 ----------------
def subtree_diam(n, edges):
    INF = 99; d = [[INF] * n for _ in range(n)]
    adj = [0] * n
    for i in range(n): d[i][i] = 0
    for a, b in edges:
        a -= 1; b -= 1; d[a][b] = d[b][a] = 1; adj[a] |= 1 << b; adj[b] |= 1 << a
    for w in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][w] + d[w][j] < d[i][j]: d[i][j] = d[i][w] + d[w][j]
    N = 1 << n; diam = [0] * N; ec = [0] * N; res = [0] * n
    for m in range(1, N):
        i = m.bit_length() - 1; rest = m ^ (1 << i)
        ec[m] = ec[rest] + pc(adj[i] & rest)
        di = d[i]; b = diam[rest]; r = rest
        while r:
            lb = r & -r; j = lb.bit_length() - 1
            if di[j] > b: b = di[j]
            r ^= lb
        diam[m] = b
        if ec[m] == pc(m) - 1: res[b] += 1
    return res[1:]
def subtree_brute(n, edges):
    g = defaultdict(set)
    for a, b in edges: g[a].add(b); g[b].add(a)
    res = [0] * n
    for m in range(1, 1 << n):
        S = [i + 1 for i in range(n) if m >> i & 1]; Ss = set(S)
        def bfs(s):
            dd = {s: 0}; q = deque([s])
            while q:
                u = q.popleft()
                for v in g[u]:
                    if v in Ss and v not in dd: dd[v] = dd[u] + 1; q.append(v)
            return dd
        d0 = bfs(S[0])
        if len(d0) != len(S): continue
        res[max(max(bfs(s).values()) for s in S)] += 1
    return res[1:]
def g1617(n):
    return [n, [[ri(1, i - 1), i] for i in range(2, n + 1)]]
def shuf_tree(n, e):
    p = list(range(1, n + 1)); R.shuffle(p)
    return [n, [[p[a - 1], p[b - 1]] for a, b in e]]
check(subtree_diam, subtree_brute, lambda: shuf_tree(*g1617(ri(2, 8))))
P(1617, "countSubgraphsForEachDiameter", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""There are `n` cities numbered 1 to `n`, joined by the `n − 1` roads in `edges` so that the road network is a tree. A *subtree* is a non-empty set of cities in which every city can reach every other city using only roads between cities of the set. The distance between two cities is the number of roads on the path between them. For every `d` from 1 to `n − 1`, count the subtrees whose largest distance between two of its cities is exactly `d`. Return these counts as an array of length `n − 1` (the entry at index `d − 1` is the count for `d`).

Constraints: 2 ≤ n ≤ 15, edges.length = n − 1, edges[i] = [u, v] with 1 ≤ u, v ≤ n, the edges form a tree.""", subtree_diam,
 [[4, [[1, 2], [2, 3], [2, 4]]], [2, [[1, 2]]], [3, [[1, 2], [2, 3]]]] + [shuf_tree(*g1617(n)) for n in (5, 7, 9, 11)] +
 [[15, [[i, i + 1] for i in range(1, 15)]], [15, [[1, i] for i in range(2, 16)]], shuf_tree(*g1617(15)), shuf_tree(*g1617(15))])

# ---------------- 1655 ----------------
def can_dist(nums, quantity):
    cnt = sorted(Counter(nums).values(), reverse=True)[:len(quantity)]
    q = sorted(quantity, reverse=True)
    def go(i):
        if i == len(q): return True
        seen = set()
        for j in range(len(cnt)):
            if cnt[j] >= q[i] and cnt[j] not in seen:
                seen.add(cnt[j]); cnt[j] -= q[i]
                if go(i + 1): cnt[j] += q[i]; return True
                cnt[j] += q[i]
        return False
    return go(0)
def can_dist_brute(nums, quantity):
    cnt = list(Counter(nums).values()); m = len(quantity)
    for asg in product(range(len(cnt)), repeat=m):
        use = [0] * len(cnt)
        for i, a in enumerate(asg): use[a] += quantity[i]
        if all(use[j] <= cnt[j] for j in range(len(cnt))): return True
    return False
def g1655(n, vals, m, qhi): return [[ri(1, vals) for _ in range(n)], arr(m, 1, qhi)]
check(can_dist, can_dist_brute, lambda: g1655(ri(1, 12), 4, ri(1, 5), 4))
def tight1655():
    qs = arr(10, 1, 40); bins = [[] for _ in range(5)]
    for x in qs: R.choice(bins).append(x)
    nums = []
    for v, b in enumerate(bins): nums += [v + 1] * max(1, sum(b))
    R.shuffle(nums); return [nums, qs]
P(1655, "canDistribute", [["nums", "number[]"], ["quantity", "number[]"]], "boolean",
"""You have the integers in `nums`, and `nums` contains at most 50 distinct values. There are `m` customers; customer `i` wants exactly `quantity[i]` integers, and all the integers a customer receives must be equal to each other. Each integer in `nums` can go to at most one customer, and some may be left over. Return `true` if every customer can be satisfied, otherwise `false`.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 1000, at most 50 distinct values in nums, 1 ≤ m = quantity.length ≤ 10, 1 ≤ quantity[i] ≤ 2000.""", can_dist,
 [[[1, 2, 3, 4], [2]], [[1, 2, 3, 3], [2]], [[1, 1, 2, 2], [2, 2]], [[1, 1, 2, 3], [2, 2]], [[5], [1]], [[7, 7, 7], [1, 1, 1, 1]]] +
 [tight1655() for _ in range(4)] + [g1655(2000, 50, 10, 60), g1655(2000, 1000, 10, 2), g1655(1500, 3, 10, 150)])

# ---------------- 1659 ----------------
def happiness(m, n, ic, ec):
    P3 = 3 ** n; hi = 3 ** (n - 1)
    gain = [[0, 0, 0], [0, -60, -10], [0, -10, 40]]
    base = [0, 120, 40]
    @lru_cache(None)
    def f(pos, prof, a, b):
        if pos == m * n or (a == 0 and b == 0): return 0
        c = pos % n
        up = prof // hi; left = prof % 3 if c > 0 else 0
        nxt = lambda t: (prof * 3 + t) % P3
        best = f(pos + 1, nxt(0), a, b)
        if a: best = max(best, base[1] + gain[1][up] + gain[1][left] + f(pos + 1, nxt(1), a - 1, b))
        if b: best = max(best, base[2] + gain[2][up] + gain[2][left] + f(pos + 1, nxt(2), a, b - 1))
        return best
    r = f(0, 0, ic, ec); f.cache_clear(); return r
def happy_brute(m, n, ic, ec):
    best = 0
    for g in product(range(3), repeat=m * n):
        if g.count(1) > ic or g.count(2) > ec: continue
        t = 0
        for i in range(m):
            for j in range(n):
                v = g[i * n + j]
                if not v: continue
                nb = sum(1 for di, dj in ((0, 1), (1, 0), (0, -1), (-1, 0)) if 0 <= i + di < m and 0 <= j + dj < n and g[(i + di) * n + j + dj])
                t += 120 - 30 * nb if v == 1 else 40 + 20 * nb
        best = max(best, t)
    return best
def g1659s():
    m = ri(1, 3); n = ri(1, 6 // m)
    return [m, n, ri(0, 4), ri(0, 4)]
check(happiness, happy_brute, g1659s, 60)
P(1659, "getMaxGridHappiness", [["m", "number"], ["n", "number"], ["introvertsCount", "number"], ["extrovertsCount", "number"]], "number",
"""You have an `m × n` grid and up to `introvertsCount` introverts and `extrovertsCount` extroverts. Place any number of them (not necessarily all) into distinct cells. Two people are neighbours if their cells share a side. An introvert's happiness is 120 minus 30 for each neighbour; an extrovert's happiness is 40 plus 20 for each neighbour (whatever type the neighbours are). Return the largest possible total happiness of everyone placed.

Constraints: 1 ≤ m, n ≤ 5, 0 ≤ introvertsCount, extrovertsCount ≤ 6.""", happiness,
 [[2, 3, 1, 2], [3, 1, 2, 1], [2, 2, 4, 0], [1, 1, 0, 0], [1, 1, 0, 1], [5, 5, 6, 6], [5, 5, 0, 6], [4, 5, 6, 3], [3, 4, 2, 6], [5, 2, 6, 0], [1, 5, 3, 3]])

# ---------------- 1681 ----------------
def min_incompat(nums, k):
    n = len(nums); s = n // k; INF = float("inf")
    cost = {}
    for c in combinations(range(n), s):
        vals = [nums[i] for i in c]
        if len(set(vals)) == s: cost[sum(1 << i for i in c)] = max(vals) - min(vals)
    by_low = defaultdict(list)
    for msk, v in cost.items(): by_low[(msk & -msk).bit_length() - 1].append((msk, v))
    full = (1 << n) - 1
    @lru_cache(None)
    def f(m):
        if m == full: return 0
        free = full ^ m; low = (free & -free).bit_length() - 1; best = INF
        for sub, v in by_low[low]:
            if sub & m == 0:
                r = f(m | sub)
                if v + r < best: best = v + r
        return best
    r = f(0); return -1 if r == INF else r
def incompat_brute(nums, k):
    n = len(nums); s = n // k; best = [None]
    def go(rest, acc):
        if not rest:
            if best[0] is None or acc < best[0]: best[0] = acc
            return
        f = rest[0]
        for c in combinations(rest[1:], s - 1):
            vals = [nums[f]] + [nums[i] for i in c]
            if len(set(vals)) < s: continue
            go([i for i in rest if i != f and i not in c], acc + max(vals) - min(vals))
    go(list(range(n)), 0)
    return -1 if best[0] is None else best[0]
def g1681(n, hi):
    k = R.choice([d for d in range(1, n + 1) if n % d == 0])
    return [arr(n, 1, hi), k]
check(min_incompat, incompat_brute, lambda: g1681(ri(1, 8), 5))
P(1681, "minimumIncompatibility", [["nums", "number[]"], ["k", "number"]], "number",
"""Split all elements of `nums` into `k` groups of equal size (`k` divides `nums.length`) so that no group contains two equal values. The incompatibility of a group is its largest element minus its smallest. Return the smallest possible sum of incompatibilities over the `k` groups, or `-1` if no valid split exists.

Constraints: 1 ≤ k ≤ nums.length ≤ 12, nums.length is divisible by k, 1 ≤ nums[i] ≤ nums.length.""", min_incompat,
 [[[1, 2, 1, 4], 2], [[6, 3, 8, 1, 3, 1, 2, 2], 4], [[5, 3, 3, 6, 3, 3], 3], [[1], 1], [[1, 1], 1], [[3, 1, 2], 3]] +
 [g1681(n, n) for n in (6, 8, 10, 12)] + [[arr(12, 1, 12), 3], [arr(12, 1, 12), 4], [list(range(1, 13)), 2], [[1, 2, 3, 4] * 3, 3]])

# ---------------- 1723 / 2305 ----------------
def min_max_load(jobs, k):
    jobs = sorted(jobs, reverse=True); load = [0] * k; best = [sum(jobs)]
    def go(i, cur):
        if cur >= best[0]: return
        if i == len(jobs): best[0] = cur; return
        seen = set()
        for w in range(k):
            if load[w] in seen: continue
            seen.add(load[w]); load[w] += jobs[i]
            go(i + 1, max(cur, load[w]))
            load[w] -= jobs[i]
    go(0, 0); return best[0]
def mml_brute(jobs, k):
    best = None
    for a in product(range(k), repeat=len(jobs)):
        l = [0] * k
        for j, w in zip(jobs, a): l[w] += j
        if best is None or max(l) < best: best = max(l)
    return best
check(min_max_load, mml_brute, lambda: (lambda n: [arr(n, 1, 20), ri(1, min(n, 4))])(ri(1, 7)))
P(1723, "minimumTimeRequired", [["jobs", "number[]"], ["k", "number"]], "number",
"""Job `i` takes `jobs[i]` time. Assign every job to exactly one of `k` workers. A worker's working time is the sum of the times of its jobs. Return the smallest possible value of the largest working time among the workers.

Constraints: 1 ≤ k ≤ jobs.length ≤ 12, 1 ≤ jobs[i] ≤ 10⁷.""", min_max_load,
 [[[3, 2, 3], 3], [[1, 2, 4, 7, 8], 2], [[5, 5, 4, 4, 4], 2], [[9], 1], [[1, 1, 1, 1], 4]] +
 [[arr(12, 1, 10 ** 7), k] for k in (2, 3, 5)] + [[arr(12, 1, 30), 4], [arr(12, 1, 1000), 6], [arr(11, 100, 200), 3]])

P(2305, "distributeCookies", [["cookies", "number[]"], ["k", "number"]], "number",
"""Bag `i` holds `cookies[i]` cookies. Hand out every bag, whole, to one of `k` children. The unfairness of a hand-out is the largest number of cookies any single child receives. Return the smallest possible unfairness.

Constraints: 2 ≤ k ≤ cookies.length ≤ 8, 1 ≤ cookies[i] ≤ 10⁵.""", min_max_load,
 [[[8, 15, 10, 20, 8], 2], [[6, 1, 3, 2, 2, 4, 1, 2], 3], [[4, 4], 2], [[1, 100000], 2], [[5, 5, 5, 5, 5, 5, 5, 5], 8]] +
 [(lambda n: [arr(n, 1, 100000), ri(2, n)])(ri(2, 8)) for _ in range(4)] + [[arr(8, 1, 100000), 3], [arr(8, 1, 50), 4]])

# ---------------- 1799 ----------------
def max_score_ops(nums):
    N = len(nums); g = [[math.gcd(a, b) for b in nums] for a in nums]
    @lru_cache(None)
    def f(m):
        if m == 0: return 0
        step = pc(m) // 2; idx = [i for i in range(N) if m >> i & 1]; best = 0
        for a in range(len(idx)):
            for b in range(a + 1, len(idx)):
                i, j = idx[a], idx[b]
                v = step * g[i][j] + f(m ^ (1 << i) ^ (1 << j))
                if v > best: best = v
        return best
    r = f((1 << N) - 1); f.cache_clear(); return r
def mso_brute(nums):
    best = 0
    for p in permutations(range(len(nums))):
        best = max(best, sum((i + 1) * math.gcd(nums[p[2 * i]], nums[p[2 * i + 1]]) for i in range(len(nums) // 2)))
    return best
check(max_score_ops, mso_brute, lambda: [arr(2 * ri(1, 3), 1, 30)], 80)
P(1799, "maxScore", [["nums", "number[]"]], "number",
"""`nums` has `2·n` elements. You perform `n` operations, numbered 1 to `n`. In operation `i`, pick two remaining elements `x` and `y`, remove them, and gain `i · gcd(x, y)` points. Return the largest total score after all `n` operations.

Constraints: 1 ≤ n ≤ 7, nums.length = 2·n, 1 ≤ nums[i] ≤ 10⁶.""", max_score_ops,
 [[[1, 2]], [[3, 4, 6, 8]], [[1, 2, 3, 4, 5, 6]], [[7, 7]], [[1000000, 1000000, 1, 1]]] +
 [[arr(2 * n, 1, 10 ** 6)] for n in (3, 5)] + [[[R.choice([6, 10, 15, 12, 18, 30, 42, 7, 35]) * ri(1, 20) for _ in range(14)]] for _ in range(2)] + [[arr(14, 1, 10 ** 6)]])

# ---------------- 1815 ----------------
def donuts(b, groups):
    cnt = [0] * b
    for g in groups: cnt[g % b] += 1
    ans = cnt[0]; cnt[0] = 0
    for r in range(1, b):
        s = b - r
        if r < s: t = min(cnt[r], cnt[s]); ans += t; cnt[r] -= t; cnt[s] -= t
        elif r == s: ans += cnt[r] // 2; cnt[r] %= 2
    @lru_cache(None)
    def f(state, rem):
        best = 0
        for r in range(1, b):
            if state[r]:
                s = list(state); s[r] -= 1
                v = (rem == 0) + f(tuple(s), (rem + r) % b)
                if v > best: best = v
        return best
    return ans + f(tuple(cnt), 0)
def donuts_brute(b, groups):
    best = 0
    for p in permutations(groups):
        s = h = 0
        for g in p:
            if s % b == 0: h += 1
            s += g
        best = max(best, h)
    return best
check(donuts, donuts_brute, lambda: [ri(1, 9), arr(ri(1, 7), 1, 20)], 150)
P(1815, "maxHappyGroups", [["batchSize", "number"], ["groups", "number[]"]], "number",
"""A shop bakes donuts in batches of exactly `batchSize` and must sell out a batch before starting the next. Group `i` has `groups[i]` customers, who arrive together and are served one after another; every customer gets one donut. A group is happy if its first customer receives a donut from a freshly started batch, that is, if the total number of customers served before this group is a multiple of `batchSize`. You may order the groups however you like. Return the largest possible number of happy groups.

Constraints: 1 ≤ batchSize ≤ 9, 1 ≤ groups.length ≤ 30, 1 ≤ groups[i] ≤ 10⁹.""", donuts,
 [[3, [1, 2, 3, 4, 5, 6]], [4, [1, 3, 2, 5, 2, 2, 1, 6]], [5, [5, 10, 2]], [1, [7, 8, 9]], [9, [1]]] +
 [[b, arr(30, 1, 10 ** 9)] for b in (7, 8, 9)] + [[9, [R.choice([1, 2, 4, 5]) for _ in range(30)]], [9, arr(30, 1, 100)], [6, arr(20, 1, 50)]])

# ---------------- 1879 ----------------
def min_xor(a, b):
    n = len(a); INF = float("inf"); dp = [INF] * (1 << n); dp[0] = 0
    for m in range(1 << n):
        v = dp[m]
        if v == INF: continue
        i = pc(m); x = a[i] if i < n else 0
        if i == n: continue
        for j in range(n):
            if not m >> j & 1:
                t = m | 1 << j; w = v + (x ^ b[j])
                if w < dp[t]: dp[t] = w
    return dp[-1]
check(min_xor, lambda a, b: min(sum(x ^ y for x, y in zip(a, p)) for p in permutations(b)),
      lambda: (lambda n: [arr(n, 0, 50), arr(n, 0, 50)])(ri(1, 6)))
P(1879, "minimumXORSum", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` have the same length `n`. You may reorder `nums2` however you like. Then the XOR sum is `(nums1[0] XOR nums2[0]) + (nums1[1] XOR nums2[1]) + … + (nums1[n−1] XOR nums2[n−1])`. Return the smallest XOR sum you can achieve.

Constraints: 1 ≤ n ≤ 14, 0 ≤ nums1[i], nums2[i] ≤ 10⁷.""", min_xor,
 [[[1, 2], [2, 3]], [[1, 0, 3], [5, 3, 4]], [[4, 7, 1], [4, 1, 7]], [[0], [10000000]]] +
 [(lambda n: [arr(n, 0, 10 ** 7), arr(n, 0, 10 ** 7)])(n) for n in (5, 9, 12)] + [[arr(14, 0, 10 ** 7), arr(14, 0, 10 ** 7)], [arr(14, 0, 15), arr(14, 0, 15)]])

# ---------------- 1931 ----------------
def color_grid(m, n):
    cols = [c for c in product(range(3), repeat=m) if all(c[i] != c[i + 1] for i in range(m - 1))]
    K = len(cols); nb = [[j for j in range(K) if all(x != y for x, y in zip(cols[i], cols[j]))] for i in range(K)]
    dp = [1] * K
    for _ in range(n - 1):
        dp = [sum(dp[j] for j in nb[i]) % MOD for i in range(K)]
    return sum(dp) % MOD
def color_brute(m, n):
    c = 0
    for g in product(range(3), repeat=m * n):
        if all(not (j + 1 < n and g[i * n + j] == g[i * n + j + 1]) and not (i + 1 < m and g[i * n + j] == g[(i + 1) * n + j]) for i in range(m) for j in range(n)): c += 1
    return c
check(color_grid, color_brute, lambda: (lambda m: [m, ri(1, 8 // m)])(ri(1, 4)), 40)
P(1931, "colorTheGrid", [["m", "number"], ["n", "number"]], "number",
"""Paint every cell of an `m × n` grid red, green or blue so that no two cells sharing a side have the same colour. Return the number of ways to do this, modulo 10⁹ + 7.

Constraints: 1 ≤ m ≤ 5, 1 ≤ n ≤ 1000.""", color_grid,
 [[1, 1], [1, 2], [5, 5], [2, 1], [3, 3], [4, 7], [5, 1], [1, 1000], [5, 1000], [3, 777], [4, 500]])

# ---------------- 1947 ----------------
def compat(students, mentors):
    m = len(students); sc = [[sum(x == y for x, y in zip(s, t)) for t in mentors] for s in students]
    dp = [-1] * (1 << m); dp[0] = 0
    for mk in range(1 << m):
        if dp[mk] < 0: continue
        i = pc(mk)
        if i == m: continue
        for j in range(m):
            if not mk >> j & 1:
                t = mk | 1 << j
                if dp[mk] + sc[i][j] > dp[t]: dp[t] = dp[mk] + sc[i][j]
    return dp[-1]
def compat_brute(s, t):
    return max(sum(sum(x == y for x, y in zip(s[i], t[p[i]])) for i in range(len(s))) for p in permutations(range(len(s))))
def g1947(m, n): return [grid(m, n, 0, 1), grid(m, n, 0, 1)]
check(compat, compat_brute, lambda: g1947(ri(1, 5), ri(1, 5)))
P(1947, "maxCompatibilitySum", [["students", "number[][]"], ["mentors", "number[][]"]], "number",
"""A survey has `n` yes/no questions, answered with 0 or 1. There are `m` students and `m` mentors; `students[i]` and `mentors[j]` are their answer lists. Pair each student with a different mentor. The compatibility of a pair is the number of questions on which they gave the same answer. Return the largest possible sum of compatibilities over all `m` pairs.

Constraints: 1 ≤ m, n ≤ 8, students.length = mentors.length = m, each answer list has length n, answers are 0 or 1.""", compat,
 [[[[1, 1, 0], [1, 0, 1], [0, 0, 1]], [[1, 0, 0], [0, 0, 1], [1, 1, 0]]], [[[0, 0], [0, 0], [0, 0]], [[1, 1], [1, 1], [1, 1]]], [[[1]], [[1]]], [[[0]], [[1]]]] +
 [g1947(ri(2, 7), ri(1, 8)) for _ in range(3)] + [g1947(8, 8), g1947(8, 3), g1947(8, 8)])

# ---------------- 1986 ----------------
def sessions(tasks, T):
    n = len(tasks); INF = (99, 0); dp = [INF] * (1 << n); dp[0] = (1, 0)
    for m in range(1 << n):
        s, used = dp[m]
        if s == 99: continue
        for j in range(n):
            if m >> j & 1: continue
            t = m | 1 << j
            cand = (s, used + tasks[j]) if used + tasks[j] <= T else (s + 1, tasks[j])
            if cand < dp[t]: dp[t] = cand
    return dp[-1][0]
def sessions_brute(tasks, T):
    for k in range(1, len(tasks) + 1):
        for a in product(range(k), repeat=len(tasks)):
            l = [0] * k
            for x, w in zip(tasks, a): l[w] += x
            if max(l) <= T: return k
def g1986(n, hi):
    t = arr(n, 1, hi); return [t, ri(max(t), 15)]
check(sessions, sessions_brute, lambda: g1986(ri(1, 6), 10))
P(1986, "minSessions", [["tasks", "number[]"], ["sessionTime", "number"]], "number",
"""Task `i` takes `tasks[i]` hours. You work in sessions of at most `sessionTime` hours each. Every task must be done entirely inside a single session, and you may do the tasks in any order. Return the fewest sessions needed to finish all tasks. Every task fits in one session.

Constraints: 1 ≤ tasks.length ≤ 14, 1 ≤ tasks[i] ≤ 10, max(tasks) ≤ sessionTime ≤ 15.""", sessions,
 [[[1, 2, 3], 3], [[3, 1, 3, 1, 1], 8], [[1, 2, 3, 4, 5], 15], [[10], 10], [[1, 1, 1, 1], 1]] +
 [g1986(n, 10) for n in (8, 11, 14)] + [[arr(14, 1, 10), 15], [arr(14, 3, 7), 10], [arr(14, 1, 10), 10]])

# ---------------- 1994 / 2572 ----------------
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
def sqmask(x):
    m = 0
    for i, p in enumerate(PR):
        if x % p == 0:
            if x % (p * p) == 0: return -1
            m |= 1 << i
    return m
def sqfree_count(nums, include_ones_only):
    c = Counter(nums); dp = [0] * 1024; dp[0] = 1
    for v in range(2, 31):
        if not c[v]: continue
        mk = sqmask(v)
        if mk < 0: continue
        for s in range(1023, -1, -1):
            if dp[s] and not s & mk: dp[s | mk] = (dp[s | mk] + dp[s] * c[v]) % MOD
    tot = (sum(dp) - 1) % MOD
    ones = pow(2, c[1], MOD)
    if include_ones_only: return (tot * ones + ones - 1) % MOD
    return tot * ones % MOD
def good_subsets(nums): return sqfree_count(nums, False)
def sqfree_subsets(nums): return sqfree_count(nums, True)
def sf_brute(nums, ones_ok):
    t = 0
    for m in range(1, 1 << len(nums)):
        p = 1
        for i in range(len(nums)):
            if m >> i & 1: p *= nums[i]
        if all(p % (q * q) for q in range(2, 31)) and (ones_ok or p > 1): t += 1
    return t % MOD
check(good_subsets, lambda a: sf_brute(a, False), lambda: [arr(ri(1, 10), 1, 30)])
check(sqfree_subsets, lambda a: sf_brute(a, True), lambda: [arr(ri(1, 10), 1, 30)])
P(1994, "numberOfGoodSubsets", [["nums", "number[]"]], "number",
"""Call a subset of `nums` good if the product of its elements equals a product of one or more distinct primes (each prime used at most once). For example 6 = 2·3 and 7 are such products, while 1, 4 and 12 are not. Subsets are chosen by index, so equal values at different positions give different subsets. Return the number of good subsets modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 30.""", good_subsets,
 [[[1, 2, 3, 4]], [[4, 2, 3, 15]], [[1, 1, 4]], [[1]], [[2]], [[4, 8, 9, 16, 25, 27]]] +
 [[arr(ri(10, 200), 1, 30)] for _ in range(3)] + [[arr(6000, 1, 30)], [[1] * 2000 + arr(2000, 1, 30)]])

P(2572, "squareFreeSubsets", [["nums", "number[]"]], "number",
"""A positive integer is square-free if no square of an integer greater than 1 divides it. Count the non-empty subsets of `nums` (chosen by index, so equal values at different positions give different subsets) whose product is square-free. Note that 1 is square-free. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 30.""", sqfree_subsets,
 [[[3, 4, 4, 5]], [[1]], [[2, 3, 6]], [[4, 9, 25]], [[1, 1, 1]], [[30, 30, 7, 14]]] +
 [[arr(ri(10, 100), 1, 30)] for _ in range(3)] + [[arr(1000, 1, 30)], [[1] * 400 + arr(600, 1, 30)]])

# ---------------- 2152 ----------------
def min_lines(points):
    n = len(points)
    def coll(a, b, c):
        return (points[b][0] - points[a][0]) * (points[c][1] - points[a][1]) - (points[b][1] - points[a][1]) * (points[c][0] - points[a][0]) == 0
    line = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i != j: line[i][j] = sum(1 << k for k in range(n) if coll(i, j, k))
    full = (1 << n) - 1
    @lru_cache(None)
    def f(m):
        if m == full: return 0
        free = full ^ m; i = (free & -free).bit_length() - 1
        best = 1 + f(m | 1 << i)
        for j in range(n):
            if j != i: best = min(best, 1 + f(m | line[i][j]))
        return best
    return f(0)
def lines_brute(points):
    n = len(points)
    if n == 1: return 1
    L = set()
    for i, j in combinations(range(n), 2):
        (x1, y1), (x2, y2) = points[i], points[j]
        L.add(frozenset(k for k in range(n) if (x2 - x1) * (points[k][1] - y1) == (y2 - y1) * (points[k][0] - x1)))
    L = list(L)
    for t in range(1, n + 1):
        for c in combinations(L, t):
            if len(set().union(*c)) == n: return t
def g2152(n, lo, hi):
    s = set()
    while len(s) < n: s.add((ri(lo, hi), ri(lo, hi)))
    return [[list(p) for p in s]]
check(min_lines, lines_brute, lambda: g2152(ri(1, 7), -3, 3))
P(2152, "minimumLines", [["points", "number[][]"]], "number",
"""`points` holds distinct points `[x, y]` on a plane. Return the fewest straight lines needed so that every point lies on at least one of them.

Constraints: 1 ≤ points.length ≤ 10, points[i] = [x, y], −100 ≤ x, y ≤ 100, all points distinct.""", min_lines,
 [[[[0, 1], [2, 3], [4, 5], [4, 3]]], [[[0, 2], [-2, -2], [1, 4]]], [[[5, 5]]], [[[0, 0], [1, 1]]], [[[0, 0], [1, 0], [0, 1], [1, 1]]]] +
 [g2152(10, -4, 4) for _ in range(3)] + [g2152(10, -100, 100), [[[i, 2 * i] for i in range(5)] + [[i, -i + 3] for i in range(5, 10)]], g2152(9, -2, 2)])

# ---------------- 2172 ----------------
def and_sum(nums, ns):
    n = len(nums); p3 = [3 ** i for i in range(ns)]
    dp = [-1] * (3 ** ns); dp[0] = 0; best = 0
    for st in range(3 ** ns):
        v = dp[st]
        if v < 0: continue
        i = 0; x = st; dig = []
        for s in range(ns): d = x % 3; dig.append(d); i += d; x //= 3
        if i >= n: best = max(best, v); continue
        for s in range(ns):
            if dig[s] < 2:
                t = st + p3[s]; w = v + (nums[i] & (s + 1))
                if w > dp[t]: dp[t] = w
    return best
def and_brute(nums, ns):
    best = 0
    for a in product(range(1, ns + 1), repeat=len(nums)):
        if max(Counter(a).values()) <= 2: best = max(best, sum(x & s for x, s in zip(nums, a)))
    return best
check(and_sum, and_brute, lambda: (lambda ns: [arr(ri(1, min(2 * ns, 6)), 1, 15), ns])(ri(1, 4)))
P(2172, "maximumANDSum", [["nums", "number[]"], ["numSlots", "number"]], "number",
"""There are `numSlots` slots numbered 1 to `numSlots`, and each slot can hold at most two numbers. Place every element of `nums` into some slot (`nums.length ≤ 2·numSlots`). The AND sum of a placement is the sum, over all elements, of the element bitwise-AND the number of the slot it is in. Return the largest possible AND sum.

Constraints: 1 ≤ numSlots ≤ 9, 1 ≤ nums.length ≤ 2·numSlots, 1 ≤ nums[i] ≤ 15.""", and_sum,
 [[[1, 2, 3, 4, 5, 6], 3], [[1, 3, 10, 4, 7, 1], 9], [[15], 1], [[8, 8], 1], [[7, 7, 7, 7], 2]] +
 [(lambda ns: [arr(ri(1, 2 * ns), 1, 15), ns])(ns) for ns in (4, 6, 8)] + [[arr(18, 1, 15), 9], [arr(9, 1, 15), 9], [arr(17, 1, 15), 9]])

# ---------------- 2184 ----------------
def brick_wall(height, width, bricks):
    rows = []
    def gen(pos, mk):
        if pos == width: rows.append(mk); return
        for b in bricks:
            if pos + b <= width: gen(pos + b, mk | (1 << pos if pos else 0))
    gen(0, 0)
    K = len(rows)
    if K == 0: return 0
    nb = [[j for j in range(K) if not rows[i] & rows[j]] for i in range(K)]
    dp = [1] * K
    for _ in range(height - 1):
        dp = [sum(dp[j] for j in nb[i]) % MOD for i in range(K)]
    return sum(dp) % MOD
def wall_brute(height, width, bricks):
    rows = []
    def gen(pos, mk):
        if pos == width: rows.append(mk); return
        for b in bricks:
            if pos + b <= width: gen(pos + b, mk | (1 << pos if pos else 0))
    gen(0, 0)
    return sum(1 for w in product(rows, repeat=height) if all(not w[i] & w[i + 1] for i in range(height - 1))) % MOD
check(brick_wall, wall_brute, lambda: [ri(1, 3), ri(1, 7), R.sample(range(1, 6), ri(1, 3))], 80)
P(2184, "buildWall", [["height", "number"], ["width", "number"], ["bricks", "number[]"]], "number",
"""You are building a wall `height` rows tall and `width` units wide. Every brick is 1 unit tall, and `bricks` lists the available brick widths (unlimited supply of each; bricks cannot be rotated). Each row must be filled exactly, left to right, by bricks. The wall is sturdy if no two vertically adjacent rows have a joint between bricks at the same horizontal position, not counting the two outer edges. Return the number of sturdy walls modulo 10⁹ + 7.

Constraints: 1 ≤ height ≤ 100, 1 ≤ width ≤ 10, 1 ≤ bricks.length ≤ 10, 1 ≤ bricks[i] ≤ 10, all bricks values distinct.""", brick_wall,
 [[2, 3, [1, 2]], [1, 1, [5]], [3, 4, [1, 2, 3]], [5, 7, [2, 4]], [100, 10, [10]], [1, 10, list(range(1, 11))], [100, 10, [2, 3]],
  [100, 10, [1, 2, 3, 4]], [50, 9, [2, 3, 5, 7]], [100, 8, [1, 2, 3, 5]], [17, 6, [1, 2, 3, 4, 5, 6]]])

# ---------------- 2247 ----------------
def trip(n, highways, k):
    if k + 1 > n: return -1
    adj = [[] for _ in range(n)]
    for a, b, c in highways: adj[a].append((b, c)); adj[b].append((a, c))
    dp = [dict() for _ in range(1 << n)]
    for i in range(n): dp[1 << i][i] = 0
    best = -1
    for m in range(1, 1 << n):
        d = dp[m]
        if not d: continue
        e = pc(m) - 1
        if e == k: best = max(best, max(d.values())); continue
        for u, v in d.items():
            for w, c in adj[u]:
                if not m >> w & 1:
                    t = m | 1 << w; nd = dp[t]
                    if nd.get(w, -1) < v + c: nd[w] = v + c
    return best
def trip_brute(n, highways, k):
    adj = defaultdict(list)
    for a, b, c in highways: adj[a].append((b, c)); adj[b].append((a, c))
    best = -1
    def go(u, seen, e, s):
        nonlocal best
        if e == k: best = max(best, s); return
        for w, c in adj[u]:
            if w not in seen: go(w, seen | {w}, e + 1, s + c)
    for i in range(n): go(i, {i}, 0, 0)
    return best
def g2247(n, m, k):
    pairs = list(combinations(range(n), 2)); R.shuffle(pairs)
    return [n, [[a, b, ri(0, 100)] for a, b in pairs[:m]], k]
check(trip, trip_brute, lambda: (lambda n: g2247(n, ri(1, n * (n - 1) // 2), ri(1, n)))(ri(2, 6)))
P(2247, "maximumCost", [["n", "number"], ["highways", "number[][]"], ["k", "number"]], "number",
"""There are `n` cities numbered 0 to `n − 1`. Each `[a, b, toll]` in `highways` is a two-way road between cities `a` and `b` that costs `toll` to drive. Plan a trip that starts at any city, drives along exactly `k` highways one after another, and never visits a city more than once. Return the largest total toll such a trip can have, or `-1` if no such trip exists.

Constraints: 2 ≤ n ≤ 13, 1 ≤ highways.length ≤ 50, highways[i] = [a, b, toll] with 0 ≤ a, b < n, a ≠ b, 0 ≤ toll ≤ 100, at most one highway between any pair of cities, 1 ≤ k ≤ 50.""", trip,
 [[5, [[0, 1, 4], [2, 1, 3], [1, 4, 11], [3, 2, 3], [3, 4, 2]], 3], [4, [[0, 1, 3], [2, 3, 2]], 2], [3, [[0, 1, 5], [1, 2, 6]], 2],
  [2, [[0, 1, 9]], 1], [3, [[0, 1, 1]], 5]] + [g2247(n, ri(n, 20), ri(1, n - 1)) for n in (6, 8, 10)] +
 [g2247(13, 50, 12), g2247(13, 50, 6), g2247(12, 25, 11)])

# ---------------- 2403 ----------------
def kill_time(power):
    n = len(power); INF = float("inf"); dp = [INF] * (1 << n); dp[0] = 0
    for m in range(1 << n):
        v = dp[m]
        if v == INF: continue
        g = pc(m) + 1
        for j in range(n):
            if not m >> j & 1:
                t = m | 1 << j; w = v + (power[j] + g - 1) // g
                if w < dp[t]: dp[t] = w
    return dp[-1]
def kill_brute(power):
    return min(sum((p[i] + i) // (i + 1) for i in range(len(p))) for p in permutations(power))
check(kill_time, kill_brute, lambda: [arr(ri(1, 6), 1, 30)])
P(2403, "minimumTime", [["power", "number[]"]], "number",
"""Monster `i` has `power[i]` strength. You start with 0 mana and a daily gain of 1. At the end of every day your mana increases by your current gain; then, if your mana is at least the power of some living monster, you may defeat that one monster, after which your mana resets to 0 and your gain goes up by 1. Return the fewest days needed to defeat all monsters.

Constraints: 1 ≤ power.length ≤ 14, 1 ≤ power[i] ≤ 10⁹.""", kill_time,
 [[[3, 1, 4]], [[1, 1, 4]], [[1, 2, 4, 9]], [[1000000000]], [[5, 5, 5, 5]]] +
 [[arr(n, 1, 10 ** 9)] for n in (6, 9, 12)] + [[arr(14, 1, 10 ** 9)], [arr(14, 1, 100)], [list(range(1, 15))]])

# ---------------- 2741 ----------------
def special_perm(nums):
    n = len(nums); ok = [[j for j in range(n) if j != i and (nums[i] % nums[j] == 0 or nums[j] % nums[i] == 0)] for i in range(n)]
    dp = [[0] * n for _ in range(1 << n)]
    for i in range(n): dp[1 << i][i] = 1
    for m in range(1, 1 << n):
        row = dp[m]
        for i in range(n):
            v = row[i]
            if not v: continue
            for j in ok[i]:
                if not m >> j & 1: dp[m | 1 << j][j] = (dp[m | 1 << j][j] + v) % MOD
    return sum(dp[-1]) % MOD
def special_brute(nums):
    return sum(1 for p in permutations(nums) if all(p[i] % p[i + 1] == 0 or p[i + 1] % p[i] == 0 for i in range(len(p) - 1))) % MOD
check(special_perm, special_brute, lambda: [R.sample(range(1, 25), ri(2, 7))])
P(2741, "specialPerm", [["nums", "number[]"]], "number",
"""`nums` contains distinct positive integers. A permutation of `nums` is special if, for every two adjacent elements in it, one of them divides the other. Return the number of special permutations modulo 10⁹ + 7.

Constraints: 2 ≤ nums.length ≤ 12, 1 ≤ nums[i] ≤ 10⁹, all values distinct.""", special_perm,
 [[[2, 3, 6]], [[1, 4, 3]], [[1, 2, 4, 8]], [[5, 7]], [[3, 9]]] +
 [[R.sample(range(1, 40), n)] for n in (6, 8, 10)] + [[[1, 2, 3, 4, 6, 8, 12, 16, 24, 48, 96, 192]], [[2 ** i for i in range(12)]], [R.sample(range(1, 10 ** 9), 12)]])

dump(__file__)

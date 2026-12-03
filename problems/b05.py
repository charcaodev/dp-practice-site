from pk import *

INF = float("inf")

def paths(m, n):
    """all monotone right/down paths as lists of cells"""
    out = []
    def go(i, j, p):
        p.append((i, j))
        if i == m - 1 and j == n - 1: out.append(p[:])
        else:
            if i + 1 < m: go(i + 1, j, p)
            if j + 1 < n: go(i, j + 1, p)
        p.pop()
    go(0, 0, [])
    return out

# ---------------- 2088 ----------------
def pyramids(g):
    m, n = len(g), len(g[0]); tot = 0
    for rows in (range(m - 1, -1, -1), range(m)):
        step = -1 if rows.step == -1 else 1
        f = [[0] * n for _ in range(m)]
        for i in rows:
            for j in range(n):
                if not g[i][j]: continue
                pi = i - step
                if 0 <= pi < m and 0 < j < n - 1:
                    f[i][j] = 1 + min(f[pi][j - 1], f[pi][j], f[pi][j + 1])
                else: f[i][j] = 1
                tot += f[i][j] - 1
    return tot
def pyr_brute(g):
    m, n = len(g), len(g[0]); tot = 0
    for r in range(m):
        for c in range(n):
            for s in (1, -1):
                h = 2
                while True:
                    ok = True
                    for k in range(h):
                        i = r + s * k
                        if not (0 <= i < m) or c - k < 0 or c + k >= n or not all(g[i][c - k:c + k + 1]): ok = False; break
                    if not ok: break
                    tot += 1; h += 1
    return tot
def fert(r, c, q=.85): return [[1 if R.random() < q else 0 for _ in range(c)] for _ in range(r)]
check(pyramids, pyr_brute, lambda: [grid(ri(1, 6), ri(1, 6), 0, 1)])
check(pyramids, pyr_brute, lambda: [fert(ri(1, 7), ri(1, 7))])
P(2088, "countPyramids", [["grid", "number[][]"]], "number",
"""`grid` is a field of 0s (barren) and 1s (fertile).

A *pyramid* with apex `(r, c)` and height `h ≥ 2` is the set of cells `(i, j)` with `r ≤ i ≤ r + h − 1` and `c − (i − r) ≤ j ≤ c + (i − r)`: row `r` holds just the apex, and each row below is two cells wider. An *inverse pyramid* with apex `(r, c)` and height `h ≥ 2` is the same shape flipped upside down: cells with `r − h + 1 ≤ i ≤ r` and `c − (r − i) ≤ j ≤ c + (r − i)`.

A shape counts only if all its cells lie inside the grid and are fertile. Return the total number of pyramids plus inverse pyramids (different apex or different height means a different shape).

Constraints: 1 ≤ rows, cols ≤ 60, grid[i][j] is 0 or 1.""", pyramids,
 [[[[0, 1, 1, 0], [1, 1, 1, 1]]], [[[1, 1, 1], [1, 1, 1]]], [[[1, 1, 1, 1, 0], [1, 1, 1, 1, 1], [1, 1, 1, 1, 1], [0, 1, 0, 0, 1]]],
  [[[1]]], [[[0, 0], [0, 0]]], [[[1] * 9 for _ in range(5)]]]
 + [[fert(ri(1, 15), ri(1, 15))] for _ in range(4)]
 + [[[[1 if R.random() < .93 else 0 for _ in range(60)] for _ in range(60)]]])

# ---------------- 2267 ----------------
def paren(g):
    m, n = len(g), len(g[0])
    if (m + n - 1) % 2: return False
    S = [[set() for _ in range(n)] for _ in range(m)]
    for i in range(m):
        for j in range(n):
            d = 1 if g[i][j] == "(" else -1
            if i == 0 and j == 0: src = {0}
            else: src = (S[i - 1][j] if i else set()) | (S[i][j - 1] if j else set())
            S[i][j] = {b + d for b in src if b + d >= 0 and b + d <= m + n}
    return 0 in S[-1][-1]
def paren_brute(g):
    for p in paths(len(g), len(g[0])):
        b = 0
        for i, j in p:
            b += 1 if g[i][j] == "(" else -1
            if b < 0: break
        else:
            if b == 0: return True
    return False
def pgrid(r, c, q=.5): return [[R.choice("()") if R.random() < .9 else ("(" if R.random() < q else ")") for _ in range(c)] for _ in range(r)]
check(paren, paren_brute, lambda: [pgrid(ri(1, 5), ri(1, 5))], 400)
def pgood(r, c):
    g = pgrid(r, c)
    i = j = 0; seq = []
    L = r + c - 1; half = L // 2
    s = list("(" * half + ")" * half); R.shuffle(s); b = 0; fix = []
    # build a balanced sequence and lay it on a random path
    o = c_ = 0; out = []
    for k in range(L):
        if o < half and (c_ >= o or R.random() < .5): out.append("("); o += 1
        else: out.append(")"); c_ += 1
    g[0][0] = out[0]
    for ch in out[1:]:
        if i == r - 1 or (j < c - 1 and R.random() < .5): j += 1
        else: i += 1
        g[i][j] = ch
    return g
P(2267, "hasValidPath", [["grid", "string[][]"]], "boolean",
"""Each cell of `grid` holds either `"("` or `")"`. Walk from the top-left cell to the bottom-right cell moving only right or down, and read the characters of the visited cells in order (both ends included).

Return `true` if some walk spells a valid parentheses string: every prefix has at least as many `(` as `)`, and the whole string has equally many of each. Otherwise return `false`.

Constraints: 1 ≤ rows, cols ≤ 40.""", paren,
 [[[["(", "(", "("], [")", "(", ")"], ["(", "(", ")"], ["(", "(", ")"]]], [[[")", ")"], ["(", "("]]], [[["(", ")"]]],
  [[["("]]], [[["(", "("], [")", ")"]]], [[["(", ")", "("]]]]
 + [[pgood(ri(2, 10), ri(2, 10))] for _ in range(3)] + [[pgrid(ri(2, 10), ri(2, 10))] for _ in range(3)]
 + [[pgood(39, 40)], [pgrid(40, 39)], [[["("] * 40 for _ in range(20)] + [[")"] * 40 for _ in range(19)]]])

# ---------------- 2304 ----------------
def mpc(g, mc):
    m, n = len(g), len(g[0]); d = g[0][:]
    for i in range(1, m):
        d = [g[i][j] + min(d[k] + mc[g[i - 1][k]][j] for k in range(n)) for j in range(n)]
    return min(d)
def mpc_brute(g, mc):
    m, n = len(g), len(g[0]); best = INF
    for cols in product(range(n), repeat=m):
        s = sum(g[i][cols[i]] for i in range(m)) + sum(mc[g[i][cols[i]]][cols[i + 1]] for i in range(m - 1))
        best = min(best, s)
    return best
def mpc_gen(m, n, hi=100):
    v = list(range(m * n)); R.shuffle(v)
    return [[v[i * n:(i + 1) * n] for i in range(m)], [arr(n, 1, hi) for _ in range(m * n)]]
check(mpc, mpc_brute, lambda: mpc_gen(ri(2, 4), ri(1, 4)))
P(2304, "minPathCost", [["grid", "number[][]"], ["moveCost", "number[][]"]], "number",
"""`grid` is an `m × n` matrix holding each of the numbers `0, 1, …, m·n − 1` exactly once. You start at any cell of the top row and repeatedly step to any cell of the next row (any column) until you stand in the bottom row.

Stepping from a cell whose value is `v` to column `c` of the next row costs `moveCost[v][c]`. The cost of a walk is the sum of the values of all visited cells plus the costs of all steps. Return the minimum possible cost.

Constraints: 2 ≤ m, n ≤ 30, moveCost has m·n rows and n columns, 1 ≤ moveCost[v][c] ≤ 100.""", mpc,
 [[[[5, 3], [4, 0], [2, 1]], [[9, 8], [1, 5], [10, 12], [18, 6], [2, 4], [14, 3]]],
  [[[5, 1, 2], [4, 0, 3]], [[12, 10, 15], [20, 23, 8], [21, 7, 1], [8, 1, 13], [9, 10, 25], [5, 3, 2]]],
  [[[0, 1], [2, 3]], [[1, 1], [1, 1], [1, 1], [1, 1]]]]
 + [mpc_gen(ri(2, 6), ri(2, 6)) for _ in range(5)] + [mpc_gen(2, 30), mpc_gen(30, 2), mpc_gen(14, 14)])

# ---------------- 2328 ----------------
def incp(g):
    m, n = len(g), len(g[0])
    cells = sorted((g[i][j], i, j) for i in range(m) for j in range(n))
    dp = [[1] * n for _ in range(m)]
    for v, i, j in cells:
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n and g[a][b] < v: dp[i][j] += dp[a][b]
        dp[i][j] %= MOD
    return sum(map(sum, dp)) % MOD
def incp_brute(g):
    m, n = len(g), len(g[0])
    def cnt(i, j):
        t = 1
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n and g[a][b] > g[i][j]: t += cnt(a, b)
        return t
    return sum(cnt(i, j) for i in range(m) for j in range(n)) % MOD
check(incp, incp_brute, lambda: [grid(ri(1, 4), ri(1, 4), 1, 9)])
P(2328, "countPaths", [["grid", "number[][]"]], "number",
"""From a cell of `grid` you may move to any of its four side neighbours. A path is *increasing* if every cell on it holds a strictly larger value than the cell before it.

Count all increasing paths, where a path may start and end at any cells and a single cell is a path of length 1. Two paths are different if their sequences of visited cells differ. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ rows, cols, rows·cols ≤ 2500, 1 ≤ grid[i][j] ≤ 10⁵.""", incp,
 [[[[1, 1], [3, 4]]], [[[1], [2]]], [[[5]]], [[[7, 7, 7], [7, 7, 7]]], [[[1, 2, 3, 4, 5]]]]
 + [[grid(ri(1, 8), ri(1, 8), 1, 20)] for _ in range(4)]
 + [[[[i * 50 + (j if i % 2 == 0 else 49 - j) + 1 for j in range(50)] for i in range(50)]], [[[i + j + 1 for j in range(50)] for i in range(50)]], [grid(40, 40, 1, 100000)]])

# ---------------- 2435 ----------------
def divk(g, k):
    m, n = len(g), len(g[0]); prev = [[0] * k for _ in range(n)]
    for i in range(m):
        cur = [None] * n
        for j in range(n):
            v = g[i][j] % k
            if i == 0 and j == 0:
                row = [0] * k; row[v] = 1
            else:
                up = prev[j]; lf = cur[j - 1] if j else [0] * k
                row = [0] * k
                for r in range(k):
                    row[(r + v) % k] = (up[r] + lf[r]) % MOD
            cur[j] = row
        prev = cur
    return prev[-1][0]
def divk_brute(g, k):
    return sum(1 for p in paths(len(g), len(g[0])) if sum(g[i][j] for i, j in p) % k == 0) % MOD
check(divk, divk_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 20), ri(1, 7)])
P(2435, "numberOfPaths", [["grid", "number[][]"], ["k", "number"]], "number",
"""Walk from the top-left to the bottom-right cell of `grid`, moving only right or down. Count the walks whose sum of visited values (both ends included) is divisible by `k`, and return the count modulo 10⁹ + 7.

Constraints: 1 ≤ rows, cols, rows·cols ≤ 1200, 0 ≤ grid[i][j] ≤ 100, 1 ≤ k ≤ 50.""", divk,
 [[[[5, 2, 4], [3, 0, 5], [0, 7, 2]], 3], [[[0, 0]], 5], [[[7, 3, 4, 9], [2, 3, 6, 2], [2, 3, 7, 0]], 1],
  [[[4]], 3], [[[6]], 3]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 100), ri(1, 10)] for _ in range(4)]
 + [[grid(30, 40, 0, 100), 50], [grid(40, 30, 0, 100), 37], [grid(1, 1200, 0, 100), 7]])

# ---------------- 2510 ----------------
def eq01(g):
    m, n = len(g), len(g[0]); L = m + n - 1
    if L % 2: return False
    lo = [[0] * n for _ in range(m)]; hi = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: a = b = 0
            elif i == 0: a, b = lo[i][j - 1], hi[i][j - 1]
            elif j == 0: a, b = lo[i - 1][j], hi[i - 1][j]
            else: a, b = min(lo[i - 1][j], lo[i][j - 1]), max(hi[i - 1][j], hi[i][j - 1])
            lo[i][j] = a + g[i][j]; hi[i][j] = b + g[i][j]
    return lo[-1][-1] <= L // 2 <= hi[-1][-1]
def eq01_brute(g):
    return any(2 * sum(g[i][j] for i, j in p) == len(p) for p in paths(len(g), len(g[0])))
check(eq01, eq01_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 1)], 400)
def bias(r, c, q): return [[1 if R.random() < q else 0 for _ in range(c)] for _ in range(r)]
P(2510, "isThereAPath", [["grid", "number[][]"]], "boolean",
"""`grid` contains only 0s and 1s. Walk from the top-left to the bottom-right cell moving only right or down. Return `true` if some walk visits exactly as many cells containing 0 as cells containing 1 (both ends included), and `false` otherwise.

Constraints: 2 ≤ rows, cols ≤ 60, grid[i][j] is 0 or 1.""", eq01,
 [[[[0, 1, 0, 0], [0, 1, 0, 0], [1, 0, 1, 0]]], [[[1, 1, 0], [0, 0, 1], [1, 0, 0]]], [[[0, 0], [0, 0], [0, 0]]],
  [[[1, 0], [0, 1]]], [[[0, 1, 1]] * 2]]
 + [[bias(ri(2, 10), ri(2, 10), R.choice([.2, .5, .8]))] for _ in range(5)]
 + [[bias(60, 59, .5)], [bias(59, 60, .3)], [bias(60, 59, .7)]])

# ---------------- 2556 ----------------
def disc(g):
    m, n = len(g), len(g[0])
    f = [[False] * n for _ in range(m)]; b = [[False] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if g[i][j]: f[i][j] = (i == 0 and j == 0) or (i > 0 and f[i - 1][j]) or (j > 0 and f[i][j - 1])
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if g[i][j]: b[i][j] = (i == m - 1 and j == n - 1) or (i < m - 1 and b[i + 1][j]) or (j < n - 1 and b[i][j + 1])
    if not f[-1][-1]: return True
    cnt = [0] * (m + n)
    for i in range(m):
        for j in range(n):
            if f[i][j] and b[i][j]: cnt[i + j] += 1
    return any(cnt[d] == 1 for d in range(1, m + n - 2))
def disc_brute(g):
    m, n = len(g), len(g[0])
    def conn(h):
        r = [[False] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                if h[i][j]: r[i][j] = (i == 0 and j == 0) or (i > 0 and r[i - 1][j]) or (j > 0 and r[i][j - 1])
        return r[-1][-1]
    if not conn(g): return True
    for i in range(m):
        for j in range(n):
            if (i, j) in ((0, 0), (m - 1, n - 1)): continue
            h = [row[:] for row in g]; h[i][j] ^= 1
            if not conn(h): return True
    return False
def dgen(r, c, q):
    g = bias(r, c, q); g[0][0] = g[-1][-1] = 1; return g
check(disc, disc_brute, lambda: [dgen(ri(1, 5), ri(1, 5), R.choice([.6, .8, .95]))], 500)
P(2556, "isPossibleToCutPath", [["grid", "number[][]"]], "boolean",
"""`grid` contains 0s and 1s, and its top-left and bottom-right cells are 1. You may move from a cell to the cell on its right or the cell below it, but only onto cells containing 1. The grid is *disconnected* if no such walk leads from the top-left to the bottom-right cell.

You may flip at most one cell (0 to 1 or 1 to 0), but not the top-left or bottom-right cell. Return `true` if you can make the grid disconnected (or it already is), and `false` otherwise.

Constraints: 1 ≤ rows, cols ≤ 60, 2 ≤ rows·cols, grid[0][0] = grid[rows−1][cols−1] = 1.""", disc,
 [[[[1, 1, 1], [1, 0, 0], [1, 1, 1]]], [[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[[1, 1]]],
  [[[1, 0], [0, 1]]], [[[1, 1], [1, 1]]], [[[1, 1, 1, 1]]]]
 + [[dgen(ri(2, 8), ri(2, 8), R.choice([.7, .85, .95]))] for _ in range(4)]
 + [[[[1] * 60 for _ in range(60)]], [dgen(60, 50, .97)], [dgen(50, 60, .99)]])

# ---------------- 2617 ----------------
def mvc(g):
    m, n = len(g), len(g[0])
    rowh = [[] for _ in range(m)]; colh = [[] for _ in range(n)]
    d = None
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: d = 1
            else:
                d = INF
                h = rowh[i]
                while h and h[0][1] < j: heapq.heappop(h)
                if h: d = h[0][0] + 1
                h = colh[j]
                while h and h[0][1] < i: heapq.heappop(h)
                if h: d = min(d, h[0][0] + 1)
            if d < INF and g[i][j]:
                heapq.heappush(rowh[i], (d, j + g[i][j]))
                heapq.heappush(colh[j], (d, i + g[i][j]))
    return d if d < INF else -1
def mvc_brute(g):
    m, n = len(g), len(g[0]); dist = {(0, 0): 1}; q = deque([(0, 0)])
    while q:
        i, j = q.popleft()
        for k in range(1, g[i][j] + 1):
            for a, b in ((i, j + k), (i + k, j)):
                if a < m and b < n and (a, b) not in dist: dist[(a, b)] = dist[(i, j)] + 1; q.append((a, b))
    return dist.get((m - 1, n - 1), -1)
def mvgen(r, c, hi=None):
    hi = min(r * c - 1, hi if hi is not None else 4)
    g = grid(r, c, 0, hi); g[-1][-1] = 0
    for i in range(r):
        for j in range(c):
            if R.random() < .3: g[i][j] = 0
    g[-1][-1] = 0; return g
check(mvc, mvc_brute, lambda: [mvgen(ri(1, 6), ri(1, 6))], 500)
P(2617, "minimumVisitedCells", [["grid", "number[][]"]], "number",
"""You start in the top-left cell of the `m × n` matrix `grid`. From cell `(i, j)` you may jump:
- right, to any cell `(i, k)` with `j < k ≤ j + grid[i][j]`, or
- down, to any cell `(k, j)` with `i < k ≤ i + grid[i][j]`.

Return the minimum number of cells you visit (start and end included) to reach the bottom-right cell, or `-1` if it cannot be reached.

Constraints: 1 ≤ m, n, m·n ≤ 4000, 0 ≤ grid[i][j] < m·n, grid[m−1][n−1] = 0.""", mvc,
 [[[[3, 4, 2, 1], [4, 2, 3, 1], [2, 1, 0, 0], [2, 4, 0, 0]]], [[[2, 1, 0], [1, 0, 0]]], [[[2, 0, 1], [0, 0, 0]]],
  [[[0]]], [[[0, 0]]], [[[1, 1, 1, 1, 0]]]]
 + [[mvgen(ri(2, 10), ri(2, 10), 6)] for _ in range(4)]
 + [[mvgen(60, 60, 3)], [[[1] * 63 for _ in range(63)]], [mvgen(2, 2000, 40)], [mvgen(50, 80, 80)]])

# ---------------- 2684 ----------------
def maxmoves(g):
    m, n = len(g), len(g[0]); d = [0] * m
    for j in range(n - 2, -1, -1):
        d = [max([d[a] + 1 for a in (i - 1, i, i + 1) if 0 <= a < m and g[a][j + 1] > g[i][j]] or [0]) for i in range(m)]
    return max(d)
def mm_brute(g):
    m, n = len(g), len(g[0])
    def go(i, j):
        return max([1 + go(a, j + 1) for a in (i - 1, i, i + 1) if 0 <= a < m and j + 1 < n and g[a][j + 1] > g[i][j]] or [0])
    return max(go(i, 0) for i in range(m))
check(maxmoves, mm_brute, lambda: [grid(ri(2, 6), ri(2, 6), 1, 12)])
P(2684, "maxMoves", [["grid", "number[][]"]], "number",
"""You start at any cell in the first column of `grid`. From `(r, c)` you may move to `(r − 1, c + 1)`, `(r, c + 1)` or `(r + 1, c + 1)`, provided that cell exists and holds a strictly larger value than your current cell. Return the largest number of moves you can make.

Constraints: 2 ≤ rows, cols ≤ 100, 1 ≤ grid[i][j] ≤ 10⁶.""", maxmoves,
 [[[[2, 4, 3, 5], [5, 4, 9, 3], [3, 4, 2, 11], [10, 9, 13, 15]]], [[[3, 2, 4], [2, 1, 9], [1, 1, 7]]], [[[1, 2], [5, 1]]],
  [[[5, 5], [5, 5]]], [[[1, 2, 3, 4, 5, 6], [9, 9, 9, 9, 9, 9]]]]
 + [[grid(ri(2, 10), ri(2, 10), 1, 30)] for _ in range(4)]
 + [[[[i + 3 * j + R.randint(0, 2) for j in range(100)] for i in range(20)]], [grid(20, 100, 1, 1000000)], [[[j + 1 for j in range(100)] for _ in range(15)]]])

# ---------------- 2713 ----------------
def maxinc(g):
    m, n = len(g), len(g[0])
    by = defaultdict(list)
    for i in range(m):
        for j in range(n): by[g[i][j]].append((i, j))
    rb = [0] * m; cb = [0] * n; best = 0
    for v in sorted(by):
        upd = [(i, j, max(rb[i], cb[j]) + 1) for i, j in by[v]]
        for i, j, x in upd:
            rb[i] = max(rb[i], x); cb[j] = max(cb[j], x); best = max(best, x)
    return best
def maxinc_brute(g):
    m, n = len(g), len(g[0])
    @lru_cache(None)
    def go(i, j):
        r = 1
        for b in range(n):
            if g[i][b] > g[i][j]: r = max(r, 1 + go(i, b))
        for a in range(m):
            if g[a][j] > g[i][j]: r = max(r, 1 + go(a, j))
        return r
    return max(go(i, j) for i in range(m) for j in range(n))
check(maxinc, maxinc_brute, lambda: [grid(ri(1, 5), ri(1, 5), -5, 5)])
P(2713, "maxIncreasingCells", [["mat", "number[][]"]], "number",
"""Pick any starting cell of `mat`. From a cell you may jump to any other cell in the same row or the same column, as long as its value is strictly larger than the current one. Return the largest number of cells you can visit (the starting cell counts).

Constraints: 1 ≤ rows, cols, rows·cols ≤ 4000, −10⁵ ≤ mat[i][j] ≤ 10⁵.""", maxinc,
 [[[[3, 1], [3, 4]]], [[[1, 1], [1, 1]]], [[[3, 1, 6], [-9, 5, 7]]], [[[42]]], [[[1, 2, 3, 4, 5, 6, 7]]]]
 + [[grid(ri(1, 10), ri(1, 10), -10, 10)] for _ in range(4)]
 + [[grid(45, 45, -100000, 100000)], [grid(50, 50, 1, 30)], [[[i * 60 + j for j in range(60)] for i in range(40)]]])

# ---------------- 3148 ----------------
def mds(g):
    m, n = len(g), len(g[0]); pm = [[INF] * n for _ in range(m)]; best = -INF
    for i in range(m):
        for j in range(n):
            p = min(pm[i - 1][j] if i else INF, pm[i][j - 1] if j else INF)
            if p < INF: best = max(best, g[i][j] - p)
            pm[i][j] = min(p, g[i][j])
    return best
def mds_brute(g):
    m, n = len(g), len(g[0]); cells = [(i, j) for i in range(m) for j in range(n)]
    @lru_cache(None)
    def go(i, j):
        r = -INF
        for a, b in cells:
            if a >= i and b >= j and (a, b) != (i, j) and (a == i or b == j):
                r = max(r, g[a][b] - g[i][j] + max(0, go(a, b)))
        return r
    return max(go(i, j) for i, j in cells)
check(mds, mds_brute, lambda: (lambda r: [grid(r, ri(1 if r > 1 else 2, 5), 1, 20)])(ri(1, 5)))
P(3148, "maxScore", [["grid", "number[][]"]], "number",
"""From a cell of `grid` you may move to any cell strictly below it in the same column or strictly to its right in the same row (not necessarily adjacent). Moving from a cell with value `a` to a cell with value `b` scores `b − a`.

Choose any starting cell and make at least one move. Return the largest possible total score.

Constraints: 1 ≤ rows, cols ≤ 120, 2 ≤ rows·cols, 1 ≤ grid[i][j] ≤ 10⁵.""", mds,
 [[[[9, 5, 7, 3], [8, 9, 6, 1], [6, 7, 14, 3], [2, 5, 3, 1]]], [[[4, 3, 2], [3, 2, 1]]], [[[1, 9]]],
  [[[5], [5]]], [[[7, 7], [7, 7]]]]
 + [[grid(ri(1, 10), ri(2, 10), 1, 50)] for _ in range(4)]
 + [[grid(50, 50, 1, 100000)], [[[100000 - i * 120 - j for j in range(60)] for i in range(50)]]])

# ---------------- 3225 ----------------
def gridops(g):
    n = len(g)
    if n == 1: return 0
    cols = [[0] * n] + [[g[i][j] for i in range(n)] for j in range(n)] + [[0] * n]
    P_ = [list(accumulate(c, initial=0)) for c in cols]
    NEG = -INF; H = n + 1
    # f[a][b]: best total for columns before the current one; a = height of previous column, b = height of current
    f = [[NEG] * H for _ in range(H)]
    for b in range(H): f[0][b] = 0
    for j in range(1, n + 1):  # current column index in padded array
        pj = P_[j]; nf = [[NEG] * H for _ in range(H)]
        nxt = range(H) if j < n else [0]
        for b in range(H):
            col = [f[a][b] for a in range(H)]
            pre = list(accumulate(col, max))
            gain = [max(0, pj[x] - pj[b]) for x in range(H)]
            suf = [NEG] * (H + 1)
            for a in range(H - 1, -1, -1): suf[a] = max(suf[a + 1], col[a] + gain[a])
            for c in nxt:
                v = max(pre[c] + gain[c], suf[c + 1])
                if v > nf[b][c]: nf[b][c] = v
        f = nf
    return max(f[b][0] for b in range(H))
def gridops_brute(g):
    n = len(g); best = 0
    for hs in product(range(n + 1), repeat=n):
        s = 0
        for j in range(n):
            for i in range(n):
                if i >= hs[j] and ((j and hs[j - 1] > i) or (j + 1 < n and hs[j + 1] > i)): s += g[i][j]
        best = max(best, s)
    return best
check(gridops, gridops_brute, lambda: (lambda n: [grid(n, n, 0, 9)])(ri(1, 4)), 300)
P(3225, "maximumScore", [["grid", "number[][]"]], "number",
"""`grid` is an `n × n` matrix whose cells all start white. In one operation you pick a cell `(i, j)` and paint black every cell of column `j` from row 0 down to row `i`. You may perform any number of operations.

Afterwards, the score is the sum of `grid[i][j]` over all cells `(i, j)` that are white and have a black cell directly to their left or right. Return the largest score you can obtain.

Constraints: 1 ≤ n ≤ 45, 0 ≤ grid[i][j] ≤ 10⁹.""", gridops,
 [[[[0, 0, 0, 0, 0], [0, 0, 3, 0, 0], [0, 1, 0, 0, 0], [5, 0, 0, 3, 0], [0, 0, 0, 0, 2]]], [[[10, 9, 0, 0, 15], [7, 1, 0, 8, 0], [5, 20, 0, 11, 0], [0, 0, 0, 1, 2], [8, 12, 1, 10, 3]]], [[[1, 2], [3, 4]]],
  [[[7]]], [[[0, 0], [0, 0]]], [[[5] * 3 for _ in range(3)]]]
 + [[grid(n, n, 0, 20)] for n in (4, 6, 8)] + [[grid(12, 12, 0, 10**9)], [grid(45, 45, 0, 99)]])

# ---------------- 3256 / 3257 ----------------
def rooks(b):
    m, n = len(b), len(b[0])
    S = []
    for i in range(m):
        S += [(b[i][j], i, j) for j in sorted(range(n), key=lambda j: -b[i][j])[:3]]
    byc = defaultdict(list)
    for c in S: byc[c[2]].append(c)
    S = []
    for v in byc.values(): S += sorted(v, reverse=True)[:3]
    def go(k, S):
        if k == 0: return 0
        t = max(S); best = -INF
        for c in S:
            if c[1] == t[1] or c[2] == t[2]:
                best = max(best, c[0] + go(k - 1, [d for d in S if d[1] != c[1] and d[2] != c[2]]))
        return best
    return go(3, S)
def rooks_brute(b):
    m, n = len(b), len(b[0]); cells = [(i, j) for i in range(m) for j in range(n)]; best = -INF
    for x, y, z in combinations(cells, 3):
        if len({x[0], y[0], z[0]}) == 3 and len({x[1], y[1], z[1]}) == 3:
            best = max(best, b[x[0]][x[1]] + b[y[0]][y[1]] + b[z[0]][z[1]])
    return best
check(rooks, rooks_brute, lambda: [grid(ri(3, 5), ri(3, 5), -9, 9)], 300)
check(rooks, rooks_brute, lambda: [grid(ri(3, 5), ri(3, 5), 0, 3)], 200)
RK = """Place three rooks on the `m × n` board `board` so that no two share a row or a column (so no rook attacks another). Return the largest possible sum of the values of the three cells they occupy.

"""
RX = [[[[-3, 1, 1, 1], [-3, 1, -3, 1], [-3, 2, 1, 1]]], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]]]
P(3256, "maximumValueSum", [["board", "number[][]"]], "number", RK +
"""Constraints: 3 ≤ m, n ≤ 30, −10⁹ ≤ board[i][j] ≤ 10⁹.""", rooks,
 RX + [[[[-5] * 3 for _ in range(3)]], [[[9, 9, 9, 9], [0, 0, 0, 0], [0, 0, 0, 0]]]]
 + [[grid(ri(3, 6), ri(3, 6), -20, 20)] for _ in range(3)] + [[grid(30, 30, -10**9, 10**9)], [grid(25, 30, -50, 50)]])
P(3257, "maximumValueSum", [["board", "number[][]"]], "number", RK +
"""Constraints: 3 ≤ m, n ≤ 120, −10⁹ ≤ board[i][j] ≤ 10⁹.""", rooks,
 RX + [[[[100, 0, 0], [100, 0, 0], [100, 0, 0]]], [[[-1, -2, -3, -4], [-5, -6, -7, -8], [-9, -10, -11, -12]]]]
 + [[grid(ri(3, 6), ri(3, 6), -20, 20)] for _ in range(3)] + [[grid(120, 30, 0, 99)], [grid(30, 120, -99, 99)], [grid(60, 60, 0, 9)]])

# ---------------- 3363 ----------------
def fruits(f):
    n = len(f); tot = sum(f[i][i] for i in range(n))
    def side(g):
        # child from (0, n-1) moving down one row each step
        d = [-INF] * n; d[n - 1] = 0
        for i in range(1, n):
            nd = [-INF] * n
            for j in range(n):
                if j < i: continue
                best = max(d[k] for k in (j - 1, j, j + 1) if 0 <= k < n)
                if best > -INF: nd[j] = best + (g[i][j] if i != j else 0)
            d = nd
        return d[n - 1] + (g[0][n - 1] if n > 1 else 0)
    return tot + side(f) + side([list(r) for r in zip(*f)]) if n > 1 else tot
def fruits_brute(f):
    n = len(f)
    def walks(s, steps):
        out = []
        def go(p, k):
            if k == n - 1:
                if p[-1] == (n - 1, n - 1): out.append(set(p))
                return
            i, j = p[-1]
            for di, dj in steps:
                a, b = i + di, j + dj
                if 0 <= a < n and 0 <= b < n: go(p + [(a, b)], k + 1)
        go([s], 0); return out
    A = walks((0, 0), [(1, 1), (1, 0), (0, 1)])
    B = walks((0, n - 1), [(1, -1), (1, 0), (1, 1)])
    C = walks((n - 1, 0), [(-1, 1), (0, 1), (1, 1)])
    return max(sum(f[i][j] for i, j in a | b | c) for a in A for b in B for c in C)
check(fruits, fruits_brute, lambda: (lambda n: [grid(n, n, 0, 9)])(ri(2, 5)), 100)
P(3363, "maxCollectedFruits", [["fruits", "number[][]"]], "number",
"""An `n × n` grid of rooms holds `fruits[i][j]` fruit in room `(i, j)`. Three children start in the corners `(0, 0)`, `(0, n − 1)` and `(n − 1, 0)`, and each makes exactly `n − 1` moves, after which all three must be in room `(n − 1, n − 1)`. The allowed moves are:
- child from `(0, 0)`: from `(i, j)` to `(i + 1, j + 1)`, `(i + 1, j)` or `(i, j + 1)`;
- child from `(0, n − 1)`: from `(i, j)` to `(i + 1, j − 1)`, `(i + 1, j)` or `(i + 1, j + 1)`;
- child from `(n − 1, 0)`: from `(i, j)` to `(i − 1, j + 1)`, `(i, j + 1)` or `(i + 1, j + 1)`.

Moves must stay inside the grid. Every room any child visits (including the starting rooms) is emptied, and the fruit of a room is collected only once even if several children enter it. Return the largest total amount of fruit collected.

Constraints: 2 ≤ n ≤ 100, 0 ≤ fruits[i][j] ≤ 1000.""", fruits,
 [[[[1, 2, 3, 4], [5, 6, 8, 7], [9, 10, 11, 12], [13, 14, 15, 16]]], [[[1, 1], [1, 1]]], [[[0, 5, 0], [0, 0, 9], [7, 0, 1]]],
  [[[0, 0], [0, 0]]], [[[3] * 5 for _ in range(5)]]]
 + [[grid(n, n, 0, 1000)] for n in (3, 6, 9, 15)] + [[grid(100, 100, 0, 9)], [grid(60, 60, 0, 1000)]])

# ---------------- 3393 ----------------
def xorp(g, k):
    m, n = len(g), len(g[0]); prev = [[0] * 16 for _ in range(n)]
    for i in range(m):
        cur = []
        for j in range(n):
            v = g[i][j]; row = [0] * 16
            if i == 0 and j == 0: row[v] = 1
            else:
                up = prev[j] if i else [0] * 16; lf = cur[j - 1] if j else [0] * 16
                for x in range(16): row[x ^ v] = (up[x] + lf[x]) % MOD
            cur.append(row)
        prev = cur
    return prev[-1][k]
def xorp_brute(g, k):
    return sum(1 for p in paths(len(g), len(g[0])) if reduce(lambda a, c: a ^ g[c[0]][c[1]], p, 0) == k) % MOD
check(xorp, xorp_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 15), ri(0, 15)])
P(3393, "countPathsWithXorValue", [["grid", "number[][]"], ["k", "number"]], "number",
"""Walk from the top-left to the bottom-right cell of `grid`, moving only right or down. Count the walks for which the bitwise XOR of all visited values (both ends included) equals `k`, and return the count modulo 10⁹ + 7.

Constraints: 1 ≤ rows, cols ≤ 60, 0 ≤ grid[i][j] < 16, 0 ≤ k < 16.""", xorp,
 [[[[2, 1, 5], [7, 10, 0], [12, 6, 4]], 11], [[[1, 3, 3, 3], [0, 3, 3, 2], [3, 0, 1, 1]], 2], [[[1, 1, 1, 2], [3, 0, 3, 2], [3, 0, 2, 2]], 10],
  [[[5]], 5], [[[5]], 4]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 15), ri(0, 15)] for _ in range(4)]
 + [[grid(40, 45, 0, 15), 7], [grid(1, 60, 0, 15), 0], [grid(45, 40, 0, 3), 3]])

# ---------------- 3418 ----------------
def robot(c):
    m, n = len(c), len(c[0]); prev = None
    for i in range(m):
        cur = []
        for j in range(n):
            v = c[i][j]
            if i == 0 and j == 0: src = [0, 0, 0]
            else:
                a = prev[j] if i else [-INF] * 3; b = cur[j - 1] if j else [-INF] * 3
                src = [max(x, y) for x, y in zip(a, b)]
            row = [src[t] + v for t in range(3)]
            if v < 0:
                for t in range(1, 3): row[t] = max(row[t], src[t - 1])
            cur.append(row)
        prev = cur
    return max(prev[-1])
def robot_brute(c):
    best = -INF
    for p in paths(len(c), len(c[0])):
        vs = sorted(c[i][j] for i, j in p)
        best = max(best, sum(vs) - sum(x for x in vs[:2] if x < 0))
    return best
check(robot, robot_brute, lambda: [grid(ri(1, 5), ri(1, 5), -9, 9)])
P(3418, "maximumAmount", [["coins", "number[][]"]], "number",
"""A robot walks from the top-left to the bottom-right cell of `coins`, moving only right or down. On every visited cell (both ends included) with `coins[i][j] ≥ 0` it gains that many coins; on a cell with `coins[i][j] < 0` a robber takes `|coins[i][j]|` coins from it.

The robot may neutralize the robbers on at most 2 cells of its walk, so those cells take nothing. Return the largest final amount of coins (it may be negative).

Constraints: 1 ≤ rows, cols ≤ 120, −1000 ≤ coins[i][j] ≤ 1000.""", robot,
 [[[[0, 1, -1], [1, -2, 3], [2, -3, 4]]], [[[10, 10, 10], [10, 10, 10]]], [[[-5, -4, -9]]],
  [[[-7]]], [[[-1, -2], [-3, -4]]]]
 + [[grid(ri(1, 8), ri(1, 8), -20, 20)] for _ in range(4)]
 + [[grid(50, 60, -1000, 1000)], [grid(1, 120, -1000, 100)], [grid(40, 40, -1000, 200)]])

# ---------------- 3459 ----------------
DIRS = [(1, 1), (1, -1), (-1, -1), (-1, 1)]  # each next one is a clockwise turn
def vdiag(g):
    m, n = len(g), len(g[0])
    # h[t][d][i][j]: longest run starting at (i,j) (which must hold 2 then alternate 0,2,...) going in d; t=1 means a turn is still allowed
    memo = {}
    def h(t, d, i, j, want):
        if not (0 <= i < m and 0 <= j < n) or g[i][j] != want: return 0
        key = (t, d, i, j)
        if key in memo: return memo[key]
        w = 2 - want
        di, dj = DIRS[d]; r = 1 + h(t, d, i + di, j + dj, w)
        if t:
            e = (d + 1) % 4; ei, ej = DIRS[e]
            r = max(r, 1 + h(0, e, i + ei, j + ej, w))
        memo[key] = r; return r
    best = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] == 1:
                for d in range(4):
                    di, dj = DIRS[d]
                    best = max(best, 1 + h(1, d, i + di, j + dj, 2))
    return best
def vdiag_brute(g):
    m, n = len(g), len(g[0]); best = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] != 1: continue
            for d in range(4):
                for turn in range(0, m + n + 1):  # number of cells before turning (turn=0 means never)
                    a, b, k, dd, L = i, j, 0, d, 1
                    while True:
                        if turn and L == turn: dd = (d + 1) % 4
                        a += DIRS[dd][0]; b += DIRS[dd][1]
                        want = 2 if L % 2 == 1 else 0
                        if not (0 <= a < m and 0 <= b < n) or g[a][b] != want: break
                        L += 1
                    best = max(best, L)
    return best
check(vdiag, vdiag_brute, lambda: [[[R.choice([0, 2, 2, 0, 1]) for _ in range(c)] for _ in range(r)] for r, c in [(ri(1, 6), ri(1, 6))]], 400)
def vgen(r, c):
    return [[R.choice([0, 2]) if (i + j) % 2 else R.choice([0, 2, 2, 2, 1]) for j in range(c)] for i in range(r)]
P(3459, "lenOfVDiagonal", [["grid", "number[][]"]], "number",
"""`grid` contains only 0, 1 and 2. A *V-shaped diagonal segment* is a sequence of cells whose values are `1, 2, 0, 2, 0, …` (a 1 followed by alternating 2s and 0s). It starts at a cell with value 1 and moves step by step along one of the four diagonal directions; at most once along the way it may turn 90 degrees clockwise onto another diagonal direction (down-right → down-left → up-left → up-right → down-right) and continue from the cell where it turned.

Return the length (number of cells) of the longest V-shaped diagonal segment, or 0 if the grid has no 1.

Constraints: 1 ≤ rows, cols ≤ 50, grid[i][j] ∈ {0, 1, 2}.""", vdiag,
 [[[[2, 2, 1, 2, 2], [2, 0, 2, 2, 0], [2, 0, 1, 1, 0], [1, 0, 2, 2, 2], [2, 0, 0, 2, 2]]], [[[1, 2, 2, 2, 2], [2, 2, 2, 2, 0], [2, 0, 0, 0, 0], [0, 0, 2, 2, 2], [2, 0, 0, 2, 0]]], [[[1]]],
  [[[0, 2], [2, 0]]], [[[1, 2], [2, 0]]], [[[1, 0, 0, 0], [0, 2, 0, 0], [0, 0, 0, 0], [0, 2, 0, 2]]]]
 + [[vgen(ri(2, 9), ri(2, 9))] for _ in range(4)]
 + [[vgen(50, 50)], [[[(1 if (i, j) == (0, 0) else (2 if (i + j) % 4 == 2 else 0)) for j in range(50)] for i in range(50)]], [vgen(40, 50)]])

# ---------------- 3603 ----------------
def altdir(m, n, w):
    d = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: d[0][0] = 1; continue
            p = min(d[i - 1][j] if i else INF, d[i][j - 1] if j else INF)
            d[i][j] = p + (i + 1) * (j + 1) + (w[i][j] if (i, j) != (m - 1, n - 1) else 0)
    return d[-1][-1]
def altdir_brute(m, n, w):
    best = INF
    for p in paths(m, n):
        s = 1
        for k in range(1, len(p)):
            i, j = p[k]; s += (i + 1) * (j + 1)
            if k < len(p) - 1: s += w[i][j]
        best = min(best, s)
    return best
check(altdir, altdir_brute, lambda: (lambda m, n: [m, n, grid(m, n, 1, 20)])(ri(1, 5), ri(1, 5)))
P(3603, "minCost", [["m", "number"], ["n", "number"], ["waitCost", "number[][]"]], "number",
"""You walk on an `m × n` grid. Entering cell `(i, j)` costs `(i + 1) · (j + 1)`. At second 1 you are placed on `(0, 0)` and pay its entry cost. After that, seconds alternate:
- at every even second you must move one cell right or down, paying the entry cost of the new cell;
- at every odd second (from second 3 on) you must stay where you are, paying `waitCost[i][j]` for your current cell `(i, j)`.

You stop as soon as you arrive at `(m − 1, n − 1)`. Return the minimum total cost to get there.

Constraints: 1 ≤ m, n ≤ 60, 1 ≤ waitCost[i][j] ≤ 10⁵.""", altdir,
 [[1, 2, [[1, 2]]], [2, 2, [[3, 5], [2, 4]]], [2, 3, [[6, 1, 4], [3, 2, 5]]], [1, 1, [[7]]], [3, 1, [[1], [9], [1]]]]
 + [(lambda a, b: [a, b, grid(a, b, 1, 100)])(ri(1, 8), ri(1, 8)) for _ in range(4)]
 + [[60, 50, grid(60, 50, 1, 100000)], [1, 60, grid(1, 60, 1, 1000)], [50, 60, grid(50, 60, 1, 5)]])

# ---------------- 3651 ----------------
def tele(g, k):
    m, n = len(g), len(g[0])
    cells = sorted(((g[i][j], i, j) for i in range(m) for j in range(n)), reverse=True)
    prev = None
    for t in range(k + 1):
        d = [[INF] * n for _ in range(m)]
        if t == 0: d[0][0] = 0
        else:
            # teleport: from any cell with value >= target value, free
            best = INF; idx = 0
            while idx < len(cells):
                v = cells[idx][0]; jdx = idx
                while jdx < len(cells) and cells[jdx][0] == v:
                    best = min(best, prev[cells[jdx][1]][cells[jdx][2]]); jdx += 1
                for x in range(idx, jdx): d[cells[x][1]][cells[x][2]] = best
                idx = jdx
        for i in range(m):
            for j in range(n):
                if i: d[i][j] = min(d[i][j], d[i - 1][j] + g[i][j])
                if j: d[i][j] = min(d[i][j], d[i][j - 1] + g[i][j])
        prev = d
    return prev[-1][-1]
def tele_brute(g, k):
    m, n = len(g), len(g[0]); dist = {(0, 0, 0): 0}; pq = [(0, 0, 0, 0)]
    while pq:
        c, i, j, u = heapq.heappop(pq)
        if dist.get((i, j, u)) != c: continue
        if (i, j) == (m - 1, n - 1): return c
        nb = [(i + 1, j, u, c + g[i + 1][j]) if i + 1 < m else None, (i, j + 1, u, c + g[i][j + 1]) if j + 1 < n else None]
        if u < k: nb += [(a, b, u + 1, c) for a in range(m) for b in range(n) if g[a][b] <= g[i][j]]
        for x in nb:
            if x and x[3] < dist.get(x[:3], INF): dist[x[:3]] = x[3]; heapq.heappush(pq, (x[3], x[0], x[1], x[2]))
check(tele, tele_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 12), ri(0, 3)])
P(3651, "minCost", [["grid", "number[][]"], ["k", "number"]], "number",
"""You start at the top-left cell of `grid` and want to reach the bottom-right cell, starting with cost 0. Two kinds of moves exist:
- a normal move goes one cell right or down and costs the value of the cell you move into;
- a teleport goes from your cell `(i, j)` to any cell `(x, y)` with `grid[x][y] ≤ grid[i][j]` and costs nothing. You may teleport at most `k` times.

Return the minimum total cost to reach the bottom-right cell.

Constraints: 1 ≤ rows, cols ≤ 50, 0 ≤ grid[i][j] ≤ 10⁴, 0 ≤ k ≤ 10.""", tele,
 [[[[1, 3, 3], [2, 5, 4], [4, 3, 5]], 2], [[[1, 2], [2, 3], [3, 4]], 1], [[[4, 1], [9, 2]], 0], [[[6]], 3], [[[0, 0], [0, 0]], 1]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 20), ri(0, 3)] for _ in range(4)]
 + [[grid(50, 50, 0, 10000), 10], [grid(40, 50, 0, 50), 3], [[[(i + j) * 100 for j in range(45)] for i in range(45)], 10]])

# ---------------- 3665 ----------------
def mirror(g):
    m, n = len(g), len(g[0])
    dp = [[[0, 0] for _ in range(n)] for _ in range(m)]  # [arriving moving right, arriving moving down]
    dp[0][0][0] = 1
    for i in range(m):
        for j in range(n):
            r, d = dp[i][j]
            if g[i][j] == 1:
                if r and i + 1 < m: dp[i + 1][j][1] = (dp[i + 1][j][1] + r) % MOD
                if d and j + 1 < n: dp[i][j + 1][0] = (dp[i][j + 1][0] + d) % MOD
            else:
                t = (r + d) % MOD
                if j + 1 < n: dp[i][j + 1][0] = (dp[i][j + 1][0] + t) % MOD
                if i + 1 < m: dp[i + 1][j][1] = (dp[i + 1][j][1] + t) % MOD
    return sum(dp[-1][-1]) % MOD
def mirror_brute(g):
    m, n = len(g), len(g[0])
    def land(i, j, di, dj):
        while True:
            i += di; j += dj
            if not (i < m and j < n): return None
            if g[i][j] == 0: return (i, j)
            di, dj = dj, di
    def cnt(i, j):
        if (i, j) == (m - 1, n - 1): return 1
        s = 0
        for di, dj in ((0, 1), (1, 0)):
            x = land(i, j, di, dj)
            if x: s += cnt(*x)
        return s
    return cnt(0, 0) % MOD
def mgen(r, c, q):
    g = bias(r, c, q); g[0][0] = g[-1][-1] = 0; return g
check(mirror, mirror_brute, lambda: [mgen(ri(1, 6), ri(1, 6), R.choice([.2, .4, .6]))], 400)
P(3665, "uniquePaths", [["grid", "number[][]"]], "number",
"""A robot starts at the top-left cell of `grid` and wants to reach the bottom-right cell. Cells hold 0 (empty) or 1 (mirror); both corner cells are empty. On each step the robot chooses to move right or down.

The robot never stops on a mirror. If it moves right into a mirror, it is deflected and continues downward into the cell below that mirror; if it moves down into a mirror, it is deflected and continues rightward into the cell to the right of that mirror. Deflections repeat as long as it keeps entering mirrors, and the step ends when it reaches an empty cell. A step that would leave the grid is not allowed.

Count the different sequences of choices that bring the robot to the bottom-right cell, modulo 10⁹ + 7.

Constraints: 1 ≤ rows, cols ≤ 60, grid[i][j] is 0 or 1, grid[0][0] = grid[rows−1][cols−1] = 0.""", mirror,
 [[[[0, 1, 0], [0, 0, 1], [1, 0, 0]]], [[[0, 0], [0, 0]]], [[[0, 1, 1], [1, 1, 0]]], [[[0]]], [[[0, 1, 0]]], [[[0], [1], [0]]]]
 + [[mgen(ri(2, 8), ri(2, 8), R.choice([.2, .4]))] for _ in range(4)]
 + [[mgen(60, 60, .3)], [mgen(55, 60, .05)], [[[0] * 40 for _ in range(40)]]])

# ---------------- 3742 ----------------
def mpscore(g, k):
    m, n = len(g), len(g[0]); K = min(k, m + n - 1)
    NEG = -1; prev = None
    for i in range(m):
        cur = []
        for j in range(n):
            v = g[i][j]; c = 1 if v else 0
            if i == 0 and j == 0: src = [0] + [NEG] * K
            else:
                a = prev[j] if i else [NEG] * (K + 1); b = cur[j - 1] if j else [NEG] * (K + 1)
                src = [max(x, y) for x, y in zip(a, b)]
            row = [NEG] * (K + 1)
            for t in range(K + 1 - c):
                if src[t] >= 0: row[t + c] = src[t] + v
            cur.append(row)
        prev = cur
    return max(prev[-1])
def mpscore_brute(g, k):
    best = -1
    for p in paths(len(g), len(g[0])):
        if sum(1 for i, j in p if g[i][j]) <= k: best = max(best, sum(g[i][j] for i, j in p))
    return best
check(mpscore, mpscore_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 2), ri(0, 6)])
P(3742, "maxPathScore", [["grid", "number[][]"], ["k", "number"]], "number",
"""Walk from the top-left to the bottom-right cell of `grid`, moving only right or down. Every cell holds 0, 1 or 2. Each visited cell (both ends included) adds to your score and cost:
- a 0 adds 0 to the score and 0 to the cost,
- a 1 adds 1 to the score and 1 to the cost,
- a 2 adds 2 to the score and 1 to the cost.

Return the largest score of a walk whose total cost is at most `k`, or `-1` if every walk costs more than `k`.

Constraints: 1 ≤ rows, cols ≤ 80, grid[i][j] ∈ {0, 1, 2}, 0 ≤ k ≤ 1000.""", mpscore,
 [[[[0, 1], [2, 0]], 1], [[[0, 1], [1, 2]], 1], [[[2, 2, 2], [2, 2, 2]], 10], [[[0]], 0], [[[1]], 0]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 2), ri(0, 10)] for _ in range(4)]
 + [[grid(40, 40, 0, 2), 40], [grid(30, 30, 0, 2), 1000], [[[R.choice([0, 0, 1, 2]) for _ in range(80)] for _ in range(10)], 30]])

# ---------------- 3882 ----------------
def minxor(g):
    m, n = len(g), len(g[0]); prev = None
    for i in range(m):
        cur = []
        for j in range(n):
            v = g[i][j]
            if i == 0 and j == 0: s = {v}
            else:
                src = (prev[j] if i else set()) | (cur[j - 1] if j else set())
                s = {x ^ v for x in src}
            cur.append(s)
        prev = cur
    return min(prev[-1])
def minxor_brute(g):
    return min(reduce(lambda a, c: a ^ g[c[0]][c[1]], p, 0) for p in paths(len(g), len(g[0])))
check(minxor, minxor_brute, lambda: [grid(ri(1, 5), ri(1, 5), 0, 63)])
P(3882, "minCost", [["grid", "number[][]"]], "number",
"""Walk from the top-left to the bottom-right cell of `grid`, moving only right or down. The cost of a walk is the bitwise XOR of all visited values (both ends included). Return the minimum cost.

Constraints: 1 ≤ rows, cols ≤ 30, 0 ≤ grid[i][j] < 1024.""", minxor,
 [[[[1, 2], [3, 4]]], [[[6, 7], [5, 8]]], [[[2, 7, 5]]], [[[9]]], [[[5, 5], [5, 5]]]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 1023)] for _ in range(4)]
 + [[grid(30, 30, 0, 1023)], [grid(20, 30, 0, 1023)], [[[R.choice([1, 2, 4, 8, 512]) for _ in range(30)] for _ in range(30)]]])

dump(__file__)

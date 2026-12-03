from pk import *
from functools import lru_cache
from itertools import product, combinations
from bisect import bisect_right

# ---------------- 3869 Count Fancy Numbers in a Range ----------------
def _good(x):
    d = str(x)
    return all(a < b for a, b in zip(d, d[1:])) or all(a > b for a, b in zip(d, d[1:]))
GOODS = set()
for m in range(1, 1 << 10):
    ds = [i for i in range(10) if m >> i & 1]
    inc = "".join(map(str, ds)); dec = inc[::-1]
    if inc[0] != "0": GOODS.add(int(inc))
    GOODS.add(int(dec))
GOODS.discard(0)
def fancy(l, r):
    gsum = [s for s in range(0, 200) if s > 0 and _good(s)]
    gs = set(gsum)
    def cnt_sum(N):                 # numbers in [1, N] whose digit sum is good
        if N <= 0: return 0
        ds = list(map(int, str(N)))
        @lru_cache(None)
        def go(i, s, tight):
            if i == len(ds): return 1 if s in gs else 0
            lim = ds[i] if tight else 9; t = 0
            for d in range(lim + 1): t += go(i + 1, s + d, tight and d == lim)
            return t
        return go(0, 0, True)
    def dsum(x): return sum(map(int, str(x)))
    extra = sum(1 for g in GOODS if l <= g <= r and dsum(g) not in gs)
    return cnt_sum(r) - cnt_sum(l - 1) + extra
def fancy_b(l, r):
    return sum(1 for x in range(l, r + 1) if _good(x) or _good(sum(map(int, str(x)))))
check(fancy, fancy_b, lambda: (lambda a: [a, a + ri(0, 400)])(ri(1, 3000)), 60)
P(3869, "countFancy", [["l", "number"], ["r", "number"]], "number",
"""An integer is *good* if its digits are strictly increasing or strictly decreasing from left to right (every one-digit number is good). An integer is *fancy* if it is good, or if the sum of its digits is good.

Return how many fancy integers lie in `[l, r]`.

Constraints: 1 ≤ l ≤ r ≤ 10¹⁵.""", fancy,
 [[8, 10], [12340, 12341], [123456788, 123456788], [1, 1000], [1, 10**15], [987654321, 987654321]] +
 [(lambda a: [a, a + ri(0, 10**9)])(ri(1, 10**12)) for _ in range(3)] + [[10**14, 10**15]])

# ---------------- 3883 Count Non Decreasing Arrays With Given Digit Sums ----------------
BYSUM = {}
for v in range(5001): BYSUM.setdefault(sum(map(int, str(v))), []).append(v)
def ndarrays(ds):
    prev_vals, prev = [-1], [1]
    for s in ds:
        vals = BYSUM.get(s, [])
        if not vals: return 0
        pre = [0]
        for x in prev: pre.append((pre[-1] + x) % MOD)
        cur = [pre[bisect_right(prev_vals, v)] for v in vals]
        prev_vals, prev = vals, cur
    return sum(prev) % MOD
def ndarrays_b(ds):
    c = 0
    for combo in product(*[BYSUM.get(s, []) for s in ds]):
        c += all(a <= b for a, b in zip(combo, combo[1:]))
    return c % MOD
check(ndarrays, ndarrays_b, lambda: [arr(ri(1, 3), 0, 4)], 100)
P(3883, "countArrays", [["digitSum", "number[]"]], "number",
"""Count the arrays `arr` of the same length as `digitSum` such that every `arr[i]` is an integer in `[0, 5000]`, the array is non-decreasing, and the digit sum of `arr[i]` equals `digitSum[i]` for every `i`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ digitSum.length ≤ 1000, 0 ≤ digitSum[i] ≤ 50.""", ndarrays,
 [[[25, 1]], [[1]], [[2, 49, 23]], [[0]], [[0, 0, 1]], [[3, 3, 3]]] +
 [[sorted(arr(ri(5, 20), 1, 20))] for _ in range(2)] + [[arr(30, 5, 15)], [[R.randint(5, 25) for _ in range(1000)]], [sorted(arr(1000, 1, 30))]])

# ---------------- 3891 Minimum Increase to Maximize Special Indices ----------------
def special(nums):
    n = len(nums)
    def c(i): return max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i])
    if n % 2: return sum(c(i) for i in range(1, n - 1, 2))
    # even n: specials at 1,3,..,2j-1 then 2j+2,...,n-2   (j from 0 to m)
    m = (n - 2) // 2
    odd = [c(i) for i in range(1, n - 1, 2)]     # positions 1,3,...,n-3 (m of them)
    even = [c(i) for i in range(2, n - 1, 2)]    # positions 2,4,...,n-2 (m of them)
    best = None; pre = 0; suf = sum(even)
    for j in range(m + 1):                        # first j odd, last m-j even
        v = pre + suf
        if best is None or v < best: best = v
        if j < m: pre += odd[j]; suf -= even[j]
    return best
def special_b(nums):
    n = len(nums); best = None
    for k in range(n - 2, -1, -1):
        for S in combinations(range(1, n - 1), k):
            if any(b - a == 1 for a, b in zip(S, S[1:])): continue
            v = sum(max(0, max(nums[i - 1], nums[i + 1]) + 1 - nums[i]) for i in S)
            if best is None or v < best: best = v
        if best is not None: return best
check(special, special_b, lambda: [arr(ri(3, 10), 1, 6)], 300)
P(3891, "minIncrease", [["nums", "number[]"]], "number",
"""An index `i` with `0 < i < n − 1` is *special* if `nums[i]` is strictly greater than both of its neighbours. One operation adds 1 to any element.

First the number of special indices must be as large as possible; among all ways to reach that maximum, use as few operations as possible. Return that number of operations.

Constraints: 3 ≤ n ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁹.""", special,
 [[[1, 2, 2]], [[2, 1, 1, 3]], [[5, 2, 1, 4, 3]], [[1, 1, 1]], [[3, 1, 3, 1]], [[1, 2, 3, 4, 5, 6]]] +
 [[arr(ri(10, 40), 1, 20)] for _ in range(3)] + [[arr(1900, 1, 10**9)], [arr(1899, 1, 10**9)]])

# ---------------- 3892 Minimum Operations to Achieve At Least K Peaks ----------------
def peaks(nums, k):
    n = len(nums)
    if k == 0: return 0
    if k > n // 2: return -1
    c = [max(0, max(nums[i - 1], nums[(i + 1) % n]) + 1 - nums[i]) for i in range(n)]
    INF = float("inf")
    def lin(cs, k):           # choose k non-adjacent from a line
        if k == 0: return 0
        a = [0] + [INF] * k   # dp for prefix ending without choosing last
        b = [INF] * (k + 1)   # dp choosing last
        for x in cs:
            na = [min(a[j], b[j]) for j in range(k + 1)]
            nb = [INF] + [a[j - 1] + x for j in range(1, k + 1)]
            a, b = na, nb
        return min(a[k], b[k])
    best = lin(c[1:], k)
    if n >= 3: best = min(best, c[0] + lin(c[2:n - 1], k - 1))
    elif n == 2 and k == 1: best = min(best, c[0])
    return -1 if best == INF else best
def peaks_b(nums, k):
    n = len(nums); best = None
    for m in range(1 << n):
        S = [i for i in range(n) if m >> i & 1]
        if len(S) < k: continue
        if any(m >> i & 1 and m >> ((i + 1) % n) & 1 for i in range(n)): continue
        v = sum(max(0, max(nums[i - 1], nums[(i + 1) % n]) + 1 - nums[i]) for i in S)
        if best is None or v < best: best = v
    return -1 if best is None else best
check(peaks, peaks_b, lambda: (lambda n: [arr(n, -5, 5), ri(0, n)])(ri(2, 9)), 400)
P(3892, "minOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is circular: the neighbours of index `i` are `i − 1` and `i + 1`, wrapping around at the ends. Index `i` is a *peak* if `nums[i]` is strictly greater than both neighbours. One operation adds 1 to any element.

Return the minimum number of operations needed for the array to have at least `k` peaks, or −1 if that is impossible.

Constraints: 2 ≤ n ≤ 300, −10⁵ ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ n.""", peaks,
 [[[2, 1, 2], 1], [[4, 5, 3, 6], 2], [[3, 7, 3], 2], [[1, 1], 1], [[5, 5, 5, 5], 0], [[1, 2, 3, 4, 5, 6], 3]] +
 [(lambda n: [arr(n, -50, 50), ri(0, n // 2 + 1)])(ri(8, 30)) for _ in range(3)] +
 [[arr(300, -10**5, 10**5), 150], [arr(300, -10**5, 10**5), 77], [arr(299, -10**5, 10**5), 149]])

# ---------------- 3906 Count Good Integers on a Grid Path ----------------
def gridpath(l, r, directions):
    cells = [0]; rr = cc = 0
    for ch in directions:
        if ch == "D": rr += 1
        else: cc += 1
        cells.append(rr * 4 + cc)
    on = set(cells)
    def cnt(N):                     # integers in [0, N] that are good
        if N < 0: return 0
        ds = list(map(int, str(N).zfill(16)))
        @lru_cache(None)
        def go(i, last, tight):
            if i == 16: return 1
            lim = ds[i] if tight else 9; t = 0
            for d in range(lim + 1):
                if i in on:
                    if d < last: continue
                    t += go(i + 1, d, tight and d == lim)
                else: t += go(i + 1, last, tight and d == lim)
            return t
        return go(0, 0, True)
    return cnt(r) - cnt(l - 1)
def gridpath_b(l, r, directions):
    cells = [0]; rr = cc = 0
    for ch in directions:
        if ch == "D": rr += 1
        else: cc += 1
        cells.append(rr * 4 + cc)
    c = 0
    for x in range(l, r + 1):
        s = str(x).zfill(16); seq = [s[p] for p in cells]
        c += all(a <= b for a, b in zip(seq, seq[1:]))
    return c
DIRS = sorted(set("".join(p) for p in __import__("itertools").permutations("DDDRRR")))
check(gridpath, gridpath_b, lambda: (lambda a: [a, a + ri(0, 3000), R.choice(DIRS)])(ri(1, 10**15)), 40)
P(3906, "countGoodIntegers", [["l", "number"], ["r", "number"], ["directions", "string"]], "number",
"""`directions` contains exactly three `'D'` and three `'R'`. For an integer `x`, write it as a 16-digit string with leading zeros and fill a 4 × 4 grid with these digits row by row. Start at the top-left cell and follow `directions` (`'D'` moves one row down, `'R'` one column right), writing down the 7 digits you visit, the starting cell included.

`x` is good if that sequence of 7 digits is non-decreasing. Return how many good integers lie in `[l, r]`.

Constraints: 1 ≤ l ≤ r ≤ 10¹⁵.""", gridpath,
 [[8, 10, "DDDRRR"], [123456789, 123456790, "DDRRDR"], [1, 10**15, "RRRDDD"], [1, 100, "DRDRDR"]] +
 [(lambda a: [a, a + ri(0, 10**12), R.choice(DIRS)])(ri(1, 10**14)) for _ in range(4)])

# ---------------- 3915 Maximum Sum of Alternating Subsequence With Distance at Least K ----------------
def altk(nums, k):
    n = len(nums); V = max(nums) + 2
    lo = [0] * (V + 1); hi = [0] * (V + 1)    # BIT max: lo over values (prefix), hi over reversed values
    def upd(t, i, v):
        while i <= V:
            if t[i] < v: t[i] = v
            i += i & -i
    def qry(t, i):
        r = 0
        while i > 0:
            if t[i] > r: r = t[i]
            i -= i & -i
        return r
    up = [0] * n; dn = [0] * n; best = 0
    for i in range(n):
        j = i - k
        if j >= 0:
            upd(lo, nums[j], max(dn[j], nums[j]))         # can be followed by a larger value
            upd(hi, V - nums[j], max(up[j], nums[j]))     # can be followed by a smaller value
        x = nums[i]
        a = qry(lo, x - 1); b = qry(hi, V - x - 1)
        up[i] = x + a if a else 0
        dn[i] = x + b if b else 0
        best = max(best, x, up[i], dn[i])
    return best
def altk_b(nums, k):
    n = len(nums); best = 0
    for m in range(1, 1 << n):
        I = [i for i in range(n) if m >> i & 1]
        if any(b - a < k for a, b in zip(I, I[1:])): continue
        v = [nums[i] for i in I]
        ok = all(v[t] != v[t + 1] for t in range(len(v) - 1)) and all((v[t] < v[t + 1]) != (v[t + 1] < v[t + 2]) for t in range(len(v) - 2))
        if ok: best = max(best, sum(v))
    return best
check(altk, altk_b, lambda: (lambda n: [arr(n, 1, 6), ri(1, n)])(ri(1, 10)), 400)
P(3915, "maxAlternatingSum", [["nums", "number[]"], ["k", "number"]], "number",
"""Choose indices `i₁ < i₂ < … < i_m` of `nums` such that consecutive chosen indices are at least `k` apart (`i_{t+1} − i_t ≥ k`), and the chosen values alternate strictly: either `v₁ < v₂ > v₃ < …` or `v₁ > v₂ < v₃ > …`. A single index is allowed. The score is the sum of the chosen values; return the largest score.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ n.""", altk,
 [[[5, 4, 2], 2], [[3, 5, 4, 2, 4], 1], [[5], 1], [[1, 1, 1], 1], [[2, 9, 1, 8], 2], [[7, 7, 7, 1], 3]] +
 [(lambda n: [arr(n, 1, 30), ri(1, 4)])(ri(10, 40)) for _ in range(3)] + [[arr(4000, 1, 10**5), 3], [arr(4000, 1, 50), 1]])

# ---------------- 3938 Maximum Path Intersection Sum in a Grid ----------------
def pathsum(g):
    m, n = len(g), len(g[0]); best = None
    def inside(c): return 0 <= c[0] < m and 0 <= c[1] < n
    def opts(cell, special, cands):
        # options for the neighbour cell used to enter/leave; None means the path starts/ends here
        if cell == special: return [None]
        return [x for x in cands if inside(x)]
    def ok(e1, x1, e2, x2):
        for a in product(e1, x1):
            for b in product(e2, x2):
                if not ({c for c in a if c} & {c for c in b if c}): return True
        return False
    for r in range(m):
        for c1 in range(n):
            e1 = opts((r, c1), (0, 0), [(r - 1, c1), (r, c1 - 1)])
            e2 = opts((r, c1), (m - 1, 0), [(r + 1, c1), (r, c1 - 1)])
            s = 0
            for c2 in range(c1, n):
                s += g[r][c2]
                x1 = opts((r, c2), (m - 1, n - 1), [(r + 1, c2), (r, c2 + 1)])
                x2 = opts((r, c2), (0, n - 1), [(r - 1, c2), (r, c2 + 1)])
                if (best is None or s > best) and ok(e1, x1, e2, x2): best = s
    for c in range(n):
        for r1 in range(m):
            e1 = opts((r1, c), (0, 0), [(r1 - 1, c), (r1, c - 1)])
            x2 = opts((r1, c), (0, n - 1), [(r1 - 1, c), (r1, c + 1)])
            s = g[r1][c]
            for r2 in range(r1 + 1, m):
                s += g[r2][c]
                x1 = opts((r2, c), (m - 1, n - 1), [(r2 + 1, c), (r2, c + 1)])
                e2 = opts((r2, c), (m - 1, 0), [(r2 + 1, c), (r2, c - 1)])
                if (best is None or s > best) and ok(e1, x1, e2, x2): best = s
    return best
def pathsum_b(g):
    m, n = len(g), len(g[0])
    def paths(r, c, dr, tr, tc):
        if (r, c) == (tr, tc): return [[(r, c)]]
        out = []
        if c < tc: out += [[(r, c)] + p for p in paths(r, c + 1, dr, tr, tc)]
        if r != tr: out += [[(r, c)] + p for p in paths(r + dr, c, dr, tr, tc)]
        return out
    A = [set(p) for p in paths(0, 0, 1, m - 1, n - 1)]
    B = [set(p) for p in paths(m - 1, 0, -1, 0, n - 1)]
    return max(sum(g[r][c] for r, c in a & b) for a in A for b in B)
check(pathsum, pathsum_b, lambda: [grid(ri(2, 4), ri(2, 4), -5, 5)], 300)
P(3938, "maxSharedSum", [["grid", "number[][]"]], "number",
"""Two players cross an `m × n` grid. Player 1 walks from the top-left cell to the bottom-right cell, moving only right or down. Player 2 walks from the bottom-left cell to the top-right cell, moving only right or up. Each player picks one such path.

A cell is *shared* if it lies on both paths. Return the largest possible sum of the values in the shared cells.

Constraints: 2 ≤ m, n ≤ 60, −100 ≤ grid[i][j] ≤ 100.""", pathsum,
 [[[[1, 2, 0, -3], [1, -2, 1, 0], [-4, 2, -1, 3], [3, -3, 3, -2], [-1, -5, 0, 1]]], [[[4, -2, -3], [-1, -3, -1], [-4, 2, -1]]],
  [[[1, 1], [1, 1]]], [[[-5, -5], [-5, -5]]]] +
 [[grid(ri(3, 8), ri(3, 8), -20, 20)] for _ in range(3)] + [[grid(60, 60, -100, 100)], [grid(40, 60, -10, 30)]])

# ---------------- 3939 Count Non Adjacent Subsets in a Rooted Tree ----------------
def nonadj(parent, nums, k):
    n = len(parent); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[parent[i]].append(i)
    d0 = [None] * n; d1 = [None] * n
    for u in range(n - 1, -1, -1):
        a = [0] * k; a[0] = 1
        b = [0] * k; b[nums[u] % k] = 1
        for v in ch[u]:
            both = [(x + y) % MOD for x, y in zip(d0[v], d1[v])]
            na = [0] * k; nb = [0] * k
            for i in range(k):
                if a[i]:
                    for j in range(k):
                        if both[j]: na[(i + j) % k] = (na[(i + j) % k] + a[i] * both[j]) % MOD
                if b[i]:
                    for j in range(k):
                        if d0[v][j]: nb[(i + j) % k] = (nb[(i + j) % k] + b[i] * d0[v][j]) % MOD
            a, b = na, nb
        d0[u], d1[u] = a, b
    return (d0[0][0] + d1[0][0] - 1) % MOD
def nonadj_b(parent, nums, k):
    n = len(parent); c = 0
    for m in range(1, 1 << n):
        if any(m >> i & 1 and m >> parent[i] & 1 for i in range(1, n)): continue
        c += sum(nums[i] for i in range(n) if m >> i & 1) % k == 0
    return c % MOD
def rpar(n): return [-1] + [ri(0, i - 1) for i in range(1, n)]
check(nonadj, nonadj_b, lambda: (lambda n: [rpar(n), arr(n, 1, 9), ri(1, 5)])(ri(1, 10)), 300)
P(3939, "countValidSubsets", [["parent", "number[]"], ["nums", "number[]"], ["k", "number"]], "number",
"""A tree is rooted at node 0: `parent[0] = −1`, and for `i ≥ 1`, `parent[i] < i` is the parent of node `i`. Node `i` has value `nums[i]`.

Count the non-empty sets of nodes that never contain a node together with its parent and whose values add up to a multiple of `k`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 150, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 25.""", nonadj,
 [[[-1, 0, 1], [1, 2, 3], 3], [[-1, 0, 0, 0], [2, 1, 2, 1], 3], [[-1], [5], 5], [[-1], [5], 3], [[-1, 0], [4, 4], 1]] +
 [(lambda n: [rpar(n), arr(n, 1, 100), ri(1, 10)])(ri(5, 20)) for _ in range(3)] +
 [(lambda n: [rpar(n), arr(n, 1, 10**9), 25])(150), (lambda n: [[-1] + list(range(n - 1)), arr(n, 1, 10**9), 20])(150)])

# ---------------- 3946 Maximum Number of Items From Sale I ----------------
def sale(items, budget):
    n = len(items)
    g = [sum(1 for j in range(n) if j != i and items[j][0] % items[i][0] == 0) for i in range(n)]
    pmin = min(p for _, p in items)
    dp = [0] * (budget + 1)
    for i in range(n):
        p, v = items[i][1], 1 + g[i]
        for b in range(budget, p - 1, -1):
            if dp[b - p] + v > dp[b]: dp[b] = dp[b - p] + v
    return max(dp[b] + (budget - b) // pmin for b in range(budget + 1))
def sale_b(items, budget):
    n = len(items); best = 0
    def go(i, left, bought, copies):
        nonlocal best
        if i == n:
            free = sum(1 for a in bought for j in range(n) if j != a and items[j][0] % items[a][0] == 0)
            best = max(best, copies + free); return
        c = 0
        while c * items[i][1] <= left:
            go(i + 1, left - c * items[i][1], bought + ([i] if c else []), copies + c); c += 1
    go(0, budget, [], 0)
    return best
check(sale, sale_b, lambda: [[[ri(1, 6), ri(1, 5)] for _ in range(ri(1, 4))], ri(1, 10)], 300)
P(3946, "maxItems", [["items", "number[][]"], ["budget", "number"]], "number",
"""`items[i] = [factor_i, price_i]`, and every item can be bought any number of times. Buy copies whose total price is at most `budget`.

For every item type `i` you bought at least once, you also get one free copy of every other item `j` (`j ≠ i`) whose `factor_j` is divisible by `factor_i`. Buying more copies of `i` does not give more free copies, but the same item `j` can be received for free from several different bought types.

Return the largest possible number of copies you end up with, bought and free together.

Constraints: 1 ≤ items.length ≤ 300, 1 ≤ factor_i, price_i ≤ 1500, 1 ≤ budget ≤ 1500.""", sale,
 [[[[6, 2], [2, 6], [3, 4]], 9], [[[2, 4], [3, 2], [4, 1], [6, 4], [12, 4]], 8], [[[5, 10]], 9], [[[1, 1], [1, 1]], 3]] +
 [[[[ri(1, 12), ri(1, 10)] for _ in range(ri(3, 10))], ri(5, 40)] for _ in range(3)] +
 [[[[ri(1, 60), ri(1, 300)] for _ in range(300)], 1500], [[[ri(1, 1500), ri(1, 1500)] for _ in range(200)], 1500]])

# ---------------- 3952 Maximum Total Value of Covered Indices ----------------
def covered(nums, s):
    n = len(nums); NEG = float("-inf")
    f = [0, NEG]           # f[c]: best total for indices < i-1, with c = whether index i-1 is covered
    for i in range(n):
        g = [NEG, NEG]
        for c in (0, 1):
            if f[c] == NEG: continue
            add = nums[i - 1] if (i > 0 and c) else 0
            if s[i] == "1":
                g[1] = max(g[1], f[c] + add)                          # stay
                if i > 0: g[0] = max(g[0], f[c] + nums[i - 1])        # move left
            else:
                g[0] = max(g[0], f[c] + add)
        f = g
    return max(f[0], f[1] + nums[n - 1])
def covered_b(nums, s):
    toks = [i for i, ch in enumerate(s) if ch == "1"]; best = 0
    for ch in product((0, 1), repeat=len(toks)):
        if any(c and t == 0 for c, t in zip(ch, toks)): continue
        cov = {t - c for c, t in zip(ch, toks)}
        best = max(best, sum(nums[i] for i in cov))
    return best
check(covered, covered_b, lambda: (lambda n: [arr(n, 1, 9), word(n, "01")])(ri(1, 10)), 400)
P(3952, "maxCoveredValue", [["nums", "number[]"], ["s", "string"]], "number",
"""`s[i] == '1'` means index `i` starts with a token. Each token may be moved at most once, one step to the left (from `i` to `i − 1`, so not from index 0). Afterwards, an index is *covered* if at least one token is on it.

Return the largest possible sum of `nums[i]` over the covered indices.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵, `s` consists of '0' and '1'.""", covered,
 [[[9, 2, 6, 1], "0101"], [[5, 1, 4], "001"], [[9, 3, 5], "011"], [[7], "1"], [[7], "0"], [[1, 9, 1, 9], "1111"]] +
 [(lambda n: [arr(n, 1, 50), word(n, "01")])(ri(10, 40)) for _ in range(3)] + [(lambda n: [arr(n, 1, 10**5), word(n, "011")])(3000)])

# ---------------- 3954 Sum of Compatible Numbers in Range I ----------------
def compat(n, k): return sum(x for x in range(max(1, n - k), n + k + 1) if n & x == 0)
P(3954, "sumOfGoodIntegers", [["n", "number"], ["k", "number"]], "number",
"""A positive integer `x` is *compatible* with `n` if `|n − x| ≤ k` and `n & x == 0` (bitwise AND). Return the sum of all compatible integers.

Constraints: 1 ≤ n ≤ 100, 1 ≤ k ≤ 100.""", compat,
 [[2, 3], [5, 1], [1, 1], [100, 100], [64, 50], [7, 3], [37, 90], [8, 8]])

dump(__file__)

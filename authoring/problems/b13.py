from pk import *

NEG = float("-inf")

# ---------------- 2745 ----------------
def longest_string(x, y, z):
    return (2 * min(x, y) + (1 if x != y else 0) + z) * 2
def longest_string_brute(x, y, z):
    @lru_cache(None)
    def go(a, b, c, tail):
        best = 0
        for k, (cnt, s) in enumerate(((a, "AA"), (b, "BB"), (c, "AB"))):
            if cnt == 0: continue
            t = tail + s
            if "AAA" in t or "BBB" in t: continue
            na, nb, nc = a - (k == 0), b - (k == 1), c - (k == 2)
            best = max(best, 2 + go(na, nb, nc, t[-2:]))
        return best
    return go(x, y, z, "")
check(longest_string, longest_string_brute, lambda: [ri(1, 4), ri(1, 4), ri(1, 4)], 150)
P(2745, "longestString", [["x", "number"], ["y", "number"], ["z", "number"]], "number",
"""You have `x` copies of the string `"AA"`, `y` copies of `"BB"` and `z` copies of `"AB"`. Choose some of these pieces (possibly none, possibly all) and glue them together in any order. The result must not contain `"AAA"` or `"BBB"` anywhere. Return the greatest possible length of the result.

Constraints: 1 ≤ x, y, z ≤ 50.""", longest_string,
 [[2, 5, 1], [3, 2, 2], [1, 1, 1], [50, 50, 50], [1, 50, 1], [50, 1, 50], [7, 7, 3], [12, 30, 45], [49, 50, 1]])

# ---------------- 2746 ----------------
def min_concat(words):
    dp = {(words[0][0], words[0][-1]): len(words[0])}
    for w in words[1:]:
        nd = {}
        a, b, L = w[0], w[-1], len(w)
        for (f, l), v in dp.items():
            k1 = (f, b); c1 = v + L - (1 if l == a else 0)       # current + w
            k2 = (a, l); c2 = v + L - (1 if b == f else 0)       # w + current
            if c1 < nd.get(k1, 10**9): nd[k1] = c1
            if c2 < nd.get(k2, 10**9): nd[k2] = c2
        dp = nd
    return min(dp.values())
def min_concat_brute(words):
    def join(x, y): return x + y[1:] if x[-1] == y[0] else x + y
    best = 10**9
    for mask in range(1 << (len(words) - 1)):
        s = words[0]
        for i, w in enumerate(words[1:]):
            s = join(s, w) if mask >> i & 1 else join(w, s)
        best = min(best, len(s))
    return best
check(min_concat, min_concat_brute, lambda: [[word(ri(1, 3), "abc") for _ in range(ri(1, 7))]])
P(2746, "minimizeConcatenatedLength", [["words", "string[]"]], "number",
"""Define `join(x, y)` as the string `x + y`, except that when the last character of `x` equals the first character of `y`, one copy of that shared character is dropped (so `join("ab", "bc") = "abc"`).

Start with `s = words[0]`. Then for each `i` from 1 to `n − 1` in order, replace `s` with either `join(s, words[i])` or `join(words[i], s)`, your choice. Return the smallest possible length of `s` at the end.

Constraints: 1 ≤ words.length ≤ 1000, 1 ≤ words[i].length ≤ 50, words contain lowercase English letters.""", min_concat,
 [[["aa", "ab", "bc"]], [["ab", "b"]], [["aaa", "c", "aba"]], [["z"]], [["a", "a", "a", "a"]], [["abc", "cba", "abc"]]]
 + [[[word(ri(1, 6), "abcd") for _ in range(ri(2, 12))]] for _ in range(4)]
 + [[[word(ri(1, 50), "abcdefghijklmnopqrstuvwxyz") for _ in range(300)]], [[word(ri(1, 4), "abc") for _ in range(1000)]]])

# ---------------- 2771 ----------------
def max_nd(a, b):
    p1 = p2 = 1; best = 1
    for i in range(1, len(a)):
        c1 = 1 + max(p1 if a[i - 1] <= a[i] else 0, p2 if b[i - 1] <= a[i] else 0)
        c2 = 1 + max(p1 if a[i - 1] <= b[i] else 0, p2 if b[i - 1] <= b[i] else 0)
        p1, p2 = c1, c2; best = max(best, c1, c2)
    return best
def max_nd_brute(a, b):
    n = len(a); best = 0
    for ch in product((0, 1), repeat=n):
        c = [(a, b)[ch[i]][i] for i in range(n)]
        run = 1
        for i in range(n):
            if i and c[i - 1] <= c[i]: run += 1
            elif i: run = 1
            best = max(best, run)
    return best
def g2771():
    n = ri(1, 8); return [arr(n, 1, 6), arr(n, 1, 6)]
check(max_nd, max_nd_brute, g2771)
P(2771, "maxNonDecreasingLength", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays `nums1` and `nums2` of equal length `n` are given. Build a new array `nums3` of length `n` by picking, for every index `i`, either `nums1[i]` or `nums2[i]`. Return the largest possible length of a non-decreasing run of consecutive elements in `nums3`.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ nums1[i], nums2[i] ≤ 10⁹.""", max_nd,
 [[[2, 3, 1], [1, 2, 1]], [[1, 3, 2, 1], [2, 2, 3, 4]], [[5, 4], [3, 2]], [[7], [3]], [[1, 1, 1], [1, 1, 1]]]
 + [g2771() for _ in range(3)] + [[arr(n, 1, 10**9), arr(n, 1, 10**9)] for n in (600,)]
 + [[arr(1500, 1, 30), arr(1500, 1, 30)]])

# ---------------- 2786 ----------------
def max_score_par(nums, x):
    best = [NEG, NEG]; best[nums[0] & 1] = nums[0]
    for v in nums[1:]:
        p = v & 1
        best[p] = max(best[p], v + max(best[p], best[p ^ 1] - x))
    return max(best)
def max_score_par_brute(nums, x):
    n = len(nums); res = NEG
    for mask in range(1 << (n - 1)):
        idx = [0] + [i + 1 for i in range(n - 1) if mask >> i & 1]
        s = nums[0]
        for a, b in zip(idx, idx[1:]):
            s += nums[b] - (x if (nums[a] - nums[b]) & 1 else 0)
        res = max(res, s)
    return res
check(max_score_par, max_score_par_brute, lambda: [arr(ri(2, 9), 1, 10), ri(1, 10)])
P(2786, "maxScore", [["nums", "number[]"], ["x", "number"]], "number",
"""You start at index 0 of `nums` with a score of `nums[0]`. You may move from your current index `i` to any index `j > i`, as many times as you like (or never). Each time you land on index `j` you add `nums[j]` to your score, but if `nums[i]` and `nums[j]` have different parity (one even, one odd) you also lose `x` points for that move. Return the largest score you can end with.

Constraints: 2 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i], x ≤ 10⁶.""", max_score_par,
 [[[2, 3, 6, 1, 9, 2], 5], [[2, 4, 6, 8], 3], [[1, 2], 10], [[1, 2], 1], [[3, 3, 3], 1000000]]
 + [[arr(ri(2, 9), 1, 10), ri(1, 10)] for _ in range(3)] + [[arr(3000, 1, 10**6), ri(1, 10**6)], [arr(3000, 1, 100), 50]])

# ---------------- 3122 ----------------
def min_ops_grid(grid):
    m, n = len(grid), len(grid[0])
    cost = []
    for j in range(n):
        cnt = [0] * 10
        for i in range(m): cnt[grid[i][j]] += 1
        cost.append([m - cnt[v] for v in range(10)])
    dp = cost[0][:]
    for j in range(1, n):
        nd = []
        for v in range(10):
            nd.append(cost[j][v] + min(dp[u] for u in range(10) if u != v))
        dp = nd
    return min(dp)
def min_ops_grid_brute(grid):
    m, n = len(grid), len(grid[0]); best = 10**9
    for vals in product(range(10), repeat=n):
        if any(vals[j] == vals[j + 1] for j in range(n - 1)): continue
        best = min(best, sum(grid[i][j] != vals[j] for i in range(m) for j in range(n)))
    return best
check(min_ops_grid, min_ops_grid_brute, lambda: [grid(ri(1, 3), ri(1, 4), 0, 9)], 120)
P(3122, "minimumOperations", [["grid", "number[][]"]], "number",
"""In one operation you may change any cell of the `m × n` matrix `grid` to any value. You want every column to be constant (all cells in a column equal) and every two horizontally adjacent cells to differ. Return the minimum number of operations needed.

Constraints: 1 ≤ m, n ≤ 100, 0 ≤ grid[i][j] ≤ 9.""", min_ops_grid,
 [[[[1, 0, 2], [1, 0, 2]]], [[[1, 1, 1], [0, 0, 0]]], [[[1], [2], [3]]], [[[5]]], [[[4, 4, 4, 4]]]]
 + [[grid(ri(1, 4), ri(1, 5), 0, 9)] for _ in range(3)] + [[grid(100, 100, 0, 9)], [grid(40, 100, 0, 2)]])

# ---------------- 3196 ----------------
def alt_cost(nums):
    plus, minus = nums[0], NEG      # last element taken with + sign / with − sign
    for v in nums[1:]:
        plus, minus = max(plus, minus) + v, plus - v
    return max(plus, minus)
def alt_cost_brute(nums):
    n = len(nums); best = NEG
    for mask in range(1 << (n - 1)):
        tot = 0; sign = 1
        for i in range(n):
            if i and mask >> (i - 1) & 1: sign = 1
            tot += sign * nums[i]; sign = -sign
        best = max(best, tot)
    return best
check(alt_cost, alt_cost_brute, lambda: [arr(ri(1, 10), -9, 9)])
P(3196, "maximumTotalCost", [["nums", "number[]"]], "number",
"""For a run `nums[l..r]` define its cost as `nums[l] − nums[l+1] + nums[l+2] − …`, alternating signs, starting with `+` at `l`. Split `nums` into one or more consecutive non-empty pieces (keeping it whole is allowed). Return the largest possible sum of the costs of the pieces.

Constraints: 1 ≤ nums.length ≤ 10⁵, −10⁹ ≤ nums[i] ≤ 10⁹.""", alt_cost,
 [[[1, -2, 3, 4]], [[1, -1, 1, -1]], [[0]], [[1, -1]], [[-5, -5, -5]]]
 + [[arr(ri(1, 10), -9, 9)] for _ in range(3)] + [[arr(1500, -10**9, 10**9)], [arr(5000, -10, 5)]])

# ---------------- 3259 ----------------
def energy(a, b):
    pa, pb = a[0], b[0]; qa = qb = 0     # qa, qb: best totals one hour earlier
    for i in range(1, len(a)):
        pa, pb, qa, qb = max(pa, qb) + a[i], max(pb, qa) + b[i], pa, pb
    return max(pa, pb)
def energy_brute(a, b):
    n = len(a); best = 0
    for ch in product((0, 1, 2), repeat=n):   # 0 = A, 1 = B, 2 = rest
        if any(ch[i] != 2 and ch[i + 1] != 2 and ch[i] != ch[i + 1] for i in range(n - 1)): continue
        best = max(best, sum(a[i] if c == 0 else b[i] if c == 1 else 0 for i, c in enumerate(ch)))
    return best
def g3259():
    n = ri(3, 8); return [arr(n, 1, 9), arr(n, 1, 9)]
check(energy, energy_brute, g3259)
P(3259, "maxEnergyBoost", [["energyDrinkA", "number[]"], ["energyDrinkB", "number[]"]], "number",
"""Over `n` hours you drink one of two energy drinks each hour; in hour `i` drink A gives `energyDrinkA[i]` and drink B gives `energyDrinkB[i]`. You may start with either drink. To switch from one drink to the other you must spend one hour drinking nothing (that hour gives no energy). Return the largest total energy you can collect over the `n` hours.

Constraints: 3 ≤ n ≤ 10⁵, 1 ≤ energyDrinkA[i], energyDrinkB[i] ≤ 10⁵.""", energy,
 [[[1, 3, 1], [3, 1, 1]], [[4, 1, 1], [1, 1, 3]], [[1, 1, 9, 1], [9, 1, 1, 9]], [[5, 5, 5], [5, 5, 5]]]
 + [g3259() for _ in range(3)] + [[arr(n, 1, 10**5), arr(n, 1, 10**5)] for n in (1500,)] + [[arr(2500, 1, 9), arr(2500, 1, 9)]])

# ---------------- 3269 ----------------
def nxt(v, bit):
    v += 1
    if v % 2 != bit: v += 1
    return v
def min_largest(a, b):
    n, m = len(a), len(b); INF = 10**9
    dp = [[INF] * (m + 1) for _ in range(n + 1)]; dp[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            v = dp[i][j]
            if v == INF: continue
            if i < n:
                w = nxt(v, a[i])
                if w < dp[i + 1][j]: dp[i + 1][j] = w
            if j < m:
                w = nxt(v, b[j])
                if w < dp[i][j + 1]: dp[i][j + 1] = w
    return dp[n][m]
def min_largest_brute(a, b):
    # try every interleaving, assign greedily, also brute over small value assignments
    n, m = len(a), len(b); best = 10**9
    for pos in combinations(range(n + m), n):
        ps = set(pos); i = j = 0; v = 0
        for k in range(n + m):
            if k in ps: v = nxt(v, a[i]); i += 1
            else: v = nxt(v, b[j]); j += 1
        best = min(best, v)
    # independent check by exhaustive value search with a small cap
    cap = best
    def ok(lim):
        vals = range(1, lim + 1)
        def fill(arrv, idx, prev, used):
            if idx == len(arrv): yield used; return
            for x in vals:
                if x > prev and x % 2 == arrv[idx] and x not in used:
                    yield from fill(arrv, idx + 1, x, used | {x})
        for u in fill(a, 0, 0, frozenset()):
            for _ in fill(b, 0, 0, u): return True
        return False
    assert ok(cap) and (cap == 1 or not ok(cap - 1))
    return best
check(min_largest, min_largest_brute, lambda: [arr(ri(1, 3), 0, 1), arr(ri(1, 3), 0, 1)], 120)
P(3269, "minLargest", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Both `nums1` and `nums2` contain only 0s and 1s. Replace every 0 with a positive even integer and every 1 with a positive odd integer so that each array becomes strictly increasing and no integer is used more than once across the two arrays combined. Return the smallest possible value of the largest integer used.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 300, nums1[i], nums2[i] ∈ {0, 1}.""", min_largest,
 [[[0, 1, 1], [1, 0]], [[0, 0, 1], [1, 1]], [[0], [0]], [[1], [1]], [[0, 0, 0], [0, 0, 0]], [[1, 0, 1, 0], [1]]]
 + [[arr(ri(1, 8), 0, 1), arr(ri(1, 8), 0, 1)] for _ in range(3)] + [[arr(300, 0, 1), arr(300, 0, 1)], [arr(300, 0, 1), arr(120, 0, 1)]])

# ---------------- 3290 ----------------
def mult_score(a, b):
    dp = [NEG] * 5; dp[0] = 0
    for v in b:
        for k in range(4, 0, -1):
            if dp[k - 1] != NEG: dp[k] = max(dp[k], dp[k - 1] + a[k - 1] * v)
    return dp[4]
def mult_score_brute(a, b):
    return max(sum(a[k] * b[c[k]] for k in range(4)) for c in combinations(range(len(b)), 4))
check(mult_score, mult_score_brute, lambda: [arr(4, -9, 9), arr(ri(4, 9), -9, 9)])
P(3290, "maxScore", [["a", "number[]"], ["b", "number[]"]], "number",
"""`a` has exactly 4 elements. Choose four indices `i0 < i1 < i2 < i3` of `b` and score `a[0]·b[i0] + a[1]·b[i1] + a[2]·b[i2] + a[3]·b[i3]`. Return the largest possible score.

Constraints: a.length = 4, 4 ≤ b.length ≤ 10⁵, −10⁵ ≤ a[i], b[i] ≤ 10⁵.""", mult_score,
 [[[3, 2, 5, 6], [2, -6, 4, -5, -3, 2, -7]], [[-1, 4, 5, -2], [-5, -1, -3, -2, -4]], [[1, 1, 1, 1], [1, 2, 3, 4]], [[0, 0, 0, 0], [7, -7, 7, -7]]]
 + [[arr(4, -9, 9), arr(ri(4, 10), -9, 9)] for _ in range(3)] + [[arr(4, -10**5, 10**5), arr(n, -10**5, 10**5)] for n in (2000,)] + [[arr(4, -9, 9), arr(3000, -9, 9)]])

# ---------------- 3320 ----------------
BEATS = {("F", "E"), ("W", "F"), ("E", "W")}
def win_seq(s):
    n = len(s); off = n; C = "FWE"
    dp = [[0] * (2 * n + 1) for _ in range(3)]
    for c in range(3):
        d = (C[c], s[0]) in BEATS and 1 or ((s[0], C[c]) in BEATS and -1 or 0)
        dp[c][off + d] += 1
    for i in range(1, n):
        nd = [[0] * (2 * n + 1) for _ in range(3)]
        for c in range(3):
            d = 1 if (C[c], s[i]) in BEATS else (-1 if (s[i], C[c]) in BEATS else 0)
            row = nd[c]
            for p in range(3):
                if p == c: continue
                src = dp[p]
                lo, hi = max(0, -d), min(2 * n + 1, 2 * n + 1 - d)
                for k in range(lo, hi):
                    if src[k]: row[k + d] = (row[k + d] + src[k]) % MOD
        dp = nd
    return sum(dp[c][k] for c in range(3) for k in range(off + 1, 2 * n + 1)) % MOD
def win_seq_brute(s):
    cnt = 0
    for t in product("FWE", repeat=len(s)):
        if any(t[i] == t[i + 1] for i in range(len(s) - 1)): continue
        sc = sum(1 if (b, a) in BEATS else -1 if (a, b) in BEATS else 0 for a, b in zip(s, t))
        cnt += sc > 0
    return cnt
check(win_seq, win_seq_brute, lambda: [word(ri(1, 7), "FWE")])
P(3320, "countWinningSequences", [["s", "string"]], "number",
"""Alice and Bob play `n` rounds. Each round both players summon one creature: `F` (fire dragon), `W` (water serpent) or `E` (earth golem). Within a round, `F` beats `E`, `W` beats `F`, and `E` beats `W`; the winner of the round gets one point, and nobody scores if both summon the same creature.

Alice's choices are fixed: she summons `s[i]` in round `i`. Bob never summons the same creature in two consecutive rounds. Count Bob's sequences of choices that end with Bob having strictly more points than Alice. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 200, s consists of 'F', 'W' and 'E'.""", win_seq,
 [["FFF"], ["FWEFW"], ["E"], ["WW"], ["EWF"]] + [[word(ri(3, 12), "FWE")] for _ in range(3)] + [[word(200, "FWE")], [word(150, "F")]])

# ---------------- 3429 ----------------
def paint4(n, cost):
    dp = {(a, b): cost[n // 2 - 1][a] + cost[n // 2][b] for a in range(3) for b in range(3) if a != b}
    for i in range(n // 2 - 2, -1, -1):
        j = n - 1 - i; nd = {}
        for a in range(3):
            for b in range(3):
                if a == b: continue
                best = min(v for (pa, pb), v in dp.items() if pa != a and pb != b)
                nd[(a, b)] = best + cost[i][a] + cost[j][b]
        dp = nd
    return min(dp.values())
def paint4_brute(n, cost):
    best = 10**18
    for col in product(range(3), repeat=n):
        if any(col[i] == col[i + 1] for i in range(n - 1)): continue
        if any(col[i] == col[n - 1 - i] for i in range(n // 2)): continue
        best = min(best, sum(cost[i][c] for i, c in enumerate(col)))
    return best
def g3429(n=None, hi=20):
    n = n or 2 * ri(1, 4); return [n, grid(n, 3, 0, hi)]
check(paint4, paint4_brute, g3429)
P(3429, "minCost", [["n", "number"], ["cost", "number[][]"]], "number",
"""`n` houses (with `n` even) stand in a row, and painting house `i` with colour `j ∈ {0, 1, 2}` costs `cost[i][j]`. Paint every house so that no two adjacent houses share a colour, and houses at the same distance from the two ends (house `i` and house `n − 1 − i`) also have different colours. Return the minimum total cost.

Constraints: 2 ≤ n ≤ 10⁵, n is even, cost.length = n, 0 ≤ cost[i][j] ≤ 10⁵.""", paint4,
 [[4, [[3, 5, 7], [6, 2, 9], [4, 8, 1], [7, 3, 5]]], [2, [[1, 9, 9], [1, 9, 9]]], [6, [[2, 4, 6], [5, 3, 8], [7, 1, 9], [4, 6, 2], [3, 5, 7], [8, 2, 6]]], [2, [[0, 0, 0], [0, 0, 0]]]]
 + [g3429() for _ in range(3)] + [g3429(1000, 10**5), g3429(2000, 5)])

# ---------------- 3466 ----------------
def max_coins(l1, l2):
    best = NEG; dp = [NEG] * 3
    for i in range(len(l1)):
        nd = []
        for k in range(3):
            v = l1[i] if k % 2 == 0 else l2[i]
            prev = max(0, dp[k], dp[k - 1] if k else NEG)
            nd.append(prev + v)
        dp = nd; best = max(best, max(dp))
    return best
def max_coins_brute(l1, l2):
    n = len(l1); best = NEG
    for l in range(n):
        for r in range(l, n):
            for lanes in product((1, 2), repeat=r - l + 1):
                sw = (lanes[0] == 2) + sum(lanes[i] != lanes[i + 1] for i in range(len(lanes) - 1))
                if sw > 2: continue
                best = max(best, sum((l1 if c == 1 else l2)[l + i] for i, c in enumerate(lanes)))
    return best
def g3466():
    n = ri(1, 7); return [arr(n, -9, 9), arr(n, -9, 9)]
check(max_coins, max_coins_brute, g3466)
P(3466, "maxCoins", [["lane1", "number[]"], ["lane2", "number[]"]], "number",
"""A two-lane road is split into `n` miles. Driving mile `i` in lane 1 changes your coins by `lane1[i]`, and in lane 2 by `lane2[i]` (negative values are tolls). You enter the road at any mile, drive forward through one or more consecutive miles, and leave after any mile. You always enter in lane 1, but you may switch lanes at most 2 times in total; a switch happens before a mile is driven, and switching right at entry (so the first mile is driven in lane 2) counts as one switch. Return the largest number of coins you can end up with.

Constraints: 1 ≤ n ≤ 10⁵, −10⁹ ≤ lane1[i], lane2[i] ≤ 10⁹.""", max_coins,
 [[[1, -2, -10, 3], [-5, 10, 0, 1]], [[1, -1, -1, -1], [0, 3, 4, -5]], [[-5, -4, -3], [-1, 2, 3]], [[-3], [-7]], [[4], [9]]]
 + [g3466() for _ in range(3)] + [[arr(n, -10**9, 10**9), arr(n, -10**9, 10**9)] for n in (800,)] + [[arr(2500, -9, 9), arr(2500, -9, 9)]])

# ---------------- 3640 ----------------
def trionic(nums):
    inc1 = dec = inc2 = NEG; best = NEG
    for i in range(1, len(nums)):
        a, b = nums[i - 1], nums[i]
        if a < b:
            ninc1 = max(inc1, a) + b; ninc2 = max(inc2, dec) + b; ndec = NEG
        elif a > b:
            ndec = max(dec, inc1) + b; ninc1 = ninc2 = NEG
        else:
            ninc1 = ndec = ninc2 = NEG
        inc1, dec, inc2 = ninc1, ndec, ninc2; best = max(best, inc2)
    return best
def is_tri(s):
    n = len(s)
    for p in range(1, n):
        for q in range(p + 1, n - 1):
            if all(s[i] < s[i + 1] for i in range(p)) and all(s[i] > s[i + 1] for i in range(p, q)) and all(s[i] < s[i + 1] for i in range(q, n - 1)):
                return True
    return False
def trionic_brute(nums):
    n = len(nums); best = NEG
    for l in range(n):
        for r in range(l + 3, n):
            if is_tri(nums[l:r + 1]): best = max(best, sum(nums[l:r + 1]))
    return best
def g3640(n=None, lo=-6, hi=6):
    while True:
        a = arr(n or ri(4, 10), lo, hi)
        if trionic(a) != NEG: return [a]
check(trionic, trionic_brute, g3640)
P(3640, "maxSumTrionic", [["nums", "number[]"]], "number",
"""A run `nums[l..r]` is called trionic if there are indices `l < p < q < r` such that `nums[l..p]` is strictly increasing, `nums[p..q]` is strictly decreasing, and `nums[q..r]` is strictly increasing. Return the largest sum of a trionic run in `nums`. At least one trionic run is guaranteed to exist.

Constraints: 4 ≤ nums.length ≤ 10⁵, −10⁹ ≤ nums[i] ≤ 10⁹.""", trionic,
 [[[0, -2, -1, -3, 0, 2, -1]], [[1, 4, 2, 7]], [[-5, -1, -9, 6, 2, 3]], [[1, 2, 1, 2]], [[5, 5, 1, 3, 2, 4, 4]]]
 + [g3640() for _ in range(3)] + [g3640(1200, -10**9, 10**9), g3640(5000, 1, 4)])

# ---------------- 3661 ----------------
def max_walls(robots, distance, walls):
    rs = sorted(zip(robots, distance)); ws = sorted(walls); n = len(rs)
    def cnt(lo, hi): return 0 if lo > hi else bisect.bisect_right(ws, hi) - bisect.bisect_left(ws, lo)
    pos = [p for p, _ in rs]
    L = []; Rt = []
    for i, (p, d) in enumerate(rs):
        L.append(max(p - d, pos[i - 1] + 1 if i else -10**18))
        Rt.append(min(p + d, pos[i + 1] - 1 if i + 1 < n else 10**18))
    base = sum(cnt(p, p) for p in pos)
    # dp[dir of robot i]: 0 = left, 1 = right; counts walls strictly left of robot i (outside robot points)
    dp = [cnt(L[0], pos[0] - 1), 0]
    for i in range(1, n):
        a, b = pos[i - 1], pos[i]
        nd = [0, 0]
        for cur in (0, 1):
            best = 0
            for prv in (0, 1):
                lo1, hi1 = (a + 1, Rt[i - 1]) if prv == 1 else (1, 0)
                lo2, hi2 = (L[i], b - 1) if cur == 0 else (1, 0)
                g = cnt(lo1, hi1) + cnt(lo2, hi2)
                if prv == 1 and cur == 0 and lo2 <= hi1: g -= cnt(lo2, hi1)
                best = max(best, dp[prv] + g)
            nd[cur] = best
        dp = nd
    return base + max(dp[0], dp[1] + cnt(pos[-1] + 1, Rt[-1]))
def max_walls_brute(robots, distance, walls):
    n = len(robots); ps = sorted(robots); best = 0
    for ch in product((0, 1), repeat=n):
        hit = set()
        for i in range(n):
            p, d = robots[i], distance[i]
            lo, hi = (p - d, p) if ch[i] == 0 else (p, p + d)
            others = [q for q in ps if q != p and lo <= q <= hi]
            if ch[i] == 0 and others: lo = max(others) + 1
            if ch[i] == 1 and others: hi = min(others) - 1
            hit |= {w for w in walls if lo <= w <= hi}
        best = max(best, len(hit))
    return best
def g3661(n=None, m=None, span=25, dmax=6):
    n = n or ri(1, 6); m = m or ri(1, 10)
    return [R.sample(range(1, span + 1), n), arr(n, 1, dmax), R.sample(range(1, span + 1), min(m, span))]
check(max_walls, max_walls_brute, g3661, 300)
P(3661, "maxWalls", [["robots", "number[]"], ["distance", "number[]"], ["walls", "number[]"]], "number",
"""Robots and walls stand at integer points on a line. Robot `i` is at `robots[i]` and fires exactly one bullet, either to the left or to the right; the bullet travels up to `distance[i]` units, destroying every wall it covers (including a wall at the robot's own position), but it stops immediately when it reaches another robot's position. So shooting left covers `[robots[i] − distance[i], robots[i]]` and shooting right covers `[robots[i], robots[i] + distance[i]]`, each cut short just before the nearest other robot in that direction. Return the largest number of distinct walls that can be destroyed.

Constraints: 1 ≤ robots.length = distance.length ≤ 10⁵, 1 ≤ walls.length ≤ 10⁵, 1 ≤ robots[i], walls[j] ≤ 10⁹, 1 ≤ distance[i] ≤ 10⁵. Robot positions are distinct, and wall positions are distinct.""", max_walls,
 [[[4], [3], [1, 10]], [[10, 2], [5, 1], [5, 2, 7]], [[1, 2], [100, 1], [10]], [[5, 8], [9, 9], [5, 6, 7, 8]], [[3, 9], [4, 4], [1, 2, 4, 5, 6, 7, 8, 10, 11, 12, 13]]]
 + [g3661() for _ in range(3)] + [g3661(600, 600, 10**9, 10**5), g3661(1500, 1500, 9000, 30)])

# ---------------- 3686 ----------------
def stable(nums):
    c = [[0, 0], [0, 0]]  # c[parity][run-1]
    for v in nums:
        p = v & 1
        add1 = (1 + c[p ^ 1][0] + c[p ^ 1][1]) % MOD
        add2 = c[p][0]
        c[p][0] = (c[p][0] + add1) % MOD; c[p][1] = (c[p][1] + add2) % MOD
    return sum(map(sum, c)) % MOD
def stable_brute(nums):
    n = len(nums); cnt = 0
    for mask in range(1, 1 << n):
        s = [nums[i] & 1 for i in range(n) if mask >> i & 1]
        cnt += all(not (s[i] == s[i + 1] == s[i + 2]) for i in range(len(s) - 2))
    return cnt
check(stable, stable_brute, lambda: [arr(ri(1, 11), 1, 9)])
P(3686, "countStableSubsequences", [["nums", "number[]"]], "number",
"""A subsequence is stable if it never contains three consecutive elements (consecutive within the subsequence) that all have the same parity. Count the non-empty stable subsequences of `nums`; subsequences taken at different index sets count separately even if their values match. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵.""", stable,
 [[[1, 3, 5]], [[2, 3, 4, 2]], [[7]], [[2, 4, 6, 8]], [[1, 2, 1, 2, 1]]]
 + [[arr(ri(1, 11), 1, 9)] for _ in range(3)] + [[arr(3000, 1, 10**5)], [arr(4000, 1, 2)]])

# ---------------- 351 ----------------
def patterns(m, n):
    skip = {}
    for a in range(9):
        for b in range(9):
            ra, ca, rb, cb = a // 3, a % 3, b // 3, b % 3
            if a != b and (ra + rb) % 2 == 0 and (ca + cb) % 2 == 0:
                skip[(a, b)] = ((ra + rb) // 2) * 3 + (ca + cb) // 2
    @lru_cache(None)
    def go(mask, last, left):
        if left == 0: return 1
        t = 0
        for b in range(9):
            if mask >> b & 1: continue
            mid = skip.get((last, b))
            if mid is not None and not mask >> mid & 1: continue
            t += go(mask | 1 << b, b, left - 1)
        return t
    return sum(go(1 << s, s, k - 1) for k in range(m, n + 1) for s in range(9))
def patterns_brute(m, n):
    tot = 0
    for k in range(m, n + 1):
        for perm in permutations(range(9), k):
            ok = True
            for i in range(1, k):
                a, b = perm[i - 1], perm[i]
                (ra, ca), (rb, cb) = divmod(a, 3), divmod(b, 3)
                if (ra + rb) % 2 == 0 and (ca + cb) % 2 == 0:
                    mid = (ra + rb) // 2 * 3 + (ca + cb) // 2
                    if mid not in perm[:i]: ok = False; break
            tot += ok
    return tot
for mm, nn in [(1, 1), (1, 2), (2, 3), (1, 4), (4, 4), (3, 5)]:
    assert patterns(mm, nn) == patterns_brute(mm, nn)
assert patterns(1, 1) == 9 and patterns(1, 2) == 65
P(351, "numberOfPatterns", [["m", "number"], ["n", "number"]], "number",
"""A lock screen shows 9 dots in a 3 × 3 grid. A pattern is a sequence of distinct dots joined by straight segments. A segment between two dots may pass over a third dot only if that middle dot already appears earlier in the pattern (this matters for pairs at opposite ends of a row, a column or a diagonal; all other segments are always allowed). Return the number of valid patterns that use at least `m` and at most `n` dots. Patterns are ordered, so the same set of dots in a different order counts separately.

Constraints: 1 ≤ m ≤ n ≤ 9.""", patterns,
 [[1, 1], [1, 2], [2, 2], [3, 3], [4, 9], [9, 9], [1, 9], [5, 7], [6, 6]])

# ---------------- 465 ----------------
def min_transfers(tx):
    bal = defaultdict(int)
    for a, b, c in tx: bal[a] -= c; bal[b] += c
    v = [x for x in bal.values() if x]; k = len(v)
    if k == 0: return 0
    s = [0] * (1 << k); dp = [0] * (1 << k)
    for mask in range(1, 1 << k):
        low = (mask & -mask).bit_length() - 1
        s[mask] = s[mask ^ (1 << low)] + v[low]
        best = 0
        for i in range(k):
            if mask >> i & 1: best = max(best, dp[mask ^ (1 << i)])
        dp[mask] = best + (s[mask] == 0)
    return k - dp[-1]
def min_transfers_brute(tx):
    bal = defaultdict(int)
    for a, b, c in tx: bal[a] -= c; bal[b] += c
    v = [x for x in bal.values() if x]
    def dfs(i):
        while i < len(v) and v[i] == 0: i += 1
        if i == len(v): return 0
        best = 10**9
        for j in range(i + 1, len(v)):
            if v[j] * v[i] < 0:
                v[j] += v[i]; best = min(best, 1 + dfs(i + 1)); v[j] -= v[i]
        return best
    return dfs(0)
def g465(k=None, ids=12, amt=100):
    out = []
    for _ in range(k or ri(1, 8)):
        a, b = R.sample(range(ids), 2); out.append([a, b, ri(1, amt)])
    return [out]
check(min_transfers, min_transfers_brute, lambda: g465(None, ri(2, 8), R.choice([3, 10, 100])), 200)
P(465, "minTransfers", [["transactions", "number[][]"]], "number",
"""Each entry `[from, to, amount]` of `transactions` records that person `from` gave `amount` dollars to person `to`. Afterwards everyone wants to be even. Return the smallest number of new transfers (each from one person to another, any positive amount) that leaves every person with a net balance of zero.

Constraints: 1 ≤ transactions.length ≤ 8, 0 ≤ from, to < 12, from ≠ to, 1 ≤ amount ≤ 100.""", min_transfers,
 [[[[0, 1, 10], [2, 0, 5]]], [[[0, 1, 10], [1, 0, 1], [1, 2, 5], [2, 0, 5]]], [[[0, 1, 5], [1, 0, 5]]]]
 + [g465(8, 12, R.choice([5, 100])) for _ in range(5)] + [g465(8, 3, 10), g465(1)])

# ---------------- 473 ----------------
def makesquare(ms):
    tot = sum(ms)
    if tot % 4: return False
    side = tot // 4; n = len(ms)
    if max(ms) > side: return False
    dp = [-1] * (1 << n); dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] < 0: continue
        for i in range(n):
            if mask >> i & 1 or dp[mask | 1 << i] >= 0: continue
            if dp[mask] + ms[i] <= side: dp[mask | 1 << i] = (dp[mask] + ms[i]) % side
    return dp[-1] == 0
def makesquare_brute(ms):
    if sum(ms) % 4: return False
    side = sum(ms) // 4
    for assign in product(range(4), repeat=len(ms)):
        s = [0] * 4
        for x, a in zip(ms, assign): s[a] += x
        if all(t == side for t in s): return True
    return False
check(makesquare, makesquare_brute, lambda: [arr(ri(1, 7), 1, 5)], 300)
def g473_yes(n, hi):
    while True:
        a = arr(n, 1, hi)
        if makesquare(a): return [a]
P(473, "makesquare", [["matchsticks", "number[]"]], "boolean",
"""`matchsticks[i]` is the length of the `i`-th matchstick. Using every matchstick exactly once, without breaking any, can you form the four sides of a square? Sticks may be laid end to end along a side. Return `true` if it is possible.

Constraints: 1 ≤ matchsticks.length ≤ 15, 1 ≤ matchsticks[i] ≤ 10⁸.""", makesquare,
 [[[1, 1, 2, 2, 2]], [[3, 3, 3, 3, 4]], [[5, 5, 5, 5]], [[4]], [[1, 1, 1, 1, 1, 1, 1, 1]], [[6, 2, 2, 2, 2, 2]]]
 + [g473_yes(15, 9), g473_yes(12, 20), [arr(15, 1, 9)], [[10**8] * 15], [[10**8] * 12 + [1, 1, 2]], [arr(15, 1, 10**8)]])

# ---------------- 691 ----------------
def min_stickers(stickers, target):
    n = len(target); full = (1 << n) - 1
    sc = [Counter(s) for s in stickers]
    dist = [-1] * (1 << n); dist[0] = 0; q = deque([0])
    while q:
        mask = q.popleft()
        if mask == full: return dist[mask]
        for c in sc:
            nm = mask; have = dict(c)
            for i in range(n):
                if not nm >> i & 1 and have.get(target[i], 0) > 0:
                    have[target[i]] -= 1; nm |= 1 << i
            if dist[nm] < 0: dist[nm] = dist[mask] + 1; q.append(nm)
    return -1
def min_stickers_brute(stickers, target):
    sc = [Counter(s) for s in stickers]
    @lru_cache(None)
    def go(rem):
        if not rem: return 0
        need = Counter(rem); best = 10**9
        for c in sc:
            if c[rem[0]] == 0: continue
            left = need - c
            best = min(best, 1 + go("".join(sorted(left.elements()))))
        return best
    r = go("".join(sorted(target)))
    return -1 if r >= 10**9 else r
check(min_stickers, min_stickers_brute, lambda: [[word(ri(1, 4), "abcd") for _ in range(ri(1, 4))], word(ri(1, 7), "abcde")])
LET = "abcdefghijklmnopqrstuvwxyz"
P(691, "minStickers", [["stickers", "string[]"], ["target", "string"]], "number",
"""You have an unlimited supply of each sticker in `stickers`; every sticker is a word. You may cut letters out of the stickers you use and rearrange them. Return the fewest stickers needed so that their letters can spell `target`, or `-1` if it cannot be done.

Constraints: 1 ≤ stickers.length ≤ 50, 1 ≤ stickers[i].length ≤ 10, 1 ≤ target.length ≤ 15, all strings use lowercase English letters.""", min_stickers,
 [[["cat", "dove", "rest"], "decorate"], [["sun", "moon"], "zoo"], [["ab", "bc"], "abcabc"], [["a"], "aaaaaaaaaaaaaaa"], [["xyz"], "x"]]
 + [[[word(ri(1, 6), "abcdefg") for _ in range(ri(2, 8))], word(ri(5, 12), "abcdefgh")] for _ in range(2)]
 + [[[word(10, LET) for _ in range(50)], word(15, LET)], [[word(ri(3, 10), "abcdefghij") for _ in range(30)], word(15, "abcdefghij")]])

# ---------------- 847 ----------------
def shortest_all(graph):
    n = len(graph); full = (1 << n) - 1
    dist = [[-1] * n for _ in range(1 << n)]; q = deque()
    for i in range(n): dist[1 << i][i] = 0; q.append((1 << i, i))
    while q:
        m, u = q.popleft()
        if m == full: return dist[m][u]
        for v in graph[u]:
            nm = m | 1 << v
            if dist[nm][v] < 0: dist[nm][v] = dist[m][u] + 1; q.append((nm, v))
def shortest_all_brute(graph):
    n = len(graph); INF = 10**9
    d = [[0 if i == j else (1 if j in graph[i] else INF) for j in range(n)] for i in range(n)]
    for k in range(n):
        for i in range(n):
            for j in range(n): d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return min(sum(d[p[i]][p[i + 1]] for i in range(n - 1)) for p in permutations(range(n)))
def rgraph(n, extra):
    edges = set()
    for v in range(1, n): edges.add((R.randrange(v), v))
    for _ in range(extra):
        a, b = R.sample(range(n), 2) if n > 1 else (0, 0)
        if a != b: edges.add((min(a, b), max(a, b)))
    perm = list(range(n)); R.shuffle(perm)
    g = [[] for _ in range(n)]
    for a, b in edges: g[perm[a]].append(perm[b]); g[perm[b]].append(perm[a])
    return [sorted(x) for x in g]
check(shortest_all, shortest_all_brute, lambda: [rgraph(ri(1, 7), ri(0, 5))])
P(847, "shortestPathLength", [["graph", "number[][]"]], "number",
"""An undirected connected graph has nodes `0 … n − 1`; `graph[i]` lists the neighbours of node `i`. Return the length (number of edges traversed) of the shortest walk that visits every node at least once. You may start and end at any nodes, and may reuse nodes and edges.

Constraints: 1 ≤ n ≤ 12, the graph is connected, has no self-loops or repeated edges, and `j` is in `graph[i]` exactly when `i` is in `graph[j]`.""", shortest_all,
 [[[[1, 2, 3], [0], [0], [0]]], [[[1], [0, 2, 4], [1, 3, 4], [2], [1, 2]]], [[[]]], [[[1], [0]]]]
 + [[rgraph(ri(3, 7), ri(0, 4))] for _ in range(2)] + [[rgraph(12, 0)], [rgraph(12, 6)], [rgraph(12, 40)]])

# ---------------- 943 ----------------
def superstring(words):
    n = len(words)
    ov = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j: continue
            for k in range(min(len(words[i]), len(words[j])), 0, -1):
                if words[i].endswith(words[j][:k]): ov[i][j] = k; break
    INF = 10**9
    dp = [[INF] * n for _ in range(1 << n)]
    for i in range(n): dp[1 << i][i] = len(words[i])
    for m in range(1, 1 << n):
        row = dp[m]
        for i in range(n):
            c = row[i]
            if c == INF: continue
            for j in range(n):
                if m >> j & 1: continue
                v = c + len(words[j]) - ov[i][j]
                if v < dp[m | 1 << j][j]: dp[m | 1 << j][j] = v
    return min(dp[-1])
def superstring_brute(words):
    best = 10**9
    for p in permutations(words):
        s = p[0]
        for w in p[1:]:
            k = next((k for k in range(min(len(s), len(w)), 0, -1) if s.endswith(w[:k])), 0)
            s += w[k:]
        assert all(w in s for w in words)
        best = min(best, len(s))
    # exhaustive check over short strings for tiny cases
    return best
def gwords(n, lo, hi, abc):
    while True:
        ws = list({word(ri(lo, hi), abc) for _ in range(n)})
        ws = [w for w in ws if not any(w != x and w in x for x in ws)]
        if ws: return [ws]
check(superstring, superstring_brute, lambda: gwords(ri(1, 6), 1, 4, "ab"))
P(943, "shortestSuperstring", [["words", "string[]"]], "number",
"""Return the length of the shortest string that contains every string of `words` as a substring. No word in `words` is a substring of another word.

(The classic version asks for the string itself; here only its length is checked.)

Constraints: 1 ≤ words.length ≤ 12, 1 ≤ words[i].length ≤ 20, words are distinct and use lowercase English letters.""", superstring,
 [[["moon", "onset", "setup"]], [["abc", "xyz"]], [["dcab", "abdc", "bdca", "cabd"]], [["solo"]]]
 + [gwords(ri(3, 6), 2, 5, "abc") for _ in range(2)] + [gwords(12, 18, 20, "ab"), gwords(12, 5, 10, "abc"), gwords(12, 1, 20, LET)])

# ---------------- 996 ----------------
def is_sq(x): r = math.isqrt(x); return r * r == x
def squareful(nums):
    n = len(nums)
    dp = [[0] * n for _ in range(1 << n)]
    for i in range(n): dp[1 << i][i] = 1
    for m in range(1, 1 << n):
        for i in range(n):
            c = dp[m][i]
            if not c: continue
            for j in range(n):
                if not m >> j & 1 and is_sq(nums[i] + nums[j]): dp[m | 1 << j][j] += c
    tot = sum(dp[-1])
    for v in Counter(nums).values(): tot //= math.factorial(v)
    return tot
def squareful_brute(nums):
    return sum(all(is_sq(p[i] + p[i + 1]) for i in range(len(p) - 1)) for p in set(permutations(nums)))
SQ = [0, 1, 2, 3, 6, 7, 8, 10, 15, 17, 1, 8]
check(squareful, squareful_brute, lambda: [[R.choice(SQ) for _ in range(ri(1, 7))]])
P(996, "numSquarefulPerms", [["nums", "number[]"]], "number",
"""An array is squareful if the sum of every two adjacent elements is a perfect square. Return how many distinct arrangements (permutations) of `nums` are squareful. Two arrangements are distinct if they differ at some position.

Constraints: 1 ≤ nums.length ≤ 12, 0 ≤ nums[i] ≤ 10⁹.""", squareful,
 [[[1, 17, 8]], [[2, 2, 2]], [[5]], [[1, 3]], [[0, 0, 0, 0]], [[1, 1, 8, 8, 3]]]
 + [[[R.choice(SQ) for _ in range(ri(4, 7))]] for _ in range(2)]
 + [[[R.choice([0, 1, 3, 6, 10, 15]) for _ in range(12)]], [[1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78]], [[0] * 6 + [1] * 6], [arr(12, 0, 10**9)]])

# ---------------- 1066 ----------------
def bikes(workers, bikes_):
    n, m = len(workers), len(bikes_); INF = 10**18
    dp = {0: 0}
    for i in range(n):
        wx, wy = workers[i]; nd = {}
        for mask, c in dp.items():
            for j in range(m):
                if mask >> j & 1: continue
                v = c + abs(wx - bikes_[j][0]) + abs(wy - bikes_[j][1]); k = mask | 1 << j
                if v < nd.get(k, INF): nd[k] = v
        dp = nd
    return min(dp.values())
def bikes_brute(workers, bikes_):
    return min(sum(abs(w[0] - bikes_[j][0]) + abs(w[1] - bikes_[j][1]) for w, j in zip(workers, p))
               for p in permutations(range(len(bikes_)), len(workers)))
def g1066(n, m, span):
    pts = R.sample([(x, y) for x in range(span) for y in range(span)], n + m) if span <= 40 else None
    if pts is None:
        s = set()
        while len(s) < n + m: s.add((ri(0, span - 1), ri(0, span - 1)))
        pts = list(s); R.shuffle(pts)
    pts = [list(p) for p in pts]
    return [pts[:n], pts[n:]]
def g1066s():
    n = ri(1, 4); return g1066(n, ri(n, 6), 8)
check(bikes, bikes_brute, g1066s)
P(1066, "assignBikes", [["workers", "number[][]"], ["bikes", "number[][]"]], "number",
"""Workers and bikes are points on a grid: `workers[i] = [x, y]` and `bikes[j] = [x, y]`, with at least as many bikes as workers. Give each worker a different bike so that the sum of Manhattan distances `|x₁ − x₂| + |y₁ − y₂|` between each worker and their bike is as small as possible. Return that minimum sum.

Constraints: 1 ≤ workers.length ≤ bikes.length ≤ 10, 0 ≤ x, y < 1000, all worker and bike positions are distinct.""", bikes,
 [[[[0, 0], [2, 1]], [[1, 2], [3, 3]]], [[[0, 0], [1, 1], [2, 0]], [[1, 0], [2, 2], [2, 1]]], [[[5, 5]], [[1, 1], [9, 9], [5, 6]]]]
 + [g1066s() for _ in range(3)] + [g1066(10, 10, 1000), g1066(6, 10, 1000), g1066(9, 10, 12)])

# ---------------- 1125 ----------------
def team(req, people):
    idx = {s: i for i, s in enumerate(req)}; full = (1 << len(req)) - 1
    pm = [sum(1 << idx[s] for s in p) for p in people]
    dp = {0: 0}
    for m in pm:
        if m == 0: continue
        for mask, c in list(dp.items()):
            nm = mask | m
            if nm not in dp or dp[nm] > c + 1: dp[nm] = c + 1
    return dp[full]
def team_brute(req, people):
    for k in range(1, len(people) + 1):
        for c in combinations(people, k):
            if set(req) <= set(s for p in c for s in p): return k
def gteam(k, n, maxsk, pool):
    req = R.sample(pool, k)
    while True:
        people = [R.sample(req, ri(0, min(maxsk, k))) for _ in range(n)]
        if set(req) <= set(s for p in people for s in p): return [req, people]
SK = ["java", "go", "rust", "sql", "css", "html", "react", "docker", "linux", "excel", "design", "sales", "c", "lua"]
check(team, team_brute, lambda: gteam(ri(1, 5), ri(2, 6), 3, SK))
P(1125, "smallestSufficientTeam", [["req_skills", "string[]"], ["people", "string[][]"]], "number",
"""A project needs every skill in `req_skills`. Person `i` knows the skills listed in `people[i]` (every listed skill is one of `req_skills`). A team is sufficient if, for every required skill, at least one member knows it. Return the size of the smallest sufficient team. A sufficient team is guaranteed to exist.

(The classic version asks for the team itself; here only its size is checked.)

Constraints: 1 ≤ req_skills.length ≤ 12, distinct; 1 ≤ people.length ≤ 60; 0 ≤ people[i].length ≤ req_skills.length, with distinct skills.""", team,
 [[["sql", "go", "css"], [["sql"], ["go"], ["go", "css"]]], [["a", "b", "c", "d"], [["a", "b"], ["c"], ["b", "c", "d"], ["a"]]], [["x"], [[], ["x"], ["x"]]]]
 + [gteam(ri(3, 6), ri(3, 8), 3, SK) for _ in range(3)] + [gteam(12, 60, 3, SK), gteam(12, 60, 2, SK), gteam(12, 30, 6, SK)])

dump(__file__)

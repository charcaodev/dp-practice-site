from pk import *

def _pc(m): return bin(m).count("1")

# ---------------- bitmask ----------------
def spread(grid):
    src, dst = [], []
    for i in range(3):
        for j in range(3):
            src += [(i, j)] * max(0, grid[i][j] - 1)
            if grid[i][j] == 0: dst.append((i, j))
    m = len(dst); INF = float("inf"); dp = [INF] * (1 << m); dp[0] = 0
    for mask in range(1 << m):
        if dp[mask] == INF: continue
        k = _pc(mask)
        if k == m: continue
        a = src[k]
        for j in range(m):
            if not mask >> j & 1:
                c = dp[mask] + abs(a[0] - dst[j][0]) + abs(a[1] - dst[j][1])
                if c < dp[mask | 1 << j]: dp[mask | 1 << j] = c
    return dp[-1]
def spread_bf(grid):
    start = tuple(v for r in grid for v in r); goal = (1,) * 9
    seen = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if s == goal: return seen[s]
        for c in range(9):
            if s[c] == 0: continue
            r, cc = divmod(c, 3)
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, cc + dc
                if 0 <= nr < 3 and 0 <= nc < 3:
                    t = list(s); t[c] -= 1; t[nr * 3 + nc] += 1; t = tuple(t)
                    if t not in seen: seen[t] = seen[s] + 1; q.append(t)
def rstones():
    g = [0] * 9
    for _ in range(9): g[ri(0, 8)] += 1
    return [g[0:3], g[3:6], g[6:9]]
check(spread, spread_bf, lambda: [rstones()], n=25)
P(2850, "minimumMoves", [["grid", "number[][]"]], "number",
"""A 3 × 3 board holds exactly 9 stones in total; `grid[i][j]` is the number of stones on cell `(i, j)`, and some cells may hold several. In one move you pick up a single stone and put it on a cell that shares a side with its current cell. Return the fewest moves needed so that every cell holds exactly one stone.

Constraints: `grid` is 3 × 3, 0 ≤ grid[i][j] ≤ 9, and the entries sum to 9.""", spread,
 [[[[2, 1, 1], [1, 1, 1], [1, 1, 0]]], [[[0, 4, 0], [1, 1, 1], [0, 2, 0]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]],
  [[[9, 0, 0], [0, 0, 0], [0, 0, 0]]], [[[0, 0, 0], [0, 9, 0], [0, 0, 0]]], [[[0, 0, 0], [0, 0, 0], [0, 0, 9]]]] + [[rstones()] for _ in range(8)])

def selfdiv(n):
    dp = [0] * (1 << n); dp[0] = 1
    for mask in range(1 << n):
        if not dp[mask]: continue
        i = _pc(mask) + 1
        for v in range(1, n + 1):
            if not mask >> (v - 1) & 1 and math.gcd(v, i) == 1: dp[mask | 1 << (v - 1)] += dp[mask]
    return dp[-1]
def selfdiv_bf(n):
    return sum(all(math.gcd(p[i], i + 1) == 1 for i in range(n)) for p in permutations(range(1, n + 1)))
for _n in range(1, 9): assert selfdiv(_n) == selfdiv_bf(_n)
P(2992, "selfDivisiblePermutationCount", [["n", "number"]], "number",
"""Count the arrangements `a[1..n]` of the numbers 1 to `n` (positions numbered from 1) in which, at every position `i`, the value `a[i]` and the index `i` have greatest common divisor 1.

Constraints: 1 ≤ n ≤ 12.""", selfdiv, [[1], [2], [3], [4], [5], [7], [8], [9], [10], [11], [12]])

def minperm(nums):
    n = len(nums); full = (1 << n) - 1; INF = float("inf")
    f = [[INF] * n for _ in range(1 << n)]
    for last in range(n): f[full][last] = abs(last - nums[0])
    for mask in range(full - 1, 0, -1):
        if not mask & 1: continue
        fm = f[mask]
        for last in range(n):
            if not mask >> last & 1: continue
            best = INF
            for nx in range(n):
                if not mask >> nx & 1:
                    c = abs(last - nums[nx]) + f[mask | 1 << nx][nx]
                    if c < best: best = c
            fm[last] = best
    res = [0]; mask = 1; last = 0
    while mask != full:
        for nx in range(n):
            if not mask >> nx & 1 and abs(last - nums[nx]) + f[mask | 1 << nx][nx] == f[mask][last]:
                res.append(nx); mask |= 1 << nx; last = nx; break
    return res
def minperm_bf(nums):
    n = len(nums); best = None; arg = None
    for p in permutations(range(n)):
        s = sum(abs(p[i] - nums[p[(i + 1) % n]]) for i in range(n))
        if best is None or s < best: best, arg = s, list(p)
    return arg
def rperm(n): p = list(range(n)); R.shuffle(p); return p
check(minperm, minperm_bf, lambda: [rperm(ri(2, 7))], n=120)
P(3149, "findPermutation", [["nums", "number[]"]], "number[]",
"""`nums` is an arrangement of the numbers 0 to `n − 1`. For another arrangement `perm` of 0 to `n − 1`, define its score as the sum over all `i` of `|perm[i] − nums[perm[(i + 1) mod n]]|` (the last position wraps around to the first). Return the arrangement `perm` with the smallest score; if several reach it, return the lexicographically smallest one.

Constraints: 2 ≤ n ≤ 11, `nums` is a permutation of 0..n − 1.""", minperm,
 [[[2, 0, 1]], [[1, 2, 0, 3]], [[0, 1]], [[1, 0]], [[3, 2, 1, 0]], [[0, 1, 2, 3, 4, 5]]] + [[rperm(ri(4, 9))] for _ in range(5)] + [[rperm(11)]])

def selcells(grid):
    pos = defaultdict(int)
    for r, row in enumerate(grid):
        for v in row: pos[v] |= 1 << r
    dp = {0: 0}
    for v, rows in pos.items():
        nd = dict(dp)
        for mask, s in dp.items():
            free = rows & ~mask
            while free:
                b = free & -free; free ^= b
                k = mask | b
                if nd.get(k, -1) < s + v: nd[k] = s + v
        dp = nd
    return max(dp.values())
def selcells_bf(grid):
    def go(r, used):
        if r == len(grid): return 0
        best = go(r + 1, used)
        for v in set(grid[r]):
            if v not in used: best = max(best, v + go(r + 1, used | {v}))
        return best
    return go(0, frozenset())
check(selcells, selcells_bf, lambda: [grid(ri(1, 5), ri(1, 4), 1, 8)])
P(3276, "maxScore", [["grid", "number[][]"]], "number",
"""Choose one or more cells of the positive-integer matrix `grid` so that no two chosen cells lie in the same row and no two chosen cells hold the same value. The score is the sum of the chosen values. Return the largest possible score.

Constraints: 1 ≤ rows, columns ≤ 10, 1 ≤ grid[i][j] ≤ 100.""", selcells,
 [[[[5, 9], [9, 2], [5, 4]]], [[[6, 6, 1], [6, 3, 3]]], [[[5]]], [[[7, 7], [7, 7], [7, 7]]], [[[1], [2], [3], [4]]]]
 + [[grid(ri(1, 10), ri(1, 10), 1, ri(10, 100))] for _ in range(6)] + [[grid(10, 10, 1, 100)], [grid(10, 10, 1, 15)]])

def locks(strength, K):
    n = len(strength); INF = float("inf"); dp = [INF] * (1 << n); dp[0] = 0
    for mask in range(1 << n):
        x = 1 + K * _pc(mask)
        for i in range(n):
            if not mask >> i & 1:
                c = dp[mask] + (strength[i] + x - 1) // x
                if c < dp[mask | 1 << i]: dp[mask | 1 << i] = c
    return dp[-1]
def locks_bf(strength, K):
    best = None
    for p in permutations(strength):
        t = 0; x = 1
        for s in p:
            e = 0
            while e < s: e += x; t += 1
            x += K
        best = t if best is None else min(best, t)
    return best
check(locks, locks_bf, lambda: [arr(ri(1, 5), 1, 30), ri(1, 5)])
P(3376, "findMinimumTime", [["strength", "number[]"], ["K", "number"]], "number",
"""You must break `n` locks in any order; lock `i` needs `strength[i]` energy. Your sword starts with energy 0 and a growth factor `X = 1`. At the end of every minute the energy rises by `X`. As soon as the energy is at least the strength of the lock you are working on, you break it; the energy then resets to 0 and `X` increases by `K`. Return the minimum number of minutes to break every lock.

Constraints: 1 ≤ n ≤ 8, 1 ≤ K ≤ 10, 1 ≤ strength[i] ≤ 10⁶.""", locks,
 [[[5, 2, 6], 1], [[9, 1], 3], [[7], 3], [[1, 1, 1, 1], 10], [[10**6] * 8, 1], [[10**6] * 8, 10]]
 + [[arr(ri(1, 8), 1, 10**6), ri(1, 10)] for _ in range(6)] + [[arr(8, 1, 100), ri(1, 10)] for _ in range(2)])

def incs(nums, target):
    m = len(target); full = (1 << m) - 1
    L = [1] * (1 << m)
    for mask in range(1, 1 << m):
        b = (mask & -mask).bit_length() - 1
        a = L[mask & (mask - 1)]; L[mask] = a * target[b] // math.gcd(a, target[b])
    INF = float("inf"); dp = [INF] * (1 << m); dp[0] = 0
    for x in nums:
        cost = [0] + [(-x) % L[s] for s in range(1, 1 << m)]
        nd = dp[:]
        for mask in range(1 << m):
            if dp[mask] == INF: continue
            rest = full & ~mask; s = rest
            while s:
                c = dp[mask] + cost[s]
                if c < nd[mask | s]: nd[mask | s] = c
                s = (s - 1) & rest
        dp = nd
    return dp[full]
def incs_bf(nums, target):
    best = None
    for ch in product(range(len(nums)), repeat=len(target)):
        tot = 0
        for i in set(ch):
            l = 1
            for t, c in zip(target, ch):
                if c == i: l = l * t // math.gcd(l, t)
            tot += (-nums[i]) % l
        best = tot if best is None or tot < best else best
    return best
check(incs, incs_bf, lambda: [arr(ri(1, 4), 1, 30), arr(ri(1, 4), 1, 12)])
P(3444, "minimumIncrements", [["nums", "number[]"], ["target", "number[]"]], "number",
"""In one operation you may add 1 to any element of `nums`. Return the fewest operations after which every value in `target` divides at least one element of `nums` (one element may serve several targets).

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ target.length ≤ 4, target.length ≤ nums.length, 1 ≤ nums[i], target[i] ≤ 10⁴.""", incs,
 [[[5, 11], [3, 4]], [[2, 13, 6], [6]], [[14, 20], [7, 10]], [[1], [1]], [[1, 1, 1, 1], [9973, 9967, 9949, 9941]], [[5, 5, 5, 5], [2, 3, 4, 6]]]
 + [[arr(ri(4, 300), 1, 10**4), arr(ri(1, 4), 1, R.choice([20, 10**4]))] for _ in range(6)] + [[arr(3000, 1, 10**4), arr(4, 1, 10**4)]])

def topo(n, edges, score):
    pre = [0] * n
    for u, v in edges: pre[v] |= 1 << u
    dp = [-1] * (1 << n); dp[0] = 0
    for mask in range(1 << n):
        if dp[mask] < 0: continue
        k = _pc(mask) + 1
        for v in range(n):
            if not mask >> v & 1 and pre[v] & mask == pre[v]:
                c = dp[mask] + score[v] * k
                if c > dp[mask | 1 << v]: dp[mask | 1 << v] = c
    return dp[-1]
def topo_bf(n, edges, score):
    best = 0
    for p in permutations(range(n)):
        at = {v: i for i, v in enumerate(p)}
        if all(at[u] < at[v] for u, v in edges): best = max(best, sum(score[v] * (i + 1) for i, v in enumerate(p)))
    return best
def rdag(n, dens, hi):
    order = list(range(n)); R.shuffle(order)
    e = [[order[i], order[j]] for i in range(n) for j in range(i + 1, n) if R.random() < dens]
    R.shuffle(e)
    return [n, e, arr(n, 1, hi)]
check(topo, topo_bf, lambda: rdag(ri(1, 6), R.random(), 20))
P(3530, "maxProfit", [["n", "number"], ["edges", "number[][]"], ["score", "number[]"]], "number",
"""A directed acyclic graph has nodes 0..`n − 1`; each `edges[i] = [u, v]` means `u` must be processed before `v`. You process all nodes one at a time in an order that respects every edge. The node processed in position `p` (counting from 1) earns `score[node] · p`. Return the largest total you can earn.

Constraints: 1 ≤ n ≤ 15, 0 ≤ edges.length ≤ n·(n − 1)/2, the graph has no cycles or repeated edges, 1 ≤ score[i] ≤ 10⁵.""", topo,
 [[3, [[1, 0]], [4, 1, 2]], [4, [[0, 2], [1, 2]], [5, 1, 3, 2]], [1, [], [5]], [4, [], [4, 3, 2, 1]], [4, [[0, 1], [1, 2], [2, 3]], [9, 1, 1, 1]]]
 + [rdag(ri(5, 12), R.random() * 0.5, 10**5) for _ in range(5)] + [rdag(15, 0.1, 10**5), rdag(15, 0.03, 10**5)])

def concat(nums, k):
    n = len(nums); full = (1 << n) - 1
    order = sorted(range(n), key=lambda i: nums[i])
    pw = [pow(10, len(str(x)), k) for x in nums]; md = [x % k for x in nums]
    @lru_cache(None)
    def ok(mask, r):
        if mask == full: return r == 0
        return any(not mask >> i & 1 and ok(mask | 1 << i, (r * pw[i] + md[i]) % k) for i in range(n))
    if not ok(0, 0): return []
    res = []; mask = 0; r = 0
    while mask != full:
        for i in order:
            if not mask >> i & 1:
                r2 = (r * pw[i] + md[i]) % k
                if ok(mask | 1 << i, r2): res.append(nums[i]); mask |= 1 << i; r = r2; break
    return res
def concat_bf(nums, k):
    for p in permutations(sorted(nums)):
        if int("".join(map(str, p))) % k == 0: return list(p)
    return []
check(concat, concat_bf, lambda: [arr(ri(1, 6), 1, R.choice([9, 200])), ri(1, 30)])
P(3533, "concatenatedDivisibility", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Arrange all elements of `nums` in some order and write their decimal forms one after another to get one large number. Return the arrangement whose large number is divisible by `k`; if several work, return the one that is lexicographically smallest as a list of integers. If none works, return an empty list.

Constraints: 1 ≤ nums.length ≤ 9, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 50.""", concat,
 [[[21, 4, 7], 7], [[15, 6], 3], [[2, 4, 8], 5], [[7], 7], [[7], 3], [[11, 11, 11], 37]]
 + [[arr(ri(3, 9), 1, R.choice([9, 99, 10**5])), ri(1, 50)] for _ in range(6)] + [[arr(9, 1, 10**5), 49], [arr(9, 1, 10**5), 50]])

def palpath(n, edges, label):
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    seen = set(); st = []
    for v in range(n): st.append((v, v, 1 << v))
    for u, v in edges:
        if label[u] == label[v]:
            a, b = min(u, v), max(u, v); st.append((a, b, 1 << u | 1 << v))
    best = 1
    for s in st: seen.add(s)
    while st:
        l, r, m = st.pop()
        c = _pc(m)
        if c > best: best = c
        for a in adj[l]:
            if m >> a & 1: continue
            for b in adj[r]:
                if b == a or m >> b & 1 or label[a] != label[b]: continue
                x, y = (a, b) if a < b else (b, a)
                s = (x, y, m | 1 << a | 1 << b)
                if s not in seen: seen.add(s); st.append(s)
    return best
def palpath_bf(n, edges, label):
    adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    best = 0
    def dfs(v, path, vis):
        nonlocal best
        s = "".join(label[x] for x in path)
        if s == s[::-1]: best = max(best, len(path))
        for w in adj[v]:
            if w not in vis: dfs(w, path + [w], vis | {w})
    for v in range(n): dfs(v, [v], {v})
    return best
def rgraph(n, dens, abc):
    e = [[i, j] if R.random() < .5 else [j, i] for i in range(n) for j in range(i + 1, n) if R.random() < dens]
    R.shuffle(e)
    return [n, e, word(n, abc)]
check(palpath, palpath_bf, lambda: rgraph(ri(1, 7), R.random(), "ab"))
P(3615, "maxLen", [["n", "number"], ["edges", "number[][]"], ["label", "string"]], "number",
"""An undirected graph has nodes 0..`n − 1`, edges given as `[u, v]` pairs, and node `i` carries the letter `label[i]`. A path is a sequence of nodes where consecutive nodes are joined by an edge and no node appears twice. Return the largest number of nodes on a path whose letters, read in order, form a palindrome.

Constraints: 1 ≤ n ≤ 10, the graph has no self-loops or repeated edges, `label` has length `n` and contains lowercase English letters.""", palpath,
 [[4, [[0, 1], [1, 2], [2, 3]], "xyyx"], [4, [[0, 1], [0, 2], [0, 3]], "bacb"], [3, [[0, 1], [1, 2]], "pqr"], [1, [], "z"], [5, [], "aaaaa"],
  [10, [[i, i + 1] for i in range(9)], "abcdeedcba"]]
 + [rgraph(ri(4, 9), R.random() * 0.6, R.choice(["ab", "abc"])) for _ in range(5)] + [rgraph(10, 0.6, "ab"), rgraph(10, 0.4, "ab")])

def noshare(nums):
    B = 12; full = (1 << B) - 1; best = [0] * (1 << B)
    for x in nums:
        if x > best[x]: best[x] = x
    for b in range(B):
        bit = 1 << b
        for m in range(1 << B):
            if m & bit and best[m ^ bit] > best[m]: best[m] = best[m ^ bit]
    return max(x * best[full ^ x] for x in nums)
def noshare_bf(nums):
    n = len(nums)
    return max([nums[i] * nums[j] for i in range(n) for j in range(i + 1, n) if nums[i] & nums[j] == 0] + [0])
check(noshare, noshare_bf, lambda: [arr(ri(2, 10), 1, R.choice([16, 4000]))])
P(3670, "maxProduct", [["nums", "number[]"]], "number",
"""Return the largest product `nums[i] · nums[j]` over pairs of different indices `i ≠ j` whose values share no set bit in binary (`nums[i] AND nums[j] = 0`). If no such pair exists, return 0.

Constraints: 2 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 4000.""", noshare,
 [[[10, 5, 12, 3]], [[6, 3, 7]], [[9, 2, 16]], [[3, 3]], [[7, 7, 7, 1]], [[4000, 95]]]
 + [[arr(ri(2, 400), 1, 4000)] for _ in range(6)] + [[arr(3500, 1, 4000)], [[R.choice([3, 7, 15, 5, 6]) for _ in range(4000)]]])

# ---------------- digit DP ----------------
def uniq(n):
    if n == 0: return 1
    tot, cur = 10, 9
    for i in range(1, n):
        cur *= 10 - i; tot += cur
    return tot
def uniq_bf(n): return sum(len(set(str(x))) == len(str(x)) for x in range(10 ** n))
for _n in range(0, 6): assert uniq(_n) == uniq_bf(_n)
P(357, "countNumbersWithUniqueDigits", [["n", "number"]], "number",
"""Return how many integers `x` with `0 ≤ x < 10ⁿ` have no repeated digit in their decimal form.

Constraints: 0 ≤ n ≤ 8.""", uniq, [[3], [0], [1], [2], [4], [5], [6], [7], [8]])

def nocons(n):
    bits = bin(n)[2:]; L = len(bits)
    f = [1, 2]
    for _ in range(L): f.append(f[-1] + f[-2])
    res = 0; prev = 0
    for i, c in enumerate(bits):
        if c == "1":
            res += f[L - i - 1]
            if prev: return res
            prev = 1
        else: prev = 0
    return res + 1
def nocons_bf(n): return sum("11" not in bin(x) for x in range(n + 1))
check(nocons, nocons_bf, lambda: [ri(1, 3000)])
P(600, "findIntegers", [["n", "number"]], "number",
"""Return how many integers in the range `[0, n]` have a binary form with no two adjacent 1 bits.

Constraints: 1 ≤ n ≤ 10⁹.""", nocons,
 [[9], [1], [4], [2], [3], [10**9], [2**29 - 1], [2**29], [0b1010101010101010101010101010]] + [[ri(1, 10**9)] for _ in range(4)])

ROT = {"0": "0", "1": "1", "8": "8", "2": "5", "5": "2", "6": "9", "9": "6"}
def rotd(n):
    s = str(n); L = len(s)
    @lru_cache(None)
    def go(i, tight, diff):
        if i == L: return int(diff)
        hi = int(s[i]) if tight else 9; tot = 0
        for d in range(hi + 1):
            c = str(d)
            if c not in ROT: continue
            tot += go(i + 1, tight and d == hi, diff or c in "2569")
        return tot
    return go(0, True, False)
def rotd_bf(n):
    def good(x):
        s = str(x)
        return all(c in ROT for c in s) and "".join(ROT[c] for c in s) != s
    return sum(good(x) for x in range(1, n + 1))
check(rotd, rotd_bf, lambda: [ri(1, 3000)])
P(788, "rotatedDigits", [["n", "number"]], "number",
"""Turn a number upside down digit by digit: 0, 1 and 8 stay the same, 2 and 5 swap, 6 and 9 swap, and 3, 4, 7 cannot be turned. A number is good if every digit can be turned and the turned number differs from the original. Return how many integers from 1 to `n` are good.

Constraints: 1 ≤ n ≤ 10⁹.""", rotd,
 [[25], [1], [100], [857], [10**9], [999999999], [222222222]] + [[ri(1, 10**9)] for _ in range(4)])

def atmost(digits, n):
    s = str(n); L = len(s); D = [int(d) for d in digits]; k = len(D)
    res = sum(k ** i for i in range(1, L))
    for i, c in enumerate(s):
        x = int(c)
        res += sum(d < x for d in D) * k ** (L - i - 1)
        if x not in D: return res
    return res + 1
def atmost_bf(digits, n):
    return sum(set(str(x)) <= set(digits) for x in range(1, n + 1))
def rdigits(): return sorted(R.sample("123456789", ri(1, 9)))
check(atmost, atmost_bf, lambda: [rdigits(), ri(1, 3000)])
P(902, "atMostNGivenDigitSet", [["digits", "string[]"], ["n", "number"]], "number",
"""`digits` is a sorted list of distinct single-character strings from `"1"` to `"9"`. You may write positive integers using only these digits, each as often as you like. Return how many such integers are at most `n`.

Constraints: 1 ≤ digits.length ≤ 9, 1 ≤ n ≤ 10⁹.""", atmost,
 [[["2", "6"], 70], [["1", "5", "8"], 600], [["7"], 8], [["5"], 4], [["1", "2", "3", "4", "5", "6", "7", "8", "9"], 10**9], [["9"], 999999999]]
 + [[rdigits(), ri(1, 10**9)] for _ in range(6)])

def dcount(d, low, high):
    def f(n):  # occurrences of d in 1..n
        if n <= 0: return 0
        tot = 0; p = 1
        while p <= n:
            hi, cur, lo = n // (p * 10), n // p % 10, n % p
            if d:
                tot += hi * p + (p if cur > d else lo + 1 if cur == d else 0)
            else:
                if hi == 0: break
                tot += (hi - 1) * p + (p if cur > 0 else lo + 1)
            p *= 10
        return tot
    return f(high) - f(low - 1)
def dcount_bf(d, low, high): return sum(str(x).count(str(d)) for x in range(low, high + 1))
def rdc():
    a, b = sorted((ri(1, 3000), ri(1, 3000))); return [ri(0, 9), a, b]
check(dcount, dcount_bf, rdc)
P(1067, "digitsCount", [["d", "number"], ["low", "number"], ["high", "number"]], "number",
"""Write down every integer from `low` to `high` inclusive in decimal (no leading zeros). Return how many times the digit `d` appears in total.

Constraints: 0 ≤ d ≤ 9, 1 ≤ low ≤ high ≤ 2·10⁸.""", dcount,
 [[2, 1, 25], [0, 95, 105], [5, 50, 60], [0, 1, 9], [7, 7, 7], [0, 1, 2 * 10**8], [9, 1, 2 * 10**8]]
 + [[ri(0, 9)] + sorted((ri(1, 2 * 10**8), ri(1, 2 * 10**8))) for _ in range(5)])

def goodstr(n, s1, s2, evil):
    m = len(evil); fail = [0] * m
    for i in range(1, m):
        j = fail[i - 1]
        while j and evil[i] != evil[j]: j = fail[j - 1]
        if evil[i] == evil[j]: j += 1
        fail[i] = j
    nxt = [[0] * 26 for _ in range(m)]
    for st in range(m):
        for c in range(26):
            j = st; ch = chr(97 + c)
            while j and evil[j] != ch: j = fail[j - 1]
            if evil[j] == ch: j += 1
            nxt[st][c] = j
    @lru_cache(None)
    def go(i, st, tl, th):
        if st == m: return 0
        if i == n: return 1
        lo = ord(s1[i]) - 97 if tl else 0; hi = ord(s2[i]) - 97 if th else 25
        tot = 0
        for c in range(lo, hi + 1):
            tot += go(i + 1, nxt[st][c], tl and c == lo, th and c == hi)
        return tot % MOD
    return go(0, 0, True, True)
def goodstr_bf(n, s1, s2, evil):
    return sum(s1 <= "".join(t) <= s2 and evil not in "".join(t) for t in product("abcdefghijklmnopqrstuvwxyz", repeat=n)) % MOD
def rgs(n, abc, em):
    a, b = sorted((word(n, abc), word(n, abc))); return [n, a, b, word(ri(1, em), abc)]
check(goodstr, goodstr_bf, lambda: rgs(ri(1, 2), R.choice(["abc", "az", "abcdefghijklmnopqrstuvwxyz"]), 2), n=150)
check(goodstr, goodstr_bf, lambda: rgs(3, R.choice(["ab", "xyz", "abcdefghijklmnopqrstuvwxyz"]), 3), n=15)
P(1397, "findGoodStrings", [["n", "number"], ["s1", "string"], ["s2", "string"], ["evil", "string"]], "number",
"""You are given two strings `s1` and `s2` of length `n` with `s1 ≤ s2` alphabetically, and a string `evil`. Count the strings `s` of length `n` made of lowercase English letters with `s1 ≤ s ≤ s2` (dictionary order) that do not contain `evil` as a contiguous substring. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 50, `s1.length = s2.length = n`, s1 ≤ s2, 1 ≤ evil.length ≤ 10, all strings use lowercase English letters.""", goodstr,
 [[2, "ba", "bz", "bc"], [3, "aaa", "aaz", "aab"], [2, "ka", "mb", "l"], [1, "a", "z", "q"], [5, "aaaaa", "zzzzz", "zzzzzz"], [4, "abcd", "abcd", "bc"],
  [50, "a" * 50, "z" * 50, "abcabcabca"], [50, "a" * 50, "z" * 50, "a"]]
 + [rgs(ri(5, 50), "abcdefghijklmnopqrstuvwxyz", 10) for _ in range(3)] + [rgs(ri(5, 50), "ab", 6) for _ in range(2)])

def special(n):
    s = str(n); L = len(s); res = 0
    for l in range(1, L):
        c = 9
        for i in range(1, l): c *= 10 - i
        res += c
    used = set()
    for i, ch in enumerate(s):
        x = int(ch)
        for d in range(1 if i == 0 else 0, x):
            if d in used: continue
            c = 1
            for j in range(L - i - 1): c *= 10 - (i + 1) - j
            res += c
        if x in used: return res
        used.add(x)
    return res + 1
def special_bf(n): return sum(len(set(str(x))) == len(str(x)) for x in range(1, n + 1))
check(special, special_bf, lambda: [ri(1, 3000)])
check(special, special_bf, lambda: [ri(1, 30000)], n=5)
P(2376, "countSpecialNumbers", [["n", "number"]], "number",
"""Call a positive integer special if all of its decimal digits are different. Return how many special integers lie in the range `[1, n]`.

Constraints: 1 ≤ n ≤ 2·10⁹.""", special,
 [[25], [9], [115], [1], [10], [11], [2 * 10**9], [9876543210 // 5], [1234567890]] + [[ri(1, 2 * 10**9)] for _ in range(4)])

def dsum(num1, num2, min_sum, max_sum):
    def f(N):  # count x in [0, N] with digit sum in [min_sum, max_sum]
        if N < 0: return 0
        s = str(N); cnt = [0] * (max_sum + 1); tight = 0
        for ch in s:
            x = int(ch); nc = [0] * (max_sum + 1)
            for t in range(max_sum + 1):
                if cnt[t]:
                    for d in range(10):
                        if t + d > max_sum: break
                        nc[t + d] += cnt[t]
            for d in range(x):
                if tight + d <= max_sum: nc[tight + d] += 1
            cnt = [v % MOD for v in nc]; tight += x
        tot = sum(cnt[min_sum:]) + (min_sum <= tight <= max_sum)
        return tot
    return (f(int(num2)) - f(int(num1) - 1)) % MOD
def dsum_bf(num1, num2, mn, mx):
    return sum(mn <= sum(map(int, str(x))) <= mx for x in range(int(num1), int(num2) + 1)) % MOD
def rds(hi, smax):
    a, b = sorted((ri(1, hi), ri(1, hi))); x, y = sorted((ri(1, smax), ri(1, smax))); return [str(a), str(b), x, y]
check(dsum, dsum_bf, lambda: rds(3000, 30))
def bigs(L): return str(ri(1, 9)) + "".join(str(ri(0, 9)) for _ in range(L - 1))
def rbig():
    a, b = sorted((int(bigs(ri(1, 22))), int(bigs(ri(1, 22))))); x, y = sorted((ri(1, 200), ri(1, 200))); return [str(a), str(b), x, y]
P(2719, "count", [["num1", "string"], ["num2", "string"], ["min_sum", "number"], ["max_sum", "number"]], "number",
"""`num1` and `num2` are decimal strings of positive integers with `num1 ≤ num2`. Count the integers `x` with `num1 ≤ x ≤ num2` whose digit sum lies between `min_sum` and `max_sum` inclusive. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ num1 ≤ num2 ≤ 10²², no leading zeros, 1 ≤ min_sum ≤ max_sum ≤ 200.""", dsum,
 [["5", "30", 3, 6], ["100", "120", 1, 2], ["10", "99", 9, 9], ["7", "7", 8, 8], ["1", "10000000000000000000000", 1, 200], ["1", "10000000000000000000000", 100, 100],
  ["99999999999999999999", "9999999999999999999999", 150, 200]] + [rbig() for _ in range(5)])

def stepping(low, high):
    def f(N):  # stepping numbers in [1, N]
        s = str(N); L = len(s)
        @lru_cache(None)
        def go(i, prev, tight, started):
            if i == L: return int(started)
            hi = int(s[i]) if tight else 9; tot = 0
            for d in range(hi + 1):
                if started and abs(d - prev) != 1: continue
                tot += go(i + 1, d, tight and d == hi, started or d > 0)
            return tot % MOD
        return go(0, 0, True, False)
    lo = int(low)
    return (f(int(high)) - (f(lo - 1) if lo > 1 else 0)) % MOD
def isstep(x):
    s = str(x); return all(abs(int(a) - int(b)) == 1 for a, b in zip(s, s[1:]))
def stepping_bf(low, high): return sum(isstep(x) for x in range(int(low), int(high) + 1)) % MOD
def rst(hi):
    a, b = sorted((ri(1, hi), ri(1, hi))); return [str(a), str(b)]
check(stepping, stepping_bf, lambda: rst(5000))
def rstbig():
    a, b = sorted((int(bigs(ri(1, 100))), int(bigs(ri(1, 100))))); return [str(a), str(b)]
P(2801, "countSteppingNumbers", [["low", "string"], ["high", "string"]], "number",
"""A stepping number is a positive integer in which every pair of adjacent decimal digits differs by exactly 1 (single-digit numbers count). Given decimal strings `low ≤ high` without leading zeros, return how many stepping numbers lie in `[low, high]`, modulo 10⁹ + 7.

Constraints: 1 ≤ low ≤ high < 10¹⁰⁰, both without leading zeros.""", stepping,
 [["1", "25"], ["80", "125"], ["11", "11"], ["13", "20"], ["1", "9" * 100], ["1" + "0" * 99, "9" * 100], ["1010101010", "9898989898"]] + [rstbig() for _ in range(5)])

def beautiful(low, high, k):
    def f(N):
        s = str(N); L = len(s)
        @lru_cache(None)
        def go(i, rem, diff, tight, started):
            if i == L: return int(started and diff == 0 and rem == 0)
            hi = int(s[i]) if tight else 9; tot = 0
            for d in range(hi + 1):
                st = started or d > 0
                nd = diff + ((1 if d % 2 else -1) if st else 0)
                if abs(nd) > L - i: continue
                tot += go(i + 1, (rem * 10 + d) % k, nd, tight and d == hi, st)
            return tot
        return go(0, 0, 0, True, False)
    return f(high) - f(low - 1)
def beautiful_bf(low, high, k):
    def ok(x):
        s = str(x); e = sum(int(c) % 2 == 0 for c in s); return x % k == 0 and 2 * e == len(s)
    return sum(ok(x) for x in range(low, high + 1))
def rbe(hi):
    a, b = sorted((ri(1, hi), ri(1, hi))); return [a, b, ri(1, 20)]
check(beautiful, beautiful_bf, lambda: rbe(3000))
P(2827, "numberOfBeautifulIntegers", [["low", "number"], ["high", "number"], ["k", "number"]], "number",
"""A positive integer is beautiful if its decimal form has as many even digits as odd digits and it is divisible by `k`. Return how many beautiful integers lie in `[low, high]`.

Constraints: 1 ≤ low ≤ high ≤ 10⁹, 1 ≤ k ≤ 20.""", beautiful,
 [[10, 40, 4], [1000, 1100, 5], [5, 5, 2], [1, 9, 1], [1, 10**9, 1], [1, 10**9, 20], [10**8, 10**9, 7]] + [rbe(10**9) for _ in range(5)])

def powerful(start, finish, limit, s):
    L = len(s); sv = int(s); P10 = 10 ** L
    def cnt_le(P):  # count p in [0, P] with all digits <= limit
        if P < 0: return 0
        t = str(P); res = 0; m = len(t)
        for i, c in enumerate(t):
            x = int(c)
            res += min(x, limit + 1) * (limit + 1) ** (m - i - 1)
            if x > limit: return res
        return res + 1
    def f(N):
        if N < sv: return 0
        return cnt_le((N - sv) // P10)
    return f(finish) - f(start - 1)
def powerful_bf(start, finish, limit, s):
    return sum(str(x).endswith(s) and all(int(c) <= limit for c in str(x)) for x in range(start, finish + 1))
def rpw(hi):
    a, b = sorted((ri(1, hi), ri(1, hi))); lim = ri(1, 9)
    s = str(ri(1, lim)) + "".join(str(ri(0, lim)) for _ in range(ri(0, len(str(b)) - 1)))
    return [a, b, lim, s]
check(powerful, powerful_bf, lambda: rpw(5000))
P(2999, "numberOfPowerfulInt", [["start", "number"], ["finish", "number"], ["limit", "number"], ["s", "string"]], "number",
"""A positive integer is powerful if its decimal form ends with the string `s` and none of its digits exceeds `limit`. Return how many powerful integers lie in `[start, finish]`. The string `s` has no leading zeros and none of its digits exceeds `limit`.

Constraints: 1 ≤ start ≤ finish ≤ 10¹⁵, 1 ≤ limit ≤ 9, 1 ≤ s.length ≤ number of digits of `finish`, `s` consists of digits.""", powerful,
 [[1, 500, 3, "21"], [40, 900, 7, "5"], [10, 99, 2, "300"], [1, 10**15, 9, "1"], [1, 10**15, 1, "1"], [10**14, 10**15, 3, "123"]] + [rpw(10**15) for _ in range(6)])

def pricemax(k, x):
    def total(num):
        t = 0; j = x - 1
        while (1 << j) <= num:
            blk = 1 << (j + 1)
            t += (num + 1) // blk * (1 << j) + max(0, (num + 1) % blk - (1 << j))
            j += x
        return t
    lo, hi = 0, 1
    while total(hi) <= k: hi *= 2
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if total(mid) <= k: lo = mid
        else: hi = mid
    return lo
def pricemax_bf(k, x):
    s = 0; num = 0
    while True:
        b = bin(num + 1)[2:][::-1]
        p = sum(1 for i in range(len(b)) if (i + 1) % x == 0 and b[i] == "1")
        if s + p > k: return num
        s += p; num += 1
check(pricemax, pricemax_bf, lambda: [ri(1, 2000), ri(1, 8)])
P(3007, "findMaximumNumber", [["k", "number"], ["x", "number"]], "number",
"""Number the bits of a positive integer from 1 at the least significant end. The price of `num` is the number of positions `i` with `i` divisible by `x` where bit `i` of `num` is 1. Return the largest `num` such that the prices of 1, 2, …, `num` add up to at most `k`.

Constraints: 1 ≤ k ≤ 10¹⁵, 1 ≤ x ≤ 8.""", pricemax,
 [[12, 1], [10, 2], [1, 8], [1, 1], [10**15, 1], [10**15, 8], [123456789, 3]] + [[ri(1, 10**15), ri(1, 8)] for _ in range(5)])

def ucnt(a, b): return sum(len(set(str(x))) == len(str(x)) for x in range(a, b + 1))
def ucnt_bf(a, b): return special(b) - special(a - 1) if a > 1 else special(b)
check(ucnt, ucnt_bf, lambda: sorted((ri(1, 1000), ri(1, 1000))))
P(3032, "numberCount", [["a", "number"], ["b", "number"]], "number",
"""Return how many integers in `[a, b]` have no repeated digit in their decimal form.

Constraints: 1 ≤ a ≤ b ≤ 1000.""", ucnt,
 [[1, 15], [95, 115], [30, 45], [1, 1], [1, 1000], [1000, 1000], [100, 999]] + [sorted((ri(1, 1000), ri(1, 1000))) for _ in range(4)])

dump(__file__)

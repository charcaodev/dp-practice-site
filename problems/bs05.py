from pk import *
from fractions import Fraction

# ======================= 2812 safest path =======================

def maximumSafenessFactor(grid):
    n = len(grid); INF = 10**9
    d = [[INF] * n for _ in range(n)]; q = deque()
    for i in range(n):
        for j in range(n):
            if grid[i][j] == 1: d[i][j] = 0; q.append((i, j))
    while q:
        i, j = q.popleft()
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n and d[a][b] == INF:
                d[a][b] = d[i][j] + 1; q.append((a, b))
    best = [[-1] * n for _ in range(n)]
    best[0][0] = d[0][0]; h = [(-d[0][0], 0, 0)]
    while h:
        v, i, j = heapq.heappop(h); v = -v
        if v < best[i][j]: continue
        if (i, j) == (n - 1, n - 1): return v
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < n and 0 <= b < n:
                w = min(v, d[a][b])
                if w > best[a][b]: best[a][b] = w; heapq.heappush(h, (-w, a, b))
    return best[n - 1][n - 1]
def msf_b(grid):
    n = len(grid); th = [(i, j) for i in range(n) for j in range(n) if grid[i][j]]
    dist = [[min(abs(i - a) + abs(j - b) for a, b in th) for j in range(n)] for i in range(n)]
    for t in range(2 * n, -1, -1):
        if dist[0][0] < t: continue
        seen = {(0, 0)}; st = [(0, 0)]
        while st:
            i, j = st.pop()
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < n and 0 <= b < n and (a, b) not in seen and dist[a][b] >= t:
                    seen.add((a, b)); st.append((a, b))
        if (n - 1, n - 1) in seen: return t
def thiefGrid(n, p):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(n)]
    if not any(map(any, g)): g[ri(0, n - 1)][ri(0, n - 1)] = 1
    return g
check(maximumSafenessFactor, msf_b, lambda: [thiefGrid(ri(1, 6), R.random() * .4)])
P(2812, "maximumSafenessFactor", [["grid", "number[][]"]], "number",
"""You are given an `n x n` grid where `grid[r][c] = 1` marks a thief and `0` an empty cell. There is at least one thief. You walk from `(0, 0)` to `(n - 1, n - 1)`, moving one step up, down, left or right each time, and you may enter any cell, including thief cells.

The safeness of a path is the smallest Manhattan distance `|r1 - r2| + |c1 - c2|` from any cell on the path (endpoints included) to any thief. Return the largest safeness achievable.

Constraints: 1 ≤ n ≤ 60, grid[r][c] is 0 or 1, at least one cell is 1.""", maximumSafenessFactor,
 [[[[1, 0, 0], [0, 0, 0], [0, 0, 1]]], [[[0, 0, 1], [0, 0, 0], [0, 0, 0]]], [[[0, 0, 0, 1], [0, 0, 0, 0], [0, 0, 0, 0], [1, 0, 0, 0]]],
  [[[1]]], [[[0, 0], [0, 1]]]]
 + [[thiefGrid(ri(2, 30), R.random() * .2)] for _ in range(4)] + [[thiefGrid(60, .002)], [thiefGrid(60, .02)]])

# ======================= 2817 =======================

def minAbsoluteDifference(nums, x):
    s = []; best = float("inf")
    for j in range(x, len(nums)):
        bisect.insort(s, nums[j - x])
        k = bisect.bisect_left(s, nums[j])
        if k < len(s): best = min(best, s[k] - nums[j])
        if k: best = min(best, nums[j] - s[k - 1])
    return best
def mad_b(nums, x):
    n = len(nums)
    return min(abs(nums[i] - nums[j]) for i in range(n) for j in range(n) if abs(i - j) >= x)
check(minAbsoluteDifference, mad_b, lambda: (lambda n: [arr(n, 1, 20), ri(0, n - 1)])(ri(1, 9)))
P(2817, "minAbsoluteDifference", [["nums", "number[]"], ["x", "number"]], "number",
"""Return the smallest value of `|nums[i] - nums[j]|` over all index pairs `i`, `j` that are at least `x` apart, that is `|i - j| ≥ x`.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ x < nums.length.""", minAbsoluteDifference,
 [[[4, 3, 2, 4], 2], [[5, 3, 2, 10, 15], 1], [[1, 2, 3, 4], 3], [[7], 0], [[1, 100], 1]]
 + [(lambda n: [arr(n, 1, 10**9), ri(0, n - 1)])(ri(2, 200)) for _ in range(4)]
 + [[arr(2000, 1, 10**9), 500], [arr(3000, 1, 1000), 3]])

# ======================= 2861 =======================

def maxNumberOfAlloys(n, k, budget, composition, stock, cost):
    best = 0
    for comp in composition:
        lo, hi = 0, 2 * 10**8 + 1
        while lo < hi:
            m = (lo + hi + 1) // 2
            c = sum(max(0, m * a - s) * p for a, s, p in zip(comp, stock, cost))
            if c <= budget: lo = m
            else: hi = m - 1
        best = max(best, lo)
    return best
def mna_b(n, k, budget, composition, stock, cost):
    best = 0
    for comp in composition:
        m = 0
        while sum(max(0, (m + 1) * a - s) * p for a, s, p in zip(comp, stock, cost)) <= budget: m += 1
        best = max(best, m)
    return best
def alloyCase(n, k, B, S, C=100):
    return [n, k, ri(0, B), grid(k, n, 1, C), arr(n, 0, S), arr(n, 1, C)]
check(maxNumberOfAlloys, mna_b, lambda: alloyCase(ri(1, 3), ri(1, 3), 30, 10, 5))
P(2861, "maxNumberOfAlloys", [["n", "number"], ["k", "number"], ["budget", "number"], ["composition", "number[][]"], ["stock", "number[]"], ["cost", "number[]"]], "number",
"""A factory uses `n` kinds of metal and has `k` machines. To make one alloy, machine `i` needs `composition[i][j]` units of metal `j` for every `j`. You already own `stock[j]` units of metal `j`, and each extra unit of metal `j` can be bought for `cost[j]` coins. You have `budget` coins.

All alloys must be made on one single machine of your choice. Return the largest number of alloys you can make.

Constraints: 1 ≤ n, k ≤ 60, 0 ≤ budget ≤ 10⁸, 1 ≤ composition[i][j] ≤ 100, 0 ≤ stock[j] ≤ 10⁸, 1 ≤ cost[j] ≤ 100.""", maxNumberOfAlloys,
 [[3, 2, 15, [[1, 1, 1], [1, 1, 10]], [0, 0, 0], [1, 2, 3]], [3, 2, 15, [[1, 1, 1], [1, 1, 10]], [0, 0, 100], [1, 2, 3]],
  [2, 3, 10, [[2, 1], [1, 2], [1, 1]], [1, 1], [5, 5]], [1, 1, 0, [[5]], [4], [1]], [1, 1, 10**8, [[1]], [10**8], [1]]]
 + [alloyCase(ri(1, 6), ri(1, 6), 1000, 50) for _ in range(3)] + [alloyCase(60, 60, 10**8, 10**8), alloyCase(60, 60, 10**8, 1000)])

# ======================= 2940 =======================

def leftmostBuildingQueries(heights, queries):
    n = len(heights); ans = [-1] * len(queries); wait = [[] for _ in range(n)]
    for qi, (a, b) in enumerate(queries):
        if a > b: a, b = b, a
        if a == b or heights[a] < heights[b]: ans[qi] = b
        else: wait[b].append((max(heights[a], heights[b]), qi))
    h = []
    for j in range(n):
        while h and h[0][0] < heights[j]: ans[heapq.heappop(h)[1]] = j
        for item in wait[j]: heapq.heappush(h, item)
    return ans
def lbq_b(heights, queries):
    out = []
    for a, b in queries:
        r = -1
        for j in range(len(heights)):
            if (j == a or (j > a and heights[j] > heights[a])) and (j == b or (j > b and heights[j] > heights[b])): r = j; break
        out.append(r)
    return out
def lbqCase(n, m, H):
    return [arr(n, 1, H), [[ri(0, n - 1), ri(0, n - 1)] for _ in range(m)]]
check(leftmostBuildingQueries, lbq_b, lambda: lbqCase(ri(1, 8), 6, 6))
P(2940, "leftmostBuildingQueries", [["heights", "number[]"], ["queries", "number[][]"]], "number[]",
"""Buildings stand in a row; building `i` has height `heights[i]`. A person in building `i` can move to building `j` only if `i < j` and `heights[i] < heights[j]` (and may repeat such moves, or stay put).

For each query `[a, b]`, Alice starts in building `a` and Bob in building `b`. Return the index of the leftmost building where both of them can end up, or -1 if there is none.

Constraints: 1 ≤ heights.length ≤ 1000, 1 ≤ heights[i] ≤ 10⁹, 1 ≤ queries.length ≤ 700, 0 ≤ a, b < heights.length.""", leftmostBuildingQueries,
 [[[6, 4, 8, 5, 2, 7], [[0, 1], [0, 3], [2, 4], [3, 4], [2, 2]]], [[5, 3, 8, 2, 6, 1, 4, 6], [[0, 7], [3, 5], [5, 2], [3, 0], [1, 6]]], [[1], [[0, 0]]],
  [[5, 4, 3, 2, 1], [[0, 4], [1, 2], [4, 3]]]]
 + [lbqCase(ri(2, 100), 50, R.choice([5, 100])) for _ in range(3)] + [lbqCase(1000, 700, 10**9), [list(range(1000, 0, -1)), [[ri(0, 999), ri(0, 999)] for _ in range(700)]]])

# ======================= 2941 (premium) =======================

def maxGcdSum(nums, k):
    pre = [0] + list(accumulate(nums)); cur = []; best = 0
    for r, x in enumerate(nums):
        nxt = []
        for g, l in cur + [(x, r)]:
            g = math.gcd(g, x)
            if nxt and nxt[-1][0] == g: continue
            nxt.append((g, l))
        cur = nxt
        for g, l in cur:
            if r - l + 1 >= k: best = max(best, (pre[r + 1] - pre[l]) * g)
    return best
def mgs_b(nums, k):
    n = len(nums)
    return max(sum(nums[i:j]) * reduce(math.gcd, nums[i:j]) for i in range(n) for j in range(i + k, n + 1))
check(maxGcdSum, mgs_b, lambda: (lambda n: [[R.choice([2, 3, 4, 6, 8, 12, 5, 9]) for _ in range(n)], ri(1, n)])(ri(1, 9)))
P(2941, "maxGcdSum", [["nums", "number[]"], ["k", "number"]], "number",
"""The gcd-sum of an array is the sum of its elements multiplied by the greatest common divisor of its elements. Return the largest gcd-sum of any subarray of `nums` that has at least `k` elements.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ nums.length.""", maxGcdSum,
 [[[2, 1, 4, 4, 4, 2], 2], [[7, 3, 9, 4], 1], [[6, 4, 8], 3], [[5], 1], [[10**6] * 4, 2]]
 + [(lambda n: [[R.choice([6, 12, 18, 9, 24, 36, 7]) * ri(1, 3) for _ in range(n)], ri(1, n)])(ri(2, 100)) for _ in range(3)]
 + [[arr(2000, 1, 10**6), 3], [[R.choice([2, 4, 8, 16]) * 1000 for _ in range(2000)], 100]])

# ======================= 2967 =======================

def isPal(v): s = str(v); return s == s[::-1]
def minimumCost2967(nums):
    a = sorted(nums); m = a[(len(a) - 1) // 2]
    s = str(m); L = len(s); half = int(s[:(L + 1) // 2])
    cand = {10**(L - 1) - 1, 10**L + 1}
    for h in (half - 1, half, half + 1):
        hs = str(h)
        cand.add(int(hs + (hs[:-1] if L % 2 else hs)[::-1]))
    cand = [c for c in cand if 1 <= c < 10**9 and isPal(c)]
    return min(sum(abs(x - c) for x in nums) for c in cand)
PALS = [v for v in range(1, 2000) if isPal(v)]
def mc_b(nums): return min(sum(abs(x - c) for x in nums) for c in PALS)
check(minimumCost2967, mc_b, lambda: [arr(ri(1, 7), 1, R.choice([20, 300, 1500]))], 400)
def mc_b2(nums):
    a = sorted(nums); m = a[(len(a) - 1) // 2]; u = m; d = m
    while not isPal(u): u += 1
    while d > 0 and not isPal(d): d -= 1
    return min(sum(abs(x - c) for x in nums) for c in (u, d) if c > 0)
check(minimumCost2967, mc_b2, lambda: [arr(ri(1, 7), 1, 10**6)], 300)
P(2967, "minimumCost", [["nums", "number[]"]], "number",
"""A palindromic number reads the same forwards and backwards (for example 121, 7, 2332). You must turn every element of `nums` into the same value `y`, where `y` is a positive palindromic number less than 10⁹. Changing `nums[i]` to `y` costs `|nums[i] - y|`. Return the minimum total cost.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", minimumCost2967,
 [[[1, 2, 3, 4, 5]], [[10, 12, 13, 14, 15]], [[22, 33, 22, 33, 22]], [[10**9]], [[1000, 1000]], [[99, 101]]]
 + [[arr(ri(1, 50), 1, R.choice([100, 10**5, 10**9]))] for _ in range(3)] + [[arr(2000, 1, 10**9)], [arr(1000, 123400, 123499)]])

# ======================= 3048 / 3049 =======================

def earliestSecondToMarkIndices(nums, changeIndices):
    n, m = len(nums), len(changeIndices)
    def ok(s):
        last = {}
        for t in range(s): last[changeIndices[t]] = t
        if len(last) < n: return False
        avail = 0
        for t in range(s):
            i = changeIndices[t]
            if last[i] == t:
                if avail < nums[i - 1]: return False
                avail -= nums[i - 1]
            else: avail += 1
        return True
    if not ok(m): return -1
    lo, hi = 1, m
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def esm1_b(nums, changeIndices):
    n = len(nums); full = (1 << n) - 1; st = {(tuple(nums), 0)}
    for s, c in enumerate(changeIndices, 1):
        nx = set()
        for v, mk in st:
            nx.add((v, mk))
            for i in range(n):
                if v[i]: w = list(v); w[i] -= 1; nx.add((tuple(w), mk))
            if v[c - 1] == 0: nx.add((v, mk | 1 << (c - 1)))
        st = nx
        if any(mk == full for _, mk in st): return s
    return -1
def esmCase(n, m, V):
    return [arr(n, 0, V), arr(m, 1, n)]
check(earliestSecondToMarkIndices, esm1_b, lambda: esmCase(ri(1, 3), ri(1, 8), 3), 300)
P(3048, "earliestSecondToMarkIndices", [["nums", "number[]"], ["changeIndices", "number[]"]], "number",
"""Arrays are 1-indexed here. `nums` has `n` entries, all indices start unmarked, and `changeIndices` has `m` entries. In each second `s = 1, 2, ..., m`, in order, you do exactly one of:

- pick any index `i` in `[1, n]` and decrease `nums[i]` by 1;
- if `nums[changeIndices[s]]` is 0, mark index `changeIndices[s]`;
- nothing.

Return the earliest second in `[1, m]` by which all indices can be marked if you choose well, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ m ≤ 1000, 1 ≤ changeIndices[s] ≤ n.""", earliestSecondToMarkIndices,
 [[[2, 2, 0], [2, 2, 2, 2, 3, 2, 2, 1]], [[1, 3], [1, 1, 1, 2, 1, 1, 1]], [[0, 1], [2, 2, 2]], [[0], [1]], [[3], [1, 1, 1]], [[3], [1, 1, 1, 1]]]
 + [esmCase(ri(1, 5), ri(5, 30), 4) for _ in range(3)]
 + [[[ri(0, 2) for _ in range(250)], [ri(1, 250) for _ in range(1000)]], [[0] * 500, list(range(500, 0, -1)) + arr(500, 1, 500)], [arr(300, 0, 10**9), arr(1000, 1, 300)]])

def earliestSecondToMarkIndicesII(nums, changeIndices):
    n, m = len(nums), len(changeIndices); tot = sum(nums)
    def ok(t):
        first = {}
        for s in range(t):
            c = changeIndices[s]
            if nums[c - 1] > 0 and c not in first: first[c] = s
        h = []; free = 0
        for s in range(t - 1, -1, -1):
            c = changeIndices[s]
            if first.get(c) == s:
                heapq.heappush(h, nums[c - 1])
                if free == 0: heapq.heappop(h); free += 1
                else: free -= 1
            else: free += 1
        return tot - sum(h) + n <= t - len(h)
    if not ok(m): return -1
    lo, hi = 1, m
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def esm2_b(nums, changeIndices):
    n = len(nums); full = (1 << n) - 1; st = {(tuple(nums), 0)}
    for s, c in enumerate(changeIndices, 1):
        nx = set()
        for v, mk in st:
            nx.add((v, mk))
            for i in range(n):
                if v[i]: w = list(v); w[i] -= 1; nx.add((tuple(w), mk))
                if v[i] == 0 and not mk >> i & 1: nx.add((v, mk | 1 << i))
            w = list(v); w[c - 1] = 0; nx.add((tuple(w), mk))
        st = nx
        if any(mk == full for _, mk in st): return s
    return -1
check(earliestSecondToMarkIndicesII, esm2_b, lambda: esmCase(ri(1, 3), ri(1, 8), 4), 400)
P(3049, "earliestSecondToMarkIndices", [["nums", "number[]"], ["changeIndices", "number[]"]], "number",
"""Arrays are 1-indexed here. `nums` has `n` entries, all indices start unmarked, and `changeIndices` has `m` entries. In each second `s = 1, 2, ..., m`, in order, you do exactly one of:

- pick any index `i` in `[1, n]` and decrease `nums[i]` by 1;
- set `nums[changeIndices[s]]` to any non-negative value;
- pick any index `i` in `[1, n]` with `nums[i] = 0` and mark it;
- nothing.

Return the earliest second in `[1, m]` by which all indices can be marked if you choose well, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ m ≤ 1000, 1 ≤ changeIndices[s] ≤ n.""", earliestSecondToMarkIndicesII,
 [[[3, 2, 3], [1, 3, 2, 2, 2, 2, 3]], [[0, 0, 1, 2], [1, 2, 1, 2, 1, 2, 1, 2]], [[1, 2, 3], [1, 2, 3]], [[0], [1]], [[5], [1, 1]], [[2, 2], [2, 1, 2, 2]]]
 + [esmCase(ri(1, 5), ri(5, 30), 6) for _ in range(3)]
 + [[arr(150, 0, 5), arr(1000, 1, 150)], [arr(300, 0, 10**9), arr(1000, 1, 300)], [arr(1000, 0, 1), arr(1000, 1, 1000)]])

# ======================= 3109 (premium) =======================

def getPermutationIndex(perm):
    n = len(perm); fact = [1] * (n + 1)
    for i in range(1, n + 1): fact[i] = fact[i - 1] * i % MOD
    bit = [0] * (n + 1); res = 0
    for i, v in enumerate(perm):
        c = 0; j = v - 1
        while j > 0: c += bit[j]; j -= j & -j
        res = (res + (v - 1 - c) * fact[n - 1 - i]) % MOD
        j = v
        while j <= n: bit[j] += 1; j += j & -j
    return res
def gpi_b(perm):
    return sorted(permutations(range(1, len(perm) + 1))).index(tuple(perm)) % MOD
check(getPermutationIndex, gpi_b, lambda: [R.sample(range(1, (n := ri(1, 6)) + 1), n)])
P(3109, "getPermutationIndex", [["perm", "number[]"]], "number",
"""`perm` is a permutation of `1..n`. List all permutations of `1..n` in lexicographic order, numbering them from 0. Return the number of `perm` in that list, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 3000.""", getPermutationIndex,
 [[[1, 2]], [[3, 1, 2]], [[2, 1, 3, 4]], [[1]], [[4, 3, 2, 1]]]
 + [[R.sample(range(1, (n := ri(5, 50)) + 1), n)] for _ in range(3)] + [[R.sample(range(1, 3001), 3000)], [list(range(3000, 0, -1))]])

# ======================= 3113 =======================

def numberOfSubarrays(nums):
    st = []; res = 0
    for x in nums:
        while st and st[-1][0] < x: st.pop()
        if st and st[-1][0] == x: st[-1][1] += 1
        else: st.append([x, 1])
        res += st[-1][1]
    return res
def nos_b(nums):
    n = len(nums)
    return sum(1 for i in range(n) for j in range(i, n) if nums[i] == nums[j] == max(nums[i:j + 1]))
check(numberOfSubarrays, nos_b, lambda: [arr(ri(1, 10), 1, 4)])
P(3113, "numberOfSubarrays", [["nums", "number[]"]], "number",
"""Count the subarrays of `nums` whose first element and last element are both equal to the largest element of that subarray. Single-element subarrays count.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹.""", numberOfSubarrays,
 [[[1, 4, 3, 3, 2]], [[3, 3, 3]], [[1]], [[5, 1, 5, 2, 5]], [[1, 2, 3, 4]]]
 + [[arr(ri(5, 100), 1, 5)] for _ in range(3)] + [[arr(2500, 1, 10**9)], [arr(3000, 1, 3)]])

# ======================= 3116 =======================

def findKthSmallest(coins, k):
    terms = defaultdict(int)
    def rec(i, l, sz):
        if l > 50 * 2 * 10**9: return
        if i == len(coins):
            if sz: terms[l] += 1 if sz % 2 else -1
            return
        rec(i + 1, l, sz)
        rec(i + 1, l * coins[i] // math.gcd(l, coins[i]), sz + 1)
    rec(0, 1, 0)
    terms = [(l, c) for l, c in terms.items() if c]
    lo, hi = 1, min(coins) * k
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(c * (mid // l) for l, c in terms) >= k: hi = mid
        else: lo = mid + 1
    return lo
def fks_b(coins, k):
    s = sorted({c * t for c in coins for t in range(1, k + 1)})
    return s[k - 1]
check(findKthSmallest, fks_b, lambda: [R.sample(range(1, 26), ri(1, 5)), ri(1, 40)])
P(3116, "findKthSmallest", [["coins", "number[]"], ["k", "number"]], "number",
"""You have unlimited coins of each denomination in `coins` (all distinct), but an amount must be paid using coins of one single denomination. So the amounts you can make are the positive multiples of some `coins[i]`. Return the `k`-th smallest amount you can make (counting each amount once).

Constraints: 1 ≤ coins.length ≤ 15, 1 ≤ coins[i] ≤ 25, 1 ≤ k ≤ 2·10⁹.""", findKthSmallest,
 [[[3, 6, 9], 3], [[5, 2], 7], [[4], 5], [[1, 2, 3], 2 * 10**9], [[25], 2 * 10**9]]
 + [[R.sample(range(1, 26), ri(2, 6)), ri(1, 10**6)] for _ in range(3)]
 + [[R.sample(range(2, 26), 15), 2 * 10**9], [list(range(11, 26)), ri(10**9, 2 * 10**9)]])

# ======================= 3143 =======================

def maxPointsInsideSquare(points, s):
    first = {}; bound = float("inf")
    for (x, y), c in zip(points, s):
        d = max(abs(x), abs(y))
        if c not in first: first[c] = [float("inf"), float("inf")]
        a = first[c]
        if d < a[0]: a[0], a[1] = d, a[0]
        elif d < a[1]: a[1] = d
    for a in first.values(): bound = min(bound, a[1])
    return sum(1 for x, y in points if max(abs(x), abs(y)) < bound)
def mpis_b(points, s):
    best = 0
    for r in {max(abs(x), abs(y)) for x, y in points}:
        tags = [c for (x, y), c in zip(points, s) if max(abs(x), abs(y)) <= r]
        if len(tags) == len(set(tags)): best = max(best, len(tags))
    return best
def mpisCase(n, C, abc):
    pts = set()
    while len(pts) < n: pts.add((ri(-C, C), ri(-C, C)))
    return [[list(p) for p in pts], word(n, abc)]
check(maxPointsInsideSquare, mpis_b, lambda: mpisCase(ri(1, 8), 4, "abcd"))
P(3143, "maxPointsInsideSquare", [["points", "number[][]"], ["s", "string"]], "number",
"""Point `i` sits at `points[i]` and carries the tag `s[i]` (a lowercase letter). Points are distinct. Pick an axis-aligned square centered at the origin, of any size, such that no two points inside it share a tag. A point on the boundary counts as inside. Return the largest number of points such a square can contain.

Constraints: 1 ≤ points.length ≤ 1000, -10⁹ ≤ x, y ≤ 10⁹, s.length = points.length.""", maxPointsInsideSquare,
 [[[[2, 2], [-1, -2], [-4, 4], [-3, 1], [3, -3]], "abdca"], [[[1, 1], [-2, -2], [-2, 2]], "abb"], [[[1, 1], [-1, -1], [2, -2]], "ccd"],
  [[[0, 0]], "z"], [[[3, 0], [0, -3]], "qq"]]
 + [mpisCase(ri(5, 60), R.choice([5, 1000]), R.choice(["abc", "abcdefghij"])) for _ in range(3)]
 + [mpisCase(1000, 10**9, "abcdefghijklmnopqrstuvwxyz"), mpisCase(300, 10**9, "abcdefghijklmnopqrstuvwxyz")])

# ======================= 3145 =======================

def _cnt(x):
    """(number of set bits, sum of set-bit positions) over all integers 1..x"""
    nb = sb = 0; b = 0
    while (1 << b) <= x:
        full = ((x + 1) >> (b + 1)) << b
        c = full + max(0, ((x + 1) & ((1 << (b + 1)) - 1)) - (1 << b))
        nb += c; sb += c * b; b += 1
    return nb, sb
def _E(N):
    lo, hi = 0, N
    while lo < hi:
        m = (lo + hi + 1) // 2
        if _cnt(m)[0] <= N: lo = m
        else: hi = m - 1
    nb, sb = _cnt(lo); r = N - nb; v = lo + 1; b = 0
    while r:
        if v >> b & 1: sb += b; r -= 1
        b += 1
    return sb
def findProductsOfElements(queries):
    return [pow(2, _E(t + 1) - _E(f), m) for f, t, m in queries]
BIG = []
for _v in range(1, 600):
    BIG += [1 << b for b in range(11) if _v >> b & 1]
def fpe_b(queries):
    return [reduce(lambda a, b: a * b % m, BIG[f:t + 1], 1) % m for f, t, m in queries]
def fpeQ(m, F, M):
    out = []
    for _ in range(m):
        f = ri(0, F); out.append([f, ri(f, min(F, f + R.choice([5, F]))), ri(1, M)])
    return out
check(findProductsOfElements, fpe_b, lambda: [fpeQ(5, 2000, 100)])
P(3145, "findProductsOfElements", [["queries", "number[][]"]], "number[]",
"""For a positive integer `x`, its powerful array is the shortest sorted list of powers of two that sum to `x` (for 11 it is `[1, 2, 8]`). Build the infinite array `big_nums` by concatenating the powerful arrays of 1, 2, 3, ... in that order, so it starts `[1, 2, 1, 2, 4, 1, 4, 2, 4, 1, 2, 4, 8, ...]`, indexed from 0.

For each query `[from, to, mod]`, return `(big_nums[from] × big_nums[from + 1] × ... × big_nums[to]) mod mod`.

Constraints: 1 ≤ queries.length ≤ 150, 0 ≤ from ≤ to ≤ 10¹⁵, 1 ≤ mod ≤ 10⁵.""", findProductsOfElements,
 [[[[1, 3, 7]]], [[[2, 5, 3], [7, 7, 4]]], [[[0, 0, 1], [0, 12, 100000]]]]
 + [[fpeQ(20, 2000, 100)], [fpeQ(20, 10**6, 10**5)], [fpeQ(50, 10**15, 10**5)], [[[10**15, 10**15, 99991], [0, 10**15, 97], [123456789, 987654321, 2]]],
    [fpeQ(150, 10**15, 10**5)]])

# ======================= 3155 (premium) =======================

def maxUpgrades(count, upgrade, sell, money):
    return [min(c, (m + c * s) // (u + s)) for c, u, s, m in zip(count, upgrade, sell, money)]
def mu_b(count, upgrade, sell, money):
    return [max(x for x in range(c + 1) if x * u <= m + (c - x) * s) for c, u, s, m in zip(count, upgrade, sell, money)]
def muCase(n, C):
    return [arr(n, 1, C), arr(n, 1, C), arr(n, 1, C), arr(n, 1, C)]
check(maxUpgrades, mu_b, lambda: muCase(ri(1, 5), 20))
P(3155, "maxUpgrades", [["count", "number[]"], ["upgrade", "number[]"], ["sell", "number[]"], ["money", "number[]"]], "number[]",
"""There are `n` data centers. Data center `i` has `count[i]` servers and `money[i]` money. Upgrading one of its servers costs `upgrade[i]`, and selling one of its servers (which removes it) brings in `sell[i]`. Each data center is handled on its own. For each one, return the largest number of servers that can end up upgraded, after selling some of its servers if useful.

Constraints: 1 ≤ n ≤ 600, 1 ≤ count[i], upgrade[i], sell[i], money[i] ≤ 10⁵.""", maxUpgrades,
 [[[4, 3], [3, 5], [4, 2], [8, 9]], [[1], [2], [1], [1]], [[5], [1], [100], [0 + 1]]]
 + [muCase(ri(1, 20), 30) for _ in range(4)] + [muCase(600, 10**5), muCase(600, 100)])

# ======================= 3161 =======================

def getResults(queries):
    M = max(q[1] for q in queries) + 1; size = 1
    while size < M: size *= 2
    t = [0] * (2 * size); obs = [0]
    def upd(i, v):
        i += size; t[i] = v; i //= 2
        while i: t[i] = max(t[2 * i], t[2 * i + 1]); i //= 2
    def qry(r):  # max over [0, r]
        res = 0; l = size; r += size + 1
        while l < r:
            if l & 1: res = max(res, t[l]); l += 1
            if r & 1: r -= 1; res = max(res, t[r])
            l //= 2; r //= 2
        return res
    out = []
    for q in queries:
        x = q[1]; k = bisect.bisect_left(obs, x)
        if q[0] == 1:
            p = obs[k - 1]; upd(x, x - p)
            if k < len(obs): upd(obs[k], obs[k] - x)
            obs.insert(k, x)
        else:
            p = obs[bisect.bisect_right(obs, x) - 1]
            out.append(max(qry(x), x - p) >= q[2])
    return out
def gr_b(queries):
    obs = [0]; out = []
    for q in queries:
        if q[0] == 1: obs.append(q[1]); obs.sort()
        else:
            ps = [p for p in obs if p <= q[1]] + [q[1]]
            out.append(max(b - a for a, b in zip(ps, ps[1:])) >= q[2] if len(ps) > 1 else False)
    return out
def grCase(m, X):
    used = set(); out = []
    for _ in range(m):
        if R.random() < .5 and len(used) < X:
            x = ri(1, X)
            while x in used: x = ri(1, X)
            used.add(x); out.append([1, x])
        else: out.append([2, ri(1, X), ri(1, X)])
    if not any(q[0] == 2 for q in out): out.append([2, ri(1, X), ri(1, X)])
    return out
check(getResults, gr_b, lambda: [grCase(ri(1, 12), 10)])
P(3161, "getResults", [["queries", "number[][]"]], "boolean[]",
"""Start with an empty number line from 0 to infinity. Process the queries in order:

- `[1, x]`: build an obstacle at position `x`. No obstacle is there yet.
- `[2, x, sz]`: answer whether a block of length `sz` can be placed somewhere inside `[0, x]` so that no obstacle lies strictly inside it. The block may touch obstacles at its ends. Nothing is actually placed.

Return the answers to the type-2 queries in order.

Constraints: 1 ≤ queries.length ≤ 1500, 1 ≤ x, sz ≤ 3000, at least one type-2 query.""", getResults,
 [[[[1, 2], [2, 3, 3], [2, 3, 1], [2, 2, 2]]], [[[1, 7], [2, 7, 6], [1, 2], [2, 7, 5], [2, 7, 6]]], [[[2, 1, 1], [2, 1, 2]]]]
 + [[grCase(ri(5, 60), R.choice([10, 100]))] for _ in range(4)] + [[grCase(1500, 3000)], [[[1, x] for x in range(1, 600)] + [[2, ri(1, 3000), ri(1, 3000)] for _ in range(500)]]])

# ======================= 3171 =======================

def minimumDifference3171(nums, k):
    cur = set(); best = float("inf")
    for x in nums:
        cur = {v | x for v in cur} | {x}
        for v in cur: best = min(best, abs(k - v))
    return best
def md_b(nums, k):
    n = len(nums); best = float("inf")
    for i in range(n):
        o = 0
        for j in range(i, n): o |= nums[j]; best = min(best, abs(k - o))
    return best
check(minimumDifference3171, md_b, lambda: [arr(ri(1, 9), 1, 40), ri(1, 60)])
P(3171, "minimumDifference", [["nums", "number[]"], ["k", "number"]], "number",
"""Pick a non-empty subarray of `nums` and take the bitwise OR of its elements. Return the smallest possible value of `|k - OR|`.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", minimumDifference3171,
 [[[1, 2, 4, 5], 3], [[1, 3, 1, 3], 2], [[1], 10], [[6, 1], 7], [[8, 8, 8], 8]]
 + [[arr(ri(5, 100), 1, 1000), ri(1, 1024)] for _ in range(3)] + [[arr(2000, 1, 10**9), ri(1, 10**9)], [[1 << ri(0, 29) for _ in range(1200)], 123456789]])

# ======================= 3209 =======================

def countSubarrays3209(nums, k):
    cur = {}; res = 0
    for x in nums:
        nx = defaultdict(int); nx[x] += 1
        for v, c in cur.items(): nx[v & x] += c
        cur = nx; res += cur.get(k, 0)
    return res
def cs_b(nums, k):
    n = len(nums); res = 0
    for i in range(n):
        a = nums[i]
        for j in range(i, n):
            a &= nums[j]; res += a == k
    return res
check(countSubarrays3209, cs_b, lambda: [arr(ri(1, 9), 0, 7), ri(0, 7)])
P(3209, "countSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the non-empty subarrays of `nums` whose bitwise AND equals `k`.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i], k ≤ 10⁹.""", countSubarrays3209,
 [[[1, 1, 1], 1], [[1, 1, 2], 1], [[1, 2, 3], 2], [[0], 0], [[5, 6], 7]]
 + [[arr(ri(5, 100), 0, 15), ri(0, 15)] for _ in range(3)]
 + [[[R.choice([7, 15, 13, 5, 31, 1023]) for _ in range(3000)], 5], [arr(1200, 0, 10**9), 0], [[10**9] * 1000, 10**9]])

# ======================= 3231 (premium) =======================

def minOperations3231(nums):
    tails = []
    for x in nums:
        y = -x; i = bisect.bisect_right(tails, y)
        if i == len(tails): tails.append(y)
        else: tails[i] = y
    return len(tails)
def mo_b(nums):
    n = len(nums); full = (1 << n) - 1
    inc = [m for m in range(1, full + 1) if (lambda v: all(a < b for a, b in zip(v, v[1:])))([nums[i] for i in range(n) if m >> i & 1])]
    dist = {0: 0}; q = deque([0])
    while q:
        s = q.popleft()
        if s == full: return dist[s]
        for m in inc:
            if not s & m and s | m not in dist: dist[s | m] = dist[s] + 1; q.append(s | m)
check(minOperations3231, mo_b, lambda: [arr(ri(1, 7), 1, 5)], 150)
P(3231, "minOperations", [["nums", "number[]"]], "number",
"""In one operation you may delete any strictly increasing subsequence from `nums` (the remaining elements keep their order). Return the fewest operations needed to make `nums` empty.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵.""", minOperations3231,
 [[[5, 3, 1, 4, 2]], [[1, 2, 3, 4, 5]], [[5, 4, 3, 3]], [[7]], [[2, 2, 2, 2]]]
 + [[arr(ri(5, 100), 1, R.choice([5, 100]))] for _ in range(3)] + [[arr(3000, 1, 10**5)], [arr(3000, 1, 10)]])

# ======================= 3281 =======================

def maxPossibleScore(start, d):
    s = sorted(start)
    def ok(g):
        cur = s[0]
        for x in s[1:]:
            cur = max(cur + g, x)
            if cur > x + d: return False
        return True
    lo, hi = 0, (s[-1] + d - s[0])
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ok(m): lo = m
        else: hi = m - 1
    return lo
def mps_b(start, d):
    best = 0
    for ch in product(*[range(x, x + d + 1) for x in start]):
        best = max(best, min(abs(a - b) for a, b in combinations(ch, 2)))
    return best
check(maxPossibleScore, mps_b, lambda: [arr(ri(2, 4), 0, 6), ri(0, 4)])
P(3281, "maxPossibleScore", [["start", "number[]"], ["d", "number"]], "number",
"""For every `i`, choose one integer from the range `[start[i], start[i] + d]`. The score of your choice is the smallest absolute difference between any two chosen integers. Return the largest score possible.

Constraints: 2 ≤ start.length ≤ 2000, 0 ≤ start[i] ≤ 10⁹, 0 ≤ d ≤ 10⁹.""", maxPossibleScore,
 [[[6, 0, 3], 2], [[2, 6, 13, 13], 5], [[4, 4], 0], [[0, 0, 0], 10**9], [[1, 10**9], 0]]
 + [[arr(ri(2, 50), 0, 100), ri(0, 30)] for _ in range(3)] + [[arr(2000, 0, 10**9), ri(0, 10**9)], [arr(2000, 0, 10**4), 10**4]])

# ======================= 3288 =======================

def maxPathLength(coordinates, k):
    kx, ky = coordinates[k]
    def lis(pts):
        pts.sort(key=lambda p: (p[0], -p[1])); t = []
        for _, y in pts:
            i = bisect.bisect_left(t, y)
            if i == len(t): t.append(y)
            else: t[i] = y
        return len(t)
    a = [p for p in coordinates if p[0] < kx and p[1] < ky]
    b = [p for p in coordinates if p[0] > kx and p[1] > ky]
    return lis(a) + lis(b) + 1
def mpl_b(coordinates, k):
    pts = sorted(map(tuple, coordinates)); n = len(pts)
    up = [1] * n
    for i in range(n):
        for j in range(i):
            if pts[j][0] < pts[i][0] and pts[j][1] < pts[i][1]: up[i] = max(up[i], up[j] + 1)
    dn = [1] * n
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n):
            if pts[j][0] > pts[i][0] and pts[j][1] > pts[i][1]: dn[i] = max(dn[i], dn[j] + 1)
    i = pts.index(tuple(coordinates[k])); return up[i] + dn[i] - 1
def mplCase(n, C):
    s = set()
    while len(s) < n: s.add((ri(0, C), ri(0, C)))
    return [[list(p) for p in s], ri(0, n - 1)]
check(maxPathLength, mpl_b, lambda: mplCase(ri(1, 10), 5))
P(3288, "maxPathLength", [["coordinates", "number[][]"], ["k", "number"]], "number",
"""You are given distinct points `coordinates[i] = [x, y]`. An increasing path is a sequence of these points in which both `x` and `y` strictly increase from each point to the next. Return the length (number of points) of the longest increasing path that contains the point `coordinates[k]`.

Constraints: 1 ≤ coordinates.length ≤ 1000, 0 ≤ x, y ≤ 10⁹, 0 ≤ k < coordinates.length.""", maxPathLength,
 [[[[3, 1], [2, 2], [4, 1], [0, 0], [5, 3]], 1], [[[2, 1], [7, 0], [5, 6]], 2], [[[0, 0]], 0], [[[1, 1], [2, 2], [3, 3], [4, 4]], 2], [[[1, 5], [2, 4], [3, 3]], 0]]
 + [mplCase(ri(5, 100), R.choice([10, 1000])) for _ in range(3)] + [mplCase(1000, 10**9), [[[i, i] for i in range(1000)], 500]])

# ======================= 3296 =======================

def minNumberOfSeconds(mountainHeight, workerTimes):
    def ok(T):
        tot = 0
        for t in workerTimes:
            c = T // t; x = (math.isqrt(8 * c + 1) - 1) // 2; tot += x
            if tot >= mountainHeight: return True
        return False
    lo, hi = 1, min(workerTimes) * mountainHeight * (mountainHeight + 1) // 2
    while lo < hi:
        m = (lo + hi) // 2
        if ok(m): hi = m
        else: lo = m + 1
    return lo
def mns_b(mountainHeight, workerTimes):
    h = [(t, t, 1) for t in workerTimes]; heapq.heapify(h); T = 0
    for _ in range(mountainHeight):
        f, t, x = heapq.heappop(h); T = max(T, f); heapq.heappush(h, (f + t * (x + 1), t, x + 1))
    return T
check(minNumberOfSeconds, mns_b, lambda: [ri(1, 30), arr(ri(1, 5), 1, 10)])
P(3296, "minNumberOfSeconds", [["mountainHeight", "number"], ["workerTimes", "number[]"]], "number",
"""Workers lower a mountain of height `mountainHeight`, all working at the same time. If worker `i` lowers it by `x` units in total, that worker needs `workerTimes[i] × (1 + 2 + ... + x)` seconds. Each worker may take any number of units (possibly 0), and together they must remove all of it. The total time is the time of the slowest worker. Return the minimum total time in seconds.

Constraints: 1 ≤ mountainHeight ≤ 10⁵, 1 ≤ workerTimes.length ≤ 3000, 1 ≤ workerTimes[i] ≤ 10⁶.""", minNumberOfSeconds,
 [[4, [2, 1, 1]], [10, [3, 2, 2, 4]], [5, [1]], [1, [7, 3]], [10**5, [10**6]]]
 + [[ri(1, 1000), arr(ri(1, 20), 1, 100)] for _ in range(3)] + [[10**5, arr(3000, 1, 10**6)], [10**5, arr(50, 1, 10**6)]])

# ======================= 3344 (premium) =======================

def maxSizedArray(s):
    def total(n):
        sjk = 0
        for b in range(n.bit_length()):
            z = (n >> (b + 1)) << b; z += min(n & ((1 << (b + 1)) - 1), 1 << b)   # numbers < n with bit b clear
            sjk += (n * n - z * z) << b
        return n * (n - 1) // 2 * sjk
    lo, hi = 1, 1
    while total(hi) <= s: hi *= 2
    while lo < hi:
        m = (lo + hi + 1) // 2
        if total(m) <= s: lo = m
        else: hi = m - 1
    return lo
def msa_b(s):
    n = 1
    while sum(i * (j | k) for i in range(n + 1) for j in range(n + 1) for k in range(n + 1)) <= s: n += 1
    return n
check(maxSizedArray, msa_b, lambda: [ri(0, 3000)], 60)
P(3344, "maxSizedArray", [["s", "number"]], "number",
"""For a positive integer `n`, consider the `n x n x n` array `A` with `A[i][j][k] = i × (j OR k)` for `0 ≤ i, j, k < n`, where OR is bitwise OR. Return the largest `n` for which the sum of all entries of `A` is at most `s`.

Constraints: 0 ≤ s ≤ 10¹⁵.""", maxSizedArray,
 [[10], [0], [100], [1], [28], [29], [10**15], [123456789], [ri(1, 10**12)], [ri(1, 10**15)], [10**9]])

# ======================= 3350 =======================

def maxIncreasingSubarrays(nums):
    best = prev = 0; cur = 1
    for i in range(1, len(nums) + 1):
        if i < len(nums) and nums[i] > nums[i - 1]: cur += 1
        else:
            best = max(best, cur // 2, min(prev, cur)); prev = cur; cur = 1
    return best
def mis_b(nums):
    n = len(nums); inc = lambda a, b: all(nums[i] < nums[i + 1] for i in range(a, b - 1))
    return max(k for k in range(0, n // 2 + 1) if k == 0 or any(inc(a, a + k) and inc(a + k, a + 2 * k) for a in range(n - 2 * k + 1)))
check(maxIncreasingSubarrays, mis_b, lambda: [arr(ri(2, 10), 1, 5)])
P(3350, "maxIncreasingSubarrays", [["nums", "number[]"]], "number",
"""Return the largest `k` such that there are two adjacent subarrays of length `k` that are both strictly increasing. Adjacent means the second starts right where the first ends: `nums[a..a+k-1]` and `nums[a+k..a+2k-1]`.

Constraints: 2 ≤ nums.length ≤ 2000, -10⁹ ≤ nums[i] ≤ 10⁹.""", maxIncreasingSubarrays,
 [[[2, 5, 7, 8, 9, 2, 3, 4, 3, 1]], [[1, 2, 3, 4, 4, 4, 4, 5, 6, 7]], [[3, 3]], [[1, 2]], [[5, 4, 3, 2, 1]], [list(range(10))]]
 + [[arr(ri(2, 100), -5, 5)] for _ in range(3)] + [[arr(2000, -10**9, 10**9)], [list(range(1200)) + list(range(800))]])

# ======================= 3357 =======================

def minDifference3357(nums):
    n = len(nums); base = 0; mn, mx = float("inf"), 0; runs = []
    for i in range(n - 1):
        if nums[i] != -1 and nums[i + 1] != -1: base = max(base, abs(nums[i] - nums[i + 1]))
    i = 0
    while i < n:
        if nums[i] != -1: i += 1; continue
        j = i
        while j < n and nums[j] == -1: j += 1
        nb = [v for v in (nums[i - 1] if i else -1, nums[j] if j < n else -1) if v != -1]
        for v in nb: mn = min(mn, v); mx = max(mx, v)
        runs.append((nb, j - i)); i = j
    if not runs or not any(nb for nb, _ in runs): return base
    def ok(d):
        x = mn + d; y = max(mx - d, x)
        for nb, L in runs:
            if all(abs(v - x) <= d for v in nb) or all(abs(v - y) <= d for v in nb): continue
            if L >= 2 and y - x <= d and all(min(abs(v - x), abs(v - y)) <= d for v in nb): continue
            return False
        return True
    lo, hi = base, max(base, mx - mn)
    while lo < hi:
        m = (lo + hi) // 2
        if ok(m): hi = m
        else: lo = m + 1
    return lo
def md3357_b(nums):
    known = [v for v in nums if v != -1]; V = max(known, default=1); best = float("inf")
    for x in range(1, V + 1):
        for y in range(x, V + 1):
            opts = [[v] if v != -1 else [x, y] for v in nums]
            dp = {v: 0 for v in opts[0]}
            for o in opts[1:]:
                dp = {w: min(max(c, abs(w - u)) for u, c in dp.items()) for w in o}
            best = min(best, min(dp.values()))
    return best
def mdCase(n, V, p):
    return [[-1 if R.random() < p else ri(1, V) for _ in range(n)]]
check(minDifference3357, md3357_b, lambda: mdCase(ri(2, 7), 12, .5), 500)
P(3357, "minDifference", [["nums", "number[]"]], "number",
"""Some entries of `nums` are missing and shown as -1. You choose one pair of positive integers `(x, y)` (they may be equal), then replace every -1 with either `x` or `y` (each one independently). Return the smallest possible value of the largest absolute difference between adjacent elements after the replacement.

Constraints: 2 ≤ nums.length ≤ 2000, nums[i] is -1 or 1 ≤ nums[i] ≤ 10⁹.""", minDifference3357,
 [[[1, 2, -1, 10, 8]], [[-1, -1, -1]], [[-1, 10, -1, 8]], [[1, -1, -1, 10]], [[5, 1]], [[-1, 7]]]
 + [mdCase(ri(5, 100), 100, R.choice([.2, .5])) for _ in range(3)] + [mdCase(2000, 10**9, .3), mdCase(1500, 10**9, .02)])

# ======================= 3369 (premium) =======================

def statisticsTracker(ops, args):
    q = deque(); srt = []; cnt = Counter(); h = []; tot = 0; out = []
    for op, a in zip(ops, args):
        if op == "addNumber":
            x = a[0]; q.append(x); bisect.insort(srt, x); tot += x; cnt[x] += 1; heapq.heappush(h, (-cnt[x], x)); out.append(-1)
        elif op == "removeFirstAddedNumber":
            x = q.popleft(); srt.pop(bisect.bisect_left(srt, x)); tot -= x; cnt[x] -= 1
            if cnt[x]: heapq.heappush(h, (-cnt[x], x))
            out.append(-1)
        elif op == "getMean": out.append(tot // len(q))
        elif op == "getMedian": out.append(srt[len(srt) // 2])
        elif op == "getMode":
            while -h[0][0] != cnt[h[0][1]]: heapq.heappop(h)
            out.append(h[0][1])
        else: out.append(-1)
    return out
def st_b(ops, args):
    q = []; out = []
    for op, a in zip(ops, args):
        if op == "addNumber": q.append(a[0]); out.append(-1)
        elif op == "removeFirstAddedNumber": q.pop(0); out.append(-1)
        elif op == "getMean": out.append(sum(q) // len(q))
        elif op == "getMedian": out.append(sorted(q)[len(q) // 2])
        elif op == "getMode": c = Counter(q); out.append(min(q, key=lambda v: (-c[v], v)))
        else: out.append(-1)
    return out
def stCase(m, V):
    ops, args, sz = ["StatisticsTracker"], [[]], 0
    for _ in range(m):
        r = R.random()
        if sz == 0 or r < .4: ops.append("addNumber"); args.append([ri(1, V)]); sz += 1
        elif r < .55: ops.append("removeFirstAddedNumber"); args.append([]); sz -= 1
        else: ops.append(R.choice(["getMean", "getMedian", "getMode"])); args.append([])
    return [ops, args]
check(statisticsTracker, st_b, lambda: stCase(ri(1, 20), 6))
P(3369, "statisticsTracker", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate a tracker of a queue of numbers. `ops[0]` is `"StatisticsTracker"` (start empty); each later `ops[i]` is applied with arguments `args[i]`:

- `"addNumber"` `[x]`: append `x` to the queue.
- `"removeFirstAddedNumber"` `[]`: remove the earliest added number still present.
- `"getMean"` `[]`: output the mean of the numbers present, rounded down.
- `"getMedian"` `[]`: output the median of the numbers present; with an even count, output the larger of the two middle values.
- `"getMode"` `[]`: output the most frequent number present; on a tie, the smallest such number.

Return one output per operation, using -1 for the constructor, `addNumber` and `removeFirstAddedNumber`. Remove and get operations only happen when the queue is non-empty.

Constraints: 1 ≤ ops.length ≤ 600, 1 ≤ x ≤ 10⁹.""", statisticsTracker,
 [[["StatisticsTracker", "addNumber", "addNumber", "addNumber", "addNumber", "getMean", "getMedian", "getMode", "removeFirstAddedNumber", "getMode"],
   [[], [4], [4], [2], [3], [], [], [], [], []]],
  [["StatisticsTracker", "addNumber", "addNumber", "addNumber", "getMean", "removeFirstAddedNumber", "addNumber", "addNumber", "removeFirstAddedNumber", "getMedian", "addNumber", "getMode"],
   [[], [9], [5], [8], [], [], [5], [8], [], [], [8], []]],
  [["StatisticsTracker", "addNumber", "getMean", "getMedian", "getMode"], [[], [7], [], [], []]]]
 + [stCase(ri(10, 100), R.choice([5, 1000])) for _ in range(4)] + [stCase(599, 10**9), stCase(500, 30)])

# ======================= 3398 / 3399 =======================

def minLength(s, numOps):
    n = len(s)
    runs = [len(list(g)) for _, g in __import__("itertools").groupby(s)]
    def need(L):
        if L == 1:
            a = sum(1 for i, c in enumerate(s) if int(c) != i % 2); return min(a, n - a)
        return sum(r // (L + 1) for r in runs)
    lo, hi = 1, n
    while lo < hi:
        m = (lo + hi) // 2
        if need(m) <= numOps: hi = m
        else: lo = m + 1
    return lo
def ml_b(s, numOps):
    n = len(s); best = n
    for k in range(numOps + 1):
        for idx in combinations(range(n), k):
            t = list(s)
            for i in idx: t[i] = "1" if t[i] == "0" else "0"
            best = min(best, max(len(list(g)) for _, g in __import__("itertools").groupby(t)))
    return best
check(minLength, ml_b, lambda: (lambda n: [word(n, "01"), ri(0, n)])(ri(1, 9)), 300)
TXT_IDENT = """You are given a binary string `s` and may flip at most `numOps` of its characters (`'0'` to `'1'` or back). Minimize the length of the longest substring made of one repeated character, and return that minimum length.

Constraints: 1 ≤ s.length ≤ %s, 0 ≤ numOps ≤ s.length."""
P(3398, "minLength", [["s", "string"], ["numOps", "number"]], "number", TXT_IDENT % "1000", minLength,
 [["000001", 1], ["0000", 2], ["0101", 0], ["1", 0], ["111", 1], ["0110", 1]]
 + [(lambda n: [word(n, R.choice(["01", "0001", "0111"])), ri(0, n)])(ri(5, 60)) for _ in range(3)]
 + [["0" * 1000, 3], [word(1000, "0001"), 100], [word(1000, "01"), 5]])
P(3399, "minLength", [["s", "string"], ["numOps", "number"]], "number", TXT_IDENT % "10⁴", minLength,
 [["000001", 1], ["0000", 2], ["0101", 0], ["1", 0], ["111", 1], ["0110", 1]]
 + [(lambda n: [word(n, R.choice(["01", "0001", "0111"])), ri(0, n)])(ri(5, 60)) for _ in range(3)]
 + [["0" * 10**4, 7], [word(9000, "00001"), 300], [word(9000, "01"), 2]])

# ======================= 3449 =======================

def maxScore3449(points, m):
    n = len(points)
    def ok(v):
        moves = 0; prev = 0
        for i, p in enumerate(points):
            k = (v + p - 1) // p - prev
            if i == n - 1 and k <= 0: break
            k = max(k, 1); moves += 2 * k - 1; prev = k - 1
            if moves > m: return False
        return True
    lo, hi = 0, min(points) * m
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def ms_b(points, m):
    n = len(points); best = 0
    def go(i, left, sc):
        nonlocal best
        if left == 0: best = max(best, min(sc)); return
        for j in (i - 1, i + 1):
            if 0 <= j < n:
                sc[j] += points[j]; go(j, left - 1, sc); sc[j] -= points[j]
    go(-1, m, [0] * n)
    return best
check(maxScore3449, ms_b, lambda: [arr(ri(2, 4), 1, 5), ri(1, 11)], 150)
P(3449, "maxScore", [["points", "number[]"], ["m", "number"]], "number",
"""You have an array `gameScore` of length `n`, all zeros, and a pointer that starts at index -1 (just before the array). You make at most `m` moves. Each move shifts the pointer by one, to `i + 1` or `i - 1`, and after the move the pointer must lie in `[0, n - 1]`; landing on index `i` adds `points[i]` to `gameScore[i]`. Return the largest possible value of the minimum entry of `gameScore` after your moves.

Constraints: 2 ≤ n ≤ 1500, 1 ≤ points[i] ≤ 10⁶, 1 ≤ m ≤ 10⁹.""", maxScore3449,
 [[[2, 4], 3], [[1, 2, 3], 5], [[5, 5], 1], [[1, 1], 2], [[3, 1, 4, 1, 5], 9]]
 + [[arr(ri(2, 50), 1, 100), ri(1, 500)] for _ in range(3)] + [[arr(1500, 1, 10**6), 10**9], [arr(1500, 1, 10), 2500], [[10**6] * 1500, 10**9]])

# ======================= 3453 / 3454 =======================

def separateSquares(squares):
    ev = defaultdict(int)
    for x, y, l in squares: ev[y] += l; ev[y + l] -= l
    T = sum(l * l for _, _, l in squares); half = Fraction(T, 2)
    ys = sorted(ev); f = 0; slope = 0
    for a, b in zip(ys, ys[1:]):
        slope += ev[a]; g = f + slope * (b - a)
        if g >= half: return round(float(a + (half - f) / slope), 9)
        f = g
def _bisect_y(f, T, lo, hi):
    for _ in range(100):
        m = (lo + hi) / 2
        if f(m) >= T / 2: hi = m
        else: lo = m
    return hi
def ss_b(squares):
    T = sum(l * l for _, _, l in squares)
    f = lambda Y: sum(l * min(max(Y - y, 0), l) for _, y, l in squares)
    return _bisect_y(f, T, min(y for _, y, _ in squares), max(y + l for _, y, l in squares))
def sqCase(n, C, Lm):
    return [[ri(0, C), ri(0, C), ri(1, Lm)] for _ in range(n)]
for _ in range(300):
    a = sqCase(ri(1, 5), 10, 6); assert abs(separateSquares(a) - ss_b(a)) < 1e-6, a
P(3453, "separateSquares", [["squares", "number[][]"]], "number",
"""Each `squares[i] = [x, y, l]` is an axis-aligned square with bottom-left corner `(x, y)` and side `l`. Find the lowest `y`-coordinate of a horizontal line such that the total area of the squares above the line equals the total area below it. Squares may overlap; overlapping area is counted once per square that covers it. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ squares.length ≤ 1000, 0 ≤ x, y ≤ 10⁹, 1 ≤ l ≤ 10⁹.""", separateSquares,
 [[[[0, 0, 1], [2, 2, 1]]], [[[0, 0, 2], [1, 1, 1]]], [[[5, 3, 4]]], [[[0, 0, 1], [0, 5, 1], [0, 9, 1]]]]
 + [[sqCase(ri(2, 30), 50, 20)] for _ in range(3)] + [[sqCase(600, 10**9, 10**9)], [sqCase(1000, 10**4, 10)]], cmp="float")

def separateSquaresII(squares):
    xs = sorted({v for x, _, l in squares for v in (x, x + l)}); xi = {v: i for i, v in enumerate(xs)}; m = len(xs) - 1
    cov = [0] * (4 * m); ln = [0] * (4 * m)
    def upd(nd, lo, hi, a, b, d):
        if b <= lo or hi <= a: return
        if a <= lo and hi <= b: cov[nd] += d
        else:
            mid = (lo + hi) // 2; upd(2 * nd, lo, mid, a, b, d); upd(2 * nd + 1, mid, hi, a, b, d)
        if cov[nd]: ln[nd] = xs[hi] - xs[lo]
        elif hi - lo == 1: ln[nd] = 0
        else: ln[nd] = ln[2 * nd] + ln[2 * nd + 1]
    ev = sorted([(y, 1, x, l) for x, y, l in squares] + [(y + l, -1, x, l) for x, y, l in squares])
    slabs = []; prev = None
    for y, d, x, l in ev:
        if prev is not None and y > prev: slabs.append((prev, y, ln[1]))
        upd(1, 0, m, xi[x], xi[x + l], d); prev = y
    T = sum((b - a) * w for a, b, w in slabs); half = Fraction(T, 2); f = 0
    for a, b, w in slabs:
        g = f + (b - a) * w
        if g >= half: return round(float(a + (half - f) / w), 9)
        f = g
def ss2_b(squares):
    C = max(max(x + l, y + l) for x, y, l in squares)
    rows = [0] * C
    for r in range(C):
        cells = set()
        for x, y, l in squares:
            if y <= r < y + l: cells.update(range(x, x + l))
        rows[r] = len(cells)
    T = sum(rows)
    f = lambda Y: sum(rows[r] * min(max(Y - r, 0), 1) for r in range(C))
    return _bisect_y(f, T, 0, C)
for _ in range(300):
    a = sqCase(ri(1, 5), 8, 5); assert abs(separateSquaresII(a) - ss2_b(a)) < 1e-6, a
P(3454, "separateSquares", [["squares", "number[][]"]], "number",
"""Each `squares[i] = [x, y, l]` is an axis-aligned square with bottom-left corner `(x, y)` and side `l`. Find the lowest `y`-coordinate of a horizontal line such that the area covered by squares above the line equals the area covered below it. Here area covered by several squares is counted only once (take the area of their union). Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ squares.length ≤ 1000, 0 ≤ x, y ≤ 10⁹, 1 ≤ l ≤ 10⁹.""", separateSquaresII,
 [[[[0, 0, 1], [2, 2, 1]]], [[[0, 0, 2], [1, 1, 1]]], [[[0, 0, 4], [0, 0, 2]]], [[[5, 3, 4]]]]
 + [[sqCase(ri(2, 30), 50, 20)] for _ in range(3)] + [[sqCase(600, 10**9, 10**9)], [sqCase(900, 10**4, 300)]], cmp="float")

# ======================= 3464 =======================

def maxDistance3464(side, points, k):
    P4 = 4 * side
    def pos(x, y):
        if y == 0: return x
        if x == side: return side + y
        if y == side: return 3 * side - x
        return P4 - y
    a = sorted(pos(x, y) for x, y in points); n = len(a)
    def ok(d):
        for i in range(n):
            cur = a[i]; j = i; good = True
            for _ in range(k - 1):
                j = bisect.bisect_left(a, cur + d)
                if j >= n: good = False; break
                cur = a[j]
            if good and cur - a[i] <= P4 - d: return True
        return False
    lo, hi = 0, side
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ok(m): lo = m
        else: hi = m - 1
    return lo
def mdist_b(side, points, k):
    return max(min(abs(p[0] - q[0]) + abs(p[1] - q[1]) for p, q in combinations(c, 2)) for c in combinations(points, k))
def bdPts(side, n):
    s = set()
    while len(s) < n:
        t = ri(0, 3); v = ri(0, side)
        s.add([(v, 0), (side, v), (v, side), (0, v)][t])
    return [list(p) for p in s]
check(maxDistance3464, mdist_b, lambda: (lambda sd: (lambda pts: [sd, pts, ri(4, len(pts))])(bdPts(sd, ri(4, min(8, 4 * sd)))))(ri(1, 6)), 300)
P(3464, "maxDistance", [["side", "number"], ["points", "number[][]"], ["k", "number"]], "number",
"""All points in `points` are distinct and lie on the boundary of the square with corners `(0, 0)` and `(side, side)`. Choose `k` of them so that the smallest Manhattan distance `|x1 - x2| + |y1 - y2|` between any two chosen points is as large as possible, and return that value.

Constraints: 1 ≤ side ≤ 10⁹, 4 ≤ points.length ≤ min(4·side, 500), 4 ≤ k ≤ min(25, points.length).""", maxDistance3464,
 [[2, [[0, 2], [2, 0], [2, 2], [0, 0]], 4], [2, [[0, 0], [1, 2], [2, 0], [2, 2], [2, 1]], 4], [2, [[0, 0], [0, 1], [0, 2], [1, 2], [2, 0], [2, 2], [2, 1]], 5],
  [1, [[0, 0], [1, 0], [1, 1], [0, 1]], 4]]
 + [(lambda pts: [50, pts, ri(4, min(25, len(pts)))])(bdPts(50, ri(4, 60))) for _ in range(3)]
 + [[10**9, bdPts(10**9, 500), 25], [10**9, bdPts(10**9, 500), 4], [1000, bdPts(1000, 500), 13]])

# ======================= 3477 =======================

def numOfUnplacedFruits(fruits, baskets):
    used = [False] * len(baskets); left = 0
    for f in fruits:
        for j, b in enumerate(baskets):
            if not used[j] and b >= f: used[j] = True; break
        else: left += 1
    return left
assert numOfUnplacedFruits([4, 2, 5], [3, 5, 4]) == 1 and numOfUnplacedFruits([3, 6, 1], [6, 4, 7]) == 0
P(3477, "numOfUnplacedFruits", [["fruits", "number[]"], ["baskets", "number[]"]], "number",
"""There are `n` fruit types with quantities `fruits[i]` and `n` baskets with capacities `baskets[j]`. Go through the fruit types from left to right; put each into the leftmost basket that is still empty and has capacity at least its quantity. Each basket holds at most one fruit type. A fruit type with no such basket stays unplaced. Return the number of unplaced fruit types.

Constraints: 1 ≤ n ≤ 100, 1 ≤ fruits[i], baskets[j] ≤ 1000.""", numOfUnplacedFruits,
 [[[4, 2, 5], [3, 5, 4]], [[3, 6, 1], [6, 4, 7]], [[5], [4]], [[1], [1]], [[2, 2], [1, 3]]]
 + [(lambda n: [arr(n, 1, 20), arr(n, 1, 20)])(ri(2, 30)) for _ in range(3)] + [[arr(100, 1, 1000), arr(100, 1, 1000)], [list(range(1000, 900, -1)), list(range(901, 1001))]])

dump(__file__)

from pk import *

def sortedRows(r, c):
    return [sorted(R.choice([0, 1]) for _ in range(c)) for _ in range(r)]

# ---------------- 1428 ----------------
def leftMostColumnWithOne(mat):
    r, c = 0, len(mat[0]) - 1; ans = -1
    while r < len(mat) and c >= 0:
        if mat[r][c] == 1: ans = c; c -= 1
        else: r += 1
    return ans
def lmc_b(mat):
    cols = [j for row in mat for j, v in enumerate(row) if v == 1]
    return min(cols) if cols else -1
def lmcCase(r, c):
    m = []
    for _ in range(r):
        k = ri(0, c) if R.random() < .7 else c
        m.append([0] * k + [1] * (c - k))
    return m
check(leftMostColumnWithOne, lmc_b, lambda: [lmcCase(ri(1, 6), ri(1, 6))])
P(1428, "leftMostColumnWithOne", [["mat", "number[][]"]], "number",
"""A binary matrix `mat` has every row sorted in non-decreasing order (some 0s, then some 1s). Return the index of the leftmost column that contains at least one 1, or -1 if the matrix has no 1 at all.

In the original problem the matrix is hidden behind an API, so aim for O(rows + cols) cell reads rather than scanning every cell.

Constraints: 1 ≤ rows ≤ 100, 1 ≤ cols ≤ 60, mat[i][j] is 0 or 1, every row is sorted in non-decreasing order.""", leftMostColumnWithOne,
 [[[[0, 0, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]]], [[[0, 0], [0, 0]]], [[[1]]], [[[0]]], [[[0, 0, 0, 0, 1]]]]
 + [[lmcCase(ri(1, 20), ri(1, 20))] for _ in range(4)] + [[lmcCase(100, 60)], [[[0] * 59 + [1] for _ in range(100)]]])

# ---------------- 1439 ----------------
def kthSmallest(mat, k):
    cur = [0]
    for row in mat:
        cur = sorted(a + b for a in cur for b in row)[:k]
    return cur[k - 1]
def ks_b(mat, k):
    return sorted(sum(p) for p in product(*mat))[k - 1]
def ksCase(m, n, hi):
    mat = [sorted(arr(n, 1, hi)) for _ in range(m)]
    return [mat, ri(1, min(200, n ** m))]
check(kthSmallest, ks_b, lambda: ksCase(ri(1, 4), ri(1, 4), 10))
P(1439, "kthSmallest", [["mat", "number[][]"], ["k", "number"]], "number",
"""You are given an `m x n` matrix `mat` whose rows are each sorted in non-decreasing order. Build an array by choosing exactly one element from every row; its sum is the sum of the chosen elements. Among all `n^m` such choices (counted separately even if they give equal sums), return the `k`-th smallest sum (1-indexed).

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ mat[i][j] ≤ 5000, rows sorted in non-decreasing order, 1 ≤ k ≤ min(200, n^m).""", kthSmallest,
 [[[[1, 3, 11], [2, 4, 6]], 5], [[[1, 10, 10], [1, 4, 5], [2, 3, 6]], 7], [[[4]], 1], [[[1, 1], [1, 1]], 4]]
 + [ksCase(ri(1, 6), ri(1, 6), 50) for _ in range(4)] + [ksCase(40, 40, 5000), ksCase(10, 40, 5000)])

# ---------------- 1482 ----------------
def minDays(bloomDay, m, k):
    if m * k > len(bloomDay): return -1
    def ok(d):
        b = run = 0
        for x in bloomDay:
            if x <= d:
                run += 1
                if run == k: b += 1; run = 0
            else: run = 0
        return b >= m
    lo, hi = min(bloomDay), max(bloomDay)
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def md_b(bloomDay, m, k):
    for d in sorted(set(bloomDay)):
        b = run = 0
        for x in bloomDay:
            run = run + 1 if x <= d else 0
            if run == k: b += 1; run = 0
        if b >= m: return d
    return -1
check(minDays, md_b, lambda: [arr(ri(1, 10), 1, 10), ri(1, 4), ri(1, 4)])
P(1482, "minDays", [["bloomDay", "number[]"], ["m", "number"], ["k", "number"]], "number",
"""A garden has flowers in a row; flower `i` blooms on day `bloomDay[i]` and stays bloomed afterwards. You must make `m` bouquets, each from `k` adjacent bloomed flowers, and each flower can be used in at most one bouquet. Return the smallest day on which this is possible, or -1 if it never is.

Constraints: 1 ≤ bloomDay.length ≤ 1500, 1 ≤ bloomDay[i] ≤ 10⁹, 1 ≤ m ≤ 10⁴, 1 ≤ k ≤ 10⁴.""", minDays,
 [[[1, 10, 3, 10, 2], 3, 1], [[1, 10, 3, 10, 2], 3, 2], [[7, 7, 7, 7, 12, 7, 7], 2, 3], [[5], 1, 1], [[1000000000, 1000000000], 1, 1]]
 + [[arr(ri(1, 50), 1, 100), ri(1, 10), ri(1, 5)] for _ in range(4)]
 + [[arr(1500, 1, 10**9), 100, 3], [arr(1500, 1, 10**9), 1500, 1]])

# ---------------- 1488 ----------------
def avoidFlood(rains):
    full, dry = {}, []
    for i, x in enumerate(rains):
        if x == 0: dry.append(i); continue
        if x in full:
            j = bisect.bisect_right(dry, full[x])
            if j == len(dry): return False
            dry.pop(j)
        full[x] = i
    return True
def af_b(rains):
    @lru_cache(None)
    def go(i, st):
        if i == len(rains): return True
        x = rains[i]
        if x:
            if x in st: return False
            return go(i + 1, st | frozenset([x]))
        if not st: return go(i + 1, st)
        return any(go(i + 1, st - frozenset([l])) for l in st)
    return go(0, frozenset())
check(avoidFlood, af_b, lambda: [[R.choice([0, 0, 1, 2, 3, 4]) for _ in range(ri(1, 12))]])
def afCase(n, lakes):
    return [[0 if R.random() < .45 else ri(1, lakes) for _ in range(n)]]
P(1488, "avoidFlood", [["rains", "number[]"]], "boolean",
"""All lakes start empty. On day `i`, if `rains[i] > 0` it rains over lake `rains[i]` and that lake becomes full; if the lake was already full, it floods. If `rains[i] == 0`, no rain falls and you may choose one lake to dry (make it empty); drying an empty lake does nothing.

Return `true` if you can choose the lakes to dry so that no lake ever floods, and `false` otherwise.

Constraints: 1 ≤ rains.length ≤ 4000, 0 ≤ rains[i] ≤ 10⁹.""", avoidFlood,
 [[[1, 2, 3, 4]], [[1, 2, 0, 0, 2, 1]], [[1, 2, 0, 1, 2]], [[0]], [[1, 0, 1]], [[1, 1, 0]], [[1, 0, 2, 0, 2, 1]]]
 + [afCase(ri(5, 40), 6) for _ in range(4)] + [afCase(4000, 500), afCase(1200, 10**9),
    [[ri(1, 10**9) for _ in range(1000)] + [0] * 1000]])

# ---------------- 1521 ----------------
def closestToTarget(arr, target):
    cur, best = set(), 10**18
    for x in arr:
        cur = {v & x for v in cur} | {x}
        for v in cur: best = min(best, abs(v - target))
    return best
def ctt_b(arr, target):
    best = 10**18
    for i in range(len(arr)):
        v = -1
        for j in range(i, len(arr)):
            v = arr[j] if v == -1 else v & arr[j]; best = min(best, abs(v - target))
    return best
check(closestToTarget, ctt_b, lambda: [arr(ri(1, 10), 1, 64), ri(0, 70)])
P(1521, "closestToTarget", [["arr", "number[]"], ["target", "number"]], "number",
"""For indices `0 ≤ l ≤ r < arr.length`, let `f(l, r)` be the bitwise AND of `arr[l], arr[l+1], ..., arr[r]`. Return the minimum possible value of `|f(l, r) - target|`.

Constraints: 1 ≤ arr.length ≤ 1800, 1 ≤ arr[i] ≤ 10⁶, 0 ≤ target ≤ 10⁷.""", closestToTarget,
 [[[9, 12, 3, 7, 15], 5], [[1000000, 1000000, 1000000], 1], [[1, 2, 4, 8, 16], 0], [[6], 6], [[5, 7], 10000000]]
 + [[arr(ri(1, 60), 1, 10**6), ri(0, 10**6)] for _ in range(4)] + [[arr(1800, 1, 10**6), ri(0, 10**6)], [arr(1800, 1, 10**6), 0]])

# ---------------- 1539 ----------------
def findKthPositive(arr, k):
    lo, hi = 0, len(arr)
    while lo < hi:
        mid = (lo + hi) // 2
        if arr[mid] - mid - 1 < k: lo = mid + 1
        else: hi = mid
    return lo + k
def fkp_b(arr, k):
    s = set(arr); x = 0
    while k:
        x += 1
        if x not in s: k -= 1
    return x
def fkpCase(n, hi, kmax):
    return [sorted(R.sample(range(1, hi + 1), n)), ri(1, kmax)]
check(findKthPositive, fkp_b, lambda: fkpCase(ri(1, 8), 15, 15))
P(1539, "findKthPositive", [["arr", "number[]"], ["k", "number"]], "number",
"""`arr` is a strictly increasing array of positive integers. Return the `k`-th positive integer (1-indexed) that does not appear in `arr`.

Constraints: 1 ≤ arr.length ≤ 1000, 1 ≤ arr[i] ≤ 1000, arr is strictly increasing, 1 ≤ k ≤ 1000.""", findKthPositive,
 [[[2, 3, 4, 7, 11], 5], [[1, 2, 3, 4], 2], [[5, 6, 7], 3], [[1], 1], [[1000], 1000]]
 + [fkpCase(ri(1, 50), 100, 100) for _ in range(4)] + [[list(range(1, 1001)), 1000], fkpCase(500, 1000, 1000)])

# ---------------- 1552 ----------------
def maxDistance(position, m):
    p = sorted(position)
    def ok(d):
        c, last = 1, p[0]
        for x in p[1:]:
            if x - last >= d: c += 1; last = x
        return c >= m
    lo, hi = 1, (p[-1] - p[0]) // (m - 1)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def mxd_b(position, m):
    return max(min(b - a for a, b in zip(c, c[1:])) for c in combinations(sorted(position), m))
check(maxDistance, mxd_b, lambda: (lambda n: [R.sample(range(1, 40), n), ri(2, n)])(ri(2, 8)))
P(1552, "maxDistance", [["position", "number[]"], ["m", "number"]], "number",
"""There are baskets at the distinct integer positions `position[i]` on a line. Put `m` balls into `m` different baskets so that the smallest distance between any two balls is as large as possible. Return that largest possible minimum distance.

Constraints: 2 ≤ position.length ≤ 1500, 1 ≤ position[i] ≤ 10⁹, all positions distinct, 2 ≤ m ≤ position.length.""", maxDistance,
 [[[1, 2, 3, 4, 7], 3], [[5, 4, 3, 2, 1, 1000000000], 2], [[1, 3, 6, 10], 4], [[1, 1000000000], 2]]
 + [(lambda n: [R.sample(range(1, 1000), n), ri(2, n)])(ri(2, 40)) for _ in range(4)]
 + [[R.sample(range(1, 10**9), 1500), 50], [R.sample(range(1, 10**9), 1500), 1500]])

# ---------------- 1562 ----------------
def findLatestStep(arr, m):
    n = len(arr); L = [0] * (n + 2); cnt = [0] * (n + 2); ans = -1
    for step, x in enumerate(arr, 1):
        a, b = L[x - 1], L[x + 1]; t = a + b + 1
        cnt[a] -= 1; cnt[b] -= 1; cnt[t] += 1
        L[x - a] = L[x + b] = t
        if cnt[m] > 0: ans = step
    return ans
def fls_b(arr, m):
    n = len(arr); s = [0] * n; ans = -1
    for step, x in enumerate(arr, 1):
        s[x - 1] = 1
        groups = [len(g) for g in "".join(map(str, s)).split("0") if g]
        if m in groups: ans = step
    return ans
def perm(n): a = list(range(1, n + 1)); R.shuffle(a); return a
check(findLatestStep, fls_b, lambda: (lambda n: [perm(n), ri(1, n)])(ri(1, 10)))
P(1562, "findLatestStep", [["arr", "number[]"], ["m", "number"]], "number",
"""Start with a binary string of length `n` that is all zeros. `arr` is a permutation of `1..n`; at step `i` (1-indexed) the bit at position `arr[i-1]` (positions are 1-indexed) is set to 1. A group is a maximal block of consecutive 1s. Return the latest step after which some group has length exactly `m`, or -1 if that never happens.

Constraints: 1 ≤ n ≤ 3000, arr is a permutation of 1..n, 1 ≤ m ≤ n.""", findLatestStep,
 [[[3, 5, 1, 2, 4], 1], [[3, 1, 5, 4, 2], 2], [[1], 1], [[2, 1], 2], [[1, 2, 3, 4], 3]]
 + [(lambda n: [perm(n), ri(1, n)])(ri(1, 60)) for _ in range(4)] + [[perm(3000), 3], [perm(3000), 3000]])

# ---------------- 1608 ----------------
def specialArray(nums):
    for x in range(len(nums) + 1):
        if sum(v >= x for v in nums) == x: return x
    return -1
def sa_fast(nums):
    s = sorted(nums, reverse=True); n = len(s)
    for x in range(n + 1):
        if (x == 0 or s[x - 1] >= x) and (x == n or s[x] < x): return x
    return -1
check(sa_fast, specialArray, lambda: [arr(ri(1, 8), 0, 10)])
P(1608, "specialArray", [["nums", "number[]"]], "number",
"""Call `nums` special if there is an integer `x` such that exactly `x` elements of `nums` are greater than or equal to `x` (`x` need not be an element of `nums`). If such an `x` exists it is unique; return it. Otherwise return -1.

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 1000.""", sa_fast,
 [[[3, 5]], [[0, 0]], [[0, 4, 3, 0, 4]], [[3, 6, 7, 7, 0]], [[1000]], [[1, 1, 1]]]
 + [[arr(ri(1, 20), 0, 20)] for _ in range(4)] + [[arr(100, 0, 1000)], [arr(100, 0, 100)]])

# ---------------- 1618 ----------------
AZ = "abcdefghijklmnopqrstuvwxyz"
def maxFont(text, w, h, fonts, widths, heights):
    cnt = Counter(text)
    def ok(i):
        return heights[i] <= h and sum(widths[i][ord(c) - 97] * k for c, k in cnt.items()) <= w
    lo, hi = -1, len(fonts) - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return -1 if lo < 0 else fonts[lo]
def mf_b(text, w, h, fonts, widths, heights):
    best = -1
    for i, f in enumerate(fonts):
        if heights[i] <= h and sum(widths[i][ord(c) - 97] for c in text) <= w: best = f
    return best
def mfCase(L, nf, scale):
    fonts = sorted(R.sample(range(6, 6 + 3 * nf), nf))
    base = arr(26, 1, 3)
    widths = [[b * f // 6 for b in base] for f in fonts]
    heights = [f + f // 3 for f in fonts]
    text = word(L, AZ[:R.choice([3, 10, 26])])
    tot = sum(widths[R.randrange(nf)][ord(c) - 97] for c in text)
    return [text, ri(max(1, tot // 2), tot * 3 // 2), ri(heights[0] - 1, heights[-1] + 2) if scale else heights[-1], fonts, widths, heights]
check(maxFont, mf_b, lambda: mfCase(ri(1, 10), ri(1, 8), 1))
P(1618, "maxFont", [["text", "string"], ["w", "number"], ["h", "number"], ["fonts", "number[]"], ["widths", "number[][]"], ["heights", "number[]"]], "number",
"""You want to show the string `text` on a single line of a screen of width `w` and height `h`. You may pick a font size from the strictly increasing array `fonts`. For the font `fonts[i]`, the letter `c` has width `widths[i][c - 'a']` and every letter has height `heights[i]`. Text fits if the sum of the widths of its letters is at most `w` and the height is at most `h`.

Widths and heights never decrease as the font size grows. Return the largest font size from `fonts` at which `text` fits, or -1 if none does. (In the original problem the sizes come from a hidden `FontInfo` API, so binary search over `fonts`.)

Constraints: 1 ≤ text.length ≤ 10⁴, text is lowercase English letters, 1 ≤ fonts.length ≤ 100, fonts strictly increasing, widths[i].length = 26, 1 ≤ widths[i][j], heights[i] ≤ 200, widths and heights non-decreasing in i, 1 ≤ w ≤ 10⁷, 1 ≤ h ≤ 10⁴.""", maxFont,
 [["helloworld", 80, 20, [6, 8, 10, 12, 14, 16, 18, 24, 36], [[1 + f // 6] * 26 for f in [6, 8, 10, 12, 14, 16, 18, 24, 36]], [f + 2 for f in [6, 8, 10, 12, 14, 16, 18, 24, 36]]],
  ["leetcode", 1000, 50, [1, 2, 4], [[f] * 26 for f in [1, 2, 4]], [f * 2 for f in [1, 2, 4]]],
  ["easyquestion", 100, 100, [10, 15, 20, 25], [[f] * 26 for f in [10, 15, 20, 25]], [f for f in [10, 15, 20, 25]]]]
 + [mfCase(ri(1, 40), ri(1, 20), 1) for _ in range(4)] + [mfCase(10000, 60, 1), mfCase(10000, 60, 0)])

# ---------------- 1631 ----------------
def minimumEffortPath(heights):
    m, n = len(heights), len(heights[0]); dist = [[10**9] * n for _ in range(m)]
    dist[0][0] = 0; pq = [(0, 0, 0)]
    while pq:
        d, i, j = heapq.heappop(pq)
        if d > dist[i][j]: continue
        if i == m - 1 and j == n - 1: return d
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n:
                nd = max(d, abs(heights[a][b] - heights[i][j]))
                if nd < dist[a][b]: dist[a][b] = nd; heapq.heappush(pq, (nd, a, b))
    return dist[m - 1][n - 1]
def mep_b(heights):
    m, n = len(heights), len(heights[0])
    for e in sorted({abs(heights[i][j] - heights[a][b]) for i in range(m) for j in range(n) for a, b in ((i + 1, j), (i, j + 1)) if a < m and b < n} | {0}):
        seen = {(0, 0)}; st = [(0, 0)]
        while st:
            i, j = st.pop()
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < n and (a, b) not in seen and abs(heights[a][b] - heights[i][j]) <= e:
                    seen.add((a, b)); st.append((a, b))
        if (m - 1, n - 1) in seen: return e
check(minimumEffortPath, mep_b, lambda: [grid(ri(1, 5), ri(1, 5), 1, 20)])
P(1631, "minimumEffortPath", [["heights", "number[][]"]], "number",
"""`heights` is a grid of cell heights. You start at the top-left cell and want to reach the bottom-right cell, moving up, down, left or right. The effort of a route is the largest absolute height difference between two consecutive cells on it. Return the minimum effort over all routes.

Constraints: 1 ≤ rows, cols ≤ 100, 1 ≤ heights[i][j] ≤ 10⁶.""", minimumEffortPath,
 [[[[1, 2, 2], [3, 8, 2], [5, 3, 5]]], [[[1, 2, 3], [3, 8, 4], [5, 3, 5]]], [[[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]]], [[[7]]], [[[1, 1000000]]]]
 + [[grid(ri(1, 15), ri(1, 15), 1, 100)] for _ in range(4)] + [[grid(60, 60, 1, 10**6)], [grid(80, 50, 1, 50)]])

# ---------------- 1648 ----------------
def maxProfit(inventory, orders):
    a = sorted(inventory, reverse=True) + [0]; tot = 0; w = 0
    for i in range(len(a) - 1):
        w += 1; hi, lo = a[i], a[i + 1]
        if hi == lo: continue
        take = w * (hi - lo)
        if take <= orders:
            tot += w * (hi + lo + 1) * (hi - lo) // 2; orders -= take
        else:
            full, rem = divmod(orders, w)
            tot += w * (hi + hi - full + 1) * full // 2 + rem * (hi - full); orders = 0
        if orders == 0: break
    return tot % MOD
def mp_b(inventory, orders):
    h = [-x for x in inventory]; heapq.heapify(h); t = 0
    for _ in range(orders):
        x = -heapq.heappop(h); t += x; heapq.heappush(h, -(x - 1))
    return t % MOD
def mpCase(n, hi):
    inv = arr(n, 1, hi); return [inv, ri(1, sum(inv))]
check(maxProfit, mp_b, lambda: mpCase(ri(1, 6), 12))
P(1648, "maxProfit", [["inventory", "number[]"], ["orders", "number"]], "number",
"""You have balls of several colors; `inventory[i]` is how many balls of color `i` you have. A customer buying a ball of some color pays the number of balls of that color you have at that moment (before the sale). You must sell exactly `orders` balls, in any order. Return the maximum total value, modulo 10⁹ + 7.

Constraints: 1 ≤ inventory.length ≤ 1000, 1 ≤ inventory[i] ≤ 10⁹, 1 ≤ orders ≤ min(sum(inventory), 10⁹).""", maxProfit,
 [[[2, 5], 4], [[3, 5], 6], [[1000000000], 1000000000], [[1], 1], [[4, 4, 4], 7]]
 + [mpCase(ri(1, 30), 100) for _ in range(4)]
 + [[arr(1000, 1, 10**9), 10**9], [arr(1000, 1, 10**5), 3 * 10**7], [[10**9] * 1000, 10**9]])

# ---------------- 1649 ----------------
def createSortedArray(instructions):
    M = max(instructions); bit = [0] * (M + 1); tot = 0
    for i, x in enumerate(instructions):
        less = 0; j = x - 1
        while j > 0: less += bit[j]; j -= j & -j
        le = 0; j = x
        while j > 0: le += bit[j]; j -= j & -j
        tot += min(less, i - le)
        j = x
        while j <= M: bit[j] += 1; j += j & -j
    return tot % MOD
def csa_b(instructions):
    a, t = [], 0
    for x in instructions:
        t += min(sum(v < x for v in a), sum(v > x for v in a)); a.append(x)
    return t % MOD
check(createSortedArray, csa_b, lambda: [arr(ri(1, 15), 1, 8)])
P(1649, "createSortedArray", [["instructions", "number[]"]], "number",
"""Start with an empty sorted container. Insert the elements of `instructions` one by one, from left to right. Inserting `x` costs the minimum of (the number of elements already in the container that are strictly less than `x`) and (the number that are strictly greater than `x`). Return the total cost of all insertions, modulo 10⁹ + 7.

Constraints: 1 ≤ instructions.length ≤ 3000, 1 ≤ instructions[i] ≤ 10⁵.""", createSortedArray,
 [[[1, 5, 6, 2]], [[1, 2, 3, 6, 5, 4]], [[1, 3, 3, 3, 2, 4, 2, 1, 2]], [[7]], [[5, 5, 5, 5]]]
 + [[arr(ri(1, 80), 1, 30)] for _ in range(4)] + [[arr(3000, 1, 10**5)], [arr(3000, 1, 100)]])

# ---------------- 1713 ----------------
def minOperations(target, arr):
    pos = {v: i for i, v in enumerate(target)}; tails = []
    for x in arr:
        if x in pos:
            p = pos[x]; j = bisect.bisect_left(tails, p)
            if j == len(tails): tails.append(p)
            else: tails[j] = p
    return len(target) - len(tails)
def mo_b(target, arr):
    m, n = len(target), len(arr); dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            dp[i + 1][j + 1] = dp[i][j] + 1 if target[i] == arr[j] else max(dp[i][j + 1], dp[i + 1][j])
    return m - dp[m][n]
def moCase(m, n, hi):
    return [R.sample(range(1, hi + 1), m), arr(n, 1, hi)]
check(minOperations, mo_b, lambda: moCase(ri(1, 8), ri(1, 10), 12))
P(1713, "minOperations", [["target", "number[]"], ["arr", "number[]"]], "number",
"""`target` has distinct integers; `arr` may have duplicates. In one operation you may insert any integer at any position of `arr`. Return the minimum number of operations needed so that `target` becomes a subsequence of `arr`.

Constraints: 1 ≤ target.length, arr.length ≤ 1500, 1 ≤ target[i], arr[i] ≤ 10⁹, target has no duplicates.""", minOperations,
 [[[5, 1, 3], [9, 4, 2, 3, 4]], [[6, 4, 8, 1, 3, 2], [4, 7, 6, 2, 3, 8, 6, 1]], [[1], [1]], [[1, 2], [3, 3]]]
 + [moCase(ri(1, 40), ri(1, 40), 60) for _ in range(4)] + [moCase(1500, 1500, 2000), moCase(800, 1500, 10**9)])

# ---------------- 1739 ----------------
def minimumBoxes(n):
    k = 0
    while (k + 1) * (k + 2) * (k + 3) // 6 <= n: k += 1
    rem = n - k * (k + 1) * (k + 2) // 6; floor = k * (k + 1) // 2; j = 1
    while rem > 0: floor += 1; rem -= j; j += 1
    return floor
def mb_alt(n):
    f = 0
    while True:
        f += 1; k = 0
        while (k + 1) * (k + 2) // 2 <= f: k += 1
        j = f - k * (k + 1) // 2
        if k * (k + 1) * (k + 2) // 6 + j * (j + 1) // 2 >= n: return f
for _n in range(1, 400): assert minimumBoxes(_n) == mb_alt(_n), _n
assert [minimumBoxes(x) for x in (1, 2, 3, 4, 10)] == [1, 2, 3, 3, 6]
P(1739, "minimumBoxes", [["n", "number"]], "number",
"""A storeroom is a cube of side `n`; you must place `n` unit cubes (boxes) in it. A box may sit on the floor anywhere. A box may be placed on top of another box `y` only if each of the four vertical sides of `y` is touching either another box or a wall. Return the minimum possible number of boxes touching the floor.

Constraints: 1 ≤ n ≤ 10⁹.""", minimumBoxes,
 [[3], [4], [10], [1], [2], [5], [20], [21], [100], [12345], [999999999], [10**9]])

# ---------------- 1760 ----------------
def minimumSize(nums, maxOperations):
    lo, hi = 1, max(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum((x - 1) // mid for x in nums) <= maxOperations: hi = mid
        else: lo = mid + 1
    return lo
def ms_b(nums, maxOperations):
    for p in range(1, max(nums) + 1):
        if sum(-(-x // p) - 1 for x in nums) <= maxOperations: return p
check(minimumSize, ms_b, lambda: [arr(ri(1, 6), 1, 30), ri(1, 10)])
P(1760, "minimumSize", [["nums", "number[]"], ["maxOperations", "number"]], "number",
"""Bag `i` holds `nums[i]` balls. One operation takes a bag and splits it into two bags, each with a positive number of balls. After at most `maxOperations` operations, the penalty is the largest number of balls in a bag. Return the minimum possible penalty.

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ maxOperations ≤ 10⁹.""", minimumSize,
 [[[9], 2], [[2, 4, 8, 2], 4], [[7, 17], 2], [[1], 1], [[1000000000], 1000000000]]
 + [[arr(ri(1, 40), 1, 100), ri(1, 100)] for _ in range(4)] + [[arr(1500, 1, 10**9), 10**6], [arr(1500, 1, 10**9), 10**9]])

# ---------------- 1802 ----------------
def maxValue(n, index, maxSum):
    def side(v, L):  # sum of L elements left of peak v: v-1, v-2, ..., at least 1
        if v - 1 >= L: return (v - 1 + v - L) * L // 2
        return (v - 1) * v // 2 + (L - (v - 1))
    lo, hi = 1, maxSum
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid + side(mid, index) + side(mid, n - 1 - index) <= maxSum: lo = mid
        else: hi = mid - 1
    return lo
def mv_b(n, index, maxSum):
    best = 1
    for v in range(1, maxSum + 1):
        if sum(max(1, v - abs(i - index)) for i in range(n)) <= maxSum: best = v
    return best
check(maxValue, mv_b, lambda: (lambda n: [n, ri(0, n - 1), ri(n, 40)])(ri(1, 8)))
P(1802, "maxValue", [["n", "number"], ["index", "number"], ["maxSum", "number"]], "number",
"""Build an array `nums` of length `n` of positive integers in which any two adjacent elements differ by at most 1 and whose sum is at most `maxSum`. Return the largest possible value of `nums[index]`.

Constraints: 1 ≤ n ≤ maxSum ≤ 10⁹, 0 ≤ index < n.""", maxValue,
 [[4, 2, 6], [6, 1, 10], [1, 0, 1], [3, 0, 815094800], [10**9, 0, 10**9], [10**9, 5 * 10**8, 10**9], [2, 1, 10**9]]
 + [(lambda n: [n, ri(0, n - 1), ri(n, 10**9)])(ri(1, 10**9)) for _ in range(4)])

# ---------------- 1818 ----------------
def minAbsoluteSumDiff(nums1, nums2):
    s = sorted(set(nums1)); tot = 0; gain = 0
    for a, b in zip(nums1, nums2):
        d = abs(a - b); tot += d
        j = bisect.bisect_left(s, b)
        if j < len(s): gain = max(gain, d - (s[j] - b))
        if j: gain = max(gain, d - (b - s[j - 1]))
    return (tot - gain) % MOD
def masd_b(nums1, nums2):
    best = sum(abs(a - b) for a, b in zip(nums1, nums2))
    for i in range(len(nums1)):
        for v in nums1:
            c = nums1[:]; c[i] = v; best = min(best, sum(abs(a - b) for a, b in zip(c, nums2)))
    return best % MOD
check(minAbsoluteSumDiff, masd_b, lambda: (lambda n: [arr(n, 1, 20), arr(n, 1, 20)])(ri(1, 7)))
P(1818, "minAbsoluteSumDiff", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays of the same length are given. Their absolute sum difference is the sum of `|nums1[i] - nums2[i]|` over all `i`. You may replace at most one element of `nums1` with a copy of any element of `nums1`. Return the minimum absolute sum difference you can reach, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums1[i], nums2[i] ≤ 10⁵.""", minAbsoluteSumDiff,
 [[[1, 7, 5], [2, 3, 5]], [[2, 4, 6, 8, 10], [2, 4, 6, 8, 10]], [[1, 10, 4, 4, 2, 7], [9, 3, 5, 1, 7, 4]], [[5], [100000]]]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 100)])(ri(1, 50)) for _ in range(4)] + [[arr(2000, 1, 10**5), arr(2000, 1, 10**5)], [[10**5] * 500, [1] * 500]])

# ---------------- 1847 ----------------
def closestRoom(rooms, queries):
    rs = sorted(rooms, key=lambda r: -r[1]); qs = sorted(range(len(queries)), key=lambda i: -queries[i][1])
    ids = []; ans = [-1] * len(queries); j = 0
    for qi in qs:
        p, ms = queries[qi]
        while j < len(rs) and rs[j][1] >= ms: bisect.insort(ids, rs[j][0]); j += 1
        k = bisect.bisect_left(ids, p); best = -1
        for c in (k - 1, k):
            if 0 <= c < len(ids):
                if best == -1 or abs(ids[c] - p) < abs(best - p) or (abs(ids[c] - p) == abs(best - p) and ids[c] < best): best = ids[c]
        ans[qi] = best
    return ans
def cr_b(rooms, queries):
    out = []
    for p, ms in queries:
        c = [(abs(i - p), i) for i, s in rooms if s >= ms]
        out.append(min(c)[1] if c else -1)
    return out
def crCase(n, q, hi):
    ids = R.sample(range(1, hi + 1), n)
    return [[[i, ri(1, hi)] for i in ids], [[ri(1, hi), ri(1, hi)] for _ in range(q)]]
check(closestRoom, cr_b, lambda: crCase(ri(1, 8), ri(1, 8), 20))
P(1847, "closestRoom", [["rooms", "number[][]"], ["queries", "number[][]"]], "number[]",
"""Each hotel room is `[roomId, size]`, with distinct room ids. For each query `[preferred, minSize]`, find the room with size at least `minSize` whose id minimizes `|id - preferred|`; on a tie pick the smaller id. Answer -1 if no room is large enough. Return the answers in query order.

Constraints: 1 ≤ rooms.length ≤ 700, 1 ≤ queries.length ≤ 400, 1 ≤ roomId, size, preferred, minSize ≤ 10⁷.""", closestRoom,
 [[[[2, 2], [1, 2], [3, 2]], [[3, 1], [3, 3], [5, 2]]], [[[1, 4], [2, 3], [3, 5], [4, 1], [5, 2]], [[2, 3], [2, 4], [2, 5]]], [[[7, 7]], [[7, 8], [1, 1]]]]
 + [crCase(ri(1, 40), ri(1, 40), 100) for _ in range(4)] + [crCase(700, 400, 10**7), crCase(700, 400, 5000)])

# ---------------- 1851 ----------------
def minInterval(intervals, queries):
    iv = sorted(intervals); ans = [-1] * len(queries); h = []; j = 0
    for qi in sorted(range(len(queries)), key=lambda i: queries[i]):
        q = queries[qi]
        while j < len(iv) and iv[j][0] <= q:
            heapq.heappush(h, (iv[j][1] - iv[j][0] + 1, iv[j][1])); j += 1
        while h and h[0][1] < q: heapq.heappop(h)
        if h: ans[qi] = h[0][0]
    return ans
def mi_b(intervals, queries):
    return [min((r - l + 1 for l, r in intervals if l <= q <= r), default=-1) for q in queries]
def miCase(n, q, hi, span):
    iv = []
    for _ in range(n):
        l = ri(1, hi); iv.append([l, min(hi, l + ri(0, span))])
    return [iv, arr(q, 1, hi)]
check(minInterval, mi_b, lambda: miCase(ri(1, 8), ri(1, 8), 20, 8))
P(1851, "minInterval", [["intervals", "number[][]"], ["queries", "number[]"]], "number[]",
"""Each interval `[left, right]` covers the integers from `left` to `right` inclusive and has size `right - left + 1`. For each query value `q`, return the size of the smallest interval that contains `q`, or -1 if none does. Return the answers in query order.

Constraints: 1 ≤ intervals.length ≤ 600, 1 ≤ queries.length ≤ 600, 1 ≤ left ≤ right ≤ 10⁷, 1 ≤ queries[j] ≤ 10⁷.""", minInterval,
 [[[[1, 4], [2, 4], [3, 6], [4, 4]], [2, 3, 4, 5]], [[[2, 3], [2, 5], [1, 8], [20, 25]], [2, 19, 5, 22]], [[[5, 5]], [4, 5]]]
 + [miCase(ri(1, 40), ri(1, 40), 100, 30) for _ in range(4)] + [miCase(600, 600, 10**7, 10**6), miCase(600, 600, 10**5, 1000)])

# ---------------- 1870 ----------------
def minSpeedOnTime(dist, hour):
    H = round(hour * 100); n = len(dist)
    if (n - 1) * 100 >= H: return -1
    def ok(s):
        t = sum(-(-d // s) for d in dist[:-1])
        return (t * s + dist[-1]) * 100 <= H * s
    lo, hi = 1, 10**7
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def mso_b(dist, hour):
    H = round(hour * 100)
    for s in range(1, 3000):
        t = sum(-(-d // s) for d in dist[:-1])
        if (t * s + dist[-1]) * 100 <= H * s: return s
    return -1
def msoCase(n, hi):
    return [arr(n, 1, hi), round(ri(max(1, n - 1) * 100 - 50, n * 300) / 100, 2)]
check(minSpeedOnTime, mso_b, lambda: msoCase(ri(1, 5), 20))
P(1870, "minSpeedOnTime", [["dist", "number[]"], ["hour", "number"]], "number",
"""You must reach the office within `hour` hours by taking `n` trains in order; train `i` covers `dist[i]` km. All trains run at the same integer speed you choose (km per hour). Each train after the first departs only at an integer hour, so you may have to wait between trains (e.g. after a ride of 1.5 hours you wait until hour 2). Return the minimum positive integer speed that gets you there in at most `hour` hours, or -1 if no speed works.

`hour` has at most two digits after the decimal point. When an answer exists it is at most 10⁷.

Constraints: 1 ≤ n ≤ 1000, 1 ≤ dist[i] ≤ 10⁵, 1 ≤ hour ≤ 10⁹.""", minSpeedOnTime,
 [[[1, 3, 2], 6], [[1, 3, 2], 2.7], [[1, 3, 2], 1.9], [[5], 1], [[1, 1, 100000], 2.01], [[100000], 1.01]]
 + [msoCase(ri(1, 40), 1000) for _ in range(4)] + [msoCase(1000, 10**5), [arr(1000, 1, 10**5), 999.5], [arr(1000, 1, 10**5), 10**9]])

# ---------------- 1891 ----------------
def maxLength(ribbons, k):
    lo, hi = 0, max(ribbons)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if sum(r // mid for r in ribbons) >= k: lo = mid
        else: hi = mid - 1
    return lo
def ml_b(ribbons, k):
    return max([x for x in range(1, max(ribbons) + 1) if sum(r // x for r in ribbons) >= k], default=0)
check(maxLength, ml_b, lambda: [arr(ri(1, 6), 1, 30), ri(1, 40)])
P(1891, "maxLength", [["ribbons", "number[]"], ["k", "number"]], "number",
"""You have ribbons of integer lengths `ribbons[i]`. You may cut any ribbon into pieces of positive integer length, or leave it whole, and you may throw leftovers away. Return the largest integer `x` such that you can obtain at least `k` pieces of length exactly `x`, or 0 if no such `x` exists.

Constraints: 1 ≤ ribbons.length ≤ 2500, 1 ≤ ribbons[i] ≤ 10⁵, 1 ≤ k ≤ 10⁹.""", maxLength,
 [[[9, 7, 5], 3], [[7, 5, 9], 4], [[5, 7, 9], 22], [[1], 1], [[100000], 100000]]
 + [[arr(ri(1, 50), 1, 1000), ri(1, 500)] for _ in range(4)] + [[arr(2500, 1, 10**5), 10**5], [arr(2500, 1, 10**5), 10**9]])

# ---------------- 1901 ----------------
def findPeakGrid(mat):
    m, n = len(mat), len(mat[0]); lo, hi = 0, n - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        r = max(range(m), key=lambda i: mat[i][mid])
        L = mat[r][mid - 1] if mid else -1; Rt = mat[r][mid + 1] if mid + 1 < n else -1
        if mat[r][mid] > L and mat[r][mid] > Rt: return [r, mid]
        if L > mat[r][mid]: hi = mid - 1
        else: lo = mid + 1
def fpg_b(mat):
    m, n = len(mat), len(mat[0])
    for i in range(m):
        for j in range(n):
            if all(not (0 <= a < m and 0 <= b < n) or mat[a][b] < mat[i][j] for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1))): return [i, j]
def peakCase(m, n):
    a, b = ri(0, m - 1), ri(0, n - 1); top = (m + n) * 1000
    return [[[top - (abs(i - a) + abs(j - b)) * 1000 + ri(0, 999) for j in range(n)] for i in range(m)]]
check(findPeakGrid, fpg_b, lambda: peakCase(ri(1, 6), ri(1, 6)))
P(1901, "findPeakGrid", [["mat", "number[][]"]], "number[]",
"""A peak in a grid is a cell strictly greater than each of its up to four neighbors (cells outside the grid count as -1). No two adjacent cells of `mat` are equal. Return `[row, col]` of a peak.

In general a grid may have many peaks; in these tests every grid has exactly one, so the answer is unique. Aim for O(m log n) or O(n log m) time, not a scan of every cell.

Constraints: 1 ≤ m, n ≤ 300, 1 ≤ mat[i][j] ≤ 10⁶, no two adjacent cells are equal, the grid has exactly one peak.""", findPeakGrid,
 [[[[1, 4], [2, 3]]], [[[10, 20, 15], [21, 30, 14], [7, 16, 12]]], [[[5]]], [[[1, 2, 3, 4]]]]
 + [peakCase(ri(1, 15), ri(1, 15)) for _ in range(4)] + [peakCase(40, 40), peakCase(1, 300), peakCase(60, 20)])

# ---------------- 1923 ----------------
def longestCommonSubpath(n, paths):
    sp = min(paths, key=len)
    def ok(L):
        if L == 0: return True
        common = None
        for p in paths:
            s = {tuple(p[i:i + L]) for i in range(len(p) - L + 1)}
            common = s if common is None else common & s
            if not common: return False
        return True
    lo, hi = 0, len(sp)
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def lcs_b(n, paths):
    best = 0; p0 = paths[0]
    for i in range(len(p0)):
        for j in range(i + 1, len(p0) + 1):
            t = p0[i:j]
            if all(any(p[k:k + len(t)] == t for k in range(len(p) - len(t) + 1)) for p in paths): best = max(best, len(t))
    return best
def walk(n, L):
    p = [ri(0, n - 1)]
    while len(p) < L:
        x = ri(0, n - 1)
        if x != p[-1]: p.append(x)
    return p
def lcsCase(n, k, L, plant):
    paths = [walk(n, ri(1, L)) for _ in range(k)]
    if plant:
        s = walk(n, plant)
        for i, p in enumerate(paths):
            at = ri(0, len(p)); q = p[:at] + s + p[at:]
            paths[i] = [x for j, x in enumerate(q) if j == 0 or x != q[j - 1]]
    return [n, paths]
check(longestCommonSubpath, lcs_b, lambda: lcsCase(ri(2, 4), ri(2, 4), 8, R.choice([0, 0, 2, 3])))
P(1923, "longestCommonSubpath", [["n", "number"], ["paths", "number[][]"]], "number",
"""There are `n` cities numbered `0` to `n - 1`. Each friend's path is a list of cities visited in order; a path never lists the same city twice in a row, but may revisit a city later. Return the length of the longest contiguous subpath (a run of consecutive cities) that appears in every friend's path, or 0 if there is none.

Constraints: 1 ≤ n ≤ 10⁵, 2 ≤ paths.length ≤ 100, total length of all paths ≤ 6000, 1 ≤ paths[i].length, 0 ≤ paths[i][j] < n, paths[i][j] ≠ paths[i][j+1].""", longestCommonSubpath,
 [[5, [[0, 1, 2, 3, 4], [2, 3, 4], [4, 0, 1, 2, 3]]], [3, [[0], [1], [2]]], [5, [[0, 1, 2, 3, 4], [4, 3, 2, 1, 0]]], [1, [[0], [0]]]]
 + [lcsCase(ri(2, 6), ri(2, 5), 30, R.choice([0, 3, 6])) for _ in range(4)]
 + [lcsCase(3, 20, 300, 0), lcsCase(10**5, 4, 1400, 200), lcsCase(2, 100, 50, 10)])

# ---------------- 1954 ----------------
def minimumPerimeter(neededApples):
    lo, hi = 1, 10**5
    while lo < hi:
        mid = (lo + hi) // 2
        if 2 * mid * (mid + 1) * (2 * mid + 1) >= neededApples: hi = mid
        else: lo = mid + 1
    return 8 * lo
def mpr_b(neededApples):
    k = 0
    while True:
        k += 1
        if sum(abs(i) + abs(j) for i in range(-k, k + 1) for j in range(-k, k + 1)) >= neededApples: return 8 * k
for _v in [1, 12, 13, 60, 61, 100, 500, 1000]: assert minimumPerimeter(_v) == mpr_b(_v)
P(1954, "minimumPerimeter", [["neededApples", "number"]], "number",
"""An infinite orchard has an apple tree at every integer point `(i, j)`, and that tree has `|i| + |j|` apples. You buy an axis-aligned square plot centered at `(0, 0)` whose corners are integer points; you collect every tree inside it or on its border. Return the minimum perimeter of a plot holding at least `neededApples` apples.

Constraints: 1 ≤ neededApples ≤ 10¹⁵.""", minimumPerimeter,
 [[1], [13], [1000000000], [12], [60], [61], [10**15], [123456789012345], [999999999999999], [2]])

# ---------------- 1964 ----------------
def longestObstacleCourseAtEachPosition(obstacles):
    tails, out = [], []
    for x in obstacles:
        j = bisect.bisect_right(tails, x)
        if j == len(tails): tails.append(x)
        else: tails[j] = x
        out.append(j + 1)
    return out
def loc_b(obstacles):
    dp = []
    for i, x in enumerate(obstacles):
        dp.append(1 + max([dp[j] for j in range(i) if obstacles[j] <= x], default=0))
    return dp
check(longestObstacleCourseAtEachPosition, loc_b, lambda: [arr(ri(1, 12), 1, 6)])
P(1964, "longestObstacleCourseAtEachPosition", [["obstacles", "number[]"]], "number[]",
"""For each index `i`, find the length of the longest subsequence of `obstacles[0..i]` that includes `obstacles[i]` as its last element and is non-decreasing (each element at least the previous one). Return these lengths as an array.

Constraints: 1 ≤ obstacles.length ≤ 3000, 1 ≤ obstacles[i] ≤ 10⁷.""", longestObstacleCourseAtEachPosition,
 [[[1, 2, 3, 2]], [[2, 2, 1]], [[3, 1, 5, 6, 4, 2]], [[7]], [[5, 5, 5, 5]]]
 + [[arr(ri(1, 40), 1, 10)] for _ in range(4)] + [[arr(2000, 1, 10**7)], [arr(2500, 1, 50)]])

# ---------------- 1966 ----------------
def binarySearchableNumbers(nums):
    n = len(nums); sufmin = [10**18] * (n + 1)
    for i in range(n - 1, -1, -1): sufmin[i] = min(sufmin[i + 1], nums[i])
    mx = -10**18; c = 0
    for i, x in enumerate(nums):
        if x > mx and x < sufmin[i + 1]: c += 1
        mx = max(mx, x)
    return c
def bsn_b(nums):
    def always(a, t):
        if not a: return False
        for p in range(len(a)):
            if a[p] == t: continue
            if a[p] < t:
                if not always(a[p + 1:], t): return False
            elif not always(a[:p], t): return False
        return True
    return sum(always(nums, t) for t in nums)
check(binarySearchableNumbers, bsn_b, lambda: [R.sample(range(-10, 11), ri(1, 7))])
P(1966, "binarySearchableNumbers", [["nums", "number[]"]], "number",
"""Consider this randomized search for a value `target` in a sequence: while the sequence is not empty, pick any element as the pivot. If it equals `target`, return found. If the pivot is less than `target`, remove the pivot and everything to its left; otherwise remove the pivot and everything to its right. If the sequence becomes empty, return not found.

On a sorted sequence this always works, but `nums` may be unsorted. Its values are distinct. Return how many values of `nums` are found for every possible choice of pivots when searched for.

Constraints: 1 ≤ nums.length ≤ 2000, -10⁵ ≤ nums[i] ≤ 10⁵, all values distinct.""", binarySearchableNumbers,
 [[[7]], [[-1, 5, 2]], [[1, 3, 2, 4, 6, 5, 8]], [[3, 2, 1]], [[1, 2, 3, 4]]]
 + [[R.sample(range(-100, 101), ri(1, 40))] for _ in range(4)]
 + [[R.sample(range(-10**5, 10**5 + 1), 2000)], [sorted(R.sample(range(-10**5, 10**5 + 1), 2000))]])

# ---------------- 1970 ----------------
def latestDayToCross(row, col, cells):
    N = row * col; par = list(range(N + 2)); TOP, BOT = N, N + 1
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    land = [[False] * col for _ in range(row)]
    for d in range(len(cells) - 1, -1, -1):
        r, c = cells[d][0] - 1, cells[d][1] - 1; land[r][c] = True; u = r * col + c
        if r == 0: par[f(u)] = f(TOP)
        if r == row - 1: par[f(u)] = f(BOT)
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < row and 0 <= b < col and land[a][b]: par[f(u)] = f(a * col + b)
        if f(TOP) == f(BOT): return d
    return 0
def ldc_b(row, col, cells):
    best = 0
    for d in range(len(cells) + 1):
        water = {(r - 1, c - 1) for r, c in cells[:d]}
        st = [(0, c) for c in range(col) if (0, c) not in water]; seen = set(st)
        while st:
            i, j = st.pop()
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < row and 0 <= b < col and (a, b) not in water and (a, b) not in seen: seen.add((a, b)); st.append((a, b))
        if any(i == row - 1 for i, _ in seen): best = d
    return best
def ldcCase(r, c):
    cells = [[i + 1, j + 1] for i in range(r) for j in range(c)]; R.shuffle(cells); return [r, c, cells]
check(latestDayToCross, ldc_b, lambda: ldcCase(ri(2, 5), ri(2, 5)))
P(1970, "latestDayToCross", [["row", "number"], ["col", "number"], ["cells", "number[][]"]], "number",
"""A `row x col` grid is all land on day 0. On day `i` (1-indexed), the cell `cells[i-1] = [r, c]` (1-indexed) becomes water forever. You can walk on land cells, moving up, down, left or right. Return the last day on which it is still possible to walk from some cell in the top row to some cell in the bottom row using only land cells.

Constraints: 2 ≤ row, col, row·col ≤ 10⁴, cells is a permutation of all `row·col` cells.""", latestDayToCross,
 [[2, 2, [[1, 1], [2, 1], [1, 2], [2, 2]]], [2, 2, [[1, 1], [1, 2], [2, 1], [2, 2]]], [3, 3, [[1, 2], [2, 1], [3, 3], [2, 2], [1, 1], [1, 3], [2, 3], [3, 2], [3, 1]]]]
 + [ldcCase(ri(2, 8), ri(2, 8)) for _ in range(4)] + [ldcCase(40, 40), ldcCase(2, 200), ldcCase(200, 2)])

# ---------------- 2031 ----------------
def subarraysWithMoreOnesThanZeros(nums):
    n = len(nums); off = n + 1; cnt = [0] * (2 * n + 3); cnt[off] = 1
    s = 0; less = 0; tot = 0   # less = number of earlier prefixes < current prefix
    for x in nums:
        if x == 1: less += cnt[s + off]; s += 1
        else: s -= 1; less -= cnt[s + off]
        tot += less; cnt[s + off] += 1
    return tot % MOD
def swm_b(nums):
    c = 0
    for i in range(len(nums)):
        o = 0
        for j in range(i, len(nums)):
            o += 1 if nums[j] else -1; c += o > 0
    return c % MOD
check(subarraysWithMoreOnesThanZeros, swm_b, lambda: [arr(ri(1, 14), 0, 1)])
P(2031, "subarraysWithMoreOnesThanZeros", [["nums", "number[]"]], "number",
"""`nums` contains only 0s and 1s. Return the number of non-empty contiguous subarrays that contain more 1s than 0s, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 8000, nums[i] is 0 or 1.""", subarraysWithMoreOnesThanZeros,
 [[[0, 1, 1, 0, 1]], [[0]], [[1]], [[1, 1, 1]], [[0, 0, 1, 0]]]
 + [[arr(ri(1, 50), 0, 1)] for _ in range(4)] + [[arr(8000, 0, 1)], [[1] * 8000]])

# ---------------- 2040 ----------------
def kthSmallestProduct(nums1, nums2, k):
    def count(v):  # products <= v
        c = 0
        for a in nums1:
            if a > 0: c += bisect.bisect_right(nums2, v // a)
            elif a == 0: c += len(nums2) if v >= 0 else 0
            else: c += len(nums2) - bisect.bisect_left(nums2, -(v // -a))
        return c
    lo, hi = -10**10, 10**10
    while lo < hi:
        mid = (lo + hi) // 2
        if count(mid) >= k: hi = mid
        else: lo = mid + 1
    return lo
def ksp_b(nums1, nums2, k): return sorted(a * b for a in nums1 for b in nums2)[k - 1]
def kspCase(n, m, hi):
    a, b = sorted(arr(n, -hi, hi)), sorted(arr(m, -hi, hi)); return [a, b, ri(1, n * m)]
check(kthSmallestProduct, ksp_b, lambda: kspCase(ri(1, 6), ri(1, 6), 6), 400)
P(2040, "kthSmallestProduct", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number",
"""`nums1` and `nums2` are sorted in non-decreasing order and may contain negative numbers and zeros. Among all products `nums1[i] * nums2[j]` (one for every pair of indices), return the `k`-th smallest (1-indexed).

Constraints: 1 ≤ nums1.length, nums2.length ≤ 5000, -10⁵ ≤ nums1[i], nums2[j] ≤ 10⁵, 1 ≤ k ≤ nums1.length · nums2.length.""", kthSmallestProduct,
 [[[2, 5], [3, 4], 2], [[-4, -2, 0, 3], [2, 4], 6], [[-2, -1, 0, 1, 2], [-3, -1, 2, 4, 5], 3], [[0], [0], 1], [[-100000], [100000], 1]]
 + [kspCase(ri(1, 30), ri(1, 30), 20) for _ in range(4)] + [kspCase(1500, 1500, 10**5), kspCase(500, 2000, 10**5)])

# ---------------- 2064 ----------------
def minimizedMaximum(n, quantities):
    lo, hi = 1, max(quantities)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(-(-q // mid) for q in quantities) <= n: hi = mid
        else: lo = mid + 1
    return lo
def mm_b(n, quantities):
    x = 1
    while sum(-(-q // x) for q in quantities) > n: x += 1
    return x
check(minimizedMaximum, mm_b, lambda: (lambda q: [ri(len(q), 15), q])(arr(ri(1, 6), 1, 30)))
P(2064, "minimizedMaximum", [["n", "number"], ["quantities", "number[]"]], "number",
"""There are `n` stores and several product types; `quantities[i]` items of type `i` must all be distributed. Each store receives items of at most one product type, in any amount (possibly none). Let `x` be the largest number of items any store receives. Return the minimum possible `x`.

Constraints: 1 ≤ quantities.length ≤ 2000, quantities.length ≤ n ≤ 10⁵, 1 ≤ quantities[i] ≤ 10⁵.""", minimizedMaximum,
 [[6, [11, 6]], [7, [15, 10, 10]], [1, [100000]], [5, [1, 1, 1, 1, 1]]]
 + [(lambda q: [ri(len(q), 200), q])(arr(ri(1, 30), 1, 1000)) for _ in range(4)]
 + [[100000, arr(2000, 1, 10**5)], [2000, arr(2000, 1, 10**5)]])

# ---------------- 2070 ----------------
def maximumBeauty(items, queries):
    it = sorted(items); ps = []; best = 0; bs = []
    for p, b in it: best = max(best, b); ps.append(p); bs.append(best)
    out = []
    for q in queries:
        j = bisect.bisect_right(ps, q); out.append(bs[j - 1] if j else 0)
    return out
def mbt_b(items, queries):
    return [max([b for p, b in items if p <= q], default=0) for q in queries]
def mbtCase(n, q, hi):
    return [[[ri(1, hi), ri(1, hi)] for _ in range(n)], arr(q, 1, hi)]
check(maximumBeauty, mbt_b, lambda: mbtCase(ri(1, 8), ri(1, 8), 20))
P(2070, "maximumBeauty", [["items", "number[][]"], ["queries", "number[]"]], "number[]",
"""Each item is `[price, beauty]`. For each query value `q`, return the largest beauty among items with price at most `q`, or 0 if no item is that cheap. Return the answers in query order.

Constraints: 1 ≤ items.length, queries.length ≤ 700, 1 ≤ price, beauty, queries[j] ≤ 10⁹.""", maximumBeauty,
 [[[[1, 2], [3, 2], [2, 4], [5, 6], [3, 5]], [1, 2, 3, 4, 5, 6]], [[[1, 2], [1, 2], [1, 3], [1, 4]], [1]], [[[10, 1000]], [5]]]
 + [mbtCase(ri(1, 40), ri(1, 40), 100) for _ in range(4)] + [mbtCase(700, 700, 10**9), mbtCase(300, 300, 1000)])

dump(__file__)

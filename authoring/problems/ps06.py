from pk import *
def subs(a): return [(i, j) for i in range(len(a)) for j in range(i + 1, len(a) + 1)]
def qs(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out

# ======================= Level 14: advanced combinations =======================

def maximumSegmentSum(nums, removeQueries):
    n = len(nums); par = list(range(n)); sm = [0] * n; alive = [False] * n; out = [0] * n; best = 0
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for q in range(n - 1, 0, -1):
        i = removeQueries[q]; alive[i] = True; sm[i] = nums[i]
        for j in (i - 1, i + 1):
            if 0 <= j < n and alive[j]:
                a, b = find(i), find(j); par[b] = a; sm[a] += sm[b]
        best = max(best, sm[find(i)]); out[q - 1] = best
    return out
def mss_b(nums, removeQueries):
    a = nums[:]; gone = [False] * len(a); out = []
    for q in removeQueries:
        gone[q] = True; best = s = 0
        for i, x in enumerate(a):
            if gone[i]: s = 0
            else: s += x; best = max(best, s)
        out.append(best)
    return out
check(maximumSegmentSum, mss_b, lambda: (lambda n: [arr(n, 1, 9), R.sample(range(n), n)])(ri(1, 9)))
P(2382, "maximumSegmentSum", [["nums", "number[]"], ["removeQueries", "number[]"]], "number[]",
"""All elements of `nums` are positive. The `i`-th query removes the element at index `removeQueries[i]`, splitting the array into segments of consecutive remaining elements; each index is removed exactly once. After each query, record the largest segment sum (0 if nothing remains). Return the recorded values.

Constraints: 1 ≤ nums.length ≤ 1200, 1 ≤ nums[i] ≤ 10⁹, removeQueries is a permutation of 0..n-1.""", maximumSegmentSum,
 [[[1, 2, 5, 6, 1], [0, 3, 2, 4, 1]], [[3, 2, 11, 1], [3, 2, 1, 0]], [[7], [0]]]
 + [(lambda n: [arr(n, 1, 100), R.sample(range(n), n)])(ri(1, 200)) for _ in range(4)] + [[arr(1200, 1, 10**9), R.sample(range(1200), 1200)]])

def subsequenceSumOr(nums):
    r = s = 0
    for x in nums: s += x; r |= x | s
    return r
def sso_b(nums):
    r = 0
    for m in range(1 << len(nums)): r |= sum(nums[i] for i in range(len(nums)) if m >> i & 1)
    return r
check(subsequenceSumOr, sso_b, lambda: [arr(ri(1, 10), 0, 40)], 400)
P(2505, "subsequenceSumOr", [["nums", "number[]"]], "number",
"""Return the bitwise OR of the sums of all subsequences of `nums` (including the empty subsequence, whose sum is 0). A subsequence keeps any subset of the elements in order.

Constraints: 1 ≤ nums.length ≤ 10⁴, 0 ≤ nums[i] ≤ 10⁹.""", subsequenceSumOr,
 [[[2, 1, 0, 3]], [[0, 0, 0]], [[5]], [[1, 1, 1, 1]]] + [[arr(ri(1, 200), 0, 100)] for _ in range(3)] + [[arr(3000, 0, 10**9)]])

def gcdValues(nums, queries):
    M = max(nums); cnt = [0] * (M + 1)
    for x in nums: cnt[x] += 1
    g = [0] * (M + 1)
    for d in range(M, 0, -1):
        c = sum(cnt[d::d]); g[d] = c * (c - 1) // 2
        for m in range(2 * d, M + 1, d): g[d] -= g[m]
    pre = list(accumulate(g))
    return [bisect.bisect_right(pre, q) for q in queries]
def gv_b(nums, queries):
    s = sorted(math.gcd(nums[i], nums[j]) for i in range(len(nums)) for j in range(i + 1, len(nums)))
    return [s[q] for q in queries]
check(gcdValues, gv_b, lambda: (lambda n: [arr(n, 1, 30), [ri(0, n * (n - 1) // 2 - 1) for _ in range(4)]])(ri(2, 8)))
P(3312, "gcdValues", [["nums", "number[]"], ["queries", "number[]"]], "number[]",
"""Compute `gcd(nums[i], nums[j])` for every pair `i < j` and sort these values in non-decreasing order to form `gcdPairs`. For each query `q`, return `gcdPairs[q]` (0-indexed).

Constraints: 2 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 5 × 10⁴, 1 ≤ queries.length ≤ 1200, 0 ≤ queries[i] < n(n-1)/2.""", gcdValues,
 [[[2, 3, 4], [0, 2, 2]], [[4, 4, 2, 1], [5, 3, 1, 0]], [[2, 2], [0, 0]]]
 + [(lambda n: [arr(n, 1, 200), [ri(0, n * (n - 1) // 2 - 1) for _ in range(30)]])(ri(2, 100)) for _ in range(4)]
 + [[arr(3000, 1, 5 * 10**4), [ri(0, 3000 * 2999 // 2 - 1) for _ in range(1200)]]])

def maxDifference3445(s, k):
    n = len(s); best = -10**9
    for a in "01234":
        for b in "01234":
            if a == b: continue
            pa = [0]; pb = [0]
            for ch in s: pa.append(pa[-1] + (ch == a)); pb.append(pb[-1] + (ch == b))
            # min over valid left ends, keyed by parity of (pa, pb)
            INF = 10**9; mn = [[INF, INF], [INF, INF]]; l = 0
            for r in range(k, n + 1):
                # add all left ends l with r - l >= k and pb[l] < pb[r] (b appears at least once in the window)
                while l <= r - k and pb[l] < pb[r]:
                    v = pa[l] - pb[l]; p = (pa[l] & 1, pb[l] & 1)
                    if v < mn[p[0]][p[1]]: mn[p[0]][p[1]] = v
                    l += 1
                need = ((pa[r] & 1) ^ 1, pb[r] & 1)   # odd a-count, even b-count
                if mn[need[0]][need[1]] < INF: best = max(best, pa[r] - pb[r] - mn[need[0]][need[1]])
    return best
def md_b(s, k):
    best = None
    for i, j in subs(s):
        if j - i < k: continue
        c = Counter(s[i:j])
        for a in c:
            for b in c:
                if c[a] % 2 == 1 and c[b] % 2 == 0 and c[b] > 0:
                    v = c[a] - c[b]; best = v if best is None else max(best, v)
    return best
def mdCase(n):
    while True:
        s = "".join(R.choice("01234"[:ri(2, 5)]) for _ in range(n)); k = ri(1, n)
        if md_b(s, k) is not None: return [s, k]
check(maxDifference3445, md_b, lambda: mdCase(ri(3, 10)), 300)
P(3445, "maxDifference", [["s", "string"], ["k", "number"]], "number",
"""`s` consists of digits `'0'` to `'4'`. For a substring of length at least `k`, pick two characters `a` and `b` such that `a` occurs an odd number of times in it and `b` occurs a non-zero even number of times. Return the largest value of `freq(a) - freq(b)` over all such substrings and choices. At least one valid choice exists.

Constraints: 3 ≤ s.length ≤ 2 × 10⁴, s uses only '0'-'4', 1 ≤ k ≤ s.length.""", maxDifference3445,
 [["12233", 4], ["1122211", 3], ["110", 3], ["0011", 1]]
 + [mdCase(ri(3, 60)) for _ in range(3)] + [["".join(R.choice("01234") for _ in range(20000)), 50], ["".join(R.choice("012") for _ in range(10000)), 9000]])

def maxSubarrays3480(n, conflictingPairs):
    # for each left end l, the right end is limited by the smallest b over pairs (a, b) with a >= l (a < b)
    by = [[] for _ in range(n + 2)]
    for a, b in conflictingPairs:
        a, b = min(a, b), max(a, b); by[a].append(b)
    best1 = best2 = n + 1; gain = [0] * (n + 2); base = 0
    for l in range(n, 0, -1):
        for b in by[l]:
            if b < best1: best2 = best1; best1 = b
            elif b < best2: best2 = b
        base += best1 - l
        gain[best1] += best2 - best1
    return base + max(gain)
def ms3480_b(n, conflictingPairs):
    best = 0
    for skip in range(len(conflictingPairs)):
        ps = [p for i, p in enumerate(conflictingPairs) if i != skip]; c = 0
        for l in range(1, n + 1):
            for r in range(l, n + 1):
                if all(not (l <= a <= r and l <= b <= r) for a, b in ps): c += 1
        best = max(best, c)
    return best
def cpCase(n, m):
    out = []
    for _ in range(m):
        a, b = R.sample(range(1, n + 1), 2); out.append([a, b])
    return out
check(maxSubarrays3480, ms3480_b, lambda: (lambda n: [n, cpCase(n, ri(1, 5))])(ri(2, 8)), 300)
P(3480, "maxSubarrays", [["n", "number"], ["conflictingPairs", "number[][]"]], "number",
"""Consider the array `[1, 2, ..., n]`. Each pair `[a, b]` in `conflictingPairs` (with `a ≠ b`) forbids any subarray that contains both `a` and `b`. Remove exactly one pair from `conflictingPairs`, then count the non-empty subarrays that contain no remaining forbidden pair. Return the largest count you can get.

Constraints: 2 ≤ n ≤ 10⁵, 1 ≤ conflictingPairs.length ≤ 1200, 1 ≤ a, b ≤ n, a ≠ b.""", maxSubarrays3480,
 [[4, [[2, 3], [1, 4]]], [5, [[1, 2], [2, 5], [3, 5]]], [2, [[1, 2]]], [3, [[1, 3], [1, 3]]]]
 + [(lambda n: [n, cpCase(n, ri(1, 30))])(ri(2, 100)) for _ in range(3)] + [[10**5, cpCase(10**5, 1200)], [3000, cpCase(3000, 1200)]])

def minTime3494(skill, mana):
    n = len(skill); pre = [0] + list(accumulate(skill)); start = 0
    for j in range(1, len(mana)):
        # potion j starts at t; wizard i receives it at t + pre[i]*mana[j] and must be free:
        # previous potion leaves wizard i at start + pre[i+1]*mana[j-1]
        start = max(start + pre[i + 1] * mana[j - 1] - pre[i] * mana[j] for i in range(n))
    return start + pre[n] * mana[-1]
def mt_b(skill, mana):
    n = len(skill); free = [0] * n; t0 = 0
    for m in mana:
        t = t0
        while True:
            cur = t; ok = True
            for i in range(n):
                if cur < free[i]: ok = False; break
                cur += skill[i] * m
            if ok: break
            t += 1
        cur = t
        for i in range(n): cur += skill[i] * m; free[i] = cur
        t0 = t
    return free[-1]
check(minTime3494, mt_b, lambda: [arr(ri(1, 4), 1, 4), arr(ri(1, 4), 1, 4)], 150)
P(3494, "minTime", [["skill", "number[]"], ["mana", "number[]"]], "number",
"""`n` wizards brew `m` potions in order. Every potion passes through wizards `0, 1, ..., n - 1` in order; wizard `i` spends `skill[i] × mana[j]` time on potion `j`. A wizard works on one potion at a time, and a potion must be handed to the next wizard the moment the current wizard finishes it (no waiting), so a potion's start time must be chosen so that every wizard is free when it arrives. Return the earliest time at which all potions are brewed, starting at time 0.

Constraints: 1 ≤ n, m ≤ 300, 1 ≤ skill[i], mana[j] ≤ 5000.""", minTime3494,
 [[[1, 5, 2, 4], [5, 1, 4, 2]], [[1, 1, 1], [1, 1, 1]], [[1, 2, 3, 4], [1, 2]], [[7], [3, 9]]]
 + [[arr(ri(1, 40), 1, 5000), arr(ri(1, 40), 1, 5000)] for _ in range(3)] + [[arr(300, 1, 5000), arr(300, 1, 5000)]])

def subarrayMajority(nums, queries):
    out = []
    for l, r, t in queries:
        c = Counter(nums[l:r + 1]); best = -1; bf = 0
        for v, f in c.items():
            if f >= t and (f > bf or f == bf and v < best): best, bf = v, f
        out.append(best)
    return out
P(3636, "subarrayMajority", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[l, r, threshold]`, look at `nums[l..r]` and return the element that occurs at least `threshold` times there with the highest frequency; on ties in frequency, return the smallest such element. If no element occurs at least `threshold` times, return -1.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ queries.length ≤ 1000, 1 ≤ threshold ≤ r - l + 1.""", subarrayMajority,
 [[[1, 1, 2, 2, 1, 1], [[0, 5, 4], [0, 3, 3], [2, 3, 2]]], [[3, 2, 3, 2, 3, 2, 3], [[0, 6, 4], [1, 5, 2], [2, 4, 1], [3, 3, 1]]], [[9], [[0, 0, 1], [0, 0, 1]]]]
 + [(lambda n: [arr(n, 1, 5), [q + [ri(1, q[1] - q[0] + 1)] for q in qs(n, 40)]])(ri(1, 100)) for _ in range(4)]
 + [[arr(2000, 1, 20), [q + [ri(1, max(1, (q[1] - q[0] + 1) // 10))] for q in qs(2000, 1000)]]])

def xorAfterQueries(nums, queries):
    a = nums[:]
    for l, r, k, v in queries:
        for i in range(l, r + 1, k): a[i] = a[i] * v % MOD
    return reduce(lambda x, y: x ^ y, a)
def xorAfterQueries_fast(nums, queries):
    n = len(nums); B = max(1, int(len(queries) ** 0.5)); a = nums[:]; small = {}
    for l, r, k, v in queries:
        if k >= B:
            for i in range(l, r + 1, k): a[i] = a[i] * v % MOD
        else:
            d = small.setdefault(k, [1] * (n + k))
            d[l] = d[l] * v % MOD
            stop = l + ((r - l) // k + 1) * k
            d[stop] = d[stop] * pow(v, MOD - 2, MOD) % MOD
    for k, d in small.items():
        for i in range(n):
            if i >= k: d[i] = d[i] * d[i - k] % MOD
            a[i] = a[i] * d[i] % MOD
    return reduce(lambda x, y: x ^ y, a)
def xqCase(n, m, V=10**5):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1), ri(1, n), ri(1, V)])
    return out
def xqCaseSmallK(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1), ri(1, 5), ri(1, 10**5)])
    return out
check(xorAfterQueries_fast, xorAfterQueries, lambda: (lambda n: [arr(n, 1, 50), xqCase(n, ri(1, 6), 9)])(ri(1, 10)))
XQ = """Apply the queries in order. A query `[l, r, k, v]` visits `idx = l, l + k, l + 2k, ...` while `idx ≤ r`, and sets `nums[idx] = (nums[idx] × v) mod (10⁹ + 7)`. Return the bitwise XOR of all elements afterwards."""
P(3653, "xorAfterQueries", [["nums", "number[]"], ["queries", "number[][]"]], "number", XQ + """

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ queries.length ≤ 1000, 1 ≤ k ≤ n, 1 ≤ v ≤ 10⁵.""", xorAfterQueries_fast,
 [[[1, 1, 1], [[0, 2, 1, 4]]], [[2, 3, 1, 5, 4], [[1, 4, 2, 3], [0, 2, 1, 2]]], [[7], [[0, 0, 1, 1]]]]
 + [(lambda n: [arr(n, 1, 10**9), xqCase(n, ri(1, 30))])(ri(1, 100)) for _ in range(4)] + [[arr(1000, 1, 10**9), xqCase(1000, 1000)]])
def longestBalanced3719(nums):
    n = len(nums); best = 0
    for i in range(n):
        ev, od = set(), set()
        for j in range(i, n):
            (ev if nums[j] % 2 == 0 else od).add(nums[j])
            if len(ev) == len(od): best = max(best, j - i + 1)
    return best
P(3719, "longestBalanced", [["nums", "number[]"]], "number",
"""A contiguous subarray is balanced if the number of distinct even values in it equals the number of distinct odd values in it. Return the length of the longest balanced subarray, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁵.""", longestBalanced3719,
 [[[2, 5, 4, 3]], [[3, 2, 2, 5, 4]], [[1, 2, 3, 2]], [[2, 4, 6]]] + [[arr(ri(1, 200), 1, 10)] for _ in range(3)] + [[arr(1000, 1, 60)]])

def countMajoritySubarrays(nums, target):
    # +1 for target, -1 otherwise: count pairs of prefixes with pre[j] > pre[i], using a running count of smaller values
    n = len(nums); off = n + 1; cnt = [0] * (2 * n + 3); cnt[off] = 1; s = off; less = 0; res = 0
    for x in nums:
        if x == target: less += cnt[s]; s += 1
        else: s -= 1; less -= cnt[s]
        res += less; cnt[s] += 1
    return res
def cms_b(nums, target): return sum(1 for i, j in subs(nums) if 2 * nums[i:j].count(target) > j - i)
check(countMajoritySubarrays, cms_b, lambda: [arr(ri(1, 9), 1, 3), ri(1, 3)])
CM = """Return the number of non-empty contiguous subarrays in which `target` is the majority element, meaning it occurs strictly more than half the subarray's length."""
P(3737, "countMajoritySubarrays", [["nums", "number[]"], ["target", "number"]], "number", CM + """

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i], target ≤ 10⁹.""", countMajoritySubarrays,
 [[[1, 2, 2, 3], 2], [[1, 1, 1, 1], 1], [[1, 2, 3], 4], [[5], 5]] + [[arr(ri(1, 200), 1, 3), ri(1, 3)] for _ in range(3)] + [[arr(1000, 1, 2), 1]])
P(3739, "countMajoritySubarrays", [["nums", "number[]"], ["target", "number"]], "number", CM + """ The array is long, so an O(n²) scan is too slow.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i], target ≤ 10⁹.""", countMajoritySubarrays,
 [[[1, 2, 2, 3], 2], [[1, 1, 1, 1], 1], [[1, 2, 3], 4], [[5], 5]] + [[arr(ri(1, 200), 1, 3), ri(1, 3)] for _ in range(3)]
 + [[arr(10000, 1, 2), 1], [[R.choice([7, 7, 8, 9]) for _ in range(5000)], 7]])

dump(__file__)

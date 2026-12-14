from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"
def subs(a): return [(i, j) for i in range(len(a)) for j in range(i + 1, len(a) + 1)]
def qs(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out

# ======================= Level 11: binary search & sliding window on prefix sums =======================

def minSubArrayLen(target, nums):
    best = len(nums) + 1; s = i = 0
    for j, x in enumerate(nums):
        s += x
        while s >= target: best = min(best, j - i + 1); s -= nums[i]; i += 1
    return 0 if best > len(nums) else best
def msal_b(target, nums): return min([j - i for i, j in subs(nums) if sum(nums[i:j]) >= target], default=0)
check(minSubArrayLen, msal_b, lambda: [ri(1, 30), arr(ri(1, 9), 1, 9)])
P(209, "minSubArrayLen", [["target", "number"], ["nums", "number[]"]], "number",
"""All elements of `nums` are positive. Return the length of the shortest contiguous subarray whose sum is at least `target`, or 0 if there is none.

Constraints: 1 ≤ target ≤ 10⁹, 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁴.""", minSubArrayLen,
 [[7, [2, 3, 1, 2, 4, 3]], [4, [1, 4, 4]], [11, [1, 1, 1, 1, 1, 1, 1, 1]], [5, [5]]]
 + [[ri(1, 2000), arr(ri(1, 200), 1, 100)] for _ in range(3)] + [[10**6, arr(5000, 1, 10**4)], [10**9, arr(1000, 1, 10**4)]])

def numSubarrayProductLessThanK(nums, k):
    if k <= 1: return 0
    p = 1; i = c = 0
    for j, x in enumerate(nums):
        p *= x
        while p >= k: p //= nums[i]; i += 1
        c += j - i + 1
    return c
def nsp_b(nums, k): return sum(1 for i, j in subs(nums) if reduce(lambda a, b: a * b, nums[i:j]) < k)
check(numSubarrayProductLessThanK, nsp_b, lambda: [arr(ri(1, 8), 1, 6), ri(0, 60)])
P(713, "numSubarrayProductLessThanK", [["nums", "number[]"], ["k", "number"]], "number",
"""All elements of `nums` are positive. Return the number of contiguous subarrays whose product is strictly less than `k`.

Constraints: 1 ≤ nums.length ≤ 8000, 1 ≤ nums[i] ≤ 1000, 0 ≤ k ≤ 10⁶.""", numSubarrayProductLessThanK,
 [[[10, 5, 2, 6], 100], [[1, 2, 3], 0], [[1, 1, 1], 2], [[5], 5]]
 + [[arr(ri(1, 200), 1, 10), ri(0, 1000)] for _ in range(3)] + [[arr(8000, 1, 5), 10**6]])

def longestOnes(nums, k):
    i = z = best = 0
    for j, x in enumerate(nums):
        z += x == 0
        while z > k: z -= nums[i] == 0; i += 1
        best = max(best, j - i + 1)
    return best
def lo_b(nums, k): return max([j - i for i, j in subs(nums) if nums[i:j].count(0) <= k], default=0)
check(longestOnes, lo_b, lambda: (lambda n: [arr(n, 0, 1), ri(0, n)])(ri(1, 9)))
P(1004, "longestOnes", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a binary array. You may flip at most `k` zeros to ones. Return the length of the longest contiguous run of ones you can obtain.

Constraints: 1 ≤ nums.length ≤ 1.5 × 10⁴, nums[i] is 0 or 1, 0 ≤ k ≤ nums.length.""", longestOnes,
 [[[1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2], [[0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3], [[0], 0], [[0, 0], 2]]
 + [(lambda n: [arr(n, 0, 1), ri(0, n // 3)])(ri(1, 200)) for _ in range(3)] + [[arr(15000, 0, 1), 300]])

def equalSubstring(s, t, maxCost):
    i = c = best = 0
    for j in range(len(s)):
        c += abs(ord(s[j]) - ord(t[j]))
        while c > maxCost: c -= abs(ord(s[i]) - ord(t[i])); i += 1
        best = max(best, j - i + 1)
    return best
def es_b(s, t, maxCost): return max([j - i for i, j in subs(s) if sum(abs(ord(a) - ord(b)) for a, b in zip(s[i:j], t[i:j])) <= maxCost], default=0)
check(equalSubstring, es_b, lambda: (lambda n: [word(n, "abcz"), word(n, "abcz"), ri(0, 30)])(ri(1, 8)))
P(1208, "equalSubstring", [["s", "string"], ["t", "string"], ["maxCost", "number"]], "number",
"""`s` and `t` have the same length. Changing `s[i]` into `t[i]` costs `|s[i] - t[i]|` (the difference of their letter codes). Return the length of the longest substring of `s` that can be changed into the matching substring of `t` with total cost at most `maxCost`.

Constraints: 1 ≤ s.length ≤ 1.5 × 10⁴, s and t are lowercase letters, 0 ≤ maxCost ≤ 10⁶.""", equalSubstring,
 [["abcd", "bcdf", 3], ["abcd", "cdef", 3], ["abcd", "acde", 0], ["a", "z", 25]]
 + [(lambda n: [word(n, AZ), word(n, AZ), ri(0, 300)])(ri(1, 200)) for _ in range(3)] + [[word(15000, AZ), word(15000, AZ), 30000]])

def maxScore1423(cardPoints, k):
    n = len(cardPoints); w = n - k; tot = sum(cardPoints)
    if w == 0: return tot
    s = sum(cardPoints[:w]); m = s
    for i in range(w, n): s += cardPoints[i] - cardPoints[i - w]; m = min(m, s)
    return tot - m
def ms1423_b(cardPoints, k): return max(sum(cardPoints[:i]) + sum(cardPoints[len(cardPoints) - (k - i):]) for i in range(k + 1))
check(maxScore1423, ms1423_b, lambda: (lambda n: [arr(n, 1, 9), ri(1, n)])(ri(1, 9)))
P(1423, "maxScore", [["cardPoints", "number[]"], ["k", "number"]], "number",
"""Cards lie in a row with points `cardPoints[i]`. In each of `k` steps you take one card from either the left end or the right end of the row. Return the largest total of points you can take.

Constraints: 1 ≤ cardPoints.length ≤ 10⁴, 1 ≤ cardPoints[i] ≤ 10⁴, 1 ≤ k ≤ cardPoints.length.""", maxScore1423,
 [[[1, 2, 3, 4, 5, 6, 1], 3], [[2, 2, 2], 2], [[9, 7, 7, 9, 7, 7, 9], 7], [[1, 1000, 1], 1], [[1, 79, 80, 1, 1, 1, 200, 1], 3]]
 + [(lambda n: [arr(n, 1, 10**4), ri(1, n)])(ri(1, 200)) for _ in range(3)] + [[arr(6000, 1, 10**4), 2500]])

def minOperations1658(nums, x):
    w = sum(nums) - x
    if w < 0: return -1
    i = s = 0; best = -1
    for j, v in enumerate(nums):
        s += v
        while s > w: s -= nums[i]; i += 1
        if s == w: best = max(best, j - i + 1)
    return -1 if best < 0 else len(nums) - best
def mo1658_b(nums, x):
    n = len(nums); b = [a + c for a in range(n + 1) for c in range(n - a + 1) if sum(nums[:a]) + sum(nums[n - c:]) == x]
    return min(b) if b else -1
check(minOperations1658, mo1658_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 40)])
P(1658, "minOperations", [["nums", "number[]"], ["x", "number"]], "number",
"""In one operation you remove either the leftmost or the rightmost element of `nums` and subtract its value from `x`. Return the fewest operations that bring `x` to exactly 0, or -1 if it is impossible.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁴, 1 ≤ x ≤ 10⁹.""", minOperations1658,
 [[[1, 1, 4, 2, 3], 5], [[5, 6, 7, 8, 9], 4], [[3, 2, 20, 1, 1, 3], 10], [[5], 5], [[1, 1], 3]]
 + [(lambda a: [a, sum(a[:ri(0, len(a))]) + ri(0, 3)])(arr(ri(1, 200), 1, 20)) for _ in range(3)]
 + [(lambda a: [a, sum(a[:1000]) + sum(a[-1500:])])(arr(6000, 1, 10**4))])

def maxConsecutiveAnswers(answerKey, k):
    return max(longestOnes([c == "T" for c in answerKey], k), longestOnes([c == "F" for c in answerKey], k))
P(2024, "maxConsecutiveAnswers", [["answerKey", "string"], ["k", "number"]], "number",
"""`answerKey` is a string of `'T'` and `'F'`. You may change at most `k` characters. Return the length of the longest run of identical characters you can obtain.

Constraints: 1 ≤ answerKey.length ≤ 3 × 10⁴, 1 ≤ k ≤ answerKey.length.""", maxConsecutiveAnswers,
 [["TTFF", 2], ["TFFT", 1], ["TTFTTFTT", 1], ["F", 1]]
 + [(lambda n: [word(n, "TF"), ri(1, n)])(ri(1, 200)) for _ in range(3)] + [[word(30000, "TF"), 400]])

def findMaxAverage644(nums, k):
    pre = [0] + list(accumulate(nums)); n = len(nums); best = -10**18
    for i in range(n):
        for j in range(i + k, n + 1):
            v = (pre[j] - pre[i]) / (j - i)
            if v > best: best = v
    return round(best, 9)
P(644, "findMaxAverage", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the largest average of a contiguous subarray of length at least `k`. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ k ≤ nums.length ≤ 1000, -10⁴ ≤ nums[i] ≤ 10⁴.""", findMaxAverage644,
 [[[1, 12, -5, -6, 50, 3], 4], [[5], 1], [[-1, -2, -3], 2], [[0, 4, 0, 3, 2], 1]]
 + [(lambda n: [arr(n, -10**4, 10**4), ri(1, n)])(ri(1, 100)) for _ in range(3)] + [[arr(1000, -10**4, 10**4), 300]], cmp="float")

def rangeSum1508(nums, n, left, right):
    pre = [0] + list(accumulate(nums)); pp = [0] + list(accumulate(pre))
    def count_le(t):   # (count, total) of subarray sums <= t
        cnt = tot = 0; i = 0
        for j in range(1, n + 1):
            while pre[j] - pre[i] > t: i += 1
            cnt += j - i; tot += pre[j] * (j - i) - (pp[j] - pp[i])
        return cnt, tot
    def first(k):   # sum of the k smallest subarray sums
        lo, hi = 0, pre[n]
        while lo < hi:
            m = (lo + hi) // 2
            if count_le(m)[0] >= k: hi = m
            else: lo = m + 1
        c, t = count_le(lo)
        return t - (c - k) * lo
    return (first(right) - first(left - 1)) % MOD
def rs_b(nums, n, left, right):
    s = sorted(sum(nums[i:j]) for i, j in subs(nums)); return sum(s[left - 1:right]) % MOD
check(rangeSum1508, rs_b, lambda: (lambda n: (lambda l: [arr(n, 1, 9), n, l, ri(l, n * (n + 1) // 2)])(ri(1, n * (n + 1) // 2)))(ri(1, 7)))
P(1508, "rangeSum", [["nums", "number[]"], ["n", "number"], ["left", "number"], ["right", "number"]], "number",
"""`nums` has `n` positive elements. Write down the sums of all `n(n+1)/2` non-empty contiguous subarrays and sort them in increasing order. Return the sum of the elements from position `left` to position `right` (1-indexed, inclusive) of that sorted list, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums[i] ≤ 100, 1 ≤ left ≤ right ≤ n(n+1)/2.""", rangeSum1508,
 [[[1, 2, 3, 4], 4, 1, 5], [[1, 2, 3, 4], 4, 3, 4], [[1, 2, 3, 4], 4, 1, 10], [[7], 1, 1, 1]]
 + [(lambda n: (lambda l: [arr(n, 1, 100), n, l, ri(l, n * (n + 1) // 2)])(ri(1, n * (n + 1) // 2)))(ri(1, 60)) for _ in range(3)]
 + [[arr(2000, 1, 100), 2000, 12345, 1900000]])

def waysToSplit(nums):
    n = len(nums); pre = list(accumulate(nums)); tot = pre[-1]; res = 0
    for i in range(n - 2):
        L = pre[i]
        lo = max(i + 1, bisect.bisect_left(pre, 2 * L, i + 1, n - 1))
        hi = bisect.bisect_right(pre, (tot + L) // 2, i + 1, n - 1) - 1
        if hi >= lo: res += hi - lo + 1
    return res % MOD
def wts_b(nums):
    n = len(nums); c = 0
    for i in range(1, n):
        for j in range(i + 1, n):
            a, b, d = sum(nums[:i]), sum(nums[i:j]), sum(nums[j:]); c += a <= b <= d
    return c
check(waysToSplit, wts_b, lambda: [arr(ri(3, 9), 0, 5)])
P(1712, "waysToSplit", [["nums", "number[]"]], "number",
"""Split `nums` (non-negative) into three non-empty contiguous parts `left`, `mid`, `right`. A split is good if `sum(left) ≤ sum(mid) ≤ sum(right)`. Return the number of good splits modulo 10⁹ + 7.

Constraints: 3 ≤ nums.length ≤ 8000, 0 ≤ nums[i] ≤ 10⁴.""", waysToSplit,
 [[[1, 1, 1]], [[1, 2, 2, 2, 5, 0]], [[3, 2, 1]], [[0, 0, 0, 0]]]
 + [[arr(ri(3, 200), 0, 10)] for _ in range(3)] + [[arr(8000, 0, 4)], [[0] * 7000]])

def chalkReplacer(chalk, k):
    k %= sum(chalk)
    return bisect.bisect_right(list(accumulate(chalk)), k)
def cr_b(chalk, k):
    k %= sum(chalk)
    for i, c in enumerate(chalk):
        if k < c: return i
        k -= c
check(chalkReplacer, cr_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 200)])
P(1894, "chalkReplacer", [["chalk", "number[]"], ["k", "number"]], "number",
"""Students `0` to `n - 1` take turns in order, starting again from student 0 after the last. Student `i` uses `chalk[i]` pieces of chalk on their turn. There are `k` pieces at the start. Return the index of the first student who finds fewer pieces than they need.

Constraints: 1 ≤ chalk.length ≤ 10⁴, 1 ≤ chalk[i] ≤ 10⁵, 1 ≤ k ≤ 10⁹.""", chalkReplacer,
 [[[5, 1, 5], 22], [[3, 4, 1, 2], 25], [[1], 1], [[2, 2], 4]]
 + [[arr(ri(1, 200), 1, 100), ri(1, 10**9)] for _ in range(3)] + [[arr(5000, 1, 10**5), 10**9]])

def maxTotalFruits(fruits, startPos, k):
    pos = [p for p, a in fruits]; pre = [0] + list(accumulate(a for p, a in fruits)); best = 0
    def total(l, r):
        i = bisect.bisect_left(pos, l); j = bisect.bisect_right(pos, r); return pre[j] - pre[i]
    for x in range(0, k + 1):   # go x left first then right, or x right first then left
        best = max(best, total(startPos - x, startPos + max(0, k - 2 * x)), total(startPos - max(0, k - 2 * x), startPos + x))
    return best
def mtf_b(fruits, startPos, k):
    best = 0
    for l in range(startPos - k, startPos + 1):
        for r in range(startPos, startPos + k + 1):
            if min(startPos - l, r - startPos) + (r - l) <= k:
                best = max(best, sum(a for p, a in fruits if l <= p <= r))
    return best
def fruitsCase(m, hi):
    return [[p, ri(1, 10**4)] for p in sorted(R.sample(range(0, hi + 1), m))]
check(maxTotalFruits, mtf_b, lambda: [fruitsCase(ri(1, 6), 20), ri(0, 20), ri(0, 12)])
P(2106, "maxTotalFruits", [["fruits", "number[][]"], ["startPos", "number"], ["k", "number"]], "number",
"""Fruit lies on an infinite line: `fruits[i] = [position, amount]`, sorted by position with distinct positions. You start at `startPos` and may walk at most `k` steps in total, left or right, one unit per step, collecting all fruit at every position you reach. Return the most fruit you can collect.

Constraints: 1 ≤ fruits.length ≤ 2200, 0 ≤ position, startPos ≤ 2 × 10⁵, 1 ≤ amount ≤ 10⁴, 0 ≤ k ≤ 2000.""", maxTotalFruits,
 [[[[2, 8], [6, 3], [8, 6]], 5, 4], [[[0, 9], [4, 1], [5, 7], [6, 2], [7, 4], [10, 9]], 5, 4], [[[0, 3], [6, 4], [8, 5]], 3, 2], [[[5, 5]], 5, 0]]
 + [[fruitsCase(ri(1, 50), 200), ri(0, 200), ri(0, 100)] for _ in range(3)] + [[fruitsCase(2200, 2 * 10**5), 10**5, 2000]])

def maximumWhiteTiles(tiles, carpetLen):
    tiles = sorted(tiles); starts = [a for a, b in tiles]
    pre = [0] + list(accumulate(b - a + 1 for a, b in tiles)); best = 0
    for i, (a, b) in enumerate(tiles):
        end = a + carpetLen - 1; j = bisect.bisect_right(starts, end) - 1
        cov = pre[j] - pre[i] + min(tiles[j][1], end) - tiles[j][0] + 1
        best = max(best, cov)
    return best
def mwt_b(tiles, carpetLen):
    white = set(x for a, b in tiles for x in range(a, b + 1)); lo = min(white); hi = max(white)
    return max(sum(1 for x in range(s, s + carpetLen) if x in white) for s in range(lo, hi + 1))
def tilesCase(m, hi, maxlen):
    pts = sorted(R.sample(range(1, hi), 2 * m)); return [[pts[2 * i], pts[2 * i + 1]] for i in range(m)]
check(maximumWhiteTiles, mwt_b, lambda: [tilesCase(ri(1, 4), 40, 5), ri(1, 15)])
P(2271, "maximumWhiteTiles", [["tiles", "number[][]"], ["carpetLen", "number"]], "number",
"""Each `[l, r]` in `tiles` marks the tiles `l..r` as white; the ranges do not overlap. A carpet of length `carpetLen` covers `carpetLen` consecutive tiles and can be placed anywhere. Return the most white tiles one carpet can cover.

Constraints: 1 ≤ tiles.length ≤ 1500, 1 ≤ l ≤ r ≤ 10⁹, ranges are disjoint, 1 ≤ carpetLen ≤ 10⁹.""", maximumWhiteTiles,
 [[[[1, 5], [10, 11], [12, 18], [20, 25], [30, 32]], 10], [[[10, 11], [1, 1]], 2], [[[1, 1]], 1], [[[1, 1000000000]], 1000000000]]
 + [[tilesCase(ri(1, 40), 1000, 50), ri(1, 200)] for _ in range(3)] + [[R.sample(tilesCase(1500, 10**9, 0), 1500), 10**6]])

def countSubarrays2302(nums, k):
    i = s = c = 0
    for j, x in enumerate(nums):
        s += x
        while s * (j - i + 1) >= k: s -= nums[i]; i += 1
        c += j - i + 1
    return c
def cs2302_b(nums, k): return sum(1 for i, j in subs(nums) if sum(nums[i:j]) * (j - i) < k)
check(countSubarrays2302, cs2302_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 100)])
P(2302, "countSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""The score of an array is its sum multiplied by its length. All elements of `nums` are positive. Return the number of non-empty contiguous subarrays whose score is strictly less than `k`.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 10¹⁵.""", countSubarrays2302,
 [[[2, 1, 4, 3, 5], 10], [[1, 1, 1], 5], [[9], 9], [[9], 10]]
 + [[arr(ri(1, 200), 1, 100), ri(1, 10**6)] for _ in range(3)] + [[arr(3500, 1, 10**5), 10**15], [arr(4000, 1, 100), 10**8]])

def minSizeSubarray(nums, target):
    tot = sum(nums); n = len(nums); full = target // tot; rem = target % tot
    if rem == 0: return full * n
    b = nums + nums; first = {0: -1}; s = 0; best = None
    for i, x in enumerate(b):
        s += x
        if s - rem in first:
            L = i - first[s - rem]; best = L if best is None else min(best, L)
        first[s] = i
    return -1 if best is None else full * n + best
def mss_b(nums, target):
    n = len(nums); best = None
    for i in range(n):
        s = 0
        for L in range(1, 3 * n + (target // sum(nums)) * n + 1):
            s += nums[(i + L - 1) % n]
            if s == target: best = L if best is None else min(best, L)
            if s >= target: break
    return -1 if best is None else best
check(minSizeSubarray, mss_b, lambda: [arr(ri(1, 6), 1, 5), ri(1, 60)])
P(2875, "minSizeSubarray", [["nums", "number[]"], ["target", "number"]], "number",
"""Repeat `nums` (positive elements) infinitely to form an infinite array. Return the length of the shortest contiguous subarray of the infinite array whose sum is exactly `target`, or -1 if there is none.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ target ≤ 10⁹.""", minSizeSubarray,
 [[[1, 2, 3], 5], [[1, 1, 1, 2, 3], 4], [[2, 4, 6, 8], 3], [[1], 1000]]
 + [[arr(ri(1, 200), 1, 20), ri(1, 10**5)] for _ in range(3)] + [[arr(4000, 1, 10**5), 10**9], [arr(5000, 1, 3), 777777]])

def countKConstraintSubstrings(s, k, queries):
    n = len(s); left = [0] * n; i = 0; c = [0, 0]
    for j, ch in enumerate(s):
        c[int(ch)] += 1
        while c[0] > k and c[1] > k: c[int(s[i])] -= 1; i += 1
        left[j] = i
    pre = [0] + list(accumulate(j - left[j] + 1 for j in range(n)))
    out = []
    for l, r in queries:
        # first j >= l with left[j] >= l (left is non-decreasing)
        p = bisect.bisect_left(left, l, l, r + 1)
        m = p - l   # j in [l, p): every start in [l, j] works
        out.append(m * (m + 1) // 2 + pre[r + 1] - pre[p])
    return out
def ckc_b(s, k, queries):
    return [sum(1 for i in range(l, r + 1) for j in range(i + 1, r + 2) if s[i:j].count("0") <= k or s[i:j].count("1") <= k) for l, r in queries]
check(countKConstraintSubstrings, ckc_b, lambda: (lambda n: [word(n, "01"), ri(1, 3), qs(n, 4)])(ri(1, 10)))
P(3261, "countKConstraintSubstrings", [["s", "string"], ["k", "number"], ["queries", "number[][]"]], "number[]",
"""A binary string satisfies the k-constraint if it has at most `k` zeros or at most `k` ones. For each query `[l, r]`, return the number of non-empty substrings of `s[l..r]` that satisfy the k-constraint.

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ k ≤ s.length, 1 ≤ queries.length ≤ 1500.""", countKConstraintSubstrings,
 [["0001111", 2, [[0, 6]]], ["010101", 1, [[0, 5], [1, 4], [2, 3]]], ["1", 1, [[0, 0]]]]
 + [(lambda n: [word(n, "01"), ri(1, 5), qs(n, 30)])(ri(1, 200)) for _ in range(4)] + [[word(10**4, "01"), 7, qs(10**4, 1500)]])

def minimumSumSubarray(nums, l, r):
    best = None
    for i, j in subs(nums):
        if l <= j - i <= r:
            s = sum(nums[i:j])
            if s > 0 and (best is None or s < best): best = s
    return -1 if best is None else best
P(3364, "minimumSumSubarray", [["nums", "number[]"], ["l", "number"], ["r", "number"]], "number",
"""Return the smallest sum that is strictly greater than 0 among all contiguous subarrays whose length is between `l` and `r` inclusive, or -1 if no such subarray has a positive sum.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ l ≤ r ≤ nums.length, -1000 ≤ nums[i] ≤ 1000.""", minimumSumSubarray,
 [[[3, -2, 1, 4], 2, 3], [[-2, 2, -3, 1], 2, 3], [[1, 2, 3, 4], 2, 4], [[-5], 1, 1]]
 + [(lambda n: (lambda a: [arr(n, -1000, 1000), a, ri(a, n)])(ri(1, n)))(ri(1, 100)) for _ in range(4)])

def maximumCoins3413(coins, k):
    def one(cs):
        cs = sorted(cs); starts = [a for a, b, c in cs]
        pre = [0] + list(accumulate((b - a + 1) * c for a, b, c in cs)); best = 0
        for i, (a, b, c) in enumerate(cs):   # window starts at a segment's left end
            end = a + k - 1; j = bisect.bisect_right(starts, end) - 1
            best = max(best, pre[j] - pre[i] + (min(cs[j][1], end) - cs[j][0] + 1) * cs[j][2])
        return best
    return max(one(coins), one([[-b, -a, c] for a, b, c in coins]))
def mc_b(coins, k):
    v = defaultdict(int)
    for a, b, c in coins:
        for x in range(a, b + 1): v[x] = c
    lo = min(a for a, b, c in coins) - k; hi = max(b for a, b, c in coins)
    return max(sum(v[x] for x in range(s, s + k)) for s in range(lo, hi + 1))
def coinsCase(m, hi):
    pts = sorted(R.sample(range(1, hi), 2 * m)); return [[pts[2 * i], pts[2 * i + 1], ri(1, 1000)] for i in range(m)]
check(maximumCoins3413, mc_b, lambda: [coinsCase(ri(1, 4), 40), ri(1, 15)])
P(3413, "maximumCoins", [["coins", "number[][]"], ["k", "number"]], "number",
"""Bags sit at every integer position of a line. Each `[l, r, c]` in `coins` means every bag from position `l` to `r` holds `c` coins; the ranges do not overlap, and bags outside every range are empty. Return the most coins you can collect from `k` consecutive bags.

Constraints: 1 ≤ coins.length ≤ 1500, 1 ≤ l ≤ r ≤ 10⁹, 1 ≤ c ≤ 1000, ranges are disjoint, 1 ≤ k ≤ 10⁹.""", maximumCoins3413,
 [[[[8, 10, 1], [1, 3, 2], [5, 6, 4]], 4], [[[1, 10, 3]], 2], [[[1, 2, 5], [10, 11, 6]], 3], [[[5, 5, 9]], 1000000000]]
 + [[R.sample(c, len(c)), ri(1, 300)] for c in (coinsCase(ri(1, 40), 1000) for _ in range(3))] + [[R.sample(c, len(c)), 10**6] for c in [coinsCase(1500, 10**9)]])

def maxProfit3652(prices, strategy, k):
    n = len(prices); base = sum(p * s for p, s in zip(prices, strategy))
    ps = [0] + list(accumulate(p * s for p, s in zip(prices, strategy))); pp = [0] + list(accumulate(prices))
    best = base; h = k // 2
    for i in range(n - k + 1):
        v = base - (ps[i + k] - ps[i]) + (pp[i + k] - pp[i + h]); best = max(best, v)
    return best
def mp_b(prices, strategy, k):
    n = len(prices); best = sum(p * s for p, s in zip(prices, strategy))
    for i in range(n - k + 1):
        st = strategy[:]
        for j in range(i, i + k): st[j] = 0 if j < i + k // 2 else 1
        best = max(best, sum(p * s for p, s in zip(prices, st)))
    return best
check(maxProfit3652, mp_b, lambda: (lambda n: [arr(n, 1, 9), arr(n, -1, 1), 2 * ri(1, n // 2)])(ri(2, 9)))
P(3652, "maxProfit", [["prices", "number[]"], ["strategy", "number[]"], ["k", "number"]], "number",
"""`prices[i]` is a stock's price on day `i`, and `strategy[i]` is -1 (buy), 0 (hold) or 1 (sell). The profit of a strategy is the sum of `strategy[i] × prices[i]`. You may modify the strategy at most once: choose `k` consecutive days (`k` is even), set the first `k / 2` of them to 0 and the last `k / 2` of them to 1. Return the largest possible profit.

Constraints: 2 ≤ prices.length ≤ 10⁴, prices.length = strategy.length, 1 ≤ prices[i] ≤ 10⁵, strategy[i] is -1, 0 or 1, 2 ≤ k ≤ prices.length, k is even.""", maxProfit3652,
 [[[4, 2, 8], [-1, 0, 1], 2], [[5, 4, 3], [1, 1, 0], 2], [[1, 1], [-1, -1], 2], [[9, 1, 9, 1], [0, 0, 0, 0], 4]]
 + [(lambda n: [arr(n, 1, 10**5), arr(n, -1, 1), 2 * ri(1, n // 2)])(ri(2, 200)) for _ in range(3)]
 + [[arr(3000, 1, 10**5), arr(3000, -1, 1), 600]])

# ======================= Level 12: sorted values & sums of distances =======================

def getSumAbsoluteDifferences(nums):
    n = len(nums); pre = [0] + list(accumulate(nums)); tot = pre[-1]
    return [x * i - pre[i] + (tot - pre[i + 1]) - x * (n - 1 - i) for i, x in enumerate(nums)]
P(1685, "getSumAbsoluteDifferences", [["nums", "number[]"]], "number[]",
"""`nums` is sorted in non-decreasing order. Return an array whose `i`-th value is the sum of `|nums[i] - nums[j]|` over all indices `j`.

Constraints: 2 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ nums[i + 1] ≤ 10⁴.""", getSumAbsoluteDifferences,
 [[[2, 3, 5]], [[1, 4, 6, 8, 10]], [[7, 7]], [[1, 10000]]] + [[sorted(arr(ri(2, 200), 1, 10**4))] for _ in range(3)] + [[sorted(arr(2500, 1, 10**4))]])

def answerQueries(nums, queries):
    pre = list(accumulate(sorted(nums))); return [bisect.bisect_right(pre, q) for q in queries]
P(2389, "answerQueries", [["nums", "number[]"], ["queries", "number[]"]], "number[]",
"""For each query `q`, return the largest size of a subsequence of `nums` (elements in any positions) whose sum is at most `q`.

Constraints: 1 ≤ nums.length, queries.length ≤ 2000, 1 ≤ nums[i], queries[i] ≤ 10⁶.""", answerQueries,
 [[[4, 5, 2, 1], [3, 10, 21]], [[2, 3, 4, 5], [1]], [[1], [1, 1000000]]]
 + [[arr(ri(1, 100), 1, 100), arr(ri(1, 50), 1, 3000)] for _ in range(4)] + [[arr(2000, 1, 10**6), arr(2000, 1, 10**6)]])

def minOperations2602(nums, queries):
    a = sorted(nums); pre = [0] + list(accumulate(a)); n = len(a); out = []
    for q in queries:
        i = bisect.bisect_left(a, q); out.append(q * i - pre[i] + (pre[n] - pre[i]) - q * (n - i))
    return out
P(2602, "minOperations", [["nums", "number[]"], ["queries", "number[]"]], "number[]",
"""One operation increases or decreases one element of `nums` by 1. For each query `q`, return the fewest operations that make every element equal to `q`. Queries are independent.

Constraints: 1 ≤ nums.length, queries.length ≤ 1000, 1 ≤ nums[i], queries[i] ≤ 10⁹.""", minOperations2602,
 [[[3, 1, 6, 8], [1, 5]], [[2, 9, 6, 3], [10]], [[5], [5, 1]]]
 + [[arr(ri(1, 100), 1, 1000), arr(ri(1, 50), 1, 1000)] for _ in range(4)] + [[arr(1000, 1, 10**9), arr(1000, 1, 10**9)]])

def distance2615(nums):
    pos = defaultdict(list)
    for i, x in enumerate(nums): pos[x].append(i)
    out = [0] * len(nums)
    for p in pos.values():
        for i, v in zip(p, getSumAbsoluteDifferences(p)): out[i] = v
    return out
def d2615_b(nums): return [sum(abs(i - j) for j in range(len(nums)) if nums[j] == nums[i]) for i in range(len(nums))]
check(distance2615, d2615_b, lambda: [arr(ri(1, 10), 1, 3)])
DIST = """Return an array whose `i`-th value is the sum of `|i - j|` over every index `j` with `{a}[j] = {a}[i]` (when there is no other such index, the value is 0)."""
P(2615, "distance", [["nums", "number[]"]], "number[]", DIST.format(a="nums") + """

Constraints: 1 ≤ nums.length ≤ 3500, 0 ≤ nums[i] ≤ 10⁹.""", distance2615,
 [[[1, 3, 1, 1, 2]], [[0, 5, 3]], [[7, 7, 7, 7]], [[4]]] + [[arr(ri(1, 200), 0, 5)] for _ in range(3)] + [[arr(3500, 0, 20)]])
P(2121, "getDistances", [["arr", "number[]"]], "number[]", DIST.format(a="arr") + """

Constraints: 1 ≤ arr.length ≤ 3500, 1 ≤ arr[i] ≤ 10⁵.""", distance2615,
 [[[2, 1, 3, 1, 2, 3, 3]], [[10, 5, 10, 10]], [[1]], [[9, 9]]] + [[arr(ri(1, 200), 1, 5)] for _ in range(3)] + [[arr(3500, 1, 30)]])

def maxFrequency1838(nums, k):
    a = sorted(nums); i = s = best = 0
    for j, x in enumerate(a):
        s += x
        while x * (j - i + 1) - s > k: s -= a[i]; i += 1
        best = max(best, j - i + 1)
    return best
def mf_b(nums, k):
    best = 0
    for t in set(nums):
        c = sorted(t - x for x in nums if x <= t); used = cnt = 0
        for d in c:
            if used + d <= k: used += d; cnt += 1
        best = max(best, cnt)
    return best
check(maxFrequency1838, mf_b, lambda: [arr(ri(1, 8), 1, 9), ri(0, 10)])
P(1838, "maxFrequency", [["nums", "number[]"], ["k", "number"]], "number",
"""One operation increases any element of `nums` by 1. With at most `k` operations in total, return the largest possible frequency of a single value.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 10⁵.""", maxFrequency1838,
 [[[1, 2, 4], 5], [[1, 4, 8, 13], 5], [[3, 9, 6], 2], [[5], 1]]
 + [[arr(ri(1, 200), 1, 100), ri(1, 300)] for _ in range(3)] + [[arr(6000, 1, 10**5), 10**5]])

def minimumRemoval(beans):
    a = sorted(beans); n = len(a); tot = sum(a)
    return min(tot - x * (n - i) for i, x in enumerate(a))
def mr_b(beans): return min(sum(b if b < t else b - t for b in beans) for t in set(beans) | {0})
check(minimumRemoval, mr_b, lambda: [arr(ri(1, 8), 1, 9)])
P(2171, "minimumRemoval", [["beans", "number[]"]], "number",
"""Each bag holds `beans[i]` beans. Remove beans so that every bag that still has beans holds the same number (bags may become empty). Return the fewest beans to remove.

Constraints: 1 ≤ beans.length ≤ 5000, 1 ≤ beans[i] ≤ 10⁵.""", minimumRemoval,
 [[[4, 1, 6, 5]], [[2, 10, 3, 2]], [[7]], [[1, 100000]]] + [[arr(ri(1, 200), 1, 100)] for _ in range(3)] + [[arr(5000, 1, 10**5)]])

def minCost2448(nums, cost):
    pr = sorted(zip(nums, cost)); half = (sum(cost) + 1) // 2; acc = 0
    for v, c in pr:
        acc += c
        if acc >= half: t = v; break
    return sum(abs(x - t) * c for x, c in zip(nums, cost))
def mc2448_b(nums, cost): return min(sum(abs(x - t) * c for x, c in zip(nums, cost)) for t in set(nums))
check(minCost2448, mc2448_b, lambda: (lambda n: [arr(n, 1, 20), arr(n, 1, 9)])(ri(1, 8)))
P(2448, "minCost", [["nums", "number[]"], ["cost", "number[]"]], "number",
"""Changing `nums[i]` by 1 (up or down) costs `cost[i]`. Return the smallest total cost to make all elements equal.

Constraints: 1 ≤ nums.length ≤ 4000, nums.length = cost.length, 1 ≤ nums[i], cost[i] ≤ 10⁶.""", minCost2448,
 [[[1, 3, 5, 2], [2, 3, 1, 14]], [[2, 2, 2, 2, 2], [4, 2, 8, 1, 3]], [[1, 100], [5, 5]], [[7], [9]]]
 + [(lambda n: [arr(n, 1, 1000), arr(n, 1, 1000)])(ri(1, 200)) for _ in range(3)] + [[arr(1500, 1, 10**6), arr(1500, 1, 10**6)]])

def maxScore2587(nums):
    return sum(1 for s in accumulate(sorted(nums, reverse=True)) if s > 0)
P(2587, "maxScore", [["nums", "number[]"]], "number",
"""Rearrange `nums` in any order. Its score is the number of positive values among its prefix sums. Return the largest possible score.

Constraints: 1 ≤ nums.length ≤ 10⁴, -10⁶ ≤ nums[i] ≤ 10⁶.""", maxScore2587,
 [[[2, -1, 0, 1, -3, 3, -3]], [[-2, -3, 0]], [[0]], [[5]]] + [[arr(ri(1, 200), -10, 10)] for _ in range(3)] + [[arr(4000, -10**6, 10**6)]])

def sumDistance(nums, s, d):
    p = sorted(x + d if c == "R" else x - d for x, c in zip(nums, s)); tot = 0; acc = 0
    for i, x in enumerate(p): tot += x * i - acc; acc += x
    return tot % MOD
def sd_b(nums, s, d):
    # simulate collisions on a half-step grid: meeting robots swap directions
    pos = [2 * x for x in nums]; dr = [1 if c == "R" else -1 for c in s]
    for _ in range(2 * d):
        pos = [p + dd for p, dd in zip(pos, dr)]
        seen = defaultdict(list)
        for i, p in enumerate(pos): seen[p].append(i)
        for grp in seen.values():
            if len(grp) == 2: dr[grp[0]], dr[grp[1]] = dr[grp[1]], dr[grp[0]]
    q = [p // 2 for p in pos]
    return sum(abs(q[i] - q[j]) for i in range(len(q)) for j in range(i + 1, len(q))) % MOD
check(sumDistance, sd_b, lambda: (lambda n: [R.sample(range(-8, 8), n), word(n, "LR"), ri(0, 6)])(ri(2, 5)), 300)
P(2731, "sumDistance", [["nums", "number[]"], ["s", "string"], ["d", "number"]], "number",
"""Robots stand on a line at distinct positions `nums[i]`. Robot `i` starts moving left if `s[i] = 'L'` and right if `s[i] = 'R'`, one unit per second. When two robots meet, both instantly reverse direction. Return the sum of the distances between every pair of robots after `d` seconds, modulo 10⁹ + 7.

Constraints: 2 ≤ nums.length ≤ 5000, -2 × 10⁹ ≤ nums[i] ≤ 2 × 10⁹, positions are distinct, 0 ≤ d ≤ 10⁹.""", sumDistance,
 [[[-2, 0, 2], "RLL", 3], [[1, 0], "RL", 2], [[5, 9], "LR", 0], [[0, 1, 2], "RRR", 1000000000]]
 + [(lambda n: [R.sample(range(-100, 100), n), word(n, "LR"), ri(0, 50)])(ri(2, 200)) for _ in range(3)]
 + [[R.sample(range(-2 * 10**9, 2 * 10**9), 2500), word(2500, "LR"), 10**9]])

def largestPerimeter(nums):
    a = sorted(nums); s = sum(a)
    for i in range(len(a) - 1, 1, -1):
        s -= a[i]
        if s > a[i]: return s + a[i]
    return -1
def lp_b(nums):
    best = -1; n = len(nums)
    for m in range(1, 1 << n):
        t = [nums[i] for i in range(n) if m >> i & 1]
        if len(t) >= 3 and sum(t) - max(t) > max(t): best = max(best, sum(t))
    return best
check(largestPerimeter, lp_b, lambda: [arr(ri(3, 8), 1, 20)])
P(2971, "largestPerimeter", [["nums", "number[]"]], "number",
"""A polygon needs at least 3 sides, and its longest side must be strictly shorter than the sum of the other sides. Using some of the lengths in `nums` as sides (each at most once), return the largest possible perimeter, or -1 if no polygon can be formed.

Constraints: 3 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁹.""", largestPerimeter,
 [[[5, 5, 5]], [[1, 12, 1, 2, 5, 50, 3]], [[5, 5, 50]], [[1, 2, 3]]] + [[arr(ri(3, 200), 1, 100)] for _ in range(3)] + [[arr(3000, 1, 10**9)]])

def minMoves1703(nums, k):
    p = [i - j for j, i in enumerate(i for i, x in enumerate(nums) if x)]   # shift so consecutive ones look equal
    pre = [0] + list(accumulate(p)); best = None
    for i in range(len(p) - k + 1):
        m = i + k // 2; med = p[m]
        cost = med * (m - i) - (pre[m] - pre[i]) + (pre[i + k] - pre[m + 1]) - med * (i + k - m - 1)
        best = cost if best is None else min(best, cost)
    return best
def mm_b(nums, k):
    pos = [i for i, x in enumerate(nums) if x]; n = len(nums); best = None
    for i in range(len(pos) - k + 1):
        g = pos[i:i + k]
        for st in range(0, n - k + 1):
            c = sum(abs(g[t] - (st + t)) for t in range(k)); best = c if best is None else min(best, c)
    return best
check(minMoves1703, mm_b, lambda: (lambda a: [a, ri(1, sum(a))])(arr(ri(1, 9), 0, 1) + [1]))
P(1703, "minMoves", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a binary array. One move swaps two adjacent elements. Return the fewest moves needed so that `nums` contains `k` consecutive 1s.

Constraints: 1 ≤ nums.length ≤ 2 × 10⁴, nums[i] is 0 or 1, 1 ≤ k ≤ number of 1s in nums.""", minMoves1703,
 [[[1, 0, 0, 1, 0, 1], 2], [[1, 0, 0, 0, 0, 0, 1, 1], 3], [[1, 1, 0, 1], 2], [[1], 1]]
 + [(lambda a: [a, ri(1, sum(a))])(arr(ri(1, 200), 0, 1) + [1]) for _ in range(3)] + [(lambda a: [a, 3000])(arr(15000, 0, 1))])

def minWastedSpace(packages, boxes):
    a = sorted(packages); pre = [0] + list(accumulate(a)); best = None
    for b in boxes:
        b = sorted(b)
        if b[-1] < a[-1]: continue
        cost = 0; i = 0
        for x in b:
            j = bisect.bisect_right(a, x, i)
            cost += x * (j - i) - (pre[j] - pre[i]); i = j
            if i == len(a): break
        best = cost if best is None else min(best, cost)
    return -1 if best is None else best % MOD
def mws_b(packages, boxes):
    best = None
    for b in boxes:
        c = 0; ok = True
        for p in packages:
            f = [x for x in b if x >= p]
            if not f: ok = False; break
            c += min(f) - p
        if ok: best = c if best is None else min(best, c)
    return -1 if best is None else best % MOD
check(minWastedSpace, mws_b, lambda: [arr(ri(1, 6), 1, 20), [arr(ri(1, 4), 1, 25) for _ in range(ri(1, 3))]])
P(1889, "minWastedSpace", [["packages", "number[]"], ["boxes", "number[][]"]], "number",
"""Each package `i` has size `packages[i]` and goes into its own box of size at least that. You must buy all boxes from a single supplier; `boxes[j]` lists the box sizes supplier `j` offers, each in unlimited supply. The wasted space of a package is its box size minus its size. Choose the supplier and boxes that minimise the total wasted space and return it modulo 10⁹ + 7, or -1 if no supplier can fit every package.

Constraints: 1 ≤ packages.length ≤ 3000, 1 ≤ packages[i] ≤ 10⁵, 1 ≤ boxes.length ≤ 100, 1 ≤ total box sizes ≤ 3000, 1 ≤ boxes[j][k] ≤ 10⁵.""", minWastedSpace,
 [[[2, 3, 5], [[4, 8], [2, 8]]], [[2, 3, 5], [[1, 4], [2, 3], [3, 4]]], [[3, 5, 8, 10, 11, 12], [[12], [11, 9], [10, 5, 14]]], [[1], [[1]]]]
 + [[arr(ri(1, 200), 1, 1000), [arr(ri(1, 10), 1, 1100) for _ in range(ri(1, 10))]] for _ in range(3)]
 + [[arr(3000, 1, 10**5), [arr(30, 1, 10**5) for _ in range(100)]]])

def maximumBeauty2234(flowers, newFlowers, target, full, partial):
    a = sorted(min(f, target) for f in flowers); n = len(a)
    if a[0] >= target: return n * full
    pre = [0] + list(accumulate(a)); best = 0; left = newFlowers
    # make the last c gardens complete (c from 0 up); the rest maximise their minimum
    cnt_full = sum(1 for x in a if x >= target)
    m = n - cnt_full   # incomplete gardens are a[0..m-1]
    for c in range(0, m + 1):
        if c > 0:
            left -= target - a[m - c]
            if left < 0: break
        k = m - c   # gardens a[0..k-1] stay incomplete
        if k == 0: best = max(best, n * full); continue
        lo, hi = a[0], target - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2; j = bisect.bisect_left(a, mid, 0, k)
            if mid * j - pre[j] <= left: lo = mid
            else: hi = mid - 1
        best = max(best, (cnt_full + c) * full + lo * partial)
    return best
def mb2234_b(flowers, newFlowers, target, full, partial):
    n = len(flowers); best = 0
    for add in product(range(newFlowers + 1), repeat=n):
        if sum(add) > newFlowers: continue
        g = [f + a for f, a in zip(flowers, add)]; comp = sum(1 for x in g if x >= target); inc = [x for x in g if x < target]
        best = max(best, comp * full + (min(inc) * partial if inc else 0))
    return best
check(maximumBeauty2234, mb2234_b, lambda: [arr(ri(1, 3), 0, 5), ri(0, 5), ri(1, 6), ri(0, 9), ri(0, 9)], 300)
P(2234, "maximumBeauty", [["flowers", "number[]"], ["newFlowers", "number"], ["target", "number"], ["full", "number"], ["partial", "number"]], "number",
"""Garden `i` already has `flowers[i]` flowers; you may plant at most `newFlowers` more, spread across gardens as you like. A garden with at least `target` flowers is complete. The total beauty is `(number of complete gardens) × full` plus `(minimum flowers among incomplete gardens) × partial`, where the second term is 0 if every garden is complete. Return the largest possible total beauty.

Constraints: 1 ≤ flowers.length ≤ 3000, 1 ≤ flowers[i], target ≤ 10⁵, 1 ≤ newFlowers ≤ 10¹⁰, 1 ≤ full, partial ≤ 10⁵.""", maximumBeauty2234,
 [[[1, 3, 1, 1], 7, 6, 12, 1], [[2, 4, 5, 3], 10, 5, 2, 6], [[20, 1, 15, 17, 10, 2, 4, 16, 15, 11], 2, 20, 10, 2], [[18, 16, 10, 10, 5], 10, 3, 15, 4]]
 + [[arr(ri(1, 100), 1, 100), ri(1, 3000), ri(1, 100), ri(1, 10**5), ri(1, 10**5)] for _ in range(3)]
 + [[arr(3000, 1, 10**5), 10**8, 10**5, ri(1, 10**5), ri(1, 10**5)], [arr(3000, 1, 10**5), 10**10, 10**5, 1, 10**5]])

def minimumRelativeLosses(prices, queries):
    a = sorted(prices); n = len(a); pre = [0] + list(accumulate(a)); out = []
    for k, m in queries:
        # take l cheapest and m - l most expensive; loss(cheap p) = p, loss(expensive p) = 2k - p
        def cost(l):
            r = m - l; return pre[l] + 2 * k * r - (pre[n] - pre[n - r])
        lo, hi = 0, m
        while lo < hi:   # cost is convex in l
            mid = (lo + hi) // 2
            if cost(mid) <= cost(mid + 1): hi = mid
            else: lo = mid + 1
        out.append(cost(lo))
    return out
def mrl_b(prices, queries):
    out = []
    for k, m in queries:
        loss = sorted(p if p <= k else 2 * k - p for p in prices); out.append(sum(loss[:m]))
    return out
check(minimumRelativeLosses, mrl_b, lambda: (lambda n: [arr(n, 1, 20), [[ri(1, 20), ri(1, n)] for _ in range(4)]])(ri(1, 8)))
P(2819, "minimumRelativeLosses", [["prices", "number[]"], ["queries", "number[][]"]], "number[]",
"""Chocolate `i` costs `prices[i]`. For a query `[k, m]`, Bob buys exactly `m` different chocolates. For each one, if its price is at most `k` Bob pays all of it; otherwise Bob pays `k` and Alice pays the rest. Bob's relative loss is what Bob pays minus what Alice pays. For each query, return the smallest relative loss Bob can achieve.

Constraints: 1 ≤ prices.length ≤ 1200, 1 ≤ prices[i] ≤ 10⁹, 1 ≤ queries.length ≤ 800, 1 ≤ k ≤ 10⁹, 1 ≤ m ≤ prices.length.""", minimumRelativeLosses,
 [[[1, 9, 22, 10, 19], [[18, 4], [5, 2]]], [[1, 5, 4, 3, 7, 11, 9], [[5, 4], [5, 7], [7, 3], [4, 5]]], [[5, 6, 7], [[10, 1], [5, 3], [3, 3]]]]
 + [(lambda n: [arr(n, 1, 1000), [[ri(1, 1000), ri(1, n)] for _ in range(20)]])(ri(1, 100)) for _ in range(3)]
 + [[arr(1200, 1, 10**9), [[ri(1, 10**9), ri(1, 1200)] for _ in range(800)]]])

def maximumCoins2838(heroes, monsters, coins):
    pr = sorted(zip(monsters, coins)); ms = [p for p, c in pr]; pre = [0] + list(accumulate(c for p, c in pr))
    return [pre[bisect.bisect_right(ms, h)] for h in heroes]
P(2838, "maximumCoins", [["heroes", "number[]"], ["monsters", "number[]"], ["coins", "number[]"]], "number[]",
"""Hero `i` has power `heroes[i]`; monster `j` has power `monsters[j]` and is worth `coins[j]`. A hero can defeat every monster whose power is at most the hero's, earning its coins. Each hero fights independently, so different heroes can defeat the same monster. Return, for each hero, the most coins they can earn.

Constraints: 1 ≤ heroes.length, monsters.length ≤ 800, monsters.length = coins.length, 1 ≤ powers ≤ 10⁹, 1 ≤ coins[j] ≤ 10⁹.""", maximumCoins2838,
 [[[1, 4, 2], [1, 1, 5, 2, 3], [2, 3, 4, 5, 6]], [[5], [2, 3, 1, 2], [10, 6, 5, 2]], [[4, 4], [5, 7, 8], [1, 1, 1]]]
 + [(lambda m: [arr(ri(1, 50), 1, 100), arr(m, 1, 100), arr(m, 1, 1000)])(ri(1, 50)) for _ in range(4)]
 + [[arr(800, 1, 10**9), arr(800, 1, 10**9), arr(800, 1, 10**9)]])

def maxFrequencyScore(nums, k):
    a = sorted(nums); pre = [0] + list(accumulate(a)); i = best = 0
    def cost(i, j):
        m = (i + j) // 2
        return a[m] * (m - i) - (pre[m] - pre[i]) + (pre[j + 1] - pre[m + 1]) - a[m] * (j - m)
    for j in range(len(a)):
        while cost(i, j) > k: i += 1
        best = max(best, j - i + 1)
    return best
def mfs_b(nums, k):
    best = 0
    for t in range(min(nums), max(nums) + 1):
        c = sorted(abs(x - t) for x in nums); used = cnt = 0
        for d in c:
            if used + d <= k: used += d; cnt += 1
        best = max(best, cnt)
    return best
check(maxFrequencyScore, mfs_b, lambda: [arr(ri(1, 8), 1, 15), ri(0, 15)])
P(2968, "maxFrequencyScore", [["nums", "number[]"], ["k", "number"]], "number",
"""One operation increases or decreases any element of `nums` by 1. With at most `k` operations in total, return the largest possible frequency of the most frequent value.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10¹⁴.""", maxFrequencyScore,
 [[[1, 2, 6, 4], 3], [[1, 4, 4, 2, 4], 0], [[5], 0], [[1, 1000000000], 999999999]]
 + [[arr(ri(1, 200), 1, 100), ri(0, 300)] for _ in range(3)] + [[arr(2400, 1, 10**9), 10**11], [arr(5000, 1, 100), 5000]])

# ======================= Level 13: prefix sums with a monotonic stack or deque =======================

def shortestSubarray(nums, k):
    pre = [0] + list(accumulate(nums)); dq = deque(); best = len(nums) + 1
    for j, p in enumerate(pre):
        while dq and p - pre[dq[0]] >= k: best = min(best, j - dq.popleft())
        while dq and pre[dq[-1]] >= p: dq.pop()
        dq.append(j)
    return -1 if best > len(nums) else best
def sh_b(nums, k): return min([j - i for i, j in subs(nums) if sum(nums[i:j]) >= k], default=-1)
check(shortestSubarray, sh_b, lambda: [arr(ri(1, 9), -5, 9), ri(1, 15)])
P(862, "shortestSubarray", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the length of the shortest non-empty contiguous subarray whose sum is at least `k`, or -1 if there is none. Elements may be negative.

Constraints: 1 ≤ nums.length ≤ 3500, -10⁵ ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 10⁹.""", shortestSubarray,
 [[[1], 1], [[1, 2], 4], [[2, -1, 2], 3], [[84, -37, 32, 40, 95], 167], [[-5, -5], 1]]
 + [[arr(ri(1, 200), -50, 100), ri(1, 500)] for _ in range(3)] + [[arr(3500, -10**5, 10**5), 10**6], [arr(3500, -100, 120), 3000]])

def maxSumMinProduct(nums):
    n = len(nums); pre = [0] + list(accumulate(nums)); L = [0] * n; Rr = [n] * n; st = []
    for i, x in enumerate(nums):
        while st and nums[st[-1]] >= x: Rr[st.pop()] = i
        L[i] = st[-1] + 1 if st else 0; st.append(i)
    return max(x * (pre[Rr[i]] - pre[L[i]]) for i, x in enumerate(nums)) % MOD
def msm_b(nums): return max(min(nums[i:j]) * sum(nums[i:j]) for i, j in subs(nums)) % MOD
check(maxSumMinProduct, msm_b, lambda: [arr(ri(1, 9), 1, 9)])
P(1856, "maxSumMinProduct", [["nums", "number[]"]], "number",
"""The min-product of an array is its minimum element times its sum. Return the largest min-product of any non-empty contiguous subarray of `nums`, modulo 10⁹ + 7 (maximise first, then take the remainder).

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁷.""", maxSumMinProduct,
 [[[1, 2, 3, 2]], [[2, 3, 3, 1, 2]], [[3, 1, 5, 6, 4, 2]], [[10000000]]] + [[arr(ri(1, 200), 1, 100)] for _ in range(3)] + [[arr(2500, 1, 10**7)], [arr(5000, 1, 100)]])

def totalStrength(strength):
    n = len(strength); pre = [0]
    for x in strength: pre.append(pre[-1] + x)
    pp = [0]
    for x in pre: pp.append(pp[-1] + x)
    L = [-1] * n; Rr = [n] * n; st = []
    for i, x in enumerate(strength):
        while st and strength[st[-1]] > x: Rr[st.pop()] = i
        L[i] = st[-1] if st else -1; st.append(i)
    tot = 0
    for i, x in enumerate(strength):
        l, r = L[i], Rr[i]
        # sum over a in (l, i], b in [i, r) of pre[b+1] - pre[a]
        pos = (pp[r + 1] - pp[i + 1]) * (i - l); neg = (pp[i + 1] - pp[l + 1]) * (r - i)
        tot += x * (pos - neg)
    return tot % MOD
def ts_b(strength): return sum(min(strength[i:j]) * sum(strength[i:j]) for i, j in subs(strength)) % MOD
check(totalStrength, ts_b, lambda: [arr(ri(1, 9), 1, 9)])
P(2281, "totalStrength", [["strength", "number[]"]], "number",
"""The strength of a group of consecutive wizards is the weakest wizard's strength times the sum of all their strengths. Return the sum of the strengths of every non-empty contiguous group in `strength`, modulo 10⁹ + 7.

Constraints: 1 ≤ strength.length ≤ 5000, 1 ≤ strength[i] ≤ 10⁹.""", totalStrength,
 [[[1, 3, 1, 2]], [[5, 4, 6]], [[7]], [[2, 2, 2]]] + [[arr(ri(1, 200), 1, 100)] for _ in range(3)] + [[arr(2200, 1, 10**9)], [arr(5000, 1, 100)]])

def maximumRobots(chargeTimes, runningCosts, budget):
    dq = deque(); i = s = best = 0
    for j, (c, r) in enumerate(zip(chargeTimes, runningCosts)):
        s += r
        while dq and chargeTimes[dq[-1]] <= c: dq.pop()
        dq.append(j)
        while dq and chargeTimes[dq[0]] + (j - i + 1) * s > budget:
            s -= runningCosts[i]
            if dq[0] == i: dq.popleft()
            i += 1
        best = max(best, j - i + 1)
    return best
def mrob_b(chargeTimes, runningCosts, budget):
    return max([j - i for i, j in subs(chargeTimes) if max(chargeTimes[i:j]) + (j - i) * sum(runningCosts[i:j]) <= budget], default=0)
check(maximumRobots, mrob_b, lambda: (lambda n: [arr(n, 1, 9), arr(n, 1, 9), ri(1, 80)])(ri(1, 9)))
P(2398, "maximumRobots", [["chargeTimes", "number[]"], ["runningCosts", "number[]"], ["budget", "number"]], "number",
"""Robot `i` has charge time `chargeTimes[i]` and running cost `runningCosts[i]`. Running a group of `k` robots costs `max(chargeTimes) + k × sum(runningCosts)` over the group. Return the largest `k` such that some `k` consecutive robots can run within `budget`, or 0 if none can.

Constraints: 1 ≤ n ≤ 5000, chargeTimes.length = runningCosts.length = n, 1 ≤ chargeTimes[i], runningCosts[i] ≤ 10⁵, 1 ≤ budget ≤ 10¹⁵.""", maximumRobots,
 [[[3, 6, 1, 3, 4], [2, 1, 3, 4, 5], 25], [[11, 12, 19], [10, 8, 7], 19], [[1], [1], 2], [[1], [1], 1]]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 100), ri(1, 10**5)])(ri(1, 200)) for _ in range(3)]
 + [[arr(2500, 1, 10**5), arr(2500, 1, 10**5), 10**12]])

dump(__file__)

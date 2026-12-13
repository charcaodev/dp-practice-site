from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"
def qs(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out
def subs(a): return [(i, j) for i in range(len(a)) for j in range(i + 1, len(a) + 1)]

# ======================= Level 7: prefix sums + hash map, counting =======================

def subarraySum(nums, k):
    seen = Counter({0: 1}); s = c = 0
    for x in nums:
        s += x; c += seen[s - k]; seen[s] += 1
    return c
def ss_b(nums, k): return sum(1 for i, j in subs(nums) if sum(nums[i:j]) == k)
check(subarraySum, ss_b, lambda: [arr(ri(1, 9), -3, 3), ri(-4, 4)])
P(560, "subarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the number of non-empty contiguous subarrays whose sum equals `k`. Elements may be negative.

Constraints: 1 ≤ nums.length ≤ 5000, -1000 ≤ nums[i] ≤ 1000, -10⁶ ≤ k ≤ 10⁶.""", subarraySum,
 [[[1, 1, 1], 2], [[1, 2, 3], 3], [[1, -1, 0], 0], [[0, 0, 0], 0], [[5], 4]]
 + [[arr(ri(1, 200), -5, 5), ri(-5, 5)] for _ in range(3)] + [[arr(5000, -3, 3), 2], [arr(4000, -1000, 1000), 777]])

def numSubarraysWithSum(nums, goal): return subarraySum(nums, goal)
P(930, "numSubarraysWithSum", [["nums", "number[]"], ["goal", "number"]], "number",
"""`nums` is a binary array. Return the number of non-empty contiguous subarrays whose sum equals `goal`.

Constraints: 1 ≤ nums.length ≤ 9000, nums[i] is 0 or 1, 0 ≤ goal ≤ nums.length.""", numSubarraysWithSum,
 [[[1, 0, 1, 0, 1], 2], [[0, 0, 0, 0, 0], 0], [[1], 2], [[1, 1], 1]]
 + [[arr(ri(1, 200), 0, 1), ri(0, 20)] for _ in range(3)] + [[arr(9000, 0, 1), 400], [[0] * 6000, 0]])

def numberOfSubarrays1248(nums, k): return subarraySum([x & 1 for x in nums], k)
P(1248, "numberOfSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""A subarray is nice if it contains exactly `k` odd numbers. Return the number of nice non-empty contiguous subarrays.

Constraints: 1 ≤ nums.length ≤ 8000, 1 ≤ nums[i] ≤ 100, 1 ≤ k ≤ nums.length.""", numberOfSubarrays1248,
 [[[1, 1, 2, 1, 1], 3], [[2, 4, 6], 1], [[2, 2, 2, 1, 2, 2, 1, 2, 2, 2], 2], [[1], 1]]
 + [[arr(ri(1, 200), 1, 10), ri(1, 10)] for _ in range(3)] + [[arr(8000, 1, 9), 50]])

def numSubmatrixSumTarget(matrix, target):
    r, c = len(matrix), len(matrix[0]); tot = 0
    for top in range(r):
        col = [0] * c
        for bot in range(top, r):
            for j in range(c): col[j] += matrix[bot][j]
            tot += subarraySum(col, target)
    return tot
def nsst_b(matrix, target):
    r, c = len(matrix), len(matrix[0])
    return sum(1 for a in range(r) for b in range(a, r) for x in range(c) for y in range(x, c)
               if sum(matrix[i][j] for i in range(a, b + 1) for j in range(x, y + 1)) == target)
check(numSubmatrixSumTarget, nsst_b, lambda: [grid(ri(1, 4), ri(1, 4), -2, 2), ri(-2, 2)])
P(1074, "numSubmatrixSumTarget", [["matrix", "number[][]"], ["target", "number"]], "number",
"""Return the number of non-empty rectangular sub-grids whose sum equals `target`. Two sub-grids are different if any of their four boundaries differ.

Constraints: 1 ≤ rows, cols ≤ 50, -1000 ≤ matrix[i][j] ≤ 1000, -10⁸ ≤ target ≤ 10⁸.""", numSubmatrixSumTarget,
 [[[[0, 1, 0], [1, 1, 1], [0, 1, 0]], 0], [[[1, -1], [-1, 1]], 0], [[[904]], 0], [[[1, 1], [1, 1]], 2]]
 + [[grid(ri(1, 10), ri(1, 10), -3, 3), ri(-3, 3)] for _ in range(3)] + [[grid(50, 50, -2, 2), 0]])

def splitArray548(nums):
    n = len(nums); pre = [0] + list(accumulate(nums)); S = lambda a, b: pre[b + 1] - pre[a]
    for j in range(3, n - 3):
        seen = set()
        for i in range(1, j - 1):
            if S(0, i - 1) == S(i + 1, j - 1): seen.add(S(0, i - 1))
        for k in range(j + 2, n - 1):
            if S(j + 1, k - 1) == S(k + 1, n - 1) and S(j + 1, k - 1) in seen: return True
    return False
def sa548_b(nums):
    n = len(nums)
    for i in range(1, n):
        for j in range(i + 2, n):
            for k in range(j + 2, n - 1):
                if len({sum(nums[:i]), sum(nums[i + 1:j]), sum(nums[j + 1:k]), sum(nums[k + 1:])}) == 1: return True
    return False
check(splitArray548, sa548_b, lambda: [arr(ri(1, 10), -1, 2)], 400)
P(548, "splitArray", [["nums", "number[]"]], "boolean",
"""Decide whether there are indices `i`, `j`, `k` with `0 < i`, `i + 1 < j`, `j + 1 < k < n - 1` such that the four subarrays `nums[0..i-1]`, `nums[i+1..j-1]`, `nums[j+1..k-1]` and `nums[k+1..n-1]` all have the same sum. The elements at `i`, `j` and `k` themselves are left out.

Constraints: 1 ≤ nums.length ≤ 1000, -10⁶ ≤ nums[i] ≤ 10⁶.""", splitArray548,
 [[[1, 2, 1, 2, 1, 2, 1]], [[1, 2, 1, 2, 1, 2, 1, 2]], [[1]], [[0, 0, 0, 0, 0, 0, 0]], [[1, 1, 1, 1, 1, 1, 1, 1]]]
 + [[arr(ri(7, 60), -1, 2)] for _ in range(3)] + [[arr(1000, 1, 3)], [[1] * 999 + [7]]])

def maxNonOverlapping(nums, target):
    seen = {0}; s = c = 0
    for x in nums:
        s += x
        if s - target in seen: c += 1; seen = {0}; s = 0
        else: seen.add(s)
    return c
def mno_b(nums, target):
    n = len(nums); best = [0] * (n + 1)
    for j in range(1, n + 1):
        best[j] = best[j - 1]
        for i in range(j):
            if sum(nums[i:j]) == target: best[j] = max(best[j], best[i] + 1)
    return best[n]
check(maxNonOverlapping, mno_b, lambda: [arr(ri(1, 9), -2, 3), ri(-2, 3)])
P(1546, "maxNonOverlapping", [["nums", "number[]"], ["target", "number"]], "number",
"""Return the largest number of non-empty, non-overlapping contiguous subarrays of `nums` such that each one sums to `target`.

Constraints: 1 ≤ nums.length ≤ 10⁴, -10⁴ ≤ nums[i] ≤ 10⁴, 0 ≤ target ≤ 10⁶.""", maxNonOverlapping,
 [[[1, 1, 1, 1, 1], 2], [[-1, 3, 5, 1, 4, 2, -9], 6], [[0, 0, 0], 0], [[5], 3]]
 + [[arr(ri(1, 200), -3, 4), ri(0, 5)] for _ in range(3)] + [[arr(10**4, -3, 4), 3]])

def maximumBeauty1788(flowers):
    first = {}; pre = [0]; best = None
    for i, x in enumerate(flowers):
        if x in first:
            v = 2 * x + pre[i] - pre[first[x] + 1]
            best = v if best is None else max(best, v)
        else: first[x] = i
        pre.append(pre[-1] + max(x, 0))
    return best
def mb_b(flowers):
    best = None; n = len(flowers)
    for i in range(n):
        for j in range(i + 1, n):
            if flowers[i] == flowers[j]:
                v = 2 * flowers[i] + sum(max(0, x) for x in flowers[i + 1:j]); best = v if best is None else max(best, v)
    return best
check(maximumBeauty1788, mb_b, lambda: [(lambda a: a + [R.choice(a)])(arr(ri(1, 8), -4, 4))])
P(1788, "maximumBeauty", [["flowers", "number[]"]], "number",
"""Flowers stand in a row with beauty values `flowers[i]` (possibly negative). You may remove any flowers, keeping the rest in order. The remaining garden is valid if it has at least two flowers and its first and last flowers have equal beauty. Return the largest possible total beauty of a valid garden. A valid garden always exists.

Constraints: 2 ≤ flowers.length ≤ 5000, -10⁴ ≤ flowers[i] ≤ 10⁴.""", maximumBeauty1788,
 [[[1, 2, 3, 1, 2]], [[100, 1, 1, -3, 1]], [[-1, -2, 0, -1]], [[-5, -5]]]
 + [[(lambda a: a + [R.choice(a)])(arr(ri(1, 200), -10, 10))] for _ in range(3)] + [[arr(5000, -10**4, 10**4)]])

def waysToPartition(nums, k):
    n = len(nums); pre = list(accumulate(nums)); tot = pre[-1]
    right = Counter(pre[:-1]); left = Counter()
    best = right[tot / 2] if tot % 2 == 0 else 0
    best = sum(1 for p in pre[:-1] if 2 * p == tot)
    for i, x in enumerate(nums):
        d = k - x; nt = tot + d
        if nt % 2 == 0:
            best = max(best, left[nt // 2] + right[(nt // 2) - d])
        # move pivot p = i + 1 (prefix pre[i]) from right to left
        if i < n - 1: right[pre[i]] -= 1; left[pre[i]] += 1
    return best
def wtp_b(nums, k):
    def cnt(a):
        t = sum(a); s = 0; c = 0
        for p in range(len(a) - 1):
            s += a[p]; c += 2 * s == t
        return c
    best = cnt(nums)
    for i in range(len(nums)):
        b = nums[:]; b[i] = k; best = max(best, cnt(b))
    return best
check(waysToPartition, wtp_b, lambda: [arr(ri(2, 8), -3, 3), ri(-3, 3)], 400)
P(2025, "waysToPartition", [["nums", "number[]"], ["k", "number"]], "number",
"""A pivot is an index `p` with `1 ≤ p < n` such that `nums[0] + ... + nums[p-1]` equals `nums[p] + ... + nums[n-1]`. You may change at most one element of `nums` to `k`. Return the largest possible number of pivots.

Constraints: 2 ≤ nums.length ≤ 5000, -10⁵ ≤ k, nums[i] ≤ 10⁵.""", waysToPartition,
 [[[2, -1, 2], 3], [[0, 0, 0], 1], [[22, 4, -25, -20, -15, 15, -16, 7, 19, -10, 0, -13, -14], -33], [[1, 1], 5]]
 + [[arr(ri(2, 200), -3, 3), ri(-3, 3)] for _ in range(3)] + [[arr(5000, -2, 2), 1], [arr(3000, -10**5, 10**5), 7]])

def numberOfSubstrings2083(s):
    return sum(c * (c + 1) // 2 for c in Counter(s).values())
P(2083, "numberOfSubstrings", [["s", "string"]], "number",
"""Return the number of substrings of `s` that begin and end with the same character. Every single character counts as such a substring.

Constraints: 1 ≤ s.length ≤ 2 × 10⁴, s is lowercase letters.""", numberOfSubstrings2083,
 [["abcba"], ["abacad"], ["a"], ["zzzz"]] + [[word(ri(1, 300), "abc")] for _ in range(3)] + [[word(20000, AZ)], ["a" * 12000]])

def countSubarrays2488(nums, k):
    p = nums.index(k); cnt = Counter(); s = 0; cnt[0] = 1
    for i in range(p - 1, -1, -1):
        s += 1 if nums[i] > k else -1; cnt[s] += 1
    res = 0; s = 0
    for j in range(p, len(nums)):
        if j > p: s += 1 if nums[j] > k else -1
        res += cnt[-s] + cnt[1 - s]
    return res
def cs_b(nums, k):
    c = 0
    for i, j in subs(nums):
        t = sorted(nums[i:j]); c += t[(len(t) - 1) // 2] == k
    return c
check(countSubarrays2488, cs_b, lambda: (lambda n: [R.sample(range(1, n + 1), n), ri(1, n)])(ri(1, 9)))
P(2488, "countSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a permutation of `1..n`. The median of a list is its middle element after sorting; for even length, take the left of the two middle elements. Return the number of non-empty contiguous subarrays whose median equals `k`.

Constraints: 1 ≤ nums.length ≤ 6000, nums is a permutation of 1..n, 1 ≤ k ≤ n.""", countSubarrays2488,
 [[[3, 2, 1, 4, 5], 4], [[2, 3, 1], 3], [[1], 1], [[1, 2], 1]]
 + [(lambda n: [R.sample(range(1, n + 1), n), ri(1, n)])(ri(1, 200)) for _ in range(3)] + [[R.sample(range(1, 6001), 6000), 3000]])

def fixedRatio(s, num1, num2):
    cnt = Counter({0: 1}); z = o = res = 0
    for ch in s:
        if ch == "0": z += 1
        else: o += 1
        key = z * num2 - o * num1; res += cnt[key]; cnt[key] += 1
    return res
def fr_b(s, num1, num2):
    return sum(1 for i, j in subs(s) if s[i:j].count("0") * num2 == s[i:j].count("1") * num1)
check(fixedRatio, fr_b, lambda: (lambda a, b: [word(ri(1, 10), "01"), a, b])(*R.choice([(1, 1), (1, 2), (2, 1), (3, 2)])))
P(2489, "fixedRatio", [["s", "string"], ["num1", "number"], ["num2", "number"]], "number",
"""`s` is a binary string and `num1`, `num2` are coprime. A non-empty substring has a fixed ratio if its count of `'0'` to its count of `'1'` is exactly `num1 : num2`. Return the number of such substrings.

Constraints: 1 ≤ s.length ≤ 2 × 10⁴, 1 ≤ num1, num2 ≤ s.length, gcd(num1, num2) = 1.""", fixedRatio,
 [["0110011", 1, 2], ["10101", 3, 1], ["01", 1, 1], ["0000", 1, 1]]
 + [[word(ri(1, 300), "01"), *R.choice([(1, 1), (1, 2), (2, 3)])] for _ in range(3)] + [[word(20000, "01"), 1, 1], [word(12000, "001"), 2, 1]])

def beautifulSubstrings(s, k):
    # v == c and v*v % k == 0  ->  v must be a multiple of some m; track (balance, length/2 mod m) via index parity
    m = 1
    while (m * m) % k: m += 1
    cnt = Counter(); cnt[(0, 0)] = 1; bal = res = 0
    for i, ch in enumerate(s, 1):
        bal += 1 if ch in "aeiou" else -1
        key = (bal, i % (2 * m)); res += cnt[key]; cnt[key] += 1
    return res
def bs_b(s, k):
    c = 0
    for i, j in subs(s):
        v = sum(ch in "aeiou" for ch in s[i:j]); cc = (j - i) - v; c += v == cc and (v * cc) % k == 0
    return c
check(beautifulSubstrings, bs_b, lambda: [word(ri(1, 12), "aeb"), ri(1, 10)], 400)
BS = """A substring is beautiful if it has as many vowels (`a`, `e`, `i`, `o`, `u`) as consonants, and the product of those two counts is divisible by `k`. Return the number of non-empty beautiful substrings of `s`."""
P(2947, "beautifulSubstrings", [["s", "string"], ["k", "number"]], "number", BS + """

Constraints: 1 ≤ s.length ≤ 1000, s is lowercase letters, 1 ≤ k ≤ 1000.""", beautifulSubstrings,
 [["baeyh", 2], ["abba", 1], ["bcdf", 1], ["ab", 2]] + [[word(ri(1, 200), "aeibcd"), ri(1, 20)] for _ in range(3)] + [[word(1000, "aebc"), 4]])

def maximumSubarraySum3026(nums, k):
    best = None; mn = {}; s = 0
    for x in nums:
        for y in (x - k, x + k):
            if y in mn:
                v = s + x - mn[y]; best = v if best is None else max(best, v)
        if x not in mn or s < mn[x]: mn[x] = s
        s += x
    return 0 if best is None else best
def ms_b(nums, k):
    b = [sum(nums[i:j]) for i, j in subs(nums) if j - i >= 2 and abs(nums[i] - nums[j - 1]) == k]
    return max(b) if b else 0
check(maximumSubarraySum3026, ms_b, lambda: [arr(ri(2, 8), -4, 4), ri(1, 3)])
P(3026, "maximumSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""A subarray `nums[i..j]` is good if `|nums[i] - nums[j]| = k`. Return the largest sum of a good subarray, or 0 if there is none.

Constraints: 2 ≤ nums.length ≤ 4000, -10⁹ ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", maximumSubarraySum3026,
 [[[1, 2, 3, 4, 5, 6], 1], [[-1, 3, 2, 4, 5], 3], [[-1, -2, -3, -4], 2], [[5, 5], 3]]
 + [[arr(ri(2, 200), -10, 10), ri(1, 5)] for _ in range(3)] + [[arr(1200, -10**9, 10**9), 10**9], [arr(4000, -50, 50), 17]])

def distinctPoints(s, k):
    mv = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}
    x = y = 0; px = [0]; py = [0]
    for ch in s:
        dx, dy = mv[ch]; x += dx; y += dy; px.append(x); py.append(y)
    return len({(px[-1] - (px[i + k] - px[i]), py[-1] - (py[i + k] - py[i])) for i in range(len(s) - k + 1)})
def dp_b(s, k):
    mv = {"U": (0, 1), "D": (0, -1), "L": (-1, 0), "R": (1, 0)}; out = set()
    for i in range(len(s) - k + 1):
        t = s[:i] + s[i + k:]
        out.add((sum(mv[c][0] for c in t), sum(mv[c][1] for c in t)))
    return len(out)
check(distinctPoints, dp_b, lambda: (lambda n: [word(n, "UDLR"), ri(1, n)])(ri(1, 9)))
P(3694, "distinctPoints", [["s", "string"], ["k", "number"]], "number",
"""`s` is a sequence of moves on a grid starting at `(0, 0)`: `'U'` adds 1 to y, `'D'` subtracts 1 from y, `'L'` subtracts 1 from x, `'R'` adds 1 to x. You must delete exactly one substring of length `k` and then perform the remaining moves. Return the number of distinct final positions you can reach.

Constraints: 1 ≤ s.length ≤ 2 × 10⁴, s contains only 'U', 'D', 'L', 'R', 1 ≤ k ≤ s.length.""", distinctPoints,
 [["LUL", 1], ["UDLR", 4], ["UU", 1], ["RLRL", 2]] + [(lambda n: [word(n, "UDLR"), ri(1, n)])(ri(1, 200)) for _ in range(3)]
 + [[word(20000, "UDLR"), 500], [word(10000, "UR"), 1]])

def countStableSubarrays3728(nums):
    n = len(nums); pre = [0] + list(accumulate(nums)); cnt = Counter(); res = 0
    # subarray [l..r], r - l >= 2: nums[l] == nums[r] == pre[r] - pre[l+1]
    for r in range(2, n):
        l = r - 2; cnt[(nums[l], nums[l] + pre[l + 1])] += 1
        res += cnt[(nums[r], pre[r])]
    return res
def css_b(nums):
    n = len(nums)
    return sum(1 for l in range(n) for r in range(l + 2, n) if nums[l] == nums[r] == sum(nums[l + 1:r]))
check(countStableSubarrays3728, css_b, lambda: [arr(ri(1, 10), -2, 3)], 400)
P(3728, "countStableSubarrays", [["capacity", "number[]"]], "number",
"""A subarray `capacity[l..r]` with `r - l + 1 ≥ 3` is stable if its two end elements are equal and each equals the sum of the elements strictly between them: `capacity[l] = capacity[r] = capacity[l+1] + ... + capacity[r-1]`. Return the number of stable subarrays.

Constraints: 3 ≤ capacity.length ≤ 6000, -10⁹ ≤ capacity[i] ≤ 10⁹.""", countStableSubarrays3728,
 [[[9, 3, 3, 3, 9]], [[1, 2, 3, 4, 5]], [[-4, 4, 0, 0, -8, -4]], [[0, 0, 0, 0]]]
 + [[arr(ri(3, 200), -2, 3)] for _ in range(3)] + [[arr(6000, -1, 2)], [arr(1000, -10**9, 10**9)]])

# ======================= Level 8: prefix remainders mod k =======================

def checkSubarraySum(nums, k):
    first = {0: -1}; s = 0
    for i, x in enumerate(nums):
        s = (s + x) % k
        if s in first:
            if i - first[s] >= 2: return True
        else: first[s] = i
    return False
def css2_b(nums, k): return any(j - i >= 2 and sum(nums[i:j]) % k == 0 for i, j in subs(nums))
check(checkSubarraySum, css2_b, lambda: [arr(ri(1, 8), 0, 9), ri(1, 15)])
P(523, "checkSubarraySum", [["nums", "number[]"], ["k", "number"]], "boolean",
"""Decide whether `nums` has a contiguous subarray of length at least 2 whose sum is a multiple of `k` (0 counts as a multiple).

Constraints: 1 ≤ nums.length ≤ 6000, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 2³¹ - 1.""", checkSubarraySum,
 [[[23, 2, 4, 6, 7], 6], [[23, 2, 6, 4, 7], 6], [[23, 2, 6, 4, 7], 13], [[0], 1], [[5, 0, 0, 0], 3], [[1, 2], 4]]
 + [[arr(ri(1, 30), 0, 10**9), ri(1, 2**31 - 1)] for _ in range(3)] + [[arr(1500, 1, 10**9), 2**31 - 1], [[1] * 6000, 6001]])

def subarraysDivByK(nums, k):
    cnt = Counter({0: 1}); s = res = 0
    for x in nums:
        s = (s + x) % k; res += cnt[s]; cnt[s] += 1
    return res
def sdk_b(nums, k): return sum(1 for i, j in subs(nums) if sum(nums[i:j]) % k == 0)
check(subarraysDivByK, sdk_b, lambda: [arr(ri(1, 9), -9, 9), ri(2, 7)])
P(974, "subarraysDivByK", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the number of non-empty contiguous subarrays whose sum is divisible by `k`. Elements may be negative.

Constraints: 1 ≤ nums.length ≤ 8000, -10⁴ ≤ nums[i] ≤ 10⁴, 2 ≤ k ≤ 10⁴.""", subarraysDivByK,
 [[[4, 5, 0, -2, -3, 1], 5], [[5], 9], [[-1, 2, 9], 2], [[0, 0], 3]]
 + [[arr(ri(1, 200), -100, 100), ri(2, 20)] for _ in range(3)] + [[arr(8000, -50, 50), 7]])

def minSubarray1590(nums, p):
    need = sum(nums) % p
    if need == 0: return 0
    last = {0: -1}; s = 0; best = len(nums)
    for i, x in enumerate(nums):
        s = (s + x) % p; t = (s - need) % p
        if t in last: best = min(best, i - last[t])
        last[s] = i
    return -1 if best == len(nums) else best
def ms1590_b(nums, p):
    t = sum(nums); b = [j - i for i, j in subs(nums) if j - i < len(nums) and (t - sum(nums[i:j])) % p == 0]
    if t % p == 0: return 0
    return min(b) if b else -1
check(minSubarray1590, ms1590_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 12)])
P(1590, "minSubarray", [["nums", "number[]"], ["p", "number"]], "number",
"""Remove the shortest contiguous subarray (possibly empty, but not the whole array) so that the sum of the remaining elements is divisible by `p`. Return its length, or -1 if it is impossible.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ p ≤ 10⁹.""", minSubarray1590,
 [[[3, 1, 4, 2], 6], [[6, 3, 5, 2], 9], [[1, 2, 3], 3], [[1, 2, 3], 7], [[1000000000, 1000000000, 1000000000], 3]]
 + [[arr(ri(1, 200), 1, 100), ri(1, 50)] for _ in range(3)] + [[arr(1500, 1, 10**9), 999983], [arr(6000, 1, 9), 6007]])

def countInterestingSubarrays(nums, modulo, k):
    cnt = Counter({0: 1}); s = res = 0
    for x in nums:
        s = (s + (x % modulo == k)) % modulo; res += cnt[(s - k) % modulo]; cnt[s] += 1
    return res
def cis_b(nums, modulo, k):
    return sum(1 for i, j in subs(nums) if sum(x % modulo == k for x in nums[i:j]) % modulo == k)
check(countInterestingSubarrays, cis_b, lambda: (lambda m: [arr(ri(1, 9), 0, 9), m, ri(0, m - 1)])(ri(1, 4)))
P(2845, "countInterestingSubarrays", [["nums", "number[]"], ["modulo", "number"], ["k", "number"]], "number",
"""For a subarray, let `cnt` be the number of its elements `x` with `x % modulo == k`. The subarray is interesting if `cnt % modulo == k`. Return the number of interesting non-empty contiguous subarrays.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ modulo ≤ 10⁹, 0 ≤ k < modulo.""", countInterestingSubarrays,
 [[[3, 2, 4], 2, 1], [[3, 1, 9, 6], 3, 0], [[5], 1, 0], [[2, 2, 2], 4, 2]]
 + [(lambda m: [arr(ri(1, 200), 1, 30), m, ri(0, m - 1)])(ri(1, 6)) for _ in range(3)] + [[arr(6000, 1, 9), 3, 1], [arr(1200, 1, 10**9), 10**9, 0]])

def maxSubarraySum3381(nums, k):
    mn = [None] * k; mn[0] = 0; s = 0; best = None
    for i, x in enumerate(nums, 1):
        s += x; r = i % k
        if mn[r] is not None:
            v = s - mn[r]; best = v if best is None else max(best, v)
        if mn[r] is None or s < mn[r]: mn[r] = s
    return best
def mss3381_b(nums, k): return max(sum(nums[i:j]) for i, j in subs(nums) if (j - i) % k == 0)
check(maxSubarraySum3381, mss3381_b, lambda: (lambda n: [arr(n, -9, 9), ri(1, n)])(ri(1, 9)))
P(3381, "maxSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the largest sum of a non-empty contiguous subarray whose length is divisible by `k`.

Constraints: 1 ≤ k ≤ nums.length ≤ 6000, -10⁹ ≤ nums[i] ≤ 10⁹.""", maxSubarraySum3381,
 [[[1, 2], 1], [[-1, -2, -3, -4, -5], 4], [[-5, 1, 2, -3, 4], 2], [[7], 1]]
 + [(lambda n: [arr(n, -20, 20), ri(1, n)])(ri(1, 200)) for _ in range(3)] + [[arr(1200, -10**9, 10**9), 3], [arr(6000, -9, 9), 1]])

P(2949, "beautifulSubstrings", [["s", "string"], ["k", "number"]], "number", BS + """ The string is long, so an O(n²) scan is too slow.

Constraints: 1 ≤ s.length ≤ 2 × 10⁴, s is lowercase letters, 1 ≤ k ≤ 1000.""", beautifulSubstrings,
 [["baeyh", 2], ["abba", 1], ["bcdf", 1], ["ab", 2]] + [[word(ri(1, 300), "aeibcd"), ri(1, 30)] for _ in range(3)]
 + [[word(20000, "aebc"), 4], [word(12000, "ab"), 997]])

# ======================= Level 9: prefix sums + hash map, longest or shortest =======================

def maxSubArrayLen(nums, k):
    first = {0: -1}; s = best = 0
    for i, x in enumerate(nums):
        s += x
        if s - k in first: best = max(best, i - first[s - k])
        first.setdefault(s, i)
    return best
def msal_b(nums, k): return max([j - i for i, j in subs(nums) if sum(nums[i:j]) == k], default=0)
check(maxSubArrayLen, msal_b, lambda: [arr(ri(1, 9), -3, 3), ri(-3, 3)])
P(325, "maxSubArrayLen", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the length of the longest contiguous subarray whose sum equals `k`, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 7000, -10⁴ ≤ nums[i] ≤ 10⁴, -10⁹ ≤ k ≤ 10⁹.""", maxSubArrayLen,
 [[[1, -1, 5, -2, 3], 3], [[-2, -1, 2, 1], 1], [[1, 2], 7], [[0, 0, 0], 0]]
 + [[arr(ri(1, 200), -5, 5), ri(-5, 5)] for _ in range(3)] + [[arr(7000, -3, 3), 5], [arr(1500, -10**4, 10**4), 10**4]])

def findMaxLength(nums): return maxSubArrayLen([1 if x else -1 for x in nums], 0)
P(525, "findMaxLength", [["nums", "number[]"]], "number",
"""`nums` is a binary array. Return the length of the longest contiguous subarray with as many 0s as 1s, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 1.5 × 10⁴, nums[i] is 0 or 1.""", findMaxLength,
 [[[0, 1]], [[0, 1, 0]], [[0, 1, 1, 1, 1, 1, 0, 0, 0]], [[1, 1, 1]]] + [[arr(ri(1, 200), 0, 1)] for _ in range(3)] + [[arr(15000, 0, 1)]])

def longestWPI(hours):
    first = {}; s = best = 0
    for i, h in enumerate(hours):
        s += 1 if h > 8 else -1
        if s > 0: best = i + 1
        else:
            if s - 1 in first: best = max(best, i - first[s - 1])
        first.setdefault(s, i)
    return best
def lw_b(hours): return max([j - i for i, j in subs(hours) if sum(1 if h > 8 else -1 for h in hours[i:j]) > 0], default=0)
check(longestWPI, lw_b, lambda: [arr(ri(1, 10), 6, 10)])
P(1124, "longestWPI", [["hours", "number[]"]], "number",
"""`hours[i]` is the number of hours worked on day `i`. A day is tiring if more than 8 hours were worked. An interval of consecutive days is well-performing if it has strictly more tiring days than non-tiring days. Return the length of the longest well-performing interval, or 0 if there is none.

Constraints: 1 ≤ hours.length ≤ 10⁴, 0 ≤ hours[i] ≤ 16.""", longestWPI,
 [[[9, 9, 6, 0, 6, 6, 9]], [[6, 6, 6]], [[9]], [[6, 9, 9]]] + [[arr(ri(1, 200), 0, 16)] for _ in range(3)] + [[arr(10**4, 0, 16)]])

def widestPairOfIndices(nums1, nums2):
    first = {0: -1}; s = best = 0
    for i, (a, b) in enumerate(zip(nums1, nums2)):
        s += a - b
        if s in first: best = max(best, i - first[s])
        else: first[s] = i
    return best
P(1983, "widestPairOfIndices", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` are binary arrays of equal length. Find the widest pair of indices `i ≤ j` with `nums1[i] + ... + nums1[j] = nums2[i] + ... + nums2[j]`, where the width is `j - i + 1`. Return that width, or 0 if no pair exists.

Constraints: 1 ≤ n ≤ 7000, nums1[i] and nums2[i] are 0 or 1.""", widestPairOfIndices,
 [[[1, 1, 0, 1], [0, 1, 1, 0]], [[0, 1], [1, 1]], [[0], [1]], [[1, 0], [1, 0]]]
 + [(lambda n: [arr(n, 0, 1), arr(n, 0, 1)])(ri(1, 200)) for _ in range(3)] + [[arr(7000, 0, 1), arr(7000, 0, 1)]])

def longestBalanced3714(s):
    n = len(s); best = 0; i = 0
    # one distinct letter: longest run
    while i < n:
        j = i
        while j < n and s[j] == s[i]: j += 1
        best = max(best, j - i); i = j
    # two letters x, y with the third absent: split by the third letter, balance x - y
    for x, y, z in (("a", "b", "c"), ("a", "c", "b"), ("b", "c", "a")):
        first = {0: -1}; bal = 0
        for i, ch in enumerate(s):
            if ch == z: first = {0: i}; bal = 0; continue
            bal += 1 if ch == x else -1
            if bal in first: best = max(best, i - first[bal])
            else: first[bal] = i
    first = {(0, 0): -1}; ca = cb = cc = 0
    for i, ch in enumerate(s):
        ca += ch == "a"; cb += ch == "b"; cc += ch == "c"
        key = (ca - cb, cb - cc)
        if key in first: best = max(best, i - first[key])
        else: first[key] = i
    return best
def lb_b(s):
    best = 0
    for i, j in subs(s):
        v = [c for c in Counter(s[i:j]).values()]
        if len(set(v)) == 1: best = max(best, j - i)
    return best
check(longestBalanced3714, lb_b, lambda: [word(ri(1, 12), "abc")], 500)
P(3714, "longestBalanced", [["s", "string"]], "number",
"""`s` contains only `'a'`, `'b'` and `'c'`. A substring is balanced if every distinct character in it occurs the same number of times. Return the length of the longest balanced substring.

Constraints: 1 ≤ s.length ≤ 1.5 × 10⁴, s contains only 'a', 'b', 'c'.""", longestBalanced3714,
 [["abbac"], ["aabcc"], ["aba"], ["c"], ["abcabcaab"]] + [[word(ri(1, 200), "abc")] for _ in range(3)]
 + [[word(15000, "abc")], [word(10000, "ab")], ["a" * 3000 + "bc" * 2000]])

# ======================= Level 10: XOR and parity-mask prefixes =======================

def xorQueries(a, queries):
    pre = [0]
    for x in a: pre.append(pre[-1] ^ x)
    return [pre[r + 1] ^ pre[l] for l, r in queries]
P(1310, "xorQueries", [["arr", "number[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[left, right]`, return `arr[left] XOR arr[left + 1] XOR ... XOR arr[right]`.

Constraints: 1 ≤ arr.length ≤ 1200, 1 ≤ arr[i] ≤ 10⁹, 1 ≤ queries.length ≤ 800.""", xorQueries,
 [[[1, 3, 4, 8], [[0, 1], [1, 2], [0, 3], [3, 3]]], [[4, 8, 2, 10], [[2, 3], [1, 3], [0, 0], [0, 3]]], [[7], [[0, 0]]]]
 + [(lambda n: [arr(n, 1, 10**9), qs(n, 30)])(ri(1, 100)) for _ in range(4)] + [[arr(1200, 1, 10**9), qs(1200, 800)]])

def countTriplets(a):
    cnt = Counter({0: 1}); tot = Counter({0: 0}); x = res = 0
    for k, v in enumerate(a):
        x ^= v
        # pairs (i, k+1) with pre[i] == pre[k+1]: contributes (k - i) for i in 0..k
        res += cnt[x] * k - tot[x]
        cnt[x] += 1; tot[x] += k + 1
    return res
def ct_b(a):
    n = len(a); c = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j, n):
                x = y = 0
                for t in range(i, j): x ^= a[t]
                for t in range(j, k + 1): y ^= a[t]
                c += x == y
    return c
check(countTriplets, ct_b, lambda: [arr(ri(1, 8), 1, 7)])
P(1442, "countTriplets", [["arr", "number[]"]], "number",
"""Count triples `(i, j, k)` with `0 ≤ i < j ≤ k < n` such that `arr[i] XOR ... XOR arr[j-1]` equals `arr[j] XOR ... XOR arr[k]`.

Constraints: 1 ≤ arr.length ≤ 5000, 1 ≤ arr[i] ≤ 10⁸.""", countTriplets,
 [[[2, 3, 1, 6, 7]], [[1, 1, 1, 1, 1]], [[2, 3]], [[1, 3, 5, 7, 9]], [[7, 11, 12, 9, 5, 2, 7, 17, 22]]]
 + [[arr(ri(1, 200), 1, 8)] for _ in range(3)] + [[arr(5000, 1, 16)]])

def getMaximumXor(nums, maximumBit):
    full = (1 << maximumBit) - 1; x = 0; out = []
    for v in nums: x ^= v
    for v in reversed(nums):
        out.append(x ^ full); x ^= v
    return out
P(1829, "getMaximumXor", [["nums", "number[]"], ["maximumBit", "number"]], "number[]",
"""`nums` is sorted and every element is below `2^maximumBit`. Repeat `n` times: choose `k` with `0 ≤ k < 2^maximumBit` that maximises `nums[0] XOR ... XOR nums[last] XOR k`, record `k`, then remove the last element of `nums`. Return the recorded values in order.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ maximumBit ≤ 20, 0 ≤ nums[i] < 2^maximumBit.""", getMaximumXor,
 [[[0, 1, 1, 3], 2], [[2, 3, 4, 7], 3], [[0, 1, 2, 2, 5, 7], 3], [[5], 3]]
 + [(lambda b: [sorted(arr(ri(1, 200), 0, 2**b - 1)), b])(ri(1, 20)) for _ in range(3)] + [[sorted(arr(2000, 0, 2**20 - 1)), 20]])

def canMakePaliQueries(s, queries):
    pre = [0]
    for ch in s: pre.append(pre[-1] ^ (1 << (ord(ch) - 97)))
    return [bin(pre[r + 1] ^ pre[l]).count("1") // 2 <= k for l, r, k in queries]
def cmpq_b(s, queries):
    return [sum(v % 2 for v in Counter(s[l:r + 1]).values()) // 2 <= k for l, r, k in queries]
check(canMakePaliQueries, cmpq_b, lambda: (lambda n: [word(n, "abcd"), [q + [ri(0, 3)] for q in qs(n, 5)]])(ri(1, 10)))
P(1177, "canMakePaliQueries", [["s", "string"], ["queries", "number[][]"]], "boolean[]",
"""For each query `[left, right, k]`, you may rearrange the substring `s[left..right]` in any order and then replace up to `k` of its characters with any lowercase letters. Answer whether the result can be a palindrome. Queries do not change `s`.

Constraints: 1 ≤ s.length ≤ 10⁴, s is lowercase letters, 1 ≤ queries.length ≤ 1200, 0 ≤ k ≤ 30.""", canMakePaliQueries,
 [["abcda", [[3, 3, 0], [1, 2, 0], [0, 3, 1], [0, 3, 2], [0, 4, 1]]], ["lyb", [[0, 1, 0], [2, 2, 1]]], ["aa", [[0, 1, 0]]]]
 + [(lambda n: [word(n, "abcdef"), [q + [ri(0, 3)] for q in qs(n, 30)]])(ri(1, 200)) for _ in range(4)]
 + [[word(10**4, AZ), [q + [ri(0, 13)] for q in qs(10**4, 1200)]]])

def findTheLongestSubstring(s):
    first = {0: -1}; m = best = 0
    for i, ch in enumerate(s):
        j = "aeiou".find(ch)
        if j >= 0: m ^= 1 << j
        if m in first: best = max(best, i - first[m])
        else: first[m] = i
    return best
def ftls_b(s): return max([j - i for i, j in subs(s) if all(s[i:j].count(v) % 2 == 0 for v in "aeiou")], default=0)
check(findTheLongestSubstring, ftls_b, lambda: [word(ri(1, 10), "aeb")])
P(1371, "findTheLongestSubstring", [["s", "string"]], "number",
"""Return the length of the longest substring in which each vowel (`a`, `e`, `i`, `o`, `u`) appears an even number of times (zero counts as even).

Constraints: 1 ≤ s.length ≤ 3 × 10⁴, s is lowercase letters.""", findTheLongestSubstring,
 [["eleetminicoworoep"], ["leetcodeisgreat"], ["bcbcbc"], ["a"]] + [[word(ri(1, 300), "aeioubc")] for _ in range(3)] + [[word(30000, AZ)]])

def wonderfulSubstrings(w):
    cnt = Counter({0: 1}); m = res = 0
    for ch in w:
        m ^= 1 << (ord(ch) - 97); res += cnt[m]
        for b in range(10): res += cnt[m ^ (1 << b)]
        cnt[m] += 1
    return res
def ws_b(w): return sum(1 for i, j in subs(w) if sum(v % 2 for v in Counter(w[i:j]).values()) <= 1)
check(wonderfulSubstrings, ws_b, lambda: [word(ri(1, 10), "abc")])
P(1915, "wonderfulSubstrings", [["word", "string"]], "number",
"""`word` uses only the letters `a` to `j`. A substring is wonderful if at most one letter appears in it an odd number of times. Return the number of non-empty wonderful substrings, counting equal substrings at different positions separately.

Constraints: 1 ≤ word.length ≤ 2.5 × 10⁴, word uses only 'a' to 'j'.""", wonderfulSubstrings,
 [["aba"], ["aabb"], ["he"], ["j"]] + [[word(ri(1, 300), "abcdefghij")] for _ in range(3)] + [[word(25000, "abcdefghij")], ["a" * 10000]])

def beautifulSubarrays(nums):
    cnt = Counter({0: 1}); x = res = 0
    for v in nums:
        x ^= v; res += cnt[x]; cnt[x] += 1
    return res
def bsa_b(nums): return sum(1 for i, j in subs(nums) if reduce(lambda a, b: a ^ b, nums[i:j]) == 0)
check(beautifulSubarrays, bsa_b, lambda: [arr(ri(1, 9), 0, 7)])
P(2588, "beautifulSubarrays", [["nums", "number[]"]], "number",
"""One operation on an array picks two different indices whose elements both have bit `b` set (for some `b`) and subtracts `2^b` from each. A contiguous subarray is beautiful if some sequence of operations, applied to it alone, makes all its elements 0. Return the number of non-empty beautiful subarrays.

Constraints: 1 ≤ nums.length ≤ 6000, 0 ≤ nums[i] ≤ 10⁶.""", beautifulSubarrays,
 [[[4, 3, 1, 2, 4]], [[1, 10, 4]], [[0]], [[5, 5, 5, 5]]] + [[arr(ri(1, 200), 0, 7)] for _ in range(3)] + [[arr(6000, 0, 63)], [arr(1500, 0, 10**6)]])

def maxBalancedSubarray(nums):
    first = {(0, 0): -1}; x = b = best = 0
    for i, v in enumerate(nums):
        x ^= v; b += 1 if v % 2 == 0 else -1
        if (x, b) in first: best = max(best, i - first[(x, b)])
        else: first[(x, b)] = i
    return best
def mbs_b(nums):
    best = 0
    for i, j in subs(nums):
        t = nums[i:j]
        if reduce(lambda a, c: a ^ c, t) == 0 and sum(v % 2 == 0 for v in t) * 2 == len(t): best = max(best, j - i)
    return best
check(maxBalancedSubarray, mbs_b, lambda: [arr(ri(1, 10), 0, 7)], 400)
P(3755, "maxBalancedSubarray", [["nums", "number[]"]], "number",
"""A contiguous subarray is balanced if the XOR of its elements is 0 and it holds as many even elements as odd elements. Return the length of the longest balanced subarray, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 6000, 0 ≤ nums[i] ≤ 10⁹.""", maxBalancedSubarray,
 [[[3, 1, 3, 2, 0]], [[3, 2, 8, 5, 4, 14, 9, 15]], [[0]], [[1, 1]], [[2, 3, 3, 2]]]
 + [[arr(ri(1, 200), 0, 7)] for _ in range(3)] + [[arr(6000, 0, 15)], [arr(1000, 0, 10**9)]])

dump(__file__)

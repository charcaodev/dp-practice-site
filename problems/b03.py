from pk import *

NEG = float("-inf")

def subs(a):
    """all non-empty subarrays (as lists)"""
    return [a[i:j] for i in range(len(a)) for j in range(i + 1, len(a) + 1)]

def kad0(a):
    best = cur = 0
    for x in a: cur = max(0, cur + x); best = max(best, cur)
    return best

def kad(a):
    best = cur = a[0]
    for x in a[1:]: cur = max(x, cur + x); best = max(best, cur)
    return best

# ---------------- 1186 ----------------
def del1(arr):
    keep, dele, best = arr[0], NEG, arr[0]
    for x in arr[1:]:
        dele = max(dele + x, keep)
        keep = max(keep + x, x)
        best = max(best, keep, dele)
    return best
def del1_b(arr):
    best = NEG
    for s in subs(arr):
        best = max(best, sum(s))
        if len(s) > 1: best = max(best, max(sum(s) - y for y in s))
    return best
check(del1, del1_b, lambda: [arr(ri(1, 9), -6, 6)])
P(1186, "maximumSum", [["arr", "number[]"]], "number",
"""Pick a non-empty run of consecutive elements of `arr`. You may then delete at most one element from the run, as long as the run still has at least one element afterwards. Return the largest possible sum of what remains.

Constraints: 1 ≤ arr.length ≤ 4000, −10⁴ ≤ arr[i] ≤ 10⁴.""", del1,
 [[[2, -4, 1, 3]], [[4, -1, -6, 5]], [[-3, -2, -6]], [[7]], [[-5]], [[5, -100, 5]], [[-3, 2]]]
 + [[arr(ri(1, 200), -20, 20)] for _ in range(5)] + [[arr(4000, -10000, 10000)]])

# ---------------- 1191 ----------------
def kconcat(arr, k):
    if k == 1: return kad0(arr) % MOD
    return (kad0(arr + arr) + (k - 2) * max(sum(arr), 0)) % MOD
def kconcat_b(arr, k):
    return kad0(arr * k) % MOD
check(kconcat, kconcat_b, lambda: [arr(ri(1, 6), -5, 5), ri(1, 4)])
P(1191, "kConcatenationMaxSum", [["arr", "number[]"], ["k", "number"]], "number",
"""Build a new array by writing `arr` out `k` times in a row. Return the largest sum of a run of consecutive elements of this new array. The run may be empty, with sum 0. Return the answer modulo 10⁹ + 7.

Constraints: 1 ≤ arr.length ≤ 3000, 1 ≤ k ≤ 10⁵, −10⁴ ≤ arr[i] ≤ 10⁴.""", kconcat,
 [[[2, -1, 3], 4], [[2, -5, 1], 3], [[-3, -1], 6], [[3, -5, 4], 1], [[-4, 5, -4], 100000], [[10000] * 50, 100000]]
 + [[arr(ri(1, 150), -50, 50), ri(1, 100000)] for _ in range(5)] + [[arr(3000, -10000, 10000), 99999]])

# ---------------- 1425 ----------------
def csub(nums, k):
    dq = deque(); best = NEG; dp = [0] * len(nums)
    for i, x in enumerate(nums):
        while dq and dq[0] < i - k: dq.popleft()
        dp[i] = x + max(0, dp[dq[0]] if dq else 0)
        best = max(best, dp[i])
        while dq and dp[dq[-1]] <= dp[i]: dq.pop()
        dq.append(i)
    return best
def csub_b(nums, k):
    n = len(nums); best = NEG
    for m in range(1, 1 << n):
        idx = [i for i in range(n) if m >> i & 1]
        if all(b - a <= k for a, b in zip(idx, idx[1:])): best = max(best, sum(nums[i] for i in idx))
    return best
def g1425():
    n = ri(1, 10); return [arr(n, -9, 9), ri(1, n)]
check(csub, csub_b, g1425)
P(1425, "constrainedSubsetSum", [["nums", "number[]"], ["k", "number"]], "number",
"""Choose a non-empty subsequence of `nums` (keep the chosen elements in their original order). For every two chosen elements that are next to each other in the subsequence, their indices `i < j` must satisfy `j − i ≤ k`. Return the largest possible sum of the chosen elements.

Constraints: 1 ≤ k ≤ nums.length ≤ 4000, −10⁴ ≤ nums[i] ≤ 10⁴.""", csub,
 [[[4, -3, -8, 6, 2], 2], [[-4, -2, -9], 2], [[4, -3, -8, 6, 2], 3], [[-7], 1], [[5, -1, -1, -1, 5], 3], [[5, -1, -1, -1, 5], 4]]
 + [[a, ri(1, len(a))] for a in (arr(ri(1, 200), -30, 30) for _ in range(5))] + [[arr(4000, -10000, 10000), 25]])

# ---------------- 1477 ----------------
def twosub(arr, target):
    INF = float("inf"); best = [INF] * len(arr); pre = {0: -1}; s = 0; ans = INF; cur = INF
    for i, x in enumerate(arr):
        s += x
        if s - target in pre:
            j = pre[s - target]; L = i - j
            if j >= 0 and best[j] < INF: ans = min(ans, L + best[j])
            cur = min(cur, L)
        best[i] = cur; pre[s] = i
    return -1 if ans == INF else ans
def twosub_b(arr, target):
    n = len(arr)
    segs = [(i, j) for i in range(n) for j in range(i, n) if sum(arr[i:j + 1]) == target]
    c = [(b - a + 1) + (d - c_ + 1) for a, b in segs for c_, d in segs if b < c_]
    return min(c) if c else -1
check(twosub, twosub_b, lambda: [arr(ri(1, 10), 1, 4), ri(1, 8)])
P(1477, "minSumOfLengths", [["arr", "number[]"], ["target", "number"]], "number",
"""Find two runs of consecutive elements of `arr` that do not share any index and that each sum to exactly `target`. Among all such pairs, return the smallest possible total of their two lengths, or −1 if no such pair exists.

Constraints: 1 ≤ arr.length ≤ 5000, 1 ≤ arr[i] ≤ 1000, 1 ≤ target ≤ 10⁸.""", twosub,
 [[[1, 3, 2, 4, 2, 2], 4], [[5, 2, 5], 5], [[1, 2, 6, 1, 2], 3], [[5], 5], [[1, 1, 1, 1], 2], [[1, 1, 1], 2], [[1000], 100000000]]
 + [[arr(ri(5, 300), 1, 5), ri(3, 15)] for _ in range(5)] + [[arr(5000, 1, 9), 40]])

# ---------------- 1493 ----------------
def ones(nums):
    best = prev = cur = 0
    for x in nums:
        if x: cur += 1
        else: prev, cur = cur, 0
        best = max(best, prev + cur)
    return best - 1 if best == len(nums) else best
def ones_b(nums):
    best = 0
    for i in range(len(nums)):
        b = nums[:i] + nums[i + 1:]; run = 0
        for x in b: run = run + 1 if x else 0; best = max(best, run)
    return best
check(ones, ones_b, lambda: [arr(ri(1, 10), 0, 1)])
P(1493, "longestSubarray", [["nums", "number[]"]], "number",
"""`nums` contains only 0s and 1s. You must delete exactly one element. Return the length of the longest run of consecutive 1s in the resulting array (0 if there is none).

Constraints: 1 ≤ nums.length ≤ 10⁴, nums[i] is 0 or 1.""", ones,
 [[[1, 0, 1, 1, 0, 1]], [[1, 1, 1, 1]], [[0, 1, 0, 0]], [[0]], [[1]], [[0, 0, 0]], [[1, 0, 0, 1]]]
 + [[arr(ri(1, 300), 0, 1)] for _ in range(4)] + [[[1 if R.random() < .9 else 0 for _ in range(10000)]]])

# ---------------- 1567 ----------------
def poslen(nums):
    p = q = best = 0  # longest positive / negative product ending here
    for x in nums:
        if x > 0: p, q = p + 1, q + 1 if q else 0
        elif x < 0: p, q = q + 1 if q else 0, p + 1
        else: p = q = 0
        best = max(best, p)
    return best
def poslen_b(nums):
    best = 0
    for i in range(len(nums)):
        s = 1
        for j in range(i, len(nums)):
            s *= (nums[j] > 0) - (nums[j] < 0)
            if s > 0: best = max(best, j - i + 1)
    return best
check(poslen, poslen_b, lambda: [arr(ri(1, 10), -3, 3)])
P(1567, "getMaxLen", [["nums", "number[]"]], "number",
"""Return the length of the longest run of consecutive elements of `nums` whose product is strictly positive (0 if there is none).

Constraints: 1 ≤ nums.length ≤ 5000, −10⁹ ≤ nums[i] ≤ 10⁹.""", poslen,
 [[[2, -1, 3, -4]], [[-2, 5, 0, 3, -1, 4]], [[-6]], [[-5]], [[0]], [[3]], [[-1, 2]], [[1000000000, -1000000000, -7]]]
 + [[arr(ri(1, 300), -3, 3)] for _ in range(4)] + [[[R.choice([-7, -1, 2, 5, 9, 0] if R.random() < .02 else [-7, -1, 2, 5, 9]) for _ in range(5000)]]])

# ---------------- 1746 ----------------
def sq1(nums):
    a = b = best = NEG
    for x in nums:
        b = max(b + x, a + x * x, x * x)
        a = max(a + x, x)
        best = max(best, b)
    return best
def sq1_b(nums):
    return max(kad(nums[:i] + [nums[i] ** 2] + nums[i + 1:]) for i in range(len(nums)))
check(sq1, sq1_b, lambda: [arr(ri(1, 9), -6, 6)])
P(1746, "maxSumAfterOperation", [["nums", "number[]"]], "number",
"""You must apply exactly one operation to `nums`: pick one index `i` and replace `nums[i]` with `nums[i] * nums[i]`. After the operation, return the largest sum of any non-empty run of consecutive elements. Choose the index to make this as large as possible.

Constraints: 1 ≤ nums.length ≤ 4000, −10⁴ ≤ nums[i] ≤ 10⁴.""", sq1,
 [[[1, -3, 2, -1]], [[3, -1, 2, -4]], [[-5]], [[0]], [[-1, -1, -1]], [[3, -10000, 3]]]
 + [[arr(ri(1, 200), -20, 20)] for _ in range(5)] + [[arr(4000, -10000, 10000)]])

# ---------------- 1749 ----------------
def absum(nums):
    s = hi = lo = 0
    for x in nums: s += x; hi = max(hi, s); lo = min(lo, s)
    return hi - lo
def absum_b(nums):
    return max([0] + [abs(sum(s)) for s in subs(nums)])
check(absum, absum_b, lambda: [arr(ri(1, 9), -6, 6)])
P(1749, "maxAbsoluteSum", [["nums", "number[]"]], "number",
"""Return the largest absolute value of the sum of a run of consecutive elements of `nums`. The run may be empty, with sum 0.

Constraints: 1 ≤ nums.length ≤ 5000, −10⁴ ≤ nums[i] ≤ 10⁴.""", absum,
 [[[3, -1, 4, -9, 2]], [[-2, -3, 1, -4]], [[0]], [[-7]], [[5, 5, 5]], [[-1, -1, 1, -1]]]
 + [[arr(ri(1, 200), -20, 20)] for _ in range(5)] + [[arr(5000, -9999, 9999)]])

# ---------------- 2036 ----------------
def alt(nums):
    e, o, best = nums[0], NEG, nums[0]
    for x in nums[1:]:
        e, o = max(o + x, x), e - x
        best = max(best, e, o)
    return best
def alt_b(nums):
    return max(sum(v if t % 2 == 0 else -v for t, v in enumerate(s)) for s in subs(nums))
check(alt, alt_b, lambda: [arr(ri(1, 9), -6, 6)])
P(2036, "maximumAlternatingSubarraySum", [["nums", "number[]"]], "number",
"""For a non-empty run `nums[i..j]` of consecutive elements, its alternating sum is `nums[i] − nums[i+1] + nums[i+2] − …`, with signs alternating and starting with plus at index `i`. Return the largest alternating sum of any non-empty run.

Constraints: 1 ≤ nums.length ≤ 4000, −10⁵ ≤ nums[i] ≤ 10⁵.""", alt,
 [[[4, -2, 1, 3]], [[1, 1, 1, 1]], [[-2, 5]], [[-4]], [[-3, -8, -1]], [[5, 100, 5]]]
 + [[arr(ri(1, 200), -50, 50)] for _ in range(5)] + [[arr(4000, -100000, 100000)]])

# ---------------- 2110 ----------------
def smooth(prices):
    tot = run = 0
    for i, x in enumerate(prices):
        run = run + 1 if i and prices[i - 1] - x == 1 else 1
        tot += run
    return tot
def smooth_b(prices):
    return sum(all(s[t] - s[t + 1] == 1 for t in range(len(s) - 1)) for s in subs(prices))
check(smooth, smooth_b, lambda: [arr(ri(1, 10), 1, 4)])
P(2110, "getDescentPeriods", [["prices", "number[]"]], "number",
"""`prices[i]` is a stock's price on day `i`. A smooth descent period is a run of one or more consecutive days in which every day's price is exactly 1 lower than the previous day's (the first day of the run has no condition, so every single day counts). Return the number of smooth descent periods.

Constraints: 1 ≤ prices.length ≤ 6000, 1 ≤ prices[i] ≤ 10⁵.""", smooth,
 [[[5, 4, 3, 7, 6]], [[3, 1, 4, 4]], [[1]], [[5, 4, 3, 2, 1]], [[1, 2, 3]], [[2, 1, 2, 1]]]
 + [[arr(ri(1, 300), 1, 4)] for _ in range(5)] + [[list(range(6000, 0, -1))]])

# ---------------- 2272 ----------------
def variance(s):
    pos = defaultdict(list)
    for i, c in enumerate(s): pos[c].append(i)
    best = 0
    for a in pos:
        for b in pos:
            if a == b: continue
            f, g = NEG, 0
            for _, c in sorted([(i, 1) for i in pos[a]] + [(i, -1) for i in pos[b]]):
                if c == 1: f += 1; g = max(g, 0) + 1
                else: g = max(g, 0) - 1; f = g
                if f > best: best = f
    return best
def variance_b(s):
    best = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            c = Counter(s[i:j]).values(); best = max(best, max(c) - min(c))
    return best
check(variance, variance_b, lambda: [word(ri(1, 12), R.choice(["ab", "abc", "abcd"]))])
P(2272, "largestVariance", [["s", "string"]], "number",
"""The variance of a string is the largest value of `count(x) − count(y)` over any two letters `x` and `y` that both appear in it (they may be the same letter, so the variance is never negative). Return the largest variance over all non-empty substrings of `s`.

Constraints: 1 ≤ s.length ≤ 4000, `s` consists of lowercase English letters.""", variance,
 [["abbab"], ["xyz"], ["cccc"], ["aaaa"], ["ab"], ["baaaab"], ["bbbbbbbbba"]]
 + [[word(ri(1, 200), R.choice(["ab", "abc", "abcde"]))] for _ in range(5)]
 + [[word(4000, "abcdefghijklmnopqrstuvwxyz")], [word(4000, "aaaaaaaaaabcdefghijklmnopqrstuvwxyz")]])

# ---------------- 2321 ----------------
def splice(nums1, nums2):
    d = [b - a for a, b in zip(nums1, nums2)]
    return max(sum(nums1) + kad0(d), sum(nums2) + kad0([-x for x in d]))
def splice_b(nums1, nums2):
    n = len(nums1); best = max(sum(nums1), sum(nums2))
    for l in range(n):
        for r in range(l, n):
            a = nums1[:l] + nums2[l:r + 1] + nums1[r + 1:]
            b = nums2[:l] + nums1[l:r + 1] + nums2[r + 1:]
            best = max(best, sum(a), sum(b))
    return best
def g2321():
    n = ri(1, 8); return [arr(n, 1, 9), arr(n, 1, 9)]
check(splice, splice_b, g2321)
def c2321(n, hi):
    return [arr(n, 1, hi), arr(n, 1, hi)]
P(2321, "maximumsSplicedArray", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` have the same length `n`. You may do the following at most once: choose `0 ≤ left ≤ right < n` and swap the runs `nums1[left..right]` and `nums2[left..right]` (element by element). The score is the larger of `sum(nums1)` and `sum(nums2)` afterwards. Return the largest possible score.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums1[i], nums2[i] ≤ 10⁴.""", splice,
 [[[3, 8, 1, 4], [5, 2, 6, 3]], [[9, 9], [1, 1]], [[4, 1, 4], [1, 9, 1]], [[5], [9]], [[3, 3], [3, 3]]]
 + [c2321(ri(1, 150), 50) for _ in range(5)] + [c2321(2000, 10000)])

# ---------------- 2393 ----------------
def incsub(nums):
    tot = run = 0
    for i, x in enumerate(nums):
        run = run + 1 if i and nums[i - 1] < x else 1
        tot += run
    return tot
def incsub_b(nums):
    return sum(all(s[t] < s[t + 1] for t in range(len(s) - 1)) for s in subs(nums))
check(incsub, incsub_b, lambda: [arr(ri(1, 10), 1, 5)])
P(2393, "countSubarrays", [["nums", "number[]"]], "number",
"""Return how many non-empty runs of consecutive elements of `nums` are strictly increasing.

Constraints: 1 ≤ nums.length ≤ 4500, 1 ≤ nums[i] ≤ 10⁶.""", incsub,
 [[[2, 4, 3, 5, 6]], [[1, 2, 3]], [[6, 6]], [[5, 5, 5]], [[3, 2, 1]]]
 + [[arr(ri(1, 300), 1, 10)] for _ in range(5)] + [[sorted(R.sample(range(1, 1000001), 4500))]])

# ---------------- 2495 ----------------
def evenprod(nums):
    tot = last = 0  # last = 1 + index of latest even element
    for i, x in enumerate(nums):
        if x % 2 == 0: last = i + 1
        tot += last
    return tot
def evenprod_b(nums):
    return sum(any(v % 2 == 0 for v in s) for s in subs(nums))
check(evenprod, evenprod_b, lambda: [arr(ri(1, 10), 1, 6)])
P(2495, "evenProduct", [["nums", "number[]"]], "number",
"""Return how many non-empty runs of consecutive elements of `nums` have an even product.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 10⁵.""", evenprod,
 [[[3, 4, 5]], [[1, 9, 7]], [[6, 1]], [[2, 4, 6]], [[1, 2, 1]]]
 + [[arr(ri(1, 300), 1, 20)] for _ in range(5)] + [[arr(6000, 1, 99)]])

# ---------------- 2606 ----------------
def maxcost(s, chars, vals):
    v = {c: ord(c) - 96 for c in "abcdefghijklmnopqrstuvwxyz"}
    for c, x in zip(chars, vals): v[c] = x
    return kad0([v[c] for c in s])
def maxcost_b(s, chars, vals):
    v = {c: ord(c) - 96 for c in "abcdefghijklmnopqrstuvwxyz"}
    for c, x in zip(chars, vals): v[c] = x
    return max([0] + [sum(v[c] for c in s[i:j]) for i in range(len(s)) for j in range(i + 1, len(s) + 1)])
def g2606(n, lo=-30, hi=30, abc="abcdefg"):
    ch = "".join(R.sample("abcdefghijklmnopqrstuvwxyz", ri(1, 26)))
    return [word(n, abc), ch, arr(len(ch), lo, hi)]
check(maxcost, maxcost_b, lambda: g2606(ri(1, 9)))
P(2606, "maximumCostSubstring", [["s", "string"], ["chars", "string"], ["vals", "number[]"]], "number",
"""Every lowercase letter has a value. If the letter appears in `chars` at position `i`, its value is `vals[i]`; otherwise its value is its position in the alphabet (`a` = 1, `b` = 2, …, `z` = 26). The cost of a substring is the sum of its letters' values, and the empty substring costs 0. Return the largest cost of any substring of `s`.

Constraints: 1 ≤ s.length ≤ 5000, 1 ≤ chars.length ≤ 26, `chars` has distinct lowercase letters, vals.length = chars.length, −1000 ≤ vals[i] ≤ 1000, `s` consists of lowercase letters.""", maxcost,
 [["cab", "a", [-5]], ["aba", "ab", [-2, -2]], ["bcb", "c", [-1]], ["b", "b", [0]], ["abab", "ab", [3, -4]]]
 + [g2606(ri(1, 200)) for _ in range(5)] + [g2606(5000, -1000, 1000, "abcdefghijklmnopqrstuvwxyz")])

# ---------------- 2708 ----------------
def strength(nums):
    hi = lo = nums[0]
    for x in nums[1:]:
        c = (hi, lo, x, hi * x, lo * x); hi, lo = max(c), min(c)
    return hi
def strength_b(nums):
    n = len(nums)
    return max(math.prod(nums[i] for i in range(n) if m >> i & 1) for m in range(1, 1 << n))
check(strength, strength_b, lambda: [arr(ri(1, 9), -9, 9)])
P(2708, "maxStrength", [["nums", "number[]"]], "number",
"""The strength of a non-empty group of elements of `nums` (each index used at most once) is the product of its elements. Return the largest strength of any non-empty group.

Constraints: 1 ≤ nums.length ≤ 13, −9 ≤ nums[i] ≤ 9.""", strength,
 [[[2, -3, 4, -1, -2]], [[-6, -2, -5]], [[-7]], [[0, -1]], [[0]], [[-1, 0, 0]], [[9] * 13], [[-9] * 13]]
 + [[arr(ri(1, 13), -9, 9)] for _ in range(6)])

# ---------------- 3077 ----------------
def kstr(nums, k):
    c = [0] + [(1 if j % 2 else -1) * (k - j + 1) for j in range(1, k + 1)]
    d0 = [0] + [NEG] * k; d1 = [NEG] * (k + 1)
    for x in nums:
        n1 = [NEG] * (k + 1)
        for j in range(1, k + 1):
            p = max(d1[j], d0[j - 1], d1[j - 1])
            if p != NEG: n1[j] = p + c[j] * x
        for j in range(1, k + 1): d0[j] = max(d0[j], d1[j])
        d1 = n1
    return max(d0[k], d1[k])
def kstr_b(nums, k):
    n = len(nums)
    @lru_cache(None)
    def go(st, j):
        if j > k: return 0
        best = NEG; cf = (1 if j % 2 else -1) * (k - j + 1)
        for l in range(st, n):
            for r in range(l, n): best = max(best, cf * sum(nums[l:r + 1]) + go(r + 1, j + 1))
        return best
    return go(0, 1)
def g3077(n, v):
    return [arr(n, -v, v), R.choice([j for j in range(1, n + 1, 2)])]
check(kstr, kstr_b, lambda: g3077(ri(1, 7), 8))
P(3077, "maximumStrength", [["nums", "number[]"], ["k", "number"]], "number",
"""`k` is a positive odd number. Choose `k` non-empty runs of consecutive elements of `nums` that do not overlap, and number them `1, 2, …, k` from left to right. If `s_i` is the sum of run `i`, the strength of the choice is `k·s_1 − (k−1)·s_2 + (k−2)·s_3 − … + 1·s_k`, that is, the sum over `i` of `(−1)^(i+1) · (k − i + 1) · s_i`. Not every element has to be in a run. Return the largest possible strength.

Constraints: 1 ≤ k ≤ nums.length ≤ 1000, `k` is odd, nums.length · k ≤ 2·10⁴, −10⁶ ≤ nums[i] ≤ 10⁶.""", kstr,
 [[[2, -1, 4, 3, -2], 3], [[5, -3, 2], 1], [[6, -1, -1, -1, -1], 5], [[5], 1], [[-5, -5, -5], 3], [[3, -4, 3, -4, 3], 5]]
 + [g3077(ri(1, 40), 20) for _ in range(5)] + [[arr(1000, -10**6, 10**6), 19], [arr(500, -50, 50), 39]])

# ---------------- 3284 ----------------
def consec(nums):
    tot = 0; cu = su = cd = sd = 0
    for i, x in enumerate(nums):
        if i and x - nums[i - 1] == 1: su, cu = su + cu * x + x, cu + 1
        else: su, cu = x, 1
        if i and x - nums[i - 1] == -1: sd, cd = sd + cd * x + x, cd + 1
        else: sd, cd = x, 1
        tot += su + sd - x
    return tot % MOD
def consec_b(nums):
    t = 0
    for s in subs(nums):
        d = [s[i + 1] - s[i] for i in range(len(s) - 1)]
        if all(v == 1 for v in d) or all(v == -1 for v in d): t += sum(s)
    return t % MOD
check(consec, consec_b, lambda: [arr(ri(1, 10), 1, 4)])
P(3284, "getSum", [["nums", "number[]"]], "number",
"""A non-empty array is consecutive if either every element is exactly 1 more than the one before it, or every element is exactly 1 less than the one before it (a single element counts as consecutive). Over all non-empty runs of consecutive elements of `nums` that are consecutive arrays, add up the sums of their elements. Return the total modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁵.""", consec,
 [[[3, 4, 5]], [[2, 4, 6]], [[5, 4, 8, 9]], [[4]], [[2, 2, 2]], [[3, 4, 3, 4]]]
 + [[arr(ri(1, 300), 1, 4)] for _ in range(5)] + [[list(range(95001, 100001))]])

# ---------------- 3410 ----------------
def rmall(nums):
    if max(nums) < 0: return max(nums)
    n = len(nums); P_ = [0] + list(accumulate(nums))
    m = n + 1; LG = max(1, m.bit_length())
    mn = [P_[:]]; mx = [P_[:]]
    for j in range(1, LG):
        a, b, h = mn[-1], mx[-1], 1 << (j - 1)
        mn.append([min(a[i], a[i + h]) for i in range(m - (1 << j) + 1)])
        mx.append([max(b[i], b[i + h]) for i in range(m - (1 << j) + 1)])
    def q(l, r):  # inclusive range of prefix indices
        j = (r - l + 1).bit_length() - 1
        return min(mn[j][l], mn[j][r - (1 << j) + 1]), max(mx[j][l], mx[j][r - (1 << j) + 1])
    best = kad(nums); pos = defaultdict(list)
    for i, x in enumerate(nums): pos[x].append(i)
    for x, ps in pos.items():
        if len(ps) == n: continue
        bounds = [-1] + ps + [n]; run = None
        for g in range(len(bounds) - 1):
            l, r = bounds[g] + 1, bounds[g + 1]
            lo, hi = q(l, r); lo -= x * g; hi -= x * g
            if run is not None: best = max(best, hi - run)
            run = lo if run is None else min(run, lo)
    return best
def rmall_b(nums):
    best = kad(nums)
    for x in set(nums):
        b = [v for v in nums if v != x]
        if b: best = max(best, kad(b))
    return best
check(rmall, rmall_b, lambda: [arr(ri(1, 10), -5, 5)], n=600)
check(rmall, rmall_b, lambda: [arr(ri(1, 60), -20, 15)], n=300)
P(3410, "maxSubarraySum", [["nums", "number[]"]], "number",
"""You may do the following at most once: pick a value `x` and delete every occurrence of `x` from `nums`, provided the array is not empty afterwards. Then take the largest sum of a non-empty run of consecutive elements of the resulting array. Return the largest value this can have over all choices (including deleting nothing).

Constraints: 1 ≤ nums.length ≤ 4000, −10⁶ ≤ nums[i] ≤ 10⁶.""", rmall,
 [[[4, -2, 5, -2, 1]], [[1, 1, 2]], [[-5, -8, -5]], [[5]], [[-2]], [[2, -1, 2, -1, 2]], [[0, -3, 0]]]
 + [[arr(ri(1, 200), -30, 25)] for _ in range(5)] + [[arr(4000, -100, 90)], [[R.choice([-10**6, -3, 7, 10**6 // 2]) for _ in range(800)]]])

# ---------------- 3434 ----------------
def freqop(nums, k):
    base = nums.count(k); gain = 0
    for v in set(nums):
        if v == k: continue
        cur = 0
        for x in nums:
            if x == v: cur += 1
            elif x == k: cur -= 1
            if cur < 0: cur = 0
            gain = max(gain, cur)
    return base + gain
def freqop_b(nums, k):
    n = len(nums); best = nums.count(k)
    for i in range(n):
        for j in range(i, n):
            for v in set(nums[i:j + 1]):
                b = nums[:i] + [y + (k - v) for y in nums[i:j + 1]] + nums[j + 1:]
                best = max(best, b.count(k))
    return best
check(freqop, freqop_b, lambda: [arr(ri(1, 8), 1, 4), ri(1, 4)])
P(3434, "maxFrequency", [["nums", "number[]"], ["k", "number"]], "number",
"""You must do the following exactly once: choose a non-empty run `nums[i..j]` of consecutive elements and an integer `x` (it may be negative or zero), and add `x` to every element of the run. Return the largest possible number of elements equal to `k` afterwards.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 50, 1 ≤ k ≤ 50.""", freqop,
 [[[2, 4, 4, 2, 4], 2], [[1, 3, 1, 1, 3, 3], 5], [[3, 3, 3], 3], [[7], 2], [[1, 2, 1, 2, 2], 1]]
 + [[arr(ri(1, 200), 1, 6), ri(1, 6)] for _ in range(5)] + [[arr(4000, 1, 50), 25]])

# ---------------- 3473 ----------------
def ksubm(nums, k, m):
    n = len(nums); P_ = [0] + list(accumulate(nums))
    prev = [0] * (n + 1)
    for j in range(1, k + 1):
        cur = [NEG] * (n + 1); bestl = NEG
        for i in range(1, n + 1):
            if i - m >= 0: bestl = max(bestl, prev[i - m] - P_[i - m])
            cur[i] = max(cur[i - 1], bestl + P_[i])
        prev = cur
    return prev[n]
def ksubm_b(nums, k, m):
    n = len(nums)
    @lru_cache(None)
    def go(st, j):
        if j == 0: return 0
        best = NEG
        for l in range(st, n):
            for r in range(l + m - 1, n): best = max(best, sum(nums[l:r + 1]) + go(r + 1, j - 1))
        return best
    return go(0, k)
def g3473(n, lo, hi, kmax=None):
    m = ri(1, max(1, n // 3)); k = ri(1, min(n // m, kmax or n)); return [arr(n, lo, hi), k, m]
check(ksubm, ksubm_b, lambda: g3473(ri(1, 8), -6, 6))
P(3473, "maxSum", [["nums", "number[]"], ["k", "number"], ["m", "number"]], "number",
"""Choose exactly `k` runs of consecutive elements of `nums` that do not overlap, each of length at least `m`. Not every element has to be in a run. Return the largest possible total of the elements in the chosen runs.

Constraints: 1 ≤ nums.length ≤ 2000, −10⁴ ≤ nums[i] ≤ 10⁴, 1 ≤ m ≤ 3, 1 ≤ k ≤ ⌊nums.length / m⌋.""", ksubm,
 [[[3, -1, 2, -5, 4, 1], 2, 2], [[-3, 2, -1], 3, 1], [[4, -6, 5], 1, 3], [[-7], 1, 1], [[-1, -1, -1, -1], 2, 2], [[4, -9, 4, -9, 4], 3, 1]]
 + [[arr(n, -20, 20), ri(1, n // m), m] for n, m in ((ri(3, 60), ri(1, 3)) for _ in range(5))]
 + [[arr(2000, -10000, 10000), 60, 3], [arr(1500, -100, 100), 100, 2]])

# ---------------- 3524 ----------------
def xval(nums, k):
    res = [0] * k; cnt = [0] * k
    for x in nums:
        r = x % k; nc = [0] * k
        for v in range(k): nc[v * r % k] += cnt[v]
        nc[r] += 1; cnt = nc
        for v in range(k): res[v] += cnt[v]
    return res
def xval_b(nums, k):
    res = [0] * k
    for s in subs(nums): res[math.prod(s) % k] += 1
    return res
check(xval, xval_b, lambda: [arr(ri(1, 9), 1, 30), ri(1, 5)])
P(3524, "resultArray", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Removing a (possibly empty) prefix and a (possibly empty) suffix from `nums` such that at least one element remains leaves a non-empty run of consecutive elements. For each `x` from 0 to `k − 1`, count the ways to do this so that the product of the remaining elements, taken modulo `k`, equals `x`. Return these counts as an array of length `k`.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 5.""", xval,
 [[[2, 3, 4], 3], [[3, 2, 6], 4], [[5, 1, 2], 2], [[7], 1], [[1000000000], 5], [[3, 3, 3], 4]]
 + [[arr(ri(1, 150), 1, 10**9), ri(1, 5)] for _ in range(4)] + [[arr(5000, 1, 99), 5], [arr(3000, 1, 9), 3]])

dump(__file__)

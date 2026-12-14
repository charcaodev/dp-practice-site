from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 2905 Find Indices With Index and Value Difference II ----------------
def findIndices(nums, indexDifference, valueDifference):
    n, d, v = len(nums), indexDifference, valueDifference
    mn = mx = None
    for j in range(d, n):
        x = nums[j - d]
        mn = x if mn is None else min(mn, x); mx = x if mx is None else max(mx, x)
        if nums[j] - mn >= v or mx - nums[j] >= v: return True
    return False
def fi_b(nums, d, v):
    n = len(nums)
    return any(abs(i - j) >= d and abs(nums[i] - nums[j]) >= v for i in range(n) for j in range(n))
check(findIndices, fi_b, lambda: (lambda n: [arr(n, 0, 12), ri(0, n + 1), ri(0, 14)])(ri(1, 9)), 400)
P(2905, "findIndices", [["nums", "number[]"], ["indexDifference", "number"], ["valueDifference", "number"]], "boolean",
"""Decide whether there are two indices `i` and `j` (they may be equal) with `|i - j| ≥ indexDifference` and `|nums[i] - nums[j]| ≥ valueDifference`. Return true if such a pair exists, false otherwise.

Aim for O(n) time.

Constraints: 1 ≤ nums.length ≤ 1500, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ indexDifference ≤ 1500, 0 ≤ valueDifference ≤ 10⁹.""", findIndices,
 [[[5, 1, 4, 1], 2, 4], [[2, 1], 0, 0], [[1, 2, 3], 2, 4], [[7], 0, 0], [[7], 1, 0], [[3, 3, 3, 3], 1, 1]]
 + [(lambda n: [arr(n, 0, 100), ri(0, n), ri(0, 100)])(ri(2, 40)) for _ in range(5)]
 + [[arr(1500, 0, 10**9), 700, 999_900_000], [sorted(arr(1200, 0, 10**9)), 1150, 10**9]])

# ---------------- 2932 / 2935 Maximum Strong Pair XOR ----------------
def maximumStrongPairXor(nums):
    a = sorted(nums); B = max(a).bit_length()
    # binary trie with counts, sliding window of y in [x, 2x]
    ch = [[0, 0]]; cnt = [0]
    def upd(v, d):
        t = 0
        for b in range(B - 1, -1, -1):
            c = v >> b & 1
            if not ch[t][c]: ch[t][c] = len(ch); ch.append([0, 0]); cnt.append(0)
            t = ch[t][c]; cnt[t] += d
    def query(v):
        t = 0; r = 0
        for b in range(B - 1, -1, -1):
            c = (v >> b & 1) ^ 1
            nx = ch[t][c]
            if nx and cnt[nx]: r |= 1 << b; t = nx
            else: t = ch[t][c ^ 1]
        return r
    best = 0; lo = 0
    for y in a:
        upd(y, 1)
        while 2 * a[lo] < y: upd(a[lo], -1); lo += 1
        best = max(best, query(y))
    return best
def mspx_b(nums):
    return max(x ^ y for x in nums for y in nums if abs(x - y) <= min(x, y))
check(maximumStrongPairXor, mspx_b, lambda: [arr(ri(1, 10), 1, 100)], 400)
MSPX_TXT = """Two integers `x` and `y` form a *strong pair* if `|x - y| ≤ min(x, y)`. Choose two elements of `nums` (the same element may be chosen twice) that form a strong pair and make `x XOR y` as large as possible. Return that maximum XOR.

"""
P(2932, "maximumStrongPairXor", [["nums", "number[]"]], "number", MSPX_TXT +
"""Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 100.""", maximumStrongPairXor,
 [[[1, 2, 3, 4, 5]], [[10, 100]], [[5, 6, 25, 30]], [[1]], [[7, 7, 7]], [[1, 100]]]
 + [[arr(ri(1, 50), 1, 100)] for _ in range(6)])
P(2935, "maximumStrongPairXor", [["nums", "number[]"]], "number", MSPX_TXT +
"""A pairwise check is too slow for the larger inputs; think of a binary trie over a sliding window of the sorted values.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 2²⁰ - 1.""", maximumStrongPairXor,
 [[[1, 2, 3, 4, 5]], [[500, 520, 2500, 3000]], [[1, 2, 2, 1]], [[1048575]], [[1, 1048575]], [[2**19, 2**19 - 1]]]
 + [[arr(ri(1, 200), 1, 2**20 - 1)] for _ in range(4)]
 + [[arr(2000, 1, 2**20 - 1)], [arr(2500, 1, 2000)]])

# ---------------- 2938 Separate Black and White Balls ----------------
def minimumSteps(s):
    ones = res = 0
    for c in s:
        if c == "1": ones += 1
        else: res += ones
    return res
def ms_b(s):
    a = list(s); steps = 0; changed = True
    while changed:
        changed = False
        for i in range(len(a) - 1):
            if a[i] == "1" and a[i + 1] == "0": a[i], a[i + 1] = "0", "1"; steps += 1; changed = True
    return steps
check(minimumSteps, ms_b, lambda: [word(ri(1, 12), "01")])
P(2938, "minimumSteps", [["s", "string"]], "number",
"""A row of balls is given as a binary string `s`: `'1'` is a black ball and `'0'` a white ball. In one step you may swap two adjacent balls. Return the minimum number of steps needed to move every black ball to the right end and every white ball to the left end.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, `s` contains only `'0'` and `'1'`.""", minimumSteps,
 [["101"], ["100"], ["0111"], ["1"], ["0"], ["1111100000"]]
 + [[word(ri(2, 60), "01")] for _ in range(4)] + [[word(15000, "01")], ["1" * 7500 + "0" * 7500]])

# ---------------- 2953 Count Complete Substrings ----------------
def countCompleteSubstrings(word, k):
    n = len(word); res = 0; i = 0
    while i < n:
        j = i + 1
        while j < n and abs(ord(word[j]) - ord(word[j - 1])) <= 2: j += 1
        seg = [ord(c) - 97 for c in word[i:j]]; L = len(seg)
        for c in range(1, 27):
            w = c * k
            if w > L: break
            cnt = [0] * 26; good = 0
            for t in range(L):
                x = seg[t]
                if cnt[x] == k: good -= 1
                cnt[x] += 1
                if cnt[x] == k: good += 1
                if t >= w:
                    y = seg[t - w]
                    if cnt[y] == k: good -= 1
                    cnt[y] -= 1
                    if cnt[y] == k: good += 1
                if t >= w - 1 and good == c: res += 1
        i = j
    return res
def ccs_b(word, k):
    n = len(word); r = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = word[i:j]
            if all(v == k for v in Counter(t).values()) and all(abs(ord(a) - ord(b)) <= 2 for a, b in zip(t, t[1:])): r += 1
    return r
check(countCompleteSubstrings, ccs_b, lambda: [word(ri(1, 12), R.choice(["abc", "abde", "aceg", "ab"])), ri(1, 3)], 300)
P(2953, "countCompleteSubstrings", [["word", "string"], ["k", "number"]], "number",
"""A non-empty substring of `word` is *complete* if

- every character that appears in it appears exactly `k` times, and
- any two adjacent characters in it are at most 2 apart in the alphabet (`|c1 - c2| ≤ 2` by letter position).

Return the number of complete substrings of `word` (substrings at different positions are counted separately).

Constraints: 1 ≤ word.length ≤ 5000, `word` has lowercase English letters, 1 ≤ k ≤ word.length.""", countCompleteSubstrings,
 [["aabbcc", 2], ["abcabc", 1], ["azaz", 1], ["a", 1], ["aaaa", 2], ["abc", 4]]
 + [[word(ri(5, 80), R.choice(["abc", "abcde", "acegi", AZ])), ri(1, 3)] for _ in range(5)]
 + [[word(5000, "abcd"), 1], [word(5000, "abc"), 3], [word(5000, AZ), 1]])

# ---------------- 2958 Longest Subarray With at Most K Frequency ----------------
def maxSubarrayLength(nums, k):
    c = Counter(); l = 0; best = 0
    for r, x in enumerate(nums):
        c[x] += 1
        while c[x] > k: c[nums[l]] -= 1; l += 1
        best = max(best, r - l + 1)
    return best
def msl_b(nums, k):
    n = len(nums)
    return max(j - i for i in range(n) for j in range(i + 1, n + 1) if max(Counter(nums[i:j]).values()) <= k)
check(maxSubarrayLength, msl_b, lambda: [arr(ri(1, 10), 1, 4), ri(1, 4)])
P(2958, "maxSubarrayLength", [["nums", "number[]"], ["k", "number"]], "number",
"""Call an array *good* if no value occurs in it more than `k` times. Return the length of the longest good subarray of `nums`.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ nums.length.""", maxSubarrayLength,
 [[[1, 2, 3, 1, 2, 3, 1, 2], 2], [[1, 2, 1, 2, 1, 2, 1, 2], 1], [[5, 5, 5, 5, 5, 5, 5], 4], [[9], 1], [[1, 1, 1], 3]]
 + [[arr(ri(5, 60), 1, 5), ri(1, 4)] for _ in range(4)]
 + [[arr(4000, 1, 50), 80], [arr(2000, 1, 10**9), 1]])

# ---------------- 2962 Count Subarrays Where Max Element Appears at Least K Times ----------------
def countSubarrays(nums, k):
    m = max(nums); pos = []; res = 0
    for r, x in enumerate(nums):
        if x == m: pos.append(r)
        if len(pos) >= k: res += pos[-k] + 1
    return res
def cs_b(nums, k):
    m = max(nums); n = len(nums)
    return sum(1 for i in range(n) for j in range(i, n) if nums[i:j + 1].count(m) >= k)
check(countSubarrays, cs_b, lambda: [arr(ri(1, 10), 1, 4), ri(1, 4)])
P(2962, "countSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""Let `M` be the largest value in `nums`. Return the number of subarrays of `nums` in which `M` occurs at least `k` times.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ 6000.""", countSubarrays,
 [[[1, 3, 2, 3, 3], 2], [[1, 4, 2, 1], 3], [[2, 2, 2], 1], [[7], 1], [[7], 2]]
 + [[arr(ri(5, 60), 1, 5), ri(1, 4)] for _ in range(4)]
 + [[arr(6000, 1, 3), 50], [[1000000] * 2000, 2000]])

# ---------------- 2970 / 2972 Incremovable Subarrays ----------------
def incremovableSubarrayCount(nums):
    n = len(nums); i = 0
    while i + 1 < n and nums[i] < nums[i + 1]: i += 1
    if i == n - 1: return n * (n + 1) // 2
    res = i + 2          # removed part runs to the end, starting at 0..i+1
    j = n - 1; p = i
    while True:          # kept suffix starts at j
        while p >= 0 and nums[p] >= nums[j]: p -= 1
        res += p + 2
        if j - 1 >= 0 and nums[j - 1] < nums[j]: j -= 1
        else: break
    return res
def isc_b(nums):
    n = len(nums); r = 0
    for i in range(n):
        for j in range(i, n):
            t = nums[:i] + nums[j + 1:]
            if all(a < b for a, b in zip(t, t[1:])): r += 1
    return r
check(incremovableSubarrayCount, isc_b, lambda: [arr(ri(1, 9), 1, 6)], 500)
ISC_TXT = """A subarray of `nums` is *incremovable* if deleting it leaves an array that is strictly increasing. An empty array counts as strictly increasing.

Return the number of non-empty incremovable subarrays of `nums`.

"""
P(2970, "incremovableSubarrayCount", [["nums", "number[]"]], "number", ISC_TXT +
"""Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 50.""", incremovableSubarrayCount,
 [[[1, 2, 3, 4]], [[6, 5, 7, 8]], [[8, 7, 6, 6]], [[5]], [[3, 3]], [[1, 3, 2, 4]]]
 + [[arr(ri(2, 50), 1, 50)] for _ in range(3)] + [[sorted(R.sample(range(1, 51), 25)) + sorted(R.sample(range(1, 51), 25))]])
P(2972, "incremovableSubarrayCount", [["nums", "number[]"]], "number", ISC_TXT +
"""Aim for O(n) or O(n log n).

Constraints: 1 ≤ nums.length ≤ 2400, 1 ≤ nums[i] ≤ 10⁹.""", incremovableSubarrayCount,
 [[[1, 2, 3, 4]], [[6, 5, 7, 8]], [[8, 7, 6, 6]], [[5]], [[2, 1]], [[1, 3, 2, 4]]]
 + [[arr(ri(2, 50), 1, 20)] for _ in range(3)]
 + [[sorted(R.sample(range(1, 10**9), 1200)) + sorted(R.sample(range(1, 10**9), 1200))],
    [list(range(1, 1001))], [list(range(2, 502)) + [1] + list(range(2, 501))]])

# ---------------- 2981 / 2982 Longest Special Substring That Occurs Thrice ----------------
def maximumLength(s):
    runs = defaultdict(list); i = 0; n = len(s)
    while i < n:
        j = i
        while j < n and s[j] == s[i]: j += 1
        runs[s[i]].append(j - i); i = j
    best = 0
    for v in runs.values():
        v = sorted(v, reverse=True) + [0, 0]
        a, b, c = v[0], v[1], v[2]
        best = max(best, a - 2, min(a - 1, b), c)
    return best if best > 0 else -1
def ml_b(s):
    c = Counter(s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1) if len(set(s[i:j])) == 1)
    return max((len(t) for t, v in c.items() if v >= 3), default=-1)
check(maximumLength, ml_b, lambda: [word(ri(3, 14), R.choice(["ab", "abc", "a"]))], 400)
ML_TXT = """A string is *special* if all its characters are the same. Return the length of the longest special substring of `s` that occurs at least three times in `s` (occurrences may overlap), or -1 if no special substring occurs three times.

"""
P(2981, "maximumLength", [["s", "string"]], "number", ML_TXT +
"""Constraints: 3 ≤ s.length ≤ 50, `s` has lowercase English letters.""", maximumLength,
 [["aaaa"], ["abcdef"], ["abcaba"], ["aaa"], ["abc"], ["aabaabaa"]]
 + [[word(ri(3, 50), R.choice(["ab", "abc", "a"]))] for _ in range(4)])
P(2982, "maximumLength", [["s", "string"]], "number", ML_TXT +
"""Aim for O(n).

Constraints: 3 ≤ s.length ≤ 1.2·10⁴, `s` has lowercase English letters.""", maximumLength,
 [["aaaa"], ["abcdef"], ["abcaba"], ["aaa"], ["xyz"], ["aaabaaaabaa"]]
 + [[word(ri(3, 80), R.choice(["ab", "abc", "a"]))] for _ in range(3)]
 + [["a" * 12000], [word(12000, "ab")], ["".join(R.choice("abc") * ri(1, 400) for _ in range(150))[:12000]]])

# ---------------- 3006 / 3008 Find Beautiful Indices ----------------
def _occ(s, p):
    out = []; i = s.find(p)
    while i != -1: out.append(i); i = s.find(p, i + 1)
    return out
def beautifulIndices(s, a, b, k):
    A, B = _occ(s, a), _occ(s, b); res = []; j = 0
    for i in A:
        while j < len(B) and B[j] < i - k: j += 1
        if j < len(B) and B[j] <= i + k: res.append(i)
    return res
def bi_b(s, a, b, k):
    n = len(s)
    return [i for i in range(n) if s[i:i + len(a)] == a and any(s[j:j + len(b)] == b and abs(i - j) <= k for j in range(n))]
check(beautifulIndices, bi_b, lambda: [word(ri(1, 14), "ab"), word(ri(1, 3), "ab"), word(ri(1, 3), "ab"), ri(1, 6)], 400)
BI_TXT = """An index `i` of `s` is *beautiful* if `a` occurs in `s` starting at `i` (that is, `s[i..i + a.length - 1] == a`) and there is an index `j` such that `b` occurs in `s` starting at `j` and `|i - j| ≤ k`.

Return all beautiful indices in increasing order.

"""
P(3006, "beautifulIndices", [["s", "string"], ["a", "string"], ["b", "string"], ["k", "number"]], "number[]", BI_TXT +
"""Constraints: 1 ≤ k ≤ s.length ≤ 6000, 1 ≤ a.length, b.length ≤ 10, all strings have lowercase English letters.""", beautifulIndices,
 [["isawsquirrelnearmysquirrelhouseohmy", "my", "squirrel", 15], ["abcd", "a", "a", 4], ["aaaa", "aa", "b", 3],
  ["abab", "ab", "ba", 1], ["x", "x", "x", 1], ["ab", "abc", "a", 2]]
 + [[word(ri(10, 100), "ab"), word(ri(1, 3), "ab"), word(ri(1, 3), "ab"), ri(1, 10)] for _ in range(4)]
 + [[word(6000, "ab"), "abab", "bba", 3], ["a" * 3000, "aaaaaaaaaa", "aaaaa", 1]])
P(3008, "beautifulIndices", [["s", "string"], ["a", "string"], ["b", "string"], ["k", "number"]], "number[]", BI_TXT +
"""Here the patterns may be long, so find their occurrences in linear time (KMP or the Z-function).

Constraints: 1 ≤ k ≤ s.length ≤ 4000, 1 ≤ a.length, b.length ≤ s.length, all strings have lowercase English letters.""", beautifulIndices,
 [["isawsquirrelnearmysquirrelhouseohmy", "my", "squirrel", 15], ["abcd", "a", "a", 4], ["aaaaaa", "aaaa", "aaa", 1],
  ["x", "x", "x", 1], ["ab", "abc", "a", 2]]
 + [[word(ri(10, 100), "ab"), word(ri(1, 4), "ab"), word(ri(1, 4), "ab"), ri(1, 10)] for _ in range(3)]
 + [["a" * 4000, "a" * 1500, "a" * 2000, 2], ["a" * 4000, "a" * 1999 + "b", "a" * 1000, 5],
    [("ab" * 1500), "ab" * 100, "ba" * 150, 1]])

# ---------------- 3013 Divide an Array Into Subarrays With Minimum Cost II ----------------
def minimumCost(nums, k, dist):
    n = len(nums); m = k - 1; L = []; S = 0
    def add(v):
        nonlocal S
        p = bisect.bisect_left(L, v); L.insert(p, v)
        if p < m:
            S += v
            if len(L) > m: S -= L[m]
    def rem(v):
        nonlocal S
        p = bisect.bisect_left(L, v); L.pop(p)
        if p < m:
            S -= v
            if len(L) >= m: S += L[m - 1]
    for i in range(1, dist + 2): add(nums[i])
    best = S
    for i in range(dist + 2, n):
        add(nums[i]); rem(nums[i - dist - 1]); best = min(best, S)
    return nums[0] + best
def mc_b(nums, k, dist):
    n = len(nums)
    return nums[0] + min(sum(nums[i] for i in c) for c in combinations(range(1, n), k - 1) if c[-1] - c[0] <= dist)
def mc_gen():
    n = ri(3, 9); k = ri(3, n)
    return [arr(n, 1, 10), k, ri(k - 2, n - 2)]
check(minimumCost, mc_b, mc_gen, 400)
def mc_big(n, k):
    return [arr(n, 1, 10**9), k, ri(k - 2, n - 2)]
P(3013, "minimumCost", [["nums", "number[]"], ["k", "number"], ["dist", "number"]], "number",
"""Split `nums` into `k` non-empty contiguous subarrays that together cover the whole array. The cost of a subarray is its first element, and the cost of the split is the sum of the costs of its `k` subarrays.

If the subarrays start at indices `0 = i0 < i1 < ... < i(k-1)`, the split must also satisfy `i(k-1) - i1 ≤ dist`. Return the minimum possible cost.

Constraints: 3 ≤ nums.length ≤ 1200, 1 ≤ nums[i] ≤ 10⁹, 3 ≤ k ≤ nums.length, k - 2 ≤ dist ≤ nums.length - 2.""", minimumCost,
 [[[1, 3, 2, 6, 4, 2], 3, 3], [[10, 1, 2, 2, 2, 1], 4, 3], [[10, 8, 18, 9], 3, 1], [[5, 4, 3], 3, 1], [[1, 1, 1, 1], 4, 2]]
 + [mc_big(ri(5, 60), 3) for _ in range(2)] + [(lambda n: mc_big(n, ri(3, n)))(ri(5, 60)) for _ in range(2)]
 + [mc_big(1200, 150), [arr(1200, 1, 10**9), 400, 600], [arr(1200, 1, 1000), 3, 1198]])

# ---------------- 3069 Distribute Elements Into Two Arrays I ----------------
def resultArray(nums):
    a, b = [nums[0]], [nums[1]]
    for x in nums[2:]:
        (a if a[-1] > b[-1] else b).append(x)
    return a + b
def ra_b(nums):
    a, b = [], []
    for i, x in enumerate(nums):
        if i == 0: a.append(x)
        elif i == 1: b.append(x)
        elif a[-1] > b[-1]: a.append(x)
        else: b.append(x)
    return a + b
check(resultArray, ra_b, lambda: [R.sample(range(1, 101), ri(3, 10))])
P(3069, "resultArray", [["nums", "number[]"]], "number[]",
"""Distribute the distinct elements of `nums` into two arrays `arr1` and `arr2`, in order. `nums[0]` goes to `arr1` and `nums[1]` goes to `arr2`. Each later element goes to `arr1` if the last element of `arr1` is greater than the last element of `arr2`; otherwise it goes to `arr2`.

Return `arr1` followed by `arr2` as a single array.

Constraints: 3 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 100, all values distinct.""", resultArray,
 [[[2, 1, 3]], [[5, 4, 3, 8]], [[1, 2, 3, 4, 5]], [[100, 99, 1]], [[1, 100, 2]]]
 + [[R.sample(range(1, 101), ri(3, 50))] for _ in range(5)])

# ---------------- 3086 Minimum Moves to Pick K Ones ----------------
def minimumMoves(nums, k, maxChanges):
    n = len(nums); c = 0; run = 0
    for x in nums:
        run = run + 1 if x else 0
        c = max(c, run)
    c = min(c, 3, k)
    if c + maxChanges >= k:
        return max(c - 1, 0) + 2 * (k - c)
    m = k - maxChanges
    pos = [i for i, x in enumerate(nums) if x]
    pre = [0] + list(accumulate(pos)); best = None
    for l in range(len(pos) - m + 1):
        r = l + m - 1; md = (l + r) // 2
        cost = pos[md] * (md - l) - (pre[md] - pre[l]) + (pre[r + 1] - pre[md + 1]) - pos[md] * (r - md)
        best = cost if best is None else min(best, cost)
    return best + 2 * maxChanges
def mm_b(nums, k, maxChanges):
    n = len(nums); best = None
    for a in range(n):
        st = list(nums); got = 0
        if st[a]: st[a] = 0; got = 1
        start = (tuple(st), 0, got); dist = {start: 0}; q = deque([start]); found = None
        while q:
            s, u, g = q.popleft(); d = dist[s, u, g] if False else dist[(s, u, g)]
            if g == k: found = d; break
            nxt = []
            if u < maxChanges:
                for j in range(n):
                    if j != a and s[j] == 0:
                        t = list(s); t[j] = 1; nxt.append((tuple(t), u + 1, g))
            for x in range(n):
                for y in (x - 1, x + 1):
                    if 0 <= y < n and s[x] == 1 and s[y] == 0:
                        t = list(s); t[x] = 0; t[y] = 1; g2 = g
                        if y == a: t[y] = 0; g2 += 1
                        nxt.append((tuple(t), u, g2))
            for st2 in nxt:
                if st2 not in dist: dist[st2] = d + 1; q.append(st2)
        if found is not None: best = found if best is None else min(best, found)
    return best
def mm_gen():
    n = ri(2, 6); a = arr(n, 0, 1); mc = ri(0, 3)
    s = sum(a)
    if s + mc == 0: a[0] = 1; s = 1
    return [a, ri(1, min(s + mc, 4)), mc]
check(minimumMoves, mm_b, mm_gen, 250)
def mm_big(n, p, k, mc):
    a = [1 if R.random() < p else 0 for _ in range(n)]
    if sum(a) + mc < k: mc = k - sum(a)
    return [a, k, mc]
P(3086, "minimumMoves", [["nums", "number[]"], ["k", "number"], ["maxChanges", "number"]], "number",
"""Alice plays a game on a binary array `nums`. First she picks any index `aliceIndex` and stands there; if `nums[aliceIndex] == 1` she picks up that one for free and it becomes 0. Then she makes moves. In each move she does exactly one of:

- Choose an index `j ≠ aliceIndex` with `nums[j] == 0` and set it to 1. This kind of move may be used at most `maxChanges` times in total.
- Choose two adjacent indices `x` and `y` with `nums[x] == 1` and `nums[y] == 0` and swap their values. If `y == aliceIndex`, Alice picks up that one and `nums[y]` becomes 0 again.

Return the minimum number of moves Alice needs to pick up exactly `k` ones.

Constraints: 2 ≤ nums.length ≤ 4000, `nums[i]` is 0 or 1, 1 ≤ k ≤ 4000, 0 ≤ maxChanges ≤ 4000, maxChanges + (number of ones in nums) ≥ k.""", minimumMoves,
 [[[1, 1, 0, 0, 0, 1, 1, 0, 0, 1], 3, 1], [[0, 0, 0, 0], 2, 3], [[1, 0, 0, 1, 0, 1], 3, 0], [[1, 0], 1, 0], [[0, 1], 1, 0],
  [[1, 1, 1, 1], 4, 0], [[0, 0], 1, 1]]
 + [mm_big(ri(5, 60), .4, ri(1, 10), ri(0, 4)) for _ in range(4)]
 + [mm_big(4000, .3, 600, 100), mm_big(4000, .05, 150, 0), mm_big(4000, .5, 1000, 4000)])

# ---------------- 3090 Maximum Length Substring With Two Occurrences ----------------
def maximumLengthSubstring(s):
    c = Counter(); l = 0; best = 0
    for r, ch in enumerate(s):
        c[ch] += 1
        while c[ch] > 2: c[s[l]] -= 1; l += 1
        best = max(best, r - l + 1)
    return best
def mls_b(s):
    n = len(s)
    return max(j - i for i in range(n) for j in range(i + 1, n + 1) if max(Counter(s[i:j]).values()) <= 2)
check(maximumLengthSubstring, mls_b, lambda: [word(ri(2, 12), "abc")])
P(3090, "maximumLengthSubstring", [["s", "string"]], "number",
"""Return the length of the longest substring of `s` in which no character occurs more than twice.

Constraints: 2 ≤ s.length ≤ 100, `s` has lowercase English letters.""", maximumLengthSubstring,
 [["bcbbbcba"], ["aaaa"], ["abcabc"], ["ab"], ["zzzzzz"]] + [[word(ri(2, 100), R.choice(["ab", "abc", "abcdef"]))] for _ in range(5)])

# ---------------- 3095 / 3097 Shortest Subarray With OR at Least K ----------------
def minimumSubarrayLength(nums, k):
    best = None; cur = {}   # OR value -> latest start index giving it, for subarrays ending at r
    for r, x in enumerate(nums):
        nxt = {x: r}
        for v, st in cur.items():
            w = v | x
            if nxt.get(w, -1) < st: nxt[w] = st
        cur = nxt
        for v, st in cur.items():
            if v >= k and (best is None or r - st + 1 < best): best = r - st + 1
    return -1 if best is None else best
def msub_b(nums, k):
    n = len(nums); best = -1
    for i in range(n):
        v = 0
        for j in range(i, n):
            v |= nums[j]
            if v >= k:
                if best == -1 or j - i + 1 < best: best = j - i + 1
                break
    return best
check(minimumSubarrayLength, msub_b, lambda: [arr(ri(1, 10), 0, 20), ri(0, 40)], 500)
MSUB_TXT = """Return the length of the shortest non-empty subarray of `nums` whose bitwise OR is at least `k`, or -1 if no such subarray exists.

"""
P(3095, "minimumSubarrayLength", [["nums", "number[]"], ["k", "number"]], "number", MSUB_TXT +
"""Constraints: 1 ≤ nums.length ≤ 50, 0 ≤ nums[i] ≤ 50, 0 ≤ k < 64.""", minimumSubarrayLength,
 [[[1, 2, 3], 2], [[2, 1, 8], 10], [[1, 2], 0], [[0, 0, 0], 1], [[1, 2, 4], 7], [[50], 50]]
 + [[arr(ri(1, 50), 0, 50), ri(0, 63)] for _ in range(5)])
P(3097, "minimumSubarrayLength", [["nums", "number[]"], ["k", "number"]], "number", MSUB_TXT +
"""Aim for O(n log(max)).

Constraints: 1 ≤ nums.length ≤ 1200, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", minimumSubarrayLength,
 [[[1, 2, 3], 2], [[2, 1, 8], 10], [[1, 2], 0], [[0, 0, 0], 1], [[1, 2, 4, 8, 16], 31]]
 + [[arr(ri(1, 60), 0, 64), ri(0, 127)] for _ in range(4)]
 + [[[1 << R.randrange(30) for _ in range(1200)], 2**30 - 1], [[1 << R.randrange(29) for _ in range(1200)], 10**9],
    [arr(1000, 0, 1000), 1023]])

# ---------------- 3132 Find the Integer Added to Array II ----------------
def minimumAddedInteger(nums1, nums2):
    a, b = sorted(nums1), sorted(nums2); best = None
    for i in range(3):
        x = b[0] - a[i]; j = 0; skip = 0
        for v in a:
            if j < len(b) and v + x == b[j]: j += 1
            else: skip += 1
        if j == len(b) and skip == 2 and (best is None or x < best): best = x
    return best
def mai_b(nums1, nums2):
    n = len(nums1); t = sorted(nums2); res = []
    for i in range(n):
        for j in range(i + 1, n):
            rest = sorted(nums1[k] for k in range(n) if k != i and k != j)
            x = t[0] - rest[0]
            if [v + x for v in rest] == t: res.append(x)
    return min(res)
def mai_gen(n, hi):
    a = arr(n, 0, hi); b = a[:]; R.shuffle(b); b = b[2:]
    x = ri(-min(b), hi - max(b)); b = [v + x for v in b]; return [a, b]
check(minimumAddedInteger, mai_b, lambda: mai_gen(ri(3, 8), 8), 400)
P(3132, "minimumAddedInteger", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums2` was made from `nums1` like this: two elements were removed from `nums1`, an integer `x` (possibly negative) was added to every remaining element, and the result was possibly reordered. Two arrays are considered equal if they contain the same values with the same multiplicities.

Return the minimum integer `x` that could have produced `nums2`. At least one valid `x` always exists.

Constraints: 3 ≤ nums1.length ≤ 200, nums2.length = nums1.length - 2, 0 ≤ nums1[i], nums2[i] ≤ 1000.""", minimumAddedInteger,
 [[[4, 20, 16, 12, 8], [14, 18, 10]], [[3, 5, 5, 3], [7, 7]], [[1, 2, 3], [5]], [[0, 0, 0], [0]], [[9, 1, 5], [1]]]
 + [mai_gen(ri(3, 20), 15) for _ in range(4)] + [mai_gen(200, 1000), mai_gen(200, 20)])

# ---------------- 3134 Find the Median of the Uniqueness Array ----------------
def medianOfUniquenessArray(nums):
    n = len(nums); T = n * (n + 1) // 2; need = (T + 1) // 2
    def atmost(m):
        c = Counter(); l = 0; tot = 0
        for r, x in enumerate(nums):
            c[x] += 1
            while len(c) > m:
                y = nums[l]; c[y] -= 1
                if not c[y]: del c[y]
                l += 1
            tot += r - l + 1
        return tot
    lo, hi = 1, len(set(nums))
    while lo < hi:
        mid = (lo + hi) // 2
        if atmost(mid) >= need: hi = mid
        else: lo = mid + 1
    return lo
def mua_b(nums):
    n = len(nums)
    u = sorted(len(set(nums[i:j])) for i in range(n) for j in range(i + 1, n + 1))
    return u[(len(u) - 1) // 2]
check(medianOfUniquenessArray, mua_b, lambda: [arr(ri(1, 10), 1, 5)], 400)
P(3134, "medianOfUniquenessArray", [["nums", "number[]"]], "number",
"""For every non-empty subarray of `nums`, count its distinct values. Sorting all these counts (one per subarray) in non-decreasing order gives the *uniqueness array* of `nums`.

Return the median of the uniqueness array. If it has an even length, the median is the smaller of the two middle elements.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵.""", medianOfUniquenessArray,
 [[[1, 2, 3]], [[3, 4, 3, 4, 5]], [[4, 3, 5, 4]], [[7]], [[2, 2, 2, 2]]]
 + [[arr(ri(2, 60), 1, R.choice([3, 10, 100]))] for _ in range(4)]
 + [[arr(4000, 1, 10**5)], [arr(4000, 1, 30)]])

# ---------------- 3194 Minimum Average of Smallest and Largest Elements ----------------
def minimumAverage(nums):
    a = sorted(nums); n = len(a)
    return min((a[i] + a[n - 1 - i]) / 2 for i in range(n // 2))
def mavg_b(nums):
    a = list(nums); avgs = []
    while a:
        lo, hi = min(a), max(a); a.remove(lo); a.remove(hi); avgs.append((lo + hi) / 2)
    return min(avgs)
check(minimumAverage, mavg_b, lambda: [arr(2 * ri(1, 6), 1, 50)])
P(3194, "minimumAverage", [["nums", "number[]"]], "number",
"""`nums` has an even number of elements. Repeat until `nums` is empty: remove its smallest element `a` and its largest element `b`, and record the average `(a + b) / 2`.

Return the smallest recorded average.

Constraints: 2 ≤ nums.length ≤ 50, nums.length is even, 1 ≤ nums[i] ≤ 50.""", minimumAverage,
 [[[7, 8, 3, 4, 15, 13, 4, 1]], [[1, 9, 8, 3, 10, 5]], [[1, 2]], [[5, 5, 5, 5]], [[1, 50, 2, 49]]]
 + [[arr(2 * ri(1, 25), 1, 50)] for _ in range(5)], cmp="float")

# ---------------- 3206 / 3208 Alternating Groups ----------------
def numberOfAlternatingGroups(colors, k):
    n = len(colors); ext = colors + colors[:k - 1]; run = 0; res = 0
    for i in range(len(ext)):
        run = run + 1 if i > 0 and ext[i] != ext[i - 1] else 1
        if i >= k - 1 and run >= k: res += 1
    return res
def nag_b(colors, k):
    n = len(colors)
    return sum(1 for s in range(n) if all(colors[(s + t) % n] != colors[(s + t + 1) % n] for t in range(k - 1)))
check(numberOfAlternatingGroups, nag_b, lambda: (lambda n: [arr(n, 0, 1), ri(3, n)])(ri(3, 10)), 400)
def nag3(colors): return numberOfAlternatingGroups(colors, 3)
P(3206, "numberOfAlternatingGroups", [["colors", "number[]"]], "number",
"""Tiles are arranged in a circle; `colors[i]` is the color of tile `i` (0 or 1), and tiles `n - 1` and `0` are neighbors. Three consecutive tiles form an *alternating group* if the middle tile has a different color from both of its neighbors.

Return the number of alternating groups.

Constraints: 3 ≤ colors.length ≤ 100, `colors[i]` is 0 or 1.""", nag3,
 [[[1, 1, 1]], [[0, 1, 0, 0, 1]], [[0, 1, 0, 1]], [[0, 1, 0]], [[1, 0, 1, 0, 1, 0]]]
 + [[arr(ri(3, 100), 0, 1)] for _ in range(5)])
P(3208, "numberOfAlternatingGroups", [["colors", "number[]"], ["k", "number"]], "number",
"""Tiles are arranged in a circle; `colors[i]` is the color of tile `i` (0 or 1), and tiles `n - 1` and `0` are neighbors. A run of `k` consecutive tiles (going around the circle, starting at any tile) is an *alternating group* if every two adjacent tiles in the run have different colors. Note the first and last tiles of the run are not compared with each other.

Return the number of alternating groups, counting one per starting tile.

Constraints: 4 ≤ colors.length ≤ 5500, `colors[i]` is 0 or 1, 3 ≤ k ≤ colors.length.""", numberOfAlternatingGroups,
 [[[0, 1, 0, 1, 0], 3], [[0, 1, 0, 0, 1, 0, 1], 6], [[1, 1, 0, 1], 4], [[0, 1, 0, 1], 4], [[0, 1, 0, 1, 0], 5]]
 + [(lambda n: [arr(n, 0, 1), ri(3, min(n, 6))])(ri(4, 60)) for _ in range(4)]
 + [[[i % 2 for i in range(5500)], 5499], [[i % 2 if R.random() < .999 else 1 - i % 2 for i in range(5500)], 500],
    [arr(5500, 0, 1), 3]])

# ---------------- 3239 / 3240 Binary Grid Palindromic ----------------
def minFlips1(grid):
    m, n = len(grid), len(grid[0])
    rows = sum(grid[i][j] != grid[i][n - 1 - j] for i in range(m) for j in range(n // 2))
    cols = sum(grid[i][j] != grid[m - 1 - i][j] for j in range(n) for i in range(m // 2))
    return min(rows, cols)
def mf1_b(grid):
    m, n = len(grid), len(grid[0]); best = None
    for bits in range(1 << (m * n)):
        g = [[bits >> (i * n + j) & 1 for j in range(n)] for i in range(m)]
        if all(r == r[::-1] for r in g) or all(list(c) == list(c)[::-1] for c in zip(*g)):
            d = sum(g[i][j] != grid[i][j] for i in range(m) for j in range(n))
            best = d if best is None else min(best, d)
    return best
def mf_gen():
    m = ri(1, 3); n = ri(1, 12 // m if m > 1 else 6)
    n = min(n, 4)
    return [grid(m, n, 0, 1)]
check(minFlips1, mf1_b, mf_gen, 150)
P(3239, "minFlips", [["grid", "number[][]"]], "number",
"""`grid` is an `m × n` binary matrix. A row or column is *palindromic* if it reads the same forwards and backwards. Flipping a cell turns 0 into 1 or 1 into 0.

Return the minimum number of flips needed so that either every row is palindromic, or every column is palindromic.

Constraints: 1 ≤ m · n ≤ 4000, `grid[i][j]` is 0 or 1.""", minFlips1,
 [[[[1, 0, 0], [0, 0, 0], [0, 0, 1]]], [[[0, 1], [0, 1], [0, 0]]], [[[1], [0]]], [[[1]]], [[[1, 0, 1, 0]]]]
 + [[grid(ri(1, 10), ri(1, 10), 0, 1)] for _ in range(4)] + [[grid(50, 80, 0, 1)], [grid(4000, 1, 0, 1)]])

def minFlips2(grid):
    m, n = len(grid), len(grid[0]); ans = 0
    for i in range(m // 2):
        for j in range(n // 2):
            c = grid[i][j] + grid[i][n - 1 - j] + grid[m - 1 - i][j] + grid[m - 1 - i][n - 1 - j]
            ans += min(c, 4 - c)
    diff = ones = 0
    pairs = []
    if m % 2: pairs += [(grid[m // 2][j], grid[m // 2][n - 1 - j]) for j in range(n // 2)]
    if n % 2: pairs += [(grid[i][n // 2], grid[m - 1 - i][n // 2]) for i in range(m // 2)]
    for a, b in pairs:
        if a != b: diff += 1
        elif a: ones += 2
    if m % 2 and n % 2: ans += grid[m // 2][n // 2]
    return ans + (diff if diff else ones % 4)
def mf2_b(grid):
    m, n = len(grid), len(grid[0]); best = None
    for bits in range(1 << (m * n)):
        g = [[bits >> (i * n + j) & 1 for j in range(n)] for i in range(m)]
        if bin(bits).count("1") % 4 == 0 and all(r == r[::-1] for r in g) and all(list(c) == list(c)[::-1] for c in zip(*g)):
            d = sum(g[i][j] != grid[i][j] for i in range(m) for j in range(n))
            best = d if best is None else min(best, d)
    return best
def mf2_gen():
    m = ri(1, 4); n = ri(1, max(1, 12 // m)); n = min(n, 6)
    return [grid(m, n, 0, 1)]
check(minFlips2, mf2_b, mf2_gen, 250)
P(3240, "minFlips", [["grid", "number[][]"]], "number",
"""`grid` is an `m × n` binary matrix. A row or column is *palindromic* if it reads the same forwards and backwards. Flipping a cell turns 0 into 1 or 1 into 0.

Return the minimum number of flips needed so that every row **and** every column is palindromic, and the total number of 1s in the grid is divisible by 4.

Constraints: 1 ≤ m · n ≤ 4000, `grid[i][j]` is 0 or 1.""", minFlips2,
 [[[[1, 0, 0], [0, 1, 0], [0, 0, 1]]], [[[0, 1], [0, 1], [0, 0]]], [[[1], [1]]], [[[1]]], [[[0, 1, 1, 0]]], [[[1, 1, 0, 1, 1]]]]
 + [[grid(ri(1, 10), ri(1, 10), 0, 1)] for _ in range(4)] + [[grid(51, 77, 0, 1)], [grid(1, 3999, 0, 1)]])

# ---------------- 3254 / 3255 Find the Power of K-Size Subarrays ----------------
def resultsArray(nums, k):
    run = 0; out = []
    for i, x in enumerate(nums):
        run = run + 1 if i > 0 and x == nums[i - 1] + 1 else 1
        if i >= k - 1: out.append(x if run >= k else -1)
    return out
def rsa_b(nums, k):
    out = []
    for i in range(len(nums) - k + 1):
        w = nums[i:i + k]
        out.append(w[-1] if all(w[t + 1] == w[t] + 1 for t in range(k - 1)) else -1)
    return out
def rsa_gen(n, hi):
    a = []; v = ri(1, hi)
    for _ in range(n):
        v = v + 1 if R.random() < .7 and v < hi else ri(1, hi); a.append(v)
    return [a, ri(1, n)]
check(resultsArray, rsa_b, lambda: rsa_gen(ri(1, 10), 8), 400)
RSA_TXT = """The *power* of an array is its maximum element if its elements are consecutive integers in ascending order (each one is exactly 1 more than the previous), and -1 otherwise.

Return an array whose `i`-th element is the power of the subarray `nums[i..i + k - 1]`, for every `i` from 0 to `n - k`.

"""
P(3254, "resultsArray", [["nums", "number[]"], ["k", "number"]], "number[]", RSA_TXT +
"""Constraints: 1 ≤ n = nums.length ≤ 500, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ n.""", resultsArray,
 [[[1, 2, 3, 4, 3, 2, 5], 3], [[2, 2, 2, 2, 2], 4], [[3, 2, 3, 2, 3, 2], 2], [[9], 1], [[4, 5, 6], 3]]
 + [rsa_gen(ri(5, 100), 20) for _ in range(4)] + [rsa_gen(500, 10**5)])
P(3255, "resultsArray", [["nums", "number[]"], ["k", "number"]], "number[]", RSA_TXT +
"""Aim for O(n).

Constraints: 1 ≤ n = nums.length ≤ 1200, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ n.""", resultsArray,
 [[[1, 2, 3, 4, 3, 2, 5], 3], [[2, 2, 2, 2, 2], 4], [[3, 2, 3, 2, 3, 2], 2], [[9], 1], [[4, 5, 6], 3]]
 + [rsa_gen(ri(5, 100), 20) for _ in range(3)]
 + [[list(range(1, 1201)), 500], (lambda a: [a, 300])(rsa_gen(1200, 10**6)[0]), (lambda a: [a, 3])(rsa_gen(1200, 50)[0])])

# ---------------- 3258 Count Substrings That Satisfy K-Constraint I ----------------
def countKConstraintSubstrings(s, k):
    c = [0, 0]; l = 0; res = 0
    for r, ch in enumerate(s):
        c[int(ch)] += 1
        while c[0] > k and c[1] > k: c[int(s[l])] -= 1; l += 1
        res += r - l + 1
    return res
def ckc_b(s, k):
    n = len(s)
    return sum(1 for i in range(n) for j in range(i + 1, n + 1) if s[i:j].count("0") <= k or s[i:j].count("1") <= k)
check(countKConstraintSubstrings, ckc_b, lambda: (lambda n: [word(n, "01"), ri(1, n)])(ri(1, 12)))
P(3258, "countKConstraintSubstrings", [["s", "string"], ["k", "number"]], "number",
"""A binary string satisfies the *k-constraint* if it has at most `k` zeros, or at most `k` ones (or both). Return the number of non-empty substrings of `s` that satisfy the k-constraint.

Constraints: 1 ≤ s.length ≤ 50, `s` contains only `'0'` and `'1'`, 1 ≤ k ≤ s.length.""", countKConstraintSubstrings,
 [["10101", 1], ["1010101", 2], ["11111", 1], ["0", 1], ["0011", 1]]
 + [(lambda n: [word(n, "01"), ri(1, max(1, n // 3))])(ri(2, 50)) for _ in range(5)])

# ---------------- 3297 / 3298 Count Substrings That Can Be Rearranged to Contain a String ----------------
def validSubstringCount(word1, word2):
    need = [0] * 26
    for ch in word2: need[ord(ch) - 97] += 1
    missing = sum(1 for v in need if v > 0)
    w = [ord(ch) - 97 for ch in word1]; n = len(w); r = 0; res = 0
    for l in range(n):
        while r < n and missing:
            x = w[r]; need[x] -= 1
            if need[x] == 0: missing -= 1
            r += 1
        if missing: break
        res += n - r + 1
        x = w[l]
        if need[x] == 0: missing += 1
        need[x] += 1
    return res
def vsc_b(word1, word2):
    n = len(word1); c2 = Counter(word2)
    return sum(1 for i in range(n) for j in range(i + 1, n + 1) if not (c2 - Counter(word1[i:j])))
check(validSubstringCount, vsc_b, lambda: [word(ri(1, 12), "abc"), word(ri(1, 3), "abc")], 400)
VSC_TXT = """A string `x` is *valid* if its characters can be rearranged so that `word2` is a prefix of the result; in other words, `x` contains every letter at least as many times as `word2` does.

Return the number of non-empty substrings of `word1` that are valid.

"""
P(3297, "validSubstringCount", [["word1", "string"], ["word2", "string"]], "number", VSC_TXT +
"""Constraints: 1 ≤ word1.length ≤ 5000, 1 ≤ word2.length ≤ 1000, both strings have lowercase English letters.""", validSubstringCount,
 [["bcca", "abc"], ["abcabc", "abc"], ["abcabc", "aaabc"], ["a", "a"], ["a", "b"], ["aaaa", "aa"]]
 + [[word(ri(5, 80), "abc"), word(ri(1, 4), "abc")] for _ in range(4)]
 + [[word(5000, "abcde"), word(1000, "abcde")], [word(5000, AZ), "xyz"]])
P(3298, "validSubstringCount", [["word1", "string"], ["word2", "string"]], "number", VSC_TXT +
"""Aim for O(n) time with a sliding window.

Constraints: 1 ≤ word1.length ≤ 1.2·10⁴, 1 ≤ word2.length ≤ 1500, both strings have lowercase English letters.""", validSubstringCount,
 [["bcca", "abc"], ["abcabc", "abc"], ["abcabc", "aaabc"], ["a", "a"], ["zz", "zzz"], ["aaaa", "aa"]]
 + [[word(ri(5, 80), "abc"), word(ri(1, 4), "abc")] for _ in range(3)]
 + [[word(12000, "abcde"), word(1500, "abcde")], [word(12000, AZ), "qq"], ["a" * 10000, "a"]])

# ---------------- 3305 / 3306 Count of Substrings Containing Every Vowel and K Consonants ----------------
def countOfSubstrings(word, k):
    V = "aeiou"
    def atleast(k):
        cv = Counter(); cons = 0; l = 0; res = 0
        for ch in word:
            if ch in V: cv[ch] += 1
            else: cons += 1
            while len(cv) == 5 and cons >= k:
                c = word[l]
                if c in V:
                    cv[c] -= 1
                    if not cv[c]: del cv[c]
                else: cons -= 1
                l += 1
            res += l
        return res
    return atleast(k) - atleast(k + 1)
def cos_b(word, k):
    n = len(word); r = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = word[i:j]
            if set("aeiou") <= set(t) and sum(c not in "aeiou" for c in t) == k: r += 1
    return r
check(countOfSubstrings, cos_b, lambda: (lambda n: [word(n, "aeioubx"), ri(0, n - 5)])(ri(5, 14)), 400)
COS_TXT = """Return the number of substrings of `word` that contain each of the vowels `a`, `e`, `i`, `o`, `u` at least once and contain exactly `k` consonants (letters that are not vowels).

"""
P(3305, "countOfSubstrings", [["word", "string"], ["k", "number"]], "number", COS_TXT +
"""Constraints: 5 ≤ word.length ≤ 250, `word` has lowercase English letters, 0 ≤ k ≤ word.length - 5.""", countOfSubstrings,
 [["aeioqq", 1], ["aeiou", 0], ["ieaouqqieaouqq", 1], ["uoiea", 1], ["xaeioux", 2]]
 + [(lambda n: [word(n, "aeiouxyz"), ri(0, 4)])(ri(5, 250)) for _ in range(5)])
P(3306, "countOfSubstrings", [["word", "string"], ["k", "number"]], "number", COS_TXT +
"""Aim for O(n) with a sliding window.

Constraints: 5 ≤ word.length ≤ 1.1·10⁴, `word` has lowercase English letters, 0 ≤ k ≤ word.length - 5.""", countOfSubstrings,
 [["aeioqq", 1], ["aeiou", 0], ["ieaouqqieaouqq", 1], ["uoiea", 1], ["xaeioux", 2]]
 + [(lambda n: [word(n, "aeiouxyz"), ri(0, 4)])(ri(5, 200)) for _ in range(3)]
 + [[word(11000, "aeioubc"), 3], [word(11000, "aeiou"), 0], [word(11000, "aeiouxyzw"), 100]])

dump(__file__)

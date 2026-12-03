from pk import *
from functools import lru_cache
from itertools import product, combinations
from fractions import Fraction
from math import isqrt

# ---------------- 894 All Possible Full Binary Trees ----------------
def fbt(n):
    @lru_cache(None)
    def go(k):
        if k == 1: return [(0,)]
        res = []
        for a in range(1, k - 1, 2):
            for L in go(a):
                for Rr in go(k - 1 - a):
                    res.append((2,) + L + Rr)
        return res
    return [list(t) for t in go(n)] if n % 2 else []
P(894, "allPossibleFBT", [["n", "number"]], "number[][]",
"""A full binary tree is one where every node has either 0 or 2 children. Consider every structurally different full binary tree with exactly `n` nodes.

Describe each tree by its preorder traversal where each node is written as its number of children (`0` or `2`): root first, then the left subtree, then the right subtree. For example, a root with two leaf children is `[2, 0, 0]`. Return the descriptions of all such trees, in any order (an empty list if there are none).

Constraints: 1 ≤ n ≤ 13.""", fbt, [[7], [3], [1], [2], [5], [9], [11], [13], [8]], cmp="sorted")

# ---------------- 3579 Minimum Steps to Convert String with Operations ----------------
def conv(w1, w2):
    n = len(w1)
    def f(s, t):
        c = {}; mis = 0
        for a, b in zip(s, t):
            if a != b: mis += 1; c[(a, b)] = c.get((a, b), 0) + 1
        sw = 0
        for (a, b), v in c.items():
            if a < b: sw += min(v, c.get((b, a), 0))
        return mis - sw
    INF = float("inf"); d = [0] + [INF] * n
    for i in range(1, n + 1):
        for j in range(i):
            s, t = w1[j:i], w2[j:i]
            d[i] = min(d[i], d[j] + min(f(s, t), 1 + f(s[::-1], t)))
    return d[n]
P(3579, "minOperations", [["word1", "string"], ["word2", "string"]], "number",
"""`word1` and `word2` have the same length; you want to turn `word1` into `word2`.

First cut `word1` into one or more contiguous pieces. Inside each piece you may use three kinds of operation, each costing 1:
- **replace** one character with any lowercase letter;
- **swap** two characters of the piece;
- **reverse** the whole piece.

Within a piece, every index may take part in at most one replace, at most one swap and at most one reverse. Return the smallest total number of operations.

Constraints: 1 ≤ word1.length = word2.length ≤ 60, lowercase letters.""", conv,
 [["abcdf", "dacbe"], ["abceded", "baecfef"], ["abcdef", "fedabc"], ["a", "a"], ["ab", "ba"], ["abc", "xyz"]] +
 [(lambda n: [word(n, "abc"), word(n, "abc")])(ri(8, 40)) for _ in range(3)] +
 [(lambda n: [word(n, "abcd"), word(n, "abcd")])(60) for _ in range(2)])

# ---------------- 3693 Climbing Stairs II ----------------
def stairs2(n, costs):
    d = [0] + [float("inf")] * n
    for j in range(1, n + 1):
        for k in (1, 2, 3):
            if j - k >= 0: d[j] = min(d[j], d[j - k] + costs[j - 1] + k * k)
    return d[n]
def stairs2_b(n, costs):
    @lru_cache(None)
    def go(i):
        if i == n: return 0
        return min(costs[j - 1] + (j - i) ** 2 + go(j) for j in range(i + 1, min(n, i + 3) + 1))
    return go(0)
check(stairs2, stairs2_b, lambda: (lambda n: [n, arr(n, 1, 20)])(ri(1, 9)))
P(3693, "climbStairs", [["n", "number"], ["costs", "number[]"]], "number",
"""A staircase has steps `0..n` and you start on step 0 with cost 0. `costs` has length `n`, and `costs[i - 1]` is the cost of landing on step `i`.

From step `i` you can jump to step `i + 1`, `i + 2` or `i + 3`. Jumping from `i` to `j` costs `costs[j - 1] + (j - i)²`. Return the minimum total cost to reach step `n`.

Constraints: 1 ≤ n = costs.length ≤ 10⁵, 1 ≤ costs[i] ≤ 10⁴.""", stairs2,
 [[4, [1, 2, 3, 4]], [4, [5, 1, 6, 2]], [3, [9, 8, 3]], [1, [10000]], [2, [1, 1]]] +
 [(lambda n: [n, arr(n, 1, 10000)])(ri(5, 50)) for _ in range(3)] + [[5000, arr(5000, 1, 10000)]])

# ---------------- 3757 Number of Effective Subsequences ----------------
def effective(nums):
    n = len(nums); tot = 0
    for x in nums: tot |= x
    bits = [b for b in range(tot.bit_length()) if tot >> b & 1]
    k = len(bits)
    cnt = {}
    for x in nums:
        m = 0
        for i, b in enumerate(bits):
            if x >> b & 1: m |= 1 << i
        cnt[m] = cnt.get(m, 0) + 1
    # sub[m] = number of elements whose bit-set is a subset of m
    sub = [0] * (1 << k)
    for m, c in cnt.items(): sub[m] += c
    for i in range(k):
        for m in range(1 << k):
            if m >> i & 1: sub[m] += sub[m ^ (1 << i)]
    full = (1 << k) - 1; pw = [1] * (n + 1)
    for i in range(n): pw[i + 1] = pw[i] * 2 % MOD
    ans = 0
    for T in range(1, 1 << k):
        u = n - sub[full ^ T]          # elements touching some bit of T: all must be removed
        term = pw[n - u]
        ans += term if bin(T).count("1") % 2 else -term
    return ans % MOD
def effective_b(nums):
    n = len(nums); tot = 0
    for x in nums: tot |= x
    c = 0
    for m in range(1, 1 << n):
        rest = 0
        for i in range(n):
            if not m >> i & 1: rest |= nums[i]
        c += rest < tot
    return c % MOD
check(effective, effective_b, lambda: [arr(ri(1, 9), 1, 15)])
P(3757, "countEffective", [["nums", "number[]"]], "number",
"""The strength of an array is the bitwise OR of its elements (the OR of an empty array is 0).

Choosing a non-empty set of indices of `nums` and deleting those elements is called *effective* if the strength of the remaining elements is strictly smaller than the strength of `nums`. Return the number of effective choices of indices, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 4095.""", effective,
 [[[1, 2, 3]], [[7, 4, 6]], [[8, 8]], [[2, 2, 1]], [[1]], [[5, 3]]] +
 [[arr(ri(5, 40), 1, 63)] for _ in range(3)] + [[arr(2000, 1, 4095)], [arr(2000, 1, 255)]])

# ---------------- 3797 Count Routes to Climb a Rectangular Grid ----------------
def routes(grid, d):
    n, m = len(grid), len(grid[0])
    def windowsum(vals, w, r):
        pre = [0]
        for v in vals: pre.append((pre[-1] + v) % MOD)
        out = []
        for c in range(m):
            lo, hi = max(0, c - w), min(m - 1, c + w)
            out.append((pre[hi + 1] - pre[lo]) % MOD if grid[r][c] == "." else 0)
        return out
    A = [1 if ch == "." else 0 for ch in grid[n - 1]]
    for r in range(n - 1, -1, -1):
        if r < n - 1:
            A = windowsum(tot, isqrt(d * d - 1), r)
        S = windowsum(A, d, r)
        B = [(S[c] - A[c]) % MOD if grid[r][c] == "." else 0 for c in range(m)]
        tot = [(A[c] + B[c]) % MOD for c in range(m)]
    return sum(tot) % MOD
def routes_b(grid, d):
    n, m = len(grid), len(grid[0])
    def go(r, c, last_same):
        cnt = 1 if r == 0 else 0
        for r2 in (r, r - 1):
            if r2 < 0 or (r2 == r and last_same): continue
            for c2 in range(m):
                if grid[r2][c2] != "." or (r2 == r and c2 == c): continue
                if (r - r2) ** 2 + (c - c2) ** 2 <= d * d: cnt += go(r2, c2, r2 == r)
        return cnt
    return sum(go(n - 1, c, False) for c in range(m) if grid[n - 1][c] == ".") % MOD
check(routes, routes_b, lambda: [(lambda r, c: ["".join(R.choice("...#") for _ in range(c)) for _ in range(r)])(ri(1, 4), ri(1, 4)), ri(1, 4)])
P(3797, "numberOfRoutes", [["grid", "string[]"], ["d", "number"]], "number",
"""`grid` has `n` rows of length `m`; `'.'` is a free cell and `'#'` is blocked. A route is a sequence of free cells that starts anywhere in the bottom row (row `n - 1`) and ends in the top row (row 0).

Each move goes to a different free cell at Euclidean distance at most `d`, and either stays in the same row or goes up exactly one row. Two consecutive moves may not both stay in the same row. (If `n = 1`, a single cell is already a route.)

Return the number of different routes, modulo 10⁹ + 7.

Constraints: 1 ≤ n, m ≤ 120, 1 ≤ d ≤ 120.""", routes,
 [[["..", "#."], 1], [["..", "#."], 2], [["#"], 7], [[".."], 1], [["...", "...", "..."], 1], [[".#.", "...", "#.."], 2]] +
 [[(lambda r, c: ["".join(R.choice("...#") for _ in range(c)) for _ in range(r)])(ri(3, 10), ri(3, 10)), ri(1, 5)] for _ in range(3)] +
 [[(lambda r, c: ["".join(R.choice("....#") for _ in range(c)) for _ in range(r)])(120, 120), 7],
  [["." * 100] * 100, 100]])

# ---------------- 3801 Minimum Cost to Merge Sorted Lists ----------------
def mergecost(lists):
    k = len(lists); F = 1 << k
    ln = [0] * F; med = [0] * F
    for mask in range(1, F):
        vals = sorted(v for i in range(k) if mask >> i & 1 for v in lists[i])
        ln[mask] = len(vals); med[mask] = vals[(len(vals) - 1) // 2]
    dp = [0] * F
    for mask in range(1, F):
        if mask & (mask - 1) == 0: continue
        best = None; low = mask & -mask; a = (mask - 1) & mask
        while a:
            if a & low:
                b = mask ^ a
                if b:
                    v = dp[a] + dp[b] + abs(med[a] - med[b])
                    if best is None or v < best: best = v
            a = (a - 1) & mask
        dp[mask] = best + ln[mask]
    return dp[F - 1]
def mergecost_b(lists):
    def go(ls):
        if len(ls) == 1: return 0
        best = None
        for i, j in combinations(range(len(ls)), 2):
            a, b = ls[i], ls[j]
            c = len(a) + len(b) + abs(a[(len(a) - 1) // 2] - b[(len(b) - 1) // 2])
            rest = [ls[t] for t in range(len(ls)) if t not in (i, j)] + [sorted(a + b)]
            v = c + go(rest)
            if best is None or v < best: best = v
        return best
    return go([list(x) for x in lists])
check(mergecost, mergecost_b, lambda: [[sorted(arr(ri(1, 3), -9, 9)) for _ in range(ri(2, 5))]], 150)
P(3801, "minMergeCost", [["lists", "number[][]"]], "number",
"""Each `lists[i]` is a non-empty list sorted in non-decreasing order. Repeatedly pick two different lists `a` and `b`, remove them and put back their merged sorted list, until one list remains.

Merging `a` and `b` costs `len(a) + len(b) + |median(a) − median(b)|`, where the median of a sorted list is its middle element, or the left of the two middle elements when the length is even. Return the minimum total cost.

Constraints: 2 ≤ lists.length ≤ 10, 1 ≤ lists[i].length, total length ≤ 400, −10⁹ ≤ lists[i][j] ≤ 10⁹.""", mergecost,
 [[[[1, 3, 5], [2, 4], [6, 7, 8]]], [[[1, 1, 5], [1, 4, 7, 8]]], [[[1], [3]]], [[[1], [1]]]] +
 [[[sorted(arr(ri(1, 6), -50, 50)) for _ in range(ri(3, 6))]] for _ in range(3)] +
 [[[sorted(arr(40, -10**9, 10**9)) for _ in range(10)]], [[sorted(arr(ri(1, 60), 0, 100)) for _ in range(9)]]])

# ---------------- 3830 Longest Alternating Subarray After Removing At Most One Element ----------------
def altrem(a):
    n = len(a)
    up = [1] * n; dn = [1] * n            # ending at i: last step '<' (up) or '>' (dn); 1 = just a[i]
    for i in range(1, n):
        if a[i - 1] < a[i]: up[i] = dn[i - 1] + 1
        elif a[i - 1] > a[i]: dn[i] = up[i - 1] + 1
    sup = [1] * n; sdn = [1] * n          # starting at i: first step '<' (sup) or '>' (sdn)
    for i in range(n - 2, -1, -1):
        if a[i] < a[i + 1]: sup[i] = sdn[i + 1] + 1
        elif a[i] > a[i + 1]: sdn[i] = sup[i + 1] + 1
    best = max(max(up), max(dn))
    for r in range(1, n - 1):
        x, y = a[r - 1], a[r + 1]
        if x < y: best = max(best, max(1, dn[r - 1]) + max(1, sdn[r + 1]))
        elif x > y: best = max(best, max(1, up[r - 1]) + max(1, sup[r + 1]))
    return best
def altrem_b(a):
    def longest(b):
        best = 1
        for i in range(len(b)):
            j = i
            while j + 1 < len(b):
                if b[j] == b[j + 1]: break
                if j > i and (b[j - 1] < b[j]) == (b[j] < b[j + 1]): break
                j += 1
            best = max(best, j - i + 1)
        return best
    return max([longest(a)] + [longest(a[:r] + a[r + 1:]) for r in range(len(a))])
check(altrem, altrem_b, lambda: [arr(ri(2, 9), 1, 4)], 400)
P(3830, "longestAlternating", [["nums", "number[]"]], "number",
"""A subarray is *alternating* if the comparisons between its neighbouring elements alternate between strictly less and strictly greater (starting with either). A single element is alternating.

You may first delete at most one element of `nums`. Then pick an alternating subarray of the resulting array. Return the greatest possible length.

Constraints: 2 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵.""", altrem,
 [[[2, 1, 3, 2]], [[3, 2, 1, 2, 3, 2, 1]], [[100000, 100000]], [[1, 2]], [[5, 5, 5, 5]], [[1, 3, 2, 2, 4, 3]]] +
 [[arr(ri(10, 40), 1, 5)] for _ in range(3)] + [[arr(6000, 1, 3)], [[1 + (i % 2) * 2 for i in range(4000)]]])

# ---------------- 3836 Maximum Score Using Exactly K Pairs ----------------
def kpairs(a, b, k):
    n, m = len(a), len(b); NEG = float("-inf")
    prev = [[0] * (m + 1) for _ in range(n + 1)]   # t = 0
    for t in range(1, k + 1):
        cur = [[NEG] * (m + 1) for _ in range(n + 1)]
        for i in range(1, n + 1):
            ci, pi, ai = cur[i], prev[i - 1], a[i - 1]
            cim = cur[i - 1]
            for j in range(1, m + 1):
                v = cim[j]
                if ci[j - 1] > v: v = ci[j - 1]
                w = pi[j - 1] + ai * b[j - 1]
                ci[j] = v if v > w else w
        prev = cur
    return prev[n][m]
def kpairs_b(a, b, k):
    best = None
    for I in combinations(range(len(a)), k):
        for J in combinations(range(len(b)), k):
            s = sum(a[i] * b[j] for i, j in zip(I, J))
            if best is None or s > best: best = s
    return best
check(kpairs, kpairs_b, lambda: (lambda n, m: [arr(n, -5, 5), arr(m, -5, 5), ri(1, min(n, m))])(ri(1, 5), ri(1, 5)))
P(3836, "maxScore", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number",
"""Choose exactly `k` index pairs `(i₁, j₁), …, (i_k, j_k)` with `i₁ < i₂ < … < i_k` (indices of `nums1`) and `j₁ < j₂ < … < j_k` (indices of `nums2`). Each pair scores `nums1[i] * nums2[j]`. Return the largest possible total score.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 40, −10⁶ ≤ values ≤ 10⁶, 1 ≤ k ≤ min(n, m).""", kpairs,
 [[[1, 3, 2], [4, 5, 1], 2], [[-2, 0, 5], [-3, 4, -1, 2], 2], [[-3, -2], [1, 2], 2], [[7], [-3], 1]] +
 [(lambda n, m: [arr(n, -20, 20), arr(m, -20, 20), ri(1, min(n, m))])(ri(3, 12), ri(3, 12)) for _ in range(3)] +
 [[arr(40, -10**6, 10**6), arr(40, -10**6, 10**6), 13], [arr(35, -10**6, 10**6), arr(30, -10**6, 10**6), 30]])

# ---------------- 3840 House Robber V ----------------
def rob5(nums, colors):
    n = len(nums); d = [0] * (n + 1)
    for i in range(1, n + 1):
        x = nums[i - 1]
        best = d[i - 1]
        best = max(best, x + (d[i - 2] if i >= 2 else 0))
        if i >= 2 and colors[i - 1] != colors[i - 2]: best = max(best, x + d[i - 1])
        d[i] = best
    return d[n]
def rob5_b(nums, colors):
    n = len(nums); best = 0
    for m in range(1 << n):
        if any(m >> i & 1 and m >> (i + 1) & 1 and colors[i] == colors[i + 1] for i in range(n - 1)): continue
        best = max(best, sum(nums[i] for i in range(n) if m >> i & 1))
    return best
check(rob5, rob5_b, lambda: (lambda n: [arr(n, 1, 9), arr(n, 1, 2)])(ri(1, 10)))
P(3840, "rob", [["nums", "number[]"], ["colors", "number[]"]], "number",
"""Houses stand in a row; house `i` holds `nums[i]` money and has colour code `colors[i]`. You may rob any set of houses, except that two **adjacent** houses with the **same** colour cannot both be robbed (adjacent houses of different colours are fine). Return the most money you can take.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ nums[i], colors[i] ≤ 10⁵.""", rob5,
 [[[1, 4, 3, 5], [1, 1, 2, 2]], [[3, 1, 2, 4], [2, 3, 2, 2]], [[10, 1, 3, 9], [1, 1, 1, 2]], [[5], [1]], [[2, 2], [1, 2]], [[2, 3], [7, 7]]] +
 [(lambda n: [arr(n, 1, 100), arr(n, 1, 3)])(ri(10, 40)) for _ in range(3)] + [[arr(2500, 1, 100000), arr(2500, 1, 2)]])

# ---------------- 3844 Longest Almost-Palindromic Substring ----------------
def almostpal(s):
    n = len(s); best = 2
    def run(l, r, used):
        while l >= 0 and r < n:
            if s[l] == s[r]: l -= 1; r += 1; continue
            if used: break
            return max(run(l - 1, r, True), run(l, r + 1, True))
        length = r - l - 1
        if not used and (l >= 0 or r < n): length += 1   # add one outside char to delete
        return length
    for c in range(n):
        best = max(best, run(c - 1, c + 1, False), run(c, c + 1, False))
    return best
def almostpal_b(s):
    n = len(s); best = 0
    for i in range(n):
        for j in range(i + 2, n + 1):
            t = s[i:j]
            if any((t[:k] + t[k + 1:]) == (t[:k] + t[k + 1:])[::-1] for k in range(len(t))): best = max(best, j - i)
    return best
check(almostpal, almostpal_b, lambda: [word(ri(2, 10), R.choice(["ab", "abc"]))], 500)
P(3844, "almostPalindromic", [["s", "string"]], "number",
"""A string is *almost-palindromic* if deleting exactly one of its characters leaves a palindrome. Return the length of the longest almost-palindromic substring of `s`.

Constraints: 2 ≤ s.length ≤ 800, lowercase letters.""", almostpal,
 [["abca"], ["abba"], ["zzabba"], ["ab"], ["abcde"], ["aaaa"]] +
 [[word(ri(10, 40), "ab")] for _ in range(3)] + [[word(800, "ab")], [word(800, "abc")], ["a" * 400 + "b" + "a" * 399]])

# ---------------- 3850 Count Sequences to K ----------------
def seqk(nums, k):
    E = {1: (0, 0, 0), 2: (1, 0, 0), 3: (0, 1, 0), 4: (2, 0, 0), 5: (0, 0, 1), 6: (1, 1, 0)}
    t = [0, 0, 0]
    for i, p in enumerate((2, 3, 5)):
        while k % p == 0: k //= p; t[i] += 1
    if k != 1: return 0
    st = {(0, 0, 0): 1}
    for x in nums:
        e = E[x]; nx = {}
        for s, c in st.items():
            for sg in (0, 1, -1):
                key = (s[0] + sg * e[0], s[1] + sg * e[1], s[2] + sg * e[2])
                nx[key] = nx.get(key, 0) + c
        st = nx
    return st.get(tuple(t), 0)
def seqk_b(nums, k):
    c = 0
    for ch in product((0, 1, 2), repeat=len(nums)):
        v = Fraction(1)
        for x, o in zip(nums, ch):
            if o == 1: v *= x
            elif o == 2: v /= x
        c += v == k
    return c
check(seqk, seqk_b, lambda: [arr(ri(1, 7), 1, 6), R.choice([1, 2, 3, 4, 6, 8, 12, 5, 7, 30])])
P(3850, "countSequences", [["nums", "number[]"], ["k", "number"]], "number",
"""Start with `val = 1` and go through `nums` from left to right. At each element you must pick exactly one action: multiply `val` by it, divide `val` by it (exact rational division, no rounding), or leave `val` unchanged.

Return the number of different action sequences whose final `val` is exactly `k`.

Constraints: 1 ≤ nums.length ≤ 19, 1 ≤ nums[i] ≤ 6, 1 ≤ k ≤ 10¹⁵.""", seqk,
 [[[2, 3, 2], 6], [[4, 6, 3], 2], [[1, 5], 1], [[2, 2], 7], [[6], 1]] +
 [[arr(ri(5, 12), 1, 6), R.choice([1, 2, 6, 12, 18, 5, 10])] for _ in range(3)] +
 [[arr(19, 1, 6), 1], [arr(19, 1, 6), 36], [[6] * 19, 6**10], [[2] * 19, 2**19]])

dump(__file__)

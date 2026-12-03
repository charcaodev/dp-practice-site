"""Original practice problems (own statements + own tests), checked by reference solutions.
Output: practice.json  {id: {fn, params:[[name,type]], ret, text, cmp, tests:[[args, expected]]}}"""
import json, random, math, re, bisect, heapq, sys
from functools import lru_cache
from itertools import permutations
sys.setrecursionlimit(10000)
R = random.Random(2026)
MOD = 10**9 + 7
OUT = {}

def P(pid, fn, params, ret, text, ref, cases, cmp="eq", ex=3):
    tests = []
    for args in cases:
        exp = ref(*[json.loads(json.dumps(a)) for a in args])
        tests.append([list(args), exp])
    OUT[pid] = dict(fn=fn, params=params, ret=ret, text=text.strip(), cmp=cmp, ex=ex, tests=tests)

ri = R.randint
def arr(n, lo, hi): return [ri(lo, hi) for _ in range(n)]
def word(n, abc="abc"): return "".join(R.choice(abc) for _ in range(n))

# ---------------- 1D linear ----------------
def climb(n):
    a, b = 1, 1
    for _ in range(n): a, b = b, a + b
    return a
P(70, "climbStairs", [["n", "number"]], "number",
"""You are at the bottom of a staircase with `n` steps. Each move climbs either 1 step or 2 steps. Return how many distinct move sequences take you exactly to the top.

Constraints: 1 ≤ n ≤ 45.""", climb, [[1], [2], [5], [3], [10], [20], [33], [44], [45]])

def rob(nums):
    a = b = 0
    for x in nums: a, b = b, max(b, a + x)
    return b
P(198, "rob", [["nums", "number[]"]], "number",
"""Houses along a street hold `nums[i]` coins each. You may take coins from any set of houses, but never from two neighbouring houses. Return the largest total you can take.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 400.""", rob,
 [[[2, 7, 9, 3, 1]], [[5]], [[1, 2, 3, 1]], [[2, 1, 1, 2]], [[0, 0, 0]]] + [[arr(ri(1, 1000), 0, 400)] for _ in range(8)])

def rob2(nums):
    if len(nums) == 1: return nums[0]
    return max(rob(nums[1:]), rob(nums[:-1]))
P(213, "rob", [["nums", "number[]"]], "number",
"""Same rule as before (never take from two neighbouring houses), but now the houses stand in a circle, so the first and last houses are neighbours too. Return the largest total.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 1000.""", rob2,
 [[[3, 2, 3]], [[1, 2, 3, 1]], [[7]], [[4, 9]], [[2, 3, 2]]] + [[arr(ri(1, 1000), 0, 1000)] for _ in range(8)])

def mincost(cost):
    a = b = 0
    for i in range(2, len(cost) + 1): a, b = b, min(b + cost[i - 1], a + cost[i - 2])
    return b
P(746, "minCostClimbingStairs", [["cost", "number[]"]], "number",
"""Step `i` of a staircase charges `cost[i]` when you stand on it and move on. From a step you can move up 1 or 2 steps. You may start on step 0 or step 1, and the top is just past the last step. Return the cheapest way to reach the top.

Constraints: 2 ≤ cost.length ≤ 1000, 0 ≤ cost[i] ≤ 999.""", mincost,
 [[[10, 15, 20]], [[1, 100, 1, 1, 1, 100, 1, 1, 100, 1]], [[0, 0]], [[5, 1]]] + [[arr(ri(2, 1000), 0, 999)] for _ in range(8)])

def canjump(nums):
    far = 0
    for i, x in enumerate(nums):
        if i > far: return False
        far = max(far, i + x)
    return True
P(55, "canJump", [["nums", "number[]"]], "boolean",
"""You stand on index 0 of `nums`. From index `i` you may jump forward any distance from 1 up to `nums[i]`. Return whether you can reach the last index.

Constraints: 1 ≤ nums.length ≤ 10⁴, 0 ≤ nums[i] ≤ 10⁵.""", canjump,
 [[[2, 3, 1, 1, 4]], [[3, 2, 1, 0, 4]], [[0]], [[0, 1]], [[1, 0, 1]], [[2, 0, 0]]] + [[arr(ri(1, 3000), 0, 3)] for _ in range(8)])

# ---------------- Kadane ----------------
def kad(nums):
    best = cur = nums[0]
    for x in nums[1:]: cur = max(x, cur + x); best = max(best, cur)
    return best
P(53, "maxSubArray", [["nums", "number[]"]], "number",
"""Return the largest sum of any non-empty run of consecutive elements in `nums`.

Constraints: 1 ≤ nums.length ≤ 10⁵, −10⁴ ≤ nums[i] ≤ 10⁴.""", kad,
 [[[-2, 1, -3, 4, -1, 2, 1, -5, 4]], [[1]], [[5, 4, -1, 7, 8]], [[-3, -1, -2]]] + [[arr(ri(1, 3000), -10000, 10000)] for _ in range(5)] + [[arr(8000, -10000, 10000)]])

def mprod(nums):
    hi = lo = best = nums[0]
    for x in nums[1:]:
        c = (x, hi * x, lo * x); hi, lo = max(c), min(c); best = max(best, hi)
    return best
P(152, "maxProduct", [["nums", "number[]"]], "number",
"""Return the largest product of any non-empty run of consecutive elements in `nums`. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ nums.length ≤ 2·10⁴, −10 ≤ nums[i] ≤ 10.""", mprod,
 [[[2, 3, -2, 4]], [[-2, 0, -1]], [[-2]], [[-2, 3, -4]], [[0, 2]]] + [[R.choice([[R.choice([-2, -1, 0, 1, 2, 3]) for _ in range(ri(1, 18))]])] for _ in range(8)])

def circ(nums):
    mx = kad(nums)
    if mx < 0: return mx
    return max(mx, sum(nums) + kad([-x for x in nums]))
P(918, "maxSubarraySumCircular", [["nums", "number[]"]], "number",
"""`nums` is circular: after the last element comes the first again. Return the largest sum of a non-empty run of consecutive elements, where a run may wrap around the end but may use each element at most once.

Constraints: 1 ≤ nums.length ≤ 3·10⁴, −3·10⁴ ≤ nums[i] ≤ 3·10⁴.""", circ,
 [[[1, -2, 3, -2]], [[5, -3, 5]], [[-3, -2, -3]], [[3]], [[8, -1, -1, 8]]] + [[arr(ri(1, 3000), -30000, 30000)] for _ in range(3)] + [[arr(ri(1, 30), -5, 9)] for _ in range(4)])

# ---------------- Grid ----------------
P(62, "uniquePaths", [["m", "number"], ["n", "number"]], "number",
"""A robot starts in the top-left cell of an `m × n` grid and must reach the bottom-right cell, moving only right or down. Return the number of different routes.

Constraints: 1 ≤ m, n ≤ 16.""", lambda m, n: math.comb(m + n - 2, m - 1),
 [[3, 7], [3, 2], [1, 1], [1, 9], [16, 16], [10, 4], [7, 13], [16, 1]])

def mps(g):
    m, n = len(g), len(g[0]); d = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if i == 0 and j == 0: d[i][j] = g[0][0]
            else: d[i][j] = g[i][j] + min(d[i - 1][j] if i else 10**18, d[i][j - 1] if j else 10**18)
    return d[-1][-1]
P(64, "minPathSum", [["grid", "number[][]"]], "number",
"""Each cell of `grid` holds a non-negative cost. Walk from the top-left to the bottom-right cell moving only right or down, paying the cost of every cell you visit (both ends included). Return the minimum total.

Constraints: 1 ≤ rows, cols ≤ 200, 0 ≤ grid[i][j] ≤ 200.""", mps,
 [[[[1, 3, 1], [1, 5, 1], [4, 2, 1]]], [[[1, 2, 3], [4, 5, 6]]], [[[7]]]] + [[[arr(c, 0, 200) for _ in range(r)]] for r, c in [(1, 50), (50, 1), (20, 30), (60, 80), (100, 100)]])

def tri(t):
    row = t[-1][:]
    for r in range(len(t) - 2, -1, -1): row = [t[r][i] + min(row[i], row[i + 1]) for i in range(r + 1)]
    return row[0]
def mktri(n): return [arr(i + 1, -50, 100) for i in range(n)]
P(120, "minimumTotal", [["triangle", "number[][]"]], "number",
"""`triangle[r]` has `r + 1` numbers. Start at the single number on top; from index `i` in one row you may step to index `i` or `i + 1` in the next row. Return the smallest sum of a path from top to bottom.

Constraints: 1 ≤ rows ≤ 200, −10⁴ ≤ value ≤ 10⁴.""", tri,
 [[[[2], [3, 4], [6, 5, 7], [4, 1, 8, 3]]], [[[-10]]], [[[1], [2, 3]]]] + [[mktri(n)] for n in (5, 30, 60, 100)])

def msq(mat):
    m, n = len(mat), len(mat[0]); d = [[0] * (n + 1) for _ in range(m + 1)]; b = 0
    for i in range(m):
        for j in range(n):
            if mat[i][j]: d[i + 1][j + 1] = 1 + min(d[i][j], d[i][j + 1], d[i + 1][j]); b = max(b, d[i + 1][j + 1])
    return b * b
P(221, "maximalSquare", [["matrix", "number[][]"]], "number",
"""`matrix` is filled with 0s and 1s. Return the area of the largest square block made only of 1s.

Constraints: 1 ≤ rows, cols ≤ 300.""", msq,
 [[[[1, 0, 1, 0, 0], [1, 0, 1, 1, 1], [1, 1, 1, 1, 1], [1, 0, 0, 1, 0]]], [[[0, 1], [1, 0]]], [[[0]]], [[[1]]]] +
 [[[[1 if R.random() < p else 0 for _ in range(c)] for _ in range(r)]] for r, c, p in [(5, 5, .7), (10, 30, .85), (60, 60, .9), (120, 120, .95)]])

# ---------------- 0/1 knapsack ----------------
def canpart(nums):
    s = sum(nums)
    if s % 2: return False
    bits = 1
    for x in nums: bits |= bits << x
    return bool(bits >> (s // 2) & 1)
P(416, "canPartition", [["nums", "number[]"]], "boolean",
"""Can the numbers in `nums` be split into two groups (every number in exactly one group) whose sums are equal?

Constraints: 1 ≤ nums.length ≤ 200, 1 ≤ nums[i] ≤ 100.""", canpart,
 [[[1, 5, 11, 5]], [[1, 2, 3, 5]], [[2]], [[3, 3]], [[1, 2, 5]]] + [[arr(ri(1, 200), 1, 100)] for _ in range(6)] + [[[100] * 99 + [99, 1]]])

def tsum(nums, target):
    d = {0: 1}
    for x in nums:
        e = {}
        for s, c in d.items():
            e[s + x] = e.get(s + x, 0) + c; e[s - x] = e.get(s - x, 0) + c
        d = e
    return d.get(target, 0)
P(494, "findTargetSumWays", [["nums", "number[]"], ["target", "number"]], "number",
"""Put a `+` or `−` sign in front of every number in `nums` and add them all up. Return how many sign choices give exactly `target`.

Constraints: 1 ≤ nums.length ≤ 20, 0 ≤ nums[i] ≤ 1000, −1000 ≤ target ≤ 1000.""", tsum,
 [[[1, 1, 1, 1, 1], 3], [[1], 1], [[0, 0, 1], 1], [[5], 3]] + [[arr(ri(1, 20), 0, 12), ri(-10, 10)] for _ in range(8)])

def lsw(st):
    s = sum(st); bits = 1
    for x in st: bits |= bits << x
    return min(s - 2 * t for t in range(s // 2 + 1) if bits >> t & 1)
P(1049, "lastStoneWeightII", [["stones", "number[]"]], "number",
"""Repeatedly pick any two stones with weights `x ≤ y` and smash them: if equal both vanish, otherwise one stone of weight `y − x` remains. Continue until at most one stone is left. Return the smallest possible weight of that last stone (0 if none remain).

Constraints: 1 ≤ stones.length ≤ 30, 1 ≤ stones[i] ≤ 100.""", lsw,
 [[[2, 7, 4, 1, 8, 1]], [[31, 26, 33, 21, 40]], [[5]], [[3, 3]]] + [[arr(ri(1, 30), 1, 100)] for _ in range(8)])

# ---------------- Unbounded ----------------
def coin(coins, amt):
    INF = 10**9; d = [0] + [INF] * amt
    for a in range(1, amt + 1):
        for c in coins:
            if c <= a and d[a - c] + 1 < d[a]: d[a] = d[a - c] + 1
    return -1 if d[amt] >= INF else d[amt]
P(322, "coinChange", [["coins", "number[]"], ["amount", "number"]], "number",
"""You have an unlimited supply of coins of each value in `coins`. Return the fewest coins that add up to exactly `amount`, or −1 if it cannot be done.

Constraints: 1 ≤ coins.length ≤ 12, 1 ≤ coins[i] ≤ 2³¹ − 1, 0 ≤ amount ≤ 10⁴.""", coin,
 [[[1, 2, 5], 11], [[2], 3], [[1], 0], [[186, 419, 83, 408], 6249], [[2147483647], 2], [[3, 7], 5]] +
 [[sorted(set(arr(ri(1, 6), 1, 60))), ri(0, 10000)] for _ in range(6)])

def chg(amt, coins):
    d = [1] + [0] * amt
    for c in coins:
        for a in range(c, amt + 1): d[a] += d[a - c]
    return d[amt]
P(518, "change", [["amount", "number"], ["coins", "number[]"]], "number",
"""With an unlimited supply of each coin value in `coins`, return how many different combinations add up to `amount`. Order does not matter: 1+2 and 2+1 are the same combination. The answer fits in a 32-bit signed integer.

Constraints: 0 ≤ amount ≤ 5000, 1 ≤ coins.length ≤ 300, coin values are distinct.""", chg,
 [[5, [1, 2, 5]], [3, [2]], [10, [10]], [0, [7]], [500, [3, 5, 7, 8, 9, 10, 11]], [100, [99, 1]], [300, [2, 5, 10, 25, 50]]])

def cs4(nums, t):
    d = [1] + [0] * t
    for a in range(1, t + 1): d[a] = sum(d[a - x] for x in nums if x <= a)
    return d[t]
P(377, "combinationSum4", [["nums", "number[]"], ["target", "number"]], "number",
"""Return how many ordered sequences of numbers from `nums` (each number reusable any number of times) add up to `target`. Here order matters: 1+2 and 2+1 count separately. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ nums.length ≤ 200, distinct values 1 ≤ nums[i] ≤ 1000, 1 ≤ target ≤ 1000.""", cs4,
 [[[1, 2, 3], 4], [[9], 3], [[1, 2], 10], [[2, 1, 3], 35], [[4, 2, 1], 32], [[10, 20, 30], 100], [[3, 33, 333], 1000]])

def nsq(n):
    d = [0] + [10**9] * n
    for a in range(1, n + 1):
        j = 1
        while j * j <= a: d[a] = min(d[a], d[a - j * j] + 1); j += 1
    return d[n]
P(279, "numSquares", [["n", "number"]], "number",
"""Return the fewest perfect squares (1, 4, 9, 16, …) that add up to `n`. A square may be used more than once.

Constraints: 1 ≤ n ≤ 10⁴.""", nsq, [[12], [13], [1], [7], [43], [9999], [8935], [10000]])

# ---------------- LIS ----------------
def lis(nums):
    t = []
    for x in nums:
        i = bisect.bisect_left(t, x)
        if i == len(t): t.append(x)
        else: t[i] = x
    return len(t)
P(300, "lengthOfLIS", [["nums", "number[]"]], "number",
"""Return the length of the longest strictly increasing subsequence of `nums` (elements kept in their original order, not necessarily adjacent).

Constraints: 1 ≤ nums.length ≤ 2500, −10⁴ ≤ nums[i] ≤ 10⁴.""", lis,
 [[[10, 9, 2, 5, 3, 7, 101, 18]], [[0, 1, 0, 3, 2, 3]], [[7, 7, 7, 7]], [[4]]] + [[arr(ri(1, 2500), -10000, 10000)] for _ in range(6)])

def nlis(nums):
    n = len(nums); L = [1] * n; C = [1] * n
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if L[j] + 1 > L[i]: L[i], C[i] = L[j] + 1, C[j]
                elif L[j] + 1 == L[i]: C[i] += C[j]
    m = max(L); return sum(c for l, c in zip(L, C) if l == m)
P(673, "findNumberOfLIS", [["nums", "number[]"]], "number",
"""Return how many longest strictly increasing subsequences `nums` has. Two subsequences are different if they use a different set of indices. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ nums.length ≤ 2000, −10⁶ ≤ nums[i] ≤ 10⁶.""", nlis,
 [[[1, 3, 5, 4, 7]], [[2, 2, 2, 2, 2]], [[5]], [[1, 2, 4, 3, 5, 4, 7, 2]]] + [[arr(ri(1, 2000), -10**6, 10**6)] for _ in range(2)] + [[arr(ri(20, 60), 0, 15)] for _ in range(3)] + [[arr(12, 1, 6)] for _ in range(3)])

def env(e):
    e = sorted(e, key=lambda x: (x[0], -x[1])); return lis([h for _, h in e])
P(354, "maxEnvelopes", [["envelopes", "number[][]"]], "number",
"""Each envelope is `[width, height]`. One envelope fits inside another only if it is strictly smaller in both width and height. Return the most envelopes you can nest one inside the next (no rotating).

Constraints: 1 ≤ envelopes.length ≤ 10⁵, 1 ≤ width, height ≤ 10⁵.""", env,
 [[[[5, 4], [6, 4], [6, 7], [2, 3]]], [[[1, 1], [1, 1], [1, 1]]], [[[4, 5]]], [[[1, 3], [3, 5], [6, 7], [6, 8], [8, 4], [9, 5]]]] +
 [[[[ri(1, 50), ri(1, 50)] for _ in range(ri(1, 60))]] for _ in range(4)] + [[[[ri(1, 100000), ri(1, 100000)] for _ in range(5000)]]])

# ---------------- Two strings ----------------
def lcs(a, b):
    d = [0] * (len(b) + 1)
    for x in a:
        p = 0
        for j, y in enumerate(b):
            t = d[j + 1]; d[j + 1] = p + 1 if x == y else max(d[j + 1], d[j]); p = t
    return d[-1]
P(1143, "longestCommonSubsequence", [["text1", "string"], ["text2", "string"]], "number",
"""Return the length of the longest string that is a subsequence of both `text1` and `text2` (characters kept in order, not necessarily adjacent). Return 0 if they share none.

Constraints: 1 ≤ lengths ≤ 1000, lowercase letters only.""", lcs,
 [["abcde", "ace"], ["abc", "abc"], ["abc", "def"], ["a", "a"]] + [[word(ri(1, 1000), "abcd"), word(ri(1, 1000), "abcd")] for _ in range(6)])

def ed(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            t = d[j]; d[j] = p if x == y else 1 + min(p, d[j], d[j - 1]); p = t
    return d[-1]
P(72, "minDistance", [["word1", "string"], ["word2", "string"]], "number",
"""One operation inserts a character, deletes a character, or replaces a character. Return the fewest operations that turn `word1` into `word2`.

Constraints: 0 ≤ lengths ≤ 500, lowercase letters only.""", ed,
 [["horse", "ros"], ["intention", "execution"], ["", "abc"], ["abc", ""], ["", ""], ["same", "same"]] + [[word(ri(0, 500), "abcd"), word(ri(0, 500), "abcd")] for _ in range(5)])

def ndist(s, t):
    d = [1] + [0] * len(t)
    for c in s:
        for j in range(len(t), 0, -1):
            if t[j - 1] == c: d[j] += d[j - 1]
    return d[-1]
P(115, "numDistinct", [["s", "string"], ["t", "string"]], "number",
"""Return how many different ways you can delete characters from `s` (keeping the rest in order) so that what remains equals `t`. Two ways differ if they keep a different set of positions. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ lengths ≤ 1000, letters only.""", ndist,
 [["rabbbit", "rabbit"], ["babgbag", "bag"], ["abc", "abcd"], ["aaa", "a"], ["aaaaaaaaaa", "aaaaa"]] + [[word(ri(10, 30), "ab"), word(ri(1, 6), "ab")] for _ in range(5)] + [[word(1000, "xyz"), word(3, "xyz")]])

def inter(a, b, c):
    if len(a) + len(b) != len(c): return False
    d = [False] * (len(b) + 1)
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if i == 0 and j == 0: d[j] = True
            else: d[j] = (i > 0 and d[j] and a[i - 1] == c[i + j - 1]) or (j > 0 and d[j - 1] and b[j - 1] == c[i + j - 1])
    return d[-1]
def mkinter(ok):
    a, b = word(ri(0, 60), "ab"), word(ri(0, 60), "ab")
    out, i, j = [], 0, 0
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and R.random() < .5): out.append(a[i]); i += 1
        else: out.append(b[j]); j += 1
    c = "".join(out)
    if not ok and c: k = ri(0, len(c) - 1); c = c[:k] + ("b" if c[k] == "a" else "a") + c[k + 1:]
    return [a, b, c]
P(97, "isInterleave", [["s1", "string"], ["s2", "string"], ["s3", "string"]], "boolean",
"""Return whether `s3` can be formed by interleaving `s1` and `s2`: taking all characters of both, keeping each string's own order, and merging them in some way.

Constraints: 0 ≤ s1.length, s2.length ≤ 100, lowercase letters.""", inter,
 [["aabcc", "dbbca", "aadbbcbcac"], ["aabcc", "dbbca", "aadbbbaccc"], ["", "", ""], ["a", "", "a"], ["", "b", "a"], ["ab", "c", "abcd"]] + [mkinter(R.random() < .5) for _ in range(8)])

def mkpat():
    out = []
    for _ in range(ri(0, 6)):
        c = R.choice("ab.")
        out.append(c + ("*" if R.random() < .4 else ""))
    return "".join(out)
P(10, "isMatch", [["s", "string"], ["p", "string"]], "boolean",
"""Pattern `p` uses lowercase letters plus two special symbols: `.` matches any single character, and `*` means zero or more copies of the element right before it. Return whether `p` matches the whole of `s` (not just part of it).

Constraints: 0 ≤ s.length ≤ 20, 0 ≤ p.length ≤ 20; every `*` follows a letter or `.`.""", lambda s, p: re.fullmatch(p, s) is not None,
 [["aa", "a"], ["aa", "a*"], ["ab", ".*"], ["aab", "c*a*b"], ["mississippi", "mis*is*p*."], ["", "a*b*"], ["", ""], ["a", ""]] + [[word(ri(0, 8), "ab"), mkpat()] for _ in range(14)])

# ---------------- Palindromes ----------------
def lpal(s):
    b = 0
    for c in range(len(s)):
        for l, r in ((c, c), (c, c + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]: l -= 1; r += 1
            b = max(b, r - l - 1)
    return b
P(5, "longestPalindromeLength", [["s", "string"]], "number",
"""Return the length of the longest run of consecutive characters of `s` that reads the same forwards and backwards.

Constraints: 1 ≤ s.length ≤ 1000, lowercase letters and digits.""", lpal,
 [["babad"], ["cbbd"], ["a"], ["abcd"], ["aaaa"]] + [[word(ri(1, 1000), "ab")] for _ in range(4)] + [[word(1000, "abc")]])

def lps(s):
    n = len(s); d = [0] * n
    for i in range(n - 1, -1, -1):
        p = 0; d[i] = 1
        for j in range(i + 1, n):
            t = d[j]; d[j] = p + 2 if s[i] == s[j] else max(d[j], d[j - 1]); p = t
    return d[-1]
P(516, "longestPalindromeSubseq", [["s", "string"]], "number",
"""Return the length of the longest subsequence of `s` (characters kept in order, not necessarily adjacent) that is a palindrome.

Constraints: 1 ≤ s.length ≤ 1000, lowercase letters.""", lps,
 [["bbbab"], ["cbbd"], ["a"], ["abcde"]] + [[word(ri(1, 1000), "abc")] for _ in range(5)])

def cntpal(s):
    t = 0
    for c in range(len(s)):
        for l, r in ((c, c), (c, c + 1)):
            while l >= 0 and r < len(s) and s[l] == s[r]: l -= 1; r += 1; t += 1
    return t
P(647, "countSubstrings", [["s", "string"]], "number",
"""Return how many substrings of `s` are palindromes. Substrings at different positions count separately, even if they read the same.

Constraints: 1 ≤ s.length ≤ 1000, lowercase letters.""", cntpal,
 [["abc"], ["aaa"], ["a"], ["abba"]] + [[word(ri(1, 1000), "ab")] for _ in range(5)])

def mincut(s):
    n = len(s); cut = list(range(-1, n))
    for c in range(n):
        for l, r in ((c, c), (c, c + 1)):
            while l >= 0 and r < n and s[l] == s[r]:
                cut[r + 1] = min(cut[r + 1], cut[l] + 1); l -= 1; r += 1
    return cut[n]
def mincut_b(s):
    @lru_cache(None)
    def f(i):
        if i == len(s): return -1
        return min(1 + f(j) for j in range(i + 1, len(s) + 1) if s[i:j] == s[i:j][::-1])
    return f(0)
for _ in range(300):
    w = word(ri(1, 12), "ab"); assert mincut(w) == mincut_b(w)
P(132, "minCut", [["s", "string"]], "number",
"""Cut `s` into pieces so that every piece is a palindrome. Return the fewest cuts needed.

Constraints: 1 ≤ s.length ≤ 2000, lowercase letters.""", mincut,
 [["aab"], ["a"], ["ab"], ["racecar"], ["abcde"]] + [[word(ri(1, 2000), "ab")] for _ in range(4)] + [[word(2000, "abc")]])

# ---------------- Interval ----------------
def balloons(nums):
    a = [1] + nums + [1]; n = len(a); d = [[0] * n for _ in range(n)]
    for ln in range(2, n):
        for l in range(n - ln):
            r = l + ln; d[l][r] = max(d[l][k] + d[k][r] + a[l] * a[k] * a[r] for k in range(l + 1, r))
    return d[0][-1]
P(312, "maxCoins", [["nums", "number[]"]], "number",
"""A row of balloons carries the numbers `nums`. Popping balloon `i` earns `left × nums[i] × right`, where `left` and `right` are the numbers on its current neighbours (a missing neighbour counts as 1). After a pop, its neighbours become adjacent. Pop every balloon in the best order and return the most coins.

Constraints: 1 ≤ nums.length ≤ 300, 0 ≤ nums[i] ≤ 100.""", balloons,
 [[[3, 1, 5, 8]], [[1, 5]], [[7]], [[0, 0]]] + [[arr(ri(1, 40), 0, 100)] for _ in range(4)] + [[arr(250, 0, 100)]])

def tri_poly(v):
    n = len(v); d = [[0] * n for _ in range(n)]
    for ln in range(2, n):
        for i in range(n - ln):
            j = i + ln; d[i][j] = min(d[i][k] + d[k][j] + v[i] * v[k] * v[j] for k in range(i + 1, j))
    return d[0][-1]
P(1039, "minScoreTriangulation", [["values", "number[]"]], "number",
"""A convex polygon has vertices labelled `values[0..n-1]` in clockwise order. Split it into `n − 2` triangles using non-crossing diagonals. Each triangle costs the product of its three vertex labels. Return the lowest possible total cost.

Constraints: 3 ≤ n ≤ 50, 1 ≤ values[i] ≤ 100.""", tri_poly,
 [[[1, 2, 3]], [[3, 7, 4, 5]], [[1, 3, 1, 4, 1, 5]]] + [[arr(ri(3, 50), 1, 100)] for _ in range(6)])

# ---------------- Partition ----------------
def wb(s, words):
    ws = set(words); d = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        d[i] = any(d[j] and s[j:i] in ws for j in range(max(0, i - 20), i))
    return d[-1]
P(139, "wordBreak", [["s", "string"], ["wordDict", "string[]"]], "boolean",
"""Return whether `s` can be cut into pieces where every piece is a word from `wordDict`. Words may be reused.

Constraints: 1 ≤ s.length ≤ 300, 1 ≤ wordDict.length ≤ 1000, word length ≤ 20, all distinct.""", wb,
 [["leetcode", ["leet", "code"]], ["applepenapple", ["apple", "pen"]], ["catsandog", ["cats", "dog", "sand", "and", "cat"]], ["a", ["b"]],
  ["a" * 150 + "b", ["a", "aa", "aaa", "aaaa", "aaaaa"]], ["a" * 150, ["a", "aa", "aaa", "aaaa", "aaaaa"]]] +
 [[word(ri(5, 60), "ab"), list({word(ri(1, 4), "ab") for _ in range(5)})] for _ in range(6)])

def splitarr(nums, k):
    lo, hi = max(nums), sum(nums)
    while lo < hi:
        mid = (lo + hi) // 2; parts, cur = 1, 0
        for x in nums:
            if cur + x > mid: parts += 1; cur = 0
            cur += x
        if parts <= k: hi = mid
        else: lo = mid + 1
    return lo
P(410, "splitArray", [["nums", "number[]"], ["k", "number"]], "number",
"""Cut `nums` into exactly `k` non-empty runs of consecutive elements. Among the runs, look at the largest sum. Return the smallest that largest sum can be.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ min(50, nums.length).""", splitarr,
 [[[7, 2, 5, 10, 8], 2], [[1, 2, 3, 4, 5], 2], [[1, 4, 4], 3], [[9], 1], [[0, 0, 0], 2]] + [[a, ri(1, min(50, len(a)))] for a in (arr(ri(1, 1000), 0, 10**6) for _ in range(6))])

def msap(a, k):
    n = len(a); d = [0] * (n + 1)
    for i in range(1, n + 1):
        m = 0
        for j in range(1, min(k, i) + 1): m = max(m, a[i - j]); d[i] = max(d[i], d[i - j] + m * j)
    return d[n]
P(1043, "maxSumAfterPartitioning", [["arr", "number[]"], ["k", "number"]], "number",
"""Cut `arr` into runs of consecutive elements, each of length at most `k`. Then replace every element of each run with that run's maximum. Return the largest possible sum of the resulting array.

Constraints: 1 ≤ arr.length ≤ 500, 0 ≤ arr[i] ≤ 10⁶, 1 ≤ k ≤ arr.length.""", msap,
 [[[1, 15, 7, 9, 2, 5, 10], 3], [[1, 4, 1, 5, 7, 3, 6, 1, 9, 9, 3], 4], [[1], 1]] + [[a, ri(1, len(a))] for a in (arr(ri(1, 500), 0, 10**6) for _ in range(6))])

# ---------------- Stocks ----------------
def st1(p):
    lo, b = 10**9, 0
    for x in p: lo = min(lo, x); b = max(b, x - lo)
    return b
def st2(p): return sum(max(0, p[i] - p[i - 1]) for i in range(1, len(p)))
def st3(p):
    b1 = b2 = -10**9; s1 = s2 = 0
    for x in p: b1 = max(b1, -x); s1 = max(s1, b1 + x); b2 = max(b2, s1 - x); s2 = max(s2, b2 + x)
    return s2
def st_cd(p):
    hold, sold, rest = -10**9, 0, 0
    for x in p: hold, sold, rest = max(hold, rest - x), hold + x, max(rest, sold)
    return max(sold, rest)
def st_fee(p, f):
    hold, cash = -p[0], 0
    for x in p[1:]: cash = max(cash, hold + x - f); hold = max(hold, cash - x)
    return cash
prs = lambda: [[arr(ri(1, 1500), 0, 10000)] for _ in range(5)]
P(121, "maxProfit", [["prices", "number[]"]], "number",
"""`prices[i]` is a share price on day `i`. Buy one share on some day and sell it on a later day. Return the best profit, or 0 if no trade makes money.

Constraints: 1 ≤ prices.length ≤ 10⁵, 0 ≤ prices[i] ≤ 10⁴.""", st1, [[[7, 1, 5, 3, 6, 4]], [[7, 6, 4, 3, 1]], [[5]]] + prs())
P(122, "maxProfit", [["prices", "number[]"]], "number",
"""Now you may trade as often as you like, but you can hold at most one share at a time (sell before buying again). You may buy and sell on the same day. Return the best total profit.

Constraints: 1 ≤ prices.length ≤ 3·10⁴, 0 ≤ prices[i] ≤ 10⁴.""", st2, [[[7, 1, 5, 3, 6, 4]], [[1, 2, 3, 4, 5]], [[7, 6, 4, 3, 1]]] + prs())
P(123, "maxProfit", [["prices", "number[]"]], "number",
"""You may complete at most two buy-then-sell trades, holding at most one share at a time. Return the best total profit.

Constraints: 1 ≤ prices.length ≤ 10⁵, 0 ≤ prices[i] ≤ 10⁵.""", st3, [[[3, 3, 5, 0, 0, 3, 1, 4]], [[1, 2, 3, 4, 5]], [[7, 6, 4, 3, 1]], [[1]]] + prs())
P(309, "maxProfit", [["prices", "number[]"]], "number",
"""Trade as often as you like (at most one share at a time), but after you sell you must wait one full day before buying again. Return the best total profit.

Constraints: 1 ≤ prices.length ≤ 5000, 0 ≤ prices[i] ≤ 1000.""", st_cd, [[[1, 2, 3, 0, 2]], [[1]], [[2, 1, 4]]] + [[arr(ri(1, 5000), 0, 1000)] for _ in range(5)])
P(714, "maxProfit", [["prices", "number[]"], ["fee", "number"]], "number",
"""Trade as often as you like (at most one share at a time), but every completed buy-and-sell costs a flat `fee`. Return the best total profit.

Constraints: 1 ≤ prices.length ≤ 5·10⁴, 1 ≤ prices[i] < 5·10⁴, 0 ≤ fee < 5·10⁴.""", st_fee,
 [[[1, 3, 2, 8, 4, 9], 2], [[1, 3, 7, 5, 10, 3], 3], [[5], 1]] + [[arr(ri(1, 5000), 1, 1000), ri(0, 50)] for _ in range(5)])

# ---------------- State machine ----------------
def minswap(a, b):
    keep, swap = 0, 1
    for i in range(1, len(a)):
        nk = ns = 10**9
        if a[i] > a[i - 1] and b[i] > b[i - 1]: nk = keep; ns = swap + 1
        if a[i] > b[i - 1] and b[i] > a[i - 1]: nk = min(nk, swap); ns = min(ns, keep + 1)
        keep, swap = nk, ns
    return min(keep, swap)
def mkswap(n):
    a = sorted(R.sample(range(0, 3 * n), n)); b = sorted(R.sample(range(0, 3 * n), n))
    for i in range(n):
        if R.random() < .4: a[i], b[i] = b[i], a[i]
    return [a, b]
P(801, "minSwap", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays have the same length. In one operation you swap `nums1[i]` with `nums2[i]` for some index `i`. Return the fewest operations that make both arrays strictly increasing. The inputs always allow it.

Constraints: 2 ≤ length ≤ 10⁵, 0 ≤ values ≤ 2·10⁵.""", minswap,
 [[[1, 3, 5, 4], [1, 2, 3, 7]], [[0, 3, 5, 8, 9], [2, 1, 4, 6, 9]]] + [mkswap(ri(2, 2000)) for _ in range(8)])

def attend(n):
    # states: (absences 0/1, trailing lates 0..2)
    d = {(0, 0): 1}
    for _ in range(n):
        e = {}
        for (a, l), c in d.items():
            for k, v in (((a, 0), 1), ((a, l + 1), l < 2), ((a + 1, 0), a < 1)):
                if v: e[k] = (e.get(k, 0) + c) % MOD
        d = e
    return sum(d.values()) % MOD
def attend_b(n):
    from itertools import product
    return sum(1 for w in product("APL", repeat=n) if w.count("A") < 2 and "LLL" not in "".join(w))
for n in range(1, 8): assert attend(n) == attend_b(n)
P(552, "checkRecord", [["n", "number"]], "number",
"""An attendance record of length `n` uses the letters `P` (present), `A` (absent) and `L` (late). A record earns an award if it has fewer than 2 `A`s in total and never has 3 or more `L`s in a row. Return how many length-`n` records earn an award, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁵.""", attend, [[2], [1], [3], [10], [100], [10101], [100000]])

# ---------------- Bitmask ----------------
def arrange(n):
    @lru_cache(None)
    def f(mask):
        i = bin(mask).count("1") + 1
        if i > n: return 1
        return sum(f(mask | 1 << (v - 1)) for v in range(1, n + 1) if not mask >> (v - 1) & 1 and (v % i == 0 or i % v == 0))
    return f(0)
P(526, "countArrangement", [["n", "number"]], "number",
"""Arrange the numbers 1..`n` in positions 1..`n`. The arrangement is good if, at every position `i`, the number there divides `i` or `i` divides the number. Return how many good arrangements exist.

Constraints: 1 ≤ n ≤ 15.""", arrange, [[2], [1], [3], [6], [10], [13], [15]])

def kparts(nums, k):
    s = sum(nums)
    if s % k: return False
    t = s // k; n = len(nums)
    @lru_cache(None)
    def f(mask, cur):
        if mask == (1 << n) - 1: return True
        for i in range(n):
            if not mask >> i & 1 and cur + nums[i] <= t:
                if f(mask | 1 << i, (cur + nums[i]) % t): return True
        return False
    return f(0, 0)
P(698, "canPartitionKSubsets", [["nums", "number[]"], ["k", "number"]], "boolean",
"""Can `nums` be split into exactly `k` non-empty groups (every number in exactly one group) that all have the same sum?

Constraints: 1 ≤ k ≤ nums.length ≤ 16, 1 ≤ nums[i] ≤ 10⁴.""", kparts,
 [[[4, 3, 2, 3, 5, 2, 1], 4], [[1, 2, 3, 4], 3], [[5], 1], [[2, 2, 2, 2, 3, 4, 5], 4]] + [[arr(ri(1, 16), 1, 9), ri(1, 4)] for _ in range(10)])

# ---------------- Digit DP ----------------
def ones(n):
    c, p = 0, 1
    while p <= n:
        hi, cur, lo = n // (p * 10), n // p % 10, n % p
        c += hi * p + (p if cur > 1 else lo + 1 if cur == 1 else 0); p *= 10
    return c
for n in range(0, 3000): assert ones(n) == sum(str(i).count("1") for i in range(n + 1))
P(233, "countDigitOne", [["n", "number"]], "number",
"""Count how many times the digit 1 is written when you write out every whole number from 0 to `n`.

Constraints: 0 ≤ n ≤ 10⁹.""", ones, [[13], [0], [1], [99], [1000], [824883294], [10**9], [123456789]])

def dupdig(n):
    s = str(n); L = len(s)
    def perm(m, k):
        r = 1
        for i in range(k): r *= m - i
        return r
    uniq = sum(9 * perm(9, l - 1) for l in range(1, L))
    seen = set()
    for i, ch in enumerate(s):
        for d in range(1 if i == 0 else 0, int(ch)):
            if d not in seen: uniq += perm(10 - i - 1, L - i - 1)
        if int(ch) in seen: break
        seen.add(int(ch))
    else: uniq += 1
    return n - uniq
for n in range(1, 5000): assert dupdig(n) == sum(1 for i in range(1, n + 1) if len(set(str(i))) < len(str(i)))
P(1012, "numDupDigitsAtMostN", [["n", "number"]], "number",
"""Return how many whole numbers from 1 to `n` contain at least one digit more than once (like 11, 121 or 3003).

Constraints: 1 ≤ n ≤ 10⁹.""", dupdig, [[20], [100], [1000], [1], [11], [987654321], [10**9], [4096]])

# ---------------- Tree ----------------
def build(a):
    if not a: return None
    nodes = [None if v is None else [v, None, None] for v in a]
    kids = iter(nodes[1:])
    for nd in nodes:
        if nd is None: continue
        nd[1] = next(kids, None); nd[2] = next(kids, None)
    return nodes[0]
def rtree(n, lo, hi):
    vals = arr(n, lo, hi); out = [vals[0]]; q = 1; i = 1; slots = 2
    while i < n:
        if R.random() < .8: out.append(vals[i]); i += 1; slots += 1
        else: out.append(None); slots -= 1
        if slots == 0: break
    return out
def trob(a):
    def f(nd):
        if not nd: return (0, 0)
        l, r = f(nd[1]), f(nd[2]); return (nd[0] + l[1] + r[1], max(l) + max(r))
    return max(f(build(a)))
P(337, "rob", [["root", "TreeNode"]], "number",
"""Houses form a binary tree and `node.val` coins sit in each house. You may not take from two houses joined directly by an edge (a parent and its child). Return the largest total.

Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order.

Constraints: 1 ≤ nodes ≤ 10⁴, 0 ≤ val ≤ 10⁴.""", trob,
 [[[3, 2, 3, None, 3, None, 1]], [[3, 4, 5, 1, 3, None, 1]], [[7]]] + [[rtree(ri(1, 2000), 0, 10000)] for _ in range(5)])

def mpath(a):
    best = [-10**18]
    def f(nd):
        if not nd: return 0
        l, r = max(0, f(nd[1])), max(0, f(nd[2])); best[0] = max(best[0], nd[0] + l + r); return nd[0] + max(l, r)
    f(build(a)); return best[0]
P(124, "maxPathSum", [["root", "TreeNode"]], "number",
"""A path in a binary tree is a chain of nodes joined by edges, using each node at most once; it need not pass through the root. Return the largest sum of node values on any non-empty path.

Trees are `TreeNode` objects with `val`, `left` and `right`. Test inputs are shown in level order.

Constraints: 1 ≤ nodes ≤ 3·10⁴, −1000 ≤ val ≤ 1000.""", mpath,
 [[[1, 2, 3]], [[-10, 9, 20, None, None, 15, 7]], [[-3]], [[2, -1]]] + [[rtree(ri(1, 2000), -1000, 1000)] for _ in range(5)])

# ---------------- Game ----------------
def winner(nums):
    n = len(nums); d = nums[:]
    for ln in range(1, n):
        d = [max(nums[i] - d[i + 1], nums[i + ln] - d[i]) for i in range(n - ln)]
    return d[0] >= 0
P(486, "predictTheWinner", [["nums", "number[]"]], "boolean",
"""Two players take turns removing a number from either end of `nums` and adding it to their score. Player 1 moves first and both play perfectly. Return whether player 1 finishes with a score at least as high as player 2's.

Constraints: 1 ≤ nums.length ≤ 20, 0 ≤ nums[i] ≤ 10⁷.""", winner,
 [[[1, 5, 2]], [[1, 5, 233, 7]], [[0]], [[1, 1]]] + [[arr(ri(1, 20), 0, 100)] for _ in range(8)])

def sg2(p):
    n = len(p); suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = suf[i + 1] + p[i]
    @lru_cache(None)
    def f(i, m):
        if i + 2 * m >= n: return suf[i]
        return max(suf[i] - f(i + x, max(m, x)) for x in range(1, 2 * m + 1))
    return f(0, 1)
P(1140, "stoneGameII", [["piles", "number[]"]], "number",
"""Stone piles sit in a row. Two players alternate turns, the first player starting, with `M = 1`. On a turn a player takes all stones from the first `X` remaining piles, for any `1 ≤ X ≤ 2M`, and then `M` becomes `max(M, X)`. The game ends when no piles remain. Both play to maximise their own stones. Return how many stones the first player gets.

Constraints: 1 ≤ piles.length ≤ 100, 1 ≤ piles[i] ≤ 10⁴.""", sg2,
 [[[2, 7, 9, 4, 4]], [[1, 2, 3, 4, 5, 100]], [[5]]] + [[arr(ri(1, 100), 1, 10000)] for _ in range(6)])

# ---------------- Counting ----------------
P(96, "numTrees", [["n", "number"]], "number",
"""Return how many structurally different binary search trees can store exactly the values 1..`n`.

Constraints: 1 ≤ n ≤ 19.""", lambda n: math.comb(2 * n, n) // (n + 1), [[3], [1], [2], [5], [10], [19]])

KN = {0: [4, 6], 1: [6, 8], 2: [7, 9], 3: [4, 8], 4: [0, 3, 9], 5: [], 6: [0, 1, 7], 7: [2, 6], 8: [1, 3], 9: [2, 4]}
def dial(n):
    d = [1] * 10
    for _ in range(n - 1): d = [sum(d[j] for j in KN[i]) % MOD for i in range(10)]
    return sum(d) % MOD
P(935, "knightDialer", [["n", "number"]], "number",
"""A chess knight sits on a phone keypad (rows `1 2 3`, `4 5 6`, `7 8 9`, and `0` alone under the 8). It may only stand on digit keys and moves like a knight: two keys in one direction and one key sideways. Starting on any digit, it makes `n − 1` moves, and the `n` digits it stands on form a number. Return how many different numbers of length `n` can be dialled, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 5000.""", dial, [[1], [2], [3], [3131], [5000], [17]])

def kinv(n, k):
    d = [1] + [0] * k
    for i in range(1, n + 1):
        e = [0] * (k + 1); s = 0
        for j in range(k + 1):
            s += d[j]
            if j >= i: s -= d[j - i]
            e[j] = s % MOD
        d = e
    return d[k]
for n in range(1, 7):
    for k in range(0, 10):
        assert kinv(n, k) == sum(1 for p in permutations(range(n)) if sum(p[i] > p[j] for i in range(n) for j in range(i + 1, n)) == k)
P(629, "kInversePairs", [["n", "number"], ["k", "number"]], "number",
"""An inverse pair in an array is a pair of indices `i < j` with `a[i] > a[j]`. Among all orderings of the numbers 1..`n`, return how many have exactly `k` inverse pairs, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ k ≤ 1000.""", kinv, [[3, 0], [3, 1], [1, 0], [4, 7], [10, 20], [1000, 1000], [500, 999]])

# ---------------- Probability ----------------
MV = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
def kprob(n, k, r, c):
    d = [[0.0] * n for _ in range(n)]; d[r][c] = 1.0
    for _ in range(k):
        e = [[0.0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                if d[i][j]:
                    for a, b in MV:
                        x, y = i + a, j + b
                        if 0 <= x < n and 0 <= y < n: e[x][y] += d[i][j] / 8
        d = e
    return round(sum(map(sum, d)), 9)
P(688, "knightProbability", [["n", "number"], ["k", "number"], ["row", "number"], ["column", "number"]], "number",
"""A knight starts at (`row`, `column`) on an `n × n` board and makes exactly `k` moves, each time choosing one of its 8 knight moves uniformly at random, even if that move would leave the board. Once off the board it stops. Return the probability that it is still on the board after all `k` moves. Answers within 10⁻⁵ are accepted.

Constraints: 1 ≤ n ≤ 25, 0 ≤ k ≤ 100.""", kprob,
 [[3, 2, 0, 0], [1, 0, 0, 0], [8, 30, 6, 4], [25, 100, 12, 12], [5, 3, 2, 2], [10, 13, 5, 3]], cmp="float")

# ---------------- Graph ----------------
def cheap(n, fl, src, dst, k):
    d = [10**18] * n; d[src] = 0
    for _ in range(k + 1):
        e = d[:]
        for u, v, w in fl:
            if d[u] + w < e[v]: e[v] = d[u] + w
        d = e
    return -1 if d[dst] >= 10**18 else d[dst]
def mkfl(n):
    s = set(); out = []
    for _ in range(ri(0, n * 3)):
        u, v = ri(0, n - 1), ri(0, n - 1)
        if u != v and (u, v) not in s: s.add((u, v)); out.append([u, v, ri(1, 100)])
    a, b = R.sample(range(n), 2)
    return [n, out, a, b, ri(0, n - 1)]
P(787, "findCheapestPrice", [["n", "number"], ["flights", "number[][]"], ["src", "number"], ["dst", "number"], ["k", "number"]], "number",
"""Cities are numbered `0..n-1`. Each flight `[from, to, price]` is one-way. Return the cheapest price to fly from `src` to `dst` using at most `k` stops in between (so at most `k + 1` flights), or −1 if no such route exists.

Constraints: 1 ≤ n ≤ 100, no duplicate flights, 1 ≤ price ≤ 10⁴, 0 ≤ k < n, src ≠ dst.""", cheap,
 [[4, [[0, 1, 100], [1, 2, 100], [2, 0, 100], [1, 3, 600], [2, 3, 200]], 0, 3, 1], [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 1],
  [3, [[0, 1, 100], [1, 2, 100], [0, 2, 500]], 0, 2, 0], [2, [], 0, 1, 1]] + [mkfl(ri(2, 60)) for _ in range(8)])

# ---------------- Scheduling ----------------
def jobs(s, e, p):
    J = sorted(zip(e, s, p)); ends = [j[0] for j in J]; d = [0] * (len(J) + 1)
    for i, (en, st, pr) in enumerate(J):
        k = bisect.bisect_right(ends, st, 0, i); d[i + 1] = max(d[i], d[k] + pr)
    return d[-1]
def mkjobs(n):
    s = arr(n, 1, 1000); e = [x + ri(1, 200) for x in s]; return [s, e, arr(n, 1, 10000)]
P(1235, "jobScheduling", [["startTime", "number[]"], ["endTime", "number[]"], ["profit", "number[]"]], "number",
"""Job `i` runs from `startTime[i]` to `endTime[i]` and pays `profit[i]`. Choose jobs that do not overlap in time; a job may start exactly when another ends. Return the largest total pay.

Constraints: 1 ≤ jobs ≤ 5·10⁴, 1 ≤ start < end ≤ 10⁹, 1 ≤ profit ≤ 10⁴.""", jobs,
 [[[1, 2, 3, 3], [3, 4, 5, 6], [50, 10, 40, 70]], [[1, 2, 3, 4, 6], [3, 5, 10, 6, 9], [20, 20, 100, 70, 60]], [[1, 1, 1], [2, 3, 4], [5, 6, 4]]] + [mkjobs(ri(1, 1500)) for _ in range(5)])

def erase(iv):
    iv = sorted(iv, key=lambda x: x[1]); end = -10**18; keep = 0
    for a, b in iv:
        if a >= end: keep += 1; end = b
    return len(iv) - keep
P(435, "eraseOverlapIntervals", [["intervals", "number[][]"]], "number",
"""Each interval is `[start, end)`. Return the fewest intervals to remove so that the rest do not overlap. Intervals that only touch, like `[1,2]` and `[2,3]`, do not overlap.

Constraints: 1 ≤ intervals.length ≤ 10⁵, −5·10⁴ ≤ start < end ≤ 5·10⁴.""", erase,
 [[[[1, 2], [2, 3], [3, 4], [1, 3]]], [[[1, 2], [1, 2], [1, 2]]], [[[1, 2], [2, 3]]]] + [[[[a, a + ri(1, 50)] for a in arr(ri(1, 1500), -1000, 1000)]] for _ in range(5)])

# ---------------- Math ----------------
def ugly(n):
    u = [1]; i2 = i3 = i5 = 0
    while len(u) < n:
        x = min(u[i2] * 2, u[i3] * 3, u[i5] * 5); u.append(x)
        if x == u[i2] * 2: i2 += 1
        if x == u[i3] * 3: i3 += 1
        if x == u[i5] * 5: i5 += 1
    return u[n - 1]
P(264, "nthUglyNumber", [["n", "number"]], "number",
"""An ugly number is a positive whole number whose only prime factors are 2, 3 and 5 (1 counts as the first one). Return the `n`-th ugly number.

Constraints: 1 ≤ n ≤ 1690.""", ugly, [[10], [1], [7], [100], [1000], [1690]])

def egg(k, n):
    d = [0] * (k + 1); m = 0
    while d[k] < n:
        m += 1
        for j in range(k, 0, -1): d[j] = d[j] + d[j - 1] + 1
    return m
P(887, "superEggDrop", [["k", "number"], ["n", "number"]], "number",
"""You have `k` identical eggs and a building with floors 1..`n`. There is an unknown floor `f` (0 ≤ f ≤ n): eggs dropped from above `f` break, and eggs dropped at or below it survive and can be reused. Return the fewest drops that guarantee you find `f`, whatever it is.

Constraints: 1 ≤ k ≤ 100, 1 ≤ n ≤ 10⁴.""", egg, [[1, 2], [2, 6], [3, 14], [2, 100], [1, 10000], [100, 10000], [4, 5000], [3, 1]])

# ---------------- String ----------------
def dec(s):
    a, b = 1, 1 if s[0] != "0" else 0
    for i in range(1, len(s)):
        c = (b if s[i] != "0" else 0) + (a if 10 <= int(s[i - 1:i + 1]) <= 26 else 0); a, b = b, c
    return b
P(91, "numDecodings", [["s", "string"]], "number",
"""Letters are encoded as numbers: A → 1, B → 2, …, Z → 26. Given a digit string `s`, return how many ways it can be read back as letters. A group may not start with 0, so "06" is not a letter. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ s.length ≤ 100, digits only.""", dec,
 [["12"], ["226"], ["06"], ["10"], ["2101"], ["11106"], ["0"]] + [["".join(R.choice("1122333456789000") for _ in range(ri(1, 40)))] for _ in range(6)] + [["1" * 40]])

def lvp(s):
    st = [-1]; b = 0
    for i, c in enumerate(s):
        if c == "(": st.append(i)
        else:
            st.pop()
            if not st: st.append(i)
            else: b = max(b, i - st[-1])
    return b
P(32, "longestValidParentheses", [["s", "string"]], "number",
"""`s` contains only `(` and `)`. Return the length of the longest run of consecutive characters that forms a properly balanced parentheses string.

Constraints: 0 ≤ s.length ≤ 3·10⁴.""", lvp, [["(()"], [")()())"], [""], ["()(()"], ["()(())"]] + [[word(ri(1, 30000), "()")] for _ in range(5)])

def genp(n):
    out = []
    def go(s, o, c):
        if len(s) == 2 * n: out.append(s); return
        if o < n: go(s + "(", o + 1, c)
        if c < o: go(s + ")", o, c + 1)
    go("", 0, 0); return out
P(22, "generateParenthesis", [["n", "number"]], "string[]",
"""Return every string made of `n` pairs of parentheses that is properly balanced. Any order is accepted.

Constraints: 1 ≤ n ≤ 8.""", genp, [[3], [1], [2], [4], [6], [8]], cmp="sorted")

# ---------------- Prefix ----------------
def trap(h):
    l, r = 0, len(h) - 1; lm = rm = w = 0
    while l < r:
        if h[l] < h[r]: lm = max(lm, h[l]); w += lm - h[l]; l += 1
        else: rm = max(rm, h[r]); w += rm - h[r]; r -= 1
    return w
P(42, "trap", [["height", "number[]"]], "number",
"""Bars of width 1 have heights `height`. After rain, water settles in the dips between taller bars. Return the total units of water held.

Constraints: 1 ≤ height.length ≤ 2·10⁴, 0 ≤ height[i] ≤ 10⁵.""", trap,
 [[[0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]], [[4, 2, 0, 3, 2, 5]], [[5]], [[1, 2, 3]]] + [[arr(ri(1, 2000), 0, 100000)] for _ in range(4)] + [[arr(8000, 0, 100000)]])

json.dump(OUT, open("practice.json", "w", encoding="utf-8"), separators=(",", ":"))
import os
print(len(OUT), "problems,", sum(len(v["tests"]) for v in OUT.values()), "tests,", os.path.getsize("practice.json") // 1024, "KB")

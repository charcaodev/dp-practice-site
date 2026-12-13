from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 2566 ----------------
def minMaxDifference(num):
    s = str(num)
    d = next((c for c in s if c != '9'), None)
    hi = int(s.replace(d, '9')) if d else num
    lo = int(s.replace(s[0], '0'))
    return hi - lo
def mmd_b(num):
    s = str(num); vals = [int(s.replace(a, b)) for a in "0123456789" for b in "0123456789"]
    return max(vals) - min(vals)
check(minMaxDifference, mmd_b, lambda: [ri(1, 10**ri(1, 8))])
P(2566, "minMaxDifference", [["num", "number"]], "number",
"""You may pick one digit `d` and another digit `e` (possibly equal to `d`) and replace every occurrence of `d` in the decimal form of `num` with `e`. Leading zeros are allowed in the result.

Return the difference between the largest and the smallest value you can obtain this way (the two values may use different choices).

Constraints: 1 ≤ num ≤ 10⁸.""", minMaxDifference,
 [[11891], [90], [5], [1], [99999999], [100000000], [10**8 - 1], [123456789 % 10**8]] + [[ri(1, 10**8)] for _ in range(6)])

# ---------------- 2567 ----------------
def minimizeSum(nums):
    a = sorted(nums)
    return min(a[-1] - a[2], a[-3] - a[0], a[-2] - a[1])
def mins_b(nums):
    n = len(nums); best = None
    for i, j in combinations(range(n), 2):
        rest = [nums[t] for t in range(n) if t != i and t != j]
        v = max(rest) - min(rest)
        best = v if best is None else min(best, v)
    return best
check(minimizeSum, mins_b, lambda: [arr(ri(3, 7), 1, 20)])
P(2567, "minimizeSum", [["nums", "number[]"]], "number",
"""For an integer array, its low score is the smallest `|nums[i] - nums[j]|` over pairs `i < j`, its high score is the largest such value, and its score is low score + high score.

You may change the values of at most two elements of `nums` to any integers. Return the minimum possible score.

Constraints: 3 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", minimizeSum,
 [[[1, 4, 3]], [[1, 4, 7, 8, 5]], [[5, 5, 5]], [[1, 100, 1000]], [[1, 2, 3, 4, 100, 200]]]
 + [[arr(ri(3, 50), 1, 100)] for _ in range(4)] + [[arr(2000, 1, 10**9)]])

# ---------------- 2578 ----------------
def splitNum(num):
    d = sorted(str(num))
    return int("0" + "".join(d[0::2])) + int("0" + "".join(d[1::2]))
def split_b(num):
    d = str(num); n = len(d); best = None
    for m in range(1 << n):
        g1 = sorted(d[i] for i in range(n) if m >> i & 1); g2 = sorted(d[i] for i in range(n) if not m >> i & 1)
        v = int("0" + "".join(g1)) + int("0" + "".join(g2))
        best = v if best is None else min(best, v)
    return best
check(splitNum, split_b, lambda: [ri(10, 10**ri(2, 8))])
P(2578, "splitNum", [["num", "number"]], "number",
"""Split the digits of `num` into two non-negative integers `num1` and `num2`: every digit of `num` is used exactly once, in either `num1` or `num2`, in any order. Leading zeros are allowed, and either number may use no digits (then it is 0).

Return the minimum possible value of `num1 + num2`.

Constraints: 10 ≤ num ≤ 10⁹.""", splitNum,
 [[4325], [687], [10], [1000000000], [999999999], [11], [102030]] + [[ri(10, 10**9)] for _ in range(5)])

# ---------------- 2591 ----------------
def distMoney(money, children):
    if money < children: return -1
    for k in range(min(children, money // 8), -1, -1):
        r, rem = children - k, money - 8 * k
        if r == 0 and rem == 0: return k
        if r == 1 and rem >= 1 and rem != 4: return k
        if r >= 2 and rem >= r: return k
    return 0
def dm_b(money, children):
    @lru_cache(None)
    def go(m, c):   # max eights giving m dollars to c children, or None
        if c == 0: return 0 if m == 0 else None
        best = None
        for g in range(1, m + 1):
            if g == 4: continue
            r = go(m - g, c - 1)
            if r is not None:
                r += g == 8
                best = r if best is None else max(best, r)
        return best
    r = go(money, children)
    return -1 if r is None else r
check(distMoney, dm_b, lambda: [ri(1, 40), ri(2, 7)])
P(2591, "distMoney", [["money", "number"], ["children", "number"]], "number",
"""You have `money` dollars to give to `children` children. All the money must be given out, every child gets at least 1 dollar, and no child may get exactly 4 dollars.

Return the maximum number of children who can get exactly 8 dollars, or -1 if the money cannot be given out under these rules.

Constraints: 1 ≤ money ≤ 200, 2 ≤ children ≤ 30.""", distMoney,
 [[20, 3], [16, 2], [1, 2], [12, 2], [8, 2], [200, 30], [200, 25], [36, 4], [28, 3], [7, 7]] + [[ri(1, 200), ri(2, 30)] for _ in range(6)])

# ---------------- 2598 ----------------
def findSmallestInteger(nums, value):
    c = Counter(x % value for x in nums); i = 0
    while c[i % value] > 0:
        c[i % value] -= 1; i += 1
    return i
def fsi_b(nums, value):
    # largest m such that targets 0..m-1 can be matched to distinct elements of equal residue
    best = 0
    for m in range(len(nums) + 1):
        need = Counter(t % value for t in range(m)); have = Counter(x % value for x in nums)
        if all(have[r] >= v for r, v in need.items()): best = m
    return best
check(findSmallestInteger, fsi_b, lambda: [arr(ri(1, 8), -15, 15), ri(1, 6)])
P(2598, "findSmallestInteger", [["nums", "number[]"], ["value", "number"]], "number",
"""In one operation you may add `value` to, or subtract `value` from, any element of `nums`. You may do any number of operations.

The MEX of an array is the smallest non-negative integer not in it. Return the largest MEX `nums` can have after the operations.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ value ≤ 10⁵, -10⁹ ≤ nums[i] ≤ 10⁹.""", findSmallestInteger,
 [[[1, -10, 7, 13, 6, 8], 5], [[1, -10, 7, 13, 6, 8], 7], [[3, 0, 3, 2, 4, 2, 1, 1, 0, 4], 5], [[0], 1], [[5], 1], [[7], 3], [[2, 2, 2], 2]]
 + [[arr(ri(1, 50), -50, 50), ri(1, 10)] for _ in range(4)] + [[arr(3000, -10**9, 10**9), ri(1, 5)], [[i * 7 for i in range(1000)], 1]])

# ---------------- 2600 ----------------
def kItemsWithMaximumSum(numOnes, numZeros, numNegOnes, k):
    return min(k, numOnes) - max(0, k - numOnes - numZeros)
def kis_b(a, b, c, k):
    return sum(sorted([1] * a + [0] * b + [-1] * c, reverse=True)[:k])
def kis_g():
    a, b, c = ri(0, 5), ri(0, 5), ri(0, 5); return [a, b, c, ri(0, a + b + c)]
check(kItemsWithMaximumSum, kis_b, kis_g)
P(2600, "kItemsWithMaximumSum", [["numOnes", "number"], ["numZeros", "number"], ["numNegOnes", "number"], ["k", "number"]], "number",
"""A bag holds `numOnes` items marked 1, `numZeros` items marked 0 and `numNegOnes` items marked -1. You take exactly `k` items. Return the maximum possible sum of their marks.

Constraints: 0 ≤ numOnes, numZeros, numNegOnes ≤ 50, 0 ≤ k ≤ numOnes + numZeros + numNegOnes.""", kItemsWithMaximumSum,
 [[3, 2, 0, 2], [3, 2, 0, 4], [1, 1, 3, 5], [0, 0, 0, 0], [50, 50, 50, 150], [0, 0, 5, 3], [10, 0, 0, 7]] + [kis_g() for _ in range(3)] + [[50, 20, 50, 100]])

# ---------------- 2607 ----------------
def makeSubKSumEqual(arr_, k):
    n = len(arr_); g = math.gcd(n, k); tot = 0
    for s in range(g):
        grp = sorted(arr_[s::g]); m = grp[len(grp) // 2]
        tot += sum(abs(x - m) for x in grp)
    return tot
def msk_b(a, k):
    n = len(a); seen = [False] * n; tot = 0
    for i in range(n):
        if seen[i]: continue
        grp = []; j = i
        while not seen[j]: seen[j] = True; grp.append(a[j]); j = (j + k) % n
        tot += min(sum(abs(x - t) for x in grp) for t in range(min(grp), max(grp) + 1))
    return tot
check(makeSubKSumEqual, msk_b, lambda: (lambda n: [arr(n, 1, 10), ri(1, n)])(ri(1, 9)))
P(2607, "makeSubKSumEqual", [["arr", "number[]"], ["k", "number"]], "number",
"""`arr` is circular: the element after the last one is the first one. In one operation you may add 1 to or subtract 1 from any element.

Return the minimum number of operations so that every subarray of exactly `k` consecutive elements (going around the circle) has the same sum.

Constraints: 1 ≤ k ≤ arr.length ≤ 2000, 1 ≤ arr[i] ≤ 10⁹.""", makeSubKSumEqual,
 [[[1, 4, 1, 3], 2], [[2, 5, 5, 7], 3], [[5, 1, 9], 3], [[4], 1], [[1, 2, 3, 4, 5, 6], 6], [[1, 2, 3, 4, 5, 6], 1], [[3, 3, 3, 3], 2]]
 + [(lambda n: [arr(n, 1, 100), ri(1, n)])(ri(1, 60)) for _ in range(4)] + [[arr(2000, 1, 10**9), 1500]])

# ---------------- 2656 ----------------
def maximizeSum(nums, k):
    m = max(nums); return k * m + k * (k - 1) // 2
def mxs_b(nums, k):
    a = list(nums); s = 0
    for _ in range(k):
        i = a.index(max(a)); s += a[i]; a[i] += 1
    return s
check(maximizeSum, mxs_b, lambda: [arr(ri(1, 6), 1, 10), ri(1, 10)])
P(2656, "maximizeSum", [["nums", "number[]"], ["k", "number"]], "number",
"""Exactly `k` times: pick an element `m` of `nums`, add `m` to your score, then remove it and put `m + 1` back into the array. The score starts at 0. Return the maximum possible score.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100, 1 ≤ k ≤ 100.""", maximizeSum,
 [[[1, 2, 3, 4, 5], 3], [[5, 5, 5], 2], [[1], 1], [[100], 100], [[7, 3], 1]] + [[arr(ri(1, 100), 1, 100), ri(1, 100)] for _ in range(4)])

# ---------------- 2663 ----------------
def smallestBeautifulString(s, k):
    a = [ord(c) - 97 for c in s]; n = len(a); i = n - 1
    a[i] += 1
    while 0 <= i < n:
        if a[i] == k:
            a[i] = 0; i -= 1
            if i < 0: return ""
            a[i] += 1
        elif (i >= 1 and a[i] == a[i - 1]) or (i >= 2 and a[i] == a[i - 2]):
            a[i] += 1
        else:
            i += 1
    return "".join(chr(97 + x) for x in a)
def beautiful(t):
    return all(t[i] != t[i - 1] for i in range(1, len(t))) and all(t[i] != t[i - 2] for i in range(2, len(t)))
def sbs_b(s, k):
    for t in product(AZ[:k], repeat=len(s)):
        t = "".join(t)
        if t > s and beautiful(t): return t
    return ""
def rbeaut(n, k):
    out = []
    for i in range(n):
        out.append(R.choice([c for c in AZ[:k] if c not in out[-2:]]))
    return "".join(out)
check(smallestBeautifulString, sbs_b, lambda: (lambda k: [rbeaut(ri(1, 5), k), k])(ri(4, 5)))
P(2663, "smallestBeautifulString", [["s", "string"], ["k", "number"]], "string",
"""A string is beautiful if it uses only the first `k` lowercase letters and has no palindromic substring of length 2 or more.

You are given a beautiful string `s` of length `n`. Return the lexicographically smallest beautiful string of length `n` that is strictly greater than `s`, or `""` if none exists.

Constraints: 1 ≤ s.length ≤ 10⁴, 4 ≤ k ≤ 26, `s` is beautiful.""", smallestBeautifulString,
 [["abcz", 26], ["dc", 4], ["abdc", 4], ["d", 4], ["a", 4], ["dcbd", 4], ["cbdcbd", 4], ["zyxzyx", 26]]
 + [(lambda k: [rbeaut(ri(1, 30), k), k])(ri(4, 26)) for _ in range(4)]
 + [[rbeaut(10**4, 4), 4], [("dcb" * 3334)[:10**4], 4]])

# ---------------- 2706 ----------------
def buyChoco(prices, money):
    a = sorted(prices); c = a[0] + a[1]
    return money - c if c <= money else money
def bc_b(prices, money):
    best = -1
    for i, j in combinations(range(len(prices)), 2):
        if prices[i] + prices[j] <= money: best = max(best, money - prices[i] - prices[j])
    return money if best < 0 else best
check(buyChoco, bc_b, lambda: [arr(ri(2, 6), 1, 20), ri(1, 30)])
P(2706, "buyChoco", [["prices", "number[]"], ["money", "number"]], "number",
"""`prices[i]` is the price of chocolate `i`. You must buy exactly two different chocolates without going into debt, spending as little as possible.

Return the money left over after the purchase. If no two chocolates can be bought with `money`, buy nothing and return `money`.

Constraints: 2 ≤ prices.length ≤ 50, 1 ≤ prices[i] ≤ 100, 1 ≤ money ≤ 100.""", buyChoco,
 [[[1, 2, 2], 3], [[3, 2, 3], 3], [[5, 5], 10], [[100, 100], 1], [[1, 1], 100]] + [[arr(ri(2, 50), 1, 100), ri(1, 100)] for _ in range(5)])

# ---------------- 2734 ----------------
def smallestString(s):
    a = list(s); n = len(a); i = 0
    while i < n and a[i] == 'a': i += 1
    if i == n:
        a[-1] = 'z'; return "".join(a)
    while i < n and a[i] != 'a':
        a[i] = chr(ord(a[i]) - 1); i += 1
    return "".join(a)
def ss_b(s):
    sh = lambda c: 'z' if c == 'a' else chr(ord(c) - 1)
    return min(s[:i] + "".join(map(sh, s[i:j])) + s[j:] for i in range(len(s)) for j in range(i + 1, len(s) + 1))
check(smallestString, ss_b, lambda: [word(ri(1, 8), "abc")])
P(2734, "smallestString", [["s", "string"]], "string",
"""You must do the following exactly once: choose a non-empty substring of `s` and replace each of its letters by the previous letter of the alphabet, where `'a'` becomes `'z'`.

Return the lexicographically smallest string you can get.

Constraints: 1 ≤ s.length ≤ 8000, `s` consists of lowercase English letters.""", smallestString,
 [["cbabc"], ["acbbc"], ["aaaa"], ["a"], ["z"], ["leetcodez"], ["aabbaa"]]
 + [[word(ri(1, 40), "abcz")] for _ in range(4)] + [[word(8000, "ab")], ["a" * 4999 + "b"]])

# ---------------- 2789 ----------------
def maxArrayValue(nums):
    cur = nums[-1]; best = cur
    for x in reversed(nums[:-1]):
        cur = cur + x if x <= cur else x
        best = max(best, cur)
    return best
def mav_b(nums):
    seen = set(); st = [tuple(nums)]; best = 0
    while st:
        t = st.pop()
        if t in seen: continue
        seen.add(t); best = max(best, max(t))
        for i in range(len(t) - 1):
            if t[i] <= t[i + 1]: st.append(t[:i] + (t[i] + t[i + 1],) + t[i + 2:])
    return best
check(maxArrayValue, mav_b, lambda: [arr(ri(1, 7), 1, 10)])
P(2789, "maxArrayValue", [["nums", "number[]"]], "number",
"""Any number of times, you may pick an index `i` with `nums[i] ≤ nums[i + 1]`, replace `nums[i + 1]` with `nums[i] + nums[i + 1]`, and delete `nums[i]`.

Return the largest element the array can contain at the end.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶.""", maxArrayValue,
 [[[2, 3, 7, 9, 3]], [[5, 3, 3]], [[9, 1]], [[1]], [[1, 2, 3, 4]], [[4, 3, 2, 1]]]
 + [[arr(ri(1, 40), 1, 20)] for _ in range(4)] + [[arr(3000, 1, 10**6)], [list(range(1, 3001))]])

# ---------------- 2800 ----------------
def merge2(a, b):
    if b in a: return a
    if a in b: return b
    for k in range(min(len(a), len(b)), -1, -1):
        if a.endswith(b[:k]): return a + b[k:]
def minimumString(a, b, c):
    best = None
    for x, y, z in permutations([a, b, c]):
        s = merge2(merge2(x, y), z)
        if best is None or (len(s), s) < (len(best), best): best = s
    return best
def mstr_b(a, b, c):
    abc = sorted(set(a + b + c))
    for L in range(1, len(a) + len(b) + len(c) + 1):
        for t in product(abc, repeat=L):
            t = "".join(t)
            if a in t and b in t and c in t: return t
check(minimumString, mstr_b, lambda: [word(ri(1, 3), "ab"), word(ri(1, 3), "ab"), word(ri(1, 3), "ab")], n=150)
P(2800, "minimumString", [["a", "string"], ["b", "string"], ["c", "string"]], "string",
"""Return the shortest string that contains each of `a`, `b` and `c` as a substring. If several strings have that minimum length, return the lexicographically smallest of them.

Constraints: 1 ≤ a.length, b.length, c.length ≤ 100, all strings consist of lowercase English letters.""", minimumString,
 [["abc", "bca", "aaa"], ["ab", "ba", "aba"], ["a", "a", "a"], ["abc", "b", "c"], ["xyz", "abc", "zab"], ["ca", "ab", "bc"]]
 + [[word(ri(1, 8), "ab"), word(ri(1, 8), "ab"), word(ri(1, 8), "ab")] for _ in range(4)]
 + [[word(100, "ab"), word(100, "ab"), word(100, "abc")], ["a" * 100, "a" * 99 + "b", "b" * 100]])

# ---------------- 2829 ----------------
def minimumSum(n, k):
    m = min(n, k // 2)
    return m * (m + 1) // 2 + (n - m) * (2 * k + n - m - 1) // 2
def msum_b(n, k):
    best = [None]
    def go(start, chosen):
        if len(chosen) == n:
            s = sum(chosen)
            if best[0] is None or s < best[0]: best[0] = s
            return
        for v in range(start, n + k + 1):
            if k - v not in chosen: go(v + 1, chosen | {v})
    go(1, frozenset())
    return best[0]
check(minimumSum, msum_b, lambda: [ri(1, 5), ri(1, 8)], n=100)
P(2829, "minimumSum", [["n", "number"], ["k", "number"]], "number",
"""An array of distinct positive integers is k-avoiding if no two distinct elements in it add up to `k`.

Return the minimum possible sum of a k-avoiding array of length `n`.

Constraints: 1 ≤ n, k ≤ 50.""", minimumSum,
 [[5, 4], [2, 6], [1, 1], [50, 50], [50, 1], [1, 50], [3, 3], [10, 7]] + [[ri(1, 50), ri(1, 50)] for _ in range(4)])

# ---------------- 2834 ----------------
def minimumPossibleSum(n, target):
    return minimumSum(n, target) % MOD
check(minimumPossibleSum, lambda n, k: msum_b(n, k) % MOD, lambda: [ri(1, 5), ri(1, 8)], n=60)
P(2834, "minimumPossibleSum", [["n", "number"], ["target", "number"]], "number",
"""An array `nums` of length `n` is beautiful if its elements are pairwise distinct positive integers and no two different indices `i`, `j` have `nums[i] + nums[j] == target`.

Return the minimum possible sum of a beautiful array of length `n`, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁹, 1 ≤ target ≤ 10⁹.""", minimumPossibleSum,
 [[2, 3], [3, 3], [1, 1], [10**9, 10**9], [10**9, 1], [1, 10**9], [16, 6], [123456789, 987654321]] + [[ri(1, 10**9), ri(1, 10**9)] for _ in range(4)])

# ---------------- 2842 ----------------
def countKSubsequencesWithMaxBeauty(s, k):
    f = sorted(Counter(s).values(), reverse=True)
    if k > len(f): return 0
    x = f[k - 1]; ans = 1
    for v in f:
        if v > x: ans = ans * v % MOD
    gt = sum(1 for v in f if v > x); eq = sum(1 for v in f if v == x); need = k - gt
    return ans * math.comb(eq, need) % MOD * pow(x, need, MOD) % MOD
def cks_b(s, k):
    c = Counter(s); best = -1; cnt = 0
    for chs in combinations(c, k):
        b = sum(c[ch] for ch in chs); w = reduce(lambda p, ch: p * c[ch], chs, 1)
        if b > best: best, cnt = b, w
        elif b == best: cnt += w
    return cnt % MOD
check(countKSubsequencesWithMaxBeauty, cks_b, lambda: [word(ri(1, 12), "abcde"), ri(1, 6)])
P(2842, "countKSubsequencesWithMaxBeauty", [["s", "string"], ["k", "number"]], "number",
"""A k-subsequence of `s` is a subsequence of length `k` whose characters are all different. Let `f(c)` be the number of times character `c` occurs in `s`. The beauty of a k-subsequence is the sum of `f(c)` over its characters.

Return how many k-subsequences have the maximum possible beauty, modulo 10⁹ + 7. Two k-subsequences are different if they use different sets of indices. If `s` has no k-subsequence, return 0.

Constraints: 1 ≤ s.length ≤ 2·10⁴, 1 ≤ k ≤ s.length, `s` consists of lowercase English letters.""", countKSubsequencesWithMaxBeauty,
 [["bcca", 2], ["abbcd", 4], ["aaa", 2], ["z", 1], ["abcdefghijklmnopqrstuvwxyz", 13]]
 + [[word(ri(1, 60), AZ[:ri(1, 26)]), ri(1, 12)] for _ in range(4)]
 + [[word(20000, AZ), 20], [word(10000, AZ[:10]), 5]])

# ---------------- 2844 ----------------
def minimumOperations(num):
    n = len(num); best = n - (1 if '0' in num else 0)
    for end in ("00", "25", "50", "75"):
        j = n - 1
        while j >= 0 and num[j] != end[1]: j -= 1
        i = j - 1
        while i >= 0 and num[i] != end[0]: i -= 1
        if i >= 0: best = min(best, n - i - 2)
    return best
def mo_b(num):
    n = len(num); best = n
    for m in range(1, 1 << n):
        t = "".join(num[i] for i in range(n) if m >> i & 1)
        if int(t) % 25 == 0: best = min(best, n - len(t))
    return best
check(minimumOperations, mo_b, lambda: [str(ri(1, 10**ri(1, 9)))])
P(2844, "minimumOperations", [["num", "string"]], "number",
"""`num` is the decimal form of a non-negative integer, with no leading zeros. In one operation you delete any one digit. If every digit is deleted, the number becomes 0.

Return the minimum number of operations to make the number divisible by 25.

Constraints: 1 ≤ num.length ≤ 100, `num` has only digits and no leading zeros.""", minimumOperations,
 [["2245047"], ["2908305"], ["10"], ["0"], ["1"], ["25"], ["123456789"], ["7"], ["5"]]
 + [[str(ri(1, 9)) + word(ri(0, 30), "0123456789")] for _ in range(4)] + [["1" + "3" * 98 + "5"], [str(ri(1, 9)) + word(99, "0123456789")]])

# ---------------- 2847 ----------------
def smallestNumber(n):
    if n == 1: return "1"
    ds = []
    for d in range(9, 1, -1):
        while n % d == 0: ds.append(str(d)); n //= d
    return "".join(reversed(ds)) if n == 1 else "-1"
def sn_b(n):
    for v in range(1, 10**4):
        if reduce(lambda p, c: p * int(c), str(v), 1) == n: return str(v)
    return "-1"
for v in list(range(1, 300)) + [2**10, 3**6, 2**5 * 3 * 5 * 7]:
    r = smallestNumber(v); b = sn_b(v)
    assert r == b or (b == "-1" and len(r) > 4), (v, r, b)
P(2847, "smallestNumber", [["n", "number"]], "string",
"""Return the smallest positive integer whose digits multiply to exactly `n`, as a decimal string. If no such integer exists, return `"-1"`.

Constraints: 1 ≤ n ≤ 10¹⁵.""", smallestNumber,
 [[105], [7], [44], [1], [10], [11], [2**49], [9**15], [10**15], [3 * 2**3 * 7**5 * 5**4], [999999999999989], [5040]] + [[ri(1, 10**15)] for _ in range(2)])

# ---------------- 2864 ----------------
def maximumOddBinaryNumber(s):
    o = s.count('1'); return '1' * (o - 1) + '0' * (len(s) - o) + '1'
def mob_b(s):
    return max(("".join(p) for p in set(permutations(s)) if p[-1] == '1'))
def mob_g():
    s = word(ri(1, 7), "01")
    return [s if '1' in s else s[:-1] + '1']
check(maximumOddBinaryNumber, mob_b, mob_g)
P(2864, "maximumOddBinaryNumber", [["s", "string"]], "string",
"""`s` is a binary string with at least one `'1'`. Rearrange its characters to form the largest possible odd binary number (leading zeros allowed) and return it as a string of the same length.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of `'0'` and `'1'` and contains at least one `'1'`.""", maximumOddBinaryNumber,
 [["010"], ["0101"], ["1"], ["1111"], ["0001"], ["10000"]] + [mob_g() for _ in range(3)] + [[word(9999, "01") + "1"]])

# ---------------- 2870 ----------------
def minOperations(nums):
    t = 0
    for c in Counter(nums).values():
        if c == 1: return -1
        t += (c + 2) // 3
    return t
def mop_b(nums):
    @lru_cache(None)
    def f(c):
        if c == 0: return 0
        r = [f(c - d) + 1 for d in (2, 3) if c >= d and f(c - d) >= 0]
        return min(r) if r else -1
    t = 0
    for c in Counter(nums).values():
        if f(c) < 0: return -1
        t += f(c)
    return t
check(minOperations, mop_b, lambda: [arr(ri(2, 15), 1, 4)])
P(2870, "minOperations", [["nums", "number[]"]], "number",
"""In one operation you delete two equal elements, or three equal elements, from `nums`. Return the minimum number of operations to make the array empty, or -1 if it cannot be done.

Constraints: 2 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶.""", minOperations,
 [[[2, 3, 3, 2, 2, 4, 2, 3, 4]], [[2, 1, 2, 2, 3, 3]], [[5, 5]], [[1, 2]], [[7] * 4], [[7] * 3]]
 + [[arr(ri(2, 60), 1, 8)] for _ in range(4)] + [[arr(3000, 1, 300)], [[10**6 - i // 5 for i in range(3000)]]])

# ---------------- 2895 ----------------
def minProcessingTime(processorTime, tasks):
    p = sorted(processorTime); t = sorted(tasks, reverse=True)
    return max(p[i] + t[4 * i] for i in range(len(p)))
def mpt_b(processorTime, tasks):
    n = len(processorTime); best = None
    def go(i, rem):
        nonlocal best
        if i == n:
            return 0
        res = None
        for grp in combinations(range(len(rem)), 4):
            cur = processorTime[i] + max(rem[g] for g in grp)
            rest = [rem[j] for j in range(len(rem)) if j not in grp]
            v = max(cur, go(i + 1, rest))
            res = v if res is None else min(res, v)
        return res
    return go(0, tasks)
check(minProcessingTime, mpt_b, lambda: (lambda n: [arr(n, 0, 20), arr(4 * n, 0, 20)])(ri(1, 2)), n=80)
P(2895, "minProcessingTime", [["processorTime", "number[]"], ["tasks", "number[]"]], "number",
"""There are `n` processors with 4 cores each, and `4n` tasks. Processor `i` becomes available at time `processorTime[i]`. Each core runs exactly one task, and task `j` takes `tasks[j]` time units; all cores work in parallel.

Return the minimum time at which all tasks can be finished.

Constraints: 1 ≤ n ≤ 1000, tasks.length = 4n, 0 ≤ processorTime[i], tasks[j] ≤ 10⁹.""", minProcessingTime,
 [[[8, 10], [2, 2, 3, 1, 8, 7, 4, 5]], [[10, 20], [2, 3, 1, 2, 5, 8, 4, 3]], [[0], [1, 1, 1, 1]], [[5, 5, 5], [0] * 12]]
 + [(lambda n: [arr(n, 0, 100), arr(4 * n, 0, 100)])(ri(1, 20)) for _ in range(4)] + [[arr(800, 0, 10**9), arr(3200, 0, 10**6)]])

# ---------------- 2910 ----------------
def minGroupsForValidAssignment(balls):
    cs = list(Counter(balls).values())
    for s in range(min(cs), 0, -1):
        tot = 0
        for c in cs:
            q, r = divmod(c, s)
            if r > q: break
            tot += -(-c // (s + 1))
        else:
            return tot
def mg_b(balls):
    cs = list(Counter(balls).values()); best = None
    for s in range(1, max(cs) + 1):
        tot = 0
        for c in cs:
            opts = [a + b for a in range(c // s + 1) for b in range(c // (s + 1) + 1) if a * s + b * (s + 1) == c]
            if not opts: break
            tot += min(opts)
        else:
            best = tot if best is None else min(best, tot)
    return best
check(minGroupsForValidAssignment, mg_b, lambda: [arr(ri(1, 20), 1, 4)])
P(2910, "minGroupsForValidAssignment", [["balls", "number[]"]], "number",
"""`balls[i]` is the number written on ball `i`. Put every ball into a box so that all balls in one box have the same number, and the sizes of any two boxes differ by at most 1.

Return the minimum number of boxes needed.

Constraints: 1 ≤ balls.length ≤ 3000, 1 ≤ balls[i] ≤ 10⁹.""", minGroupsForValidAssignment,
 [[[3, 2, 3, 2, 3]], [[10, 10, 10, 3, 1, 1]], [[1]], [[5] * 7], [[1, 2, 3, 4]], [[1] * 10 + [2] * 3]]
 + [[arr(ri(1, 80), 1, 5)] for _ in range(4)] + [[arr(3000, 1, 30)], [[1] * 1500 + [2] * 1499 + [3]]])

# ---------------- 2918 ----------------
def minSum(nums1, nums2):
    s1, s2 = sum(nums1), sum(nums2); z1, z2 = nums1.count(0), nums2.count(0)
    a, b = s1 + z1, s2 + z2
    if (a < b and z1 == 0) or (b < a and z2 == 0): return -1
    return max(a, b)
def msm_b(nums1, nums2):
    z1, z2 = nums1.count(0), nums2.count(0); s1, s2 = sum(nums1), sum(nums2)
    for t in range(1, 60):
        ok1 = (t == s1) if z1 == 0 else t >= s1 + z1
        ok2 = (t == s2) if z2 == 0 else t >= s2 + z2
        if ok1 and ok2: return t
    return -1
check(minSum, msm_b, lambda: [arr(ri(1, 4), 0, 4), arr(ri(1, 4), 0, 4)])
P(2918, "minSum", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Replace every 0 in `nums1` and `nums2` with a strictly positive integer (each zero independently) so that the two arrays have equal sums.

Return the minimum possible equal sum, or -1 if it is impossible.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 2000, 0 ≤ nums1[i], nums2[i] ≤ 10⁶.""", minSum,
 [[[3, 2, 0, 1, 0], [6, 5, 0]], [[2, 0, 2, 0], [1, 4]], [[0], [0]], [[1], [1]], [[1], [2]], [[5], [0, 0, 0, 0, 0]], [[5], [0, 0, 0, 0, 0, 0]]]
 + [[arr(ri(1, 20), 0, 5), arr(ri(1, 20), 0, 5)] for _ in range(4)] + [[arr(2000, 0, 10**6), arr(2000, 0, 10**6)]])

# ---------------- 2952 ----------------
def minimumAddedCoins(coins, target):
    c = sorted(coins); reach = 0; i = 0; add = 0
    while reach < target:
        if i < len(c) and c[i] <= reach + 1:
            reach += c[i]; i += 1
        else:
            reach += reach + 1; add += 1
    return add
def mac_b(coins, target):
    def ok(cs):
        b = 1
        for x in cs: b |= b << x
        return all(b >> v & 1 for v in range(1, target + 1))
    for k in range(target + 1):
        for extra in combinations_with_replacement(range(1, target + 1), k):
            if ok(list(coins) + list(extra)): return k
from itertools import combinations_with_replacement
check(minimumAddedCoins, mac_b, lambda: (lambda t: [arr(ri(1, 4), 1, t), t])(ri(1, 12)), n=150)
P(2952, "minimumAddedCoins", [["coins", "number[]"], ["target", "number"]], "number",
"""A value `x` is obtainable if some subsequence of `coins` (each coin used at most once) sums to `x`. Return the minimum number of coins, of any values, you must add to `coins` so that every integer from 1 to `target` is obtainable.

Constraints: 1 ≤ target ≤ 10⁵, 1 ≤ coins.length ≤ 3000, 1 ≤ coins[i] ≤ target.""", minimumAddedCoins,
 [[[1, 4, 10], 19], [[1, 4, 10, 5, 7, 19], 19], [[1, 1, 1], 20], [[1], 1], [[2], 1], [[100000], 100000], [[1, 2, 4, 8], 15]]
 + [(lambda t: [arr(ri(1, 20), 1, t), t])(ri(1, 200)) for _ in range(4)] + [[arr(3000, 1, 10**5), 10**5], [[R.choice([1, 50000, 99999]) for _ in range(3000)], 10**5]])

# ---------------- 2966 ----------------
def divideArray(nums, k):
    a = sorted(nums)
    return all(a[i + 2] - a[i] <= k for i in range(0, len(a), 3))
def da_b(nums, k):
    def go(rest):
        if not rest: return True
        x = rest[0]
        for i, j in combinations(range(1, len(rest)), 2):
            g = [x, rest[i], rest[j]]
            if max(g) - min(g) <= k and go([rest[t] for t in range(1, len(rest)) if t != i and t != j]): return True
        return False
    return go(list(nums))
check(divideArray, da_b, lambda: [arr(3 * ri(1, 3), 1, 12), ri(1, 5)])
P(2966, "divideArray", [["nums", "number[]"], ["k", "number"]], "boolean",
"""The length of `nums` is a multiple of 3. You want to split all of its elements into groups of exactly three, so that within every group the largest and smallest elements differ by at most `k`.

Return `true` if such a split exists, otherwise `false`. (The original task asks for the groups themselves; here only whether they exist is checked.)

Constraints: 3 ≤ nums.length ≤ 3000, nums.length is a multiple of 3, 1 ≤ nums[i], k ≤ 10⁵.""", divideArray,
 [[[1, 3, 4, 8, 7, 9, 3, 5, 1], 2], [[2, 4, 2, 2, 5, 2], 2], [[4, 2, 9, 8, 2, 12, 7, 12, 10, 5, 8, 5, 5, 7, 9, 2, 5, 11], 14], [[1, 1, 1], 1], [[1, 2, 5], 3]]
 + [[arr(3 * ri(1, 20), 1, 30), ri(1, 8)] for _ in range(4)]
 + [[arr(3000, 1, 10**5), 300], [sorted(arr(1200, 1, 10**5)), 10**5]])

# ---------------- 3002 ----------------
def maximumSetSize(nums1, nums2):
    n = len(nums1); a, b = set(nums1), set(nums2); c = a & b
    o1 = min(len(a - b), n // 2); o2 = min(len(b - a), n // 2)
    return min(n, o1 + o2 + len(c))
def mss_b(nums1, nums2):
    n = len(nums1); h = n // 2; best = 0
    for p in combinations(range(n), h):
        for q in combinations(range(n), h):
            best = max(best, len({nums1[i] for i in p} | {nums2[i] for i in q}))
    return best
check(maximumSetSize, mss_b, lambda: (lambda n: [arr(n, 1, 6), arr(n, 1, 6)])(R.choice([2, 4, 6])))
P(3002, "maximumSetSize", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` both have even length `n`. Remove exactly `n / 2` elements from each array, then put all remaining elements of both arrays into a set.

Return the maximum possible size of that set.

Constraints: 2 ≤ n ≤ 3000, n is even, 1 ≤ nums1[i], nums2[i] ≤ 10⁹.""", maximumSetSize,
 [[[1, 2, 1, 2], [1, 1, 1, 1]], [[1, 2, 3, 4, 5, 6], [2, 3, 2, 3, 2, 3]], [[1, 1, 2, 2, 3, 3], [4, 4, 5, 5, 6, 6]], [[1, 1], [1, 1]], [[1, 2], [3, 4]]]
 + [(lambda n: [arr(n, 1, n), arr(n, 1, n)])(2 * ri(1, 30)) for _ in range(4)] + [[arr(2000, 1, 3000), arr(2000, 1, 10**9)]])

# ---------------- 3012 ----------------
def minimumArrayLength(nums):
    m = min(nums)
    if any(x % m for x in nums): return 1
    return (nums.count(m) + 1) // 2
def mal_b(nums):
    @lru_cache(None)
    def f(t):
        best = len(t)
        for i in range(len(t)):
            for j in range(len(t)):
                if i != j and t[i] > 0 and t[j] > 0:
                    r = [t[x] for x in range(len(t)) if x != i and x != j] + [t[i] % t[j]]
                    best = min(best, f(tuple(sorted(r))))
        return best
    return f(tuple(sorted(nums)))
check(minimumArrayLength, mal_b, lambda: [arr(ri(1, 5), 1, 8)], n=150)
P(3012, "minimumArrayLength", [["nums", "number[]"]], "number",
"""`nums` holds positive integers. Any number of times, you may pick two different indices `i` and `j` with `nums[i] > 0` and `nums[j] > 0`, append `nums[i] % nums[j]` to the end of the array, and delete the elements at `i` and `j`.

Return the minimum possible length of the array.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹.""", minimumArrayLength,
 [[[1, 4, 3, 1]], [[5, 5, 5, 10, 5]], [[2, 3, 4]], [[7]], [[3, 3]], [[6, 6, 6, 12]]]
 + [[arr(ri(1, 30), 1, 10)] for _ in range(4)] + [[arr(2000, 1, 10**9)], [[4] * 2999 + [8]]])

# ---------------- 3014 / 3016 ----------------
def minimumPushes(word_):
    f = sorted(Counter(word_).values(), reverse=True)
    return sum(v * (i // 8 + 1) for i, v in enumerate(f))
def mp_b(w):
    f = list(Counter(w).values()); best = None
    for perm in permutations(range(len(f))):   # order letters are placed key by key, round robin
        s = sum(f[l] * (pos // 8 + 1) for pos, l in enumerate(perm))
        best = s if best is None else min(best, s)
    return best
check(minimumPushes, mp_b, lambda: [word(ri(1, 20), AZ[:ri(1, 7)])], n=60)
assert minimumPushes("abcdefghij") == 12
P(3014, "minimumPushes", [["word", "string"]], "number",
"""A phone has keys 2 to 9 (8 keys). You assign each lowercase letter to exactly one key, in any way you like; each key holds an ordered list of letters, and typing the letter in position `p` (1-based) of its key costs `p` pushes. Keys may hold any number of letters.

`word` consists of distinct letters. Choose the assignment that minimises the total pushes to type `word`, and return that total.

Constraints: 1 ≤ word.length ≤ 26, the letters of `word` are distinct lowercase English letters.""", minimumPushes,
 [["abcde"], ["xycdefghij"], ["a"], [AZ], ["abcdefgh"], ["abcdefghi"]] + [["".join(R.sample(AZ, ri(1, 26)))] for _ in range(4)])


def _p3016():
    P(3016, "minimumPushes", [["word", "string"]], "number",
"""A phone has keys 2 to 9 (8 keys). You assign each lowercase letter to exactly one key, in any way you like; each key holds an ordered list of letters, and typing the letter in position `p` (1-based) of its key costs `p` pushes. Keys may hold any number of letters.

Letters of `word` may repeat. Choose the assignment that minimises the total pushes to type `word`, and return that total.

Constraints: 1 ≤ word.length ≤ 2·10⁴, `word` consists of lowercase English letters.""", minimumPushes,
 [["abcde"], ["xyzxyzxyzxyz"], ["aabbccddeeffgghhiiiiii"], ["a"], [AZ], ["z" * 100]]
 + [[word(ri(1, 200), AZ[:ri(1, 26)])] for _ in range(4)] + [[word(20000, AZ)], ["".join(R.choice(AZ[:ri(1, 26)]) for _ in range(10000))]])
_p3016()

# ---------------- 3035 ----------------
def maxPalindromesAfterOperations(words):
    pairs = sum(v // 2 for v in Counter("".join(words)).values()); res = 0
    for L in sorted(len(w) for w in words):
        if pairs >= L // 2: pairs -= L // 2; res += 1
        else: break
    return res
def mpo_b(words):
    chars = "".join(words); lens = [len(w) for w in words]; best = 0
    for p in set(permutations(chars)):
        i = 0; c = 0
        for L in lens:
            w = p[i:i + L]; i += L
            c += w == w[::-1]
        best = max(best, c)
    return best
check(maxPalindromesAfterOperations, mpo_b, lambda: [[word(ri(1, 3), "ab") for _ in range(ri(1, 2))]], n=150)
check(maxPalindromesAfterOperations, mpo_b, lambda: [[word(ri(1, 2), "abc") for _ in range(ri(1, 3))]], n=60)
P(3035, "maxPalindromesAfterOperations", [["words", "string[]"]], "number",
"""Any number of times, you may swap any character of any word with any character of any word (the same word or another, any positions). Word lengths never change.

Return the maximum number of words in `words` that can be palindromes at the same time.

Constraints: 1 ≤ words.length ≤ 1000, 1 ≤ words[i].length ≤ 30, words consist of lowercase English letters.""", maxPalindromesAfterOperations,
 [[["abbb", "ba", "aa"]], [["abc", "ab"]], [["cd", "ef", "a"]], [["a"]], [["ab"]], [["aa", "bb", "ab"]]]
 + [[[word(ri(1, 6), "abc") for _ in range(ri(1, 20))]] for _ in range(4)]
 + [[[word(ri(1, 30), AZ) for _ in range(1000)]]])

# ---------------- 3074 ----------------
def minimumBoxes(apple, capacity):
    need = sum(apple); c = 0
    for x in sorted(capacity, reverse=True):
        need -= x; c += 1
        if need <= 0: return c
def mb_b(apple, capacity):
    s = sum(apple)
    for k in range(1, len(capacity) + 1):
        if any(sum(cs) >= s for cs in combinations(capacity, k)): return k
def mb_g(n, m):
    return [arr(n, 1, 50), arr(m, 1, 50)]
def mb_g2():
    while True:
        g = mb_g(ri(1, 4), ri(1, 7))
        if sum(g[1]) >= sum(g[0]): return g
check(minimumBoxes, mb_b, mb_g2)
P(3074, "minimumBoxes", [["apple", "number[]"], ["capacity", "number[]"]], "number",
"""`apple[i]` is the number of apples in pack `i`, and `capacity[j]` is how many apples box `j` can hold. Apples from one pack may go into different boxes.

Return the minimum number of boxes needed to hold all the apples. It is guaranteed that all boxes together are enough.

Constraints: 1 ≤ apple.length, capacity.length ≤ 50, 1 ≤ apple[i], capacity[j] ≤ 50, sum(capacity) ≥ sum(apple).""", minimumBoxes,
 [[[1, 3, 2], [4, 3, 1, 5, 2]], [[5, 5, 5], [2, 4, 2, 7]], [[1], [1]], [[50] * 50, [50] * 50], [[1], [50, 50]]]
 + [mb_g2() for _ in range(3)] + [[arr(ri(1, 50), 1, 10), arr(50, 1, 50)] for _ in range(2)])

# ---------------- 3075 ----------------
def maximumHappinessSum(happiness, k):
    h = sorted(happiness, reverse=True)
    return sum(max(h[i] - i, 0) for i in range(k))
def mh_b(h, k):
    best = 0
    for p in permutations(range(len(h)), k):
        best = max(best, sum(max(h[x] - t, 0) for t, x in enumerate(p)))
    return best
check(maximumHappinessSum, mh_b, lambda: (lambda n: [arr(n, 1, 6), ri(1, n)])(ri(1, 5)))
P(3075, "maximumHappinessSum", [["happiness", "number[]"], ["k", "number"]], "number",
"""There are `n` children with happiness values `happiness[i]`. You select `k` of them, one per turn. Every time you select a child, the happiness of each child not yet selected drops by 1, but never below 0. The value you collect from a child is its happiness at the moment it is selected.

Return the maximum total collected happiness.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ happiness[i] ≤ 10⁸, 1 ≤ k ≤ n.""", maximumHappinessSum,
 [[[1, 2, 3], 2], [[1, 1, 1, 1], 2], [[2, 3, 4, 5], 1], [[7], 1], [[5, 5, 5, 5, 5], 5]]
 + [(lambda n: [arr(n, 1, 20), ri(1, n)])(ri(1, 40)) for _ in range(4)] + [[arr(2000, 1, 10**8), 1500], [arr(2000, 1, 2000), 2000]])

# ---------------- 3085 ----------------
def minimumDeletions(word_, k):
    f = sorted(Counter(word_).values()); best = None; pre = 0
    for i, base in enumerate(f):
        d = pre + sum(v - base - k for v in f[i:] if v > base + k)
        best = d if best is None else min(best, d)
        pre += base
    return best
def md_b(w, k):
    f = list(Counter(w).values()); best = None
    for t in product(*[range(v + 1) for v in f]):
        nz = [x for x in t if x]
        if nz and max(nz) - min(nz) > k: continue
        d = sum(f) - sum(t)
        best = d if best is None else min(best, d)
    return best
check(minimumDeletions, md_b, lambda: [word(ri(1, 10), "abcd"), ri(0, 3)])
P(3085, "minimumDeletions", [["word", "string"], ["k", "number"]], "number",
"""A string is k-special if, for every two characters that appear in it, their counts differ by at most `k`.

Return the minimum number of characters to delete from `word` to make it k-special.

Constraints: 1 ≤ word.length ≤ 3·10⁴, 0 ≤ k ≤ 10⁵, `word` consists of lowercase English letters.""", minimumDeletions,
 [["aabcaba", 0], ["dabdcbdcdcd", 2], ["aaabaaa", 2], ["a", 0], ["abcabc", 0], ["aab", 100000]]
 + [[word(ri(1, 80), AZ[:ri(1, 6)]), ri(0, 5)] for _ in range(4)]
 + [["".join(R.choice(AZ[:j]) * ri(1, 3000 // j) for j in range(1, 27)), 50], [word(30000, AZ), 0]])

# ---------------- 3088 ----------------
def makeAntiPalindrome(s):
    n = len(s); m = n // 2; a = sorted(s)
    if max(Counter(a).values()) > m: return "-1"
    j = m
    for i in range(m, n):
        if a[i] != a[n - 1 - i]: continue
        while j < n and (a[j] == a[i] or j <= i): j += 1
        a[i], a[j] = a[j], a[i]
    return "".join(a)
def map_b(s):
    n = len(s); best = None
    for p in set(permutations(s)):
        if all(p[i] != p[n - 1 - i] for i in range(n)):
            t = "".join(p)
            if best is None or t < best: best = t
    return best or "-1"
check(makeAntiPalindrome, map_b, lambda: [word(2 * ri(1, 3), "abc")], n=300)
P(3088, "makeAntiPalindrome", [["s", "string"]], "string",
"""A string `t` of even length `n` is an anti-palindrome if `t[i] != t[n - 1 - i]` for every index `i`.

You may swap any two characters of `s` any number of times. Return the lexicographically smallest anti-palindrome you can reach, or `"-1"` if none can be reached.

Constraints: 2 ≤ s.length ≤ 8000, s.length is even, `s` consists of lowercase English letters.""", makeAntiPalindrome,
 [["abca"], ["abba"], ["cccd"], ["ab"], ["aa"], ["aabbbc"], ["zzzyyy"]]
 + [[word(2 * ri(1, 20), AZ[:ri(2, 4)])] for _ in range(4)]
 + [["a" * 4000 + word(4000, "bcd")], [word(6000, AZ)]])

dump(__file__)

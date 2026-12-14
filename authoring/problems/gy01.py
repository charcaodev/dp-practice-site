from pk import *
from functools import cmp_to_key
from itertools import combinations_with_replacement
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 134 Gas Station ----------------
def canCompleteCircuit(gas, cost):
    if sum(gas) < sum(cost): return -1
    tank, start = 0, 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0: tank, start = 0, i + 1
    return start
def gas_all(gas, cost):
    n, ok = len(gas), []
    for s in range(n):
        t = 0
        for k in range(n):
            i = (s + k) % n; t += gas[i] - cost[i]
            if t < 0: break
        else: ok.append(s)
    return ok
def gas_b(gas, cost):
    ok = gas_all(gas, cost); return ok[0] if ok else -1
def gasCase(n, hi):
    while True:
        g, c = arr(n, 0, hi), arr(n, 0, hi)
        if R.random() < .6:
            if sum(g) < sum(c): g, c = c, g
            ex = sum(g) - sum(c) - ri(0, 1)
            while ex > 0:
                i = ri(0, n - 1); d = min(g[i], ex, ri(1, hi)); g[i] -= d; ex -= d
        if len(gas_all(g, c)) <= 1: return [g, c]
check(canCompleteCircuit, gas_b, lambda: gasCase(ri(1, 7), 6))
P(134, "canCompleteCircuit", [["gas", "number[]"], ["cost", "number[]"]], "number",
"""Stations `0..n-1` sit on a circular road. Station `i` gives you `gas[i]` units of fuel, and driving from station `i` to station `i + 1` (from `n - 1` back to `0`) uses `cost[i]` units. Your car starts with an empty tank, which has no capacity limit.

Return the index of the station where you can start and drive once around the whole circle clockwise without the tank ever going negative, or -1 if no start works. The tests guarantee that when a valid start exists, it is unique.

Constraints: 1 ≤ n ≤ 2000, gas.length = cost.length = n, 0 ≤ gas[i], cost[i] ≤ 10⁴.""", canCompleteCircuit,
 [[[2, 3, 4, 5, 1], [3, 4, 5, 1, 2]], [[3, 1, 2], [2, 3, 3]], [[4], [3]], [[0], [0]], [[1, 1], [2, 1]]]
 + [gasCase(ri(2, 40), 20) for _ in range(4)] + [gasCase(2000, 10**4), gasCase(2000, 100)])

# ---------------- 135 Candy ----------------
def candy(ratings):
    n = len(ratings); c = [1] * n
    for i in range(1, n):
        if ratings[i] > ratings[i - 1]: c[i] = c[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if ratings[i] > ratings[i + 1]: c[i] = max(c[i], c[i + 1] + 1)
    return sum(c)
def candy_b(ratings):
    n = len(ratings); c = [1] * n; ch = True
    while ch:
        ch = False
        for i in range(n):
            for j in (i - 1, i + 1):
                if 0 <= j < n and ratings[i] > ratings[j] and c[i] <= c[j]: c[i] = c[j] + 1; ch = True
    return sum(c)
check(candy, candy_b, lambda: [arr(ri(1, 9), 0, 4)])
P(135, "candy", [["ratings", "number[]"]], "number",
"""Children stand in a row, and child `i` has rating `ratings[i]`. Hand out candies so that every child gets at least one, and any child whose rating is strictly higher than a neighbour's gets more candies than that neighbour. Return the minimum total number of candies.

Constraints: 1 ≤ ratings.length ≤ 3000, 0 ≤ ratings[i] ≤ 2·10⁴.""", candy,
 [[[1, 0, 2]], [[1, 2, 2]], [[1, 3, 4, 5, 2]], [[7]], [[5, 5, 5, 5]], [list(range(10, 0, -1))]]
 + [[arr(ri(2, 50), 0, 10)] for _ in range(3)] + [[arr(3000, 0, 20000)], [list(range(1500)) + list(range(1500, 0, -1))]])

# ---------------- 179 Largest Number ----------------
def largestNumber(nums):
    s = sorted(map(str, nums), key=cmp_to_key(lambda a, b: (b + a > a + b) - (b + a < a + b)))
    r = "".join(s)
    return "0" if r[0] == "0" else r
def ln_b(nums):
    return str(max(int("".join(map(str, p))) for p in permutations(nums)))
check(largestNumber, ln_b, lambda: [[R.choice([0, ri(0, 9), ri(0, 99), ri(0, 999)]) for _ in range(ri(1, 6))]])
P(179, "largestNumber", [["nums", "number[]"]], "string",
"""Arrange the non-negative integers in `nums` in some order and concatenate their decimal forms so that the resulting number is as large as possible. Return it as a string, without leading zeros (if the result is zero, return `"0"`).

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 10⁹.""", largestNumber,
 [[[10, 2]], [[3, 30, 34, 5, 9]], [[0, 0]], [[0]], [[121, 12]], [[824, 8247]], [[1000000000, 1, 10]]]
 + [[arr(ri(2, 30), 0, 1000)] for _ in range(3)] + [[arr(100, 0, 10**9)], [[R.choice([3, 30, 34, 303, 330, 3]) for _ in range(100)]]])

# ---------------- 330 Patching Array ----------------
def minPatches(nums, n):
    miss, i, p = 1, 0, 0
    while miss <= n:
        if i < len(nums) and nums[i] <= miss: miss += nums[i]; i += 1
        else: miss += miss; p += 1
    return p
def mp_b(nums, n):
    full = (1 << (n + 1)) - 2
    def reach(lst):
        m = 1
        for x in lst: m |= m << x
        return m & full
    for k in range(0, 10):
        for add in combinations_with_replacement(range(1, n + 1), k):
            if reach(nums + list(add)) == full: return k
from itertools import combinations_with_replacement
check(minPatches, mp_b, lambda: [sorted(arr(ri(0, 4), 1, 12)), ri(1, 14)], 120)
P(330, "minPatches", [["nums", "number[]"], ["n", "number"]], "number",
"""`nums` is sorted in non-decreasing order. You may add ("patch") extra positive integers to it. Return the minimum number of patches needed so that every integer in `[1, n]` equals the sum of some subset of the (patched) array.

Constraints: 0 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁴, nums is sorted, 1 ≤ n ≤ 2³¹ - 1.""", minPatches,
 [[[1, 3], 6], [[1, 5, 10], 20], [[1, 2, 2], 5], [[], 7], [[], 1], [[2], 1], [[1], 2**31 - 1]]
 + [[sorted(arr(ri(1, 30), 1, 100)), ri(1, 5000)] for _ in range(3)] + [[sorted(arr(1000, 1, 10**4)), 2**31 - 1]])

# ---------------- 334 Increasing Triplet Subsequence ----------------
def increasingTriplet(nums):
    a = b = float("inf")
    for x in nums:
        if x <= a: a = x
        elif x <= b: b = x
        else: return True
    return False
def it_b(nums):
    return any(nums[i] < nums[j] < nums[k] for i, j, k in combinations(range(len(nums)), 3))
check(increasingTriplet, it_b, lambda: [arr(ri(1, 8), 0, 5)])
P(334, "increasingTriplet", [["nums", "number[]"]], "boolean",
"""Return `true` if there are indices `i < j < k` with `nums[i] < nums[j] < nums[k]`, and `false` otherwise. Aim for O(n) time and O(1) extra space.

Constraints: 1 ≤ nums.length ≤ 5000, -2³¹ ≤ nums[i] ≤ 2³¹ - 1.""", increasingTriplet,
 [[[3, 1, 4, 1, 5]], [[5, 4, 3, 2, 1]], [[2, 1, 5, 0, 4, 6]], [[1]], [[1, 1, 1, 1]], [[1, 2]], [[5, 6, 1, 2, 0, 3]]]
 + [[arr(ri(3, 15), 0, 5)] for _ in range(3)] + [[list(range(5000, 0, -1))], [list(range(2500, 0, -1)) + [-2**31, 2**31 - 1, 0, 1]]])

# ---------------- 409 Longest Palindrome ----------------
def longestPalindrome(s):
    c = Counter(s); t = sum(v // 2 * 2 for v in c.values())
    return t + (t < len(s))
def lp_b(s):
    best = 0
    for m in range(1, 1 << len(s)):
        sub = [s[i] for i in range(len(s)) if m >> i & 1]
        if sum(v % 2 for v in Counter(sub).values()) <= 1: best = max(best, len(sub))
    return best
check(longestPalindrome, lp_b, lambda: [word(ri(1, 10), "aAbc")])
AL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
P(409, "longestPalindrome", [["s", "string"]], "number",
"""`s` consists of lowercase and uppercase English letters. Return the length of the longest palindrome you can build using some of its letters, each letter of `s` used at most once. Letters are case-sensitive: `"Aa"` is not a palindrome.

Constraints: 1 ≤ s.length ≤ 2000.""", longestPalindrome,
 [["aabbbcD"], ["Aa"], ["z"], ["zzzz"], ["abcde"], ["aaabbbccc"]]
 + [[word(ri(5, 60), "aAbBcC")] for _ in range(3)] + [[word(2000, AL)], [word(2000, "xy")]])

# ---------------- 452 Minimum Number of Arrows ----------------
def findMinArrowShots(points):
    points = sorted(points, key=lambda p: p[1]); k, end = 0, None
    for a, b in points:
        if end is None or a > end: k += 1; end = b
    return k
def fma_b(points):
    cand = sorted({p[1] for p in points})
    for k in range(1, len(points) + 1):
        for c in combinations(cand, k):
            if all(any(a <= x <= b for x in c) for a, b in points): return k
def rint(lo, hi):
    a = ri(lo, hi); return [a, ri(a, hi)]
check(findMinArrowShots, fma_b, lambda: [[rint(0, 12) for _ in range(ri(1, 7))]])
P(452, "findMinArrowShots", [["points", "number[][]"]], "number",
"""Each balloon is a horizontal segment `points[i] = [start, end]` on the x-axis. An arrow shot vertically at position `x` bursts every balloon with `start ≤ x ≤ end`. Return the minimum number of arrows needed to burst all balloons.

Constraints: 1 ≤ points.length ≤ 2000, -2³¹ ≤ start ≤ end ≤ 2³¹ - 1.""", findMinArrowShots,
 [[[[10, 16], [2, 8], [1, 6], [7, 12]]], [[[1, 2], [3, 4], [5, 6], [7, 8]]], [[[1, 2], [2, 3], [3, 4], [4, 5]]],
  [[[0, 0]]], [[[-2**31, 2**31 - 1], [0, 0], [5, 5]]]]
 + [[[rint(-50, 50) for _ in range(ri(2, 40))]] for _ in range(3)]
 + [[[rint(-2**31, 2**31 - 1) for _ in range(700)]], [[rint(0, 10**4) for _ in range(1600)]]])

# ---------------- 517 Super Washing Machines ----------------
def findMinMoves(machines):
    n, t = len(machines), sum(machines)
    if t % n: return -1
    avg = t // n; run = 0; best = 0
    for m in machines:
        d = m - avg; run += d
        best = max(best, abs(run), d)
    return best
def fmm_b(machines):
    n, t = len(machines), sum(machines)
    if t % n: return -1
    goal = tuple([t // n] * n); start = tuple(machines)
    seen = {start}; fr = [start]; d = 0
    while fr:
        if goal in seen: return d
        nxt = []
        for s in fr:
            for ch in product((-1, 0, 1), repeat=n):
                a = list(s); ok = True
                for i, c in enumerate(ch):
                    if c == 0: continue
                    j = i + c
                    if j < 0 or j >= n or s[i] == 0: ok = False; break
                    a[i] -= 1; a[j] += 1
                if ok:
                    u = tuple(a)
                    if u not in seen: seen.add(u); nxt.append(u)
        fr = nxt; d += 1
    return -1
check(findMinMoves, fmm_b, lambda: [arr(ri(1, 4), 0, 4)], 120)
P(517, "findMinMoves", [["machines", "number[]"]], "number",
"""Washing machines stand in a line; machine `i` holds `machines[i]` dresses. In one move you choose any set of machines, and each chosen machine (which must hold at least one dress) passes one dress to one of its adjacent machines; all chosen machines act at the same time. Return the minimum number of moves to make every machine hold the same number of dresses, or -1 if that is impossible.

Constraints: 1 ≤ machines.length ≤ 3000, 0 ≤ machines[i] ≤ 10⁵.""", findMinMoves,
 [[[1, 0, 5]], [[0, 3, 0]], [[0, 2, 0]], [[4]], [[3, 3, 3]], [[0, 0, 11, 5]], [[10, 0, 0, 0, 0]]]
 + [[arr(ri(2, 40), 0, 20)] for _ in range(3)]
 + [[(lambda a: a[:-1] + [a[-1] + (-sum(a)) % len(a)])(arr(3000, 0, 10**5))], [arr(3000, 0, 10**5)]])

# ---------------- 555 Split Concatenated Strings ----------------
def splitLoopedString(strs):
    best_s = [max(s, s[::-1]) for s in strs]; res = ""
    n = len(strs)
    for i in range(n):
        rest = "".join(best_s[i + 1:]) + "".join(best_s[:i])
        for s in (strs[i], strs[i][::-1]):
            for k in range(len(s)):
                c = s[k:] + rest + s[:k]
                if c > res: res = c
    return res
def slp_b(strs):
    res = ""
    for ch in product((0, 1), repeat=len(strs)):
        t = "".join(s[::-1] if c else s for s, c in zip(strs, ch))
        for k in range(len(t)): res = max(res, t[k:] + t[:k])
    return res
check(splitLoopedString, slp_b, lambda: [[word(ri(1, 3), "abc") for _ in range(ri(1, 4))]])
P(555, "splitLoopedString", [["strs", "string[]"]], "string",
"""Join the strings of `strs` into a loop in their given order; before joining, you may reverse any of them independently. Then cut the loop at any one point and unroll it into a regular string starting at the cut. Return the lexicographically largest string you can obtain.

Constraints: 1 ≤ strs.length ≤ 100, 1 ≤ strs[i].length ≤ 100, total length ≤ 300, strs[i] consists of lowercase English letters.""", splitLoopedString,
 [[["abc", "xyz"]], [["ab", "ba"]], [["a"]], [["zz", "zz"]], [["lc", "evol", "cdy"]]]
 + [[[word(ri(1, 4), "abcz") for _ in range(ri(2, 8))]] for _ in range(3)]
 + [[[word(3, "abcdefghijklmnopqrstuvwxyz") for _ in range(100)]], [[word(ri(1, 3), "yz") for _ in range(100)]]])

# ---------------- 561 Array Partition ----------------
def arrayPairSum(nums): return sum(sorted(nums)[::2])
def aps_b(nums):
    def go(a):
        if not a: return 0
        return max(min(a[0], a[j]) + go(a[1:j] + a[j + 1:]) for j in range(1, len(a)))
    return go(nums)
check(arrayPairSum, aps_b, lambda: [arr(2 * ri(1, 4), -5, 5)])
P(561, "arrayPairSum", [["nums", "number[]"]], "number",
"""`nums` has `2n` integers. Split them into `n` pairs so that the sum of `min(a, b)` over all pairs `(a, b)` is as large as possible, and return that sum.

Constraints: 1 ≤ n ≤ 2500, nums.length = 2n, -10⁴ ≤ nums[i] ≤ 10⁴.""", arrayPairSum,
 [[[1, 4, 3, 2]], [[6, 2, 6, 5, 1, 2]], [[-1, -1]], [[0, 10000]], [[3, 3, 3, 3]]]
 + [[arr(2 * ri(1, 20), -100, 100)] for _ in range(3)] + [[arr(5000, -10**4, 10**4)]])

# ---------------- 605 Can Place Flowers ----------------
def canPlaceFlowers(flowerbed, n):
    f = [0] + flowerbed + [0]; c = 0
    for i in range(1, len(f) - 1):
        if f[i - 1] == f[i] == f[i + 1] == 0: f[i] = 1; c += 1
    return c >= n
def cpf_b(flowerbed, n):
    L = len(flowerbed); best = 0
    for m in range(1 << L):
        f = [flowerbed[i] | (m >> i & 1) for i in range(L)]
        if any(m >> i & 1 and flowerbed[i] for i in range(L)): continue
        if any(f[i] and f[i + 1] for i in range(L - 1)): continue
        best = max(best, bin(m).count("1"))
    return best >= n
def fbed(L):
    f = []
    for _ in range(L): f.append(1 if (not f or f[-1] == 0) and R.random() < .3 else 0)
    return f
def cpf_max(f):
    g = [0] + f + [0]; c = 0
    for i in range(1, len(g) - 1):
        if g[i - 1] == g[i] == g[i + 1] == 0: g[i] = 1; c += 1
    return c
check(canPlaceFlowers, cpf_b, lambda: [fbed(ri(1, 9)), ri(0, 4)])
P(605, "canPlaceFlowers", [["flowerbed", "number[]"], ["n", "number"]], "boolean",
"""A row of plots is given as `flowerbed`, where `1` means the plot already has a flower and `0` means it is empty. No two flowers may be in adjacent plots, and the given bed already obeys this. Return `true` if `n` new flowers can be planted without breaking the rule.

Constraints: 1 ≤ flowerbed.length ≤ 8000, flowerbed[i] is 0 or 1 with no two adjacent 1s, 0 ≤ n ≤ flowerbed.length.""", canPlaceFlowers,
 [[[1, 0, 0, 0, 1], 1], [[1, 0, 0, 0, 1], 2], [[0, 0, 1, 0, 0], 2], [[0], 1], [[1], 0], [[1], 1], [[0, 0], 2]]
 + [[fbed(ri(5, 40)), ri(0, 8)] for _ in range(3)] + [(lambda f: [f, cpf_max(f)])(fbed(8000)), (lambda f: [f, cpf_max(f) + 1])(fbed(8000))])

# ---------------- 624 Maximum Distance in Arrays ----------------
def maxDistance(arrays):
    lo, hi = arrays[0][0], arrays[0][-1]; best = 0
    for a in arrays[1:]:
        best = max(best, a[-1] - lo, hi - a[0])
        lo, hi = min(lo, a[0]), max(hi, a[-1])
    return best
def md_b(arrays):
    return max(abs(x - y) for i, j in permutations(range(len(arrays)), 2) for x in arrays[i] for y in arrays[j])
def sarrs(m, k, lo, hi): return [sorted(arr(ri(1, k), lo, hi)) for _ in range(m)]
check(maxDistance, md_b, lambda: [sarrs(ri(2, 5), 3, -10, 10)])
P(624, "maxDistance", [["arrays", "number[][]"]], "number",
"""You are given `m` arrays, each sorted in ascending order. Pick two integers from two different arrays and return the largest possible value of `|a - b|`.

Constraints: 2 ≤ m ≤ 10⁴, 1 ≤ arrays[i].length ≤ 500, total length ≤ 4000, -10⁴ ≤ arrays[i][j] ≤ 10⁴, each array is sorted ascending.""", maxDistance,
 [[[[1, 2, 3], [4, 5], [1, 2, 3]]], [[[1], [1]]], [[[1, 5], [3, 4]]], [[[-10000, 10000], [0]]], [[[2], [-3, 9]]]]
 + [[sarrs(ri(2, 20), 5, -100, 100)] for _ in range(3)] + [[sarrs(1500, 2, -10**4, 10**4)]])

# ---------------- 625 Minimum Factorization ----------------
def smallestFactorization(num):
    if num < 10: return num
    ds = []
    for d in range(9, 1, -1):
        while num % d == 0: ds.append(d); num //= d
    if num != 1: return 0
    r = int("".join(map(str, sorted(ds))))
    return r if r < 2**31 else 0
def sf_b(num):
    if num < 10: return num
    best = None
    def go(rem, lo, digs):
        nonlocal best
        if rem == 1:
            v = int("".join(map(str, digs)))
            if best is None or v < best: best = v
            return
        for d in range(lo, 10):
            if rem % d == 0: go(rem // d, d, digs + [d])
    go(num, 2, [])
    return best if best is not None and best < 2**31 else 0
check(smallestFactorization, sf_b, lambda: [ri(1, 3000)], 300)
assert smallestFactorization(48) == 68 and smallestFactorization(15) == 35 and smallestFactorization(11) == 0
P(625, "smallestFactorization", [["num", "number"]], "number",
"""Return the smallest positive integer whose decimal digits multiply to exactly `num`. If no such integer exists, or the smallest one does not fit in a signed 32-bit integer (is greater than 2³¹ - 1), return 0.

Constraints: 1 ≤ num ≤ 2³¹ - 1.""", smallestFactorization,
 [[48], [15], [11], [1], [7], [10], [100], [2**31 - 1], [2**30], [9**9], [8**10], [3**19], [362880]])

# ---------------- 649 Dota2 Senate ----------------
def predictPartyVictory(senate):
    n = len(senate); r = deque(); d = deque()
    for i, c in enumerate(senate): (r if c == "R" else d).append(i)
    while r and d:
        a, b = r.popleft(), d.popleft()
        if a < b: r.append(a + n)
        else: d.append(b + n)
    return "Radiant" if r else "Dire"
def pv_b(senate):
    s = list(senate); alive = [True] * len(s)
    while True:
        for i in range(len(s)):
            if not alive[i]: continue
            opp = "D" if s[i] == "R" else "R"
            if not any(alive[j] and s[j] == opp for j in range(len(s))):
                return "Radiant" if s[i] == "R" else "Dire"
            for k in range(1, len(s) + 1):
                j = (i + k) % len(s)
                if alive[j] and s[j] == opp: alive[j] = False; break
check(predictPartyVictory, pv_b, lambda: [word(ri(1, 12), "RD")])
P(649, "predictPartyVictory", [["senate", "string"]], "string",
"""Senators of two parties, Radiant (`'R'`) and Dire (`'D'`), vote in rounds. In each round the senators act one by one in the order of the string; a senator who has lost their rights is skipped. When acting, a senator may either take away the voting rights of one other senator (for all later rounds and the rest of this one), or, if every senator who still has rights belongs to their own party, announce victory for that party. Rounds repeat until someone announces victory.

Assuming every senator plays optimally for their party, return `"Radiant"` or `"Dire"`, the party that wins.

Constraints: 1 ≤ senate.length ≤ 10⁴, senate consists of 'R' and 'D'.""", predictPartyVictory,
 [["RD"], ["RDD"], ["DRRDRDRDRDDRDRDR"], ["R"], ["DDDD"], ["DRRR"]]
 + [[word(ri(3, 40), "RD")] for _ in range(3)] + [[word(10**4, "RD")], ["R" * 4999 + "D" * 5000 + "R"]])

# ---------------- 670 Maximum Swap ----------------
def maximumSwap(num):
    d = list(str(num)); last = {c: i for i, c in enumerate(d)}
    for i, c in enumerate(d):
        for k in "9876543210":
            if k <= c: break
            if last.get(k, -1) > i:
                j = last[k]; d[i], d[j] = d[j], d[i]; return int("".join(d))
    return num
def ms_b(num):
    d = list(str(num)); best = num
    for i, j in combinations(range(len(d)), 2):
        e = d[:]; e[i], e[j] = e[j], e[i]; best = max(best, int("".join(e)))
    return best
check(maximumSwap, ms_b, lambda: [ri(0, 10**ri(1, 8))])
P(670, "maximumSwap", [["num", "number"]], "number",
"""You may swap two digits of the non-negative integer `num` at most once. Return the largest number you can get.

Constraints: 0 ≤ num ≤ 10⁸.""", maximumSwap,
 [[2736], [9973], [1993], [0], [98368], [100000000], [99999999], [12345678], [10909091]] + [[ri(0, 10**8)] for _ in range(3)])

# ---------------- 738 Monotone Increasing Digits ----------------
def monotoneIncreasingDigits(n):
    d = list(map(int, str(n))); mark = len(d)
    for i in range(len(d) - 1, 0, -1):
        if d[i - 1] > d[i]: d[i - 1] -= 1; mark = i
    for i in range(mark, len(d)): d[i] = 9
    return int("".join(map(str, d)))
def mid_b(n):
    while list(str(n)) != sorted(str(n)): n -= 1
    return n
check(monotoneIncreasingDigits, mid_b, lambda: [ri(0, 5000)], 300)
P(738, "monotoneIncreasingDigits", [["n", "number"]], "number",
"""A number has monotone increasing digits when each digit is less than or equal to the digit to its right. Return the largest such number that is at most `n`.

Constraints: 0 ≤ n ≤ 10⁹.""", monotoneIncreasingDigits,
 [[10], [1234], [332], [0], [9], [1000000000], [120], [987654321], [111110], [668841]] + [[ri(0, 10**9)] for _ in range(3)])

# ---------------- 757 Set Intersection Size At Least Two ----------------
def intersectionSizeTwo(intervals):
    iv = sorted(intervals, key=lambda x: (x[1], -x[0])); a = b = -1; k = 0   # a < b: last two chosen
    for l, r in iv:
        if l > b: k += 2; a, b = r - 1, r
        elif l > a: k += 1; a, b = b, r
    return k
def ist_b(intervals):
    pts = range(min(i[0] for i in intervals), max(i[1] for i in intervals) + 1)
    for k in range(2, 2 * len(intervals) + 1):
        for c in combinations(pts, k):
            if all(sum(l <= x <= r for x in c) >= 2 for l, r in intervals): return k
def iv2(lo, hi):
    a = ri(lo, hi - 1); return [a, ri(a + 1, hi)]
check(intersectionSizeTwo, ist_b, lambda: [[iv2(0, 8) for _ in range(ri(1, 4))]], 150)
P(757, "intersectionSizeTwo", [["intervals", "number[][]"]], "number",
"""Each `intervals[i] = [start, end]` is the set of all integers from `start` to `end` inclusive. Return the minimum size of a set of integers that contains at least two integers from every interval.

Constraints: 1 ≤ intervals.length ≤ 2000, 0 ≤ start < end ≤ 10⁸.""", intersectionSizeTwo,
 [[[[1, 3], [3, 7], [8, 9]]], [[[1, 3], [1, 4], [2, 5], [3, 5]]], [[[1, 2], [2, 3], [2, 4], [4, 5]]], [[[0, 1]]], [[[5, 6], [5, 6], [5, 6]]]]
 + [[[iv2(0, 30) for _ in range(ri(2, 20))]] for _ in range(3)] + [[[iv2(0, 10**8) for _ in range(800)]], [[iv2(0, 5000) for _ in range(1600)]]])

# ---------------- 781 Rabbits in Forest ----------------
def numRabbits(answers):
    return sum(-(-c // (x + 1)) * (x + 1) for x, c in Counter(answers).items())
def nr_b(answers):
    open_ = Counter(); tot = 0   # open_[x] = free slots in current group of colour-answer x
    for x in answers:
        if open_[x]: open_[x] -= 1
        else: tot += x + 1; open_[x] = x
    return tot
check(numRabbits, nr_b, lambda: [arr(ri(1, 10), 0, 3)])
assert numRabbits([1, 1, 2]) == 5 and numRabbits([10, 10, 10]) == 11 and numRabbits([0, 0]) == 2
P(781, "numRabbits", [["answers", "number[]"]], "number",
"""Every rabbit in a forest has a colour. You asked some of them "how many other rabbits share your colour?" and `answers[i]` is the reply of the `i`-th rabbit asked. All replies are truthful. Return the minimum possible number of rabbits in the forest.

Constraints: 1 ≤ answers.length ≤ 1000, 0 ≤ answers[i] < 1000.""", numRabbits,
 [[[1, 1, 2]], [[10, 10, 10]], [[0, 0, 1, 1, 1]], [[0]], [[999]], [[2] * 7]]
 + [[arr(ri(5, 40), 0, 5)] for _ in range(3)] + [[arr(1000, 0, 999)], [arr(1000, 0, 10)]])

# ---------------- 807 Max Increase to Keep City Skyline ----------------
def maxIncreaseKeepingSkyline(grid):
    rm = [max(r) for r in grid]; cm = [max(c) for c in zip(*grid)]
    return sum(min(rm[i], cm[j]) - grid[i][j] for i in range(len(grid)) for j in range(len(grid)))
def mik_b(g):
    n = len(g); g = [r[:] for r in g]
    sky = lambda: ([max(r) for r in g], [max(c) for c in zip(*g)])
    s0 = sky(); tot = 0
    for i in range(n):
        for j in range(n):
            while True:
                g[i][j] += 1
                if sky() != s0: g[i][j] -= 1; break
                tot += 1
    return tot
check(maxIncreaseKeepingSkyline, mik_b, lambda: (lambda n: [grid(n, n, 0, 6)])(ri(2, 4)), 100)
P(807, "maxIncreaseKeepingSkyline", [["grid", "number[][]"]], "number",
"""`grid` is an `n x n` city plan where `grid[r][c]` is the height of the building in that block. The skyline seen from the left or right is the maximum of each row; seen from the top or bottom it is the maximum of each column. You may raise any buildings by any amounts as long as none of those skylines changes. Return the maximum total amount of height you can add.

Constraints: 2 ≤ n ≤ 50, 0 ≤ grid[r][c] ≤ 100.""", maxIncreaseKeepingSkyline,
 [[[[3, 0, 8, 4], [2, 4, 5, 7], [9, 2, 6, 3], [0, 3, 1, 0]]], [[[0, 0], [0, 0]]], [[[1, 2], [3, 4]]], [[[100, 100], [100, 100]]]]
 + [(lambda n: [grid(n, n, 0, 20)])(ri(2, 10)) for _ in range(3)] + [[grid(50, 50, 0, 100)]])

# ---------------- 846 Hand of Straights ----------------
def isNStraightHand(hand, groupSize):
    if len(hand) % groupSize: return False
    c = Counter(hand)
    for x in sorted(c):
        k = c[x]
        if k:
            for y in range(x, x + groupSize):
                if c[y] < k: return False
                c[y] -= k
    return True
def ns_b(hand, g):
    if len(hand) % g: return False
    def go(a):
        if not a: return True
        for grp in set(combinations(sorted(a), g)):
            if all(grp[i] + 1 == grp[i + 1] for i in range(g - 1)):
                rest = list(a)
                for v in grp: rest.remove(v)
                if go(rest): return True
        return False
    return go(hand)
check(isNStraightHand, ns_b, lambda: [arr(ri(1, 8), 0, 5), ri(1, 4)], 150)
def straightHand(groups, g, lo, hi):
    h = []
    for _ in range(groups):
        s = ri(lo, hi); h += list(range(s, s + g))
    R.shuffle(h); return h
P(846, "isNStraightHand", [["hand", "number[]"], ["groupSize", "number"]], "boolean",
"""`hand[i]` is the value on card `i`. Return `true` if all the cards can be split into groups of exactly `groupSize` cards where each group consists of `groupSize` consecutive values.

Constraints: 1 ≤ hand.length ≤ 4000, 0 ≤ hand[i] ≤ 10⁹, 1 ≤ groupSize ≤ hand.length.""", isNStraightHand,
 [[[1, 2, 3, 6, 2, 3, 4, 7, 8], 3], [[1, 2, 3, 4, 5], 4], [[5, 1], 1], [[3], 1], [[1, 1, 2, 2], 2], [[1, 2, 4, 5], 2]]
 + [[straightHand(ri(2, 6), 3, 0, 8), 3] for _ in range(2)] + [[arr(12, 0, 4), 3]]
 + [[straightHand(500, 4, 0, 10**9 - 10), 4], [(lambda h: h[:-1] + [h[-1] + 1])(straightHand(800, 5, 0, 300)), 5]])

# ---------------- 860 Lemonade Change ----------------
def lemonadeChange(bills):
    f = t = 0
    for b in bills:
        if b == 5: f += 1
        elif b == 10:
            if not f: return False
            f -= 1; t += 1
        else:
            if t and f: t -= 1; f -= 1
            elif f >= 3: f -= 3
            else: return False
    return True
def lc_b(bills):
    @lru_cache(None)
    def go(i, f, t):
        if i == len(bills): return True
        b = bills[i]
        if b == 5: return go(i + 1, f + 1, t)
        if b == 10: return f > 0 and go(i + 1, f - 1, t + 1)
        return (t > 0 and f > 0 and go(i + 1, f - 1, t - 1)) or (f >= 3 and go(i + 1, f - 3, t))
    return go(0, 0, 0)
check(lemonadeChange, lc_b, lambda: [[R.choice([5, 5, 10, 20]) for _ in range(ri(1, 10))]])
P(860, "lemonadeChange", [["bills", "number[]"]], "boolean",
"""A lemonade costs $5. Customers arrive in order and each pays with one bill from `bills` (a $5, $10 or $20 bill). You start with no money and must give each customer exact change from the bills you have collected so far. Return `true` if you can give everyone correct change.

Constraints: 1 ≤ bills.length ≤ 8000, bills[i] is 5, 10 or 20.""", lemonadeChange,
 [[[5, 5, 5, 10, 20]], [[5, 5, 10, 10, 20]], [[5, 5, 5, 10, 20, 20]], [[10]], [[5]], [[5, 5, 5, 20, 5, 10]]]
 + [[[R.choice([5, 5, 10, 20]) for _ in range(ri(5, 30))]] for _ in range(3)]
 + [[[R.choice([5, 5, 5, 10, 20]) for _ in range(6500)]], [[5] * 4000 + [10, 20] * 2000]])

# ---------------- 910 Smallest Range II ----------------
def smallestRangeII(nums, k):
    a = sorted(nums); best = a[-1] - a[0]
    for i in range(len(a) - 1):
        hi = max(a[i] + k, a[-1] - k); lo = min(a[0] + k, a[i + 1] - k)
        best = min(best, hi - lo)
    return best
def sr_b(nums, k):
    return min(max(v) - min(v) for v in product(*[(x - k, x + k) for x in nums]))
check(smallestRangeII, sr_b, lambda: [arr(ri(1, 7), 0, 12), ri(0, 8)])
P(910, "smallestRangeII", [["nums", "number[]"], ["k", "number"]], "number",
"""For every index `i`, change `nums[i]` to either `nums[i] + k` or `nums[i] - k` (you must pick one of the two). Return the minimum possible difference between the maximum and minimum of the resulting array.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁴, 0 ≤ k ≤ 10⁴.""", smallestRangeII,
 [[[1, 3, 6], 3], [[0, 10], 2], [[5], 4], [[7, 7, 7], 100], [[1, 10000], 0], [[4, 1, 8, 10], 3]]
 + [[arr(ri(2, 30), 0, 100), ri(0, 60)] for _ in range(3)] + [[arr(3000, 0, 10**4), ri(0, 10**4)], [arr(3000, 0, 10**4), 2500]])

# ---------------- 945 Minimum Increment to Make Array Unique ----------------
def minIncrementForUnique(nums):
    nxt = 0; t = 0
    for x in sorted(nums):
        if x < nxt: t += nxt - x; nxt += 1
        else: nxt = x + 1
    return t
def mi_b(nums):
    best = None
    for p in set(permutations(nums)):
        used = set(); t = 0
        for x in p:
            y = x
            while y in used: y += 1
            used.add(y); t += y - x
        best = t if best is None else min(best, t)
    return best
check(minIncrementForUnique, mi_b, lambda: [arr(ri(1, 6), 0, 4)])
P(945, "minIncrementForUnique", [["nums", "number[]"]], "number",
"""In one move you pick an index `i` and increase `nums[i]` by 1. Return the minimum number of moves needed to make all values in `nums` distinct.

Constraints: 1 ≤ nums.length ≤ 5000, 0 ≤ nums[i] ≤ 10⁵.""", minIncrementForUnique,
 [[[1, 2, 2]], [[3, 2, 1, 2, 1, 7]], [[0]], [[5, 5, 5, 5]], [[0, 1, 2, 3]]]
 + [[arr(ri(5, 40), 0, 10)] for _ in range(3)] + [[arr(3500, 0, 10**5)], [[10**5] * 1500 + arr(400, 0, 10**5)]])

# ---------------- 954 Array of Doubled Pairs ----------------
def canReorderDoubled(arr_):
    c = Counter(arr_)
    for x in sorted(c, key=abs):
        if c[x] > c[2 * x]: return False
        c[2 * x] -= c[x]
    return True
def crd_b(a):
    def go(a):
        if not a: return True
        x = a[0]
        for j in range(1, len(a)):
            if a[j] == 2 * x or x == 2 * a[j]:
                if go(a[1:j] + a[j + 1:]): return True
        return False
    return go(a)
check(canReorderDoubled, crd_b, lambda: [[R.choice([-4, -2, -1, 0, 1, 2, 3, 4, 6, 8]) for _ in range(2 * ri(1, 4))]], 300)
def dblCase(m, lo, hi):
    a = []
    for _ in range(m):
        x = ri(lo, hi); a += [x, 2 * x]
    R.shuffle(a); return a
P(954, "canReorderDoubled", [["arr", "number[]"]], "boolean",
"""`arr` has even length. Return `true` if its elements can be reordered so that `arr[2i + 1] = 2 · arr[2i]` for every `0 ≤ i < arr.length / 2`, and `false` otherwise.

Constraints: 2 ≤ arr.length ≤ 4000, arr.length is even, -10⁵ ≤ arr[i] ≤ 10⁵.""", canReorderDoubled,
 [[[3, 1, 3, 6]], [[2, 1, 2, 6]], [[4, -2, 2, -4]], [[0, 0]], [[0, 1]], [[1, 2, 4, 8]], [[1, 2, 2, 4, 4, 8]]]
 + [[dblCase(ri(2, 10), -8, 8)] for _ in range(3)] + [[arr(2 * ri(2, 6), -3, 3)]]
 + [[dblCase(2000, -50000, 50000)], [(lambda a: a[:-1] + [a[-1] + 1])(dblCase(2000, 1, 50))]])

# ---------------- 955 Delete Columns to Make Sorted II ----------------
def minDeletionSize(strs):
    n, m = len(strs), len(strs[0]); done = [False] * (n - 1); k = 0
    for j in range(m):
        if any(not done[i] and strs[i][j] > strs[i + 1][j] for i in range(n - 1)): k += 1; continue
        for i in range(n - 1):
            if strs[i][j] < strs[i + 1][j]: done[i] = True
    return k
def mds_b(strs):
    m = len(strs[0]); best = m
    for mask in range(1 << m):
        keep = [j for j in range(m) if mask >> j & 1]
        rows = ["".join(s[j] for j in keep) for s in strs]
        if rows == sorted(rows): best = min(best, m - len(keep))
    return best
check(minDeletionSize, mds_b, lambda: (lambda n, m: [[word(m, "abc") for _ in range(n)]])(ri(1, 5), ri(1, 6)))
P(955, "minDeletionSize", [["strs", "string[]"]], "number",
"""All strings in `strs` have the same length. Deleting a column index removes the character at that index from every string. Return the minimum number of columns to delete so that the resulting strings are in non-decreasing lexicographic order (`strs[0] ≤ strs[1] ≤ ...`).

Constraints: 1 ≤ strs.length ≤ 100, 1 ≤ strs[i].length ≤ 100, all strings have equal length and consist of lowercase English letters.""", minDeletionSize,
 [[["ca", "bb", "ac"]], [["xc", "yb", "za"]], [["zyx", "wvu", "tsr"]], [["a"]], [["abc", "abc"]], [["ba", "ab"]]]
 + [(lambda n, m: [[word(m, "abc") for _ in range(n)]])(ri(2, 8), ri(2, 10)) for _ in range(3)]
 + [[sorted(word(100, "ab") for _ in range(100))], [[word(100, AZ[:26]) for _ in range(100)]]])
# ---------------- 976 Largest Perimeter Triangle ----------------
def largestPerimeter(nums):
    a = sorted(nums, reverse=True)
    for i in range(len(a) - 2):
        if a[i] < a[i + 1] + a[i + 2]: return a[i] + a[i + 1] + a[i + 2]
    return 0
def lpt_b(nums):
    return max([sum(t) for t in combinations(nums, 3) if 2 * max(t) < sum(t)], default=0)
check(largestPerimeter, lpt_b, lambda: [arr(ri(3, 8), 1, 15)])
P(976, "largestPerimeter", [["nums", "number[]"]], "number",
"""Pick three of the side lengths in `nums` (three different indices) that form a triangle with positive area, and return the largest possible perimeter. If no three lengths can form such a triangle, return 0.

Constraints: 3 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶.""", largestPerimeter,
 [[[2, 1, 2]], [[1, 2, 1, 10]], [[3, 6, 2, 3]], [[1, 1, 2]], [[5, 5, 5]], [[1, 2, 4, 8, 16, 32]]]
 + [[arr(ri(3, 30), 1, 50)] for _ in range(3)] + [[arr(3000, 1, 10**6)], [[2**i for i in range(20)] * 3 + [1]]])

# ---------------- 984 String Without AAA or BBB ----------------
def strWithout3a3b(a, b):
    @lru_cache(None)
    def ok(a, b, last, run):
        if a == 0 and b == 0: return True
        return (a > 0 and not (last == "a" and run == 2) and ok(a - 1, b, "a", run + 1 if last == "a" else 1)) or \
               (b > 0 and not (last == "b" and run == 2) and ok(a, b - 1, "b", run + 1 if last == "b" else 1))
    out = []; last, run = "", 0
    while a or b:
        if a > 0 and not (last == "a" and run == 2) and ok(a - 1, b, "a", run + 1 if last == "a" else 1):
            run = run + 1 if last == "a" else 1; last = "a"; a -= 1
        else:
            run = run + 1 if last == "b" else 1; last = "b"; b -= 1
        out.append(last)
    return "".join(out)
def sw_b(a, b):
    for s in sorted("".join(p) for p in set(permutations("a" * a + "b" * b))):
        if "aaa" not in s and "bbb" not in s: return s
check(strWithout3a3b, sw_b, lambda: (lambda a: [a, ri(max(0, (a - 1) // 2), min(2 * a + 2, 8 - a))])(ri(0, 5)), 150)
P(984, "strWithout3a3b", [["a", "number"], ["b", "number"]], "string",
"""Build a string of length `a + b` that contains exactly `a` letters `'a'` and `b` letters `'b'`, and contains neither `"aaa"` nor `"bbb"` as a substring. Many such strings may exist; return the lexicographically smallest one. The tests guarantee that at least one exists.

Constraints: 0 ≤ a, b ≤ 100, and a valid string exists.""", strWithout3a3b,
 [[1, 2], [4, 1], [3, 3], [0, 1], [2, 0], [0, 2], [100, 50], [49, 100], [100, 100], [7, 13], [30, 61]])

# ---------------- 991 Broken Calculator ----------------
def brokenCalc(startValue, target):
    k = 0
    while target > startValue:
        target = target // 2 if target % 2 == 0 else target + 1; k += 1
    return k + startValue - target
def bc_b(s, t):
    seen = {s}; fr = [s]; d = 0
    while True:
        if t in seen and t in fr: return d
        nxt = []
        for x in fr:
            for y in (2 * x, x - 1):
                if 0 < y <= 2 * max(s, t) + 2 and y not in seen: seen.add(y); nxt.append(y)
        fr = nxt; d += 1
check(brokenCalc, bc_b, lambda: [ri(1, 40), ri(1, 100)], 300)
P(991, "brokenCalc", [["startValue", "number"], ["target", "number"]], "number",
"""A calculator shows `startValue` and has only two buttons: one doubles the displayed number, the other subtracts 1 from it. Return the minimum number of presses needed to display `target`.

Constraints: 1 ≤ startValue, target ≤ 10⁹.""", brokenCalc,
 [[2, 3], [5, 8], [3, 10], [7, 7], [10, 1], [1, 10**9], [10**9, 1], [1024, 1], [3, 1000000000], [ri(1, 10**9), ri(1, 10**9)], [ri(1, 1000), ri(1, 10**9)]])

# ---------------- 1005 Maximize Sum After K Negations ----------------
def largestSumAfterKNegations(nums, k):
    a = sorted(nums)
    for i in range(len(a)):
        if k and a[i] < 0: a[i] = -a[i]; k -= 1
    s = sum(a)
    return s - 2 * min(a) if k % 2 else s
def lsk_b(nums, k):
    states = {tuple(nums)}
    for _ in range(k):
        states = {s[:i] + (-s[i],) + s[i + 1:] for s in states for i in range(len(s))}
    return max(sum(s) for s in states)
check(largestSumAfterKNegations, lsk_b, lambda: [arr(ri(1, 4), -6, 6), ri(1, 5)])
P(1005, "largestSumAfterKNegations", [["nums", "number[]"], ["k", "number"]], "number",
"""Perform exactly `k` operations on `nums`; each operation picks an index `i` and replaces `nums[i]` with `-nums[i]` (the same index may be picked more than once). Return the largest possible sum of the array afterwards.

Constraints: 1 ≤ nums.length ≤ 5000, -100 ≤ nums[i] ≤ 100, 1 ≤ k ≤ 10⁴.""", largestSumAfterKNegations,
 [[[4, 2, 3], 1], [[3, -1, 0, 2], 3], [[2, -3, -1, 5, -4], 2], [[-5], 2], [[-5], 1], [[-2, -3, 1], 4]]
 + [[arr(ri(2, 30), -100, 100), ri(1, 40)] for _ in range(3)] + [[arr(5000, -100, 100), ri(1, 10**4)], [arr(3000, -100, -1), 3001]])

# ---------------- 1007 Minimum Domino Rotations ----------------
def minDominoRotations(tops, bottoms):
    best = None
    for v in (tops[0], bottoms[0]):
        if all(t == v or b == v for t, b in zip(tops, bottoms)):
            c = min(sum(t != v for t in tops), sum(b != v for b in bottoms))
            best = c if best is None else min(best, c)
    return -1 if best is None else best
def mdr_b(tops, bottoms):
    best = None
    for m in range(1 << len(tops)):
        t = [bottoms[i] if m >> i & 1 else tops[i] for i in range(len(tops))]
        b = [tops[i] if m >> i & 1 else bottoms[i] for i in range(len(tops))]
        if len(set(t)) == 1 or len(set(b)) == 1:
            c = bin(m).count("1"); best = c if best is None else min(best, c)
    return -1 if best is None else best
def domCase(n, p):
    v = ri(1, 6); t, b = [], []
    for _ in range(n):
        x, y = ri(1, 6), ri(1, 6)
        if R.random() < p: (x, y) = (v, y) if R.random() < .5 else (x, v)
        t.append(x); b.append(y)
    return [t, b]
check(minDominoRotations, mdr_b, lambda: domCase(ri(2, 8), .9))
P(1007, "minDominoRotations", [["tops", "number[]"], ["bottoms", "number[]"]], "number",
"""A row of dominoes has `tops[i]` on the upper half and `bottoms[i]` on the lower half of domino `i` (values 1 to 6). One rotation swaps the two halves of a single domino. Return the minimum number of rotations that makes every value in `tops` equal or every value in `bottoms` equal, or -1 if that cannot be done.

Constraints: 2 ≤ tops.length ≤ 5000, bottoms.length = tops.length, 1 ≤ tops[i], bottoms[i] ≤ 6.""", minDominoRotations,
 [[[2, 1, 2, 4, 2, 2], [5, 2, 6, 2, 3, 2]], [[3, 5, 1, 2, 3], [3, 6, 3, 3, 4]], [[1, 1], [1, 1]], [[1, 2], [2, 1]], [[1, 2, 1, 1], [2, 2, 2, 1]]]
 + [domCase(ri(5, 30), .95) for _ in range(3)] + [domCase(5000, 1.0), domCase(3000, .9995)])

# ---------------- 1013 Partition Into Three Parts With Equal Sum ----------------
def canThreePartsEqualSum(arr_):
    s = sum(arr_)
    if s % 3: return False
    t, cur, parts = s // 3, 0, 0
    for x in arr_[:-1]:
        cur += x
        if parts < 2 and cur == t * (parts + 1): parts += 1
    return parts == 2
def ctp_b(a):
    n = len(a)
    return any(sum(a[:i]) == sum(a[i:j]) == sum(a[j:]) for i in range(1, n) for j in range(i + 1, n))
check(canThreePartsEqualSum, ctp_b, lambda: [arr(ri(3, 9), -3, 3)], 400)
def threeCase(n):
    while True:
        a = arr(n, -20, 20); s = sum(a)
        i, j = sorted(R.sample(range(1, n), 2))
        a[-1] -= sum(a[j:]) - sum(a[:i])
        a[j - 1] -= sum(a[i:j]) - sum(a[:i])
        if all(-10**4 <= x <= 10**4 for x in a): return a
P(1013, "canThreePartsEqualSum", [["arr", "number[]"]], "boolean",
"""Return `true` if `arr` can be cut into three non-empty contiguous parts whose sums are all equal, and `false` otherwise.

Constraints: 3 ≤ arr.length ≤ 4000, -10⁴ ≤ arr[i] ≤ 10⁴.""", canThreePartsEqualSum,
 [[[0, 2, 1, -6, 6, -7, 9, 1, 2, 0, 1]], [[0, 2, 1, -6, 6, 7, 9, -1, 2, 0, 1]], [[3, 3, 6, 5, -2, 2, 5, 1, -9, 4]], [[0, 0, 0]], [[1, -1, 1, -1]], [[1, 1, 1]], [[1, 2, 3]]]
 + [[threeCase(ri(5, 40))] for _ in range(3)] + [[arr(ri(3, 10), -2, 2)]] + [[threeCase(4000)], [arr(3000, -10**4, 10**4)]])

# ---------------- 1029 Two City Scheduling ----------------
def twoCitySchedCost(costs):
    c = sorted(costs, key=lambda x: x[0] - x[1]); n = len(c) // 2
    return sum(x[0] for x in c[:n]) + sum(x[1] for x in c[n:])
def tcs_b(costs):
    m = len(costs)
    return min(sum(costs[i][0] if i in A else costs[i][1] for i in range(m)) for A in map(set, combinations(range(m), m // 2)))
check(twoCitySchedCost, tcs_b, lambda: [grid(2 * ri(1, 4), 2, 1, 50)])
P(1029, "twoCitySchedCost", [["costs", "number[][]"]], "number",
"""`2n` people must be flown to interviews, exactly `n` of them to city A and the other `n` to city B. Flying person `i` to city A costs `costs[i][0]` and to city B costs `costs[i][1]`. Return the minimum total cost.

Constraints: 1 ≤ n ≤ 50, costs.length = 2n, 1 ≤ costs[i][0], costs[i][1] ≤ 1000.""", twoCitySchedCost,
 [[[[10, 20], [30, 200], [400, 50], [30, 20]]], [[[5, 9], [9, 5]]], [[[1, 1], [1, 1]]], [[[100, 1], [100, 1], [100, 1], [1, 1]]]]
 + [[grid(2 * ri(2, 10), 2, 1, 1000)] for _ in range(3)] + [[grid(100, 2, 1, 1000)], [grid(100, 2, 1, 1000)]])

dump(__file__)

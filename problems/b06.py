from pk import *

def subsets(a):
    for mask in range(1 << len(a)):
        yield [a[i] for i in range(len(a)) if mask >> i & 1]

# ---------------- 474 Ones and Zeroes ----------------
def ones(strs, m, n):
    d = [[0] * (n + 1) for _ in range(m + 1)]
    for s in strs:
        z = s.count("0"); o = len(s) - z
        for i in range(m, z - 1, -1):
            for j in range(n, o - 1, -1):
                d[i][j] = max(d[i][j], d[i - z][j - o] + 1)
    return d[m][n]
def ones_b(strs, m, n):
    return max(len(s) for s in subsets(strs)
               if sum(x.count("0") for x in s) <= m and sum(x.count("1") for x in s) <= n)
def bins(k, L): return [word(ri(1, L), "01") for _ in range(k)]
check(ones, ones_b, lambda: [bins(ri(1, 8), 5), ri(1, 8), ri(1, 8)])
P(474, "findMaxForm", [["strs", "string[]"], ["m", "number"], ["n", "number"]], "number",
"""Each string in `strs` is made of the characters `0` and `1`. Pick as many strings as possible such that, counted over all picked strings together, there are at most `m` zeros and at most `n` ones. Return the largest number of strings you can pick.

Constraints: 1 ≤ strs.length ≤ 300, 1 ≤ strs[i].length ≤ 50, 1 ≤ m, n ≤ 100.""", ones,
 [[["10", "0001", "111001", "1", "0"], 5, 3], [["10", "0", "1"], 1, 1], [["111", "000"], 2, 2],
  [["0"], 1, 1], [["1111"], 3, 3]] + [[bins(ri(5, 60), 8), ri(1, 30), ri(1, 30)] for _ in range(4)]
 + [[bins(300, 6), 100, 100]])

# ---------------- 805 Split Array With Same Average ----------------
def splitavg(nums):
    n, tot = len(nums), sum(nums)
    if n < 2: return False
    d = [0] * (n + 1); d[0] = 1
    for x in nums:
        for c in range(n - 1, 0, -1): d[c] |= d[c - 1] << x
    return any(tot * c % n == 0 and d[c] >> (tot * c // n) & 1 for c in range(1, n))
def splitavg_b(nums):
    n, tot = len(nums), sum(nums)
    for mask in range(1, (1 << n) - 1):
        a = [nums[i] for i in range(n) if mask >> i & 1]
        if sum(a) * n == tot * len(a): return True
    return False
check(splitavg, splitavg_b, lambda: [arr(ri(1, 10), 0, 20)])
P(805, "splitArraySameAverage", [["nums", "number[]"]], "boolean",
"""Decide whether every element of `nums` can be placed into one of two groups `A` and `B`, both non-empty, so that the average of `A` equals the average of `B`. Return `true` if possible.

Constraints: 1 ≤ nums.length ≤ 30, 0 ≤ nums[i] ≤ 10⁴.""", splitavg,
 [[[1, 2, 3, 4, 5, 6, 7, 8]], [[3, 1]], [[5, 3, 11, 19, 2]], [[7]], [[4, 4, 4]], [[0, 10000]]]
 + [[arr(ri(10, 30), 0, 10000)] for _ in range(4)] + [[arr(30, 0, 30)] for _ in range(2)]
 + [[[R.choice([10, 20, 30]) for _ in range(29)] + [21]]])

# ---------------- 879 Profitable Schemes ----------------
def schemes(n, minProfit, group, profit):
    d = [[0] * (minProfit + 1) for _ in range(n + 1)]; d[0][0] = 1
    for g, p in zip(group, profit):
        for i in range(n, g - 1, -1):
            row, src = d[i], d[i - g]
            for j in range(minProfit, -1, -1):
                if src[j]:
                    k = min(minProfit, j + p); row[k] = (row[k] + src[j]) % MOD
    return sum(d[i][minProfit] for i in range(n + 1)) % MOD
def schemes_b(n, minProfit, group, profit):
    idx = list(range(len(group)))
    return sum(1 for s in subsets(idx) if sum(group[i] for i in s) <= n and sum(profit[i] for i in s) >= minProfit) % MOD
def gsch(k, n, mp, gp):
    return [n, mp, arr(k, 1, gp), arr(k, 0, mp)]
check(schemes, schemes_b, lambda: gsch(ri(1, 8), ri(1, 10), ri(0, 8), 5))
P(879, "profitableSchemes", [["n", "number"], ["minProfit", "number"], ["group", "number[]"], ["profit", "number[]"]], "number",
"""A gang has `n` members. Crime `i` needs exactly `group[i]` members and earns `profit[i]`. A member who takes part in one crime cannot take part in another. A scheme is any set of crimes that together use at most `n` members and earn at least `minProfit` in total. Return the number of schemes modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 100, 0 ≤ minProfit ≤ 100, 1 ≤ group.length = profit.length ≤ 100, 1 ≤ group[i] ≤ 100, 0 ≤ profit[i] ≤ 100.""", schemes,
 [[5, 3, [2, 2], [2, 3]], [10, 5, [2, 3, 5], [6, 7, 8]], [1, 1, [2], [5]], [1, 0, [1], [0]], [3, 0, [1, 1, 1], [0, 0, 0]]]
 + [gsch(ri(1, 30), ri(1, 60), ri(0, 60), 20) for _ in range(4)] + [gsch(100, 100, 100, 20), [100, 100, arr(100, 1, 100), arr(100, 0, 100)]])

# ---------------- 956 Tallest Billboard ----------------
def billboard(rods):
    d = {0: 0}
    for r in rods:
        nd = dict(d)
        for diff, tall in d.items():
            a = diff + r; nd[a] = max(nd.get(a, -1), tall)
            b = abs(diff - r); nd[b] = max(nd.get(b, -1), tall + min(diff, r))
        d = nd
    return d[0]
def billboard_b(rods):
    best = 0
    for ch in product(range(3), repeat=len(rods)):
        a = sum(r for r, c in zip(rods, ch) if c == 1); b = sum(r for r, c in zip(rods, ch) if c == 2)
        if a == b: best = max(best, a)
    return best
check(billboard, billboard_b, lambda: [arr(ri(1, 7), 1, 12)])
P(956, "tallestBillboard", [["rods", "number[]"]], "number",
"""You want to build two steel supports of the same height. Each support is made by welding together some of the rods in `rods`, end to end. Each rod can be used in at most one support, and some rods may stay unused. Return the largest possible common height, or `0` if no positive height is possible.

Constraints: 1 ≤ rods.length ≤ 20, 1 ≤ rods[i] ≤ 1000, sum(rods) ≤ 5000.""", billboard,
 [[[1, 2, 3, 6]], [[1, 2, 3, 4, 5, 6]], [[1, 2]], [[7]], [[5, 5]], [[2, 4, 8, 16]]]
 + [[arr(ri(5, 20), 1, 40)] for _ in range(3)] + [[arr(20, 1, 250)] for _ in range(2)])

# ---------------- 1755 Closest Subsequence Sum ----------------
def sums(a):
    s = [0]
    for x in a: s += [y + x for y in s]
    return s
def closest(nums, goal):
    h = len(nums) // 2
    A = sums(nums[:h]); B = sorted(set(sums(nums[h:])))
    best = abs(goal)
    for a in A:
        t = goal - a; i = bisect.bisect_left(B, t)
        if i < len(B): best = min(best, B[i] - t)
        if i: best = min(best, t - B[i - 1])
    return best
def closest_b(nums, goal): return min(abs(sum(s) - goal) for s in subsets(nums))
check(closest, closest_b, lambda: [arr(ri(1, 9), -20, 20), ri(-60, 60)])
P(1755, "minAbsDifference", [["nums", "number[]"], ["goal", "number"]], "number",
"""Choose any subsequence of `nums` (possibly empty, in which case its sum is 0). Return the smallest possible value of `|sum − goal|`.

Constraints: 1 ≤ nums.length ≤ 24, −10⁷ ≤ nums[i] ≤ 10⁷, −10⁹ ≤ goal ≤ 10⁹.""", closest,
 [[[5, -7, 3, 5], 6], [[7, -9, 15, -2], -5], [[1, 2, 3], -7], [[4], 4], [[-3], 0]]
 + [[arr(ri(10, 24), -10**7, 10**7), ri(-10**8, 10**8)] for _ in range(4)]
 + [[arr(24, -10**7, 10**7), ri(-10**9, 10**9)], [arr(24, 1, 1000), 10**9]])

# ---------------- 1774 Closest Dessert Cost ----------------
def dessert(baseCosts, toppingCosts, target):
    cap = 2 * target + 1
    can = {0}
    for t in toppingCosts:
        can = {s + k * t for s in can for k in range(3) if s + k * t <= cap}
    best = None
    for b in baseCosts:
        for s in can:
            c = b + s
            if best is None or (abs(c - target), c) < (abs(best - target), best): best = c
    return best
def dessert_b(baseCosts, toppingCosts, target):
    cs = [b + sum(k * t for k, t in zip(ch, toppingCosts)) for b in baseCosts for ch in product(range(3), repeat=len(toppingCosts))]
    return min(cs, key=lambda c: (abs(c - target), c))
check(dessert, dessert_b, lambda: [arr(ri(1, 3), 1, 20), arr(ri(1, 5), 1, 15), ri(1, 60)])
P(1774, "closestCost", [["baseCosts", "number[]"], ["toppingCosts", "number[]"], ["target", "number"]], "number",
"""To make a dessert you must choose exactly one base flavour (base `i` costs `baseCosts[i]`). You may then add toppings: each topping type `j` (cost `toppingCosts[j]` per portion) can be added 0, 1 or 2 times. Return the total cost of a dessert whose cost is as close as possible to `target`. If two costs are equally close, return the smaller one.

Constraints: 1 ≤ baseCosts.length, toppingCosts.length ≤ 10, 1 ≤ baseCosts[i], toppingCosts[j] ≤ 10⁴, 1 ≤ target ≤ 10⁴.""", dessert,
 [[[1, 7], [3, 4], 10], [[2, 3], [4, 5, 100], 18], [[3, 10], [2, 5], 9], [[10], [1], 1], [[5], [10000], 10000]]
 + [[arr(ri(1, 10), 1, 10000), arr(ri(1, 10), 1, 3000), ri(1, 10000)] for _ in range(4)]
 + [[arr(10, 1, 100), arr(10, 1, 1000), 10000]])

# ---------------- 1981 Minimize Difference ----------------
def mindiff(mat, target):
    reach = 1
    for row in mat:
        nr = 0
        for v in set(row): nr |= reach << v
        reach = nr
    best = 10**9; s = 0
    while reach:
        if reach & 1: best = min(best, abs(s - target))
        reach >>= 1; s += 1
    return best
def mindiff_b(mat, target): return min(abs(sum(c) - target) for c in product(*mat))
check(mindiff, mindiff_b, lambda: [grid(ri(1, 4), ri(1, 4), 1, 10), ri(1, 40)])
P(1981, "minimizeTheDifference", [["mat", "number[][]"], ["target", "number"]], "number",
"""From each row of the `m × n` matrix `mat` choose exactly one value. Return the smallest possible `|total of chosen values − target|`.

Constraints: 1 ≤ m, n ≤ 70, 1 ≤ mat[i][j] ≤ 70, 1 ≤ target ≤ 800.""", mindiff,
 [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 13], [[[1], [2], [3]], 100], [[[1, 2, 9, 8, 7]], 6], [[[70]], 1], [[[5, 5], [5, 5]], 10]]
 + [[grid(ri(1, 20), ri(1, 20), 1, 70), ri(1, 800)] for _ in range(3)] + [[grid(70, 8, 1, 70), 800], [grid(20, 70, 1, 70), 1]])

# ---------------- 2035 Partition into two arrays ----------------
def halfsplit(nums):
    n = len(nums) // 2; tot = sum(nums)
    def side(a):
        g = [[] for _ in range(n + 1)]
        for mask in range(1 << n):
            s = 0; c = 0
            for i in range(n):
                if mask >> i & 1: s += a[i]; c += 1
            g[c].append(s)
        return g
    L, Rr = side(nums[:n]), side(nums[n:])
    best = 10**18
    for c in range(n + 1):
        B = sorted(Rr[n - c])
        for a in L[c]:
            t = tot - 2 * a  # want 2*(a+b) close to tot -> b close to t/2
            i = bisect.bisect_left(B, t / 2)
            for j in (i - 1, i):
                if 0 <= j < len(B): best = min(best, abs(tot - 2 * (a + B[j])))
    return best
def halfsplit_b(nums):
    n = len(nums) // 2; tot = sum(nums)
    return min(abs(tot - 2 * sum(nums[i] for i in c)) for c in combinations(range(2 * n), n))
check(halfsplit, halfsplit_b, lambda: [arr(2 * ri(1, 5), -30, 30)])
P(2035, "minimumDifference", [["nums", "number[]"]], "number",
"""`nums` has `2·n` elements. Split it into two arrays of exactly `n` elements each, with every element going to exactly one of them. Return the smallest possible absolute difference between the sums of the two arrays.

Constraints: 1 ≤ n ≤ 12, nums.length = 2·n, −10⁷ ≤ nums[i] ≤ 10⁷.""", halfsplit,
 [[[3, 9, 7, 3]], [[-36, 36]], [[2, -1, 0, 4, -2, -9]], [[5, 5]], [[0, 0, 0, 0]]]
 + [[arr(2 * ri(3, 10), -10**7, 10**7)] for _ in range(3)] + [[arr(24, -10**7, 10**7)], [arr(24, -100, 100)]])

# ---------------- 2143 Choose numbers from two arrays ----------------
def balanced(nums1, nums2):
    ans = 0; d = {}
    for a, b in zip(nums1, nums2):
        d[0] = d.get(0, 0) + 1
        nd = defaultdict(int)
        for k, v in d.items():
            nd[k + a] = (nd[k + a] + v) % MOD
            nd[k - b] = (nd[k - b] + v) % MOD
        d = nd; ans = (ans + d.get(0, 0)) % MOD
    return ans
def balanced_b(nums1, nums2):
    n = len(nums1); ans = 0
    for l in range(n):
        for r in range(l, n):
            for ch in product((0, 1), repeat=r - l + 1):
                s = sum(nums1[l + i] if c == 0 else -nums2[l + i] for i, c in enumerate(ch))
                ans += s == 0
    return ans % MOD
def gbal():
    n = ri(1, 7); return [arr(n, 0, 4), arr(n, 0, 4)]
check(balanced, balanced_b, gbal)
P(2143, "countSubranges", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` both have length `n`. For a range of indices `[l, r]` (with `0 ≤ l ≤ r < n`), make a choice for every index `i` in the range: take `nums1[i]` or take `nums2[i]`. The choice is balanced if the total taken from `nums1` equals the total taken from `nums2` (a side from which nothing is taken has total 0).

Count the pairs (range, choice) that are balanced. Two are different if their `l`, their `r`, or the choice at some index differ. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 100, 0 ≤ nums1[i], nums2[i] ≤ 100.""", balanced,
 [[[1, 2, 5], [2, 6, 3]], [[0, 1], [1, 0]], [[3], [3]], [[0], [0]], [[0, 0, 0], [0, 0, 0]]]
 + [[arr(n, 0, 10), arr(n, 0, 10)] for n in (8, 20, 40)] + [[arr(100, 0, 100), arr(100, 0, 100)], [arr(100, 0, 3), arr(100, 0, 3)]])

# ---------------- 2218 K coins from piles ----------------
def piles_f(piles, k):
    d = [0] + [-1] * k
    for p in piles:
        pre = list(accumulate(p, initial=0)); nd = d[:]
        for j in range(1, k + 1):
            for t in range(1, min(len(p), j) + 1):
                if d[j - t] >= 0: nd[j] = max(nd[j], d[j - t] + pre[t])
        d = nd
    return d[k]
def piles_b(piles, k):
    best = 0
    for ch in product(*[range(len(p) + 1) for p in piles]):
        if sum(ch) == k: best = max(best, sum(sum(p[:c]) for p, c in zip(piles, ch)))
    return best
def gpiles(np, L, hi):
    ps = [arr(ri(1, L), 1, hi) for _ in range(np)]
    return [ps, ri(1, sum(map(len, ps)))]
check(piles_f, piles_b, lambda: gpiles(ri(1, 4), 4, 20))
P(2218, "maxValueOfCoins", [["piles", "number[][]"], ["k", "number"]], "number",
"""Each `piles[i]` is a stack of coins listed from top to bottom with their values. In one move you take the top coin of any non-empty pile. Return the largest total value obtainable with exactly `k` moves.

Constraints: 1 ≤ piles.length ≤ 100, 1 ≤ piles[i][j] ≤ 10⁵, 1 ≤ k ≤ total number of coins ≤ 400.""", piles_f,
 [[[[1, 100, 3], [7, 8, 9]], 2], [[[100], [100], [100], [100], [100], [100], [1, 1, 1, 1, 1, 1, 700]], 7], [[[5]], 1],
  [[[1, 2], [3, 4]], 4]] + [gpiles(ri(2, 10), 10, 100000) for _ in range(4)] + [gpiles(40, 10, 100000), [[arr(4, 1, 100000) for _ in range(100)], 200]])

# ---------------- 2291 Stocks ----------------
def stocks(present, future, budget):
    d = [0] * (budget + 1)
    for p, f in zip(present, future):
        if f > p:
            for b in range(budget, p - 1, -1): d[b] = max(d[b], d[b - p] + f - p)
    return d[budget]
def stocks_b(present, future, budget):
    idx = range(len(present))
    return max(sum(future[i] - present[i] for i in s) for s in subsets(list(idx)) if sum(present[i] for i in s) <= budget)
check(stocks, stocks_b, lambda: [arr(n := ri(1, 8), 0, 20), arr(n, 0, 25), ri(0, 40)])
P(2291, "maximumProfit", [["present", "number[]"], ["future", "number[]"], ["budget", "number"]], "number",
"""Stock `i` costs `present[i]` today and will be worth `future[i]` next year. You may buy each stock at most once, and the total you spend today cannot exceed `budget`. Return the largest possible profit (total future value minus total spent).

Constraints: 1 ≤ n ≤ 1000, 0 ≤ present[i], future[i] ≤ 100, 0 ≤ budget ≤ 1000.""", stocks,
 [[[5, 4, 6, 2, 3], [8, 5, 4, 3, 5], 10], [[2, 2, 5], [3, 4, 10], 6], [[3, 3, 12], [0, 3, 15], 10], [[0], [7], 0], [[5], [1], 100]]
 + [[arr(n, 0, 100), arr(n, 0, 100), ri(0, 1000)] for n in (20, 100, 300)] + [[arr(1000, 0, 100), arr(1000, 0, 100), 1000]])

# ---------------- 2431 Fruits with coupons ----------------
def fruits(price, tastiness, maxAmount, maxCoupons):
    d = [[0] * (maxCoupons + 1) for _ in range(maxAmount + 1)]
    for p, t in zip(price, tastiness):
        h = p // 2
        for a in range(maxAmount, -1, -1):
            row = d[a]
            for c in range(maxCoupons, -1, -1):
                v = row[c]
                if a >= p: v = max(v, d[a - p][c] + t)
                if c and a >= h: v = max(v, d[a - h][c - 1] + t)
                row[c] = v
    return d[maxAmount][maxCoupons]
def fruits_b(price, tastiness, maxAmount, maxCoupons):
    best = 0
    for ch in product(range(3), repeat=len(price)):
        cost = sum(p if c == 1 else p // 2 if c == 2 else 0 for p, c in zip(price, ch))
        if cost <= maxAmount and ch.count(2) <= maxCoupons:
            best = max(best, sum(t for t, c in zip(tastiness, ch) if c))
    return best
check(fruits, fruits_b, lambda: [arr(n := ri(1, 6), 0, 20), arr(n, 0, 20), ri(0, 40), ri(0, 3)])
P(2431, "maxTastiness", [["price", "number[]"], ["tastiness", "number[]"], ["maxAmount", "number"], ["maxCoupons", "number"]], "number",
"""Fruit `i` costs `price[i]` and has tastiness `tastiness[i]`. You may buy each fruit at most once. You also hold `maxCoupons` coupons; using one on a fruit lowers its price to `floor(price[i] / 2)`, and at most one coupon can be used per fruit. The total you pay must not exceed `maxAmount`. Return the largest total tastiness you can buy.

Constraints: 1 ≤ n ≤ 100, 0 ≤ price[i], tastiness[i] ≤ 1000, 0 ≤ maxAmount ≤ 1000, 0 ≤ maxCoupons ≤ 5.""", fruits,
 [[[10, 20, 20], [5, 8, 8], 20, 1], [[10, 15, 7], [5, 8, 20], 10, 2], [[5], [9], 2, 1], [[5], [9], 1, 5], [[0, 0], [3, 4], 0, 0]]
 + [[arr(n, 0, 1000), arr(n, 0, 1000), ri(0, 1000), ri(0, 5)] for n in (10, 30, 60)] + [[arr(50, 0, 300), arr(50, 0, 1000), 600, 5]])

# ---------------- 2518 Great Partitions ----------------
def great(nums, k):
    if sum(nums) < 2 * k: return 0
    d = [0] * k; d[0] = 1
    for x in nums:
        for s in range(k - 1, x - 1, -1): d[s] = (d[s] + d[s - x]) % MOD
    return (pow(2, len(nums), MOD) - 2 * sum(d)) % MOD
def great_b(nums, k):
    n, tot = len(nums), sum(nums); c = 0
    for mask in range(1 << n):
        s = sum(nums[i] for i in range(n) if mask >> i & 1)
        c += s >= k and tot - s >= k
    return c % MOD
check(great, great_b, lambda: [arr(ri(1, 10), 1, 15), ri(1, 40)])
P(2518, "countPartitions", [["nums", "number[]"], ["k", "number"]], "number",
"""Split every element of `nums` into one of two ordered groups (first group, second group); a group may be empty. The split is great if the sum of each group is at least `k`. Return the number of different great splits modulo 10⁹ + 7. Two splits differ if some element `nums[i]` is in a different group.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 1000.""", great,
 [[[1, 2, 3, 4], 4], [[3, 3, 3], 4], [[6, 6], 2], [[5], 1], [[10**9, 10**9], 1000]]
 + [[arr(n, 1, 100), ri(1, 1000)] for n in (10, 30, 60)] + [[arr(1000, 1, 1000), 1000], [arr(200, 1, 10**9), 1000]])

# ---------------- 2585 Ways to earn points ----------------
def earn(target, types):
    d = [0] * (target + 1); d[0] = 1
    for cnt, mk in types:
        nd = d[:]
        for s in range(target + 1):
            if d[s]:
                for j in range(1, cnt + 1):
                    t = s + j * mk
                    if t > target: break
                    nd[t] = (nd[t] + d[s]) % MOD
        d = nd
    return d[target]
def earn_b(target, types):
    return sum(1 for ch in product(*[range(c + 1) for c, _ in types]) if sum(j * m for j, (_, m) in zip(ch, types)) == target) % MOD
check(earn, earn_b, lambda: [ri(1, 30), [[ri(1, 4), ri(1, 8)] for _ in range(ri(1, 5))]])
P(2585, "waysToReachTarget", [["target", "number"], ["types", "number[][]"]], "number",
"""An exam has several question types; `types[i] = [count, marks]` means there are `count` questions of type `i`, each worth `marks` points. Questions of the same type are indistinguishable, so a way of scoring is determined by how many questions of each type you solve. Return the number of ways to score exactly `target` points, modulo 10⁹ + 7.

Constraints: 1 ≤ target ≤ 1000, 1 ≤ types.length ≤ 50, 1 ≤ count, marks ≤ 50.""", earn,
 [[6, [[6, 1], [3, 2], [2, 3]]], [5, [[50, 1], [50, 2], [50, 5]]], [18, [[6, 1], [3, 2], [2, 3]]], [1, [[1, 2]]], [50, [[50, 1]]]]
 + [[ri(1, 300), [[ri(1, 50), ri(1, 50)] for _ in range(ri(1, 20))]] for _ in range(3)]
 + [[1000, [[ri(1, 50), ri(1, 10)] for _ in range(30)]], [1000, [[50, ri(1, 50)] for _ in range(50)]]])

# ---------------- 2742 Painting the walls ----------------
def paint(cost, time):
    n = len(cost); INF = float("inf"); d = [0] + [INF] * n
    for c, t in zip(cost, time):
        for j in range(n, 0, -1):
            v = d[max(0, j - t - 1)] + c
            if v < d[j]: d[j] = v
    return d[n]
def paint_b(cost, time):
    n = len(cost); best = None
    for mask in range(1, 1 << n):
        idx = [i for i in range(n) if mask >> i & 1]
        if sum(time[i] for i in idx) >= n - len(idx):
            v = sum(cost[i] for i in idx); best = v if best is None else min(best, v)
    return best
check(paint, paint_b, lambda: [arr(n := ri(1, 9), 1, 20), arr(n, 1, 4)])
P(2742, "paintWalls", [["cost", "number[]"], ["time", "number[]"]], "number",
"""There are `n` walls. A paid painter paints wall `i` in `time[i]` time units and charges `cost[i]`. A free painter paints any wall in 1 time unit for nothing, but may only work while the paid painter is busy. Both painters work at the same time on different walls. Return the minimum total amount paid to get all walls painted.

Constraints: 1 ≤ n ≤ 500, 1 ≤ cost[i] ≤ 10⁶, 1 ≤ time[i] ≤ 500.""", paint,
 [[[1, 2, 3, 2], [1, 2, 3, 2]], [[2, 3, 4, 2], [1, 1, 1, 1]], [[8], [1]], [[5, 5, 5], [500, 500, 500]], [[1, 1, 1, 1, 1], [1, 1, 1, 1, 1]]]
 + [[arr(n, 1, 10**6), arr(n, 1, 10)] for n in (10, 50, 150)] + [[arr(400, 1, 10**6), arr(400, 1, 5)]])

# ---------------- 2787 Sum of powers ----------------
def powsum(n, x):
    d = [0] * (n + 1); d[0] = 1; b = 1
    while b ** x <= n:
        p = b ** x
        for s in range(n, p - 1, -1): d[s] = (d[s] + d[s - p]) % MOD
        b += 1
    return d[n]
def powsum_b(n, x):
    ps = []; b = 1
    while b ** x <= n: ps.append(b ** x); b += 1
    return sum(1 for s in subsets(ps) if sum(s) == n) % MOD
check(powsum, powsum_b, lambda: (lambda x: [ri(1, 16 if x == 1 else 60), x])(ri(1, 5)))
P(2787, "numberOfWays", [["n", "number"], ["x", "number"]], "number",
"""Return the number of ways to write `n` as `a₁ˣ + a₂ˣ + … + aₖˣ` where the `aᵢ` are distinct positive integers (order does not matter, so each way is a set). Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 300, 1 ≤ x ≤ 5.""", powsum,
 [[10, 2], [4, 1], [160, 3], [1, 1], [1, 5], [300, 1], [300, 2], [100, 2], [250, 4], [33, 5], [217, 3]])

# ---------------- 2809 Min time to make sum <= x ----------------
def mintime(nums1, nums2, x):
    n = len(nums1); pr = sorted(zip(nums2, nums1)); d = [0] * (n + 1)
    for i, (b, a) in enumerate(pr):
        for j in range(i + 1, 0, -1):
            v = d[j - 1] + a + b * j
            if v > d[j]: d[j] = v
    s1, s2 = sum(nums1), sum(nums2)
    for t in range(n + 1):
        if s1 + s2 * t - d[t] <= x: return t
    return -1
def mintime_b(nums1, nums2, x):
    n = len(nums1)
    for t in range(n + 2):
        for seq in product(range(n), repeat=t):
            a = nums1[:]
            for i in seq:
                a = [u + v for u, v in zip(a, nums2)]; a[i] = 0
            if sum(a) <= x: return t
    return -1
check(mintime, mintime_b, lambda: [arr(n := ri(1, 4), 1, 8), arr(n, 0, 5), ri(0, 25)])
P(2809, "minimumTime", [["nums1", "number[]"], ["nums2", "number[]"], ["x", "number"]], "number",
"""`nums1` and `nums2` have the same length. Every second, first each `nums1[i]` grows by `nums2[i]`; then you may pick one index `i` and set `nums1[i]` to 0. Return the minimum number of seconds after which the sum of `nums1` can be at most `x`, or `-1` if it is never possible. (After 0 seconds the array is untouched.)

Constraints: 1 ≤ nums1.length ≤ 300, 1 ≤ nums1[i] ≤ 1000, 0 ≤ nums2[i] ≤ 1000, 0 ≤ x ≤ 10⁶.""", mintime,
 [[[1, 2, 3], [1, 2, 3], 4], [[1, 2, 3], [3, 3, 3], 4], [[5], [0], 5], [[5], [3], 0], [[4, 4], [0, 0], 0]]
 + [[arr(n, 1, 1000), arr(n, 0, 1000), ri(0, 10**6)] for n in (10, 50, 100)] + [[arr(300, 1, 1000), arr(300, 0, 20), 30000], [arr(300, 1, 1000), arr(300, 0, 1000), 10**6]])

# ---------------- 2902 Sub-multisets with bounded sum ----------------
def submulti(nums, l, r):
    cnt = Counter(nums); z = cnt.pop(0, 0); d = [0] * (r + 1); d[0] = 1
    for v, c in cnt.items():
        nd = d[:]
        for s in range(v, r + 1):
            nd[s] = (nd[s - v] + d[s]) % MOD
            if s >= v * (c + 1): nd[s] = (nd[s] - d[s - v * (c + 1)]) % MOD
        d = nd
    return sum(d[l:r + 1]) * (z + 1) % MOD
def submulti_b(nums, l, r):
    cnt = Counter(nums); ks = list(cnt)
    return sum(1 for ch in product(*[range(cnt[k] + 1) for k in ks]) if l <= sum(k * c for k, c in zip(ks, ch)) <= r) % MOD
def gsm(n, hi):
    a = arr(n, 0, hi); s = sum(a); l = ri(0, s); return [a, l, ri(l, s)]
check(submulti, submulti_b, lambda: gsm(ri(1, 8), 6))
P(2902, "countSubMultisets", [["nums", "number[]"], ["l", "number"], ["r", "number"]], "number",
"""A sub-multiset of `nums` takes each distinct value `v` some number of times between 0 and the number of occurrences of `v` in `nums`. Sub-multisets are compared as multisets, so equal values are not told apart, and the empty one counts (its sum is 0). Return how many sub-multisets have a sum between `l` and `r` inclusive, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 3000, sum(nums) ≤ 3000, 0 ≤ l ≤ r ≤ 3000.""", submulti,
 [[[1, 2, 2, 3], 6, 6], [[2, 1, 4, 2, 7], 1, 5], [[1, 2, 1, 3, 5, 2], 3, 5], [[0, 0, 0], 0, 0], [[3000], 1, 3000]]
 + [gsm(n, hi) for n, hi in ((20, 30), (60, 40), (100, 25))] + [[arr(1000, 0, 3), 500, 1500], [arr(60, 1, 99), 0, 3000]])

# ---------------- 2915 Longest subsequence summing to target ----------------
def longest(nums, target):
    d = [0] + [-1] * target
    for x in nums:
        for s in range(target, x - 1, -1):
            if d[s - x] >= 0 and d[s - x] + 1 > d[s]: d[s] = d[s - x] + 1
    return d[target]
def longest_b(nums, target): return max([len(s) for s in subsets(nums) if sum(s) == target] or [-1])
check(longest, longest_b, lambda: [arr(ri(1, 10), 1, 10), ri(1, 30)])
P(2915, "lengthOfLongestSubsequence", [["nums", "number[]"], ["target", "number"]], "number",
"""Return the length of the longest subsequence of `nums` whose elements add up to exactly `target`, or `-1` if no subsequence does.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 1000, 1 ≤ target ≤ 1000.""", longest,
 [[[1, 2, 3, 4, 5], 9], [[4, 1, 3, 2, 1, 5], 7], [[1, 1, 5, 4, 5], 3], [[7], 7], [[2, 4, 6], 5]]
 + [[arr(n, 1, 100), ri(1, 1000)] for n in (20, 80, 200)] + [[arr(500, 1, 1000), 1000], [arr(300, 1, 10), 1000]])

# ---------------- 3082 Sum of power of subsequences ----------------
def power(nums, k):
    d = [0] * (k + 1); d[0] = 1
    for x in nums:
        for s in range(k, -1, -1):
            d[s] = (2 * d[s] + (d[s - x] if s >= x else 0)) % MOD
    return d[k]
def power_b(nums, k):
    idx = list(range(len(nums))); tot = 0
    for s in subsets(idx):
        tot += sum(1 for t in subsets(s) if sum(nums[i] for i in t) == k)
    return tot % MOD
check(power, power_b, lambda: [arr(ri(1, 7), 1, 6), ri(1, 12)])
P(3082, "sumOfPower", [["nums", "number[]"], ["k", "number"]], "number",
"""The power of an array is the number of its subsequences whose sum is exactly `k`. Return the total power of all `2ⁿ` subsequences of `nums` (subsequences are told apart by the indices they use), modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 100, 1 ≤ nums[i] ≤ 10⁴, 1 ≤ k ≤ 100.""", power,
 [[[1, 2, 3], 3], [[2, 3, 3], 5], [[1, 2, 3], 7], [[5], 5], [[1, 1, 1, 1], 2]]
 + [[arr(n, 1, 20), ri(1, 100)] for n in (10, 30, 60)] + [[arr(100, 1, 100), 100], [arr(100, 1, 10**4), 100]])

# ---------------- 3180 / 3181 Maximum total reward ----------------
def reward(rewardValues):
    bits = 1
    for v in sorted(set(rewardValues)):
        bits |= (bits & ((1 << v) - 1)) << v
    return bits.bit_length() - 1
def reward_b(rewardValues):
    best = 0
    for s in subsets(rewardValues):
        x = 0; ok = True
        for v in sorted(s):
            if v <= x: ok = False; break
            x += v
        if ok: best = max(best, x)
    return best
check(reward, reward_b, lambda: [arr(ri(1, 10), 1, 25)])
RW = """You start with a total reward `x = 0`. Each index of `rewardValues` starts unmarked. Repeatedly you may pick an unmarked index `i`; if `rewardValues[i] > x`, add `rewardValues[i]` to `x`. Either way index `i` becomes marked. Return the largest `x` you can end with.

"""
P(3180, "maxTotalReward", [["rewardValues", "number[]"]], "number", RW +
"""Constraints: 1 ≤ rewardValues.length ≤ 2000, 1 ≤ rewardValues[i] ≤ 2000.""", reward,
 [[[1, 1, 3, 3]], [[1, 6, 4, 3, 2]], [[7]], [[5, 5, 5]], [[2000, 1999]]]
 + [[arr(n, 1, 2000)] for n in (10, 100, 500)] + [[arr(2000, 1, 2000)], [arr(2000, 1, 60)]])
P(3181, "maxTotalReward", [["rewardValues", "number[]"]], "number", RW +
"""This version has larger values, so an approach that tracks every reachable total efficiently is needed.

Constraints: 1 ≤ rewardValues.length ≤ 2500, 1 ≤ rewardValues[i] ≤ 5·10⁴.""", reward,
 [[[1, 1, 3, 3]], [[1, 6, 4, 3, 2]], [[50000]], [[4, 4, 4]], [[49999, 50000]]]
 + [[arr(n, 1, 50000)] for n in (20, 300, 1500)] + [[arr(2500, 1, 50000)], [list(range(1, 2501))]])

dump(__file__)

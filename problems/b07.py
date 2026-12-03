from pk import *

# ---------------- 3287 ----------------
def seqval(nums, k):
    n = len(nums)
    def sweep(a):
        dp = [set() for _ in range(k + 1)]; dp[0].add(0); res = []
        for x in a:
            for j in range(k, 0, -1):
                if dp[j - 1]: dp[j] |= {v | x for v in dp[j - 1]}
            res.append(set(dp[k]))
        return res
    L = sweep(nums); Rt = sweep(nums[::-1])[::-1]
    best = 0
    for i in range(k - 1, n - k):
        for a in L[i]:
            for b in Rt[i + 1]:
                if a ^ b > best: best = a ^ b
    return best
def seqval_b(nums, k):
    best = 0
    for c in combinations(range(len(nums)), 2 * k):
        a = reduce(lambda u, i: u | nums[i], c[:k], 0); b = reduce(lambda u, i: u | nums[i], c[k:], 0)
        best = max(best, a ^ b)
    return best
check(seqval, seqval_b, lambda: (lambda n: [arr(n, 1, 15), ri(1, n // 2)])(ri(2, 9)))
P(3287, "maxValue", [["nums", "number[]"], ["k", "number"]], "number",
"""Pick a subsequence of `nums` with exactly `2k` elements (keeping their original order). Its value is the bitwise OR of its first `k` elements, XORed with the bitwise OR of its last `k` elements. Return the largest value any such subsequence can have.

Constraints: 2 ≤ nums.length ≤ 120, 1 ≤ nums[i] < 2⁷, 1 ≤ k ≤ nums.length / 2.""", seqval,
 [[[2, 6, 7], 1], [[4, 2, 5, 6, 7], 2], [[1, 1], 1], [[5, 5, 5, 5], 2], [[127, 1], 1]]
 + [(lambda n: [arr(n, 1, 127), ri(1, n // 2)])(ri(2, 60)) for _ in range(4)]
 + [[arr(120, 1, 127), 30], [arr(120, 1, 127), 60]])

# ---------------- 3366 ----------------
def minsum(nums, k, op1, op2):
    INF = float("inf")
    dp = [[INF] * (op2 + 1) for _ in range(op1 + 1)]; dp[0][0] = 0
    for x in nums:
        opts = [(0, 0, x), (1, 0, (x + 1) // 2)]
        if x >= k: opts.append((0, 1, x - k))
        both = []
        if (x + 1) // 2 >= k: both.append((x + 1) // 2 - k)
        if x >= k: both.append((x - k + 1) // 2)
        if both: opts.append((1, 1, min(both)))
        nd = [[INF] * (op2 + 1) for _ in range(op1 + 1)]
        for a in range(op1 + 1):
            for b in range(op2 + 1):
                v = dp[a][b]
                if v == INF: continue
                for da, db, y in opts:
                    if a + da <= op1 and b + db <= op2 and v + y < nd[a + da][b + db]: nd[a + da][b + db] = v + y
        dp = nd
    return min(min(r) for r in dp)
def minsum_b(nums, k, op1, op2):
    best = float("inf")
    for ch in product(range(5), repeat=len(nums)):
        s = 0; c1 = c2 = 0; ok = True
        for x, c in zip(nums, ch):
            seq = [[], ["h"], ["s"], ["h", "s"], ["s", "h"]][c]
            for o in seq:
                if o == "h": x = (x + 1) // 2; c1 += 1
                else:
                    if x < k: ok = False
                    x -= k; c2 += 1
            s += x
        if ok and c1 <= op1 and c2 <= op2: best = min(best, s)
    return best
check(minsum, minsum_b, lambda: (lambda n: [arr(n, 0, 20), ri(0, 12), ri(0, n), ri(0, n)])(ri(1, 4)))
P(3366, "minArraySum", [["nums", "number[]"], ["k", "number"], ["op1", "number"], ["op2", "number"]], "number",
"""You may change `nums` with two kinds of operation:

Operation 1: pick an index `i` and replace `nums[i]` by `nums[i] / 2` rounded up. You may do this at most `op1` times in total, and at most once per index.

Operation 2: pick an index `i` with `nums[i] ≥ k` and subtract `k` from it. You may do this at most `op2` times in total, and at most once per index.

The same index may receive both operations, in either order. Return the smallest possible sum of `nums`.

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ 10⁵, 0 ≤ op1, op2 ≤ nums.length.""", minsum,
 [[[2, 8, 3, 19, 3], 3, 1, 1], [[2, 4, 3], 3, 2, 1], [[7], 5, 1, 1], [[0, 0], 0, 2, 2], [[10, 10, 10], 4, 0, 0]]
 + [(lambda n: [arr(n, 0, 100000), ri(0, 100000), ri(0, n), ri(0, n)])(ri(1, 40)) for _ in range(3)]
 + [[arr(100, 0, 100000), ri(0, 50000), ri(0, 100), ri(0, 100)] for _ in range(2)])

# ---------------- 3489 ----------------
def zero4(nums, queries):
    n = len(nums); need = 0
    for i in range(n):
        bits = 1; t = nums[i]; mask = (1 << (t + 1)) - 1
        if t == 0: continue
        found = -1
        for qi, (l, r, v) in enumerate(queries):
            if l <= i <= r:
                bits = (bits | (bits << v)) & mask
                if bits >> t & 1: found = qi + 1; break
        if found < 0: return -1
        need = max(need, found)
    return need
def zero4_b(nums, queries):
    for k in range(len(queries) + 1):
        ok = True
        for i, t in enumerate(nums):
            s = {0}
            for l, r, v in queries[:k]:
                if l <= i <= r: s |= {x + v for x in s}
            if t not in s: ok = False
        if ok: return k
    return -1
def gq(n, m, vmax): return [sorted([ri(0, n - 1), ri(0, n - 1)]) + [ri(1, vmax)] for _ in range(m)]
check(zero4, zero4_b, lambda: (lambda n: [arr(n, 0, 6), gq(n, ri(1, 7), 4)])(ri(1, 4)))
P(3489, "minZeroArray", [["nums", "number[]"], ["queries", "number[][]"]], "number",
"""Each query `queries[j] = [l, r, val]` lets you choose any set of indices inside `[l, r]` (possibly none) and subtract exactly `val` from each chosen element. Queries are processed in order.

Return the smallest `k` such that, using only the first `k` queries, you can make every element of `nums` equal to 0. If no prefix of the queries is enough, return −1.

Constraints: 1 ≤ nums.length ≤ 10, 0 ≤ nums[i] ≤ 1000, 1 ≤ queries.length ≤ 1000, 0 ≤ l ≤ r < nums.length, 1 ≤ val ≤ 10.""", zero4,
 [[[2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]], [[4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]], [[0, 0], [[0, 1, 5]]],
  [[3], [[0, 0, 2], [0, 0, 2]]], [[5], [[0, 0, 2], [0, 0, 3]]]]
 + [(lambda n: [arr(n, 0, 40), gq(n, ri(1, 60), 10)])(ri(1, 10)) for _ in range(4)]
 + [[arr(10, 500, 1000), gq(10, 1000, 10)], [arr(10, 900, 1000), gq(10, 1000, 10)]])

# ---------------- 3509 ----------------
def altprod(nums, k, limit):
    OV = limit + 1
    st = set()   # (next position parity, sum, product capped at OV)
    for x in nums:
        add = {(1, x, min(x, OV))}
        for p, s, pr in st:
            add.add((p ^ 1, s + x if p == 0 else s - x, 0 if x == 0 else min(pr * x, OV)))
        st |= add
    best = -1
    for p, s, pr in st:
        if s == k and pr <= limit: best = max(best, pr)
    return best
def altprod_b(nums, k, limit):
    best = -1; n = len(nums)
    for m in range(1, 1 << n):
        sel = [nums[i] for i in range(n) if m >> i & 1]
        s = sum(v if j % 2 == 0 else -v for j, v in enumerate(sel)); pr = reduce(lambda a, b: a * b, sel, 1)
        if s == k and pr <= limit: best = max(best, pr)
    return best
check(altprod, altprod_b, lambda: [arr(ri(1, 9), 0, 12), ri(-10, 20), ri(1, 200)])
P(3509, "maxProduct", [["nums", "number[]"], ["k", "number"], ["limit", "number"]], "number",
"""For a subsequence `s` of `nums`, its alternating sum is `s[0] − s[1] + s[2] − s[3] + …` (positions counted inside the subsequence).

Among all non-empty subsequences whose alternating sum equals `k` and whose product of elements is at most `limit`, return the largest product. Return −1 if there is no such subsequence.

Constraints: 1 ≤ nums.length ≤ 30, 0 ≤ nums[i] ≤ 12, −10⁵ ≤ k ≤ 10⁵, 1 ≤ limit ≤ 5000.""", altprod,
 [[[1, 2, 3], 2, 10], [[0, 2, 3], -5, 12], [[2, 2, 3, 3], 0, 9], [[5], 5, 4], [[0], 0, 1], [[12, 12], 100000, 5000]]
 + [[arr(ri(5, 20), 0, 12), ri(-10, 15), ri(1, 5000)] for _ in range(3)]
 + [[arr(30, 1, 12), ri(-5, 12), 5000], [arr(30, 0, 6), ri(-3, 8), ri(100, 5000)]])

# ---------------- 3647 ----------------
def twobags(weights, w1, w2):
    dp = [[False] * (w2 + 1) for _ in range(w1 + 1)]; dp[0][0] = True
    for w in weights:
        for a in range(w1, -1, -1):
            row = dp[a]; up = dp[a - w] if a >= w else None
            for b in range(w2, -1, -1):
                if not row[b] and ((up is not None and up[b]) or (b >= w and row[b - w])): row[b] = True
    return max(a + b for a in range(w1 + 1) for b in range(w2 + 1) if dp[a][b])
def twobags_b(weights, w1, w2):
    best = 0
    for ch in product(range(3), repeat=len(weights)):
        a = sum(w for w, c in zip(weights, ch) if c == 1); b = sum(w for w, c in zip(weights, ch) if c == 2)
        if a <= w1 and b <= w2: best = max(best, a + b)
    return best
check(twobags, twobags_b, lambda: [arr(ri(1, 6), 1, 12), ri(1, 20), ri(1, 20)])
P(3647, "maxWeight", [["weights", "number[]"], ["w1", "number"], ["w2", "number"]], "number",
"""You have two bags with capacities `w1` and `w2`, and items with weights `weights[i]`. Each item can go into one bag or be left out. The total weight in each bag must not exceed its capacity. Return the largest total weight you can pack.

Constraints: 1 ≤ weights.length ≤ 40, 1 ≤ weights[i] ≤ 100, 1 ≤ w1, w2 ≤ 150.""", twobags,
 [[[1, 4, 3, 2], 5, 4], [[3, 6, 4, 8], 9, 7], [[5, 7], 2, 3], [[10], 10, 10], [[1, 1, 1], 1, 1]]
 + [[arr(ri(1, 20), 1, 100), ri(1, 150), ri(1, 150)] for _ in range(3)]
 + [[arr(40, 1, 100), 150, 150], [arr(40, 20, 100), 149, 131]])

# ---------------- 3685 ----------------
def capped(nums, k):
    n = len(nums); cnt = Counter(nums); mask = (1 << (k + 1)) - 1; bits = 1; ge = n; ans = []
    for x in range(1, n + 1):
        for _ in range(cnt[x - 1]): bits = (bits | (bits << (x - 1))) & mask
        ge -= cnt[x - 1]
        ok = False; j = 0
        while j <= ge and j * x <= k:
            if bits >> (k - j * x) & 1: ok = True; break
            j += 1
        ans.append(ok)
    return ans
def capped_b(nums, k):
    n = len(nums); out = []
    for x in range(1, n + 1):
        s = {0}
        for v in nums: s |= {t + min(v, x) for t in s}
        out.append(k in s)
    return out
check(capped, capped_b, lambda: (lambda n: [arr(n, 1, n), ri(1, 3 * n)])(ri(1, 8)))
P(3685, "subsequenceSumAfterCapping", [["nums", "number[]"], ["k", "number"]], "boolean[]",
"""`nums` has length `n` and every element lies between 1 and `n`. For each `x` from 1 to `n`, imagine replacing every element by `min(nums[i], x)`; then ask whether some subsequence of the capped array sums to exactly `k`.

Return a boolean array whose entry `x − 1` is the answer for cap `x`.

Constraints: 1 ≤ n ≤ 1000, 1 ≤ nums[i] ≤ n, 1 ≤ k ≤ 2000.""", capped,
 [[[4, 3, 2, 4], 5], [[1, 2, 3, 4, 5], 3], [[1], 2], [[1], 1], [[3, 3, 3], 7]]
 + [(lambda n: [arr(n, 1, n), ri(1, 2 * n)])(ri(1, 40)) for _ in range(3)]
 + [[arr(1000, 1, 1000), 1999], [[R.choice([7, 10, 1000]) for _ in range(1000)], 1993]])

# ---------------- 3877 ----------------
def minrem(nums, target):
    dp = {0: 0}
    for x in nums:
        nd = dict(dp)
        for v, c in dp.items():
            if nd.get(v ^ x, -1) < c + 1: nd[v ^ x] = c + 1
        dp = nd
    return len(nums) - dp[target] if target in dp else -1
def minrem_b(nums, target):
    best = -1; n = len(nums)
    for m in range(1 << n):
        x = 0
        for i in range(n):
            if m >> i & 1: x ^= nums[i]
        if x == target: best = max(best, bin(m).count("1"))
    return n - best if best >= 0 else -1
check(minrem, minrem_b, lambda: [arr(ri(1, 9), 0, 15), ri(0, 15)])
P(3877, "minRemovals", [["nums", "number[]"], ["target", "number"]], "number",
"""Remove as few elements from `nums` as possible so that the bitwise XOR of the remaining elements equals `target` (the XOR of no elements is 0). Return the number of removals, or −1 if it cannot be done.

Constraints: 1 ≤ nums.length ≤ 40, 0 ≤ nums[i], target < 2¹⁰.""", minrem,
 [[[1, 2, 3], 2], [[2, 4], 1], [[7], 0], [[5, 5], 0], [[1, 2, 4], 7]]
 + [[arr(ri(1, 40), 0, 1023), ri(0, 1023)] for _ in range(3)]
 + [[arr(40, 0, 1023), ri(0, 1023)], [[R.choice([2, 4, 6]) for _ in range(40)], 5]])

# ---------------- 638 ----------------
def shop(price, special, needs):
    n = len(price)
    offers = [s for s in special if sum(s[i] * price[i] for i in range(n)) > s[n]]
    @lru_cache(None)
    def go(nd):
        best = sum(a * b for a, b in zip(nd, price))
        for s in offers:
            r = tuple(nd[i] - s[i] for i in range(n))
            if min(r) >= 0: best = min(best, s[n] + go(r))
        return best
    return go(tuple(needs))
def shop_b(price, special, needs):
    n = len(price); states = list(product(*[range(x + 1) for x in needs])); dp = {}
    for st in states:
        b = sum(a * p for a, p in zip(st, price))
        for s in special:
            r = tuple(st[i] - s[i] for i in range(n))
            if min(r) >= 0 and r != st: b = min(b, s[n] + dp[r])
        dp[st] = b
    return dp[tuple(needs)]
def gshop(n, m, nm, pm):
    return [arr(n, 1, pm), [arr(n, 0, 3) + [ri(1, 3 * pm)] for _ in range(m)], arr(n, 0, nm)]
check(shop, shop_b, lambda: gshop(ri(1, 3), ri(1, 4), 4, 8))
P(638, "shoppingOffers", [["price", "number[]"], ["special", "number[][]"], ["needs", "number[]"]], "number",
"""A shop sells `n` items; item `i` costs `price[i]`. It also has bundle offers: `special[j]` has length `n + 1`, its first `n` entries say how many of each item the bundle contains, and its last entry is the bundle's price. You may buy any bundle as many times as you like.

You need exactly `needs[i]` of each item `i` — buying extra is not allowed. Return the lowest total cost.

Constraints: 1 ≤ n ≤ 6, 1 ≤ special.length ≤ 100, 0 ≤ special[j][i] ≤ 10, 0 ≤ price[i] ≤ 10, 0 ≤ needs[i] ≤ 6, 0 ≤ special[j][n] ≤ 50.""", shop,
 [[[2, 5], [[3, 0, 5], [1, 2, 10]], [3, 2]], [[2, 3, 4], [[1, 1, 0, 4], [2, 2, 1, 9]], [1, 2, 1]], [[5], [[2, 12]], [3]],
  [[1, 1], [[1, 1, 5]], [2, 2]], [[3, 4], [[0, 0, 0]], [0, 0]]]
 + [gshop(ri(1, 6), ri(1, 30), 5, 10) for _ in range(3)]
 + [[arr(6, 1, 10), [arr(6, 0, 3) + [ri(1, 50)] for _ in range(100)], arr(6, 3, 6)]])

# ---------------- 1449 ----------------
def largest(cost, target):
    NEG = -10**9; dp = [0] + [NEG] * target
    for t in range(1, target + 1):
        for c in cost:
            if c <= t and dp[t - c] + 1 > dp[t]: dp[t] = dp[t - c] + 1
    if dp[target] < 0: return "0"
    out = []; t = target
    for d in range(9, 0, -1):
        c = cost[d - 1]
        while c <= t and dp[t - c] == dp[t] - 1: out.append(str(d)); t -= c
    return "".join(out)
def largest_b(cost, target):
    @lru_cache(None)
    def go(t):
        if t == 0: return ""
        best = None
        for d in range(1, 10):
            c = cost[d - 1]
            if c <= t:
                r = go(t - c)
                if r is not None:
                    s = "".join(sorted(r + str(d), reverse=True))
                    if best is None or (len(s), s) > (len(best), best): best = s
        return best
    r = go(target); return "0" if r is None else r
check(largest, largest_b, lambda: [arr(9, 1, 12), ri(1, 25)])
P(1449, "largestNumber", [["cost", "number[]"], ["target", "number"]], "string",
"""Writing the digit `d` (1 to 9) costs `cost[d − 1]`. Build a number whose digits' costs add up to exactly `target`; digit 0 is not allowed. Return the largest such number as a string, or `"0"` if no number has total cost exactly `target`.

Constraints: cost.length = 9, 1 ≤ cost[i] ≤ 5000, 1 ≤ target ≤ 5000.""", largest,
 [[[4, 3, 2, 5, 6, 7, 2, 5, 5], 9], [[7, 6, 5, 5, 5, 6, 8, 7, 8], 12], [[2, 4, 6, 2, 4, 6, 4, 4, 4], 5],
  [[1, 1, 1, 1, 1, 1, 1, 1, 1], 3], [[5000] * 9, 1]]
 + [[arr(9, 1, 30), ri(1, 200)] for _ in range(3)]
 + [[arr(9, 40, 5000), 5000], [arr(9, 2, 9), 4999]])

# ---------------- 3183 ----------------
def ways3183(n):
    dp = [1] + [0] * n
    for c in (1, 2, 6):
        for i in range(c, n + 1): dp[i] = (dp[i] + dp[i - c]) % MOD
    return sum(dp[n - 4 * j] for j in range(3) if n - 4 * j >= 0) % MOD
def ways3183_b(n):
    t = 0
    for f in range(3):
        for s in range(0, n // 6 + 1):
            for w in range(0, n // 2 + 1):
                if 4 * f + 6 * s + 2 * w <= n: t += 1
    return t % MOD
check(ways3183, ways3183_b, lambda: [ri(1, 60)])
P(3183, "numberOfWays", [["n", "number"]], "number",
"""You have unlimited coins of values 1, 2 and 6, and exactly two coins of value 4. Return the number of ways to pay exactly `n`, where the order of the coins does not matter, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁵.""", ways3183, [[4], [12], [5], [1], [2], [8], [100], [777], [54321], [100000]])

# ---------------- 3592 ----------------
def invcoin(numWays):
    n = len(numWays); dp = [1] + [0] * n; coins = []
    for i in range(1, n + 1):
        if numWays[i - 1] == dp[i] + 1:
            coins.append(i)
            for j in range(i, n + 1): dp[j] += dp[j - i]
        elif numWays[i - 1] != dp[i]: return []
    return coins
def ways_of(coins, n):
    dp = [1] + [0] * n
    for c in coins:
        for j in range(c, n + 1): dp[j] += dp[j - c]
    return dp[1:]
def invcoin_b(numWays):
    n = len(numWays)
    for m in range(1 << n):
        cs = [i + 1 for i in range(n) if m >> i & 1]
        if ways_of(cs, n) == numWays: return cs
    return []
def ginv(n):
    w = ways_of([c for c in range(1, n + 1) if R.random() < .3], n)
    if R.random() < .4: i = ri(0, n - 1); w[i] = max(0, w[i] + R.choice([-1, 1]))
    return [w]
check(invcoin, invcoin_b, lambda: ginv(ri(1, 9)))
P(3592, "findCoins", [["numWays", "number[]"]], "number[]",
"""There is an unknown set of distinct coin denominations, each a positive integer, with an unlimited supply of each. For every amount `i` from 1 to `n`, `numWays[i − 1]` is the number of ways to pay exactly `i` (order of coins does not matter).

Return the denominations in increasing order. If no set of denominations produces exactly these counts, return an empty array. (When a set exists it is unique.)

Constraints: 1 ≤ n ≤ 100, 0 ≤ numWays[i] ≤ 2·10⁸.""", invcoin,
 [[[0, 1, 0, 2, 0, 3, 0, 4, 0, 5]], [[1, 2, 2, 3, 4]], [[1, 2, 3, 4, 15]], [[0]], [[1]], [[0, 0, 0, 1]]]
 + [ginv(ri(10, 60)) for _ in range(3)]
 + [[ways_of([c for c in range(1, 101) if c % 3 == 0 or c > 40], 100)], [ways_of([c for c in range(5, 101) if R.random() < .5], 100)]])

# ---------------- 3610 ----------------
def primes_upto(m):
    ps = []; x = 2
    while len(ps) < m:
        if all(x % p for p in ps if p * p <= x): ps.append(x)
        x += 1
    return ps
PR = primes_upto(1000)
def minprimes(n, m):
    INF = 10**9; dp = [0] + [INF] * n
    for p in PR[:m]:
        if p > n: break
        for i in range(p, n + 1):
            if dp[i - p] + 1 < dp[i]: dp[i] = dp[i - p] + 1
    return dp[n] if dp[n] < INF else -1
def minprimes_b(n, m):
    ps = PR[:m]
    @lru_cache(None)
    def go(t, i):
        if t == 0: return 0
        if i == len(ps): return 10**9
        r = go(t, i + 1)
        if ps[i] <= t: r = min(r, 1 + go(t - ps[i], i))
        return r
    r = go(n, 0); return r if r < 10**9 else -1
check(minprimes, minprimes_b, lambda: [ri(1, 40), ri(1, 6)])
P(3610, "minNumberOfPrimes", [["n", "number"], ["m", "number"]], "number",
"""Using only the first `m` prime numbers, each as many times as you like, write `n` as a sum of primes. Return the fewest primes needed, or −1 if it cannot be done.

Constraints: 1 ≤ n, m ≤ 1000.""", minprimes,
 [[10, 2], [15, 5], [7, 6], [1, 1], [3, 1], [2, 1], [997, 1000], [1000, 3], [999, 1], [883, 7], [1000, 1000]])

# ---------------- 368 ----------------
def divsub(nums):
    a = sorted(nums); dp = [1] * len(a)
    for i in range(len(a)):
        for j in range(i):
            if a[i] % a[j] == 0 and dp[j] + 1 > dp[i]: dp[i] = dp[j] + 1
    return max(dp)
def divsub_b(nums):
    best = 0
    for m in range(1, 1 << len(nums)):
        s = [nums[i] for i in range(len(nums)) if m >> i & 1]
        if all(x % y == 0 or y % x == 0 for x, y in combinations(s, 2)): best = max(best, len(s))
    return best
check(divsub, divsub_b, lambda: [R.sample(range(1, 40), ri(1, 9))])
P(368, "largestDivisibleSubset", [["nums", "number[]"]], "number",
"""`nums` contains distinct positive integers. A subset is divisible if, for every two of its elements, one divides the other. Return the size of the largest divisible subset.

Constraints: 1 ≤ nums.length ≤ 600, 1 ≤ nums[i] ≤ 2·10⁹, all values distinct.""", divsub,
 [[[1, 2, 3]], [[1, 2, 4, 8]], [[7]], [[3, 5, 7, 11]], [[4, 8, 10, 240]]]
 + [[R.sample(range(1, 200), ri(5, 60))] for _ in range(3)]
 + [[R.sample(range(1, 2000), 600)], [R.sample(range(1, 2 * 10**9), 600)]])

# ---------------- 376 ----------------
def wiggle(nums):
    up = down = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]: up = down + 1
        elif nums[i] < nums[i - 1]: down = up + 1
    return max(up, down)
def wiggle_b(nums):
    best = 1
    for m in range(1, 1 << len(nums)):
        s = [nums[i] for i in range(len(nums)) if m >> i & 1]
        d = [s[i + 1] - s[i] for i in range(len(s) - 1)]
        if all(x != 0 for x in d) and all(d[i] * d[i + 1] < 0 for i in range(len(d) - 1)): best = max(best, len(s))
    return best
check(wiggle, wiggle_b, lambda: [arr(ri(1, 10), 0, 5)])
P(376, "wiggleMaxLength", [["nums", "number[]"]], "number",
"""A sequence wiggles if the differences between consecutive elements are all non-zero and strictly alternate in sign (positive, negative, positive, … or the reverse). A single element, or two different elements, also count as wiggling.

Return the length of the longest subsequence of `nums` that wiggles.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 1000.""", wiggle,
 [[[1, 7, 4, 9, 2, 5]], [[1, 17, 5, 10, 13, 15, 10, 5, 16, 8]], [[1, 2, 3, 4, 5]], [[3]], [[2, 2, 2]], [[2, 1]]]
 + [[arr(ri(1, 50), 0, 20)] for _ in range(3)] + [[arr(1000, 0, 1000)], [list(range(1000))]])

# ---------------- 446 ----------------
def arith2(nums):
    dp = [defaultdict(int) for _ in nums]; tot = 0
    for i in range(len(nums)):
        for j in range(i):
            d = nums[i] - nums[j]; c = dp[j][d]
            tot += c; dp[i][d] += c + 1
    return tot
def arith2_b(nums):
    t = 0
    for m in range(1 << len(nums)):
        s = [nums[i] for i in range(len(nums)) if m >> i & 1]
        if len(s) >= 3 and len({s[i + 1] - s[i] for i in range(len(s) - 1)}) == 1: t += 1
    return t
check(arith2, arith2_b, lambda: [arr(ri(1, 10), -4, 4)])
P(446, "numberOfArithmeticSlices", [["nums", "number[]"]], "number",
"""A sequence is arithmetic if it has at least three elements and every pair of consecutive elements has the same difference. Count the subsequences of `nums` that are arithmetic. Subsequences that pick different index sets count separately even if their values match. The answer is below 2³¹.

Constraints: 1 ≤ nums.length ≤ 500, −2³¹ ≤ nums[i] ≤ 2³¹ − 1.""", arith2,
 [[[2, 4, 6, 8, 10]], [[7, 7, 7, 7, 7]], [[1, 2]], [[1]], [[1, 3, 2]], [[-2147483648, 0, 2147483647]]]
 + [[arr(ri(5, 60), -10, 10)] for _ in range(3)]
 + [[arr(500, -2**31, 2**31 - 1)], [arr(500, 0, 60)]])

# ---------------- 646 ----------------
def chain(pairs):
    cur = -float("inf"); c = 0
    for a, b in sorted(pairs, key=lambda p: p[1]):
        if a > cur: cur = b; c += 1
    return c
def chain_b(pairs):
    best = 0
    for perm in permutations(pairs):
        for k in range(1, len(perm) + 1):
            if all(perm[i][1] < perm[i + 1][0] for i in range(k - 1)): best = max(best, k)
    return best
def gpairs(n, lo, hi): return [(lambda a: [a, ri(a + 1, a + ri(1, 10))])(ri(lo, hi)) for _ in range(n)]
check(chain, chain_b, lambda: [gpairs(ri(1, 5), -10, 10)], n=100)
P(646, "findLongestChain", [["pairs", "number[][]"]], "number",
"""Each pair `[a, b]` has `a < b`. Pair `[c, d]` may follow pair `[a, b]` in a chain when `b < c`. Using each pair at most once and in any order, return the length of the longest chain you can form.

Constraints: 1 ≤ pairs.length ≤ 1000, −1000 ≤ a < b ≤ 1000.""", chain,
 [[[[1, 2], [2, 3], [3, 4]]], [[[1, 2], [7, 8], [4, 5]]], [[[0, 5]]], [[[1, 3], [1, 3], [1, 3]]], [[[-1000, 1000], [-5, -4], [4, 5]]]]
 + [[gpairs(ri(5, 100), -990, 990)] for _ in range(3)] + [[gpairs(1000, -990, 980)]])

# ---------------- 873 ----------------
def fibsub(arr_):
    idx = {v: i for i, v in enumerate(arr_)}; dp = {}; best = 0
    for k in range(len(arr_)):
        for j in range(k):
            i = idx.get(arr_[k] - arr_[j])
            if i is not None and i < j:
                v = dp.get((i, j), 2) + 1; dp[(j, k)] = v
                if v > best: best = v
    return best
def fibsub_b(a):
    best = 0
    for m in range(1 << len(a)):
        s = [a[i] for i in range(len(a)) if m >> i & 1]
        if len(s) >= 3 and all(s[i] + s[i + 1] == s[i + 2] for i in range(len(s) - 2)): best = max(best, len(s))
    return best
check(fibsub, fibsub_b, lambda: [sorted(R.sample(range(1, 30), ri(1, 10)))])
P(873, "lenLongestFibSubseq", [["arr", "number[]"]], "number",
"""`arr` is strictly increasing. A sequence `x` is Fibonacci-like if it has at least 3 elements and `x[i] + x[i+1] = x[i+2]` for every valid `i`. Return the length of the longest Fibonacci-like subsequence of `arr`, or 0 if none exists.

Constraints: 3 ≤ arr.length ≤ 500, 1 ≤ arr[i] ≤ 10⁹, strictly increasing.""", fibsub,
 [[[1, 2, 3, 4, 5, 6, 7, 8]], [[1, 3, 7, 11, 12, 14, 18]], [[1, 4, 9]], [[1, 2, 3]], [[2, 4, 7, 8, 9, 10, 14, 15, 18, 23, 32, 50]]]
 + [[sorted(R.sample(range(1, 100), ri(3, 40)))] for _ in range(3)]
 + [[sorted(R.sample(range(1, 1500), 500))], [sorted(R.sample(range(1, 10**9), 500))]])

# ---------------- 960 ----------------
def delcols(strs):
    m = len(strs[0]); dp = [1] * m
    for j in range(m):
        for i in range(j):
            if dp[i] + 1 > dp[j] and all(s[i] <= s[j] for s in strs): dp[j] = dp[i] + 1
    return m - max(dp)
def delcols_b(strs):
    m = len(strs[0]); best = m
    for mask in range(1 << m):
        keep = [i for i in range(m) if mask >> i & 1]
        if all(all(s[keep[t]] <= s[keep[t + 1]] for t in range(len(keep) - 1)) for s in strs): best = min(best, m - len(keep))
    return best
check(delcols, delcols_b, lambda: (lambda L: [[word(L, "abcd") for _ in range(ri(1, 4))]])(ri(1, 8)))
P(960, "minDeletionSize", [["strs", "string[]"]], "number",
"""All strings in `strs` have the same length. You delete a set of column indices, removing that position from every string. Afterwards every string on its own must have its characters in non-decreasing order. Return the fewest columns you must delete.

Constraints: 1 ≤ strs.length ≤ 100, 1 ≤ strs[i].length ≤ 100, lowercase letters.""", delcols,
 [[["babca", "bbazb"]], [["edcba"]], [["ghi", "def", "abc"]], [["a"]], [["zyx", "abc"]]]
 + [(lambda L: [[word(L, "abcdef") for _ in range(ri(1, 10))]])(ri(1, 30)) for _ in range(3)]
 + [[[word(100, "abcdefghijklmnopqrstuvwxyz") for _ in range(100)]], [["".join(sorted(word(100, "abcdefghijklmnopqrstuvwxyz"))) for _ in range(3)]]])

# ---------------- 1027 ----------------
def longarith(nums):
    dp = [dict() for _ in nums]; best = 2
    for i in range(len(nums)):
        di = dp[i]
        for j in range(i):
            d = nums[i] - nums[j]; v = dp[j].get(d, 1) + 1
            if v > di.get(d, 0): di[d] = v
            if v > best: best = v
    return best
def longarith_b(nums):
    best = 2
    for m in range(1 << len(nums)):
        s = [nums[i] for i in range(len(nums)) if m >> i & 1]
        if len(s) >= 2 and len({s[i + 1] - s[i] for i in range(len(s) - 1)}) == 1: best = max(best, len(s))
    return best
check(longarith, longarith_b, lambda: [arr(ri(2, 10), 0, 8)])
P(1027, "longestArithSeqLength", [["nums", "number[]"]], "number",
"""Return the length of the longest subsequence of `nums` in which every two consecutive elements differ by the same amount (the difference may be zero or negative).

Constraints: 2 ≤ nums.length ≤ 600, 0 ≤ nums[i] ≤ 500.""", longarith,
 [[[3, 6, 9, 12]], [[9, 4, 7, 2, 10]], [[20, 1, 15, 3, 10, 5, 8]], [[1, 1]], [[5, 5, 5, 1]]]
 + [[arr(ri(2, 80), 0, 500)] for _ in range(3)] + [[arr(600, 0, 500)], [arr(600, 0, 20)]])

# ---------------- 1048 ----------------
def strchain(words):
    dp = {}; best = 0
    for w in sorted(words, key=len):
        v = max([dp.get(w[:i] + w[i + 1:], 0) for i in range(len(w))] + [0]) + 1
        dp[w] = v; best = max(best, v)
    return best
def strchain_b(words):
    ws = list(set(words))
    def pred(a, b): return len(b) == len(a) + 1 and any(b[:i] + b[i + 1:] == a for i in range(len(b)))
    @lru_cache(None)
    def go(i): return 1 + max([go(j) for j in range(len(ws)) if pred(ws[i], ws[j])] + [0])
    return max(go(i) for i in range(len(ws)))
def gwords(n, ml, abc): return list({word(ri(1, ml), abc) for _ in range(n)})
check(strchain, strchain_b, lambda: [gwords(ri(1, 12), 4, "ab")])
P(1048, "longestStrChain", [["words", "string[]"]], "number",
"""Word `a` is a predecessor of word `b` if inserting exactly one letter somewhere in `a` (without reordering the rest) gives `b`. A chain is a sequence of words where each is a predecessor of the next. Using words from `words` (all distinct), return the length of the longest chain. A single word is a chain of length 1.

Constraints: 1 ≤ words.length ≤ 1000, 1 ≤ words[i].length ≤ 16, lowercase letters, all distinct.""", strchain,
 [[["a", "b", "ba", "bca", "bda", "bdca"]], [["xbc", "pcxbcf", "xb", "cxbc", "pcxbc"]], [["abcd", "dbqca"]], [["z"]], [["ab", "cd", "ef"]]]
 + [[gwords(ri(10, 200), 6, "abc")] for _ in range(3)] + [[gwords(1000, 8, "ab")], [gwords(1000, 16, "abcd")]])

# ---------------- 1187 ----------------
def mkinc(arr1, arr2):
    b = sorted(set(arr2)); dp = {-1: 0}   # last value -> min ops
    for x in arr1:
        nd = {}
        for last, c in dp.items():
            if x > last and nd.get(x, 10**9) > c: nd[x] = c
            k = bisect.bisect_right(b, last)
            if k < len(b) and nd.get(b[k], 10**9) > c + 1: nd[b[k]] = c + 1
        if not nd: return -1
        dp = nd
    return min(dp.values())
def mkinc_b(arr1, arr2):
    best = 10**9
    for ch in product(range(len(arr2) + 1), repeat=len(arr1)):
        a = [arr1[i] if c == 0 else arr2[c - 1] for i, c in enumerate(ch)]
        if all(a[i] < a[i + 1] for i in range(len(a) - 1)): best = min(best, sum(1 for c in ch if c))
    return best if best < 10**9 else -1
check(mkinc, mkinc_b, lambda: [arr(ri(1, 5), 0, 8), arr(ri(1, 4), 0, 8)])
P(1187, "makeArrayIncreasing", [["arr1", "number[]"], ["arr2", "number[]"]], "number",
"""In one operation you pick an index `i` of `arr1` and an index `j` of `arr2` and set `arr1[i] = arr2[j]`. Elements of `arr2` may be used any number of times. Return the fewest operations that make `arr1` strictly increasing, or −1 if that is impossible.

Constraints: 1 ≤ arr1.length, arr2.length ≤ 500, 0 ≤ arr1[i], arr2[i] ≤ 10⁹.""", mkinc,
 [[[1, 5, 3, 6, 7], [1, 3, 2, 4]], [[1, 5, 3, 6, 7], [4, 3, 1]], [[1, 5, 3, 6, 7], [1, 6, 3, 3]], [[5], [1]], [[3, 2, 1], [1]], [[0, 0, 0], [1, 2]]]
 + [[arr(ri(5, 50), 0, 60), arr(ri(1, 50), 0, 60)] for _ in range(3)]
 + [[arr(500, 0, 10**9), arr(500, 0, 10**9)], [arr(500, 0, 2000), arr(500, 0, 2000)]])

dump(__file__)

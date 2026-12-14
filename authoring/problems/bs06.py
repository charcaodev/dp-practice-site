from pk import *
def qs(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out

# ======================= 3479 =======================
def numOfUnplacedFruits(fruits, baskets):
    n = len(baskets); size = 1
    while size < n: size *= 2
    t = [0] * (2 * size)
    for i, b in enumerate(baskets): t[size + i] = b
    for i in range(size - 1, 0, -1): t[i] = max(t[2 * i], t[2 * i + 1])
    miss = 0
    for f in fruits:
        if t[1] < f: miss += 1; continue
        i = 1
        while i < size: i = 2 * i if t[2 * i] >= f else 2 * i + 1
        t[i] = 0; i //= 2
        while i: t[i] = max(t[2 * i], t[2 * i + 1]); i //= 2
    return miss
def fruits_b(fruits, baskets):
    b = baskets[:]; miss = 0
    for f in fruits:
        for j in range(len(b)):
            if b[j] >= f: b[j] = 0; break
        else: miss += 1
    return miss
check(numOfUnplacedFruits, fruits_b, lambda: (lambda n: [arr(n, 1, 9), arr(n, 1, 9)])(ri(1, 9)))
P(3479, "numOfUnplacedFruits", [["fruits", "number[]"], ["baskets", "number[]"]], "number",
"""You have `n` fruit types with quantities `fruits[i]` and `n` baskets with capacities `baskets[j]`. Go through the fruit types from left to right. Each one goes into the leftmost basket that is still empty and whose capacity is at least the fruit's quantity. A basket holds at most one fruit type. If no such basket exists, the fruit type stays unplaced.

Return the number of fruit types that stay unplaced. Aim for O(n log n).

Constraints: 1 ≤ n ≤ 2500, fruits.length = baskets.length = n, 1 ≤ fruits[i], baskets[j] ≤ 10⁹.""", numOfUnplacedFruits,
 [[[4, 2, 5], [3, 5, 4]], [[3, 6, 1], [6, 4, 7]], [[9], [3]], [[1], [1]], [[5, 5, 5], [5, 5, 5]], [[2, 2, 2], [1, 1, 1]]]
 + [(lambda n: [arr(n, 1, 50), arr(n, 1, 50)])(ri(5, 300)) for _ in range(3)]
 + [[arr(800, 1, 10**9), arr(800, 1, 10**9)], [arr(2500, 1, 1000), arr(2500, 1, 1000)]])

# ======================= 3488 =======================
def solveQueries(nums, queries):
    n = len(nums); pos = defaultdict(list)
    for i, v in enumerate(nums): pos[v].append(i)
    best = [-1] * n
    for v, p in pos.items():
        m = len(p)
        if m == 1: continue
        for t in range(m):
            a = p[t - 1]; b = p[(t + 1) % m]; i = p[t]
            da = (i - a) % n; db = (b - i) % n
            best[i] = min(da, db)
    return [best[q] for q in queries]
def sq_b(nums, queries):
    n = len(nums); out = []
    for q in queries:
        d = [min(abs(q - j), n - abs(q - j)) for j in range(n) if j != q and nums[j] == nums[q]]
        out.append(min(d) if d else -1)
    return out
check(solveQueries, sq_b, lambda: (lambda n: [arr(n, 1, 4), arr(ri(1, 6), 0, n - 1)])(ri(1, 9)))
P(3488, "solveQueries", [["nums", "number[]"], ["queries", "number[]"]], "number[]",
"""`nums` is a circular array: index `n - 1` is next to index `0`. For each query index `i = queries[k]`, find the smallest circular distance between `i` and any other index `j ≠ i` with `nums[j] == nums[i]`. The circular distance between `i` and `j` is `min(|i - j|, n - |i - j|)`. If no such `j` exists, the answer is −1.

Return the answers in query order.

Constraints: 1 ≤ queries.length ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁶, 0 ≤ queries[k] < nums.length.""", solveQueries,
 [[[1, 3, 1, 4, 1, 3, 2], [0, 3, 5]], [[1, 2, 3, 4], [0, 1, 2, 3]], [[7, 5, 5, 7], [0, 1]], [[1], [0]], [[2, 2], [1, 0]], [[3, 3, 3, 3, 3], [2]]]
 + [(lambda n: [arr(n, 1, 6), arr(ri(1, n), 0, n - 1)])(ri(5, 200)) for _ in range(3)]
 + [[arr(2000, 1, 200), arr(1500, 0, 1999)], [arr(2000, 1, 10**6), arr(500, 0, 1999)]])

# ======================= 3501 =======================
def maxActiveSectionsAfterTrade(s, queries):
    n = len(s); ones = s.count("1"); gs = []; i = 0
    while i < n:
        if s[i] == "0":
            j = i
            while j + 1 < n and s[j + 1] == "0": j += 1
            gs.append((i, j)); i = j + 1
        else: i += 1
    m = len(gs); starts = [g[0] for g in gs]; ends = [g[1] for g in gs]
    pr = [gs[i][1] - gs[i][0] + 1 + gs[i + 1][1] - gs[i + 1][0] + 1 for i in range(m - 1)]
    sp = [pr]; k = 1
    while 2 * k <= len(pr):
        p = sp[-1]; sp.append([max(p[i], p[i + k]) for i in range(len(p) - k)]); k *= 2
    def rmq(a, b):
        if a > b: return 0
        j = (b - a + 1).bit_length() - 1
        return max(sp[j][a], sp[j][b - (1 << j) + 1])
    out = []
    for l, r in queries:
        a = bisect.bisect_left(ends, l); b = bisect.bisect_right(starts, r) - 1
        if b - a < 1: out.append(ones); continue
        L = lambda t: min(ends[t], r) - max(starts[t], l) + 1
        g = max(L(a) + L(a + 1), L(b - 1) + L(b), rmq(a + 1, b - 2))
        out.append(ones + g)
    return out
def mast_b(s, queries):
    out = []
    for l, r in queries:
        t = "1" + s[l:r + 1] + "1"; best = s.count("1"); m = len(t)
        def blocks(x, c):
            res = []; i = 0
            while i < len(x):
                if x[i] == c:
                    j = i
                    while j + 1 < len(x) and x[j + 1] == c: j += 1
                    if i > 0 and j < len(x) - 1: res.append((i, j))
                    i = j + 1
                else: i += 1
            return res
        for i, j in blocks(t, "1"):
            u = t[:i] + "0" * (j - i + 1) + t[j + 1:]
            for p, q in blocks(u, "0"):
                w = u[:p] + "1" * (q - p + 1) + u[q + 1:]
                best = max(best, s[:l].count("1") + w[1:-1].count("1") + s[r + 1:].count("1"))
        out.append(best)
    return out
check(maxActiveSectionsAfterTrade, mast_b, lambda: (lambda n: [word(n, "01"), qs(n, 5)])(ri(1, 10)), n=300)
P(3501, "maxActiveSectionsAfterTrade", [["s", "string"], ["queries", "number[][]"]], "number[]",
"""`s` is a binary string; a `'1'` is active and a `'0'` is inactive. For each query `[l, r]`, look at the substring `s[l..r]` and pad it with a `'1'` on each side to get `t = "1" + s[l..r] + "1"`. In `t` you may make at most one trade, which is two steps in order:

1. Pick a maximal block of `'1'`s that has a `'0'` immediately on both sides, and turn it all into `'0'`s.
2. Then pick a maximal block of `'0'`s that has a `'1'` immediately on both sides, and turn it all into `'1'`s.

Drop the two padding characters and put the substring back into `s`. The answer for the query is the largest possible number of `'1'`s in the whole of `s` afterwards. Queries are independent (each starts from the original `s`).

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ queries.length ≤ 1000, 0 ≤ l ≤ r < s.length.""", maxActiveSectionsAfterTrade,
 [["01", [[0, 1]]], ["0100", [[0, 3], [0, 2], [1, 3], [2, 3]]], ["1000100", [[1, 5], [0, 6], [0, 4]]],
  ["1111", [[0, 3], [1, 2]]], ["0000", [[0, 3]]], ["0", [[0, 0]]], ["10101", [[0, 4], [1, 3], [0, 2]]]]
 + [(lambda n: [word(n, "01"), qs(n, 30)])(ri(5, 60)) for _ in range(3)]
 + [(lambda n: [word(n, "0001"), qs(n, 300)])(3000), [word(10000, "0011"), qs(10000, 1000)]])

# ======================= 3508 =======================
def router(ops, args):
    out = []; q = deque(); seen = set(); byd = defaultdict(list); head = defaultdict(int); lim = 0
    def pop():
        s, d, t = q.popleft(); seen.discard((s, d, t)); head[d] += 1; return [s, d, t]
    for op, a in zip(ops, args):
        if op == "Router": lim = a[0]; out.append([])
        elif op == "addPacket":
            k = tuple(a)
            if k in seen: out.append([0]); continue
            if len(q) == lim: pop()
            q.append(k); seen.add(k); byd[a[1]].append(a[2]); out.append([1])
        elif op == "forwardPacket": out.append(pop() if q else [])
        else:
            d, lo, hi = a; L = byd[d]; h = head[d]
            out.append([bisect.bisect_right(L, hi, h) - bisect.bisect_left(L, lo, h)])
    return out
def router_b(ops, args):
    out = []; q = []; lim = 0
    for op, a in zip(ops, args):
        if op == "Router": lim = a[0]; out.append([])
        elif op == "addPacket":
            if a in q: out.append([0]); continue
            if len(q) == lim: q.pop(0)
            q.append(a); out.append([1])
        elif op == "forwardPacket": out.append(q.pop(0) if q else [])
        else: out.append([sum(1 for s, d, t in q if d == a[0] and a[1] <= t <= a[2])])
    return out
def routerCase(m, lim, S, T):
    ops, args, t = ["Router"], [[lim]], 1
    for _ in range(m):
        x = R.random()
        if x < .55: t += ri(0, 2); ops.append("addPacket"); args.append([ri(1, S), ri(1, S), t])
        elif x < .75: ops.append("forwardPacket"); args.append([])
        else:
            lo = ri(1, t); ops.append("getCount"); args.append([ri(1, S), lo, ri(lo, t + 1)])
    return [ops, args]
check(router, router_b, lambda: routerCase(ri(1, 25), ri(2, 5), 3, 0))
P(3508, "router", [["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""Simulate a network router that stores packets in arrival order. Operations come in `ops`, with arguments in `args` at the same index:

- `"Router"` `[memoryLimit]`: always first; the router can store at most `memoryLimit` packets. Output `[]`.
- `"addPacket"` `[source, destination, timestamp]`: if a stored packet has exactly the same three values, ignore the new one and output `[0]`. Otherwise, if the router is full, first discard the oldest stored packet, then store the new one and output `[1]`.
- `"forwardPacket"`: remove the oldest stored packet and output it as `[source, destination, timestamp]`, or output `[]` if nothing is stored.
- `"getCount"` `[destination, startTime, endTime]`: output `[c]`, where `c` is the number of stored packets with that destination and a timestamp in `[startTime, endTime]`.

Timestamps passed to `addPacket` never decrease. Return the list of outputs.

Constraints: 2 ≤ memoryLimit ≤ 10⁵, 1 ≤ source, destination ≤ 2·10⁵, 1 ≤ timestamp ≤ 10⁹, startTime ≤ endTime, 1 ≤ ops.length ≤ 701.""", router,
 [[["Router", "addPacket", "addPacket", "addPacket", "addPacket", "addPacket", "forwardPacket", "addPacket", "getCount"],
   [[3], [1, 4, 90], [2, 5, 90], [1, 4, 90], [3, 5, 95], [4, 5, 105], [], [5, 2, 110], [5, 100, 110]]],
  [["Router", "addPacket", "forwardPacket", "forwardPacket"], [[2], [7, 4, 90], [], []]],
  [["Router", "addPacket", "addPacket", "addPacket", "getCount", "getCount"], [[2], [1, 2, 1], [3, 2, 2], [4, 2, 3], [2, 1, 3], [2, 1, 1]]]]
 + [routerCase(ri(10, 60), ri(2, 6), 4, 0) for _ in range(4)]
 + [routerCase(700, 50, 30, 0), routerCase(500, 10**5, 5, 0)])

# ======================= 3605 =======================
def minStable(nums, maxC):
    n = len(nums); sp = [nums[:]]; k = 1
    while 2 * k <= n:
        p = sp[-1]; sp.append([math.gcd(p[i], p[i + k]) for i in range(len(p) - k)]); k *= 2
    def g(a, b):
        j = (b - a + 1).bit_length() - 1
        return math.gcd(sp[j][a], sp[j][b - (1 << j) + 1])
    def need(L):
        cnt = 0; last = -1
        for i in range(n):
            a = i - L
            if a > last and g(a, i) >= 2:
                cnt += 1; last = i
                if cnt > maxC: return False
        return True
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if need(mid): hi = mid
        else: lo = mid + 1
    return lo
def minStable_b(nums, maxC):
    n = len(nums); best = n
    for c in range(min(maxC, n) + 1):
        for S in combinations(range(n), c):
            a = [1 if i in S else v for i, v in enumerate(nums)]; m = 0
            for i in range(n):
                g = 0
                for j in range(i, n):
                    g = math.gcd(g, a[j])
                    if g < 2: break
                    m = max(m, j - i + 1)
            best = min(best, m)
    return best
check(minStable, minStable_b, lambda: [arr(ri(1, 8), 1, 12), ri(0, 4)], n=300)
P(3605, "minStable", [["nums", "number[]"], ["maxC", "number"]], "number",
"""A subarray is stable if the greatest common divisor of its elements is at least 2. The stability factor of an array is the length of its longest stable subarray (0 if there is none).

You may change at most `maxC` elements of `nums`, each to any integer you like. Return the smallest stability factor you can reach.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ maxC ≤ nums.length.""", minStable,
 [[[3, 5, 10], 1], [[2, 6, 8], 2], [[2, 4, 9, 6], 1], [[1, 1, 1], 0], [[7], 0], [[7], 1], [[4, 4, 4, 4, 4, 4], 0], [[4, 4, 4, 4, 4, 4], 2]]
 + [[arr(n, 1, 30), ri(0, n // 3)] for n in [10, 40, 200]]
 + [[[R.choice([2, 4, 6, 3, 9, 12, 1]) * ri(1, 10**4) for _ in range(3000)], 100],
    [[2 * ri(1, 5 * 10**4) for _ in range(3000)], 200]])

# ======================= 3639 =======================
def minTime(s, order, k):
    n = len(s)
    def valid(t):
        st = sorted(order[:t + 1]); prev = -1; bad = 0
        for p in st + [n]:
            L = p - prev - 1; bad += L * (L + 1) // 2; prev = p
        return n * (n + 1) // 2 - bad >= k
    if not valid(n - 1): return -1
    lo, hi = 0, n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if valid(mid): hi = mid
        else: lo = mid + 1
    return lo
def minTime_b(s, order, k):
    a = list(s); n = len(a)
    for t, i in enumerate(order):
        a[i] = "*"
        c = sum(1 for x in range(n) for y in range(x, n) if "*" in a[x:y + 1])
        if c >= k: return t
    return -1
def perm(n): p = list(range(n)); R.shuffle(p); return p
check(minTime, minTime_b, lambda: (lambda n: [word(n, "ab"), perm(n), ri(1, n * (n + 1) // 2 + 2)])(ri(1, 7)))
P(3639, "minTime", [["s", "string"], ["order", "number[]"], ["k", "number"]], "number",
"""`order` is a permutation of `0..n-1`, where `n = s.length`. At time `t = 0, 1, ..., n-1`, the character at index `order[t]` of `s` is replaced by `'*'`. The string is active when the number of its substrings (counted by position) that contain at least one `'*'` is at least `k`.

Return the smallest time `t` such that the string is active right after the replacement at time `t`, or −1 if it never becomes active.

Constraints: 1 ≤ n ≤ 3000, s consists of lowercase letters, order is a permutation of 0..n-1, 1 ≤ k ≤ 10⁹.""", minTime,
 [["abc", [1, 0, 2], 2], ["cat", [0, 2, 1], 6], ["xy", [0, 1], 4], ["a", [0], 1], ["a", [0], 2], ["abcd", [3, 2, 1, 0], 10]]
 + [(lambda n: [word(n, "abcz"), perm(n), ri(1, n * (n + 1) // 2 + 5)])(ri(5, 100)) for _ in range(3)]
 + [(lambda n: [word(n, "abcdef"), perm(n), ri(1, 10**9)])(3000), (lambda n: [word(n, "ab"), perm(n), ri(10**6, 4 * 10**6)])(3000)])

# ======================= 3733 =======================
def minimumTime(d, r):
    l = r[0] * r[1] // math.gcd(r[0], r[1])
    def ok(T):
        return T - T // r[0] >= d[0] and T - T // r[1] >= d[1] and T - T // l >= d[0] + d[1]
    lo, hi = 1, 4 * (d[0] + d[1]) + 10
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def mt_b(d, r):
    S = {(0, 0)}; h = 0
    while (d[0], d[1]) not in S:
        h += 1; N = set(S)
        for a, b in S:
            if h % r[0] and a < d[0]: N.add((a + 1, b))
            if h % r[1] and b < d[1]: N.add((a, b + 1))
        S = N
    return h
check(minimumTime, mt_b, lambda: [[ri(1, 8), ri(1, 8)], [ri(2, 5), ri(2, 5)]])
P(3733, "minimumTime", [["d", "number[]"], ["r", "number[]"]], "number",
"""Two drones must make deliveries: drone `i` must complete `d[i]` deliveries. Time runs in whole hours `1, 2, 3, ...`. During each hour at most one delivery can be made in total, by either drone. Drone `i` is recharging, and cannot deliver, during every hour that is a multiple of `r[i]`.

Return the smallest `T` such that all deliveries can be finished within hours `1..T`.

Constraints: d.length = r.length = 2, 1 ≤ d[i] ≤ 10⁹, 2 ≤ r[i] ≤ 3·10⁴.""", minimumTime,
 [[[3, 1], [2, 3]], [[1, 3], [2, 2]], [[2, 1], [3, 4]], [[1, 1], [2, 2]], [[10**9, 10**9], [2, 2]], [[10**9, 10**9], [30000, 29999]]]
 + [[[ri(1, 10**9), ri(1, 10**9)], [ri(2, 30000), ri(2, 30000)]] for _ in range(4)]
 + [[[ri(1, 100), ri(1, 100)], [ri(2, 6), ri(2, 6)]] for _ in range(2)])

# ======================= 3748 =======================
def countStableSubarrays(nums, queries):
    n = len(nums); st = [0] * n
    for i in range(1, n): st[i] = st[i - 1] if nums[i] >= nums[i - 1] else i
    pre = [0]
    for i in range(n): pre.append(pre[-1] + i - st[i] + 1)
    out = []
    for l, r in queries:
        j = min(bisect.bisect_left(st, l, l), r + 1)
        m = j - l; tot = m * (m + 1) // 2 + pre[r + 1] - pre[j]
        out.append(tot)
    return out
def css_b(nums, queries):
    out = []
    for l, r in queries:
        c = 0
        for a in range(l, r + 1):
            for b in range(a, r + 1):
                if all(nums[x] <= nums[x + 1] for x in range(a, b)): c += 1
        out.append(c)
    return out
check(countStableSubarrays, css_b, lambda: (lambda n: [arr(n, 1, 4), qs(n, 5)])(ri(1, 9)))
P(3748, "countStableSubarrays", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""A subarray is stable if it contains no inversion, that is, no pair of positions `i < j` inside it with `nums[i] > nums[j]` (equivalently, it is non-decreasing). For each query `[l, r]`, count the stable subarrays that lie entirely within `nums[l..r]`.

Return the answers in query order.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ queries.length ≤ 700, 0 ≤ l ≤ r < nums.length.""", countStableSubarrays,
 [[[3, 1, 2], [[0, 1], [1, 2], [0, 2]]], [[2, 2], [[0, 1], [0, 0]]], [[5, 4, 3, 2, 1], [[0, 4]]], [[1, 2, 3, 4], [[0, 3], [1, 2]]], [[7], [[0, 0]]]]
 + [(lambda n: [arr(n, 1, 5), qs(n, 30)])(ri(5, 100)) for _ in range(3)]
 + [[sorted(arr(1000, 1, 10**5)), qs(1000, 700)], [arr(3000, 1, 3), qs(3000, 700)]])

# ======================= 3759 =======================
def countElements(nums, k):
    s = sorted(nums); n = len(s)
    return sum(1 for x in nums if n - bisect.bisect_right(s, x) >= k)
def ce_b(nums, k):
    return sum(1 for x in nums if sum(1 for y in nums if y > x) >= k)
check(countElements, ce_b, lambda: (lambda n: [arr(n, 1, 5), ri(0, n - 1)])(ri(1, 9)))
P(3759, "countElements", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the elements `x` of `nums` such that at least `k` elements of `nums` are strictly greater than `x`. Equal values are counted separately.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k < nums.length.""", countElements,
 [[[3, 1, 2], 1], [[5, 5, 5], 2], [[1, 2, 2, 3, 3], 2], [[4], 0], [[5, 5, 5], 0], [[1, 2, 3, 4, 5], 4]]
 + [(lambda n: [arr(n, 1, 20), ri(0, n - 1)])(ri(5, 200)) for _ in range(3)]
 + [[arr(2000, 1, 10**9), ri(0, 1999)], [arr(5000, 1, 100), 2000]])

# ======================= 3762 =======================
def minOperations(nums, k, queries):
    n = len(nums); bad = [0] * n
    for i in range(1, n): bad[i] = bad[i - 1] + (nums[i] % k != nums[i - 1] % k)
    out = []
    for l, r in queries:
        if bad[r] != bad[l]: out.append(-1); continue
        q = sorted(x // k for x in nums[l:r + 1]); m = q[len(q) // 2]
        out.append(sum(abs(x - m) for x in q))
    return out
def mo_b(nums, k, queries):
    out = []
    for l, r in queries:
        sub = nums[l:r + 1]
        if len({x % k for x in sub}) > 1: out.append(-1); continue
        out.append(min(sum(abs(x - t) // k for x in sub) for t in sub))
    return out
check(minOperations, mo_b, lambda: (lambda n: [arr(n, 1, 20), ri(1, 4), qs(n, 5)])(ri(1, 9)))
P(3762, "minOperations", [["nums", "number[]"], ["k", "number"], ["queries", "number[][]"]], "number[]",
"""In one operation you may add `k` to, or subtract `k` from, one element. For each query `[l, r]`, return the minimum number of operations needed to make all elements of `nums[l..r]` equal, or −1 if it is impossible. Queries are independent and only change the subarray they name.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹, 1 ≤ queries.length ≤ 200, 0 ≤ l ≤ r < nums.length.""", minOperations,
 [[[1, 4, 7], 3, [[0, 1], [0, 2]]], [[1, 4], 2, [[0, 1], [1, 1]]], [[5, 5, 5], 7, [[0, 2]]], [[2, 8, 4, 10], 2, [[0, 3], [1, 2]]], [[9], 1, [[0, 0]]]]
 + [(lambda n: [arr(n, 1, 60), ri(1, 5), qs(n, 20)])(ri(5, 80)) for _ in range(3)]
 + [[[3 + 4 * ri(0, 2 * 10**4) for _ in range(3000)], 4, [[ri(0, 99), ri(2900, 2999)] for _ in range(100)] + qs(3000, 100)],
    [arr(1200, 1, 10**9), 1, qs(1200, 150)]])

# ======================= 3771 =======================
def totalScore(hp, damage, requirement):
    n = len(damage); D = [0] + list(accumulate(damage)); tot = 0
    for i in range(n):
        need = D[i + 1] + requirement[i] - hp     # rooms j <= i with D[j] >= need
        tot += max(0, i + 1 - bisect.bisect_left(D, need, 0, i + 1))
    return tot
def ts_b(hp, damage, requirement):
    n = len(damage); tot = 0
    for j in range(n):
        h = hp
        for i in range(j, n):
            h -= damage[i]
            if h >= requirement[i]: tot += 1
    return tot
check(totalScore, ts_b, lambda: (lambda n: [ri(1, 30), arr(n, 1, 8), arr(n, 1, 15)])(ri(1, 9)))
P(3771, "totalScore", [["hp", "number"], ["damage", "number[]"], ["requirement", "number[]"]], "number",
"""A dungeon has rooms `0..n-1` in a row. A run starts at some room `j` with `hp` health points and walks through rooms `j, j+1, ..., n-1`. On entering room `i`, health drops by `damage[i]`; then, if the current health is at least `requirement[i]`, the run earns 1 point. The run always continues to the end, even if health becomes zero or negative.

Let `score(j)` be the points earned by the run that starts at room `j`. Return `score(0) + score(1) + ... + score(n-1)`.

Constraints: 1 ≤ hp ≤ 10⁹, 1 ≤ n = damage.length = requirement.length ≤ 2000, 1 ≤ damage[i], requirement[i] ≤ 10⁴.""", totalScore,
 [[11, [3, 6, 7], [4, 2, 5]], [2, [10000, 1], [1, 1]], [5, [1, 1, 1], [1, 1, 1]], [1, [1], [1]], [10**9, [1, 1, 1, 1], [1, 2, 3, 4]], [3, [5, 5], [10, 10]]]
 + [(lambda n: [ri(1, 300), arr(n, 1, 20), arr(n, 1, 50)])(ri(5, 200)) for _ in range(3)]
 + [[ri(10**5, 10**7), arr(2000, 1, 10**4), arr(2000, 1, 10**4)], [10**9, arr(1500, 1, 10**4), arr(1500, 1, 10**4)]])

# ======================= 3824 =======================
def minimumK(nums):
    def f(k): return sum((x + k - 1) // k for x in nums)
    lo, hi = 1, max(nums) + len(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if f(mid) <= mid * mid: hi = mid
        else: lo = mid + 1
    return lo
def mk_b(nums):
    k = 1
    while sum((x + k - 1) // k for x in nums) > k * k: k += 1
    return k
check(minimumK, mk_b, lambda: [arr(ri(1, 9), 1, 60)])
P(3824, "minimumK", [["nums", "number[]"]], "number",
"""All elements of `nums` are positive. For a positive integer `k`, one operation picks an element and decreases it by `k`. Let `nonPositive(k)` be the minimum number of operations needed to make every element at most 0.

Return the smallest positive integer `k` with `nonPositive(k) ≤ k²`.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁵.""", minimumK,
 [[[3, 7, 5]], [[1]], [[1, 1, 1, 1, 1]], [[100000]], [[2, 2]], [[10, 20, 30, 40]]]
 + [[arr(ri(5, 200), 1, 1000)] for _ in range(3)]
 + [[arr(3500, 1, 10**5)], [[1] * 8000]])

# ======================= 3825 =======================
def longestSubsequence(nums):
    best = 0
    for b in range(31):
        t = []
        for x in nums:
            if x >> b & 1:
                p = bisect.bisect_left(t, x)
                if p == len(t): t.append(x)
                else: t[p] = x
        best = max(best, len(t))
    return best
def ls_b(nums):
    n = len(nums); best = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        if all(s[i] < s[i + 1] for i in range(len(s) - 1)) and reduce(lambda a, c: a & c, s) != 0:
            best = max(best, len(s))
    return best
check(longestSubsequence, ls_b, lambda: [arr(ri(1, 9), 0, 15)])
P(3825, "longestSubsequence", [["nums", "number[]"]], "number",
"""Return the length of the longest strictly increasing subsequence of `nums` whose elements have a non-zero bitwise AND (all of them share at least one set bit). Return 0 if no such subsequence exists.

Constraints: 1 ≤ nums.length ≤ 4000, 0 ≤ nums[i] ≤ 10⁹.""", longestSubsequence,
 [[[5, 4, 7]], [[2, 3, 6]], [[0, 1]], [[0]], [[0, 0, 0]], [[8, 8, 8]], [[1, 2, 4, 8, 16]]]
 + [[arr(ri(5, 200), 0, 63)] for _ in range(3)]
 + [[arr(1800, 0, 10**9)], [arr(4000, 0, 1023)]])

dump(__file__)

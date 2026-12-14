from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 3091 ----------------
def minOps3091(k):
    return min((x - 1) + (k + x - 1) // x - 1 for x in range(1, k + 1))
def minOps3091_b(k):
    start = (1,); seen = {start}; q = deque([(start, 0)])
    while q:
        s, d = q.popleft()
        if sum(s) >= k: return d
        nxt = set()
        for i in range(len(s)):
            t = list(s); t[i] += 1; nxt.add(tuple(sorted(t)))
            nxt.add(tuple(sorted(s + (s[i],))))
        for t in nxt:
            if t not in seen: seen.add(t); q.append((t, d + 1))
for k in range(1, 12): assert minOps3091(k) == minOps3091_b(k)
P(3091, "minOperations", [["k", "number"]], "number",
"""You start with the array `nums = [1]`. In one operation you may either add 1 to any element, or append a copy of any element to the end of the array.

Return the minimum number of operations needed so that the sum of `nums` is at least `k`.

Constraints: 1 ≤ k ≤ 10⁵.""", minOps3091,
 [[11], [1], [5], [2], [3], [100], [99999], [100000]] + [[ri(1, 10**5)] for _ in range(3)])

# ---------------- 3106 ----------------
def getSmallestString3106(s, k):
    out = []
    for ch in s:
        c = ord(ch) - 97; d = min(c, 26 - c)
        if k >= d: out.append("a"); k -= d
        else: out.append(chr(97 + c - k)); k = 0
    return "".join(out)
def gss_b(s, k):
    def dist(a, b):
        return sum(min(abs(ord(x) - ord(y)), 26 - abs(ord(x) - ord(y))) for x, y in zip(a, b))
    return min("".join(t) for t in product(AZ, repeat=len(s)) if dist(s, "".join(t)) <= k)
check(getSmallestString3106, gss_b, lambda: [word(ri(1, 2), AZ), ri(0, 30)], 120)
P(3106, "getSmallestString", [["s", "string"], ["k", "number"]], "string",
"""For two lowercase letters, their distance is the number of steps between them on the alphabet arranged in a circle (so `'a'` and `'z'` are at distance 1). The distance between two strings of equal length is the sum of the distances of their letters at each position.

Given `s` and an integer `k`, return the lexicographically smallest string `t` of the same length whose distance from `s` is at most `k`.

Constraints: 1 ≤ s.length ≤ 100, 0 ≤ k ≤ 2000, s consists of lowercase English letters.""", getSmallestString3106,
 [["zbbz", 3], ["xaxcd", 4], ["lol", 0], ["a", 5], ["n", 13], ["m", 12], ["zzzz", 2000]]
 + [[word(ri(1, 100), AZ), ri(0, 2000)] for _ in range(5)])

# ---------------- 3107 ----------------
def medK(nums, k):
    a = sorted(nums); m = len(a) // 2; t = abs(a[m] - k)
    t += sum(x - k for x in a[:m] if x > k) + sum(k - x for x in a[m + 1:] if x < k)
    return t
def medK_b(nums, k):
    # try every final sorted array obtained by clamping: cost via direct search on small values
    n = len(nums); best = None
    for t in product(range(0, 9), repeat=n):
        if sorted(t)[n // 2] != k: continue
        c = sum(abs(x - y) for x, y in zip(nums, t))
        if best is None or c < best: best = c
    return best
check(medK, medK_b, lambda: [arr(ri(1, 4), 0, 8), ri(0, 8)], 120)
P(3107, "minOperationsToMakeMedianK", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you may add 1 to or subtract 1 from any element of `nums`. The median of an array is its middle element after sorting; when the length is even, it is the larger of the two middle elements.

Return the minimum number of operations needed to make the median of `nums` equal to `k`.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i], k ≤ 10⁹.""", medK,
 [[[2, 5, 6, 8, 5], 4], [[2, 5, 6, 8, 5], 7], [[1, 2, 3, 4, 5, 6], 4], [[7], 7], [[1, 1], 10**9]]
 + [[arr(ri(1, 50), 1, 20), ri(1, 20)] for _ in range(4)] + [[arr(3000, 1, 10**9), ri(1, 10**9)]])

# ---------------- 3111 ----------------
def minRect(points, w):
    xs = sorted(x for x, _ in points); cnt = 0; end = -1
    for x in xs:
        if x > end: cnt += 1; end = x + w
    return cnt
def minRect_b(points, w):
    xs = sorted(set(x for x, _ in points))
    @lru_cache(None)
    def f(i):
        if i == len(xs): return 0
        j = i
        while j < len(xs) and xs[j] - xs[i] <= w: j += 1
        return 1 + f(j)
    return f(0)
def ptsCase(n, hi):
    s = set()
    while len(s) < n: s.add((ri(0, hi), ri(0, hi)))
    return [list(p) for p in s]
check(minRect, minRect_b, lambda: [ptsCase(ri(1, 8), 10), ri(0, 4)])
P(3111, "minRectanglesToCoverPoints", [["points", "number[][]"], ["w", "number"]], "number",
"""You are given distinct points `[x, y]` in the plane and an integer `w`. You may place rectangles whose bottom edge lies on the line `y = 0` and whose left and right edges are at `x1` and `x2` with `x1 ≤ x2` and `x2 - x1 ≤ w`; the height is unlimited. A point is covered if it lies inside or on the border of some rectangle.

Return the minimum number of rectangles needed to cover every point.

Constraints: 1 ≤ points.length ≤ 2000, 0 ≤ x, y ≤ 10⁹, 0 ≤ w ≤ 10⁹.""", minRect,
 [[[[2, 1], [1, 0], [1, 4], [1, 8], [3, 5], [4, 6]], 1], [[[0, 0], [1, 1], [2, 2], [3, 3], [4, 4], [5, 5], [6, 6]], 2], [[[2, 3], [1, 2]], 0],
  [[[5, 5]], 0], [[[0, 0], [10**9, 10**9]], 10**9]]
 + [[ptsCase(ri(1, 40), 30), ri(0, 5)] for _ in range(3)] + [[ptsCase(1500, 10**9), ri(0, 10**7)]])

# ---------------- 3119 ----------------
def maxPotholes(road, budget):
    segs = sorted((len(t) for t in road.split(".") if t), reverse=True); got = 0
    for L in segs:
        if budget <= 1: break
        take = min(L, budget - 1); got += take; budget -= take + 1
    return got
def maxPotholes_b(road, budget):
    segs = [len(t) for t in road.split(".") if t]
    best = {0: 0}
    for L in segs:
        nb = dict(best)
        for c, v in best.items():
            for k in range(1, L + 1):
                if c + k + 1 <= budget: nb[c + k + 1] = max(nb.get(c + k + 1, 0), v + k)
        best = nb
    return max(best.values())
check(maxPotholes, maxPotholes_b, lambda: [word(ri(1, 14), "x.x"), ri(1, 15)])
P(3119, "maxPotholes", [["road", "string"], ["budget", "number"]], "number",
"""A road is a string of `'x'` (pothole) and `'.'` (good road). In one repair you may fix any `n ≥ 1` consecutive potholes (a run of `'x'` with no `'.'` inside), and that repair costs `n + 1`. The total cost of all repairs may not exceed `budget`.

Return the maximum number of potholes you can fix.

Constraints: 1 ≤ road.length ≤ 10⁵, 1 ≤ budget ≤ 10⁵ + 1, road consists of 'x' and '.'.""", maxPotholes,
 [["..", 5], ["..xxxxx", 4], ["x.x.xxx...x", 14], ["x", 1], ["x", 2], ["xxxx", 100]]
 + [[word(ri(1, 60), "x.x"), ri(1, 40)] for _ in range(3)] + [[word(30000, "xx.."), ri(1, 10**5 + 1)]])

# ---------------- 3125 ----------------
def maxNumber3125(n): return (1 << (n.bit_length() - 1)) - 1
def maxNumber3125_b(n):
    for x in range(n, -1, -1):
        a = n
        for y in range(x, n): a &= y
        if a == 0: return x
for n in range(1, 300): assert maxNumber3125(n) == maxNumber3125_b(n)
P(3125, "maxNumber", [["n", "number"]], "number",
"""Given a positive integer `n`, return the largest integer `x ≤ n` such that the bitwise AND of all integers in `[x, n]` (that is, `x & (x + 1) & ... & n`) equals 0.

Constraints: 1 ≤ n ≤ 10¹⁵.""", maxNumber3125,
 [[7], [9], [17], [1], [2], [8], [10**15], [2**49], [2**49 - 1]] + [[ri(1, 10**15)] for _ in range(3)])

# ---------------- 3139 ----------------
def eqCost(nums, cost1, cost2):
    n = len(nums); mx = max(nums); mn = min(nums); s = sum(nums)
    if n <= 2 or 2 * cost1 <= cost2: return (n * mx - s) * cost1 % MOD
    best = None
    for T in range(mx, 2 * mx + 1):
        S = n * T - s; M = T - mn
        if 2 * M <= S: c = (S // 2) * cost2 + (S % 2) * cost1
        else: p = S - M; c = p * cost2 + (S - 2 * p) * cost1
        if best is None or c < best: best = c
    return best % MOD
def eqCost_b(nums, cost1, cost2):
    mx = max(nums); best = None
    @lru_cache(None)
    def f(d):
        if not any(d): return 0
        r = None; n = len(d)
        for i in range(n):
            if d[i]:
                t = list(d); t[i] -= 1; v = cost1 + f(tuple(sorted(t)))
                r = v if r is None else min(r, v)
                for j in range(i + 1, n):
                    if d[j]:
                        t = list(d); t[i] -= 1; t[j] -= 1; v = cost2 + f(tuple(sorted(t)))
                        r = min(r, v)
        return r
    for T in range(mx, 2 * mx + 3):
        c = f(tuple(sorted(T - x for x in nums)))
        best = c if best is None else min(best, c)
    return best % MOD
check(eqCost, eqCost_b, lambda: [arr(ri(1, 4), 1, 4), ri(1, 6), ri(1, 6)], 150)
P(3139, "minCostToEqualizeArray", [["nums", "number[]"], ["cost1", "number"], ["cost2", "number"]], "number",
"""You may perform either operation any number of times:

- pick one index `i` and increase `nums[i]` by 1, at cost `cost1`;
- pick two different indices `i` and `j` and increase both `nums[i]` and `nums[j]` by 1, at cost `cost2`.

Return the minimum total cost to make all elements equal, modulo 10⁹ + 7 (minimize the true cost, then take the remainder).

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ cost1, cost2 ≤ 10⁶.""", eqCost,
 [[[4, 1], 5, 2], [[2, 3, 3, 3, 5], 2, 1], [[3, 5, 3], 1, 3], [[7], 3, 4], [[1, 1, 10**5], 10**6, 1],
  [[1, 2, 3], 10**6, 10**6]]
 + [[arr(ri(3, 30), 1, 50), ri(1, 20), ri(1, 20)] for _ in range(3)]
 + [[arr(2000, 1, 10**5), ri(1, 10**6), ri(1, 10**6)], [arr(2000, 1, 10**5), 10**6, ri(1, 1000)]])

# ---------------- 3189 ----------------
def peaceful(rooks):
    n = len(rooks)
    return sum(abs(r - i) for i, r in enumerate(sorted(r for r, _ in rooks))) + \
           sum(abs(c - i) for i, c in enumerate(sorted(c for _, c in rooks)))
def peaceful_b(rooks):
    n = len(rooks); st = frozenset(map(tuple, rooks)); seen = {st}; q = deque([(st, 0)])
    while q:
        s, d = q.popleft()
        if len({r for r, _ in s}) == n and len({c for _, c in s}) == n: return d
        for (r, c) in s:
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = r + dr, c + dc
                if 0 <= a < n and 0 <= b < n and (a, b) not in s:
                    t = (s - {(r, c)}) | {(a, b)}
                    if t not in seen: seen.add(t); q.append((t, d + 1))
def rookCase(n):
    return [[p // n, p % n] for p in R.sample(range(n * n), n)]
check(peaceful, peaceful_b, lambda: [rookCase(ri(1, 4))], 120)
P(3189, "minMoves", [["rooks", "number[][]"]], "number",
"""An `n x n` board holds `n` rooks; `rooks[i] = [row, col]` and no two rooks share a cell. In one move you may shift one rook to an adjacent cell (up, down, left or right) that is empty. The board is peaceful when every row and every column contains exactly one rook.

Return the minimum number of moves needed to make the board peaceful.

Constraints: 1 ≤ n == rooks.length ≤ 3000, 0 ≤ row, col < n, all positions distinct.""", peaceful,
 [[[[0, 0], [1, 0], [1, 1]]], [[[0, 0], [0, 1], [0, 2], [0, 3]]], [[[0, 0]]], [[[0, 1], [1, 0]]]]
 + [[rookCase(ri(2, 30))] for _ in range(4)] + [[rookCase(3000)]])

# ---------------- 3207 ----------------
def maxPoints3207(enemyEnergies, currentEnergy):
    m = min(enemyEnergies)
    if currentEnergy < m: return 0
    return (currentEnergy + sum(enemyEnergies) - m) // m
def maxPoints3207_b(e, cur):
    n = len(e)
    @lru_cache(None)
    def f(c, mask, has):
        best = 0
        for i in range(n):
            if mask >> i & 1: continue
            if e[i] <= c: best = max(best, 1 + f(c - e[i], mask, True))
            if has: best = max(best, f(c + e[i], mask | 1 << i, True))
        return best
    return f(cur, 0, False)
check(maxPoints3207, maxPoints3207_b, lambda: [arr(ri(1, 4), 1, 6), ri(0, 8)])
P(3207, "maximumPoints", [["enemyEnergies", "number[]"], ["currentEnergy", "number"]], "number",
"""You start with 0 points and `currentEnergy` energy. All enemies start unmarked. You may repeat either action any number of times:

- choose an unmarked enemy `i` with `enemyEnergies[i] ≤` your energy: gain 1 point and lose `enemyEnergies[i]` energy (the enemy stays unmarked);
- if you have at least 1 point, choose an unmarked enemy `i`: gain `enemyEnergies[i]` energy and mark that enemy.

Return the maximum number of points you can end with.

Constraints: 1 ≤ enemyEnergies.length ≤ 3000, 1 ≤ enemyEnergies[i] ≤ 10⁹, 0 ≤ currentEnergy ≤ 10⁹.""", maxPoints3207,
 [[[3, 2, 2], 2], [[2], 10], [[5, 6], 4], [[1], 0], [[1, 1, 1], 1]]
 + [[arr(ri(1, 50), 1, 100), ri(0, 200)] for _ in range(3)] + [[arr(3000, 1, 10**9), ri(0, 10**9)]])

# ---------------- 3216 ----------------
def swapSmall(s):
    for i in range(len(s) - 1):
        if s[i] > s[i + 1] and (int(s[i]) - int(s[i + 1])) % 2 == 0:
            return s[:i] + s[i + 1] + s[i] + s[i + 2:]
    return s
def swapSmall_b(s):
    c = [s]
    for i in range(len(s) - 1):
        if (int(s[i]) - int(s[i + 1])) % 2 == 0: c.append(s[:i] + s[i + 1] + s[i] + s[i + 2:])
    return min(c)
check(swapSmall, swapSmall_b, lambda: [word(ri(2, 8), "0123456789")])
P(3216, "getSmallestString", [["s", "string"]], "string",
"""`s` is a string of digits. You may swap two adjacent digits if they have the same parity (both odd or both even), at most once.

Return the lexicographically smallest string you can obtain.

Constraints: 2 ≤ s.length ≤ 100, s consists of digits.""", swapSmall,
 [["45320"], ["001"], ["8642"], ["31"], ["13"], ["2468"]] + [[word(ri(2, 100), "0123456789")] for _ in range(4)])

# ---------------- 3219 ----------------
def cake(m, n, horizontalCut, verticalCut):
    cuts = sorted([(c, 0) for c in horizontalCut] + [(c, 1) for c in verticalCut], reverse=True)
    hp = vp = 1; tot = 0
    for c, t in cuts:
        if t == 0: tot += c * vp; hp += 1
        else: tot += c * hp; vp += 1
    return tot
def cake_b(m, n, h, v):
    @lru_cache(None)
    def f(r1, r2, c1, c2):
        if r2 - r1 == 1 and c2 - c1 == 1: return 0
        best = None
        for i in range(r1 + 1, r2):
            x = h[i - 1] + f(r1, i, c1, c2) + f(i, r2, c1, c2); best = x if best is None else min(best, x)
        for j in range(c1 + 1, c2):
            x = v[j - 1] + f(r1, r2, c1, j) + f(r1, r2, j, c2); best = x if best is None else min(best, x)
        return best
    return f(0, m, 0, n)
check(cake, cake_b, lambda: (lambda m, n: [m, n, arr(m - 1, 1, 9), arr(n - 1, 1, 9)])(ri(1, 4), ri(1, 4)))
P(3219, "minimumCost", [["m", "number"], ["n", "number"], ["horizontalCut", "number[]"], ["verticalCut", "number[]"]], "number",
"""An `m x n` cake must be cut into `m * n` pieces of size `1 x 1`. `horizontalCut[i]` is the cost of cutting along the horizontal line between rows `i` and `i + 1`, and `verticalCut[j]` the cost of cutting along the vertical line between columns `j` and `j + 1`. Each cut splits one piece that is not yet `1 x 1` completely along one of those lines, and costs that line's cost (the same every time that line is cut through some piece).

Return the minimum total cost.

Constraints: 1 ≤ m, n ≤ 2000, horizontalCut.length == m - 1, verticalCut.length == n - 1, 1 ≤ cost ≤ 10³.""", cake,
 [[3, 2, [1, 3], [5]], [2, 2, [7], [4]], [1, 1, [], []], [1, 4, [], [3, 1, 2]], [5, 1, [2, 2, 2, 2], []]]
 + [(lambda m, n: [m, n, arr(m - 1, 1, 1000), arr(n - 1, 1, 1000)])(ri(1, 40), ri(1, 40)) for _ in range(3)]
 + [[2000, 2000, arr(1999, 1, 1000), arr(1999, 1, 1000)]])

# ---------------- 3228 ----------------
def moveOnes(s):
    ones = tot = 0
    for i, ch in enumerate(s):
        if ch == "1": ones += 1
        elif i > 0 and s[i - 1] == "1": tot += ones
    return tot
def moveOnes_b(s):
    @lru_cache(None)
    def f(t):
        best = 0
        for i in range(len(t) - 1):
            if t[i] == "1" and t[i + 1] == "0":
                j = i + 1
                while j + 1 < len(t) and t[j + 1] == "0": j += 1
                u = t[:i] + "0" + t[i + 1:j] + "1" + t[j + 1:]
                best = max(best, 1 + f(u))
        return best
    return f(s)
check(moveOnes, moveOnes_b, lambda: [word(ri(1, 10), "01")])
P(3228, "maxOperations", [["s", "string"]], "number",
"""`s` is a binary string. In one operation, pick an index `i` with `s[i] == '1'` and `s[i + 1] == '0'`, and slide that `'1'` to the right until it reaches the end of the string or the cell just before another `'1'`.

Return the maximum number of operations you can perform.

Constraints: 1 ≤ s.length ≤ 10⁵, s consists of '0' and '1'.""", moveOnes,
 [["1001101"], ["00111"], ["10"], ["0"], ["1"], ["1111"], ["0000"]] + [[word(ri(1, 200), "01")] for _ in range(3)] + [[word(30000, "01")]])

# ---------------- 3273 ----------------
from functools import cmp_to_key
def minDamage(power, damage, health):
    t = [(h + power - 1) // power for h in health]
    idx = sorted(range(len(t)), key=cmp_to_key(lambda i, j: damage[j] * t[i] - damage[i] * t[j]))
    tm = tot = 0
    for i in idx: tm += t[i]; tot += tm * damage[i]
    return tot
def minDamage_b(power, damage, health):
    t = [(h + power - 1) // power for h in health]; best = None
    for p in permutations(range(len(t))):
        tm = tot = 0
        for i in p: tm += t[i]; tot += tm * damage[i]
        best = tot if best is None else min(best, tot)
    return best
check(minDamage, minDamage_b, lambda: (lambda n: [ri(1, 5), arr(n, 1, 8), arr(n, 1, 12)])(ri(1, 5)))
P(3273, "minDamage", [["power", "number"], ["damage", "number[]"], ["health", "number[]"]], "number",
"""Bob fights `n` enemies. Enemy `i` deals `damage[i]` damage per second to Bob while it is alive and has `health[i]` health. Every second, first every enemy still alive (health above 0) deals its damage to Bob, then Bob picks one alive enemy and deals `power` damage to it.

Return the minimum total damage Bob receives before all enemies are dead.

Constraints: 1 ≤ power ≤ 10⁴, 1 ≤ n ≤ 2000, damage.length == health.length == n, 1 ≤ damage[i], health[i] ≤ 10⁴.""", minDamage,
 [[4, [1, 2, 3, 4], [4, 5, 6, 8]], [1, [1, 1, 1, 1], [1, 2, 3, 4]], [8, [40], [59]], [10**4, [5, 5], [10**4, 10**4]]]
 + [(lambda n: [ri(1, 20), arr(n, 1, 100), arr(n, 1, 100)])(ri(1, 40)) for _ in range(4)]
 + [[ri(1, 50), arr(2000, 1, 10**4), arr(2000, 1, 10**4)], [1, arr(1000, 1, 10**4), arr(1000, 1, 10**4)]])

# ---------------- 3282 ----------------
def maxScore3282(nums):
    tot = mx = 0
    for x in nums[:-1]: mx = max(mx, x); tot += mx
    return tot
def maxScore3282_b(nums):
    n = len(nums); f = [None] * n; f[0] = 0
    for j in range(1, n): f[j] = max(f[i] + (j - i) * nums[i] for i in range(j))
    return f[-1]
check(maxScore3282, maxScore3282_b, lambda: [arr(ri(1, 9), 1, 10)])
P(3282, "findMaximumScore", [["nums", "number[]"]], "number",
"""You start at index 0 and must reach index `n - 1`. From index `i` you may jump to any index `j > i`, scoring `(j - i) * nums[i]`.

Return the maximum total score on arrival at the last index.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵.""", maxScore3282,
 [[[1, 3, 1, 5]], [[4, 3, 1, 3, 2]], [[7]], [[5, 1]], [[1, 1, 1, 1, 1]]] + [[arr(ri(1, 200), 1, 100)] for _ in range(3)] + [[arr(5000, 1, 10**5)]])

# ---------------- 3301 ----------------
def towers(maximumHeight):
    cur = float("inf"); tot = 0
    for h in sorted(maximumHeight, reverse=True):
        cur = min(cur - 1, h)
        if cur <= 0: return -1
        tot += cur
    return tot
def towers_b(mh):
    best = -1
    for t in product(*[range(1, h + 1) for h in mh]):
        if len(set(t)) == len(t): best = max(best, sum(t))
    return best
check(towers, towers_b, lambda: [arr(ri(1, 5), 1, 6)])
P(3301, "maximumTotalSum", [["maximumHeight", "number[]"]], "number",
"""Assign a height to each of `n` towers so that tower `i` gets a positive integer height of at most `maximumHeight[i]` and no two towers have the same height.

Return the maximum possible sum of heights, or -1 if no valid assignment exists.

Constraints: 1 ≤ maximumHeight.length ≤ 10⁵, 1 ≤ maximumHeight[i] ≤ 10⁹.""", towers,
 [[[2, 3, 4, 3]], [[15, 10]], [[2, 2, 1]], [[1]], [[10**9] * 5]]
 + [[arr(ri(1, 60), 1, 100)] for _ in range(3)] + [[arr(3000, 1, 10**9)], [arr(1500, 1, 1499)]])

# ---------------- 3326 ----------------
SPF = list(range(10**6 + 1))
for p in range(2, 1001):
    if SPF[p] == p:
        for q in range(p * p, 10**6 + 1, p):
            if SPF[q] == q: SPF[q] = p
def divOps(nums):
    ops = 0; nxt = float("inf")
    for x in reversed(nums):
        if x > nxt:
            x = SPF[x]; ops += 1
            if x > nxt: return -1
        nxt = x
    return ops
def divOps_b(nums):
    best = -1
    for m in range(1 << len(nums)):
        a = [SPF[x] if m >> i & 1 else x for i, x in enumerate(nums)]
        if all(a[i] <= a[i + 1] for i in range(len(a) - 1)):
            c = bin(m).count("1")
            if best == -1 or c < best: best = c
    return best
check(divOps, divOps_b, lambda: [arr(ri(1, 6), 1, 40)])
P(3326, "minOperations", [["nums", "number[]"]], "number",
"""A proper divisor of `x` is a positive divisor smaller than `x`. In one operation you may pick any element of `nums` and divide it by its greatest proper divisor (an element equal to 1 has no proper divisor; leave it). Each element may be chosen any number of times.

Return the minimum number of operations to make `nums` non-decreasing, or -1 if that is impossible.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁶.""", divOps,
 [[[25, 7]], [[7, 7, 6]], [[1, 1, 1, 1]], [[1]], [[2, 1]], [[1000000, 2]], [[49, 9, 7]]]
 + [[arr(ri(1, 100), 1, 60)] for _ in range(3)] + [[sorted(arr(2500, 1, 10**6))], [arr(2500, 1, 10**6)]])

# ---------------- 3397 ----------------
def maxDistinct(nums, k):
    last = -float("inf"); c = 0
    for x in sorted(nums):
        v = max(last + 1, x - k)
        if v <= x + k: c += 1; last = v
    return c
def maxDistinct_b(nums, k):
    return max(len(set(x + d for x, d in zip(nums, t))) for t in product(range(-k, k + 1), repeat=len(nums)))
check(maxDistinct, maxDistinct_b, lambda: [arr(ri(1, 5), 1, 6), ri(0, 2)])
P(3397, "maxDistinctElements", [["nums", "number[]"], ["k", "number"]], "number",
"""You may change each element of `nums` at most once by adding an integer in the range `[-k, k]` to it.

Return the maximum possible number of distinct values in the array afterwards.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", maxDistinct,
 [[[1, 2, 2, 3, 3, 4], 2], [[4, 4, 4, 4], 1], [[5], 0], [[3, 3, 3], 0], [[1, 1, 1, 1], 10**9]]
 + [[arr(ri(1, 80), 1, 30), ri(0, 3)] for _ in range(3)] + [[arr(3500, 1, 3000), ri(0, 2)], [arr(2000, 1, 10**9), ri(0, 10**6)]])

# ---------------- 3402 ----------------
def colInc(grid):
    tot = 0
    for j in range(len(grid[0])):
        prev = -1
        for i in range(len(grid)):
            v = max(grid[i][j], prev + 1); tot += v - grid[i][j]; prev = v
    return tot
def colInc_b(grid):
    g = [r[:] for r in grid]; c = 0
    changed = True
    while changed:
        changed = False
        for i in range(1, len(g)):
            for j in range(len(g[0])):
                while g[i][j] <= g[i - 1][j]: g[i][j] += 1; c += 1; changed = True
    return c
check(colInc, colInc_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 6)])
P(3402, "minimumOperations", [["grid", "number[][]"]], "number",
"""In one operation you may increase any cell of `grid` by 1.

Return the minimum number of operations so that every column is strictly increasing from top to bottom.

Constraints: 1 ≤ rows, cols ≤ 50, 0 ≤ grid[i][j] < 2500.""", colInc,
 [[[[3, 2], [1, 3], [3, 4], [0, 1]]], [[[3, 2, 1], [2, 1, 0], [1, 2, 3]]], [[[5]]], [[[1, 1, 1]]], [[[0], [0], [0], [0]]]]
 + [[grid(ri(1, 10), ri(1, 10), 0, 20)] for _ in range(3)] + [[grid(50, 50, 0, 2499)]])

# ---------------- 3424 ----------------
def ident(arr_, brr, k):
    a = sum(abs(x - y) for x, y in zip(arr_, brr))
    b = k + sum(abs(x - y) for x, y in zip(sorted(arr_), sorted(brr)))
    return min(a, b)
def ident_b(arr_, brr, k):
    best = sum(abs(x - y) for x, y in zip(arr_, brr))
    for p in permutations(arr_):
        best = min(best, k + sum(abs(x - y) for x, y in zip(p, brr)))
    return best
check(ident, ident_b, lambda: (lambda n: [arr(n, -6, 6), arr(n, -6, 6), ri(0, 10)])(ri(1, 6)))
P(3424, "minCost", [["arr", "number[]"], ["brr", "number[]"], ["k", "number"]], "number",
"""You want to turn `arr` into `brr` (same length). Two kinds of operations are allowed, any number of times:

- split `arr` into any number of contiguous pieces and put the pieces back in any order, at cost `k`;
- pick an element of `arr` and add or subtract any positive integer `x` to it, at cost `x`.

Return the minimum total cost to make `arr` equal to `brr`.

Constraints: 1 ≤ arr.length == brr.length ≤ 10⁵, -10⁵ ≤ arr[i], brr[i] ≤ 10⁵, 0 ≤ k ≤ 2·10¹⁰.""", ident,
 [[[-7, 9, 5], [7, -2, -5], 2], [[2, 1], [2, 1], 0], [[1, 2], [2, 1], 1], [[1, 2], [2, 1], 3], [[5], [-5], 0]]
 + [(lambda n: [arr(n, -50, 50), arr(n, -50, 50), ri(0, 500)])(ri(1, 60)) for _ in range(3)]
 + [[arr(2000, -10**5, 10**5), arr(2000, -10**5, 10**5), ri(0, 2 * 10**10)], [arr(1000, -10**5, 10**5), arr(1000, -10**5, 10**5), 0]])

# ---------------- 3440 ----------------
def freeTime(eventTime, startTime, endTime):
    n = len(startTime)
    g = [startTime[0]] + [startTime[i] - endTime[i - 1] for i in range(1, n)] + [eventTime - endTime[-1]]
    pre = [0] * (n + 2); suf = [0] * (n + 2)
    for i in range(n + 1): pre[i + 1] = max(pre[i], g[i])
    for i in range(n, -1, -1): suf[i] = max(suf[i + 1], g[i])
    best = max(g)
    for i in range(n):
        d = endTime[i] - startTime[i]; s = g[i] + g[i + 1]
        if pre[i] >= d or suf[i + 2] >= d: s += d
        best = max(best, s)
    return best
def freeTime_b(T, st, en):
    n = len(st)
    def gap(iv):
        iv = sorted(iv); b = 0; last = 0
        for a, e in iv: b = max(b, a - last); last = e
        return max(b, T - last)
    iv = list(zip(st, en)); best = gap(iv)
    for i in range(n):
        d = en[i] - st[i]; others = iv[:i] + iv[i + 1:]
        for s in range(0, T - d + 1):
            if all(s + d <= a or s >= e for a, e in others): best = max(best, gap(others + [(s, s + d)]))
    return best
def meetCase(n, T):
    pts = sorted(R.sample(range(T + 1), 2 * n))
    st, en = pts[0::2], pts[1::2]
    return [T, st, en]
check(freeTime, freeTime_b, lambda: meetCase(ri(2, 4), ri(8, 14)))
P(3440, "maxFreeTime", [["eventTime", "number"], ["startTime", "number[]"], ["endTime", "number[]"]], "number",
"""An event runs from time 0 to `eventTime`. It contains `n` meetings; meeting `i` occupies `[startTime[i], endTime[i]]`. The meetings do not overlap and are listed in time order.

You may move at most one meeting to a new start time, keeping its length, keeping it within `[0, eventTime]` and not overlapping any other meeting; its position relative to the other meetings may change.

Return the maximum length of a continuous period with no meeting.

Constraints: 1 ≤ eventTime ≤ 10⁹, 2 ≤ n ≤ 10⁵, 0 ≤ startTime[i] < endTime[i] ≤ eventTime, endTime[i] ≤ startTime[i + 1].""", freeTime,
 [[5, [1, 3], [2, 5]], [10, [0, 7, 9], [1, 8, 10]], [5, [0, 1, 2, 3, 4], [1, 2, 3, 4, 5]], [10, [0, 3], [3, 10]], [20, [2, 9], [4, 11]]]
 + [meetCase(ri(2, 30), ri(60, 200)) for _ in range(3)] + [meetCase(1500, 10**9)])

# ---------------- 3457 ----------------
def pizzas(pizzas):
    a = sorted(pizzas, reverse=True); days = len(a) // 4; odd = (days + 1) // 2
    tot = sum(a[:odd]); i = odd + 1
    for _ in range(days - odd): tot += a[i]; i += 2
    return tot
def pizzas_b(p):
    n = len(p)
    @lru_cache(None)
    def f(mask, day):
        if mask == (1 << n) - 1: return 0
        free = [i for i in range(n) if not mask >> i & 1]; best = 0
        for c in combinations(free, 4):
            v = sorted(p[i] for i in c); g = v[3] if day % 2 == 1 else v[2]
            m2 = mask
            for i in c: m2 |= 1 << i
            best = max(best, g + f(m2, day + 1))
        return best
    return f(0, 1)
check(pizzas, pizzas_b, lambda: [arr(R.choice([4, 8, 12]), 1, 9)], 60)
P(3457, "maxWeight", [["pizzas", "number[]"]], "number",
"""You have `n` pizzas (`n` is a multiple of 4) with the given weights, and you eat exactly 4 of them each day until none are left. If the 4 pizzas eaten on a day have weights `W ≤ X ≤ Y ≤ Z`, you gain `Z` on odd-numbered days and `Y` on even-numbered days (days are numbered from 1).

Return the maximum total weight you can gain.

Constraints: 4 ≤ n ≤ 2·10⁵, n % 4 == 0, 1 ≤ pizzas[i] ≤ 10⁵.""", pizzas,
 [[[1, 2, 3, 4, 5, 6, 7, 8]], [[2, 1, 1, 1, 1, 1, 1, 1]], [[5, 5, 5, 5]], [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]]]
 + [[arr(4 * ri(1, 20), 1, 50)] for _ in range(4)] + [[arr(5000, 1, 10**5)]])

# ---------------- 3474 ----------------
def genStr(str1, str2):
    n, m = len(str1), len(str2); L = n + m - 1
    w = [None] * L; fixed = [False] * L
    for i, c in enumerate(str1):
        if c == "T":
            for j in range(m):
                if w[i + j] is not None and w[i + j] != str2[j]: return ""
                w[i + j] = str2[j]; fixed[i + j] = True
    for i in range(L):
        if w[i] is None: w[i] = "a"
    for i, c in enumerate(str1):
        if c == "F" and "".join(w[i:i + m]) == str2:
            for j in range(i + m - 1, i - 1, -1):
                if not fixed[j]: w[j] = "b"; fixed[j] = True; break
            else: return ""
    return "".join(w)
def genStr_b(str1, str2):
    n, m = len(str1), len(str2)
    for t in product("abc", repeat=n + m - 1):
        s = "".join(t)
        if all((s[i:i + m] == str2) == (c == "T") for i, c in enumerate(str1)): return s
    return ""
check(genStr, genStr_b, lambda: [word(ri(1, 5), "TF"), word(ri(1, 3), "ab")], 300)
P(3474, "generateString", [["str1", "string"], ["str2", "string"]], "string",
"""`str1` (length `n`) consists of `'T'` and `'F'`; `str2` (length `m`) consists of lowercase letters. A string `word` of length `n + m - 1` is generated by them if, for every index `i` in `[0, n - 1]`:

- if `str1[i] == 'T'`, the substring of `word` of length `m` starting at `i` equals `str2`;
- if `str1[i] == 'F'`, that substring does not equal `str2`.

Return the lexicographically smallest generated string, or `""` if none exists.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ m ≤ 300, str2 consists of lowercase English letters.""", genStr,
 [["TFTF", "ab"], ["TFTF", "abc"], ["F", "d"], ["T", "z"], ["F", "a"], ["FFF", "aa"], ["TT", "ab"]]
 + [[word(ri(1, 30), "TFFF"), word(ri(1, 4), "ab")] for _ in range(3)]
 + [["".join(R.choice("TFFFFF") for _ in range(2000)), "a" * 3], ["F" * 1500 + "T", word(300, "a")]])

# ---------------- 3487 ----------------
def maxSum3487(nums):
    m = max(nums)
    if m <= 0: return m
    return sum(x for x in set(nums) if x > 0)
def maxSum3487_b(nums):
    n = len(nums); best = None
    for mask in range(1, 1 << n):
        a = [nums[i] for i in range(n) if mask >> i & 1]
        for i in range(len(a)):
            for j in range(i + 1, len(a) + 1):
                if len(set(a[i:j])) == j - i:
                    s = sum(a[i:j]); best = s if best is None else max(best, s)
    return best
check(maxSum3487, maxSum3487_b, lambda: [arr(ri(1, 7), -4, 4)])
P(3487, "maxSum", [["nums", "number[]"]], "number",
"""You may delete any number of elements from `nums`, but not all of them. Then choose a non-empty subarray of what remains in which all elements are distinct.

Return the maximum possible sum of that subarray.

Constraints: 1 ≤ nums.length ≤ 100, -100 ≤ nums[i] ≤ 100.""", maxSum3487,
 [[[1, 2, 3, 4, 5]], [[1, 1, 0, 1, 1]], [[1, 2, -1, -2, 1, 0, -1]], [[-5]], [[-3, -1, -2]], [[0, -1]]]
 + [[arr(ri(1, 100), -100, 100)] for _ in range(4)])

# ---------------- 3496 ----------------
def pairDel(nums):
    s = sum(nums); n = len(nums)
    if n <= 2: return 0
    if n % 2: return s - min(nums)
    return s - min(nums[i] + nums[i + 1] for i in range(n - 1))
def pairDel_b(nums):
    @lru_cache(None)
    def f(t):
        if len(t) <= 2: return 0
        return max(t[0] + t[1] + f(t[2:]), t[-1] + t[-2] + f(t[:-2]), t[0] + t[-1] + f(t[1:-1]))
    return f(tuple(nums))
check(pairDel, pairDel_b, lambda: [arr(ri(1, 9), -6, 6)])
P(3496, "maxScore", [["nums", "number[]"]], "number",
"""While `nums` has more than two elements, you must perform one of these operations, adding the sum of the two removed elements to your score:

- remove the first two elements;
- remove the last two elements;
- remove the first and the last element.

Return the maximum score you can end with (starting from 0).

Constraints: 1 ≤ nums.length ≤ 10⁵, -10⁴ ≤ nums[i] ≤ 10⁴.""", pairDel,
 [[[2, 4, 1]], [[5, -1, 4, 2]], [[3, 7]], [[9]], [[-1, -2, -3, -4, -5]]]
 + [[arr(ri(1, 60), -100, 100)] for _ in range(3)] + [[arr(3000, -10**4, 10**4)], [arr(3001, -10**4, 10**4)]])

# ---------------- 3511 ----------------
def posArr(nums):
    n = len(nums); pre = [0]
    for x in nums: pre.append(pre[-1] + x)
    ops = 0; start = 0; mx = None   # mx = max pre[l] over start <= l <= i-2
    for i in range(n):
        if i - 2 >= start:
            v = pre[i - 2]; mx = v if mx is None else max(mx, v)
        if mx is not None and pre[i + 1] <= mx:
            ops += 1; start = i + 1; mx = None
    return ops
def posArr_b(nums):
    n = len(nums); best = n
    for mask in range(1 << n):
        c = bin(mask).count("1")
        if c >= best: continue
        ok = True
        for l in range(n):
            s = 0; hit = False
            for r in range(l, n):
                s += nums[r]; hit = hit or (mask >> r & 1)
                if r - l >= 2 and not hit and s <= 0: ok = False; break
            if not ok: break
        if ok: best = c
    return best
check(posArr, posArr_b, lambda: [arr(ri(1, 9), -5, 4)])
P(3511, "makeArrayPositive", [["nums", "number[]"]], "number",
"""An array is positive if every subarray with more than two elements has a positive sum. In one operation you may replace any element of `nums` with any integer.

Return the minimum number of operations needed to make `nums` positive.

Constraints: 1 ≤ nums.length ≤ 10⁵, -10⁹ ≤ nums[i] ≤ 10⁹.""", posArr,
 [[[-10, 15, -12]], [[-1, -2, 3, -1, 2, 6]], [[1, 2, 3]], [[-5]], [[-5, -5]], [[0, 0, 0, 0, 0, 0]]]
 + [[arr(ri(1, 60), -10, 8)] for _ in range(3)] + [[arr(2500, -10**9, 9 * 10**8)], [arr(4000, -3, 3)]])

# ---------------- 3545 ----------------
def minDel(s, k):
    c = sorted(Counter(s).values())
    return sum(c[:max(0, len(c) - k)])
def minDel_b(s, k):
    best = len(s)
    for r in range(1, len(set(s)) + 1):
        for keep in combinations(sorted(set(s)), r):
            if r <= k: best = min(best, sum(1 for ch in s if ch not in keep))
    return best
check(minDel, minDel_b, lambda: [word(ri(1, 10), "abcde"), ri(1, 5)])
P(3545, "minDeletion", [["s", "string"], ["k", "number"]], "number",
"""Return the minimum number of characters to delete from `s` so that what remains contains at most `k` distinct characters.

Constraints: 1 ≤ s.length ≤ 16, 1 ≤ k ≤ 16, s consists of lowercase English letters.""", minDel,
 [["abc", 2], ["aabb", 2], ["yyyzz", 1], ["a", 1], ["abcdefghijklmnop", 3], ["zzzz", 16]]
 + [[word(ri(1, 16), "abcdef"), ri(1, 6)] for _ in range(4)])

# ---------------- 3576 ----------------
def canMakeEqual(nums, k):
    for t in (1, -1):
        a = nums[:]; ops = 0
        for i in range(len(a) - 1):
            if a[i] != t: a[i] = -a[i]; a[i + 1] = -a[i + 1]; ops += 1
        if a[-1] == t and ops <= k: return True
    return False
def canMakeEqual_b(nums, k):
    n = len(nums)
    for m in range(1 << max(0, n - 1)):
        if bin(m).count("1") > k: continue
        a = nums[:]
        for i in range(n - 1):
            if m >> i & 1: a[i] = -a[i]; a[i + 1] = -a[i + 1]
        if len(set(a)) == 1: return True
    return False
check(canMakeEqual, canMakeEqual_b, lambda: (lambda n: [[R.choice([1, -1]) for _ in range(n)], ri(1, n)])(ri(1, 9)))
P(3576, "canMakeEqual", [["nums", "number[]"], ["k", "number"]], "boolean",
"""`nums` contains only 1 and -1. In one operation you may pick an index `i` with `0 ≤ i < n - 1` and multiply both `nums[i]` and `nums[i + 1]` by -1. The same index may be picked more than once.

Return whether you can make all elements equal using at most `k` operations.

Constraints: 1 ≤ n ≤ 10⁵, nums[i] is 1 or -1, 1 ≤ k ≤ n.""", canMakeEqual,
 [[[1, -1, 1, -1, 1], 3], [[-1, -1, -1, 1, 1, 1], 5], [[1], 1], [[-1, 1], 2], [[1, -1, -1, 1], 1], [[1, 1, -1, -1], 1]]
 + [(lambda n: [[R.choice([1, -1]) for _ in range(n)], ri(1, n)])(ri(1, 60)) for _ in range(3)]
 + [[[R.choice([1, -1]) for _ in range(6000)], ri(1, 3000)], [[1] * 2999 + [-1] * 3000, 3000]])

# ---------------- 3587 ----------------
def parSwaps(nums):
    n = len(nums); ev = [i for i, x in enumerate(nums) if x % 2 == 0]; best = -1
    for first in (0, 1):   # parity at index 0 (0 = even)
        need = (n + 1) // 2 if first == 0 else n // 2
        if len(ev) != need: continue
        tgt = range(0 if first == 0 else 1, n, 2)
        c = sum(abs(a - b) for a, b in zip(ev, tgt))
        if best == -1 or c < best: best = c
    return best
def parSwaps_b(nums):
    s = tuple(x % 2 for x in nums); n = len(s); seen = {s}; q = deque([(s, 0)])
    while q:
        t, d = q.popleft()
        if all(t[i] != t[i + 1] for i in range(n - 1)): return d
        for i in range(n - 1):
            u = list(t); u[i], u[i + 1] = u[i + 1], u[i]; u = tuple(u)
            if u not in seen: seen.add(u); q.append((u, d + 1))
    return -1
def distinctArr(n, hi): return R.sample(range(1, hi + 1), n)
check(parSwaps, parSwaps_b, lambda: [distinctArr(ri(1, 8), 20)])
P(3587, "minSwaps", [["nums", "number[]"]], "number",
"""`nums` holds distinct integers. In one operation you may swap two adjacent elements. Return the minimum number of operations to make the array alternate in parity (every two adjacent elements have different parity), or -1 if that is impossible.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁹, all values distinct.""", parSwaps,
 [[[2, 4, 6, 5, 7]], [[2, 4, 5, 7]], [[1, 2, 3]], [[4, 5, 6, 8]], [[7]]]
 + [[distinctArr(ri(1, 60), 1000)] for _ in range(3)]
 + [[R.sample(range(1, 20001, 2), 2000) + R.sample(range(2, 20001, 2), 2000)], [R.sample(range(1, 10**9), 1501)]])

# ---------------- 3588 ----------------
def triArea(coords):
    best = 0
    for a, b in ((0, 1), (1, 0)):
        lo = min(p[a] for p in coords); hi = max(p[a] for p in coords); rng = {}
        for p in coords:
            k = p[a]
            if k not in rng: rng[k] = [p[b], p[b]]
            else: rng[k][0] = min(rng[k][0], p[b]); rng[k][1] = max(rng[k][1], p[b])
        for k, (u, v) in rng.items():
            best = max(best, (v - u) * max(k - lo, hi - k))
    return best if best else -1
def triArea_b(coords):
    best = 0
    for p, q, r in combinations(coords, 3):
        if p[0] == q[0] or p[1] == q[1] or p[0] == r[0] or p[1] == r[1] or q[0] == r[0] or q[1] == r[1]:
            best = max(best, abs((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])))
    return best if best else -1
check(triArea, triArea_b, lambda: [ptsCase(ri(1, 8), 5)])
P(3588, "maxArea", [["coords", "number[][]"]], "number",
"""`coords` lists distinct points `[x, y]`. Choose three of them forming a triangle with non-zero area in which at least one side is parallel to the x-axis or the y-axis.

Return twice the maximum possible area of such a triangle, or -1 if no such triangle exists.

Constraints: 1 ≤ coords.length ≤ 3000, 0 ≤ x, y ≤ 10⁶.""", triArea,
 [[[[1, 1], [1, 2], [3, 2], [3, 3]]], [[[1, 1], [2, 2], [3, 3]]], [[[0, 0]]], [[[0, 0], [0, 5], [7, 3]]]]
 + [[ptsCase(ri(1, 50), 20)] for _ in range(4)] + [[ptsCase(2200, 10**6)]])

# ---------------- 3627 ----------------
def medSum(nums):
    a = sorted(nums); n = len(a)
    return sum(a[n - 2 - 2 * i] for i in range(n // 3))
def medSum_b(nums):
    @lru_cache(None)
    def f(t):
        if not t: return 0
        best = 0; rest = t[1:]
        for i, j in combinations(range(len(rest)), 2):
            trio = sorted((t[0], rest[i], rest[j]))
            r = tuple(x for k, x in enumerate(rest) if k != i and k != j)
            best = max(best, trio[1] + f(r))
        return best
    return f(tuple(sorted(nums)))
check(medSum, medSum_b, lambda: [arr(3 * ri(1, 3), 1, 9)])
P(3627, "maximumMedianSum", [["nums", "number[]"]], "number",
"""The length of `nums` is a multiple of 3. Split all its elements into groups of exactly three elements (any elements, not necessarily adjacent). Each group contributes its median (the middle value after sorting the three).

Return the maximum possible sum of the medians.

Constraints: 3 ≤ nums.length ≤ 10⁵, nums.length % 3 == 0, 1 ≤ nums[i] ≤ 10⁹.""", medSum,
 [[[2, 1, 3, 2, 1, 3]], [[1, 1, 10, 10, 10, 10]], [[5, 5, 5]], [[1, 2, 3]]]
 + [[arr(3 * ri(1, 20), 1, 50)] for _ in range(4)] + [[arr(3600, 1, 10**9)]])

# ---------------- 3675 ----------------
def strOps(s):
    m = min((ord(c) - 97 for c in s if c != "a"), default=None)
    return 0 if m is None else 26 - m
def strOps_b(s):
    st = frozenset(s); seen = {st}; q = deque([(st, 0)])
    while q:
        t, d = q.popleft()
        if t == frozenset("a"): return d
        for c in t:
            n = chr((ord(c) - 97 + 1) % 26 + 97); u = frozenset((t - {c}) | {n})
            if u not in seen: seen.add(u); q.append((u, d + 1))
check(strOps, strOps_b, lambda: [word(ri(1, 3), "abxyz")], 80)
P(3675, "minOperations", [["s", "string"]], "number",
"""In one operation you pick a letter `c` and replace every occurrence of `c` in `s` by the next letter of the alphabet (`'z'` becomes `'a'`).

Return the minimum number of operations to turn every character of `s` into `'a'`.

Constraints: 1 ≤ s.length ≤ 5·10⁵, s consists of lowercase English letters.""", strOps,
 [["yz"], ["a"], ["bca"], ["aaaa"], ["z"], ["b"]] + [[word(ri(1, 50), AZ)] for _ in range(3)] + [[word(20000, "nopqrstuvwxyz")]])

# ---------------- 3684 ----------------
def maxKDistinct(nums, k):
    return sorted(set(nums), reverse=True)[:k]
def maxKDistinct_b(nums, k):
    best = None
    for r in range(1, k + 1):
        for c in combinations(sorted(set(nums)), r):
            if best is None or sum(c) > sum(best): best = c
    return sorted(best, reverse=True)
check(maxKDistinct, maxKDistinct_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 8)])
P(3684, "maxKDistinct", [["nums", "number[]"], ["k", "number"]], "number[]",
"""`nums` contains positive integers. Choose at most `k` elements with pairwise distinct values so that their sum is as large as possible.

Return the chosen values sorted in strictly decreasing order.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ nums.length.""", maxKDistinct,
 [[[84, 93, 100, 77, 90], 3], [[84, 93, 100, 77, 93], 3], [[1, 1, 1, 2, 2, 2], 6], [[5], 1]]
 + [(lambda n: [arr(n, 1, 30), ri(1, n)])(ri(1, 100)) for _ in range(3)] + [[arr(100, 1, 10**9), 50]])

# ---------------- 3689 ----------------
def maxTotalValue(nums, k): return k * (max(nums) - min(nums))
def maxTotalValue_b(nums, k):
    n = len(nums)
    vals = [max(nums[l:r + 1]) - min(nums[l:r + 1]) for l in range(n) for r in range(l, n)]
    return k * max(vals)
check(maxTotalValue, maxTotalValue_b, lambda: [arr(ri(1, 8), 0, 9), ri(1, 10)])
P(3689, "maxTotalValue", [["nums", "number[]"], ["k", "number"]], "number",
"""The value of a subarray `nums[l..r]` is `max(nums[l..r]) - min(nums[l..r])`. You must choose exactly `k` subarrays; the same subarray may be chosen more than once.

Return the maximum possible total value of the chosen subarrays.

Constraints: 1 ≤ nums.length ≤ 5·10⁴, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁵.""", maxTotalValue,
 [[[1, 3, 2], 2], [[4, 2, 5, 1], 3], [[7], 5], [[3, 3, 3], 100000]]
 + [[arr(ri(1, 50), 0, 100), ri(1, 100)] for _ in range(3)] + [[arr(3600, 0, 10**9), 10**5]])

dump(__file__)

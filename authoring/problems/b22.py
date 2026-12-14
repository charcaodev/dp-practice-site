from pk import *
from fractions import Fraction

# ---------------- scheduling ----------------
def taps(n, ranges):
    reach = [0] * (n + 1)
    for i, r in enumerate(ranges):
        if r == 0: continue
        lo = max(0, i - r); reach[lo] = max(reach[lo], min(n, i + r))
    cnt = cur = far = 0
    for i in range(n):
        far = max(far, reach[i])
        if i == cur:
            if far <= i: return -1
            cnt += 1; cur = far
    return cnt
def taps_b(n, ranges):
    best = -1; m = n + 1
    for mask in range(1 << m):
        iv = sorted((i - ranges[i], i + ranges[i]) for i in range(m) if mask >> i & 1)
        cov = 0
        for l, r in iv:
            if l > cov: break
            cov = max(cov, r)
        if cov >= n:
            c = bin(mask).count("1")
            if best == -1 or c < best: best = c
    return best
check(taps, taps_b, lambda: (lambda n: [n, arr(n + 1, 0, 3)])(ri(1, 8)))
P(1326, "minTaps", [["n", "number"], ["ranges", "number[]"]], "number",
"""A garden covers the segment from 0 to `n` on a line. There are `n + 1` taps at positions 0, 1, ..., `n`; tap `i`, when opened, waters the closed segment `[i - ranges[i], i + ranges[i]]`. Return the fewest taps to open so that the whole segment `[0, n]` is watered, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 5000, ranges.length = n + 1, 0 ≤ ranges[i] ≤ 100.""", taps,
 [[5, [3, 4, 1, 1, 0, 0]], [3, [0, 0, 0, 0]], [7, [1, 2, 1, 0, 2, 1, 0, 1]], [1, [1, 0]], [1, [0, 0]], [4, [0, 0, 4, 0, 0]], [6, [0, 1, 0, 0, 1, 0, 1]]]
 + [(lambda n: [n, arr(n + 1, 0, 4)])(ri(5, 60)) for _ in range(5)] + [[5000, arr(5001, 0, 12)], [5000, arr(5001, 0, 100)]])

def events2(events, k):
    ev = sorted(events, key=lambda e: e[1]); ends = [e[1] for e in ev]; n = len(ev)
    prv = [bisect.bisect_left(ends, e[0]) for e in ev]
    dp = [0] * (n + 1)
    best = 0
    for _ in range(k):
        nd = [0] * (n + 1)
        for i in range(n):
            a = nd[i]; b = dp[prv[i]] + ev[i][2]
            nd[i + 1] = a if a > b else b
        dp = nd; best = max(best, dp[n])
    return best
def events2_b(events, k):
    n = len(events); best = 0
    for mask in range(1 << n):
        s = [events[i] for i in range(n) if mask >> i & 1]
        if len(s) > k: continue
        s.sort()
        if all(s[i][1] < s[i + 1][0] for i in range(len(s) - 1)): best = max(best, sum(e[2] for e in s))
    return best
def gev(n, span):
    out = []
    for _ in range(n):
        s = ri(1, span); out.append([s, ri(s, min(span, s + span // 3 + 1)), ri(1, 50)])
    return out
check(events2, events2_b, lambda: [gev(ri(1, 9), 12), ri(1, 4)])
P(1751, "maxValue", [["events", "number[][]"], ["k", "number"]], "number",
"""Each event `events[i] = [start, end, value]` runs on every day from `start` to `end`, inclusive, and attending it earns `value`. You can attend at most `k` events, and you must attend an event for its whole duration, so no two chosen events may share a day (an event ending on day `d` and one starting on day `d` conflict). Return the largest total value.

Constraints: 1 ≤ events.length ≤ 1000, 1 ≤ k ≤ events.length, k · events.length ≤ 2·10⁴, 1 ≤ start ≤ end ≤ 10⁹, 1 ≤ value ≤ 10⁶.""", events2,
 [[[[1, 2, 4], [3, 4, 3], [2, 3, 1]], 2], [[[1, 2, 4], [3, 4, 3], [2, 3, 10]], 2], [[[1, 1, 1], [2, 2, 2], [3, 3, 3], [4, 4, 4]], 3],
  [[[5, 5, 7]], 1], [[[1, 10, 5], [1, 10, 6], [1, 10, 2]], 3], [[[1, 3, 5], [3, 5, 5], [5, 7, 5]], 3]]
 + [[gev(ri(5, 40), 60), ri(1, 5)] for _ in range(5)]
 + [[[(lambda s: [s, s + ri(0, 3 * 10**6), ri(1, 10**6)])(ri(1, 9 * 10**8)) for _ in range(500)], 20],
    [[(lambda s: [s, ri(s, min(10**5, s + 300)), ri(1, 1000)])(ri(1, 10**5)) for _ in range(900)], 20]])

def taxi(n, rides):
    by = defaultdict(list)
    for s, e, t in rides: by[e].append((s, e - s + t))
    dp = [0] * (n + 1)
    for p in range(1, n + 1):
        dp[p] = dp[p - 1]
        for s, g in by[p]: dp[p] = max(dp[p], dp[s] + g)
    return dp[n]
def taxi_b(n, rides):
    m = len(rides); best = 0
    for mask in range(1 << m):
        s = sorted(rides[i] for i in range(m) if mask >> i & 1)
        if all(s[i][1] <= s[i + 1][0] for i in range(len(s) - 1)): best = max(best, sum(e - st + t for st, e, t in s))
    return best
def grides(n, m):
    out = []
    for _ in range(m):
        s = ri(1, n - 1); out.append([s, ri(s + 1, n), ri(1, 10)])
    return out
check(taxi, taxi_b, lambda: (lambda n: [n, grides(n, ri(1, 9))])(ri(2, 12)))
P(2008, "maxTaxiEarnings", [["n", "number"], ["rides", "number[][]"]], "number",
"""A taxi drives along a road with points 1 to `n`, only in the increasing direction, starting at point 1. Ride `rides[i] = [start, end, tip]` is a passenger waiting at `start` who wants to go to `end`; serving it earns `end - start + tip`. The taxi carries at most one passenger at a time, but may pick up a new passenger at the same point where it dropped the previous one. Return the most money the driver can earn.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ rides.length ≤ 1500, 1 ≤ start < end ≤ n, 1 ≤ tip ≤ 10⁵.""", taxi,
 [[5, [[2, 5, 4], [1, 5, 1]]], [20, [[1, 6, 1], [3, 10, 2], [10, 12, 3], [11, 12, 2], [12, 15, 2], [13, 18, 1]]], [4, [[1, 2, 1], [2, 3, 1], [3, 4, 1]]],
  [2, [[1, 2, 100]]], [10, [[1, 10, 1], [1, 5, 2], [5, 10, 2]]]]
 + [(lambda n: [n, grides(n, ri(3, 40))])(ri(5, 100)) for _ in range(5)]
 + [[10**5, [(lambda s: [s, ri(s + 1, min(10**5, s + 500)), ri(1, 10**5)])(ri(1, 10**5 - 1)) for _ in range(1200)]]])

def two_ev(events):
    ev = sorted(events); starts = [e[0] for e in ev]; n = len(ev)
    suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = max(suf[i + 1], ev[i][2])
    best = 0
    for s, e, v in ev:
        best = max(best, v + suf[bisect.bisect_right(starts, e)])
    return best
def two_ev_b(events):
    best = max(e[2] for e in events)
    for a in events:
        for b in events:
            if a[1] < b[0]: best = max(best, a[2] + b[2])
    return best
check(two_ev, two_ev_b, lambda: [gev(ri(1, 10), 15)])
P(2054, "maxTwoEvents", [["events", "number[][]"]], "number",
"""Each event `events[i] = [start, end, value]` occupies the times `start` through `end`, inclusive, and is worth `value`. Choose at most two events that do not overlap; because ends are inclusive, an event ending at time `t` and another starting at time `t` overlap. Return the largest total value you can get.

Constraints: 2 ≤ events.length ≤ 1500, 1 ≤ start ≤ end ≤ 10⁹, 1 ≤ value ≤ 10⁶.""", two_ev,
 [[[[1, 3, 2], [4, 5, 2], [2, 4, 3]]], [[[1, 3, 2], [4, 5, 2], [1, 5, 5]]], [[[1, 5, 3], [1, 5, 1], [6, 6, 5]]],
  [[[1, 2, 7], [2, 3, 8]]], [[[1, 1, 1], [1, 1, 1]]], [[[1, 1000000000, 1000000], [2, 3, 999999]]]]
 + [[gev(ri(2, 40), 50)] for _ in range(5)]
 + [[[(lambda s: [s, ri(s, min(10**9, s + 10**7)), ri(1, 10**6)])(ri(1, 10**9)) for _ in range(1000)]]])

def offers_f(n, offers):
    by = defaultdict(list)
    for s, e, g in offers: by[e].append((s, g))
    dp = [0] * (n + 1)
    for e in range(n):
        dp[e + 1] = dp[e]
        for s, g in by[e]: dp[e + 1] = max(dp[e + 1], dp[s] + g)
    return dp[n]
def offers_b(n, offers):
    m = len(offers); best = 0
    for mask in range(1 << m):
        s = sorted(offers[i] for i in range(m) if mask >> i & 1)
        if all(s[i][1] < s[i + 1][0] for i in range(len(s) - 1)): best = max(best, sum(x[2] for x in s))
    return best
def goff(n, m, gmax):
    out = []
    for _ in range(m):
        s = ri(0, n - 1); out.append([s, ri(s, min(n - 1, s + 6)), ri(1, gmax)])
    return out
check(offers_f, offers_b, lambda: (lambda n: [n, goff(n, ri(1, 9), 10)])(ri(1, 10)))
P(2830, "maximizeTheProfit", [["n", "number"], ["offers", "number[][]"]], "number",
"""Houses are numbered 0 to `n - 1`. Offer `offers[i] = [start, end, gold]` means a buyer will pay `gold` for all houses from `start` to `end`, inclusive. Each house can be sold to at most one buyer, and some houses may stay unsold. Accept a set of offers whose house ranges do not overlap and return the most gold you can earn.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ offers.length ≤ 2000, 0 ≤ start ≤ end ≤ n - 1, 1 ≤ gold ≤ 10³.""", offers_f,
 [[5, [[0, 0, 1], [0, 2, 2], [1, 3, 2]]], [5, [[0, 0, 1], [0, 2, 10], [1, 3, 2]]], [4, [[0, 1, 3], [2, 3, 3], [0, 3, 5]]],
  [1, [[0, 0, 7]]], [3, [[0, 2, 1], [0, 2, 5], [1, 1, 4]]]]
 + [(lambda n: [n, goff(n, ri(3, 50), 1000)])(ri(5, 80)) for _ in range(5)]
 + [[10**5, [(lambda s: [s, ri(s, min(10**5 - 1, s + 300)), ri(1, 1000)])(ri(0, 10**5 - 1)) for _ in range(1500)]]])

def score4(intervals):
    n = len(intervals)
    order = sorted(range(n), key=lambda i: intervals[i][0])
    ls = [intervals[i][0] for i in order]
    nxt = [bisect.bisect_right(ls, intervals[order[p]][1]) for p in range(n)]
    INF = (1, ())
    # dp[c][p]: best (−score, sorted tuple) using sorted positions ≥ p, at most c intervals
    dp = [[(0, ())] * (n + 1) for _ in range(5)]
    for c in range(1, 5):
        cur = dp[c]; prev = dp[c - 1]
        for p in range(n - 1, -1, -1):
            i = order[p]; sc, lst = prev[nxt[p]]
            cand = (sc - intervals[i][2], tuple(sorted(lst + (i,))))
            cur[p] = min(cur[p + 1], cand)
    return list(dp[4][0][1])
def score4_b(intervals):
    n = len(intervals); best = (0, ())
    for c in range(1, min(4, n) + 1):
        for comb in combinations(range(n), c):
            s = sorted(comb, key=lambda i: intervals[i][0])
            if all(intervals[s[j]][1] < intervals[s[j + 1]][0] for j in range(c - 1)):
                best = min(best, (-sum(intervals[i][2] for i in comb), comb))
    return list(best[1])
def giv(n, span, wmax):
    out = []
    for _ in range(n):
        l = ri(1, span); out.append([l, ri(l, min(span, l + span // 4 + 1)), ri(1, wmax)])
    return out
check(score4, score4_b, lambda: [giv(ri(1, 9), 20, R.choice([3, 10]))], 400)
P(3414, "maximumWeight", [["intervals", "number[][]"]], "number[]",
"""Interval `intervals[i] = [l, r, weight]` covers every point from `l` to `r`, inclusive. Choose at most 4 intervals, no two of which share any point (so `[1, 3]` and `[3, 5]` overlap), maximising the total weight.

Return the indices of the chosen intervals sorted in increasing order. If several choices reach the maximum total weight, return the one whose sorted index list is lexicographically smallest.

Constraints: 1 ≤ intervals.length ≤ 1000, 1 ≤ l ≤ r ≤ 10⁹, 1 ≤ weight ≤ 10⁹.""", score4,
 [[[[1, 3, 2], [4, 5, 2], [1, 5, 5], [6, 9, 3], [6, 7, 1], [8, 9, 1]]], [[[5, 8, 1], [6, 7, 7], [4, 7, 3], [9, 10, 6], [7, 8, 2], [11, 14, 3], [3, 5, 5]]], [[[1, 2, 5], [3, 4, 5], [1, 4, 10]]],
  [[[1, 1, 1]]], [[[1, 1, 1], [2, 2, 1], [3, 3, 1], [4, 4, 1], [5, 5, 1], [6, 6, 1]]], [[[2, 2, 3], [1, 1, 3], [1, 2, 6]]]]
 + [[giv(ri(5, 40), 60, R.choice([3, 100]))] for _ in range(5)]
 + [[[(lambda l: [l, ri(l, min(10**9, l + 2 * 10**6)), ri(1, 10**9)])(ri(1, 10**9)) for _ in range(600)]],
    [giv(500, 3000, 5)]])

# ---------------- math ----------------
def sugly(n, primes):
    k = len(primes); idx = [0] * k; u = [1] * n; vals = primes[:]
    for i in range(1, n):
        m = min(vals); u[i] = m
        for j in range(k):
            if vals[j] == m: idx[j] += 1; vals[j] = u[idx[j]] * primes[j]
    return u[-1]
def sugly_b(n, primes):
    s = {1}
    for _ in range(n): s |= {v * p for v in s for p in primes}
    return sorted(s)[n - 1]
PR = [p for p in range(2, 1000) if all(p % d for d in range(2, int(p ** .5) + 1))]
check(sugly, sugly_b, lambda: [ri(1, 25), sorted(R.sample(PR[:8], ri(1, 4)))], 100)
P(313, "nthSuperUglyNumber", [["n", "number"], ["primes", "number[]"]], "number",
"""A super ugly number is a positive integer all of whose prime factors appear in the list `primes` (1 counts, since it has no prime factors). `primes` is sorted and holds distinct primes. Return the `n`-th super ugly number in increasing order. The answer fits in a 32-bit signed integer.

Constraints: 1 ≤ n ≤ 3000, 1 ≤ primes.length ≤ 25, 2 ≤ primes[i] ≤ 1000, primes is strictly increasing and every entry is prime.""", sugly,
 [[12, [2, 7, 13, 19]], [1, [2, 3, 5]], [10, [2, 3, 5]], [5, [997]], [20, [3, 5]]]
 + [[ri(1, 500), sorted(R.sample(PR, ri(1, 25)))] for _ in range(4)]
 + [[3000, sorted(R.sample(PR[:40], 25))], [3000, [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]]])

def cbits(n):
    r = [0] * (n + 1)
    for i in range(1, n + 1): r[i] = r[i >> 1] + (i & 1)
    return r
check(cbits, lambda n: [bin(i).count("1") for i in range(n + 1)], lambda: [ri(0, 300)])
P(338, "countBits", [["n", "number"]], "number[]",
"""Return a list `ans` of length `n + 1` where `ans[i]` is the number of 1 bits in the binary form of `i`, for every `i` from 0 to `n`.

Constraints: 0 ≤ n ≤ 3000.""", cbits, [[2], [5], [16], [0], [1], [31], [100], [ri(200, 1000)], [3000]])

def ibreak(n):
    dp = [0, 1] + [0] * (n - 1)
    for i in range(2, n + 1):
        dp[i] = max(max(j, dp[j]) * max(i - j, dp[i - j]) for j in range(1, i // 2 + 1))
    return dp[n]
def ibreak_b(n):
    @lru_cache(None)
    def g(m, mx):  # best product of a partition of m into parts ≤ mx
        if m == 0: return 1
        return max(p * g(m - p, p) for p in range(1, min(m, mx) + 1))
    return g(n, n - 1)
for n in range(2, 30): assert ibreak(n) == ibreak_b(n)
P(343, "integerBreak", [["n", "number"]], "number",
"""Write the integer `n` as a sum of at least two positive integers and multiply those parts together. Return the largest product you can obtain.

Constraints: 2 ≤ n ≤ 58.""", ibreak, [[2], [10], [6], [3], [4], [5], [7], [13], [25], [41], [57], [58]])

def rotf(nums):
    n = len(nums); s = sum(nums); f = sum(i * x for i, x in enumerate(nums)); best = f
    for k in range(1, n):
        f += s - n * nums[n - k]; best = max(best, f)
    return best
def rotf_b(nums):
    n = len(nums)
    return max(sum(i * nums[(i - k) % n] for i in range(n)) for k in range(n))
check(rotf, rotf_b, lambda: [arr(ri(1, 10), -20, 20)])
P(396, "maxRotateFunction", [["nums", "number[]"]], "number",
"""Let `n = nums.length`. For each `k` from 0 to `n - 1`, let `a` be `nums` rotated to the right by `k` positions (the last `k` elements move to the front), and define `F(k) = 0·a[0] + 1·a[1] + ... + (n-1)·a[n-1]`. Return the largest value among `F(0), ..., F(n-1)`.

Constraints: 1 ≤ nums.length ≤ 10⁴, −100 ≤ nums[i] ≤ 100.""", rotf,
 [[[4, 3, 2, 6]], [[100]], [[1, 2, 3]], [[-5, -5]], [[0, 0, 0, 0]], [[-1, 7, -3]]]
 + [[arr(ri(2, 300), -100, 100)] for _ in range(5)] + [[arr(10000, -100, 100)]])

def irep(n):
    @lru_cache(None)
    def f(m):
        if m == 1: return 0
        if m % 2 == 0: return 1 + f(m // 2)
        return 2 + min(f((m + 1) // 2), f((m - 1) // 2))
    return f(n)
def irep_b(n):
    dist = {n: 0}; q = deque([n])
    while q:
        m = q.popleft()
        if m == 1: return dist[m]
        for v in ([m // 2] if m % 2 == 0 else [m + 1, m - 1]):
            if v not in dist: dist[v] = dist[m] + 1; q.append(v)
for n in range(1, 600): assert irep(n) == irep_b(n)
P(397, "integerReplacement", [["n", "number"]], "number",
"""Starting from a positive integer `n`, each operation does one of the following: if the current value is even, divide it by 2; if it is odd, add 1 or subtract 1. Return the fewest operations needed to reach 1.

Constraints: 1 ≤ n ≤ 2³¹ − 1.""", irep,
 [[8], [7], [4], [1], [3], [15], [65535], [2**31 - 1], [10**9], [123456789], [ri(1, 2**31 - 1)]])

def pigs(buckets, minutesToDie, minutesToTest):
    t = minutesToTest // minutesToDie + 1; p = 0
    while t ** p < buckets: p += 1
    return p
assert pigs(1000, 15, 60) == 5 and pigs(4, 15, 15) == 2 and pigs(4, 15, 30) == 2 and pigs(1, 1, 1) == 0 and pigs(2, 10, 10) == 1
P(458, "poorPigs", [["buckets", "number"], ["minutesToDie", "number"], ["minutesToTest", "number"]], "number",
"""Exactly one of `buckets` buckets holds poison. You find it by feeding pigs: in one round you may let each pig drink from any set of buckets (taking no time), then wait `minutesToDie` minutes, after which every pig that drank poison is dead. You have `minutesToTest` minutes in total, so you can run `minutesToTest / minutesToDie` rounds (rounded down), and surviving pigs can be reused. Return the fewest pigs that guarantee you can identify the poisoned bucket.

Constraints: 1 ≤ buckets ≤ 1000, 1 ≤ minutesToDie ≤ minutesToTest ≤ 100.""", pigs,
 [[4, 15, 15], [4, 15, 30], [1000, 15, 60], [1, 1, 1], [2, 10, 10], [1000, 100, 100], [1000, 1, 100], [125, 1, 4], [126, 1, 4], [ri(1, 1000), 7, 50]])

def optdiv(nums):
    s = list(map(str, nums))
    if len(s) <= 2: return "/".join(s)
    return s[0] + "/(" + "/".join(s[1:]) + ")"
def evalf(expr):
    return eval(re.sub(r"(\d+)", r"Fraction(\1)", expr))
def optdiv_b(nums):
    @lru_cache(None)
    def mx(i, j):
        if i == j: return {Fraction(nums[i])}
        out = set()
        for k in range(i, j):
            for a in mx(i, k):
                for b in mx(k + 1, j): out.add(a / b)
        return out
    return max(mx(0, len(nums) - 1))
check(lambda a: evalf(optdiv(a)), optdiv_b, lambda: [arr(ri(1, 6), 2, 30)])
P(553, "optimalDivision", [["nums", "number[]"]], "string",
"""Write the numbers of `nums` in order with `/` between neighbours, giving an expression like `a/b/c/d` that is evaluated left to right. You may add parentheses anywhere to change the order of evaluation. Return the expression (as a string, without spaces) whose value is as large as possible.

The expression must contain no redundant parentheses: for one or two numbers use no parentheses at all, and otherwise use the single pair that gives the maximum. For `[a, b, c, d]` that is `a/(b/c/d)`.

Constraints: 1 ≤ nums.length ≤ 10, 2 ≤ nums[i] ≤ 1000.""", optdiv,
 [[[1000, 100, 10, 2]], [[2, 3, 4]], [[7]], [[6, 2]], [[2, 2, 2, 2, 2]]] + [[arr(ri(1, 10), 2, 1000)] for _ in range(5)])

def keys2(n):
    r = 0; d = 2
    while n > 1:
        while n % d == 0: r += d; n //= d
        d += 1
    return r
def keys2_b(n):
    dist = {(1, 0): 0}; q = deque([(1, 0)])
    while q:
        a, c = q.popleft()
        if a == n: return dist[(a, c)]
        for st in ((a, a), (a + c, c)):
            if st[0] <= n and st not in dist: dist[st] = dist[(a, c)] + 1; q.append(st)
for n in range(1, 80): assert keys2(n) == keys2_b(n)
P(650, "minSteps", [["n", "number"]], "number",
"""A notepad starts with a single character `A`. Two operations are available: Copy All, which copies the whole current text to the clipboard (replacing what was there), and Paste, which appends the clipboard contents. Return the fewest operations needed to have exactly `n` characters `A` on the notepad.

Constraints: 1 ≤ n ≤ 1000.""", keys2, [[3], [1], [6], [2], [7], [997], [1000], [512], [729], [ri(1, 1000)]])

def leastops(x, target):
    pos = neg = k = 0
    while target:
        target, cur = divmod(target, x)
        if k:
            pos, neg = min(cur * k + pos, (cur + 1) * k + neg), min((x - cur) * k + pos, (x - cur - 1) * k + neg)
        else:
            pos, neg = cur * 2, (x - cur) * 2
        k += 1
    return min(pos, k + neg) - 1
def leastops_b(x, target):
    # Dijkstra over values: target = sum of ±x^k terms; term x^0 = x/x costs 2 symbols-1 op, x^k costs k-1 ops, +1 op per join
    lim = target * x + x
    terms = []; p = 1; e = 0
    while p <= lim:
        terms.append((p, 1 if e == 0 else e - 1)); p *= x; e += 1
    dist = {}; pq = []
    for v, c in terms: heapq.heappush(pq, (c, v))
    while pq:
        d, v = heapq.heappop(pq)
        if v in dist: continue
        dist[v] = d
        if v == target: return d
        for t, c in terms:
            for w in (v + t, v - t):
                if -lim <= w <= lim and w not in dist: heapq.heappush(pq, (d + c + 1, w))
for x in range(2, 8):
    for t in range(1, 120): assert leastops(x, t) == leastops_b(x, t), (x, t)
assert leastops(3, 19) == 5 and leastops(5, 501) == 8 and leastops(100, 100000000) == 3
P(964, "leastOpsExpressWithTarget", [["x", "number"], ["target", "number"]], "number",
"""Build an expression of the form `x op x op x op ...` using only the number `x` and the operators `+`, `-`, `*`, `/` (division is exact, giving fractions if needed). Usual precedence applies (`*` and `/` before `+` and `-`), there are no parentheses, and `-` may only be used as a binary operator, never to negate. Return the fewest operators needed for the expression to equal `target`.

Constraints: 2 ≤ x ≤ 100, 1 ≤ target ≤ 2·10⁸.""", leastops,
 [[3, 19], [5, 501], [100, 100000000], [2, 1], [3, 3], [2, 125046], [79, 155563], [100, 199999999], [7, ri(1, 2 * 10**8)], [ri(2, 100), ri(1, 2 * 10**8)]])

def lm3(digits):
    cnt = [0] * 10
    for d in digits: cnt[d] += 1
    s = sum(digits) % 3
    def drop(rem, times):
        for d in range(rem, 10, 3):
            while times and cnt[d]: cnt[d] -= 1; times -= 1
        return times == 0
    if s:
        saved = cnt[:]
        if not drop(s, 1):
            cnt[:] = saved
            drop(3 - s, 2)
    out = "".join(str(d) * cnt[d] for d in range(9, -1, -1))
    return "0" if out and out[0] == "0" else out
def lm3_b(digits):
    best = ""; n = len(digits)
    for mask in range(1, 1 << n):
        s = [digits[i] for i in range(n) if mask >> i & 1]
        if sum(s) % 3: continue
        t = "".join(map(str, sorted(s, reverse=True)))
        if t[0] == "0": t = "0"
        if (len(t), t) > (len(best), best): best = t
    return best
check(lm3, lm3_b, lambda: [arr(ri(1, 9), 0, 9)], 400)
P(1363, "largestMultipleOfThree", [["digits", "number[]"]], "string",
"""Each entry of `digits` is a single digit. Pick some of them (each at most once) and arrange them in any order to form the largest possible number that is a multiple of 3. Return it as a string with no leading zeros (return `"0"` if the number is zero), or return an empty string if no non-empty choice works.

Constraints: 1 ≤ digits.length ≤ 6000, 0 ≤ digits[i] ≤ 9.""", lm3,
 [[[8, 1, 9]], [[8, 6, 7, 1, 0]], [[1]], [[0, 0, 0]], [[2, 2]], [[1, 4, 4]], [[5, 8]], [[0, 0, 1]], [[1, 1, 1, 2]]]
 + [[arr(ri(5, 60), 0, 9)] for _ in range(4)] + [[arr(6000, 0, 9)], [[R.choice([1, 4, 7, 0]) for _ in range(2500)]]])

def pw(x):
    c = 0
    while x != 1: x = x // 2 if x % 2 == 0 else 3 * x + 1; c += 1
    return c
def kpow(lo, hi, k):
    memo = {1: 0}
    def f(x):
        st = []
        while x not in memo: st.append(x); x = x // 2 if x % 2 == 0 else 3 * x + 1
        v = memo[x]
        while st: v += 1; memo[st.pop()] = v
        return v
    return sorted(range(lo, hi + 1), key=lambda x: (f(x), x))[k - 1]
check(kpow, lambda lo, hi, k: sorted(range(lo, hi + 1), key=lambda x: (pw(x), x))[k - 1],
      lambda: (lambda lo, hi: [lo, hi, ri(1, hi - lo + 1)])(*sorted([ri(1, 200), ri(1, 200)])))
P(1387, "getKth", [["lo", "number"], ["hi", "number"], ["k", "number"]], "number",
"""The power of a positive integer `x` is the number of steps to reach 1 when repeatedly replacing `x` by `x / 2` if it is even, or by `3x + 1` if it is odd. Sort the integers from `lo` to `hi` inclusive by power in increasing order, breaking ties by the integer itself in increasing order, and return the `k`-th one (1-indexed).

Constraints: 1 ≤ lo ≤ hi ≤ 1000, 1 ≤ k ≤ hi − lo + 1.""", kpow,
 [[12, 15, 2], [7, 11, 4], [1, 1, 1], [1, 1000, 1], [1, 1000, 1000], [500, 1000, 250], [27, 27, 1], [100, 200, 37], [1, 1000, 777]])

def oranges(n):
    memo = {0: 0, 1: 1}
    def f(m):
        if m not in memo: memo[m] = 1 + min(m % 2 + f(m // 2), m % 3 + f(m // 3))
        return memo[m]
    return f(n)
def oranges_b(n):
    dist = {n: 0}; q = deque([n])
    while q:
        m = q.popleft()
        if m == 0: return dist[m]
        nx = [m - 1] + ([m // 2] if m % 2 == 0 else []) + ([m // 3] if m % 3 == 0 else [])
        for v in nx:
            if v not in dist: dist[v] = dist[m] + 1; q.append(v)
for n in range(1, 500): assert oranges(n) == oranges_b(n)
P(1553, "minDays", [["n", "number"]], "number",
"""You have `n` oranges. Each day you do exactly one of the following: eat one orange; if the number of remaining oranges is divisible by 2, eat half of them; if it is divisible by 3, eat two thirds of them. Return the fewest days needed to eat all the oranges.

Constraints: 1 ≤ n ≤ 2·10⁹.""", oranges,
 [[10], [6], [1], [2], [3], [56], [820592], [2 * 10**9], [ri(1, 2 * 10**9)], [ri(1, 10**6)]])

def onebit(n):
    r = 0
    while n: r ^= n; n >>= 1
    return r
def onebit_b(n):
    dist = {n: 0}; q = deque([n]); top = 1 << max(1, n.bit_length())
    while q:
        m = q.popleft()
        if m == 0: return dist[m]
        nx = [m ^ 1]
        for i in range(1, top.bit_length()):
            if (m >> (i - 1)) & 1 and m & ((1 << (i - 1)) - 1) == 0: nx.append(m ^ (1 << i))
        for v in nx:
            if v < top and v not in dist: dist[v] = dist[m] + 1; q.append(v)
for n in range(0, 300): assert onebit(n) == onebit_b(n)
P(1611, "minimumOneBitOperations", [["n", "number"]], "number",
"""You may change the integer `n` with these operations on its binary form (bit 0 is the least significant): flip bit 0; or flip bit `i` (for `i ≥ 1`) when bit `i - 1` is 1 and bits `i - 2` down to 0 are all 0. Return the fewest operations that turn `n` into 0.

Constraints: 0 ≤ n ≤ 10⁹.""", onebit,
 [[3], [6], [0], [1], [2], [4], [8], [333], [10**9], [2**29], [ri(1, 10**9)]])

dump(__file__)

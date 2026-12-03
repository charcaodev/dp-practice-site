from pk import *

# ---------------- 4027 Elevator Requests ----------------
def elev(n, start, requests):
    k = len(requests); INF = float("inf")
    dp = [[INF] * k for _ in range(1 << k)]
    for j, (a, f) in enumerate(requests):
        dp[1 << j][j] = max(abs(start - f), a)
    for m in range(1, 1 << k):
        row = dp[m]
        for i in range(k):
            t = row[i]
            if t == INF: continue
            fi = requests[i][1]
            for j in range(k):
                if m >> j & 1: continue
                a, f = requests[j]
                v = t + abs(fi - f)
                if a > v: v = a
                if v < dp[m | 1 << j][j]: dp[m | 1 << j][j] = v
    return min(dp[(1 << k) - 1])
def elev_b(n, start, requests):
    k = len(requests); full = (1 << k) - 1
    def hit(m, t, p):
        for j, (a, f) in enumerate(requests):
            if f == p and a <= t: m |= 1 << j
        return m
    cur = {(start, hit(0, 0, start))}; t = 0
    while True:
        if any(m == full for _, m in cur): return t
        t += 1; nxt = set()
        for p, m in cur:
            for q in (p - 1, p, p + 1):
                if 0 <= q < n: nxt.add((q, hit(m, t, q)))
        cur = nxt
def elev_gen():
    n = ri(1, 7)
    return [n, ri(0, n - 1), [[ri(0, 12), ri(0, n - 1)] for _ in range(ri(1, 5))]]
check(elev, elev_b, elev_gen, 300)
def elev_big(n, k, amax):
    return [n, ri(0, n - 1), [[ri(0, amax), ri(0, n - 1)] for _ in range(k)]]
P(4027, "minTime", [["n", "number"], ["start", "number"], ["requests", "number[][]"]], "number",
"""A building has floors `0` to `n − 1`. An elevator is on floor `start` at time 0, and every second it can move one floor up, move one floor down, or stay where it is.

`requests[i] = [arrival_i, floor_i]` means a request appears at time `arrival_i` on floor `floor_i`. It is served as soon as the elevator is on `floor_i` at some time at or after `arrival_i` (merely passing through the floor counts, and being there before the request appears does not).

Return the earliest time at which every request has been served.

Constraints: 1 ≤ n ≤ 10⁹, 0 ≤ start, floor_i < n, 1 ≤ requests.length ≤ 12, 0 ≤ arrival_i ≤ 10⁹.""", elev,
 [[9, 0, [[0, 8], [6, 5]]], [8, 5, [[1, 7], [7, 3]]], [7, 3, [[0, 5], [0, 1], [6, 3]]],
  [1, 0, [[0, 0]]], [5, 2, [[3, 2]]], [10, 9, [[0, 0], [0, 9], [20, 4]]]] +
 [elev_big(ri(5, 30), ri(3, 8), 40) for _ in range(3)] +
 [elev_big(10**9, 12, 10**9), elev_big(1000, 12, 3000)])

# ---------------- 4040 Reach a Subset Sum With Doubling and Halving ----------------
def ksum(nums, s):
    INF = float("inf")
    dp = [0] + [INF] * s
    for x in nums:
        opts = {}
        v, c = x, 0
        while v <= s:
            opts[v] = min(opts.get(v, INF), c); v *= 2; c += 1
        v, c = x // 2, 1
        while v > 0:
            if v <= s: opts[v] = min(opts.get(v, INF), c)
            v //= 2; c += 1
        new = dp[:]
        for v, c in opts.items():
            for t in range(v, s + 1):
                w = dp[t - v] + c
                if w < new[t]: new[t] = w
        dp = new
    return -1 if dp[s] == INF else dp[s]
def ksum_b(nums, s):
    per = []
    for x in nums:
        d = {0: 0}
        for a in range(8):
            for b in range(8):
                v = (x << a) >> b
                if v <= s and (v not in d or a + b < d[v]): d[v] = a + b
        per.append(list(d.items()))
    best = None
    for combo in product(*per):
        if sum(v for v, _ in combo) == s:
            c = sum(c for _, c in combo)
            if best is None or c < best: best = c
    return -1 if best is None else best
check(ksum, ksum_b, lambda: [arr(ri(1, 4), 1, 20), ri(1, 40)], 300)
P(4040, "minOperations", [["nums", "number[]"], ["sum", "number"]], "number",
"""One operation replaces an element `x` of `nums` with `2·x` or with `⌊x / 2⌋`. For each element, all of its doubling operations must happen before any of its halving operations.

Return the minimum number of operations after which some subset of the resulting array adds up to exactly `sum`, or −1 if that can never happen.

Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 500, 1 ≤ sum ≤ 1000.""", ksum,
 [[[5, 6, 10], 4], [[10, 2], 13], [[6, 3], 8], [[7], 7], [[1], 1000], [[3, 3], 5]] +
 [[arr(ri(3, 10), 1, 50), ri(1, 100)] for _ in range(3)] +
 [[[4 * ri(1, 125) for _ in range(50)], 997], [[8 * ri(10, 62) for _ in range(50)], 75], [arr(50, 300, 500), 1000],
  [[ri(130, 250) * 2 for _ in range(50)], 999], [arr(50, 1, 500), 997]])

dump(__file__)

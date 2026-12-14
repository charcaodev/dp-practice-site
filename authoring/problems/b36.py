from pk import *
from collections import deque
from itertools import product

# ---------------- 4041 Minimum Operations to Reach a Subset Sum II ----------------
def _reach(x, cap):
    # min ops to turn x into each value in [1, cap] using *2 and //2 in any order
    lim = max(x, cap); d = {x: 0}; q = deque([x])
    while q:
        u = q.popleft()
        for v in (u * 2, u // 2):
            if 0 < v <= lim and v not in d: d[v] = d[u] + 1; q.append(v)
    return [(v, c) for v, c in d.items() if v <= cap]
def subsum(nums, sum):
    INF = float("inf"); dp = [0] + [INF] * sum
    for x in nums:
        nd = dp[:]
        for v, c in _reach(x, sum):
            for s in range(v, sum + 1):
                t = dp[s - v] + c
                if t < nd[s]: nd[s] = t
        dp = nd
    return -1 if dp[sum] == INF else dp[sum]
def subsum_b(nums, sum):
    opts = []
    for x in nums:
        d = {x: 0}; q = deque([x])
        while q:
            u = q.popleft()
            for v in (u * 2, u // 2):
                if 0 <= v <= 4 * max(x, sum) and v not in d: d[v] = d[u] + 1; q.append(v)
        opts.append([(0, 0)] + list(d.items()))
    best = None
    for ch in product(*opts):
        if sum_(v for v, _ in ch) == sum:
            c = sum_(c for _, c in ch)
            if best is None or c < best: best = c
    return -1 if best is None else best
sum_ = __builtins__["sum"] if isinstance(__builtins__, dict) else __builtins__.sum
check(subsum, subsum_b, lambda: [arr(ri(1, 3), 1, 12), ri(1, 30)], 250)
P(4041, "minOperations", [["nums", "number[]"], ["sum", "number"]], "number",
"""In one operation you pick an element `x` of `nums` and replace it with `2·x` or with `⌊x / 2⌋`. Each element may be changed any number of times, and its doublings and halvings may be mixed in any order.

After your operations, some subset of the elements must add up to exactly `sum` (elements outside the subset can be anything). Return the fewest operations needed, or −1 if it cannot be done.

Constraints: 1 ≤ nums.length ≤ 40, 1 ≤ nums[i] ≤ 500, 1 ≤ sum ≤ 1000.""", subsum,
 [[[10, 2], 13], [[6, 3], 8], [[2, 2], 7], [[5], 5], [[1], 1000], [[4, 4, 4], 3], [[7, 7], 1000]] +
 [[arr(ri(3, 10), 1, 50), ri(1, 200)] for _ in range(3)] +
 [[arr(40, 1, 500), 997], [[2 ** ri(0, 8) for _ in range(30)], 999]])

# ---------------- 4050 Minimum Days to Reach a Score ----------------
_T = []
def days(n):
    while len(_T) <= n:
        m = len(_T)
        if m == 0: _T.append(-1); continue
        best = None; k = 1; t = 1
        while t <= m:
            v = _T[m - t] + k + 1
            if best is None or v < best: best = v
            k += 1; t += k
        _T.append(best)
    return _T[n]
def days_b(n):
    seen = {(0, 0)}; q = deque([(0, 0, 0)])
    while q:
        s, k, d = q.popleft()
        if s == n: return d
        for st in ((s + k + 1, k + 1), (s, 0)):
            if st[0] <= n and st not in seen: seen.add(st); q.append((st[0], st[1], d + 1))
check(days, days_b, lambda: [ri(1, 300)], 250)
P(4050, "minDays", [["n", "number"]], "number",
"""Every day you either work or rest. On the days of an unbroken run of work days you earn 1 point, then 2, then 3, and so on; a rest day earns nothing and the next work day starts again at 1 point.

Return the fewest days (rest days included) after which your total is exactly `n`.

Constraints: 1 ≤ n ≤ 5000.""", days,
 [[2], [9], [12], [1], [3], [4], [5000], [4999], [ri(100, 5000)], [ri(1000, 5000)], [ri(1, 100)]])

# ---------------- 4058 Maximum Pulse After One Rotation ----------------
def pulse(nums):
    n = len(nums); s = [1 if i % 2 == 0 else -1 for i in range(n)]
    base = sum_(s[i] * nums[i] for i in range(n))
    P_ = [0]
    for i in range(n): P_.append(P_[-1] + s[i] * nums[i])
    NEG = float("-inf"); mx = {1: NEG, -1: NEG}; best = 0
    for r in range(1, n):
        l = r - 1
        for sr in (1, -1):
            v = (sr - s[l]) * nums[l] + 2 * P_[l + 1]
            if v > mx[sr]: mx[sr] = v
        best = max(best, mx[s[r]] - 2 * P_[r + 1])
    return base + best
def pulse_b(nums):
    def p(a): return sum_(v if i % 2 == 0 else -v for i, v in enumerate(a))
    best = p(nums); n = len(nums)
    for l in range(n):
        for r in range(l + 1, n):
            b = nums[:l] + nums[l + 1:r + 1] + [nums[l]] + nums[r + 1:]
            best = max(best, p(b))
    return best
check(pulse, pulse_b, lambda: [arr(ri(1, 9), -9, 9)], 400)
P(4058, "maxPulse", [["nums", "number[]"]], "number",
"""The *pulse* of an array is `a[0] − a[1] + a[2] − a[3] + …`. You may do at most one operation: choose indices `l < r` and rotate `nums[l..r]` left by one position, so the element at `l` moves to position `r` and the others in the range each move one step left (for example `[a, b, c, d]` becomes `[b, c, d, a]`).

Return the largest pulse you can get.

Constraints: 1 ≤ nums.length ≤ 3000, −10⁹ ≤ nums[i] ≤ 10⁹.""", pulse,
 [[[1, 5, 2]], [[6, 4, 3]], [[9, 7]], [[5]], [[-3]], [[1, 1, 1, 1]]] +
 [[arr(ri(10, 40), -50, 50)] for _ in range(3)] +
 [[arr(1500, -10**9, 10**9)], [arr(1200, 1, 10**9)]])

dump(__file__)

from pk import *
from collections import deque

NEG = float("-inf")

def _pre(nums):
    P = [0]
    for x in nums: P.append(P[-1] + x)
    return P

# brute force: try every set of disjoint segments
def segs_b(nums, m, l, r):
    n = len(nums); P = _pre(nums); best = NEG
    def go(i, cnt, s):
        nonlocal best
        if cnt >= 1 and s > best: best = s
        if cnt == m: return
        for a in range(i, n):
            for L in range(l, r + 1):
                if a + L > n: break
                go(a + L, cnt + 1, s + P[a + L] - P[a])
    go(0, 0, 0)
    return best

# ---------------- 3956 Maximum Sum of At Most M Non-Overlapping Subarrays I ----------------
def segs(nums, m, l, r):
    n = len(nums); P = _pre(nums); K = min(m, n // l)
    prev = [0] * (n + 1); best = NEG
    for _ in range(K):
        cur = [NEG] * (n + 1); dq = deque()
        for i in range(1, n + 1):
            t = i - l
            if t >= 0 and prev[t] != NEG:
                v = prev[t] - P[t]
                while dq and prev[dq[-1]] - P[dq[-1]] <= v: dq.pop()
                dq.append(t)
            while dq and dq[0] < i - r: dq.popleft()
            c = cur[i - 1]
            if dq:
                h = dq[0]; c2 = prev[h] - P[h] + P[i]
                if c2 > c: c = c2
            cur[i] = c
        prev = cur
        if cur[n] > best: best = cur[n]
    return best

def gen_small():
    n = ri(1, 8); l = ri(1, n); r = ri(l, n)
    return [arr(n, -9, 9), ri(1, n), l, r]
check(segs, segs_b, gen_small, 400)

EX = [[[4, 1, -5, 2], 2, 1, 3], [[1, 0, 3, 4], 2, 1, 2], [[-1, 7, -4], 1, 2, 3], [[-3, -4, -1], 2, 1, 2]]

def rcase(n, lo, hi, m=None, lmax=None):
    l = ri(1, lmax or n); r = ri(l, n)
    return [arr(n, lo, hi), m if m is not None else ri(1, n), l, r]

TEXT = """Choose at least one and at most `m` subarrays of `nums` that do not overlap, where every chosen subarray has a length between `l` and `r` (inclusive). Return the largest possible sum of all elements in the chosen subarrays.

"""
P(3956, "maxSum", [["nums", "number[]"], ["m", "number"], ["l", "number"], ["r", "number"]], "number",
TEXT + """Constraints: 1 ≤ n ≤ 300, −10⁹ ≤ nums[i] ≤ 10⁹, 1 ≤ m ≤ n, 1 ≤ l ≤ r ≤ n.""", segs,
 EX + [[[5], 1, 1, 1], [[-7, -7, -7], 3, 1, 1]] +
 [rcase(ri(8, 30), -20, 20, lmax=4) for _ in range(3)] +
 [rcase(300, -10**9, 10**9, 300, 3), rcase(300, -50, 60, 150, 2), [arr(300, -10**9, 10**9), 40, 5, 20]])

# ---------------- 3957 Maximum Sum of At Most M Non-Overlapping Subarrays II ----------------
def segs2(nums, m, l, r):
    n = len(nums); P = _pre(nums); K = min(m, n // l)
    def run(lam):
        # best (value - lam * count, -count) using >= 1 segment; ties prefer fewer segments
        Av = [0] * (n + 1); Ac = [0] * (n + 1)      # best with >= 0 segments in prefix
        bv, bc = NEG, 0                             # best with >= 1 segment in prefix
        dq = deque()
        for i in range(1, n + 1):
            t = i - l
            if t >= 0:
                kv, kc = Av[t] - P[t], Ac[t]
                while dq:
                    u = dq[-1]; uv = Av[u] - P[u]
                    if uv < kv or (uv == kv and Ac[u] >= kc): dq.pop()
                    else: break
                dq.append(t)
            while dq and dq[0] < i - r: dq.popleft()
            if dq:
                h = dq[0]; v = Av[h] - P[h] + P[i] - lam; c = Ac[h] + 1
                if v > bv or (v == bv and c < bc): bv, bc = v, c
            if bv > 0 or (bv == 0 and bc == 0): Av[i], Ac[i] = bv, bc
            else: Av[i], Ac[i] = 0, 0
        return bv, bc
    v, c = run(0)
    if c <= K: return v
    lo, hi = 0, 2 * 10**5 * n + 1          # smallest lam with min-count <= K
    while lo < hi:
        mid = (lo + hi) // 2
        if run(mid)[1] <= K: hi = mid
        else: lo = mid + 1
    v, c = run(lo)
    return v + lo * K

check(segs2, segs_b, gen_small, 400)
check(segs2, segs, lambda: rcase(ri(10, 60), -30, 30, lmax=5), 200)

P(3957, "maxSum", [["nums", "number[]"], ["m", "number"], ["l", "number"], ["r", "number"]], "number",
TEXT + """This is the same task as the previous version, with larger inputs: an approach that is quadratic in `n` (or `O(n·m)`) is too slow here.

Constraints: 1 ≤ n ≤ 2000, −10⁵ ≤ nums[i] ≤ 10⁵, 1 ≤ m ≤ n, 1 ≤ l ≤ r ≤ n.""", segs2,
 EX + [[[5], 1, 1, 1], [[-7, -7, -7], 3, 1, 1]] +
 [rcase(ri(8, 30), -20, 20, lmax=4) for _ in range(3)] +
 [rcase(2000, -10**5, 10**5, 700, 2), [arr(2000, -9, 9), 300, 2, 5], [arr(2000, -9, 10), 1000, 1, 2000]])

dump(__file__)

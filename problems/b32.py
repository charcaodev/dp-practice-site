from pk import *

# ---------------- 3984 Divisible game ----------------
_LIM = 10**6 + 1
_SPF = list(range(_LIM))
for _i in range(2, int(_LIM ** 0.5) + 1):
    if _SPF[_i] == _i:
        for _j in range(_i * _i, _LIM, _i):
            if _SPF[_j] == _j: _SPF[_j] = _i

def divgame(nums):
    n = len(nums)
    S = [0]
    for x in nums: S.append(S[-1] + x)
    pos = {}
    for i, x in enumerate(nums):
        while x > 1:
            p = _SPF[x]
            pos.setdefault(p, []).append(i)
            while x % p == 0: x //= p
    # a prime k is never worse than any multiple of it, so only primes matter;
    # a k dividing nothing scores -min(nums), and k = 2 is the smallest such fallback
    best, bk = -min(nums), 2
    if pos.get(2): best = None
    for p in sorted(pos):
        D = 0; lowstart = None; cur = None
        for j in pos[p]:
            st = 2 * D - S[j]                    # value contributed at a start position j
            if lowstart is None or st < lowstart: lowstart = st
            D += nums[j]
            v = (2 * D - S[j + 1]) - lowstart
            if cur is None or v > cur: cur = v
        if best is None or cur > best or (cur == best and p < bk): best, bk = cur, p
    return best * bk % MOD

def divgame_b(nums):
    n = len(nums); best = None; bk = None
    for k in range(2, max(nums) + 2):
        for l in range(n):
            s = 0
            for r in range(l, n):
                s += nums[r] if nums[r] % k == 0 else -nums[r]
                if best is None or s > best: best, bk = s, k
    return best * bk % MOD

check(divgame, divgame_b, lambda: [arr(ri(1, 7), 1, 30)], 300)
P(3984, "divisibleGame", [["nums", "number[]"]], "number",
"""Alice chooses an integer `k > 1` and a non-empty subarray `nums[l..r]`. Inside the subarray, every element divisible by `k` counts for Alice and every other element counts for Bob. The *difference* is Alice's total minus Bob's total.

Let `D` be the largest difference Alice can achieve, and let `k` be the smallest value of `k` with which she can achieve `D`. Return `D · k` modulo 10⁹ + 7, as a value in `[0, 10⁹ + 7)` (so a negative product is reduced to a non-negative residue).

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁶.""", divgame,
 [[[1, 4, 6, 8]], [[2, 1, 2]], [[1]], [[1, 1, 1]], [[7]], [[3, 5, 15, 2, 9]], [[6, 10, 15]]] +
 [[arr(ri(10, 40), 1, 60)] for _ in range(3)] +
 [[arr(1000, 1, 10**6)], [arr(1000, 1, 1000)], [[R.choice([999983, 1, 2]) for _ in range(1000)]]])

# ---------------- 3989 Max consistent columns ----------------
def maxcols(grid, limit):
    cols = list(zip(*grid)); n = len(cols)
    dp = [1] * n
    for b in range(n):
        cb = cols[b]; best = 0
        for a in range(b):
            if dp[a] > best and max(abs(x - y) for x, y in zip(cols[a], cb)) <= limit: best = dp[a]
        dp[b] = best + 1
    return max(dp)

def maxcols_b(grid, limit):
    n = len(grid[0]); best = 1
    for m in range(1, 1 << n):
        I = [i for i in range(n) if m >> i & 1]
        if all(abs(r[b] - r[a]) <= limit for a, b in zip(I, I[1:]) for r in grid): best = max(best, len(I))
    return best

check(maxcols, maxcols_b, lambda: [grid(ri(1, 3), ri(1, 8), -5, 5), ri(0, 6)], 300)
P(3989, "maxColumns", [["grid", "number[][]"], ["limit", "number"]], "number",
"""Delete any set of columns from the `m × n` matrix `grid`, keeping at least one; the kept columns stay in their original order. The result is *consistent* if, for every row and every two columns that are next to each other after the deletion, the two values in that row differ by at most `limit` in absolute value.

Return the largest number of columns a consistent result can keep.

Constraints: 1 ≤ m, n ≤ 80, −10⁵ ≤ grid[i][j] ≤ 10⁵, 0 ≤ limit ≤ 10⁵.""", maxcols,
 [[[[-2, 0, 3]], 2], [[[1, -1, 1], [2, 2, 2]], 1], [[[-5, 5]], 9], [[[4]], 0], [[[1, 1, 1], [2, 2, 2]], 0], [[[1, 5, 2, 6, 3]], 1]] +
 [[grid(ri(1, 5), ri(5, 15), -20, 20), ri(0, 15)] for _ in range(3)] +
 [[grid(25, 80, -10**5, 10**5), 100000], [grid(40, 80, -50, 50), 70], [grid(80, 80, 0, 3), 2]])

dump(__file__)

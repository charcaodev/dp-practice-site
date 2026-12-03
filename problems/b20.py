from pk import *
from itertools import groupby as itertools_groupby

def C(n, r):
    return math.comb(n, r) if 0 <= r <= n else 0

# ---------------- probability ----------------
def soup(n):
    N = (n + 24) // 25
    @lru_cache(None)
    def f(a, b):
        if a <= 0 and b <= 0: return 0.5
        if a <= 0: return 1.0
        if b <= 0: return 0.0
        return 0.25 * (f(a - 4, b) + f(a - 3, b - 1) + f(a - 2, b - 2) + f(a - 1, b - 3))
    return round(f(N, N), 9)
def soup_b(n):
    @lru_cache(None)
    def f(a, b):
        if a <= 0 and b <= 0: return 0.5
        if a <= 0: return 1.0
        if b <= 0: return 0.0
        return 0.25 * sum(f(a - x, b - y) for x, y in ((100, 0), (75, 25), (50, 50), (25, 75)))
    return round(f(n, n), 9)
check(soup, soup_b, lambda: [ri(0, 400)])
P(808, "soupServings", [["n", "number"]], "number",
"""Two pots, A and B, each start with `n` ml of soup. Each turn one of four servings is picked uniformly at random (probability 0.25 each): take 100 ml from A; take 75 ml from A and 25 ml from B; take 50 ml from each; take 25 ml from A and 75 ml from B. If a pot holds less than a serving asks for, you take all that is left in it. The process stops as soon as at least one pot is empty.

Return the probability that A becomes empty strictly before B, plus half the probability that both become empty on the same turn. Answers within 10⁻⁵ are accepted.

Constraints: 0 ≤ n ≤ 5000.""", soup,
 [[50], [100], [0], [1], [25], [26], [240], [800], [1234], [3000], [4999], [5000]], cmp="float")

def new21(n, k, mx):
    if k == 0 or n >= k - 1 + mx: return 1.0
    dp = [0.0] * (n + 1); dp[0] = 1.0; w = 1.0; res = 0.0
    for i in range(1, n + 1):
        dp[i] = w / mx
        if i < k: w += dp[i]
        else: res += dp[i]
        if i - mx >= 0 and i - mx < k: w -= dp[i - mx]
    return round(res, 9)
def new21_b(n, k, mx):
    p = [0.0] * (k + mx + 1); p[0] = 1.0
    for i in range(k):
        for d in range(1, mx + 1): p[i + d] += p[i] / mx
    return round(sum(p[i] for i in range(k, min(n, k + mx - 1) + 1)), 9)
def g837():
    k = ri(0, 12); return [ri(k, 30), k, ri(1, 10)]
check(lambda *a: abs(new21(*a) - new21_b(*a)) < 1e-8, lambda *a: True, g837)
P(837, "new21Game", [["n", "number"], ["k", "number"], ["maxPts", "number"]], "number",
"""You start with 0 points. While your total is below `k`, you draw a number chosen uniformly at random from 1 to `maxPts` (each draw is independent) and add it to your total. Once the total reaches `k` or more you stop.

Return the probability that your final total is at most `n`. Answers within 10⁻⁵ are accepted.

Constraints: 0 ≤ k ≤ n ≤ 10⁴, 1 ≤ maxPts ≤ 10⁴.""", new21,
 [[10, 1, 10], [6, 1, 10], [21, 17, 10], [0, 0, 1], [5, 5, 1], [7, 6, 3], [100, 50, 60], [10000, 9000, 1500], [9999, 9999, 10000], [5000, 4000, 3]], cmp="float")

# ---------------- simple counting ----------------
def split1(nums):
    ones = [i for i, x in enumerate(nums) if x == 1]
    if not ones: return 0
    r = 1
    for a, b in zip(ones, ones[1:]): r = r * (b - a) % MOD
    return r
def split1_b(nums):
    n = len(nums); c = 0
    for mask in range(1 << (n - 1)):
        parts, s = [], 0
        for i in range(n):
            s += nums[i]
            if i == n - 1 or mask >> i & 1: parts.append(s); s = 0
        c += all(p == 1 for p in parts)
    return c
check(split1, split1_b, lambda: [arr(ri(1, 11), 0, 1)])
P(2750, "numberOfGoodSubarraySplits", [["nums", "number[]"]], "number",
"""`nums` contains only 0s and 1s. Count the ways to cut it into non-empty contiguous pieces so that every piece contains exactly one 1. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 8000, nums[i] is 0 or 1.""", split1,
 [[[0, 1, 0, 0, 1]], [[0, 1, 0]], [[0, 0, 0]], [[1]], [[1, 1, 1]], [[1, 0, 0, 0, 0, 1, 0, 1]]] + [[arr(ri(1, 200), 0, 1)] for _ in range(4)] + [[[R.choice([0, 0, 0, 1]) for _ in range(8000)]]])

def gridways(n, m, k, src, dst):
    sr, sc = src[0] == dst[0], src[1] == dst[1]
    v = [0] * 4  # 0 at dest, 1 same row only, 2 same col only, 3 neither
    v[(0 if sc else 1) if sr else (2 if sc else 3)] = 1
    for _ in range(k):
        a, b, c, d = v
        v = [(b + c) % MOD,
             (a * (m - 1) + b * (m - 2) + d) % MOD,
             (a * (n - 1) + c * (n - 2) + d) % MOD,
             (b * (n - 1) + c * (m - 1) + d * (n + m - 4)) % MOD]
    return v[0]
def gridways_b(n, m, k, src, dst):
    cur = {(src[0], src[1]): 1}
    for _ in range(k):
        nx = defaultdict(int)
        for (x, y), w in cur.items():
            for y2 in range(1, m + 1):
                if y2 != y: nx[(x, y2)] += w
            for x2 in range(1, n + 1):
                if x2 != x: nx[(x2, y)] += w
        cur = nx
    return cur.get((dst[0], dst[1]), 0) % MOD
def g2912():
    n, m = ri(2, 4), ri(2, 4)
    return [n, m, ri(1, 6), [ri(1, n), ri(1, m)], [ri(1, n), ri(1, m)]]
check(gridways, gridways_b, g2912)
P(2912, "numberOfWays", [["n", "number"], ["m", "number"], ["k", "number"], ["source", "number[]"], ["dest", "number[]"]], "number",
"""A grid has `n` rows and `m` columns, numbered from 1. A token starts at cell `source = [row, col]`. In one move the token jumps to any other cell in its current row or to any other cell in its current column (it must change cells).

Return the number of different sequences of exactly `k` moves that end on cell `dest`, modulo 10⁹ + 7.

Constraints: 2 ≤ n, m ≤ 10⁹, 1 ≤ k ≤ 10⁴, 1 ≤ source[0], dest[0] ≤ n, 1 ≤ source[1], dest[1] ≤ m.""", gridways,
 [[3, 2, 2, [1, 1], [2, 2]], [3, 4, 3, [1, 2], [2, 3]], [2, 2, 1, [1, 1], [1, 1]], [2, 2, 2, [1, 1], [1, 1]], [2, 3, 5, [2, 3], [2, 1]],
  [10**9, 10**9, 10**4, [1, 1], [10**9, 10**9]], [7, 10**9, 5000, [3, 5], [3, 5]], [123456, 2, 8000, [5, 1], [99, 1]], [50, 60, 1, [1, 1], [1, 60]]])

def leet(n, a=26):
    p = lambda b, e: pow(b, e, MOD) if e >= 0 else 0
    tot = p(a, n) - 2 * p(a - 1, n) - (p(a - 1, n) + n * p(a - 1, n - 1)) \
        + p(a - 2, n) + 2 * (p(a - 2, n) + n * p(a - 2, n - 1)) - (p(a - 3, n) + n * p(a - 3, n - 1))
    return tot % MOD
def leet_b(n, a):
    c = 0
    for s in product(range(a), repeat=n):
        c += s.count(0) >= 1 and s.count(1) >= 2 and s.count(2) >= 1
    return c
check(leet, leet_b, lambda: [ri(1, 6), ri(3, 5)], n=60)
P(2930, "stringCount", [["n", "number"]], "number",
"""Count the strings of length `n` over lowercase English letters whose letters can be reordered so that `"leet"` appears as a contiguous substring. In other words, the string must contain at least one `l`, at least two `e`s and at least one `t`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁵.""", leet,
 [[4], [5], [3], [1], [6], [10], [100], [999], [54321], [10**5]])

def oddsub(nums):
    if all(x % 2 == 0 for x in nums): return 0
    return pow(2, len(nums) - 1, MOD)
def oddsub_b(nums):
    n = len(nums)
    return sum(sum(nums[i] for i in range(n) if m >> i & 1) % 2 for m in range(1 << n)) % MOD
check(oddsub, oddsub_b, lambda: [arr(ri(1, 10), 1, 6)])
P(3247, "subsequenceCount", [["nums", "number[]"]], "number",
"""Return how many subsequences of `nums` (chosen by index, so equal values at different positions give different subsequences) have an odd sum, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", oddsub,
 [[[1, 1, 1]], [[1, 2, 2]], [[2, 4]], [[7]], [[8]], [[2, 2, 2, 3]]] + [[arr(ri(1, 300), 1, 10**9)] for _ in range(3)] + [[arr(2000, 1, 10**9)], [[2 * x for x in arr(1000, 1, 10**8)]]])

# ---------------- subsequences ----------------
def spow(nums, k):
    a = sorted(nums); n = len(a)
    D = sorted({a[j] - a[i] for i in range(n) for j in range(i + 1, n)})
    def g(d):
        p = [bisect.bisect_right(a, a[i] - d) for i in range(n)]  # j < p[i] allowed
        cur = [1] * n
        for _ in range(k - 1):
            pre = [0]
            for x in cur: pre.append((pre[-1] + x) % MOD)
            cur = [pre[min(p[i], i)] for i in range(n)]
        return sum(cur) % MOD
    res, prev = 0, 0
    for d in D:
        res = (res + (d - prev) * g(d)) % MOD; prev = d
    return res
def spow_b(nums, k):
    s = 0
    for c in combinations(sorted(nums), k):
        s += min(c[i + 1] - c[i] for i in range(k - 1))
    return s % MOD
check(spow, spow_b, lambda: (lambda n: [arr(n, -20, 20), ri(2, n)])(ri(2, 9)))
P(3098, "sumOfPowers", [["nums", "number[]"], ["k", "number"]], "number",
"""The power of a group of numbers is the smallest absolute difference between any two of them. Over all subsequences of `nums` of length exactly `k` (chosen by index), add up their powers and return the sum modulo 10⁹ + 7.

Constraints: 2 ≤ k ≤ nums.length ≤ 30, −10⁸ ≤ nums[i] ≤ 10⁸.""", spow,
 [[[1, 2, 3, 4], 3], [[2, 2], 2], [[4, 3, -1], 2], [[5, 5, 5, 9], 3], [[1, 10**8], 2], [[-10**8, 0, 10**8], 3]]
 + [[arr(n, -10**8, 10**8), ri(2, n)] for n in (8, 15, 20)] + [[arr(30, -10**8, 10**8), 5], [arr(30, -50, 50), 3]])

def consec(nums):
    ci, si, cd, sd = defaultdict(int), defaultdict(int), defaultdict(int), defaultdict(int)
    tot = 0
    for x in nums:
        c = 1 + ci[x - 1]; s = si[x - 1] + c * x
        ci[x] = (ci[x] + c) % MOD; si[x] = (si[x] + s) % MOD; tot += s
        c = 1 + cd[x + 1]; s = sd[x + 1] + c * x
        cd[x] = (cd[x] + c) % MOD; sd[x] = (sd[x] + s) % MOD; tot += s
        tot -= x
    return tot % MOD
def consec_b(nums):
    n = len(nums); t = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        dif = {s[i + 1] - s[i] for i in range(len(s) - 1)}
        if len(s) == 1 or dif == {1} or dif == {-1}: t += sum(s)
    return t % MOD
check(consec, consec_b, lambda: [arr(ri(1, 11), 1, 5)])
P(3299, "getSum", [["nums", "number[]"]], "number",
"""Call an array consecutive if every element is exactly 1 more than the one before it, or every element is exactly 1 less than the one before it. An array with a single element is consecutive.

Over all non-empty subsequences of `nums` (chosen by index) that are consecutive, add up the sums of their elements. Return the total modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 6000, 1 ≤ nums[i] ≤ 10⁵.""", consec,
 [[[1, 2]], [[1, 4, 2, 3]], [[3, 2, 1, 2, 3]], [[5]], [[7, 7, 7]], [[1, 3, 5]]] + [[arr(ri(1, 200), 1, 10)] for _ in range(3)] + [[arr(6000, 1, 30)], [arr(3000, 1, 10**5)]])

def mmsum(nums, k):
    a = sorted(nums); n = len(a)
    f = [1] * (n + 1)
    for i in range(1, n + 1): f[i] = f[i - 1] * i % MOD
    inv = [1] * (n + 1); inv[n] = pow(f[n], MOD - 2, MOD)
    for i in range(n, 0, -1): inv[i - 1] = inv[i] * i % MOD
    cm = lambda x, y: f[x] * inv[y] % MOD * inv[x - y] % MOD if 0 <= y <= x else 0
    S = [0] * n  # S[m] = sum_{j<k} C(m, j)
    S[0] = 1
    for m in range(n - 1): S[m + 1] = (2 * S[m] - cm(m, k - 1)) % MOD
    res = 0
    for i in range(n):
        res += a[i] * S[n - 1 - i] + a[i] * S[i]
    return res % MOD
def mmsum_b(nums, k):
    t = 0
    for r in range(1, k + 1):
        for c in combinations(nums, r): t += max(c) + min(c)
    return t % MOD
check(mmsum, mmsum_b, lambda: (lambda n: [arr(n, 0, 20), ri(1, n)])(ri(1, 9)))
P(3428, "minMaxSums", [["nums", "number[]"], ["k", "number"]], "number",
"""For every non-empty subsequence of `nums` (chosen by index) with at most `k` elements, take its largest element plus its smallest element. Return the total of these values modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 5000, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ min(70, nums.length).""", mmsum,
 [[[1, 2, 3], 2], [[5, 0, 6], 1], [[1, 1, 1], 2], [[0], 1], [[4, 9], 2]] + [[arr(n, 0, 10**9), ri(1, min(70, n))] for n in (10, 100, 500)] + [[arr(1500, 0, 10**9), 70], [arr(5000, 0, 5), 1]])

def magic(m, k, nums):
    n = len(nums)
    pw = [[pow(x, c, MOD) for c in range(m + 1)] for x in nums]
    dp = {(0, 0, 0): 1}  # used, carry, bits
    for i in range(n):
        nd = defaultdict(int)
        for (u, cr, b), w in dp.items():
            for c in range(m - u + 1):
                t = cr + c; nb = b + (t & 1)
                if nb > k: continue
                key = (u + c, t >> 1, nb)
                nd[key] = (nd[key] + w * C(m - u, c) % MOD * pw[i][c]) % MOD
        dp = nd
    return sum(w for (u, cr, b), w in dp.items() if u == m and b + bin(cr).count("1") == k) % MOD
def magic_b(m, k, nums):
    t = 0
    for seq in product(range(len(nums)), repeat=m):
        if bin(sum(1 << s for s in seq)).count("1") == k:
            p = 1
            for s in seq: p *= nums[s]
            t += p
    return t % MOD
check(magic, magic_b, lambda: (lambda m: [m, ri(1, m), arr(ri(1, 4), 1, 9)])(ri(1, 5)), n=120)
P(3539, "magicalSum", [["m", "number"], ["k", "number"], ["nums", "number[]"]], "number",
"""A sequence `seq` of `m` indices into `nums` (each index from 0 to `nums.length − 1`, repeats allowed, order matters) is magical if the number `2^seq[0] + 2^seq[1] + … + 2^seq[m−1]` has exactly `k` ones in binary. Its product is `nums[seq[0]] · nums[seq[1]] · … · nums[seq[m−1]]`.

Return the sum of the products of all magical sequences, modulo 10⁹ + 7.

Constraints: 1 ≤ k ≤ m ≤ 15, 1 ≤ nums.length ≤ 20, 1 ≤ nums[i] ≤ 10⁸.""", magic,
 [[5, 5, [1, 10, 100, 10000, 1000000]], [2, 2, [5, 4, 3, 2, 1]], [1, 1, [28]], [3, 1, [2, 3]], [4, 2, [1, 1, 1]], [15, 15, [7] * 3],
  [10, 3, arr(10, 1, 10**8)], [15, 4, arr(20, 1, 10**8)], [12, 7, arr(16, 1, 100)]])

# ---------------- binary arrays ----------------
def stable_dp(zero, one, limit):
    # z[i][j] / o[i][j]: arrays with i zeros, j ones ending in 0 / 1
    z = [[0] * (one + 1) for _ in range(zero + 1)]; o = [[0] * (one + 1) for _ in range(zero + 1)]
    for i in range(1, min(zero, limit) + 1): z[i][0] = 1
    for j in range(1, min(one, limit) + 1): o[0][j] = 1
    for i in range(1, zero + 1):
        for j in range(1, one + 1):
            v = z[i - 1][j] + o[i - 1][j]
            if i > limit: v -= o[i - limit - 1][j]
            z[i][j] = v % MOD
            v = o[i][j - 1] + z[i][j - 1]
            if j > limit: v -= z[i][j - limit - 1]
            o[i][j] = v % MOD
    return (z[zero][one] + o[zero][one]) % MOD
def stable_comb(zero, one, limit):
    N = zero + one + 2
    f = [1] * (N + 1)
    for i in range(1, N + 1): f[i] = f[i - 1] * i % MOD
    iv = [1] * (N + 1); iv[N] = pow(f[N], MOD - 2, MOD)
    for i in range(N, 0, -1): iv[i - 1] = iv[i] * i % MOD
    cm = lambda x, y: f[x] * iv[y] % MOD * iv[x - y] % MOD if 0 <= y <= x else 0
    def parts(n, p):  # compositions of n into p parts, each in [1, limit]
        s = 0
        for t in range(0, min(p, (n - p) // limit) + 1):
            term = cm(p, t) * cm(n - t * limit - 1, p - 1)
            s += -term if t & 1 else term
        return s % MOD
    P1 = [parts(one, b) if b else 0 for b in range(one + 2)]
    res = 0
    for a in range(1, zero + 1):
        pa = parts(zero, a)
        if not pa: continue
        for b, mul in ((a - 1, 1), (a, 2), (a + 1, 1)):
            if 1 <= b <= one: res += pa * P1[b] * mul
    return res % MOD
def stable_b(zero, one, limit):
    c = 0
    for pos in combinations(range(zero + one), one):
        s = ["0"] * (zero + one)
        for p in pos: s[p] = "1"
        s = "".join(s)
        c += "0" * (limit + 1) not in s and "1" * (limit + 1) not in s
    return c
g3129 = lambda: [ri(1, 6), ri(1, 6), ri(1, 7)]
check(stable_dp, stable_b, g3129)
check(stable_comb, stable_b, g3129)
check(stable_comb, stable_dp, lambda: [ri(1, 40), ri(1, 40), ri(1, 45)])
ST = """Build a binary array containing exactly `zero` zeros and exactly `one` ones, in which no more than `limit` equal values ever appear in a row (every contiguous piece longer than `limit` must contain both a 0 and a 1). Return how many such arrays exist, modulo 10⁹ + 7."""
P(3129, "numberOfStableArrays", [["zero", "number"], ["one", "number"], ["limit", "number"]], "number",
ST + "\n\nConstraints: 1 ≤ zero, one, limit ≤ 200.", stable_dp,
 [[1, 1, 2], [1, 2, 1], [3, 3, 2], [1, 1, 1], [5, 1, 1], [4, 4, 1], [10, 7, 3], [200, 200, 200], [200, 150, 7], [123, 199, 1], [180, 190, 13]])
P(3130, "numberOfStableArrays", [["zero", "number"], ["one", "number"], ["limit", "number"]], "number",
ST + "\n\nConstraints: 1 ≤ zero, one, limit ≤ 1000.", stable_comb,
 [[1, 1, 2], [1, 2, 1], [3, 3, 2], [1, 1, 1], [5, 1, 1], [4, 4, 1], [1000, 1000, 1000], [1000, 999, 1], [1000, 1000, 1], [777, 912, 3], [1000, 600, 40]])

def stair(k):
    t = 0
    for j in range(32):
        d = (1 << j) - k
        if 0 <= d <= j + 1: t += C(j + 1, d)
    return t
def stair_b(k):
    cnt = 0
    st = [(1, 0, False)]
    while st:
        p, j, down = st.pop()
        if p > k + 1: continue
        if p == k: cnt += 1
        if not down and p > 0: st.append((p - 1, j, True))
        st.append((p + (1 << j), j + 1, False))
    return cnt
check(stair, stair_b, lambda: [ri(0, 300)])
P(3154, "waysToReachStair", [["k", "number"]], "number",
"""Stairs are numbered 0, 1, 2, … without end. You start on stair 1 with a counter `jump = 0`. From stair `i` you may do either of these:

- step down to stair `i − 1`. This is not allowed from stair 0, and not allowed if your previous action was also a step down.
- jump up to stair `i + 2^jump`, after which `jump` increases by 1.

Return the number of different action sequences that end on stair `k`. A sequence may pass through stair `k` earlier and still count separately, so every time you are on stair `k` after some sequence of actions (including the empty sequence) counts as one way.

Constraints: 0 ≤ k ≤ 10⁹.""", stair,
 [[0], [1], [2], [3], [4], [6], [7], [8], [1023], [1024], [10**9], [536870911], [536870912]])

# ---------------- permutations ----------------
def inv_req(n, req):
    need = {e: c for e, c in req}
    M = max(c for _, c in req)
    dp = [1] + [0] * M
    if need.get(0, 0) != 0: return 0
    for i in range(1, n):
        pre = [0]
        for x in dp: pre.append((pre[-1] + x) % MOD)
        dp = [(pre[c + 1] - pre[max(0, c - i)]) % MOD for c in range(M + 1)]
        if i in need: dp = [x if c == need[i] else 0 for c, x in enumerate(dp)]
    return dp[need[n - 1]] % MOD
def inv_b(n, req):
    t = 0
    for p in permutations(range(n)):
        ok = True
        for e, c in req:
            if sum(p[a] > p[b] for a in range(e + 1) for b in range(a + 1, e + 1)) != c: ok = False; break
        t += ok
    return t
def g3193(n=None, cap=None):
    n = n or ri(1, 6)
    ends = R.sample(range(n - 1), ri(0, n - 1)) + [n - 1]
    return [n, [[e, ri(0, min(cap or 99, e * (e + 1) // 2))] for e in ends]]
check(inv_req, inv_b, g3193, n=150)
def g3193b(n):
    p = list(range(n)); R.shuffle(p); req = []
    for e in sorted(R.sample(range(n - 1), 6)) + [n - 1]:
        c = sum(1 for a in range(e + 1) for b in range(a + 1, e + 1) if p[a] > p[b])
        if c <= 400: req.append([e, c])
    if req[-1][0] != n - 1: req.append([n - 1, min(400, n * (n - 1) // 2)])
    return [n, req]
P(3193, "numberOfPermutations", [["n", "number"], ["requirements", "number[][]"]], "number",
"""Count the permutations `perm` of `[0, 1, …, n − 1]` that satisfy every requirement `[end, cnt]` in `requirements`: the prefix `perm[0..end]` must contain exactly `cnt` inversions. An inversion is a pair of indices `i < j` with `perm[i] > perm[j]`. Return the count modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 300, 1 ≤ requirements.length ≤ n, 0 ≤ end ≤ n − 1, 0 ≤ cnt ≤ 400, all `end` values are distinct, and some requirement has `end = n − 1`.""", inv_req,
 [[3, [[2, 2], [0, 0]]], [3, [[2, 2], [1, 1], [0, 0]]], [2, [[0, 0], [1, 0]]], [2, [[1, 1]]], [4, [[3, 6]]], [4, [[1, 1], [3, 0]]], [5, [[0, 1], [4, 3]]],
  g3193(8), g3193(12, 30), [300, [[299, 400]]], g3193b(300), g3193b(60), [300, [[0, 0], [299, 0]]]])

def balanced(num):
    cnt = [num.count(str(d)) for d in range(10)]
    n = len(num); S = sum(d * cnt[d] for d in range(10))
    if S % 2: return 0
    E, O, half = (n + 1) // 2, n // 2, S // 2
    f = [1] * (n + 1)
    for i in range(1, n + 1): f[i] = f[i - 1] * i % MOD
    iv = [pow(x, MOD - 2, MOD) for x in f]
    dp = [[0] * (half + 1) for _ in range(E + 1)]; dp[0][0] = 1
    for d in range(10):
        c = cnt[d]
        if not c: continue
        nd = [[0] * (half + 1) for _ in range(E + 1)]
        for e in range(E + 1):
            for s in range(half + 1):
                w = dp[e][s]
                if not w: continue
                for t in range(c + 1):
                    if e + t > E or s + d * t > half: break
                    nd[e + t][s + d * t] = (nd[e + t][s + d * t] + w * iv[t] * iv[c - t]) % MOD
        dp = nd
    return dp[E][half] * f[E] % MOD * f[O] % MOD
def balanced_b(num):
    return sum(1 for p in set(permutations(num)) if sum(int(x) for x in p[::2]) == sum(int(x) for x in p[1::2])) % MOD
check(balanced, balanced_b, lambda: [word(ri(2, 7), "0123459")])
P(3343, "countBalancedPermutations", [["num", "string"]], "number",
"""`num` is a string of digits. A string is balanced if the digits at even indices add up to the same total as the digits at odd indices. Return the number of distinct strings obtainable by rearranging the characters of `num` that are balanced, modulo 10⁹ + 7.

Constraints: 2 ≤ num.length ≤ 80, num consists of digits 0–9.""", balanced,
 [["123"], ["112"], ["12345"], ["00"], ["19"], ["1111"], [word(20, "0123456789")], [word(41, "0123456789")], ["9" * 40 + "0" * 40], [word(80, "0123456789")], [word(80, "13")]])

# ---------------- arrays with value constraints ----------------
def mono_dp(nums):
    n = len(nums); M = max(nums)
    dp = [1 if v <= nums[0] else 0 for v in range(M + 1)]
    for i in range(1, n):
        dlt = max(0, nums[i] - nums[i - 1])
        pre = list(accumulate(dp))
        dp = [pre[v - dlt] % MOD if dlt <= v <= nums[i] else 0 for v in range(M + 1)]
    return sum(dp) % MOD
def mono_cf(nums):
    # arr1[i] - (forced increments so far) is non-decreasing in [0, U], U = bound at the last index
    U = nums[-1] - sum(max(0, b - a) for a, b in zip(nums, nums[1:]))
    n = len(nums)
    if U < 0: return 0
    return math.comb(U + n, n) % MOD
def mono_b(nums):
    t = 0
    for a1 in product(*[range(x + 1) for x in nums]):
        a2 = [x - y for x, y in zip(nums, a1)]
        t += all(a1[i] <= a1[i + 1] and a2[i] >= a2[i + 1] for i in range(len(nums) - 1))
    return t
gm = lambda: [arr(ri(1, 5), 1, 6)]
check(mono_dp, mono_b, gm); check(mono_cf, mono_b, gm)
check(mono_cf, mono_dp, lambda: [arr(ri(1, 60), 1, 50)])
MT = """Given an array of positive integers `nums` of length `n`, count pairs of arrays `(arr1, arr2)` of length `n` of non-negative integers such that `arr1` is non-decreasing, `arr2` is non-increasing, and `arr1[i] + arr2[i] == nums[i]` for every `i`. Return the count modulo 10⁹ + 7."""
P(3250, "countOfPairs", [["nums", "number[]"]], "number", MT + "\n\nConstraints: 1 ≤ n ≤ 2000, 1 ≤ nums[i] ≤ 50.", mono_dp,
 [[[2, 3, 2]], [[5, 5, 5, 5]], [[1, 5]], [[1]], [[50]], [[3, 1, 3]]] + [[arr(ri(1, 30), 1, 50)] for _ in range(3)] + [[sorted(arr(2000, 1, 50), reverse=True)], [arr(2000, 45, 50)]])
P(3251, "countOfPairs", [["nums", "number[]"]], "number", MT + "\n\nConstraints: 1 ≤ n ≤ 2000, 1 ≤ nums[i] ≤ 1000.", mono_cf,
 [[[2, 3, 2]], [[5, 5, 5, 5]], [[1, 5]], [[1]], [[1000]], [[3, 1, 3]]] + [[arr(ri(1, 30), 1, 1000)] for _ in range(3)] + [[sorted(arr(2000, 1, 1000), reverse=True)], [arr(2000, 990, 1000)], [[1000] * 2000]])

def event(n, x, y):
    f = [1] + [0] * x  # f[j]: assignments of first i performers using exactly j stages, times y^j
    for _ in range(n):
        g = [0] * (x + 1)
        for j in range(1, x + 1):
            g[j] = (f[j] * j + f[j - 1] * (x - j + 1) * y) % MOD
        f = g
    return sum(f) % MOD
def event_b(n, x, y):
    return sum(y ** len(set(a)) for a in product(range(x), repeat=n)) % MOD
check(event, event_b, lambda: [ri(1, 5), ri(1, 4), ri(1, 4)])
P(3317, "numberOfWays", [["n", "number"], ["x", "number"], ["y", "number"]], "number",
"""An event has `n` performers and `x` stages. Each performer is assigned to one of the stages; stages may be left empty. After the show, every stage that has at least one performer receives a score from 1 to `y`.

Two ways are different if some performer is on a different stage or some non-empty stage gets a different score. Return the number of different ways, modulo 10⁹ + 7.

Constraints: 1 ≤ n, x, y ≤ 500.""", event,
 [[1, 2, 3], [5, 2, 1], [3, 3, 4], [1, 1, 1], [4, 1, 500], [1, 500, 1], [10, 10, 10], [200, 50, 7], [500, 500, 500], [300, 400, 123]])

def typed(word, k):
    g = [len(list(v)) for _, v in itertools_groupby(word)]
    tot = 1
    for L in g: tot = tot * L % MOD
    if len(g) >= k: return tot
    lim = k - len(g)  # count choices with sum of (c-1) < lim
    dp = [1] + [0] * (lim - 1)
    for L in g:
        pre = list(accumulate(dp, lambda a, b: (a + b) % MOD))
        dp = [(pre[s] - (pre[s - L] if s >= L else 0)) % MOD for s in range(lim)]
    return (tot - sum(dp)) % MOD
def typed_b(word, k):
    g = [len(list(v)) for _, v in itertools_groupby(word)]
    return sum(1 for c in product(*[range(1, L + 1) for L in g]) if sum(c) >= k) % MOD
check(typed, typed_b, lambda: (lambda w: [w, ri(1, len(w) + 1 if len(w) < 9 else 9)])(word(ri(1, 9), "ab")))
P(3333, "possibleStringCount", [["word", "string"], ["k", "number"]], "number",
"""Someone tried to type a string, but a sticky keyboard may have repeated characters: each character they meant to type may have appeared one or more times in a row. The text shown on screen is `word`. You also know the intended string had length at least `k`.

Return how many different intended strings are possible, modulo 10⁹ + 7.

Constraints: 1 ≤ word.length ≤ 5000, word consists of lowercase English letters, 1 ≤ k ≤ 500.""", typed,
 [["aabbccdd", 7], ["aabbccdd", 8], ["aaabbb", 3], ["a", 1], ["abc", 3], ["abc", 4], ["zzzzz", 1], [word(500, "ab"), 300],
  [word(5000, "aab"), 500], ["".join(c * ri(1, 40) for c in "abababababab" * 3), 200], [word(5000, "ab"), 1]])

def keven(n, m, k):
    e, o = m // 2, m - m // 2
    E = [0] * (k + 2); O = [0] * (k + 2); E[0], O[0] = e, o  # by last parity
    for _ in range(n - 1):
        nE = [0] * (k + 2); nO = [0] * (k + 2)
        for j in range(k + 1):
            if E[j]:
                nE[j + 1] = (nE[j + 1] + E[j] * e) % MOD; nO[j] = (nO[j] + E[j] * o) % MOD
            if O[j]:
                nE[j] = (nE[j] + O[j] * e) % MOD; nO[j] = (nO[j] + O[j] * o) % MOD
        E, O = nE, nO
    return (E[k] + O[k]) % MOD
def keven_b(n, m, k):
    return sum(1 for a in product(range(1, m + 1), repeat=n) if sum((a[i] * a[i + 1] - a[i] - a[i + 1]) % 2 == 0 for i in range(n - 1)) == k)
check(keven, keven_b, lambda: (lambda n: [n, ri(1, 4), ri(0, n - 1)])(ri(1, 6)))
P(3339, "countOfArrays", [["n", "number"], ["m", "number"], ["k", "number"]], "number",
"""Count arrays `arr` of length `n` with every element between 1 and `m` (inclusive) that have exactly `k` indices `i` (with `0 ≤ i < n − 1`) for which `arr[i] * arr[i + 1] − arr[i] − arr[i + 1]` is even. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 500, 1 ≤ m ≤ 1000, 0 ≤ k ≤ n − 1.""", keven,
 [[3, 4, 2], [5, 1, 0], [7, 7, 5], [1, 5, 0], [2, 1, 0], [4, 2, 3], [10, 3, 0], [500, 1000, 250], [500, 999, 0], [300, 2, 299], [400, 17, 100]])

# ---------------- zigzag ----------------
def zz1(n, l, r):
    m = r - l + 1
    up = list(range(m))  # length 2, ends at v with previous smaller
    for _ in range(n - 2):
        dn = up[::-1]
        pre = list(accumulate(dn))
        up = [(pre[v - 1] if v else 0) % MOD for v in range(m)]
    return 2 * sum(up) % MOD
def zz_b(n, l, r):
    t = 0
    for a in product(range(l, r + 1), repeat=n):
        ok = all(a[i] != a[i + 1] for i in range(n - 1)) and all((a[i] < a[i + 1]) != (a[i + 1] < a[i + 2]) for i in range(n - 2))
        t += ok
    return t
gz = lambda: (lambda l: [ri(3, 6), l, ri(l + 1, l + 4)])(ri(1, 5))
check(zz1, zz_b, gz, n=80)
def zz2(n, l, r):
    m = r - l + 1
    # up'[v] = sum_{w > m-1-v} up[w]
    M = [[1 if w > m - 1 - v else 0 for w in range(m)] for v in range(m)]
    def mul(A, B):
        Bt = list(zip(*B))
        return [[sum(a * b for a, b in zip(row, col)) % MOD for col in Bt] for row in A]
    res = None; e = n - 2
    while e:
        if e & 1: res = M if res is None else mul(res, M)
        M = mul(M, M); e >>= 1
    up = list(range(m))
    if res is not None: up = [sum(res[v][w] * up[w] for w in range(m)) % MOD for v in range(m)]
    return 2 * sum(up) % MOD
check(zz2, zz_b, gz, n=80)
check(zz2, zz1, lambda: (lambda l: [ri(3, 60), l, ri(l + 1, 20)])(ri(1, 19)))
ZT = """Count arrays of length `n` in which every element is an integer between `l` and `r` (inclusive), no two neighbouring elements are equal, and no three consecutive elements are strictly increasing or strictly decreasing (so the array alternates between going up and going down). Return the count modulo 10⁹ + 7."""
P(3699, "zigZagArrays", [["n", "number"], ["l", "number"], ["r", "number"]], "number", ZT + "\n\nConstraints: 3 ≤ n ≤ 500, 1 ≤ l < r ≤ 500.", zz1,
 [[3, 4, 5], [3, 1, 3], [4, 1, 3], [3, 1, 2], [10, 1, 2], [5, 7, 10], [50, 3, 40], [500, 1, 500], [499, 250, 500], [300, 100, 400]])
P(3700, "zigZagArrays", [["n", "number"], ["l", "number"], ["r", "number"]], "number", ZT + "\n\nConstraints: 3 ≤ n ≤ 10⁹, 1 ≤ l < r ≤ 20.", zz2,
 [[3, 4, 5], [3, 1, 3], [4, 1, 3], [3, 1, 2], [10**9, 1, 2], [5, 7, 10], [100, 3, 15], [10**9, 1, 20], [999999937, 5, 19], [123456, 2, 20]])

dump(__file__)

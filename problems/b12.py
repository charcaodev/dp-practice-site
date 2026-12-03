from pk import *

# ---------------- 3291 / 3292: valid strings forming target ----------------
def zfun(s):
    n = len(s); z = [0] * n; l = r = 0
    for i in range(1, n):
        if i < r: z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]: z[i] += 1
        if i + z[i] > r: l, r = i, i + z[i]
    return z

def minvalid(words, target):
    n = len(target); L = [0] * n
    for w in words:
        z = zfun(w + "\x00" + target); off = len(w) + 1
        for i in range(n):
            if z[off + i] > L[i]: L[i] = z[off + i]
    jumps = cur = far = 0
    for i in range(n):
        far = max(far, i + L[i])
        if i == cur:
            if far <= i: return -1
            jumps += 1; cur = far
            if cur >= n: break
    return jumps

def minvalid_b(words, target):
    pre = {w[:j] for w in words for j in range(1, len(w) + 1)}
    n = len(target); INF = 10**9; dp = [INF] * (n + 1); dp[0] = 0
    for i in range(n):
        if dp[i] == INF: continue
        for j in range(i + 1, n + 1):
            if target[i:j] in pre: dp[j] = min(dp[j], dp[i] + 1)
    return dp[n] if dp[n] < INF else -1
check(minvalid, minvalid_b, lambda: [[word(ri(1, 5), "ab") for _ in range(ri(1, 4))], word(ri(1, 10), "abc")])
check(minvalid, minvalid_b, lambda: [[word(ri(1, 5), "ab") for _ in range(ri(1, 4))], word(ri(1, 10), "ab")])

def vcase(nw, wl, tl, abc="ab", bad=False):
    ws = [word(ri(1, wl), abc) for _ in range(nw)]
    t = ""
    while len(t) < tl:
        w = R.choice(ws); t += w[:ri(1, len(w))]
    t = t[:tl]
    if bad:
        i = ri(0, tl - 1); t = t[:i] + "z" + t[i + 1:]
    return [ws, t]

TXT_VALID = """A string is *valid* if it is a non-empty prefix of at least one string in `words`. Return the fewest valid strings whose concatenation equals `target` exactly, or `-1` if `target` cannot be built this way.

Constraints: """
P(3291, "minValidStrings", [["words", "string[]"], ["target", "string"]], "number",
TXT_VALID + "1 ≤ words.length ≤ 20, 1 ≤ words[i].length ≤ 1000, 1 ≤ target.length ≤ 1000, all strings use lowercase English letters.", minvalid,
 [[["abc", "aaaaa", "bcdef"], "aabcdabc"], [["abababab", "ab"], "ababaababa"], [["abcdef"], "xyz"],
  [["a"], "a"], [["a"], "aaaa"], [["ab", "ba"], "abba"]] +
 [vcase(ri(1, 6), 30, ri(1, 200)) for _ in range(3)] + [vcase(4, 20, 300, bad=True)] +
 [vcase(8, 1000, 1000), vcase(20, 50, 1000, "abc"), [["a" * 1000], "a" * 1000]])

P(3292, "minValidStrings", [["words", "string[]"], ["target", "string"]], "number",
TXT_VALID + "1 ≤ words.length ≤ 10, 1 ≤ words[i].length ≤ 5000, 1 ≤ target.length ≤ 5000, all strings use lowercase English letters.", minvalid,
 [[["abab", "bab"], "ababbab"], [["xyz"], "xyzxx"], [["abc"], "abd"],
  [["z"], "z"], [["ab", "ba"], "aba"], [["aaa"], "aaaaaaaa"]] +
 [vcase(ri(1, 5), 40, ri(1, 300)) for _ in range(3)] + [vcase(3, 100, 2000, bad=True)] +
 [vcase(3, 3000, 5000), vcase(6, 300, 5000, "abc")])

# ---------------- 3500: min cost to divide array ----------------
def divcost(nums, cost, k):
    n = len(nums); pn = list(accumulate(nums, initial=0)); pc = list(accumulate(cost, initial=0)); tot = pc[n]
    dp = [0] * (n + 1)
    for l in range(n - 1, -1, -1):
        best = None; base = k * (tot - pc[l])
        for r in range(l, n):
            v = pn[r + 1] * (pc[r + 1] - pc[l]) + dp[r + 1]
            if best is None or v < best: best = v
        dp[l] = best + base
    return dp[0]

def divcost_b(nums, cost, k):
    n = len(nums); best = None
    for m in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if m >> i & 1] + [n]; s = 0; l = 0
        for idx, r in enumerate(cuts, 1):
            s += (sum(nums[:r]) + k * idx) * sum(cost[l:r]); l = r
        best = s if best is None else min(best, s)
    return best
def _dc():
    n = ri(1, 8); return [arr(n, 1, 9), arr(n, 1, 9), ri(1, 9)]
check(divcost, divcost_b, _dc)
def _dcb(n): return [arr(n, 1, 1000), arr(n, 1, 1000), ri(1, 1000)]
P(3500, "minimumCost", [["nums", "number[]"], ["cost", "number[]"], ["k", "number"]], "number",
"""Arrays `nums` and `cost` have the same length. Split the array positions into consecutive non-empty blocks. If the `i`-th block (counting from 1) covers positions `l..r`, it costs `(nums[0] + nums[1] + ... + nums[r] + k · i) · (cost[l] + cost[l+1] + ... + cost[r])`. Note the first factor sums `nums` from the very start of the array, not from `l`.

Return the smallest possible total cost of all blocks.

Constraints: 1 ≤ nums.length ≤ 1000, cost.length = nums.length, 1 ≤ nums[i], cost[i] ≤ 1000, 1 ≤ k ≤ 1000.""", divcost,
 [[[3, 1, 4], [4, 6, 6], 1], [[4, 8, 5, 1, 14, 2, 2, 12, 1], [7, 2, 8, 4, 2, 2, 1, 1, 2], 7], [[5], [3], 2],
  [[1, 1], [1, 1], 1], [[1000, 1000], [1000, 1000], 1000]] + [_dcb(ri(1, 50)) for _ in range(4)] + [_dcb(700)])

# ---------------- 3505: k windows of size x made equal ----------------
def wincost(nums, x):
    n = len(nums); s = sorted(nums[:x]); res = []
    h = x // 2
    for i in range(n - x + 1):
        if i:
            del s[bisect.bisect_left(s, nums[i - 1])]; bisect.insort(s, nums[i + x - 1])
        med = s[h]
        res.append(sum(med - v for v in s[:h]) + sum(v - med for v in s[h:]))
    return res

def keq(nums, x, k):
    n = len(nums); c = wincost(nums, x); INF = float("inf")
    prev = [0] * (n + 1)
    for _ in range(k):
        cur = [INF] * (n + 1)
        for i in range(x, n + 1):
            cur[i] = min(cur[i - 1], prev[i - x] + c[i - x])
        prev = cur
    return prev[n]

def keq_b(nums, x, k):
    n = len(nums)
    def cst(i): return min(sum(abs(v - t) for v in nums[i:i + x]) for t in nums[i:i + x])
    @lru_cache(None)
    def go(i, k):
        if k == 0: return 0
        if n - i < k * x: return float("inf")
        return min(go(i + 1, k), cst(i) + go(i + x, k - 1))
    return go(0, k)
def _ke():
    n = ri(1, 9); x = ri(1, n); k = ri(1, n // x); return [arr(n, -5, 5), x, k]
check(keq, keq_b, _ke)
def _keb(n, x, k): return [arr(n, -10**6, 10**6), x, k]
P(3505, "minOperations", [["nums", "number[]"], ["x", "number"], ["k", "number"]], "number",
"""In one operation you may add 1 to or subtract 1 from any element of `nums`. Return the fewest operations needed so that `nums` contains at least `k` non-overlapping subarrays, each of length exactly `x`, in which all elements are equal.

Constraints: 2 ≤ nums.length ≤ 1200, −10⁶ ≤ nums[i] ≤ 10⁶, 2 ≤ x ≤ nums.length, 1 ≤ k ≤ 15, k · x ≤ nums.length.""", keq,
 [[[5, -2, 1, 3, 7, 3, 6, 4, -1], 3, 2], [[9, -2, -2, -2, 1, 5], 2, 2], [[1, 10], 2, 1],
  [[4, 4, 4, 4], 2, 2], [[1, 100, 1, 100], 2, 1], [[0, 5], 2, 1]] +
 [_keb(n, x, k) for n, x, k in [(30, 3, 5), (50, 7, 4), (100, 2, 15), (12, 6, 2)]] +
 [_keb(1200, 40, 15), _keb(1200, 2, 15)])

# ---------------- 3538: merge signs ----------------
def travel(l, n, k, position, time):
    pt = list(accumulate(time, initial=0)); INF = float("inf")
    # dp[(j, p)] -> list over removed count
    dp = {(0, -1): [INF] * (k + 1)}; dp[(0, -1)][0] = 0
    best = INF
    for j in range(n):
        for p in range(-1, j):
            st = dp.get((j, p))
            if st is None: continue
            rate = pt[j + 1] - pt[p + 1]
            for c in range(k + 1):
                if st[c] == INF: continue
                if j == n - 1:
                    if c == k: best = min(best, st[c])
                    continue
                for j2 in range(j + 1, min(n, j + 2 + k - c)):
                    c2 = c + j2 - j - 1
                    v = st[c] + (position[j2] - position[j]) * rate
                    t = dp.setdefault((j2, j), [INF] * (k + 1))
                    if v < t[c2]: t[c2] = v
    return best

def travel_b(l, n, k, position, time):
    best = None
    for rem in combinations(range(1, n - 1), k):
        pos = position[:]; tm = time[:]; order = list(rem); R.shuffle(order)
        idx = list(range(n))
        for r in order:
            i = idx.index(r); tm[i + 1] += tm[i]
            del idx[i]; del pos[i]; del tm[i]
        s = sum((pos[i + 1] - pos[i]) * tm[i] for i in range(len(pos) - 1))
        best = s if best is None else min(best, s)
    return best
def _tr(n, k, l, tmax=10):
    pos = sorted(R.sample(range(1, l), n - 2)); return [l, n, k, [0] + pos + [l], arr(n, 1, tmax)]
def _trg():
    n = ri(2, 8); l = ri(n - 1, 20); return _tr(n, ri(0, n - 2), l)
check(travel, travel_b, _trg)
P(3538, "minTravelTime", [["l", "number"], ["n", "number"], ["k", "number"], ["position", "number[]"], ["time", "number[]"]], "number",
"""A road of length `l` km has `n` signs at strictly increasing positions `position[0] = 0 < ... < position[n−1] = l`. Sign `i` carries a value `time[i]`: driving from sign `i` to the next sign takes `time[i]` minutes per km.

A *merge* picks a sign that is neither the first nor the last remaining sign, removes it, and adds its `time` value to the next remaining sign's `time`. You must perform exactly `k` merges. Return the smallest possible total travel time from position 0 to position `l` afterwards.

Constraints: 1 ≤ l ≤ 10⁵, 2 ≤ n ≤ min(l + 1, 50), 0 ≤ k ≤ min(n − 2, 10), position[0] = 0, position[n−1] = l, positions strictly increase, 1 ≤ time[i] ≤ 100.""", travel,
 [[10, 4, 1, [0, 3, 8, 10], [5, 8, 3, 6]], [5, 5, 1, [0, 1, 2, 3, 5], [8, 3, 9, 3, 3]], [7, 2, 0, [0, 7], [4, 9]],
  [3, 3, 1, [0, 1, 3], [1, 100, 1]], [6, 4, 2, [0, 2, 4, 6], [1, 1, 1, 1]]] +
 [_tr(ri(5, 15), ri(0, 3), 100, 100) for _ in range(3)] +
 [_tr(50, 10, 100000, 100), _tr(50, 5, 1000, 100), _tr(30, 10, 60, 100)])

# ---------------- 3578: partitions with max-min <= k ----------------
def cpart(nums, k):
    n = len(nums); dp = [0] * (n + 1); dp[0] = 1; ps = [1] + [0] * n
    mx = deque(); mn = deque(); l = 0
    for i, v in enumerate(nums):
        while mx and nums[mx[-1]] <= v: mx.pop()
        mx.append(i)
        while mn and nums[mn[-1]] >= v: mn.pop()
        mn.append(i)
        while nums[mx[0]] - nums[mn[0]] > k:
            l += 1
            if mx[0] < l: mx.popleft()
            if mn[0] < l: mn.popleft()
        dp[i + 1] = (ps[i] - (ps[l - 1] if l else 0)) % MOD
        ps[i + 1] = (ps[i] + dp[i + 1]) % MOD
    return dp[n]

def cpart_b(nums, k):
    n = len(nums); c = 0
    for m in range(1 << (n - 1)):
        cuts = [0] + [i + 1 for i in range(n - 1) if m >> i & 1] + [n]
        if all(max(nums[a:b]) - min(nums[a:b]) <= k for a, b in zip(cuts, cuts[1:])): c += 1
    return c % MOD
check(cpart, cpart_b, lambda: [arr(ri(2, 10), 0, 9), ri(0, 9)])
P(3578, "countPartitions", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the ways to cut `nums` into one or more consecutive non-empty segments such that, in every segment, the largest element minus the smallest element is at most `k`. Return the count modulo 10⁹ + 7.

Constraints: 2 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶, 0 ≤ k ≤ 10⁶.""", cpart,
 [[[9, 4, 1, 3, 7], 4], [[3, 3, 4], 0], [[1, 2, 3], 5], [[5, 5], 0], [[1, 10], 3], [[7, 7, 7, 7, 7, 7], 0]] +
 [[arr(ri(2, 200), 1, 50), ri(0, 30)] for _ in range(3)] +
 [[[1] * 3000, 0], [arr(1500, 1, 10**6), 3 * 10**5], [arr(3000, 1, 100), 60]])

# ---------------- 3599: partition minimizing max XOR ----------------
def minxor(nums, k):
    n = len(nums); px = list(accumulate(nums, lambda a, b: a ^ b, initial=0)); INF = float("inf")
    prev = [INF] * (n + 1); prev[0] = 0
    for _ in range(k):
        cur = [INF] * (n + 1)
        for i in range(1, n + 1):
            pi = px[i]; b = INF
            for j in range(i):
                if prev[j] < b:
                    v = pi ^ px[j]
                    w = prev[j] if prev[j] > v else v
                    if w < b: b = w
            cur[i] = b
        prev = cur
    return prev[n]

def minxor_b(nums, k):
    n = len(nums); best = None
    for cs in combinations(range(1, n), k - 1):
        cuts = [0, *cs, n]
        v = max(reduce(lambda a, b: a ^ b, nums[a:b]) for a, b in zip(cuts, cuts[1:]))
        best = v if best is None else min(best, v)
    return best
def _mx():
    n = ri(1, 8); return [arr(n, 1, 15), ri(1, n)]
check(minxor, minxor_b, _mx)
P(3599, "minXor", [["nums", "number[]"], ["k", "number"]], "number",
"""Split `nums` into exactly `k` consecutive non-empty subarrays. For each subarray take the bitwise XOR of its elements, and let the split's value be the largest of these XORs. Return the smallest possible value.

Constraints: 1 ≤ k ≤ nums.length ≤ 120, 1 ≤ nums[i] ≤ 10⁹.""", minxor,
 [[[1, 2, 3], 2], [[2, 3, 3, 2], 3], [[1, 1, 2, 3, 1], 2], [[5], 1], [[4, 4, 4], 3], [[7, 1, 6], 1]] +
 [[arr(n, 1, 10**9), ri(1, n)] for n in [10, 25, 40]] + [[arr(120, 1, 10**9), 5], [arr(120, 1, 63), 30]])

# ---------------- 3638: balanced shipments ----------------
def ships(weight):
    c = 0; mx = 0
    for w in weight:
        if w < mx: c += 1; mx = 0
        else: mx = w
    return c

def ships_b(weight):
    n = len(weight); dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        for j in range(i - 1):
            if weight[i - 1] < max(weight[j:i]): dp[i] = max(dp[i], dp[j] + 1)
    return dp[n]
check(ships, ships_b, lambda: [arr(ri(1, 10), 1, 6)])
P(3638, "maxBalancedShipments", [["weight", "number[]"]], "number",
"""Parcels stand in a line with weights `weight`. A *shipment* is a run of consecutive parcels, and it is *balanced* if its last parcel weighs strictly less than the heaviest parcel in the shipment. Choose any number of non-overlapping balanced shipments (parcels may be left unshipped). Return the largest number of shipments you can choose.

Constraints: 1 ≤ weight.length ≤ 3000, 1 ≤ weight[i] ≤ 10⁴.""", ships,
 [[[2, 5, 1, 4, 3]], [[4, 4]], [[3, 1, 2, 1]], [[1]], [[1, 2, 3, 4, 5]], [[5, 4, 3, 2, 1]]] +
 [[arr(ri(1, 50), 1, 10)] for _ in range(3)] + [[arr(3000, 1, 10**4)], [list(range(1, 3001))]])

# ---------------- 3654: delete subarrays with sum divisible by k ----------------
def mindel(nums, k):
    best = {0: 0}; d = 0; p = 0
    for v in nums:
        p = (p + v) % k
        d = d + v
        if p in best: d = min(d, best[p])
        best[p] = min(best.get(p, d), d)
    return d

def mindel_b(nums, k):
    seen = {tuple(nums)}; st = [tuple(nums)]
    while st:
        a = st.pop()
        for i in range(len(a)):
            s = 0
            for j in range(i, len(a)):
                s += a[j]
                if s % k == 0:
                    b = a[:i] + a[j + 1:]
                    if b not in seen: seen.add(b); st.append(b)
    return min(sum(a) for a in seen)
check(mindel, mindel_b, lambda: [arr(ri(1, 7), 1, 9), ri(1, 6)])
P(3654, "minArraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""You may repeatedly pick a non-empty run of consecutive elements of `nums` whose sum is divisible by `k` and delete it; the remaining parts then join up. Return the smallest possible sum of the elements that remain (an empty array has sum 0).

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ 10⁵.""", mindel,
 [[[1, 1, 1], 2], [[3, 1, 4, 1, 5], 3], [[2, 4, 2], 5], [[7], 7], [[5, 5, 5], 1], [[1, 2, 1, 2], 4]] +
 [[arr(ri(1, 60), 1, 20), ri(1, 15)] for _ in range(3)] + [[arr(2500, 1, 10**6), 99991], [arr(3000, 1, 100), 37]])

# ---------------- 3573: stocks V (long or short) ----------------
def stock5(prices, k):
    NEG = float("-inf")
    f = [[0, NEG, NEG] for _ in range(k + 1)]
    for p in prices:
        for j in range(k, 0, -1):
            a = f[j]
            a[0] = max(a[0], a[1] + p, a[2] - p)
            b = f[j - 1][0]
            if b - p > a[1]: a[1] = b - p
            if b + p > a[2]: a[2] = b + p
    return max(r[0] for r in f)

def stock5_b(prices, k):
    n = len(prices)
    @lru_cache(None)
    def go(i, k, st, at):
        if i == n: return 0 if st == 0 else float("-inf")
        p = prices[i]; r = go(i + 1, k, st, at)
        if st == 0 and k > 0:
            r = max(r, go(i + 1, k - 1, 1, p), go(i + 1, k - 1, 2, p))
        elif st == 1: r = max(r, p - at + go(i + 1, k, 0, 0))
        elif st == 2: r = max(r, at - p + go(i + 1, k, 0, 0))
        return r
    return go(0, k, 0, 0)
check(stock5, stock5_b, lambda: [arr(ri(2, 9), 1, 12), ri(1, 4)])

# ---------------- 3743: cyclic partition score ----------------
def cyc(nums, k):
    n = len(nums); m = nums.index(max(nums))
    return max(stock5(nums[m:] + nums[:m], k), stock5(nums[m + 1:] + nums[:m + 1], k))

def cyc_b(nums, k):
    n = len(nums); best = 0
    for c in range(1, min(k, n) + 1):
        for cs in combinations(range(n), c):
            s = 0
            for t in range(c):
                a, b = cs[t], cs[(t + 1) % c]
                seg = [nums[(a + i) % n] for i in range(((b - a - 1) % n) + 1)]
                s += max(seg) - min(seg)
            best = max(best, s)
    return best
check(cyc, cyc_b, lambda: [arr(ri(1, 8), 1, 12), ri(1, 5)])
P(3743, "maximumScore", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a cyclic array: its last element is followed by its first. Cut it into at most `k` non-empty pieces, where each piece is a run of consecutive elements that may wrap around from the end to the start, and every element belongs to exactly one piece. A piece scores its largest element minus its smallest element. Return the largest possible total score.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ nums.length.""", cyc,
 [[[1, 2, 3, 3], 2], [[1, 2, 3, 3], 1], [[3, 1, 4, 1, 5, 9], 3], [[7], 1], [[5, 5, 5], 3], [[1, 9, 1, 9], 2]] +
 [[arr(n, 1, 10**9), ri(1, n)] for n in [10, 40, 100]] + [[arr(1000, 1, 10**9), 60], [arr(600, 1, 50), 200]])

# ---------------- 3811: alternating XOR partitions ----------------
def altx(nums, target1, target2):
    c1 = defaultdict(int); c2 = defaultdict(int); c1[0] = 1; x = 0; a = b = 0
    for v in nums:
        x ^= v
        a = c1.get(x ^ target1, 0); b = c2.get(x ^ target2, 0)
        c2[x] = (c2[x] + a) % MOD; c1[x] = (c1[x] + b) % MOD
    return (a + b) % MOD

def altx_b(nums, target1, target2):
    n = len(nums); c = 0
    for m in range(1 << (n - 1)):
        cuts = [0] + [i + 1 for i in range(n - 1) if m >> i & 1] + [n]
        ok = all(reduce(lambda p, q: p ^ q, nums[a:b]) == (target1 if t % 2 == 0 else target2)
                 for t, (a, b) in enumerate(zip(cuts, cuts[1:])))
        c += ok
    return c % MOD
check(altx, altx_b, lambda: [arr(ri(1, 10), 0, 3), ri(0, 3), ri(0, 3)])
P(3811, "alternatingXOR", [["nums", "number[]"], ["target1", "number"], ["target2", "number"]], "number",
"""Count the ways to cut `nums` into consecutive non-empty blocks so that the bitwise XORs of the blocks, read left to right, are `target1`, `target2`, `target1`, `target2`, and so on (the first block must XOR to `target1`). Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i], target1, target2 ≤ 10⁵.""", altx,
 [[[2, 3, 1, 4], 1, 5], [[1, 0, 0], 1, 0], [[7], 3, 7], [[0, 0, 0, 0], 0, 0], [[5, 5], 5, 5], [[1, 2, 3], 3, 3]] +
 [[arr(ri(1, 100), 0, 3), ri(0, 3), ri(0, 3)] for _ in range(3)] +
 [[[0] * 3000, 0, 0], [arr(3000, 0, 1), 1, 0], [arr(2500, 0, 10**5), 12345, 777]])

# ---------------- 3826: min partition score ----------------
def mps(nums, k):
    n = len(nums); ps = list(accumulate(nums, initial=0)); INF = float("inf")
    prev = [INF] * (n + 1); prev[0] = 0
    for _ in range(k):
        cur = [INF] * (n + 1)
        for i in range(1, n + 1):
            b = INF; pi = ps[i]
            for j in range(i):
                if prev[j] < INF:
                    s = pi - ps[j]; v = prev[j] + s * (s + 1) // 2
                    if v < b: b = v
            cur[i] = b
        prev = cur
    return prev[n]

def mps_b(nums, k):
    n = len(nums); best = None
    for cs in combinations(range(1, n), k - 1):
        cuts = [0, *cs, n]
        v = sum(s * (s + 1) // 2 for s in (sum(nums[a:b]) for a, b in zip(cuts, cuts[1:])))
        best = v if best is None else min(best, v)
    return best
check(mps, mps_b, _mx)
P(3826, "minPartitionScore", [["nums", "number[]"], ["k", "number"]], "number",
"""Split `nums` into exactly `k` consecutive non-empty subarrays. A subarray whose elements sum to `s` has value `s · (s + 1) / 2`. Return the smallest possible sum of the values of the `k` subarrays.

Constraints: 1 ≤ k ≤ nums.length ≤ 150, 1 ≤ nums[i] ≤ 10⁴.""", mps,
 [[[5, 1, 2, 1], 2], [[1, 2, 3, 4], 1], [[1, 1, 1], 3], [[9], 1], [[3, 3, 3, 3], 2], [[10, 1, 1, 1, 10], 3]] +
 [[arr(n, 1, 10**4), ri(1, n)] for n in [10, 30, 60]] + [[arr(150, 1, 10**4), 8], [arr(150, 1, 100), 40]])

# ---------------- 188: stock IV ----------------
def stock4(k, prices):
    NEG = float("-inf"); buy = [NEG] * (k + 1); sell = [0] * (k + 1)
    for p in prices:
        for j in range(1, k + 1):
            buy[j] = max(buy[j], sell[j - 1] - p); sell[j] = max(sell[j], buy[j] + p)
    return sell[k]

def stock4_b(k, prices):
    n = len(prices)
    @lru_cache(None)
    def go(i, k, h):
        if i == n: return 0
        r = go(i + 1, k, h)
        if h: r = max(r, prices[i] + go(i + 1, k, 0))
        elif k: r = max(r, -prices[i] + go(i + 1, k - 1, 1))
        return r
    return go(0, k, 0)
check(stock4, stock4_b, lambda: [ri(1, 4), arr(ri(1, 10), 0, 12)])
P(188, "maxProfit", [["k", "number"], ["prices", "number[]"]], "number",
"""`prices[i]` is a stock's price on day `i`. You may complete at most `k` transactions, each buying one share and later selling it, and you can hold at most one share at a time (you must sell before buying again; selling and buying again on the same day is allowed). Return the largest total profit.

Constraints: 1 ≤ k ≤ 100, 1 ≤ prices.length ≤ 1000, 0 ≤ prices[i] ≤ 1000.""", stock4,
 [[2, [2, 4, 1]], [2, [3, 2, 6, 5, 0, 3]], [1, [5, 4, 3]], [3, [7]], [100, [1, 5, 2, 8, 3, 9]], [1, [1, 2, 4, 2, 5, 7, 2, 4, 9, 0]]] +
 [[ri(1, 5), arr(ri(1, 50), 0, 1000)] for _ in range(3)] + [[50, arr(1000, 0, 1000)], [100, arr(800, 0, 1000)]])

P(3573, "maximumProfit", [["prices", "number[]"], ["k", "number"]], "number",
"""`prices[i]` is a stock's price on day `i`. You may make at most `k` transactions of two kinds:

- a *normal* transaction: buy on day `i`, sell on a later day `j`, earning `prices[j] − prices[i]`;
- a *short* transaction: sell on day `i`, buy back on a later day `j`, earning `prices[i] − prices[j]`.

Transactions cannot overlap: each must be finished before the next one starts, and a new transaction cannot start on the day the previous one ends. Return the largest total profit.

Constraints: 2 ≤ prices.length ≤ 1000, 1 ≤ prices[i] ≤ 10⁹, 1 ≤ k ≤ prices.length / 2.""", stock5,
 [[[1, 7, 9, 8, 2], 2], [[12, 16, 19, 19, 8, 1, 19, 13, 9], 3], [[5, 4], 1], [[3, 3, 3], 1], [[1, 10, 1, 10], 2], [[10, 1, 10, 1, 10], 2]] +
 [[arr(n, 1, 10**9), ri(1, n // 2)] for n in [10, 40, 100]] + [[arr(1000, 1, 10**9), 100], [arr(600, 1, 100), 150]])

# ---------------- 256 / 265 / 276: painting ----------------
def paint1(costs):
    a = costs[0][:]
    for c in costs[1:]:
        a = [c[j] + min(a[t] for t in range(len(c)) if t != j) for j in range(len(c))]
    return min(a)

def paint1_b(costs):
    n = len(costs); k = len(costs[0])
    return min(sum(costs[i][c[i]] for i in range(n)) for c in product(range(k), repeat=n)
               if all(c[i] != c[i + 1] for i in range(n - 1)))
check(paint1, paint1_b, lambda: [grid(ri(1, 6), 3, 1, 20)])
P(256, "minCost", [["costs", "number[][]"]], "number",
"""A row of `n` houses must each be painted red, blue or green. Painting house `i` with colour `j` costs `costs[i][j]`. No two neighbouring houses may share a colour. Return the minimum total cost.

Constraints: 1 ≤ n ≤ 100, costs[i].length = 3, 1 ≤ costs[i][j] ≤ 20.""", paint1,
 [[[[17, 2, 17], [16, 16, 5], [14, 3, 19]]], [[[7, 6, 2]]], [[[1, 5, 3], [2, 9, 4]]], [[[1, 1, 1], [1, 1, 1]]]] +
 [[grid(ri(1, 20), 3, 1, 20)] for _ in range(4)] + [[grid(100, 3, 1, 20)], [grid(100, 3, 1, 2)]])

def paint2(costs):
    a = costs[0][:]; k = len(a)
    for c in costs[1:]:
        if k == 1: return float("inf")
        m1 = min(range(k), key=lambda j: a[j]); m2 = min(a[j] for j in range(k) if j != m1)
        a = [c[j] + (m2 if j == m1 else a[m1]) for j in range(k)]
    return min(a)
check(paint2, paint1_b, lambda: [grid(ri(1, 5), ri(2, 4), 1, 20)])
P(265, "minCostII", [["costs", "number[][]"]], "number",
"""A row of `n` houses must each be painted one of `k` colours. Painting house `i` with colour `j` costs `costs[i][j]`. No two neighbouring houses may share a colour. Return the minimum total cost.

Constraints: 1 ≤ n ≤ 100, 2 ≤ k ≤ 20, 1 ≤ costs[i][j] ≤ 20.""", paint2,
 [[[[1, 5, 3], [2, 9, 4]]], [[[1, 3], [2, 4]]], [[[4, 9, 2, 7]]], [[[1, 1], [1, 1], [1, 1]]]] +
 [[grid(ri(1, 20), ri(2, 6), 1, 20)] for _ in range(4)] + [[grid(100, 20, 1, 20)], [grid(100, 2, 1, 20)]])

def fence(n, k):
    same, diff = 0, k
    for _ in range(n - 1): same, diff = diff, (same + diff) * (k - 1)
    return same + diff

def fence_b(n, k):
    return sum(1 for c in product(range(k), repeat=n) if all(not (c[i] == c[i + 1] == c[i + 2]) for i in range(n - 2)))
check(fence, fence_b, lambda: [ri(1, 6), ri(1, 4)])
P(276, "numWays", [["n", "number"], ["k", "number"]], "number",
"""Paint `n` fence posts in a row, each with one of `k` colours, so that no three consecutive posts all have the same colour. Return the number of ways. The answer is guaranteed to be less than 2³¹.

Constraints: 1 ≤ n ≤ 50, 1 ≤ k ≤ 10⁵, answer < 2³¹.""", fence,
 [[3, 2], [1, 1], [7, 2], [2, 1], [3, 1], [1, 100000], [2, 46340], [10, 5], [30, 2], [50, 1], [40, 2], [4, 100]])
for a in OUT[276]["tests"]: assert a[1] < 2**31

# ---------------- 1262 ----------------
def div3(nums):
    d = [0, float("-inf"), float("-inf")]
    for v in nums:
        d = [max(d[r], d[(r - v) % 3] + v) for r in range(3)]
    return d[0]
def div3_b(nums):
    return max(sum(c) for r in range(len(nums) + 1) for c in combinations(nums, r) if sum(c) % 3 == 0)
check(div3, div3_b, lambda: [arr(ri(1, 9), 1, 20)])
P(1262, "maxSumDivThree", [["nums", "number[]"]], "number",
"""Choose any subset of `nums` (possibly empty) whose sum is a multiple of 3. Return the largest such sum.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁴.""", div3,
 [[[3, 6, 5, 1, 8]], [[4]], [[1, 2, 3, 4, 4]], [[1, 1]], [[2, 2, 2]], [[3, 3, 3]]] +
 [[arr(ri(1, 100), 1, 10**4)] for _ in range(3)] + [[arr(4000, 1, 10**4)]])

# ---------------- 1320 ----------------
def kpos(ch):
    i = ord(ch) - 65; return divmod(i, 6)
def kd(a, b):
    if a is None: return 0
    (r1, c1), (r2, c2) = kpos(a), kpos(b); return abs(r1 - r2) + abs(c1 - c2)

def twof(word):
    dp = {None: 0}  # other finger position -> cost; active finger on word[i-1]
    for i in range(1, len(word)):
        prev, ch = word[i - 1], word[i]; nd = {}
        for o, c in dp.items():
            v = c + kd(prev, ch)
            if v < nd.get(o, 10**9): nd[o] = v
            v = c + kd(o, ch)
            if v < nd.get(prev, 10**9): nd[prev] = v
        dp = nd
    return min(dp.values())

def twof_b(word):
    best = None
    for m in range(1 << len(word)):
        pos = [None, None]; s = 0
        for i, ch in enumerate(word):
            f = m >> i & 1; s += kd(pos[f], ch); pos[f] = ch
        best = s if best is None else min(best, s)
    return best
check(twof, twof_b, lambda: [word(ri(2, 10), "ABCDEFGHIJKLMNOPQRSTUVWXYZ")])
P(1320, "minimumDistance", [["word", "string"]], "number",
"""Capital letters sit on a grid keyboard filled row by row, six per row: row 0 is `ABCDEF`, row 1 `GHIJKL`, row 2 `MNOPQR`, row 3 `STUVWX`, row 4 `YZ`. Moving a finger between the keys at `(r1, c1)` and `(r2, c2)` costs `|r1 − r2| + |c1 − c2|`.

You type `word` with two fingers. Each finger starts wherever you like at no cost (its first key press is free to reach). Return the minimum total movement cost to type `word`.

Constraints: 2 ≤ word.length ≤ 300, word consists of uppercase English letters.""", twof,
 [["CAKE"], ["HAPPY"], ["AZ"], ["AA"], ["ZZZZ"], ["ABCDEFGHIJKLMNOPQRSTUVWXYZ"]] +
 [[word(ri(2, 30), "ABCDEFGHIJKLMNOPQRSTUVWXYZ")] for _ in range(3)] + [[word(300, "ABCDEFGHIJKLMNOPQRSTUVWXYZ")], [word(300, "AFYZ")]])

# ---------------- 1473 ----------------
def ph3(houses, cost, m, n, target):
    INF = float("inf"); dp = [[INF] * (target + 2) for _ in range(n + 1)]
    for c in range(1, n + 1):
        if houses[0] == 0: dp[c][1] = cost[0][c - 1]
        elif houses[0] == c: dp[c][1] = 0
    for i in range(1, m):
        nd = [[INF] * (target + 2) for _ in range(n + 1)]
        best = [[INF, -1, INF] for _ in range(target + 2)]  # min, argmin, second min per t
        for t in range(1, target + 1):
            for c in range(1, n + 1):
                v = dp[c][t]
                if v < best[t][0]: best[t] = [v, c, best[t][0]]
                elif v < best[t][2]: best[t][2] = v
        cols = range(1, n + 1) if houses[i] == 0 else [houses[i]]
        for c in cols:
            add = cost[i][c - 1] if houses[i] == 0 else 0
            for t in range(1, target + 1):
                v = dp[c][t]
                if t > 1:
                    b = best[t - 1]; o = b[2] if b[1] == c else b[0]
                    v = min(v, o)
                if v < INF: nd[c][t] = v + add
        dp = nd
    r = min(dp[c][target] for c in range(1, n + 1))
    return -1 if r == INF else r

def ph3_b(houses, cost, m, n, target):
    best = None
    for cs in product(range(1, n + 1), repeat=m):
        if any(houses[i] and houses[i] != cs[i] for i in range(m)): continue
        nb = 1 + sum(cs[i] != cs[i - 1] for i in range(1, m))
        if nb != target: continue
        s = sum(cost[i][cs[i] - 1] for i in range(m) if houses[i] == 0)
        best = s if best is None else min(best, s)
    return -1 if best is None else best
def _ph(m, n, cmax=10, p0=0.6):
    return [[0 if R.random() < p0 else ri(1, n) for _ in range(m)], grid(m, n, 1, cmax), m, n, ri(1, m)]
check(ph3, ph3_b, lambda: _ph(ri(1, 6), ri(1, 3)))
P(1473, "minCost", [["houses", "number[]"], ["cost", "number[][]"], ["m", "number"], ["n", "number"], ["target", "number"]], "number",
"""There are `m` houses in a row and `n` colours numbered `1..n`. `houses[i]` is the colour of house `i`, or `0` if it is still unpainted; already painted houses must keep their colour. Painting unpainted house `i` with colour `j` costs `cost[i][j − 1]`.

A *neighbourhood* is a maximal run of consecutive houses with the same colour. Paint every unpainted house so that there are exactly `target` neighbourhoods, and return the minimum cost, or `-1` if it is impossible.

Constraints: 1 ≤ m ≤ 100, 1 ≤ n ≤ 20, houses.length = cost.length = m, cost[i].length = n, 0 ≤ houses[i] ≤ n, 1 ≤ cost[i][j] ≤ 10⁴, 1 ≤ target ≤ m.""", ph3,
 [[[0, 0, 0, 0, 0], [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]], 5, 2, 3],
  [[0, 2, 1, 2, 0], [[1, 10], [10, 1], [10, 1], [1, 10], [5, 1]], 5, 2, 3],
  [[3, 1, 2, 3], [[1, 1, 1], [1, 1, 1], [1, 1, 1], [1, 1, 1]], 4, 3, 3],
  [[0], [[7]], 1, 1, 1], [[0, 0], [[3], [4]], 2, 1, 2], [[1, 1], [[5, 5], [5, 5]], 2, 2, 1]] +
 [_ph(ri(3, 15), ri(1, 5), 10**4) for _ in range(3)] + [_ph(100, 20, 10**4, .9), _ph(100, 8, 10**4, .5)])

# ---------------- 1911 ----------------
def altsum(nums):
    ev, od = 0, float("-inf")
    for v in nums: ev, od = max(ev, od - v), max(od, ev + v)
    return od
def altsum_b(nums):
    n = len(nums); best = None
    for r in range(1, n + 1):
        for c in combinations(nums, r):
            s = sum(c[i] if i % 2 == 0 else -c[i] for i in range(r))
            best = s if best is None else max(best, s)
    return best
check(altsum, altsum_b, lambda: [arr(ri(1, 9), 1, 10)])
P(1911, "maxAlternatingSum", [["nums", "number[]"]], "number",
"""The alternating sum of a sequence `a` is `a[0] − a[1] + a[2] − a[3] + ...`. Pick a non-empty subsequence of `nums` (keep the original order) and return the largest alternating sum it can have.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵.""", altsum,
 [[[4, 2, 5, 3]], [[5, 6, 7, 8]], [[6, 2, 1, 2, 4, 5]], [[1]], [[3, 3, 3]], [[9, 1, 9, 1, 9]]] +
 [[arr(ri(1, 100), 1, 10**5)] for _ in range(3)] + [[arr(4000, 1, 10**5)]])

# ---------------- 1955 ----------------
def special(nums):
    a = b = c = 0
    for v in nums:
        if v == 0: a = (2 * a + 1) % MOD
        elif v == 1: b = (2 * b + a) % MOD
        else: c = (2 * c + b) % MOD
    return c
def special_b(nums):
    n = len(nums); cnt = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        i = 0
        for d in (0, 1, 2):
            j = i
            while j < len(s) and s[j] == d: j += 1
            if j == i: break
            i = j
        else:
            if i == len(s): cnt += 1
    return cnt
check(special, special_b, lambda: [arr(ri(1, 12), 0, 2)])
P(1955, "countSpecialSubsequences", [["nums", "number[]"]], "number",
"""`nums` contains only 0, 1 and 2. A sequence is *special* if it consists of one or more 0s, followed by one or more 1s, followed by one or more 2s. Count the subsequences of `nums` (chosen by index sets, so equal-looking ones at different positions count separately) that are special. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 7500, 0 ≤ nums[i] ≤ 2.""", special,
 [[[0, 1, 2, 2]], [[2, 2, 0, 0]], [[0, 1, 2, 0, 1, 2]], [[1]], [[0, 1, 2]], [[2, 1, 0]]] +
 [[arr(ri(1, 50), 0, 2)] for _ in range(3)] + [[arr(5000, 0, 2)], [[0] * 2500 + [1] * 2500 + [2] * 2500]])

# ---------------- 2361 ----------------
def train(regular, express, expressCost):
    r, e = 0, expressCost; out = []
    for a, b in zip(regular, express):
        r = min(r + a, e + b); e = min(e + b, r + expressCost)
        out.append(min(r, e))
    return out
def train_b(regular, express, expressCost):
    n = len(regular); out = []
    for t in range(1, n + 1):
        best = None
        for m in range(1 << t):
            s = 0; on = 0
            for i in range(t):
                x = m >> i & 1
                if x and not on: s += expressCost
                on = x; s += express[i] if x else regular[i]
            best = s if best is None else min(best, s)
        out.append(best)
    return out
check(train, train_b, lambda: [arr(n := ri(1, 7), 1, 10), arr(n, 1, 10), ri(1, 10)])
P(2361, "minimumCosts", [["regular", "number[]"], ["express", "number[]"], ["expressCost", "number"]], "number[]",
"""Stops `0..n` lie along two parallel train lines. Travelling from stop `i − 1` to stop `i` costs `regular[i − 1]` on the regular line or `express[i − 1]` on the express line. You start at stop 0 on the regular line. Moving from the regular line to the express line costs `expressCost` each time; moving from express back to regular is free; switching can happen at any stop.

Return an array `costs` of length `n` where `costs[i − 1]` is the cheapest cost to reach stop `i` (on either line).

Constraints: 1 ≤ n ≤ 1000, regular.length = express.length = n, 1 ≤ regular[i], express[i], expressCost ≤ 10⁵.""", train,
 [[[1, 6, 9, 5], [5, 2, 3, 10], 8], [[11, 5, 13], [7, 10, 6], 3], [[4], [1], 5],
  [[1, 1, 1], [1, 1, 1], 1], [[100000], [1], 100000]] +
 [[arr(n, 1, 100), arr(n, 1, 100), ri(1, 100)] for n in [10, 30, 80]] + [[arr(1000, 1, 10**5), arr(1000, 1, 10**5), ri(1, 10**5)]])

dump(__file__)

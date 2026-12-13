from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

def sarr(n, lo, hi):
    return sorted(R.sample(range(lo, hi + 1), n))

def mountain(n, lo, hi):
    # strictly increasing then strictly decreasing, peak not at the ends
    p = ri(1, n - 2)
    left = sorted(R.sample(range(lo, hi), p))
    right = sorted(R.sample(range(lo, hi), n - 1 - p), reverse=True)
    top = max(left[-1], right[0]) + ri(1, 5)
    return left + [top] + right

# ======================= 704 =======================
def search(nums, target):
    i = bisect.bisect_left(nums, target)
    return i if i < len(nums) and nums[i] == target else -1
def search_b(nums, target): return nums.index(target) if target in nums else -1
check(search, search_b, lambda: [sarr(ri(1, 8), -10, 10), ri(-12, 12)])
def srCase(n, hit):
    a = sarr(n, -10**4, 10**4)
    return [a, R.choice(a) if hit else ri(-10**4, 10**4)]
P(704, "search", [["nums", "number[]"], ["target", "number"]], "number",
"""`nums` is sorted in increasing order and has no duplicates. Return the index of `target` in `nums`, or -1 if it is not there. Use O(log n) time.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁴ ≤ nums[i], target ≤ 10⁴, all `nums[i]` distinct.""", search,
 [[[-4, 0, 3, 8, 15], 8], [[-4, 0, 3, 8, 15], 5], [[6], 6], [[6], -6], [[1, 2], 0], [[1, 2], 3]]
 + [srCase(ri(1, 100), R.random() < .5) for _ in range(6)] + [srCase(3000, True), srCase(1500, False)])

# ======================= 729 =======================
def myCalendar(bookings):
    starts, ends, out = [], [], []
    for s, e in bookings:
        i = bisect.bisect_right(starts, s)
        ok = (i == 0 or ends[i - 1] <= s) and (i == len(starts) or starts[i] >= e)
        if ok: starts.insert(i, s); ends.insert(i, e)
        out.append(ok)
    return out
def myCalendar_b(bookings):
    got, out = [], []
    for s, e in bookings:
        ok = all(e <= a or b <= s for a, b in got)
        if ok: got.append((s, e))
        out.append(ok)
    return out
def calCase(m, hi, ln):
    out = []
    for _ in range(m):
        s = ri(0, hi - 1); out.append([s, min(hi, s + ri(1, ln))])
    return out
check(myCalendar, myCalendar_b, lambda: [calCase(ri(1, 10), 30, 8)])
P(729, "myCalendar", [["bookings", "number[][]"]], "boolean[]",
"""You keep a calendar and receive booking requests in order. Request `[start, end]` asks for the half-open time interval `[start, end)`. Accept it if it does not overlap any booking you already accepted (touching at an endpoint is fine), and add it to the calendar; otherwise reject it and leave the calendar unchanged.

Return, for each request in order, `true` if it was accepted and `false` otherwise.

Constraints: 1 ≤ bookings.length ≤ 1000, 0 ≤ start < end ≤ 10⁹.""", myCalendar,
 [[[[10, 20], [15, 25], [20, 30]]], [[[5, 8], [1, 5], [8, 9], [4, 6]]], [[[0, 1]]],
  [[[0, 10**9], [0, 1], [5, 6]]], [[[3, 4], [3, 4], [2, 3], [4, 5]]]]
 + [[calCase(ri(5, 60), 200, 15)] for _ in range(4)] + [[calCase(1000, 10**9, 10**6)]])

# ======================= 744 =======================
def nextGreatestLetter(letters, target):
    i = bisect.bisect_right(letters, target)
    return letters[i % len(letters)]
def ngl_b(letters, target):
    for c in letters:
        if c > target: return c
    return letters[0]
def nglCase(n, abc=AZ):
    while True:
        a = sorted(R.choice(abc) for _ in range(n))
        if len(set(a)) > 1: return [a, R.choice(AZ)]
check(nextGreatestLetter, ngl_b, lambda: nglCase(ri(2, 8), "acegikz"))
P(744, "nextGreatestLetter", [["letters", "string[]"], ["target", "string"]], "string",
"""`letters` is a list of lowercase letters sorted in non-decreasing order, containing at least two different letters. Return the smallest letter in `letters` that is strictly greater than `target`. If no letter is greater, return `letters[0]`.

Constraints: 2 ≤ letters.length ≤ 6000, `letters[i]` and `target` are lowercase English letters.""", nextGreatestLetter,
 [[["c", "f", "j"], "a"], [["c", "f", "j"], "f"], [["x", "x", "y", "y"], "z"], [["a", "b"], "a"], [["a", "z"], "y"], [["e", "e", "e", "k"], "e"]]
 + [nglCase(ri(2, 50)) for _ in range(5)] + [nglCase(6000)])

# ======================= 754 =======================
def reachNumber(target):
    t, k, s = abs(target), 0, 0
    while s < t or (s - t) % 2: k += 1; s += k
    return k
def reach_b(target):
    cur, k = {0}, 0
    while target not in cur:
        k += 1; cur = {x + d for x in cur for d in (k, -k)}
    return k
check(reachNumber, reach_b, lambda: [R.choice([x for x in range(-40, 41) if x])])
P(754, "reachNumber", [["target", "number"]], "number",
"""You stand at position 0 on an infinite number line. On move `i` (counting from 1) you walk exactly `i` steps, either left or right; you choose the direction for each move. Return the minimum number of moves after which you can be standing exactly at `target`.

Constraints: -10⁹ ≤ target ≤ 10⁹, target ≠ 0.""", reachNumber,
 [[2], [3], [-1], [1], [4], [-5], [10**9], [-10**9], [999999999], [ri(1, 1000)], [-ri(1, 10**6)], [ri(10**8, 10**9)]])

# ======================= 774 (Premium) =======================
def minmaxGasDist(stations, k):
    gaps = [b - a for a, b in zip(stations, stations[1:])]
    h = [(-g, g, 1) for g in gaps]; heapq.heapify(h)
    for _ in range(k):
        _, g, c = heapq.heappop(h); heapq.heappush(h, (-g / (c + 1), g, c + 1))
    return round(-h[0][0], 9)
def mmg_b(stations, k):
    gaps = [b - a for a, b in zip(stations, stations[1:])]
    lo, hi = 0.0, float(max(gaps))
    for _ in range(100):
        mid = (lo + hi) / 2
        if sum(math.ceil(g / mid) - 1 for g in gaps) <= k: hi = mid
        else: lo = mid
    return round(hi, 6)
for _ in range(200):
    a = [sarr(ri(2, 8), 0, 60), ri(1, 15)]
    assert abs(minmaxGasDist(*a) - mmg_b(*a)) < 1e-6, a
P(774, "minmaxGasDist", [["stations", "number[]"], ["k", "number"]], "number",
"""Gas stations stand on a line at the strictly increasing positions in `stations`. You must build exactly `k` new stations, each at any real position (not necessarily an integer). After building, let `D` be the largest distance between two neighbouring stations. Return the smallest possible `D`.

Constraints: 2 ≤ stations.length ≤ 2000, 0 ≤ stations[i] ≤ 10⁸, stations strictly increasing, 1 ≤ k ≤ 5000.""", minmaxGasDist,
 [[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 9], [[0, 10, 13], 2], [[0, 7], 1], [[0, 100000000], 5000], [[5, 6, 7], 3]]
 + [[sarr(ri(2, 50), 0, 1000), ri(1, 100)] for _ in range(4)] + [[sarr(2000, 0, 10**8), 5000]], cmp="float")

# ======================= 778 =======================
def swimInWater(grid):
    n = len(grid); seen = {(0, 0)}; h = [(grid[0][0], 0, 0)]; best = 0
    while h:
        t, r, c = heapq.heappop(h); best = max(best, t)
        if (r, c) == (n - 1, n - 1): return best
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen:
                seen.add((nr, nc)); heapq.heappush(h, (grid[nr][nc], nr, nc))
def swim_b(grid):
    n = len(grid)
    for t in range(n * n):
        if grid[0][0] > t: continue
        seen = {(0, 0)}; st = [(0, 0)]
        while st:
            r, c = st.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < n and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] <= t:
                    seen.add((nr, nc)); st.append((nr, nc))
        if (n - 1, n - 1) in seen: return t
def permGrid(n):
    v = list(range(n * n)); R.shuffle(v)
    return [v[i * n:(i + 1) * n] for i in range(n)]
check(swimInWater, swim_b, lambda: [permGrid(ri(1, 5))])
P(778, "swimInWater", [["grid", "number[][]"]], "number",
"""`grid` is an `n x n` matrix holding each integer from 0 to n² - 1 exactly once; `grid[i][j]` is the ground height of that cell. At time `t` the water level everywhere is `t`. You can move between two 4-directionally adjacent cells, in no time, when both of their heights are at most `t`. You start at the top-left cell. Return the earliest time at which you can reach the bottom-right cell.

Constraints: 1 ≤ n ≤ 50, the values of `grid` are a permutation of 0 .. n² - 1.""", swimInWater,
 [[[[0, 2], [1, 3]]], [[[0, 1, 2, 3, 4], [24, 23, 22, 21, 5], [12, 13, 14, 15, 16], [11, 17, 18, 19, 20], [10, 9, 8, 7, 6]]], [[[0]]],
  [[[3, 2], [0, 1]]]]
 + [[permGrid(ri(2, 15))] for _ in range(4)] + [[permGrid(50)], [permGrid(45)]])

# ======================= 793 =======================
def zeta(x):
    s = 0
    while x: x //= 5; s += x
    return s
def preimageSizeFZF(k):
    def first(v):   # smallest x with zeta(x) >= v
        lo, hi = 0, 5 * (v + 1)
        while lo < hi:
            m = (lo + hi) // 2
            if zeta(m) >= v: hi = m
            else: lo = m + 1
        return lo
    return first(k + 1) - first(k)
_zc = Counter(zeta(x) for x in range(3000))
for k in range(300): assert preimageSizeFZF(k) == _zc[k], k
P(793, "preimageSizeFZF", [["k", "number"]], "number",
"""Let `f(x)` be the number of trailing zeros of `x!` (with `0! = 1`). Return how many non-negative integers `x` satisfy `f(x) = k`.

Constraints: 0 ≤ k ≤ 10⁹.""", preimageSizeFZF,
 [[0], [5], [3], [6], [11], [29], [10**9], [1000000000 - 1], [ri(10**8, 10**9)], [ri(1000, 10**6)], [ri(10**6, 10**8)], [ri(0, 1000)]])

# ======================= 852 =======================
def peakIndexInMountainArray(arr):
    lo, hi = 0, len(arr) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if arr[m] < arr[m + 1]: lo = m + 1
        else: hi = m
    return lo
def peak_b(arr): return arr.index(max(arr))
check(peakIndexInMountainArray, peak_b, lambda: [mountain(ri(3, 10), 0, 30)])
P(852, "peakIndexInMountainArray", [["arr", "number[]"]], "number",
"""`arr` is a mountain: its values strictly increase up to some index `p` (with `0 < p < arr.length - 1`) and strictly decrease after it. Return `p`. Use O(log n) time.

Constraints: 3 ≤ arr.length ≤ 5000, 0 ≤ arr[i] ≤ 10⁶.""", peakIndexInMountainArray,
 [[[0, 1, 0]], [[1, 4, 9, 7, 3, 2]], [[2, 3, 5, 8, 6]], [[0, 10, 5, 2]]]
 + [[mountain(ri(3, 100), 0, 1000)] for _ in range(4)] + [[mountain(5000, 0, 10**6)]])

# ======================= 875 =======================
def minEatingSpeed(piles, h):
    lo, hi = 1, max(piles)
    while lo < hi:
        m = (lo + hi) // 2
        if sum((p + m - 1) // m for p in piles) <= h: hi = m
        else: lo = m + 1
    return lo
def kk_b(piles, h):
    k = 1
    while sum(-(-p // k) for p in piles) > h: k += 1
    return k
def kkCase(n, hi, extra):
    p = arr(n, 1, hi); return [p, n + ri(0, extra)]
check(minEatingSpeed, kk_b, lambda: kkCase(ri(1, 6), 30, 20))
P(875, "minEatingSpeed", [["piles", "number[]"], ["h", "number"]], "number",
"""There are piles of bananas; `piles[i]` is the size of pile `i`. You pick one eating speed `k` (bananas per hour). Each hour you choose one pile and eat `k` bananas from it; if the pile has fewer than `k`, you finish it and eat nothing else that hour. Return the smallest integer `k` with which you can eat every banana within `h` hours.

Constraints: 1 ≤ piles.length ≤ 2500, piles.length ≤ h ≤ 10⁹, 1 ≤ piles[i] ≤ 10⁹.""", minEatingSpeed,
 [[[3, 6, 7, 11], 8], [[30, 11, 23, 4, 20], 5], [[30, 11, 23, 4, 20], 6], [[1], 1], [[10**9], 10**9], [[10**9, 10**9], 2]]
 + [kkCase(ri(1, 100), 1000, 500) for _ in range(4)] + [kkCase(2500, 10**9, 10**6)])

# ======================= 878 =======================
def nthMagicalNumber(n, a, b):
    l = a * b // math.gcd(a, b); lo, hi = 1, n * min(a, b)
    while lo < hi:
        m = (lo + hi) // 2
        if m // a + m // b - m // l >= n: hi = m
        else: lo = m + 1
    return lo % MOD
def nm_b(n, a, b):
    x = 0
    while n:
        x += 1
        if x % a == 0 or x % b == 0: n -= 1
    return x % MOD
check(nthMagicalNumber, nm_b, lambda: [ri(1, 30), ri(2, 12), ri(2, 12)])
P(878, "nthMagicalNumber", [["n", "number"], ["a", "number"], ["b", "number"]], "number",
"""A positive integer is magical if it is divisible by `a` or by `b`. Return the `n`-th smallest magical number, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁹, 2 ≤ a, b ≤ 4 · 10⁴.""", nthMagicalNumber,
 [[1, 2, 3], [4, 2, 3], [5, 2, 4], [3, 6, 4], [10**9, 40000, 40000], [10**9, 2, 3], [10**9, 39999, 40000]]
 + [[ri(1, 10**9), ri(2, 40000), ri(2, 40000)] for _ in range(4)] + [[ri(1, 1000), ri(2, 50), ri(2, 50)]])

# ======================= 888 =======================
def fairCandySwap(aliceSizes, bobSizes):
    d = (sum(aliceSizes) - sum(bobSizes)) // 2; bs = set(bobSizes)
    for x in sorted(set(aliceSizes)):
        if x - d in bs: return [x, x - d]
def fcs_b(aliceSizes, bobSizes):
    sa, sb = sum(aliceSizes), sum(bobSizes)
    return min([x, y] for x in aliceSizes for y in bobSizes if sa - x + y == sb - y + x)
def fcsCase(na, nb, hi):
    while True:
        A, B = arr(na, 1, hi), arr(nb, 1, hi)
        x, y = R.choice(A), R.choice(B)
        if x == y: continue
        z = sum(A) - sum(B) - 2 * (x - y)
        if 1 <= z <= 10**5: B.append(z); R.shuffle(B); return [A, B]
        if 1 <= -z <= 10**5: A.append(-z); R.shuffle(A); return [A, B]
check(fairCandySwap, fcs_b, lambda: fcsCase(ri(1, 5), ri(1, 5), 10))
P(888, "fairCandySwap", [["aliceSizes", "number[]"], ["bobSizes", "number[]"]], "number[]",
"""Alice and Bob own candy boxes; `aliceSizes[i]` and `bobSizes[j]` are the numbers of candies in their boxes. Their totals differ. They want to swap exactly one box each so that afterwards both have the same total. Return `[x, y]`, where `x` is the size of the box Alice gives and `y` the size of the box Bob gives. At least one such swap exists; if there are several, return the one with the smallest `x`.

Constraints: 1 ≤ aliceSizes.length, bobSizes.length ≤ 2000, 1 ≤ aliceSizes[i], bobSizes[j] ≤ 10⁵, a valid swap exists.""", fairCandySwap,
 [[[1, 1], [2, 2]], [[1, 2, 5], [2, 4]], [[2], [1, 3]], [[1, 2], [2, 3]], [[35, 17, 4, 24, 10], [63, 21]]]
 + [fcsCase(ri(1, 50), ri(1, 50), 100) for _ in range(4)] + [fcsCase(1999, 1998, 10**5)])

# ======================= 911 =======================
def topVotedCandidate(persons, times, queries):
    cnt, lead, leaders = Counter(), -1, []
    for p in persons:
        cnt[p] += 1
        if lead == -1 or cnt[p] >= cnt[lead]: lead = p
        leaders.append(lead)
    return [leaders[bisect.bisect_right(times, t) - 1] for t in queries]
def tvc_b(persons, times, queries):
    out = []
    for t in queries:
        cnt, last = Counter(), {}
        for i, (p, tt) in enumerate(zip(persons, times)):
            if tt <= t: cnt[p] += 1; last[p] = i
        m = max(cnt.values())
        out.append(max((last[p], p) for p in cnt if cnt[p] == m)[1])
    return out
def tvcCase(n, k, q, tmax):
    times = sarr(n, 0, tmax)
    return [arr(n, 0, k - 1), times, [ri(times[0], tmax + 5) for _ in range(q)]]
check(topVotedCandidate, tvc_b, lambda: tvcCase(ri(1, 8), 3, 6, 20))
P(911, "topVotedCandidate", [["persons", "number[]"], ["times", "number[]"], ["queries", "number[]"]], "number[]",
"""An election log records that vote `i` was cast for candidate `persons[i]` at time `times[i]`. For each query time `t`, return the candidate who was leading at time `t`, counting every vote cast at a time ≤ `t`. The leader is the candidate with the most votes; among tied candidates, the one who received the most recent of those votes leads.

Constraints: 1 ≤ persons.length ≤ 1200, times.length = persons.length, 0 ≤ persons[i] < persons.length, 0 ≤ times[i] ≤ 10⁹, `times` strictly increasing, 1 ≤ queries.length ≤ 1200, times[0] ≤ t ≤ 10⁹.""", topVotedCandidate,
 [[[0, 1, 1, 0, 0, 1, 0], [0, 5, 10, 15, 20, 25, 30], [3, 12, 25, 15, 24, 8]], [[2], [7], [7, 100]], [[0, 1, 2, 2, 1], [1, 2, 3, 4, 5], [1, 2, 3, 4, 5]]]
 + [tvcCase(ri(1, 60), ri(1, 5), 30, 200) for _ in range(5)] + [tvcCase(1200, 20, 1200, 10**9)])

# ======================= 981 =======================
def timeMap(ops, keys, values, timestamps):
    st, out = defaultdict(lambda: ([], [])), []
    for op, k, v, t in zip(ops, keys, values, timestamps):
        ts, vs = st[k]
        if op == "set": ts.append(t); vs.append(v)
        else:
            i = bisect.bisect_right(ts, t)
            out.append(vs[i - 1] if i else "")
    return out
def tm_b(ops, keys, values, timestamps):
    hist, out = [], []
    for op, k, v, t in zip(ops, keys, values, timestamps):
        if op == "set": hist.append((k, v, t))
        else:
            c = [(tt, vv) for kk, vv, tt in hist if kk == k and tt <= t]
            out.append(max(c)[1] if c else "")
    return out
def tmCase(m, nk, tstep):
    ops, ks, vs, ts, t = [], [], [], [], 0
    for _ in range(m):
        k = "k" + str(ri(1, nk))
        if R.random() < .5:
            t += ri(1, tstep); ops.append("set"); ks.append(k); vs.append(word(ri(1, 4), "xyzw")); ts.append(t)
        else:
            ops.append("get"); ks.append(k); vs.append(""); ts.append(ri(1, t + tstep))
    return [ops, ks, vs, ts]
check(timeMap, tm_b, lambda: tmCase(ri(1, 15), 3, 3))
P(981, "timeMap", [["ops", "string[]"], ["keys", "string[]"], ["values", "string[]"], ["timestamps", "number[]"]], "string[]",
"""Build a key-value store that keeps every version of each key. Operation `i` is `ops[i]` with arguments `keys[i]`, `values[i]` and `timestamps[i]`:

- `"set"`: store `values[i]` under `keys[i]` at time `timestamps[i]`.
- `"get"`: output the value stored under `keys[i]` with the largest timestamp that is ≤ `timestamps[i]`, or `""` if there is none. `values[i]` is `""` and unused.

Timestamps of `"set"` operations strictly increase over the whole sequence. Return the outputs of the `"get"` operations in order.

Constraints: 1 ≤ ops.length ≤ 1200, keys and values are 1 to 10 lowercase letters or digits, 1 ≤ timestamps[i] ≤ 10⁷.""", timeMap,
 [[["set", "get", "get", "set", "get", "get"], ["foo"] * 6, ["bar", "", "", "bar2", "", ""], [1, 1, 3, 4, 4, 5]],
  [["get", "set", "get"], ["a", "a", "b"], ["", "x", ""], [5, 6, 7]],
  [["set", "set", "get", "get", "get"], ["a", "b", "a", "b", "a"], ["one", "two", "", "", ""], [10, 20, 9, 25, 15]]]
 + [tmCase(ri(5, 80), ri(1, 4), 5) for _ in range(5)] + [tmCase(1200, 30, 2000)])

# ======================= 1011 =======================
def shipWithinDays(weights, days):
    lo, hi = max(weights), sum(weights)
    while lo < hi:
        m = (lo + hi) // 2; d, cur = 1, 0
        for w in weights:
            if cur + w > m: d += 1; cur = 0
            cur += w
        if d <= days: hi = m
        else: lo = m + 1
    return lo
def ship_b(weights, days):
    n = len(weights); best = sum(weights)
    for cuts in combinations(range(1, n), min(days, n) - 1):
        b = (0,) + cuts + (n,)
        best = min(best, max(sum(weights[b[i]:b[i + 1]]) for i in range(len(b) - 1)))
    return best
check(shipWithinDays, ship_b, lambda: (lambda n: [arr(n, 1, 10), ri(1, n)])(ri(1, 7)))
P(1011, "shipWithinDays", [["weights", "number[]"], ["days", "number"]], "number",
"""Packages must be shipped in the given order; `weights[i]` is the weight of package `i`. Each day the ship takes the next packages in order, as long as their total weight does not exceed the ship's capacity. Return the smallest capacity that ships every package within `days` days.

Constraints: 1 ≤ days ≤ weights.length ≤ 6000, 1 ≤ weights[i] ≤ 500.""", shipWithinDays,
 [[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5], [[3, 2, 2, 4, 1, 4], 3], [[1, 2, 3, 1, 1], 4], [[7], 1], [[5, 5, 5], 3], [[5, 5, 5], 1]]
 + [(lambda n: [arr(n, 1, 500), ri(1, n)])(ri(1, 200)) for _ in range(4)] + [[arr(6000, 1, 500), 300]])

# ======================= 1060 (Premium) =======================
def missingElement(nums, k):
    miss = lambda i: nums[i] - nums[0] - i
    if k > miss(len(nums) - 1): return nums[-1] + k - miss(len(nums) - 1)
    lo, hi = 0, len(nums) - 1   # first i with miss(i) >= k
    while lo < hi:
        m = (lo + hi) // 2
        if miss(m) >= k: hi = m
        else: lo = m + 1
    return nums[lo - 1] + k - miss(lo - 1)
def me_b(nums, k):
    s, x = set(nums), nums[0]
    while k:
        x += 1
        if x not in s: k -= 1
    return x
check(missingElement, me_b, lambda: [sarr(ri(1, 8), 1, 25), ri(1, 15)])
P(1060, "missingElement", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is sorted in increasing order with distinct values. Counting upwards from `nums[0]`, consider the integers that do not appear in `nums`. Return the `k`-th of them. Aim for O(log n).

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁷, all distinct and increasing, 1 ≤ k ≤ 10⁸.""", missingElement,
 [[[4, 7, 9, 10], 1], [[4, 7, 9, 10], 3], [[1, 2, 4], 3], [[5], 1], [[1, 2, 3], 100000000]]
 + [[sarr(ri(1, 100), 1, 300), ri(1, 300)] for _ in range(4)] + [[sarr(2000, 1, 10**7), ri(1, 10**7)], [sarr(1500, 1, 10**7), 10**8]])

# ======================= 1064 (Premium) =======================
def fixedPoint(arr):
    lo, hi = 0, len(arr)
    while lo < hi:
        m = (lo + hi) // 2
        if arr[m] >= m: hi = m
        else: lo = m + 1
    return lo if lo < len(arr) and arr[lo] == lo else -1
def fp_b(arr): return next((i for i, v in enumerate(arr) if v == i), -1)
def fpCase(n, span):
    return [sarr(n, -span, span)]
check(fixedPoint, fp_b, lambda: fpCase(ri(1, 8), 8))
P(1064, "fixedPoint", [["arr", "number[]"]], "number",
"""`arr` holds distinct integers sorted in increasing order. Return the smallest index `i` with `arr[i] == i`, or -1 if there is none. Aim for O(log n).

Constraints: 1 ≤ arr.length ≤ 1500, -10⁹ ≤ arr[i] ≤ 10⁹, all distinct and increasing.""", fixedPoint,
 [[[-10, -5, 0, 3, 7]], [[0, 2, 5, 8, 17]], [[-10, -5, 3, 4, 7, 9]], [[0]], [[1]], [[-3, -1, 2, 3, 4, 5]]]
 + [fpCase(ri(5, 100), 60) for _ in range(4)] + [[sorted(R.sample(range(-500, 400), 700)) + list(range(1500, 2300))], fpCase(1200, 10**9)])

# ======================= 1095 =======================
def findInMountainArray(target, mountainArr):
    a = mountainArr; p = peakIndexInMountainArray(a)
    i = bisect.bisect_left(a, target, 0, p + 1)
    if i <= p and a[i] == target: return i
    lo, hi = p + 1, len(a)
    while lo < hi:
        m = (lo + hi) // 2
        if a[m] > target: lo = m + 1
        else: hi = m
    return lo if lo < len(a) and a[lo] == target else -1
def fim_b(target, mountainArr): return mountainArr.index(target) if target in mountainArr else -1
def fimCase(n, hi):
    a = mountain(n, 0, hi); return [R.choice(a) if R.random() < .7 else ri(0, hi + 5), a]
check(findInMountainArray, fim_b, lambda: fimCase(ri(3, 10), 15))
P(1095, "findInMountainArray", [["target", "number"], ["mountainArr", "number[]"]], "number",
"""`mountainArr` is a mountain array: it strictly increases up to a peak (not at either end) and then strictly decreases. Return the smallest index `i` with `mountainArr[i] == target`, or -1 if `target` does not occur.

In the original problem the array is hidden behind an interface that allows only about 100 reads, so a good solution reads O(log n) elements: find the peak, then binary search each side.

Constraints: 3 ≤ mountainArr.length ≤ 1500, 0 ≤ target, mountainArr[i] ≤ 10⁹.""", findInMountainArray,
 [[3, [1, 2, 3, 4, 5, 3, 1]], [3, [0, 1, 2, 4, 2, 1]], [1, [0, 5, 3, 1]], [9, [1, 9, 2]], [0, [1, 9, 2]]]
 + [fimCase(ri(3, 100), 200) for _ in range(5)] + [fimCase(1500, 10**9), fimCase(1000, 10**9)])

# ======================= 1102 (Premium) =======================
def maximumMinimumPath(grid):
    m, n = len(grid), len(grid[0]); best = [[-1] * n for _ in range(m)]
    h = [(-grid[0][0], 0, 0)]; best[0][0] = grid[0][0]
    while h:
        v, r, c = heapq.heappop(h); v = -v
        if (r, c) == (m - 1, n - 1): return v
        if v < best[r][c]: continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n:
                w = min(v, grid[nr][nc])
                if w > best[nr][nc]: best[nr][nc] = w; heapq.heappush(h, (-w, nr, nc))
def mmp_b(grid):
    m, n = len(grid), len(grid[0])
    for t in sorted({x for row in grid for x in row}, reverse=True):
        if grid[0][0] < t: continue
        seen = {(0, 0)}; st = [(0, 0)]
        while st:
            r, c = st.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] >= t:
                    seen.add((nr, nc)); st.append((nr, nc))
        if (m - 1, n - 1) in seen: return t
check(maximumMinimumPath, mmp_b, lambda: [grid(ri(1, 5), ri(1, 5), 0, 9)])
P(1102, "maximumMinimumPath", [["grid", "number[][]"]], "number",
"""Walk through the `m x n` grid from the top-left cell to the bottom-right cell, moving between 4-directionally adjacent cells. The score of a path is the smallest value among all cells on it, including both ends. Return the largest possible score.

Constraints: 1 ≤ m, n ≤ 100, 0 ≤ grid[i][j] ≤ 10⁹.""", maximumMinimumPath,
 [[[[5, 4, 5], [1, 2, 6], [7, 4, 6]]], [[[2, 2, 1, 2, 2, 2], [1, 2, 2, 2, 1, 2]]], [[[3, 4, 6, 3, 4], [0, 2, 1, 1, 7], [8, 8, 3, 2, 7], [3, 2, 4, 9, 8], [4, 1, 2, 0, 0], [4, 6, 5, 4, 3]]],
  [[[7]]], [[[1, 9], [9, 2]]]]
 + [[grid(ri(1, 20), ri(1, 20), 0, 50)] for _ in range(4)] + [[grid(60, 60, 0, 10**9)], [grid(100, 1, 0, 100)]])

# ======================= 1146 =======================
def snapshotArray(ops, args):
    out = []
    for op, a in zip(ops, args):
        if op == "SnapshotArray": hist = [[[-1], [0]] for _ in range(a[0])]; sid = 0
        elif op == "set":
            ss, vs = hist[a[0]]
            if ss[-1] == sid: vs[-1] = a[1]
            else: ss.append(sid); vs.append(a[1])
        elif op == "snap": out.append(sid); sid += 1
        else:
            ss, vs = hist[a[0]]; out.append(vs[bisect.bisect_right(ss, a[1]) - 1])
    return out
def sa_b(ops, args):
    out, snaps = [], []
    for op, a in zip(ops, args):
        if op == "SnapshotArray": cur = [0] * a[0]
        elif op == "set": cur[a[0]] = a[1]
        elif op == "snap": out.append(len(snaps)); snaps.append(cur[:])
        else: out.append(snaps[a[1]][a[0]])
    return out
def saCase(n, m, vmax):
    ops, args, s = ["SnapshotArray"], [[n]], 0
    for _ in range(m):
        x = R.random()
        if x < .45: ops.append("set"); args.append([ri(0, n - 1), ri(0, vmax)])
        elif x < .65 or s == 0: ops.append("snap"); args.append([]); s += 1
        else: ops.append("get"); args.append([ri(0, n - 1), ri(0, s - 1)])
    return [ops, args]
check(snapshotArray, sa_b, lambda: saCase(ri(1, 4), ri(1, 15), 5))
P(1146, "snapshotArray", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate an array that can take snapshots. `ops[i]` is an operation and `args[i]` its arguments:

- `"SnapshotArray"` `[length]` (always the first operation): create an array of `length` zeros.
- `"set"` `[index, val]`: set the element at `index` to `val`.
- `"snap"` `[]`: take a snapshot and output its id, which is the number of snapshots taken before it (0, 1, 2, ...).
- `"get"` `[index, snapId]`: output the value the element at `index` had when snapshot `snapId` was taken.

Return the outputs of `"snap"` and `"get"` in order (the other operations output nothing).

Constraints: 1 ≤ length ≤ 5 · 10⁴, at most 1500 operations, 0 ≤ val ≤ 10⁹, every `snapId` refers to a snapshot already taken.""", snapshotArray,
 [[["SnapshotArray", "set", "snap", "set", "get"], [[3], [0, 5], [], [0, 6], [0, 0]]],
  [["SnapshotArray", "snap", "snap", "get", "set", "get", "snap", "get"], [[2], [], [], [1, 0], [1, 7], [1, 1], [], [1, 2]]],
  [["SnapshotArray", "set", "set", "snap", "get", "get"], [[1], [0, 4], [0, 9], [], [0, 0], [0, 0]]]]
 + [saCase(ri(1, 10), ri(5, 60), 100) for _ in range(5)] + [saCase(50000, 1500, 10**9)])

# ======================= 1150 (Premium) =======================
def isMajorityElement(nums, target):
    c = bisect.bisect_right(nums, target) - bisect.bisect_left(nums, target)
    return 2 * c > len(nums)
def ime_b(nums, target): return nums.count(target) * 2 > len(nums)
check(isMajorityElement, ime_b, lambda: [sorted(arr(ri(1, 8), 1, 3)), ri(0, 4)])
def imeCase(n, hi, bias):
    t = ri(1, hi); k = ri(0, n) if not bias else ri(n // 2 - 2, n // 2 + 2)
    k = max(0, min(n, k))
    return [sorted([t] * k + arr(n - k, 1, hi)), t]
P(1150, "isMajorityElement", [["nums", "number[]"], ["target", "number"]], "boolean",
"""`nums` is sorted in non-decreasing order. Return `true` if `target` occurs more than `nums.length / 2` times, and `false` otherwise. Aim for O(log n).

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ nums[i], target ≤ 10⁵.""", isMajorityElement,
 [[[2, 4, 5, 5, 5, 5, 5, 6, 6], 5], [[10, 100, 101, 101], 101], [[1], 1], [[1, 2], 2], [[3, 3, 4], 3], [[1, 1, 2, 2], 3]]
 + [imeCase(ri(1, 50), 5, True) for _ in range(4)] + [imeCase(1500, 10**5, True), imeCase(1499, 10**5, True), imeCase(1000, 10**5, False)])

# ======================= 1157 =======================
def majorityChecker(arr, queries):
    n = len(arr); size = 1
    while size < n: size *= 2
    tv, tc = [0] * (2 * size), [0] * (2 * size)
    for i, v in enumerate(arr): tv[size + i], tc[size + i] = v, 1
    def merge(v1, c1, v2, c2):
        if v1 == v2: return v1, c1 + c2
        return (v1, c1 - c2) if c1 >= c2 else (v2, c2 - c1)
    for i in range(size - 1, 0, -1):
        tv[i], tc[i] = merge(tv[2 * i], tc[2 * i], tv[2 * i + 1], tc[2 * i + 1])
    pos = defaultdict(list)
    for i, v in enumerate(arr): pos[v].append(i)
    out = []
    for l, r, th in queries:
        v, c = 0, 0; lo, hi = l + size, r + size + 1
        while lo < hi:
            if lo & 1: v, c = merge(v, c, tv[lo], tc[lo]); lo += 1
            if hi & 1: hi -= 1; v, c = merge(v, c, tv[hi], tc[hi])
            lo //= 2; hi //= 2
        p = pos.get(v, [])
        cnt = bisect.bisect_right(p, r) - bisect.bisect_left(p, l)
        out.append(v if cnt >= th else -1)
    return out
def mc_b(arr, queries):
    out = []
    for l, r, th in queries:
        v, c = Counter(arr[l:r + 1]).most_common(1)[0]
        out.append(v if c >= th else -1)
    return out
def mcCase(n, vals, q):
    a = [R.choice(vals) for _ in range(n)]; qs = []
    for _ in range(q):
        l = ri(0, n - 1); r = ri(l, n - 1); ln = r - l + 1
        qs.append([l, r, ri(ln // 2 + 1, max(ln // 2 + 1, min(ln, ln // 2 + 3)))])
    return [a, qs]
check(majorityChecker, mc_b, lambda: mcCase(ri(1, 10), [1, 1, 1, 2, 3], 6))
P(1157, "majorityChecker", [["arr", "number[]"], ["queries", "number[][]"]], "number[]",
"""Answer queries on a fixed array `arr`. Query `[left, right, threshold]` asks for the element that occurs at least `threshold` times in `arr[left..right]` (inclusive), or -1 if no element does. It is guaranteed that `2 · threshold > right - left + 1`, so at most one element qualifies. Return the answers in order.

Constraints: 1 ≤ arr.length ≤ 2500, 1 ≤ arr[i] ≤ 2 · 10⁴, 1 ≤ queries.length ≤ 300, 0 ≤ left ≤ right < arr.length, right - left + 1 < 2 · threshold ≤ 2 · (right - left + 1).""", majorityChecker,
 [[[1, 1, 2, 2, 1, 1], [[0, 5, 4], [0, 3, 3], [2, 3, 2]]], [[3, 1, 3], [[0, 0, 1], [0, 2, 2], [0, 2, 3], [1, 2, 2]]], [[7], [[0, 0, 1]]]]
 + [mcCase(ri(5, 60), [1, 1, 1, 2, 3, 4], 30) for _ in range(4)] + [mcCase(2500, [5] * 6 + list(range(1, 20001, 997)), 300), mcCase(1500, [9, 9, 8], 300)])

# ======================= 1170 =======================
def fsm(s): return s.count(min(s))
def numSmallerByFrequency(queries, words):
    fw = sorted(fsm(w) for w in words)
    return [len(fw) - bisect.bisect_right(fw, fsm(q)) for q in queries]
def nsf_b(queries, words): return [sum(fsm(q) < fsm(w) for w in words) for q in queries]
check(numSmallerByFrequency, nsf_b, lambda: [[word(ri(1, 6)) for _ in range(4)], [word(ri(1, 6)) for _ in range(5)]])
P(1170, "numSmallerByFrequency", [["queries", "string[]"], ["words", "string[]"]], "number[]",
"""For a non-empty string `s`, let `f(s)` be how many times its smallest letter (in alphabetical order) occurs in it; for example `f("dcce") = 2`. For each `queries[i]`, count the words `w` in `words` with `f(queries[i]) < f(w)`. Return the counts in order.

Constraints: 1 ≤ queries.length, words.length ≤ 1500, 1 ≤ queries[i].length, words[j].length ≤ 10, all strings lowercase.""", numSmallerByFrequency,
 [[["cbd"], ["zaaaz"]], [["bbb", "cc"], ["a", "aa", "aaa", "aaaa"]], [["a"], ["b"]]]
 + [[[word(ri(1, 10), "abcde") for _ in range(ri(1, 30))], [word(ri(1, 10), "abcde") for _ in range(ri(1, 30))]] for _ in range(5)]
 + [[[word(ri(1, 10), "abcd") for _ in range(1500)], [word(ri(1, 10), AZ[:6]) for _ in range(1500)]]])

# ======================= 1198 (Premium) =======================
def smallestCommonElement(mat):
    cnt = Counter(x for row in mat for x in row)
    for x in mat[0]:
        if cnt[x] == len(mat): return x
    return -1
def sce_b(mat):
    s = set(mat[0])
    for row in mat[1:]: s &= set(row)
    return min(s) if s else -1
def sceCase(m, n, hi, common):
    if not common: return [[sarr(n, 1, hi) for _ in range(m)]]
    c = ri(1, hi); pool = [x for x in range(1, hi + 1) if x != c]
    return [[sorted(R.sample(pool, n - 1) + [c]) for _ in range(m)]]
check(smallestCommonElement, sce_b, lambda: sceCase(ri(1, 4), ri(1, 5), 10, R.random() < .5))
P(1198, "smallestCommonElement", [["mat", "number[][]"]], "number",
"""Every row of the `m x n` matrix `mat` is sorted in strictly increasing order. Return the smallest value that appears in every row, or -1 if there is none.

Constraints: 1 ≤ m, n ≤ 500, 1 ≤ mat[i][j] ≤ 10⁴, each row strictly increasing.""", smallestCommonElement,
 [[[[1, 2, 3, 4, 5], [2, 4, 5, 8, 10], [3, 5, 7, 9, 11], [1, 3, 5, 7, 9]]], [[[1, 2, 3], [2, 3, 4], [2, 3, 5]]], [[[1, 2], [3, 4]]], [[[6, 9]]]]
 + [sceCase(ri(1, 20), ri(1, 20), 40, R.random() < .7) for _ in range(4)] + [sceCase(60, 60, 10**4, True), sceCase(60, 60, 200, False)])

# ======================= 1201 =======================
def nthUglyNumber(n, a, b, c):
    lcm = lambda x, y: x * y // math.gcd(x, y)
    ab, ac, bc = lcm(a, b), lcm(a, c), lcm(b, c); abc = lcm(ab, c)
    cnt = lambda m: m // a + m // b + m // c - m // ab - m // ac - m // bc + m // abc
    lo, hi = 1, n * min(a, b, c)
    while lo < hi:
        m = (lo + hi) // 2
        if cnt(m) >= n: hi = m
        else: lo = m + 1
    return lo
def nu_b(n, a, b, c):
    x = 0
    while n:
        x += 1
        if x % a == 0 or x % b == 0 or x % c == 0: n -= 1
    return x
check(nthUglyNumber, nu_b, lambda: [ri(1, 30), ri(1, 12), ri(1, 12), ri(1, 12)])
def nuCase():
    a, b, c = ri(1, 10**9), ri(1, 10**9), ri(1, 10**5)
    if a * b * c > 10**18: a = ri(1, 10**4)
    return [ri(1, 2 * 10**9 // min(a, b, c)), a, b, c]
P(1201, "nthUglyNumber", [["n", "number"], ["a", "number"], ["b", "number"], ["c", "number"]], "number",
"""Call a positive integer ugly if it is divisible by `a`, by `b` or by `c`. Return the `n`-th smallest ugly number.

Constraints: 1 ≤ n, a, b, c ≤ 10⁹, a · b · c ≤ 10¹⁸, the answer is at most 2 · 10⁹.""", nthUglyNumber,
 [[3, 2, 3, 5], [4, 2, 3, 4], [5, 2, 11, 13], [1, 7, 7, 7], [1000000000, 2, 217983653, 336916467], [10, 1, 1000000000, 1000000000]]
 + [nuCase() for _ in range(5)] + [[ri(1, 1000), ri(1, 30), ri(1, 30), ri(1, 30)]])

# ======================= 1213 (Premium) =======================
def arraysIntersection(arr1, arr2, arr3):
    i = j = k = 0; out = []
    while i < len(arr1) and j < len(arr2) and k < len(arr3):
        if arr1[i] == arr2[j] == arr3[k]: out.append(arr1[i]); i += 1; j += 1; k += 1
        else:
            m = max(arr1[i], arr2[j], arr3[k])
            if arr1[i] < m: i += 1
            if arr2[j] < m: j += 1
            if arr3[k] < m: k += 1
    return out
def ai_b(arr1, arr2, arr3): return sorted(set(arr1) & set(arr2) & set(arr3))
check(arraysIntersection, ai_b, lambda: [sarr(ri(1, 8), 1, 12) for _ in range(3)])
P(1213, "arraysIntersection", [["arr1", "number[]"], ["arr2", "number[]"], ["arr3", "number[]"]], "number[]",
"""Three arrays are each sorted in strictly increasing order. Return, in increasing order, the integers that appear in all three.

Constraints: 1 ≤ arr1.length, arr2.length, arr3.length ≤ 1000, 1 ≤ arr1[i], arr2[i], arr3[i] ≤ 2000.""", arraysIntersection,
 [[[1, 2, 3, 4, 5], [1, 2, 5, 7, 9], [1, 3, 4, 5, 8]], [[197, 418, 523, 876, 1356], [501, 880, 1593, 1710, 1870], [521, 682, 1337, 1395, 1764]], [[4], [4], [4]]]
 + [[sarr(ri(1, 30), 1, 40) for _ in range(3)] for _ in range(4)] + [[sarr(1000, 1, 2000) for _ in range(3)], [sarr(1000, 1, 1200) for _ in range(3)]])

# ======================= 1231 (Premium) =======================
def maximizeSweetness(sweetness, k):
    lo, hi = min(sweetness), sum(sweetness) // (k + 1)
    while lo < hi:
        m = (lo + hi + 1) // 2; pieces = cur = 0
        for s in sweetness:
            cur += s
            if cur >= m: pieces += 1; cur = 0
        if pieces >= k + 1: lo = m
        else: hi = m - 1
    return lo
def ms_b(sweetness, k):
    n = len(sweetness); best = 0
    for cuts in combinations(range(1, n), k):
        b = (0,) + cuts + (n,)
        best = max(best, min(sum(sweetness[b[i]:b[i + 1]]) for i in range(k + 1)))
    return best
check(maximizeSweetness, ms_b, lambda: (lambda n: [arr(n, 1, 9), ri(0, n - 1)])(ri(1, 7)))
P(1231, "maximizeSweetness", [["sweetness", "number[]"], ["k", "number"]], "number",
"""A chocolate bar is a row of chunks; `sweetness[i]` is the sweetness of chunk `i`. You cut it with exactly `k` cuts into `k + 1` non-empty pieces of consecutive chunks, give `k` pieces to your friends and keep the piece with the smallest total sweetness for yourself. Return the largest total sweetness you can guarantee for your piece by choosing the cuts well.

Constraints: 0 ≤ k < sweetness.length ≤ 2500, 1 ≤ sweetness[i] ≤ 10⁵.""", maximizeSweetness,
 [[[1, 2, 3, 4, 5, 6, 7, 8, 9], 5], [[5, 6, 7, 8, 9, 1, 2, 3, 4], 8], [[1, 2, 2, 1, 2, 2, 1, 2, 2], 2], [[4], 0], [[3, 1, 4], 0]]
 + [(lambda n: [arr(n, 1, 100), ri(0, n - 1)])(ri(1, 100)) for _ in range(4)] + [[arr(2500, 1, 10**5), 37], [arr(1500, 1, 10**5), 1499]])

# ======================= 1268 =======================
def suggestedProducts(products, searchWord):
    p = sorted(products); out = []
    for i in range(1, len(searchWord) + 1):
        pre = searchWord[:i]; j = bisect.bisect_left(p, pre)
        out.append([w for w in p[j:j + 3] if w.startswith(pre)])
    return out
def sp_b(products, searchWord):
    return [sorted(w for w in products if w.startswith(searchWord[:i]))[:3] for i in range(1, len(searchWord) + 1)]
def spCase(n, ln, abc, wl):
    return [list({word(ri(1, ln), abc) for _ in range(n)}), word(wl, abc)]
check(suggestedProducts, sp_b, lambda: spCase(ri(1, 10), 4, "ab", ri(1, 4)))
P(1268, "suggestedProducts", [["products", "string[]"], ["searchWord", "string"]], "string[][]",
"""You type `searchWord` one letter at a time. After each letter, the system suggests up to three products from `products` that start with the letters typed so far; if more than three match, it shows the three lexicographically smallest. Return the list of suggestion lists, one per typed letter, each sorted lexicographically.

Constraints: 1 ≤ products.length ≤ 1000, 1 ≤ products[i].length ≤ 12, all products distinct, 1 ≤ searchWord.length ≤ 100, all strings lowercase.""", suggestedProducts,
 [[["mobile", "mouse", "moneypot", "monitor", "mousepad"], "mouse"], [["havana"], "tatiana"], [["bags", "baggage", "banner", "box", "cloths"], "bags"]]
 + [spCase(ri(1, 40), 6, "abc", ri(1, 7)) for _ in range(5)] + [spCase(1000, 12, "ab", 100), spCase(1000, 12, "abcd", 12)])

# ======================= 1283 =======================
def smallestDivisor(nums, threshold):
    lo, hi = 1, max(nums)
    while lo < hi:
        m = (lo + hi) // 2
        if sum((x + m - 1) // m for x in nums) <= threshold: hi = m
        else: lo = m + 1
    return lo
def sd_b(nums, threshold):
    d = 1
    while sum(-(-x // d) for x in nums) > threshold: d += 1
    return d
def sdCase(n, hi, extra): return [arr(n, 1, hi), n + ri(0, extra)]
check(smallestDivisor, sd_b, lambda: sdCase(ri(1, 6), 30, 20))
P(1283, "smallestDivisor", [["nums", "number[]"], ["threshold", "number"]], "number",
"""Pick a positive integer divisor `d`, divide every element of `nums` by it, rounding each result up, and add the results. Return the smallest `d` for which this sum is at most `threshold`.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁶, nums.length ≤ threshold ≤ 10⁶.""", smallestDivisor,
 [[[1, 2, 5, 9], 6], [[44, 22, 33, 11, 1], 5], [[21212, 10101, 12121], 1000000], [[7], 1], [[1, 1, 1], 3]]
 + [sdCase(ri(1, 100), 1000, 300) for _ in range(4)] + [sdCase(2500, 10**6, 10**5), [arr(1500, 1, 10**6), 1500]])

# ======================= 1300 =======================
def findBestValue(arr, target):
    a = sorted(arr); n = len(a); pre = [0] + list(accumulate(a))
    def total(v):
        i = bisect.bisect_right(a, v); return pre[i] + (n - i) * v
    lo, hi = 0, a[-1]
    while lo < hi:   # smallest v with total(v) >= target
        m = (lo + hi) // 2
        if total(m) >= target: hi = m
        else: lo = m + 1
    best = lo
    if lo > 0 and abs(total(lo - 1) - target) <= abs(total(lo) - target): best = lo - 1
    return best
def fbv_b(arr, target):
    return min(range(max(arr) + 1), key=lambda v: (abs(sum(min(x, v) for x in arr) - target), v))
check(findBestValue, fbv_b, lambda: [arr(ri(1, 6), 1, 20), ri(1, 100)])
P(1300, "findBestValue", [["arr", "number[]"], ["target", "number"]], "number",
"""Choose an integer `value`, then replace every element of `arr` greater than `value` by `value`. Return the `value` that makes the sum of the resulting array as close as possible to `target` (smallest absolute difference). If several values tie, return the smallest of them. `value` need not be an element of `arr`.

Constraints: 1 ≤ arr.length ≤ 2000, 1 ≤ arr[i], target ≤ 10⁵.""", findBestValue,
 [[[4, 9, 3], 10], [[2, 3, 5], 10], [[60864, 25176, 27249, 21296, 20204], 56803], [[1], 1], [[5, 5], 1], [[1, 1, 1], 100000]]
 + [[arr(ri(1, 100), 1, 1000), ri(1, 10**5)] for _ in range(4)] + [[arr(2000, 1, 10**5), ri(1, 10**5)], [arr(1500, 1, 10**5), 99999]])

# ======================= 1337 =======================
def kWeakestRows(mat, k):
    st = sorted(range(len(mat)), key=lambda i: (bisect.bisect_left([-x for x in mat[i]], 0), i))
    return st[:k]
def kw_b(mat, k): return sorted(range(len(mat)), key=lambda i: (sum(mat[i]), i))[:k]
def kwCase(m, n):
    mat = []
    for _ in range(m):
        s = ri(0, n); mat.append([1] * s + [0] * (n - s))
    return [mat, ri(1, m)]
check(kWeakestRows, kw_b, lambda: kwCase(ri(2, 6), ri(2, 6)))
P(1337, "kWeakestRows", [["mat", "number[][]"], ["k", "number"]], "number[]",
"""`mat` is an `m x n` binary matrix in which each row is some ones (soldiers) followed by zeros (civilians). Row `i` is weaker than row `j` if it has fewer soldiers, or the same number and `i < j`. Return the indices of the `k` weakest rows, from weakest to strongest.

Constraints: 2 ≤ m, n ≤ 100, 1 ≤ k ≤ m, each row is ones followed by zeros.""", kWeakestRows,
 [[[[1, 1, 0, 0, 0], [1, 1, 1, 1, 0], [1, 0, 0, 0, 0], [1, 1, 0, 0, 0], [1, 1, 1, 1, 1]], 3], [[[1, 0, 0, 0], [1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0]], 2], [[[0, 0], [0, 0]], 2]]
 + [kwCase(ri(2, 15), ri(2, 15)) for _ in range(5)] + [kwCase(100, 100), [[[1] * 60 for _ in range(60)], 60]])

# ======================= 1348 =======================
FREQ = {"minute": 60, "hour": 3600, "day": 86400}
def tweetCounts(ops, strs, nums):
    rec, out = defaultdict(list), []
    for op, s, a in zip(ops, strs, nums):
        if op == "recordTweet": bisect.insort(rec[s[0]], a[0])
        else:
            step, ts = FREQ[s[0]], rec[s[1]]; st, en = a; row = []
            for lo in range(st, en + 1, step):
                hi = min(en, lo + step - 1)
                row.append(bisect.bisect_right(ts, hi) - bisect.bisect_left(ts, lo))
            out.append(row)
    return out
def tc_b(ops, strs, nums):
    rec, out = [], []
    for op, s, a in zip(ops, strs, nums):
        if op == "recordTweet": rec.append((s[0], a[0]))
        else:
            step = FREQ[s[0]]; st, en = a
            row = [0] * ((en - st) // step + 1)
            for nm, t in rec:
                if nm == s[1] and st <= t <= en: row[(t - st) // step] += 1
            out.append(row)
    return out
def tcCase(m, tmax, span, names):
    ops, strs, nums = [], [], []
    for _ in range(m):
        nm = R.choice(names)
        if R.random() < .7: ops.append("recordTweet"); strs.append([nm]); nums.append([ri(0, tmax)])
        else:
            st = ri(0, tmax); ops.append("getTweetCountsPerFrequency")
            strs.append([R.choice(list(FREQ)), nm]); nums.append([st, st + ri(0, span)])
    return [ops, strs, nums]
check(tweetCounts, tc_b, lambda: tcCase(ri(1, 12), 200, 150, ["a", "b"]))
P(1348, "tweetCounts", [["ops", "string[]"], ["strs", "string[][]"], ["nums", "number[][]"]], "number[][]",
"""Count tweets by time period. Operation `i` is `ops[i]` with string arguments `strs[i]` and number arguments `nums[i]`:

- `"recordTweet"`, `strs[i] = [tweetName]`, `nums[i] = [time]`: record a tweet named `tweetName` posted at second `time`.
- `"getTweetCountsPerFrequency"`, `strs[i] = [freq, tweetName]`, `nums[i] = [startTime, endTime]`: `freq` is `"minute"`, `"hour"` or `"day"` (chunks of 60, 3600 or 86400 seconds). Split `[startTime, endTime]` into consecutive chunks of that size starting at `startTime`; the last chunk may be shorter and ends at `endTime`. Output the list of how many tweets named `tweetName` fall in each chunk (all bounds inclusive).

Return the outputs of the `"getTweetCountsPerFrequency"` operations in order.

Constraints: 1 ≤ ops.length ≤ 500, 0 ≤ time, startTime ≤ endTime ≤ 10⁹, endTime - startTime ≤ 10⁴, names are 1 to 10 lowercase letters.""", tweetCounts,
 [[["recordTweet", "recordTweet", "recordTweet", "getTweetCountsPerFrequency", "getTweetCountsPerFrequency", "recordTweet", "getTweetCountsPerFrequency"],
   [["tw"], ["tw"], ["tw"], ["minute", "tw"], ["minute", "tw"], ["tw"], ["hour", "tw"]], [[0], [60], [10], [0, 59], [0, 60], [120], [0, 210]]],
  [["recordTweet", "getTweetCountsPerFrequency", "getTweetCountsPerFrequency"], [["a"], ["day", "a"], ["minute", "b"]], [[5], [5, 5], [0, 130]]],
  [["recordTweet", "recordTweet", "getTweetCountsPerFrequency"], [["x"], ["x"], ["minute", "x"]], [[59], [60], [0, 119]]]]
 + [tcCase(ri(5, 60), 500, 400, ["a", "b", "c"]) for _ in range(4)] + [tcCase(500, 10**5, 2000, ["alpha", "beta"]), tcCase(60, 10**9, 10**4, ["z"])])

# ======================= 1351 =======================
def countNegatives(grid):
    n, c, tot = len(grid[0]), len(grid[0]), 0
    for row in grid:
        while c > 0 and row[c - 1] < 0: c -= 1
        tot += n - c
    return tot
def cn_b(grid): return sum(x < 0 for row in grid for x in row)
def cnCase(m, n, lo, hi):
    g = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            cap = hi
            if i: cap = min(cap, g[i - 1][j])
            if j: cap = min(cap, g[i][j - 1])
            g[i][j] = ri(max(lo, cap - 4), cap)
    return [g]
check(countNegatives, cn_b, lambda: cnCase(ri(1, 5), ri(1, 5), -6, 6))
P(1351, "countNegatives", [["grid", "number[][]"]], "number",
"""Every row and every column of the `m x n` matrix `grid` is sorted in non-increasing order. Return how many of its values are negative. An O(m + n) solution exists.

Constraints: 1 ≤ m, n ≤ 70, -100 ≤ grid[i][j] ≤ 100.""", countNegatives,
 [[[[4, 3, 2, -1], [3, 2, 1, -1], [1, 1, -1, -2], [-1, -1, -2, -3]]], [[[3, 2], [1, 0]]], [[[-1]]], [[[5, 1, 0], [-5, -5, -5]]]]
 + [cnCase(ri(1, 15), ri(1, 15), -100, 100) for _ in range(4)] + [cnCase(70, 70, -100, 100), [[[-1] * 50 for _ in range(50)]]])

dump(__file__)

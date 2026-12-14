from pk import *

class BIT:
    def __init__(s, n): s.n = n; s.t = [0] * (n + 1)
    def add(s, i, v=1):
        i += 1
        while i <= s.n: s.t[i] += v; i += i & -i
    def sum(s, i):  # sum of [0, i)
        r = 0
        while i > 0: r += s.t[i]; i -= i & -i
        return r

def perm(n): p = list(range(n)); R.shuffle(p); return p
def sarr(n, lo, hi): return sorted(arr(n, lo, hi))

# ======================= 2080 =======================
def rangeFreqQuery(arr_, queries):
    pos = defaultdict(list)
    for i, v in enumerate(arr_): pos[v].append(i)
    out = []
    for l, r, v in queries:
        p = pos.get(v, [])
        out.append(bisect.bisect_right(p, r) - bisect.bisect_left(p, l))
    return out
def rfq_b(arr_, queries): return [arr_[l:r + 1].count(v) for l, r, v in queries]
def rfqCase(n, q, hi):
    a = arr(n, 1, hi); qs = []
    for _ in range(q):
        l = ri(0, n - 1); qs.append([l, ri(l, n - 1), ri(1, hi + 1)])
    return [a, qs]
check(rangeFreqQuery, rfq_b, lambda: rfqCase(ri(1, 10), ri(1, 6), 4))
P(2080, "rangeFreqQuery", [["arr", "number[]"], ["queries", "number[][]"]], "number[]",
"""You are given a fixed array `arr` and many queries. For each query `[left, right, value]`, count how many indices `i` with `left ≤ i ≤ right` have `arr[i] == value`. Return the counts in query order.

This replaces a class that is built once from `arr` and then answers `query(left, right, value)` calls; each query should be fast (about O(log n)).

Constraints: 1 ≤ arr.length ≤ 2000, 1 ≤ arr[i] ≤ 10⁴, 1 ≤ queries.length ≤ 1000, 0 ≤ left ≤ right < arr.length, 1 ≤ value ≤ 10⁴.""", rangeFreqQuery,
 [[[12, 33, 4, 56, 22, 2, 34, 33, 22, 12, 34, 56], [[1, 2, 4], [0, 11, 33], [3, 9, 22]]],
  [[5], [[0, 0, 5], [0, 0, 6]]], [[1, 1, 2, 1], [[0, 3, 1], [1, 2, 1], [2, 2, 1]]],
  [[7, 7, 7, 7], [[0, 3, 7], [1, 2, 7], [3, 3, 8]]]]
 + [rfqCase(ri(5, 60), ri(5, 30), ri(2, 10)) for _ in range(4)]
 + [rfqCase(2000, 1000, 30), rfqCase(600, 300, 10000)])

# ======================= 2089 =======================
def targetIndices(nums, target):
    lt = sum(x < target for x in nums); eq = nums.count(target)
    return list(range(lt, lt + eq))
def ti_b(nums, target): s = sorted(nums); return [i for i, x in enumerate(s) if x == target]
check(targetIndices, ti_b, lambda: [arr(ri(1, 8), 1, 5), ri(1, 6)])
P(2089, "targetIndices", [["nums", "number[]"], ["target", "number"]], "number[]",
"""Sort `nums` in non-decreasing order. Return the list of indices (in the sorted array) whose value equals `target`, in increasing order. Return an empty list if `target` does not occur.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i], target ≤ 100.""", targetIndices,
 [[[3, 1, 4, 3, 2], 3], [[5, 2, 8], 2], [[6, 6, 6], 7], [[1], 1], [[9, 9, 9, 9], 9]]
 + [[arr(ri(1, 30), 1, 10), ri(1, 10)] for _ in range(4)] + [[arr(100, 1, 100), 50], [arr(100, 1, 3), 2]])

# ======================= 2111 =======================
def kIncreasing(arr_, k):
    n = len(arr_); keep = 0
    for s in range(k):
        t = []
        for x in arr_[s::k]:
            j = bisect.bisect_right(t, x)
            if j == len(t): t.append(x)
            else: t[j] = x
        keep += len(t)
    return n - keep
def ki_b(arr_, k):
    tot = 0
    for s in range(k):
        c = arr_[s::k]; d = [1] * len(c)
        for i in range(len(c)):
            for j in range(i):
                if c[j] <= c[i]: d[i] = max(d[i], d[j] + 1)
        tot += len(c) - max(d)
    return tot
check(kIncreasing, ki_b, lambda: (lambda n: [arr(n, 1, 6), ri(1, n)])(ri(1, 12)))
P(2111, "kIncreasing", [["arr", "number[]"], ["k", "number"]], "number",
"""An array is called K-increasing if `arr[i - k] ≤ arr[i]` holds for every index `i` with `k ≤ i < n`. In one operation you may pick any index and change its value to any positive integer. Return the minimum number of operations needed to make `arr` K-increasing.

Constraints: 1 ≤ arr.length ≤ 3000, 1 ≤ arr[i] ≤ 10⁵, 1 ≤ k ≤ arr.length.""", kIncreasing,
 [[[5, 4, 3, 2, 1], 1], [[4, 1, 5, 2, 6, 2], 2], [[4, 1, 5, 2, 6, 2], 3], [[1], 1], [[3, 3, 3, 3], 2], [[9, 8, 7], 3]]
 + [(lambda n: [arr(n, 1, 20), ri(1, n)])(ri(5, 50)) for _ in range(4)]
 + [[arr(3000, 1, 10**5), 1], [arr(3000, 1, 100), 7]])

# ======================= 2137 (Premium) =======================
def equalizeWater(buckets, loss):
    b = sorted(buckets); n = len(b); f = (100 - loss) / 100; S = sum(b); pre = 0
    for i in range(1, n + 1):
        pre += b[i - 1]
        if i == n: return round(S / n, 9)
        L = b[i]
        if i * L - pre > f * (S - pre - (n - i) * L):
            return round((pre + f * (S - pre)) / (i + f * (n - i)), 9)
def ew_b(buckets, loss):
    f = (100 - loss) / 100; lo, hi = 0.0, float(max(buckets))
    for _ in range(100):
        m = (lo + hi) / 2
        give = sum(x - m for x in buckets if x > m); need = sum(m - x for x in buckets if x < m)
        if give * f >= need: lo = m
        else: hi = m
    return lo
for _ in range(300):
    a, l = [arr(ri(1, 6), 0, 20), ri(0, 99)]
    assert abs(equalizeWater(a, l) - ew_b(a, l)) < 1e-6, (a, l)
assert equalizeWater([1, 2, 7], 80) == 2.0
P(2137, "equalizeWater", [["buckets", "number[]"], ["loss", "number"]], "number",
"""`buckets[i]` is the amount of water in bucket `i`. You may pour any amount (not necessarily an integer) of water from any bucket into any other bucket, as often as you like. Each time you pour `k` units, `loss` percent of `k` is spilled and lost, so only `k · (100 - loss) / 100` units arrive.

Return the largest amount of water every bucket can hold once all buckets contain the same amount. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ buckets.length ≤ 3000, 0 ≤ buckets[i] ≤ 10⁵, 0 ≤ loss ≤ 99.""", equalizeWater,
 [[[1, 2, 7], 80], [[2, 4, 6], 50], [[3, 3, 3, 3], 40], [[5], 0], [[0, 10], 0], [[0, 0, 100], 99]]
 + [[arr(ri(2, 40), 0, 100), ri(0, 99)] for _ in range(4)]
 + [[arr(3000, 0, 10**5), 37], [arr(3000, 0, 10**5), 0]], cmp="float")

# ======================= 2141 =======================
def maxRunTime(n, batteries):
    lo, hi = 0, sum(batteries) // n
    while lo < hi:
        m = (lo + hi + 1) // 2
        if sum(min(b, m) for b in batteries) >= n * m: lo = m
        else: hi = m - 1
    return lo
def mrt_b(n, batteries):
    b = sorted(batteries); s = sum(b)
    while b[-1] > s // n: s -= b.pop(); n -= 1
    return s // n
check(maxRunTime, mrt_b, lambda: (lambda n: [n, arr(ri(n, n + 5), 1, 15)])(ri(1, 5)))
P(2141, "maxRunTime", [["n", "number"], ["batteries", "number[]"]], "number",
"""You have `n` computers and some batteries; battery `i` can power a computer for `batteries[i]` minutes. You want all `n` computers to run at the same time. At the start each computer gets at most one battery; at any integer minute you may swap batteries between computers or swap in an unused one (swapping takes no time). Batteries cannot be recharged.

Return the maximum number of minutes all `n` computers can run simultaneously.

Constraints: 1 ≤ n ≤ batteries.length ≤ 2000, 1 ≤ batteries[i] ≤ 10⁹.""", maxRunTime,
 [[2, [3, 3, 3]], [2, [1, 1, 1, 1]], [3, [10, 10, 3, 5]], [1, [7]], [3, [1, 1, 100]], [2, [5, 5]]]
 + [(lambda n: [n, arr(ri(n, n + 20), 1, 50)])(ri(1, 10)) for _ in range(4)]
 + [[700, arr(1500, 1, 10**9)], [50, arr(2000, 1, 10**5)]])

# ======================= 2179 =======================
def goodTriplets(nums1, nums2):
    n = len(nums1); p2 = [0] * n
    for i, v in enumerate(nums2): p2[v] = i
    A = [p2[v] for v in nums1]; bit = BIT(n); tot = 0
    for j, v in enumerate(A):
        left = bit.sum(v); right = (n - 1 - v) - (j - left)
        tot += left * right; bit.add(v)
    return tot
def gt_b(nums1, nums2):
    p1 = {v: i for i, v in enumerate(nums1)}; p2 = {v: i for i, v in enumerate(nums2)}
    return sum(1 for x, y, z in permutations(range(len(nums1)), 3) if p1[x] < p1[y] < p1[z] and p2[x] < p2[y] < p2[z])
check(goodTriplets, gt_b, lambda: (lambda n: [perm(n), perm(n)])(ri(3, 7)))
P(2179, "goodTriplets", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` are two permutations of `0, 1, ..., n - 1`. A good triplet is a set of three distinct values `x, y, z` that appear in the order x, y, z (left to right) in both arrays. Return the number of good triplets.

Constraints: 3 ≤ n ≤ 2000.""", goodTriplets,
 [[[2, 0, 1, 3], [0, 1, 2, 3]], [[4, 0, 1, 3, 2], [4, 1, 0, 2, 3]], [[0, 1, 2], [2, 1, 0]], [[0, 1, 2], [0, 1, 2]]]
 + [(lambda n: [perm(n), perm(n)])(ri(5, 40)) for _ in range(4)]
 + [[list(range(1500)), list(range(1500))], [perm(2000), perm(2000)]])

# ======================= 2187 =======================
def minimumTime(time, totalTrips):
    lo, hi = 1, min(time) * totalTrips
    while lo < hi:
        m = (lo + hi) // 2
        if sum(m // t for t in time) >= totalTrips: hi = m
        else: lo = m + 1
    return lo
def mt_b(time, totalTrips):
    t = 0
    while sum(t // x for x in time) < totalTrips: t += 1
    return t
check(minimumTime, mt_b, lambda: [arr(ri(1, 5), 1, 8), ri(1, 20)])
P(2187, "minimumTime", [["time", "number[]"], ["totalTrips", "number"]], "number",
"""Bus `i` needs `time[i]` time units for one trip, and starts its next trip immediately after finishing the previous one. All buses run independently and start at time 0. Return the minimum time by which the buses have finished at least `totalTrips` trips in total.

Constraints: 1 ≤ time.length ≤ 3000, 1 ≤ time[i], totalTrips ≤ 10⁷.""", minimumTime,
 [[[1, 2, 3], 5], [[2], 1], [[3, 5], 4], [[7], 10**7], [[1, 1, 1], 3]]
 + [[arr(ri(1, 30), 1, 100), ri(1, 1000)] for _ in range(4)]
 + [[arr(2000, 1, 10**7), 10**7], [arr(3000, 1, 1000), 9999999]])

# ======================= 2223 =======================
def sumScores(s):
    n = len(s); z = [0] * n; z[0] = n; l = r = 0
    for i in range(1, n):
        if i < r: z[i] = min(r - i, z[i - l])
        while i + z[i] < n and s[z[i]] == s[i + z[i]]: z[i] += 1
        if i + z[i] > r: l, r = i, i + z[i]
    return sum(z)
def ss_b(s):
    t = 0
    for i in range(len(s)):
        k = 0
        while i + k < len(s) and s[k] == s[i + k]: k += 1
        t += k
    return t
check(sumScores, ss_b, lambda: [word(ri(1, 12), "ab")])
P(2223, "sumScores", [["s", "string"]], "number",
"""A string `s` of length `n` is built by prepending one character at a time, so after `i` steps you have the string `s_i`, the last `i` characters of `s`. The score of `s_i` is the length of the longest common prefix of `s_i` and `s`. Return the sum of the scores of `s_1, s_2, ..., s_n`.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of lowercase English letters.""", sumScores,
 [["babab"], ["azbazbzaz"], ["a"], ["aaaa"], ["abc"]]
 + [[word(ri(5, 60), "ab")] for _ in range(4)]
 + [["a" * 10000], [word(10000, "ab")], ["ab" * 4999 + "c"]])

# ======================= 2226 =======================
def maximumCandies(candies, k):
    lo, hi = 0, sum(candies) // k
    while lo < hi:
        m = (lo + hi + 1) // 2
        if sum(c // m for c in candies) >= k: lo = m
        else: hi = m - 1
    return lo
def mc_b(candies, k):
    for c in range(max(candies), 0, -1):
        if sum(x // c for x in candies) >= k: return c
    return 0
check(maximumCandies, mc_b, lambda: [arr(ri(1, 6), 1, 15), ri(1, 20)])
P(2226, "maximumCandies", [["candies", "number[]"], ["k", "number"]], "number",
"""`candies[i]` is the size of pile `i`. You may split any pile into smaller piles, but you cannot merge piles. Give each of `k` children exactly one pile so that every child gets the same number of candies (some piles may stay unused). Return the maximum number of candies each child can get; this may be 0.

Constraints: 1 ≤ candies.length ≤ 2000, 1 ≤ candies[i] ≤ 10⁷, 1 ≤ k ≤ 10¹².""", maximumCandies,
 [[[5, 8, 6], 3], [[2, 5], 11], [[10], 3], [[1], 1], [[4, 4, 4], 4]]
 + [[arr(ri(1, 30), 1, 100), ri(1, 300)] for _ in range(4)]
 + [[arr(2000, 1, 10**7), 10**12], [arr(2000, 1, 1000), 12345]])

# ======================= 2250 =======================
def countRectangles(rectangles, points):
    by = defaultdict(list)
    for l, h in rectangles: by[h].append(l)
    for h in by: by[h].sort()
    out = []
    for x, y in points:
        c = 0
        for h in range(y, 101):
            if h in by: c += len(by[h]) - bisect.bisect_left(by[h], x)
        out.append(c)
    return out
def cr_b(rectangles, points): return [sum(1 for l, h in rectangles if x <= l and y <= h) for x, y in points]
def crCase(n, m, L): return [[[ri(1, L), ri(1, 100)] for _ in range(n)], [[ri(1, L), ri(1, 100)] for _ in range(m)]]
check(countRectangles, cr_b, lambda: crCase(ri(1, 8), ri(1, 5), 10))
P(2250, "countRectangles", [["rectangles", "number[][]"], ["points", "number[][]"]], "number[]",
"""Each rectangle `[l, h]` has corners `(0, 0)` and `(l, h)`. A point `(x, y)` lies in the rectangle if `0 ≤ x ≤ l` and `0 ≤ y ≤ h` (points on the border count). For each point in `points`, count the rectangles that contain it. Return the counts in order.

Constraints: 1 ≤ rectangles.length ≤ 800, 1 ≤ points.length ≤ 500, 1 ≤ l, x ≤ 10⁹, 1 ≤ h, y ≤ 100.""", countRectangles,
 [[[[1, 2], [2, 3], [2, 5]], [[2, 1], [1, 4]]], [[[1, 1], [2, 2], [3, 3]], [[1, 3], [1, 1]]], [[[5, 5]], [[5, 5], [6, 5], [5, 6]]]]
 + [crCase(ri(5, 40), ri(5, 40), 30) for _ in range(4)]
 + [crCase(800, 500, 10**9), crCase(600, 300, 1000)])

# ======================= 2258 =======================
def _fireTimes(grid):
    m, n = len(grid), len(grid[0]); INF = float("inf"); ft = [[INF] * n for _ in range(m)]; q = deque()
    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1: ft[i][j] = 0; q.append((i, j))
    while q:
        i, j = q.popleft()
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n and grid[a][b] != 2 and ft[a][b] == INF:
                ft[a][b] = ft[i][j] + 1; q.append((a, b))
    return ft
def maximumMinutes(grid):
    m, n = len(grid), len(grid[0]); ft = _fireTimes(grid)
    def ok(t):
        if ft[0][0] <= t: return False
        seen = [[False] * n for _ in range(m)]; seen[0][0] = True; q = deque([(0, 0, t)])
        while q:
            i, j, d = q.popleft()
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < n and not seen[a][b] and grid[a][b] == 0:
                    if a == m - 1 and b == n - 1:
                        if ft[a][b] >= d + 1: return True
                        continue
                    if ft[a][b] > d + 1: seen[a][b] = True; q.append((a, b, d + 1))
        return False
    if ok(m * n): return 10**9
    lo, hi = -1, m * n
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def mm_b(grid):
    m, n = len(grid), len(grid[0]); T = m * n
    def nb(i, j):
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < m and 0 <= b < n and grid[a][b] != 2: yield a, b
    def sim(t):
        fire = {(i, j) for i in range(m) for j in range(n) if grid[i][j] == 1}
        for _ in range(t):
            fire |= {c for f in fire for c in nb(*f)}
            if (0, 0) in fire: return False
        me = {(0, 0)}
        for _ in range(2 * T + 2):
            me = {c for p in me for c in nb(*p) if grid[c[0]][c[1]] == 0 and c not in fire} | me
            if (m - 1, n - 1) in me: return True
            fire |= {c for f in fire for c in nb(*f)}
            me -= fire
            if not me: return False
        return False
    best = -1
    for t in range(T + 1):
        if sim(t): best = t
        else: return best
    return 10**9
def mmGrid(m, n, pf, pw):
    g = [[1 if R.random() < pf else 2 if R.random() < pw else 0 for _ in range(n)] for _ in range(m)]
    g[0][0] = g[m - 1][n - 1] = 0; return g
check(maximumMinutes, mm_b, lambda: [mmGrid(ri(1, 4) + 1, ri(1, 4) + 1, .12, .25)], n=300)
P(2258, "maximumMinutes", [["grid", "number[][]"]], "number",
"""In the grid, `0` is grass, `1` is fire and `2` is a wall. You stand at the top-left cell `(0, 0)` and want to reach the safehouse at the bottom-right cell `(m - 1, n - 1)`.

Every minute you may move to an adjacent (up, down, left, right) grass cell. After your move, the fire spreads to every non-wall cell adjacent to a burning cell. Walls never burn and you cannot walk through walls or fire.

Return the maximum number of minutes you can wait at your starting cell before leaving and still reach the safehouse safely. If it is impossible even without waiting, return -1. If you can always reach it no matter how long you wait, return 10⁹. Reaching the safehouse counts as safe even if the fire spreads onto it in the same minute you arrive; for any other cell, you must not be standing on it when it catches fire.

Constraints: 2 ≤ m, n ≤ 60, `grid[0][0] = grid[m-1][n-1] = 0`.""", maximumMinutes,
 [[[[0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 2, 2, 1, 0], [0, 2, 0, 0, 1, 2, 0], [0, 0, 2, 2, 2, 0, 2], [0, 0, 0, 0, 0, 0, 0]]],
  [[[0, 0, 0, 0], [0, 1, 2, 0], [0, 2, 0, 0]]], [[[0, 0, 0], [2, 2, 0], [1, 2, 0]]],
  [[[0, 0], [0, 0]]], [[[0, 1], [1, 0]]]]
 + [[mmGrid(ri(3, 10), ri(3, 10), .05, .2)] for _ in range(5)]
 + [[mmGrid(60, 60, .002, .2)], [mmGrid(50, 60, .0005, .1)], [mmGrid(60, 60, .0, .25)]])

# ======================= 2286 =======================
def bookMyShow(ops, args):
    n, m = args[0]; size = 1
    while size < n: size *= 2
    mx = [0] * (2 * size); sm = [0] * (2 * size)
    for i in range(n): mx[size + i] = sm[size + i] = m
    for i in range(size - 1, 0, -1): mx[i] = max(mx[2 * i], mx[2 * i + 1]); sm[i] = sm[2 * i] + sm[2 * i + 1]
    def upd(i, v):
        i += size; mx[i] = sm[i] = v; i //= 2
        while i: mx[i] = max(mx[2 * i], mx[2 * i + 1]); sm[i] = sm[2 * i] + sm[2 * i + 1]; i //= 2
    def first(k, r):  # first row <= r with free >= k
        if mx[1] < k: return -1
        i = 1
        while i < size: i = 2 * i if mx[2 * i] >= k else 2 * i + 1
        i -= size
        return i if i <= r else -1
    def psum(r):  # free seats in rows 0..r
        lo, hi, t = size, size + r + 1, 0
        while lo < hi:
            if lo & 1: t += sm[lo]; lo += 1
            if hi & 1: hi -= 1; t += sm[hi]
            lo //= 2; hi //= 2
        return t
    out = []; ptr = 0
    for op, a in zip(ops[1:], args[1:]):
        k, r = a
        if op == "gather":
            i = first(k, r)
            if i < 0: out.append([])
            else: free = sm[size + i]; out.append([i, m - free]); upd(i, free - k)
        else:
            if psum(r) < k: out.append([0]); continue
            while k:
                free = sm[size + ptr]; t = min(free, k); upd(ptr, free - t); k -= t
                if sm[size + ptr] == 0: ptr += 1
            out.append([1])
    return out
def bms_b(ops, args):
    n, m = args[0]; used = [0] * n; out = []
    for op, (k, r) in zip(ops[1:], args[1:]):
        if op == "gather":
            for i in range(r + 1):
                if m - used[i] >= k: out.append([i, used[i]]); used[i] += k; break
            else: out.append([])
        else:
            if sum(m - used[i] for i in range(r + 1)) < k: out.append([0]); continue
            for i in range(r + 1):
                t = min(m - used[i], k); used[i] += t; k -= t
            out.append([1])
    return out
def bmsCase(n, m, q, kmax):
    ops, args = ["BookMyShow"], [[n, m]]
    for _ in range(q):
        ops.append(R.choice(["gather", "scatter"])); args.append([ri(1, kmax), ri(0, n - 1)])
    return [ops, args]
check(bookMyShow, bms_b, lambda: bmsCase(ri(1, 5), ri(1, 6), ri(1, 10), 8))
P(2286, "bookMyShow", [["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""A concert hall has `n` rows numbered `0` to `n - 1`, each with `m` seats numbered `0` to `m - 1`. Simulate a booking system. `ops[0]` is `"BookMyShow"` with `args[0] = [n, m]`; every later operation has `args[i] = [k, maxRow]`:

- `"gather"`: a group of `k` people wants to sit together in one row, using `k` consecutive seats, in a row numbered at most `maxRow`. Choose the smallest such row, and within it the smallest starting seat. Book those seats and output `[row, seat]` (the first seat of the block). If impossible, book nothing and output `[]`.
- `"scatter"`: `k` people may sit anywhere in rows `0..maxRow`. If that many free seats exist there, book them using the smallest-numbered rows first and, within a row, the smallest-numbered seats first, and output `[1]`. Otherwise book nothing and output `[0]`.

Return the outputs of all operations after the first, in order.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ m ≤ 10⁹, 1 ≤ k ≤ 10⁹, 0 ≤ maxRow < n, at most 500 operations after the first.""", bookMyShow,
 [[["BookMyShow", "gather", "gather", "scatter", "scatter"], [[2, 5], [4, 0], [2, 0], [5, 1], [5, 1]]],
  [["BookMyShow", "scatter", "gather", "gather"], [[3, 4], [6, 2], [2, 1], [3, 2]]],
  [["BookMyShow", "gather", "gather"], [[1, 1], [1, 0], [1, 0]]]]
 + [bmsCase(ri(2, 10), ri(2, 10), ri(5, 40), 12) for _ in range(4)]
 + [bmsCase(2000, 10**9, 500, 10**9), bmsCase(2000, 50, 500, 60)])

# ======================= 2333 =======================
def minSumSquareDiff(nums1, nums2, k1, k2):
    d = sorted((abs(a - b) for a, b in zip(nums1, nums2)), reverse=True); k = k1 + k2
    if sum(d) <= k: return 0
    d.append(0); n = len(d) - 1
    for i in range(n):
        c = (i + 1) * (d[i] - d[i + 1])
        if c <= k: k -= c; continue
        lvl, rem = d[i] - k // (i + 1), k % (i + 1)
        return rem * (lvl - 1) ** 2 + (i + 1 - rem) * lvl ** 2 + sum(x * x for x in d[i + 1:n])
def mssd_b(nums1, nums2, k1, k2):
    h = [-abs(a - b) for a, b in zip(nums1, nums2)]; heapq.heapify(h)
    for _ in range(k1 + k2):
        x = heapq.heappop(h); heapq.heappush(h, min(0, x + 1))
    return sum(x * x for x in h)
check(minSumSquareDiff, mssd_b, lambda: (lambda n: [arr(n, 0, 10), arr(n, 0, 10), ri(0, 10), ri(0, 10)])(ri(1, 6)))
P(2333, "minSumSquareDiff", [["nums1", "number[]"], ["nums2", "number[]"], ["k1", "number"], ["k2", "number"]], "number",
"""The sum of squared difference of two equal-length arrays is the sum of `(nums1[i] - nums2[i])²` over all `i`. You may change elements of `nums1` by +1 or -1 at most `k1` times in total, and elements of `nums2` by +1 or -1 at most `k2` times in total (values may become negative). Return the minimum possible sum of squared difference.

Constraints: 1 ≤ n ≤ 2000, 0 ≤ nums1[i], nums2[i] ≤ 10⁵, 0 ≤ k1, k2 ≤ 10⁹.""", minSumSquareDiff,
 [[[1, 2, 3, 4], [2, 10, 20, 19], 0, 0], [[1, 4, 10, 12], [5, 8, 6, 9], 1, 1], [[1, 4, 10, 12], [5, 8, 6, 9], 10, 5], [[3], [3], 5, 5], [[0], [100000], 0, 1]]
 + [(lambda n: [arr(n, 0, 50), arr(n, 0, 50), ri(0, 100), ri(0, 100)])(ri(2, 30)) for _ in range(4)]
 + [[arr(2000, 0, 10**5), arr(2000, 0, 10**5), 10**7, 2 * 10**7], [arr(500, 0, 100), arr(500, 0, 100), 1234, 0]])

# ======================= 2354 =======================
def countExcellentPairs(nums, k):
    c = Counter(bin(x).count("1") for x in set(nums)); t = 0
    for a in c:
        for b in c:
            if a + b >= k: t += c[a] * c[b]
    return t
def cep_b(nums, k):
    s = set(nums)
    return sum(1 for a in s for b in s if bin(a | b).count("1") + bin(a & b).count("1") >= k)
check(countExcellentPairs, cep_b, lambda: [arr(ri(1, 8), 1, 40), ri(1, 10)])
P(2354, "countExcellentPairs", [["nums", "number[]"], ["k", "number"]], "number",
"""A pair `(a, b)` of values is excellent if both `a` and `b` occur in `nums` and the number of set bits in `a OR b` plus the number of set bits in `a AND b` is at least `k`. Pairs are ordered, so `(a, b)` and `(b, a)` are different when `a ≠ b`, and `(a, a)` is allowed. Count distinct excellent pairs (duplicates in `nums` do not create extra pairs).

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 60.""", countExcellentPairs,
 [[[1, 2, 3, 1], 3], [[5, 1, 1], 10], [[7], 6], [[1, 1, 1], 1], [[1, 2, 4, 8], 2]]
 + [[arr(ri(1, 30), 1, 100), ri(1, 12)] for _ in range(4)]
 + [[arr(1500, 1, 10**9), 30], [arr(2000, 1, 1000), 5]])

# ======================= 2358 =======================
def maximumGroups(grades):
    n = len(grades); k = 0
    while (k + 1) * (k + 2) // 2 <= n: k += 1
    return k
def mg_b(grades):
    n, k = len(grades), 0
    while n >= k + 1: k += 1; n -= k
    return k
check(maximumGroups, mg_b, lambda: [arr(ri(1, 50), 1, 9)])
P(2358, "maximumGroups", [["grades", "number[]"]], "number",
"""Students with the given `grades` enter a competition in ordered groups. Every student must be in exactly one group, and for each group except the last, the next group must have both a strictly larger total of grades and strictly more students. Return the maximum number of groups.

Constraints: 1 ≤ grades.length ≤ 3000, 1 ≤ grades[i] ≤ 10⁵.""", maximumGroups,
 [[[10, 6, 12, 7, 3, 5]], [[8, 8]], [[1]], [[5, 5, 5]], [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]]
 + [[arr(ri(1, 60), 1, 100)] for _ in range(4)] + [[arr(3000, 1, 10**5)], [arr(1275, 1, 10)]])

# ======================= 2387 (Premium) =======================
def matrixMedian(grid):
    m, n = len(grid), len(grid[0]); need = m * n // 2 + 1
    lo, hi = min(r[0] for r in grid), max(r[-1] for r in grid)
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(bisect.bisect_right(r, mid) for r in grid) >= need: hi = mid
        else: lo = mid + 1
    return lo
def mxm_b(grid): a = sorted(x for r in grid for x in r); return a[len(a) // 2]
def odd(lo, hi): return 2 * ri(lo, hi) + 1
check(matrixMedian, mxm_b, lambda: (lambda c: [[sarr(c, 1, 9) for _ in range(odd(0, 3))]])(odd(0, 3)))
P(2387, "matrixMedian", [["grid", "number[][]"]], "number",
"""`grid` is an `m × n` matrix where `m · n` is odd and every row is sorted in non-decreasing order. Return the median of all its elements (the middle value when all `m · n` elements are sorted). Aim for better than O(m · n) time.

Constraints: 1 ≤ m, n ≤ 51, `m` and `n` are odd, 1 ≤ grid[i][j] ≤ 10⁶.""", matrixMedian,
 [[[[1, 1, 2], [2, 3, 3], [1, 3, 4]]], [[[1, 1, 3, 3, 4]]], [[[7]]], [[[2], [2], [2]]]]
 + [[[sarr(n, 1, 50) for _ in range(m)]] for m, n in [(odd(0, 5), odd(0, 5)) for _ in range(4)]]
 + [[[sarr(51, 1, 10**6) for _ in range(51)]], [[sarr(45, 1, 100) for _ in range(31)]]])

# ======================= 2424 =======================
def longestUploadedPrefix(ops, vals):
    up = set(); p = 0; out = []
    for op, v in zip(ops, vals):
        if op == "upload":
            up.add(v)
            while p + 1 in up: p += 1
        elif op == "longest": out.append(p)
    return out
def lup_b(ops, vals):
    up = set(); out = []
    for op, v in zip(ops, vals):
        if op == "upload": up.add(v)
        elif op == "longest":
            p = 0
            while p + 1 in up: p += 1
            out.append(p)
    return out
def lupCase(n, q):
    order = perm(n); ops, vals, i = ["LUPrefix"], [n], 0
    for _ in range(q):
        if i < n and R.random() < .6: ops.append("upload"); vals.append(order[i] + 1); i += 1
        else: ops.append("longest"); vals.append(0)
    return [ops, vals]
check(longestUploadedPrefix, lup_b, lambda: lupCase(ri(1, 8), ri(1, 15)))
P(2424, "longestUploadedPrefix", [["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""Videos numbered `1` to `n` are uploaded to a server in some order. The uploaded prefix is the largest `i` such that videos `1, 2, ..., i` have all been uploaded (0 if video 1 is missing).

`ops[0]` is `"LUPrefix"` with `vals[0] = n`. After that, `"upload"` uploads video `vals[i]` (each video at most once), and `"longest"` (with `vals[i] = 0`, ignored) asks for the current longest uploaded prefix. Return the answers of the `"longest"` operations in order.

Constraints: 1 ≤ n ≤ 1500, 1 ≤ video ≤ n, at most 2000 operations.""", longestUploadedPrefix,
 [[["LUPrefix", "upload", "longest", "upload", "longest", "upload", "longest"], [4, 3, 0, 1, 0, 2, 0]],
  [["LUPrefix", "longest", "upload", "longest"], [1, 0, 1, 0]], [["LUPrefix", "upload", "upload", "longest"], [3, 3, 2, 0]]]
 + [lupCase(ri(3, 20), ri(5, 40)) for _ in range(4)] + [lupCase(1500, 2000), lupCase(300, 500)])

# ======================= 2426 =======================
def numberOfPairs(nums1, nums2, diff):
    a = [x - y for x, y in zip(nums1, nums2)]; vs = sorted(set(a)); bit = BIT(len(vs)); t = 0
    for v in a:
        t += bit.sum(bisect.bisect_right(vs, v + diff)); bit.add(bisect.bisect_left(vs, v))
    return t
def nop_b(nums1, nums2, diff):
    n = len(nums1)
    return sum(1 for i in range(n) for j in range(i + 1, n) if nums1[i] - nums1[j] <= nums2[i] - nums2[j] + diff)
check(numberOfPairs, nop_b, lambda: (lambda n: [arr(n, -5, 5), arr(n, -5, 5), ri(-5, 5)])(ri(2, 9)))
P(2426, "numberOfPairs", [["nums1", "number[]"], ["nums2", "number[]"], ["diff", "number"]], "number",
"""Given two arrays of the same length `n` and an integer `diff`, count the index pairs `(i, j)` with `0 ≤ i < j < n` such that `nums1[i] - nums1[j] ≤ nums2[i] - nums2[j] + diff`.

Constraints: 2 ≤ n ≤ 2000, -10⁴ ≤ nums1[i], nums2[i] ≤ 10⁴, -10⁴ ≤ diff ≤ 10⁴.""", numberOfPairs,
 [[[3, 2, 5], [2, 2, 1], 1], [[3, -1], [-2, 2], -1], [[1, 1, 1], [1, 1, 1], 0], [[5, 4], [0, 0], 0]]
 + [(lambda n: [arr(n, -20, 20), arr(n, -20, 20), ri(-10, 10)])(ri(3, 40)) for _ in range(4)]
 + [[arr(2000, -10**4, 10**4), arr(2000, -10**4, 10**4), 37], [arr(500, -10**4, 10**4), arr(500, -10**4, 10**4), -9000]])

# ======================= 2454 =======================
def secondGreaterElement(nums):
    n = len(nums); ans = [-1] * n; s1, s2 = [], []
    for i, x in enumerate(nums):
        while s2 and nums[s2[-1]] < x: ans[s2.pop()] = x
        mv = []
        while s1 and nums[s1[-1]] < x: mv.append(s1.pop())
        s2.extend(reversed(mv)); s1.append(i)
    return ans
def sge_b(nums):
    out = []
    for i, x in enumerate(nums):
        g = [y for y in nums[i + 1:] if y > x]
        out.append(g[1] if len(g) > 1 else -1)
    return out
check(secondGreaterElement, sge_b, lambda: [arr(ri(1, 12), 0, 6)])
P(2454, "secondGreaterElement", [["nums", "number[]"]], "number[]",
"""For each index `i`, find the second greater element of `nums[i]`: look at the indices `j > i` with `nums[j] > nums[i]`, in increasing order of `j`; the second one's value is the answer. If there are fewer than two such indices, the answer is -1. Return the answers for all indices.

Constraints: 1 ≤ nums.length ≤ 1200, 0 ≤ nums[i] ≤ 10⁹.""", secondGreaterElement,
 [[[2, 4, 0, 9, 6]], [[3, 3]], [[1, 2, 3, 4]], [[5]], [[4, 3, 2, 1]]]
 + [[arr(ri(5, 40), 0, 20)] for _ in range(4)]
 + [[arr(1000, 0, 10**9)], [list(range(1200, 0, -1))]])

# ======================= 2498 =======================
def maxJump(stones):
    if len(stones) == 2: return stones[1] - stones[0]
    return max(stones[i + 2] - stones[i] for i in range(len(stones) - 2))
def mj_b(stones):
    n = len(stones); mid = list(range(1, n - 1)); best = float("inf")
    for mask in range(1 << len(mid)):
        f = [0] + [mid[i] for i in range(len(mid)) if mask >> i & 1] + [n - 1]
        b = [0] + [mid[i] for i in range(len(mid)) if not mask >> i & 1] + [n - 1]
        c = max(max(stones[p[k + 1]] - stones[p[k]] for k in range(len(p) - 1)) for p in (f, b))
        best = min(best, c)
    return best
def stonesCase(n, hi): return [0] + sorted(R.sample(range(1, hi + 1), n - 1))
check(maxJump, mj_b, lambda: [stonesCase(ri(2, 9), 30)])
P(2498, "maxJump", [["stones", "number[]"]], "number",
"""`stones` holds the positions of stones in a river, strictly increasing, with `stones[0] = 0`. A frog starts on the first stone, must travel to the last stone and then come back to the first. It may land on each stone at most once during the whole trip (the first and last stones excepted as start and turning point). The cost of a path is its longest single jump. Return the minimum possible cost.

Constraints: 2 ≤ stones.length ≤ 2000, 0 = stones[0] < stones[1] < ... ≤ 10⁹.""", maxJump,
 [[[0, 2, 5, 6, 7]], [[0, 3, 9]], [[0, 7]], [[0, 1, 2, 3, 4, 5]]]
 + [[stonesCase(ri(3, 40), 200)] for _ in range(4)]
 + [[stonesCase(2000, 10**9)], [stonesCase(2000, 20000)]])

# ======================= 2513 =======================
def minimizeSet(divisor1, divisor2, uniqueCnt1, uniqueCnt2):
    l = divisor1 * divisor2 // math.gcd(divisor1, divisor2)
    lo, hi = 1, 2 * (uniqueCnt1 + uniqueCnt2) * 2
    while lo < hi:
        m = (lo + hi) // 2
        if m - m // divisor1 >= uniqueCnt1 and m - m // divisor2 >= uniqueCnt2 and m - m // l >= uniqueCnt1 + uniqueCnt2: hi = m
        else: lo = m + 1
    return lo
def ms_b(d1, d2, u1, u2):
    m = 1
    while True:
        # exact feasibility by bipartite-ish greedy: numbers usable by only one array go there first
        only1 = sum(1 for x in range(1, m + 1) if x % d1 and not x % d2)
        only2 = sum(1 for x in range(1, m + 1) if x % d2 and not x % d1)
        both = sum(1 for x in range(1, m + 1) if x % d1 and x % d2)
        if max(0, u1 - only1) + max(0, u2 - only2) <= both: return m
        m += 1
check(minimizeSet, ms_b, lambda: [ri(2, 6), ri(2, 6), ri(1, 10), ri(1, 10)])
P(2513, "minimizeSet", [["divisor1", "number"], ["divisor2", "number"], ["uniqueCnt1", "number"], ["uniqueCnt2", "number"]], "number",
"""Build two arrays of positive integers: `arr1` with `uniqueCnt1` distinct integers none of which is divisible by `divisor1`, and `arr2` with `uniqueCnt2` distinct integers none of which is divisible by `divisor2`. No integer may appear in both arrays. Return the smallest possible value of the largest integer used in either array.

Constraints: 2 ≤ divisor1, divisor2 ≤ 10⁵, 1 ≤ uniqueCnt1, uniqueCnt2 < 10⁹, uniqueCnt1 + uniqueCnt2 ≤ 10⁹.""", minimizeSet,
 [[2, 7, 1, 3], [3, 5, 2, 1], [2, 4, 8, 2], [2, 2, 1, 1], [100000, 99999, 1, 1]]
 + [[ri(2, 20), ri(2, 20), ri(1, 100), ri(1, 100)] for _ in range(4)]
 + [[2, 2, 5 * 10**8, 5 * 10**8], [2, 3, 10**8, 9 * 10**8], [99991, 99989, 123456789, 876543211]])

# ======================= 2517 =======================
def maximumTastiness(price, k):
    p = sorted(price); lo, hi = 0, (p[-1] - p[0]) // (k - 1)
    while lo < hi:
        m = (lo + hi + 1) // 2; c, last = 1, p[0]
        for x in p:
            if x - last >= m: c += 1; last = x
        if c >= k: lo = m
        else: hi = m - 1
    return lo
def mta_b(price, k):
    return max(min(b - a for a, b in zip(c, c[1:])) for c in combinations(sorted(price), k))
check(maximumTastiness, mta_b, lambda: (lambda n: [arr(n, 1, 30), ri(2, n)])(ri(2, 8)))
P(2517, "maximumTastiness", [["price", "number[]"], ["k", "number"]], "number",
"""`price[i]` is the price of candy `i`. Choose `k` distinct candies (distinct indices) for a basket. The tastiness of the basket is the smallest absolute difference between the prices of any two candies in it. Return the maximum possible tastiness.

Constraints: 2 ≤ k ≤ price.length ≤ 1500, 1 ≤ price[i] ≤ 10⁹.""", maximumTastiness,
 [[[13, 5, 1, 8, 21, 2], 3], [[1, 3, 1], 2], [[7, 7, 7, 7], 2], [[1, 1000000000], 2]]
 + [(lambda n: [arr(n, 1, 100), ri(2, n)])(ri(3, 40)) for _ in range(4)]
 + [[arr(1500, 1, 10**9), 500], [arr(1000, 1, 10**9), 2]])

# ======================= 2519 (Premium) =======================
def kBigIndices(nums, k):
    vs = sorted(set(nums)); idx = [bisect.bisect_left(vs, x) for x in nums]; n = len(nums)
    left = [0] * n; b = BIT(len(vs))
    for i, v in enumerate(idx): left[i] = b.sum(v); b.add(v)
    b = BIT(len(vs)); t = 0
    for i in range(n - 1, -1, -1):
        if left[i] >= k and b.sum(idx[i]) >= k: t += 1
        b.add(idx[i])
    return t
def kbi_b(nums, k):
    return sum(1 for i, x in enumerate(nums) if sum(y < x for y in nums[:i]) >= k and sum(y < x for y in nums[i + 1:]) >= k)
check(kBigIndices, kbi_b, lambda: (lambda n: [arr(n, 1, 6), ri(1, n)])(ri(1, 10)))
P(2519, "kBigIndices", [["nums", "number[]"], ["k", "number"]], "number",
"""Index `i` is k-big if there are at least `k` indices `j < i` with `nums[j] < nums[i]`, and at least `k` indices `j > i` with `nums[j] < nums[i]`. Return the number of k-big indices.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i], k ≤ nums.length.""", kBigIndices,
 [[[2, 3, 6, 5, 2, 3], 2], [[1, 1, 1], 3], [[1, 3, 1], 1], [[5], 1]]
 + [(lambda n: [arr(n, 1, n), ri(1, 4)])(ri(5, 40)) for _ in range(4)]
 + [[arr(3000, 1, 3000), 100], [arr(2500, 1, 2500), 1000]])

# ======================= 2529 =======================
def maximumCount(nums):
    return max(bisect.bisect_left(nums, 0), len(nums) - bisect.bisect_right(nums, 0))
def mcn_b(nums): return max(sum(x < 0 for x in nums), sum(x > 0 for x in nums))
check(maximumCount, mcn_b, lambda: [sarr(ri(1, 10), -3, 3)])
P(2529, "maximumCount", [["nums", "number[]"]], "number",
"""`nums` is sorted in non-decreasing order. Let `neg` be the number of negative values and `pos` the number of positive values (0 is neither). Return `max(neg, pos)`. Try to do it in O(log n).

Constraints: 1 ≤ nums.length ≤ 2000, -2000 ≤ nums[i] ≤ 2000.""", maximumCount,
 [[[-2, -1, -1, 1, 2, 3]], [[-3, -2, -1, 0, 0, 1, 2]], [[5, 20, 66, 1314]], [[0]], [[0, 0, 0]], [[-1]]]
 + [[sarr(ri(1, 40), -10, 10)] for _ in range(4)] + [[sarr(2000, -2000, 2000)], [sarr(2000, -5, 1000)]])

# ======================= 2554 =======================
def maxCount(banned, n, maxSum):
    b = set(banned); s = c = 0
    for x in range(1, n + 1):
        if x in b: continue
        if s + x > maxSum: break
        s += x; c += 1
    return c
def mxc_b(banned, n, maxSum):
    ok = [x for x in range(1, n + 1) if x not in set(banned)]; best = 0
    for mask in range(1 << len(ok)):
        ch = [ok[i] for i in range(len(ok)) if mask >> i & 1]
        if sum(ch) <= maxSum: best = max(best, len(ch))
    return best
check(maxCount, mxc_b, lambda: [arr(ri(1, 5), 1, 10), ri(1, 10), ri(1, 30)])
P(2554, "maxCount", [["banned", "number[]"], ["n", "number"], ["maxSum", "number"]], "number",
"""Choose some integers from the range `[1, n]`, each at most once, none of them in `banned`, with total sum at most `maxSum`. Return the maximum number of integers you can choose.

Constraints: 1 ≤ banned.length ≤ 3000, 1 ≤ banned[i], n ≤ 10⁴, 1 ≤ maxSum ≤ 10⁹.""", maxCount,
 [[[1, 6, 5], 5, 6], [[1, 2, 3, 4, 5, 6, 7], 8, 1], [[11], 7, 50], [[1], 1, 5], [[2, 2, 3], 6, 100]]
 + [[arr(ri(1, 20), 1, 50), ri(1, 50), ri(1, 500)] for _ in range(4)]
 + [[arr(3000, 1, 10000), 10000, 10**9], [arr(2000, 1, 10000), 10000, 3000000]])

# ======================= 2557 (Premium) =======================
def maxCount2(banned, n, maxSum):
    bs = sorted(set(x for x in banned if x <= n)) + [n + 1]; prev = 0; c = 0; s = maxSum
    for b in bs:
        lo, hi = prev + 1, b - 1
        if lo <= hi:
            tot = (lo + hi) * (hi - lo + 1) // 2
            if tot <= s: s -= tot; c += hi - lo + 1
            else:
                a, z = 0, hi - lo + 1
                while a < z:
                    m = (a + z + 1) // 2
                    if (2 * lo + m - 1) * m // 2 <= s: a = m
                    else: z = m - 1
                return c + a
        prev = b
    return c
check(maxCount2, maxCount, lambda: [arr(ri(1, 30), 1, 60), ri(1, 60), ri(1, 2000)], n=500)
P(2557, "maxCount", [["banned", "number[]"], ["n", "number"], ["maxSum", "number"]], "number",
"""Choose some integers from the range `[1, n]`, each at most once, none of them in `banned`, with total sum at most `maxSum`. Return the maximum number of integers you can choose. Here `n` and `maxSum` are too large to walk through the range one number at a time.

Constraints: 1 ≤ banned.length ≤ 1500, 1 ≤ banned[i] ≤ 10⁹, 1 ≤ n ≤ 10⁹, 1 ≤ maxSum ≤ 10¹⁵.""", maxCount2,
 [[[1, 4, 6], 6, 4], [[4, 3, 5, 6], 7, 18], [[2], 1000000000, 1000000000000000], [[1], 1, 5], [[5, 5, 1], 10, 1]]
 + [[arr(ri(1, 20), 1, 100), ri(1, 100), ri(1, 3000)] for _ in range(4)]
 + [[arr(1500, 1, 10**9), 10**9, 10**15], [arr(1000, 1, 10**5), 10**9, 10**12], [arr(1000, 1, 10**4), 10**4, 10**15]])

# ======================= 2589 =======================
def findMinimumTime(tasks):
    on = [False] * 2001; t = 0
    for s, e, d in sorted(tasks, key=lambda x: x[1]):
        d -= sum(on[s:e + 1]); x = e
        while d > 0:
            if not on[x]: on[x] = True; d -= 1; t += 1
            x -= 1
    return t
def fmt_b(tasks):
    T = max(e for _, e, _ in tasks)
    for c in range(T + 1):
        for S in combinations(range(1, T + 1), c):
            S = set(S)
            if all(sum(1 for x in range(s, e + 1) if x in S) >= d for s, e, d in tasks): return c
def fmtCase(n, T):
    out = []
    for _ in range(n):
        s = ri(1, T); e = ri(s, T); out.append([s, e, ri(1, e - s + 1)])
    return out
check(findMinimumTime, fmt_b, lambda: [fmtCase(ri(1, 4), 7)])
P(2589, "findMinimumTime", [["tasks", "number[][]"]], "number",
"""A computer can run any number of tasks at the same time. Task `[start, end, duration]` must be run for `duration` whole seconds (not necessarily consecutive) within the inclusive time range `[start, end]`. Time is split into integer seconds. Return the minimum number of seconds the computer must be turned on to complete all tasks.

Constraints: 1 ≤ tasks.length ≤ 2000, 1 ≤ start ≤ end ≤ 2000, 1 ≤ duration ≤ end - start + 1.""", findMinimumTime,
 [[[[2, 3, 1], [4, 5, 1], [1, 5, 2]]], [[[1, 3, 2], [2, 5, 3], [5, 6, 2]]], [[[1, 1, 1]]], [[[1, 10, 10], [3, 4, 2]]]]
 + [[fmtCase(ri(3, 20), 30)] for _ in range(4)] + [[fmtCase(1000, 2000)], [fmtCase(1000, 300)]])

# ======================= 2594 =======================
def repairCars(ranks, cars):
    lo, hi = 1, min(ranks) * cars * cars
    while lo < hi:
        m = (lo + hi) // 2
        if sum(math.isqrt(m // r) for r in ranks) >= cars: hi = m
        else: lo = m + 1
    return lo
def rc_b(ranks, cars):
    t = 0
    while sum(max(c for c in range(cars + 1) if r * c * c <= t) for r in ranks) < cars: t += 1
    return t
check(repairCars, rc_b, lambda: [arr(ri(1, 4), 1, 5), ri(1, 8)])
P(2594, "repairCars", [["ranks", "number[]"], ["cars", "number"]], "number",
"""Mechanic `i` has rank `ranks[i]` and needs `ranks[i] · c²` minutes to repair `c` cars. All mechanics work at the same time. Return the minimum number of minutes needed to repair `cars` cars in total.

Constraints: 1 ≤ ranks.length ≤ 6000, 1 ≤ ranks[i] ≤ 100, 1 ≤ cars ≤ 10⁶.""", repairCars,
 [[[4, 2, 3, 1], 10], [[5, 1, 8], 6], [[1], 1], [[100], 1000000], [[3, 3, 3], 3]]
 + [[arr(ri(1, 20), 1, 100), ri(1, 500)] for _ in range(4)]
 + [[arr(6000, 1, 100), 10**6], [arr(3000, 50, 100), 777777]])

# ======================= 2601 =======================
PR = [p for p in range(2, 1001) if all(p % q for q in range(2, int(p ** .5) + 1))]
def primeSubOperation(nums):
    prev = 0
    for x in nums:
        best = None
        for p in reversed(PR):
            if p < x and x - p > prev: best = x - p; break
        if best is None:
            if x > prev: best = x
            else: return False
        prev = best
    return True
def pso_b(nums):
    def go(i, prev):
        if i == len(nums): return True
        x = nums[i]
        return any(go(i + 1, v) for v in [x] + [x - p for p in PR if p < x] if v > prev)
    return go(0, 0)
check(primeSubOperation, pso_b, lambda: [arr(ri(1, 5), 1, 20)])
P(2601, "primeSubOperation", [["nums", "number[]"]], "boolean",
"""You may perform the following operation any number of times: pick an index you have not picked before and a prime `p` strictly smaller than `nums[i]`, and subtract `p` from `nums[i]`. Return whether you can make `nums` strictly increasing.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 1000.""", primeSubOperation,
 [[[4, 9, 6, 10]], [[6, 8, 11, 12]], [[5, 8, 3]], [[1]], [[2, 2]], [[3, 3]]]
 + [[arr(ri(2, 30), 1, 60)] for _ in range(4)]
 + [[sorted(arr(1000, 1, 1000))], [list(range(1, 1001))], [[1000] * 700]])

# ======================= 2659 =======================
def countOperations(nums):
    n = len(nums); idx = sorted(range(n), key=lambda i: nums[i]); t = n
    for k in range(1, n):
        if idx[k] < idx[k - 1]: t += n - k
    return t
def co_b(nums):
    q = deque(nums); t = 0
    while q:
        t += 1
        if q[0] == min(q): q.popleft()
        else: q.append(q.popleft())
    return t
check(countOperations, co_b, lambda: [R.sample(range(-10, 10), ri(1, 8))])
P(2659, "countOperations", [["nums", "number[]"]], "number",
"""`nums` holds distinct integers. Repeat until the array is empty: if the first element is the smallest one in the array, remove it; otherwise move the first element to the end. Each step (removal or move) is one operation. Return the total number of operations.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁹ ≤ nums[i] ≤ 10⁹, all values distinct.""", countOperations,
 [[[3, 4, -1]], [[1, 2, 4, 3]], [[1, 2, 3]], [[7]], [[5, 4, 3, 2, 1]]]
 + [[R.sample(range(-50, 50), ri(3, 40))] for _ in range(4)]
 + [[R.sample(range(-10**9, 10**9), 1500)], [list(range(3000, 0, -1))]])

# ======================= 2702 (Premium) =======================
def minOperations(nums, x, y):
    def ok(t):
        need = 0
        for v in nums:
            r = v - t * y
            if r > 0: need += (r + x - y - 1) // (x - y)
        return need <= t
    lo, hi = 0, max(nums) // y + 1
    while lo < hi:
        m = (lo + hi) // 2
        if ok(m): hi = m
        else: lo = m + 1
    return lo
def mo_b(nums, x, y):
    start = tuple(nums); seen = {start}; q = deque([(start, 0)])
    while q:
        s, d = q.popleft()
        if all(v <= 0 for v in s): return d
        for i in range(len(s)):
            ns = tuple(max(0, v - (x if j == i else y)) for j, v in enumerate(s))
            if ns not in seen: seen.add(ns); q.append((ns, d + 1))
check(minOperations, mo_b, lambda: (lambda y: [arr(ri(1, 3), 1, 12), ri(y + 1, 6), y])(ri(1, 4)))
P(2702, "minOperations", [["nums", "number[]"], ["x", "number"], ["y", "number"]], "number",
"""You are given an array `nums` and two integers `x > y`. In one operation you pick an index `i`: `nums[i]` decreases by `x` and every other element decreases by `y`. Return the minimum number of operations needed to make every element less than or equal to zero.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ y < x ≤ 10⁹.""", minOperations,
 [[[3, 4, 1, 7, 6], 4, 2], [[1, 2, 1], 2, 1], [[10], 3, 1], [[5, 5, 5], 10, 9]]
 + [(lambda y: [arr(ri(2, 30), 1, 100), ri(y + 1, 20), y])(ri(1, 10)) for _ in range(4)]
 + [[arr(1000, 1, 10**9), 10**9, 1], [arr(800, 1, 10**9), 1000, 999], [arr(800, 1, 10**9), 5 * 10**5, 3]])

# ======================= 2736 =======================
def maximumSumQueries(nums1, nums2, queries):
    pts = sorted(zip(nums1, nums2), reverse=True); ys = sorted(set(nums2)); m = len(ys)
    t = [-1] * (m + 1)  # BIT over reversed index for suffix max
    def upd(i, v):
        i = m - i
        while i <= m: t[i] = max(t[i], v); i += i & -i
    def qry(i):
        i = m - i; r = -1
        while i > 0: r = max(r, t[i]); i -= i & -i
        return r
    out = [-1] * len(queries); p = 0
    for qi in sorted(range(len(queries)), key=lambda i: -queries[i][0]):
        x, y = queries[qi]
        while p < len(pts) and pts[p][0] >= x:
            a, b = pts[p]; upd(bisect.bisect_left(ys, b), a + b); p += 1
        j = bisect.bisect_left(ys, y)
        if j < m: out[qi] = qry(j)
    return out
def msq_b(nums1, nums2, queries):
    return [max([a + b for a, b in zip(nums1, nums2) if a >= x and b >= y], default=-1) for x, y in queries]
def msqCase(n, q, hi):
    return [arr(n, 1, hi), arr(n, 1, hi), [[ri(1, hi), ri(1, hi)] for _ in range(q)]]
check(maximumSumQueries, msq_b, lambda: msqCase(ri(1, 8), ri(1, 6), 10))
P(2736, "maximumSumQueries", [["nums1", "number[]"], ["nums2", "number[]"], ["queries", "number[][]"]], "number[]",
"""Given two arrays of length `n` and a list of queries `[x, y]`, answer each query with the maximum of `nums1[j] + nums2[j]` over all indices `j` with `nums1[j] ≥ x` and `nums2[j] ≥ y`, or -1 if no index qualifies. Return the answers in query order.

Constraints: 1 ≤ n ≤ 600, 1 ≤ nums1[i], nums2[i] ≤ 10⁹, 1 ≤ queries.length ≤ 400, 1 ≤ x, y ≤ 10⁹.""", maximumSumQueries,
 [[[4, 3, 1, 2], [2, 4, 9, 5], [[4, 1], [1, 3], [2, 5]]], [[3, 2, 5], [2, 3, 4], [[4, 4], [3, 2], [1, 1]]], [[2, 1], [2, 3], [[3, 3]]]]
 + [msqCase(ri(5, 40), ri(5, 30), 30) for _ in range(4)]
 + [msqCase(600, 400, 10**9), msqCase(400, 300, 1000)])

# ======================= 2790 =======================
def maxIncreasingGroups(usageLimits):
    tot = k = 0
    for u in sorted(usageLimits):
        tot += u
        if tot >= (k + 1) * (k + 2) // 2: k += 1
    return k
def mig_b(usageLimits):
    n = len(usageLimits)
    def feasible(k):
        need = list(range(1, k + 1))
        def go(i):
            if i == n: return all(v == 0 for v in need)
            for c in range(min(usageLimits[i], k) + 1):
                for S in combinations(range(k), c):
                    if all(need[g] > 0 for g in S):
                        for g in S: need[g] -= 1
                        r = go(i + 1)
                        for g in S: need[g] += 1
                        if r: return True
            return False
        return go(0)
    k = 0
    while k < n and feasible(k + 1): k += 1
    return k
check(maxIncreasingGroups, mig_b, lambda: [arr(ri(1, 4), 1, 4)], n=150)
P(2790, "maxIncreasingGroups", [["usageLimits", "number[]"]], "number",
"""Numbers `0` to `n - 1` may be used to form groups, where number `i` may be used at most `usageLimits[i]` times in total over all groups. Each group consists of distinct numbers, and every group except the first must be strictly larger (more numbers) than the previous one. Return the maximum number of groups you can form.

Constraints: 1 ≤ usageLimits.length ≤ 3000, 1 ≤ usageLimits[i] ≤ 10⁹.""", maxIncreasingGroups,
 [[[1, 2, 5]], [[2, 1, 2]], [[1, 1]], [[1]], [[10, 10, 10]], [[1000000000]]]
 + [[arr(ri(2, 40), 1, 30)] for _ in range(4)]
 + [[arr(2000, 1, 10**9)], [arr(3000, 1, 5)]])

dump(__file__)

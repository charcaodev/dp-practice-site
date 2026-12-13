from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"
def ivs(m, lo, hi, maxlen=None):
    out = []
    for _ in range(m):
        a = ri(lo, hi); b = ri(a, hi if maxlen is None else min(hi, a + maxlen)); out.append([a, b])
    return out

# ======================= Level 5: difference arrays =======================

def getModifiedArray(length, updates):
    d = [0] * (length + 1)
    for a, b, v in updates: d[a] += v; d[b + 1] -= v
    return list(accumulate(d[:-1]))
def gma_b(length, updates):
    a = [0] * length
    for s, e, v in updates:
        for i in range(s, e + 1): a[i] += v
    return a
check(getModifiedArray, gma_b, lambda: (lambda n: [n, [x + [ri(-5, 5)] for x in ivs(4, 0, n - 1)]])(ri(1, 8)))
P(370, "getModifiedArray", [["length", "number"], ["updates", "number[][]"]], "number[]",
"""Start with an array of `length` zeros. Each update `[start, end, inc]` adds `inc` to every element from index `start` to index `end`. Return the array after all updates.

Constraints: 1 ≤ length ≤ 2000, 0 ≤ updates.length ≤ 2000, 0 ≤ start ≤ end < length, -1000 ≤ inc ≤ 1000.""", getModifiedArray,
 [[5, [[1, 3, 2], [2, 4, 3], [0, 2, -2]]], [10, [[2, 4, 6], [5, 6, 8], [1, 9, -4]]], [3, []]]
 + [(lambda n: [n, [x + [ri(-1000, 1000)] for x in ivs(ri(1, 40), 0, n - 1)]])(ri(1, 100)) for _ in range(4)]
 + [[2000, [x + [ri(-1000, 1000)] for x in ivs(1500, 0, 1999)]]])

def carPooling(trips, capacity):
    d = [0] * 1002
    for n, a, b in trips: d[a] += n; d[b] -= n
    return all(x <= capacity for x in accumulate(d))
def cp_b(trips, capacity):
    return all(sum(n for n, a, b in trips if a <= t < b) <= capacity for t in range(0, 1001))
def tripsCase(m, hi=1000, cap=100):
    out = []
    for _ in range(m):
        a = ri(0, hi - 1); out.append([ri(1, cap), a, ri(a + 1, hi)])
    return out
check(carPooling, cp_b, lambda: [tripsCase(ri(1, 5), 20, 6), ri(1, 15)], 150)
P(1094, "carPooling", [["trips", "number[][]"], ["capacity", "number"]], "boolean",
"""A car with `capacity` empty seats drives east only. Each trip `[numPassengers, from, to]` picks up `numPassengers` people at kilometre `from` and drops them at kilometre `to`. Decide whether every trip can be served without ever exceeding the capacity.

Constraints: 1 ≤ trips.length ≤ 1000, 1 ≤ numPassengers ≤ 100, 0 ≤ from < to ≤ 1000, 1 ≤ capacity ≤ 10⁵.""", carPooling,
 [[[[2, 1, 5], [3, 3, 7]], 4], [[[2, 1, 5], [3, 3, 7]], 5], [[[2, 1, 5], [3, 5, 7]], 3], [[[100, 0, 1000]], 100]]
 + [[tripsCase(ri(1, 30)), ri(100, 600)] for _ in range(4)] + [[tripsCase(1000), 25000], [tripsCase(1000), 30000]])

def corpFlightBookings(bookings, n):
    d = [0] * (n + 2)
    for a, b, s in bookings: d[a] += s; d[b + 1] -= s
    return list(accumulate(d[1:n + 1]))
P(1109, "corpFlightBookings", [["bookings", "number[][]"], ["n", "number"]], "number[]",
"""Flights are labelled 1 to `n`. Each booking `[first, last, seats]` reserves `seats` seats on every flight from `first` to `last`. Return an array whose `i`-th value is the total seats reserved on flight `i + 1`.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ bookings.length ≤ 1200, 1 ≤ first ≤ last ≤ n, 1 ≤ seats ≤ 10⁴.""", corpFlightBookings,
 [[[[1, 2, 10], [2, 3, 20], [2, 5, 25]], 5], [[[1, 2, 10], [2, 2, 15]], 2], [[[1, 1, 7]], 1]]
 + [(lambda n: [[x + [ri(1, 10**4)] for x in ivs(ri(1, 40), 1, n)], n])(ri(1, 100)) for _ in range(4)]
 + [[[x + [ri(1, 10**4)] for x in ivs(1200, 1, 2000)], 2000]])

def shiftingLetters2(s, shifts):
    d = [0] * (len(s) + 1)
    for a, b, dr in shifts:
        v = 1 if dr else -1; d[a] += v; d[b + 1] -= v
    return "".join(chr((ord(ch) - 97 + t) % 26 + 97) for ch, t in zip(s, accumulate(d)))
def sl2_b(s, shifts):
    a = [ord(c) - 97 for c in s]
    for x, y, dr in shifts:
        for i in range(x, y + 1): a[i] = (a[i] + (1 if dr else -1)) % 26
    return "".join(chr(v + 97) for v in a)
check(shiftingLetters2, sl2_b, lambda: (lambda n: [word(n, AZ), [x + [ri(0, 1)] for x in ivs(4, 0, n - 1)]])(ri(1, 8)))
P(2381, "shiftingLetters", [["s", "string"], ["shifts", "number[][]"]], "string",
"""Each entry `[start, end, direction]` of `shifts` shifts every letter of `s` from index `start` to index `end` forward one letter if `direction` is 1, or backward one letter if it is 0. The alphabet wraps (`'z'` → `'a'` forward, `'a'` → `'z'` backward). Return the string after all shifts.

Constraints: 1 ≤ s.length ≤ 5000, 1 ≤ shifts.length ≤ 2000, s is lowercase letters.""", shiftingLetters2,
 [["abc", [[0, 1, 0], [1, 2, 1], [0, 2, 1]]], ["dztz", [[0, 0, 0], [1, 1, 1]]], ["a", [[0, 0, 0]]]]
 + [(lambda n: [word(n, AZ), [x + [ri(0, 1)] for x in ivs(ri(1, 40), 0, n - 1)]])(ri(1, 100)) for _ in range(4)]
 + [[word(5000, AZ), [x + [ri(0, 1)] for x in ivs(2000, 0, 4999)]]])

def maximumPopulation(logs):
    d = [0] * 2052
    for b, e in logs: d[b] += 1; d[e] -= 1
    best, by, cur = -1, 0, 0
    for y in range(1950, 2051):
        cur += d[y]
        if cur > best: best, by = cur, y
    return by
def mp_b(logs):
    pops = [(sum(b <= y < e for b, e in logs), -y) for y in range(1950, 2051)]
    return -max(pops)[1]
def logsCase(m):
    out = []
    for _ in range(m):
        b = ri(1950, 2049); out.append([b, ri(b + 1, 2050)])
    return out
check(maximumPopulation, mp_b, lambda: [logsCase(ri(1, 6))])
P(1854, "maximumPopulation", [["logs", "number[][]"]], "number",
"""Each entry `[birth, death]` describes a person who is alive during every year from `birth` to `death - 1` (not in the year of death). Return the earliest year with the largest number of people alive.

Constraints: 1 ≤ logs.length ≤ 100, 1950 ≤ birth < death ≤ 2050.""", maximumPopulation,
 [[[[1993, 1999], [2000, 2010]]], [[[1950, 1961], [1960, 1971], [1970, 1981]]], [[[2000, 2001]]]] + [[logsCase(ri(1, 100))] for _ in range(5)])

def isCovered(ranges, left, right):
    d = [0] * 52
    for a, b in ranges: d[a] += 1; d[b + 1] -= 1
    c = list(accumulate(d))
    return all(c[x] > 0 for x in range(left, right + 1))
P(1893, "isCovered", [["ranges", "number[][]"], ["left", "number"], ["right", "number"]], "boolean",
"""Each `[start, end]` in `ranges` covers every integer from `start` to `end`. Decide whether every integer from `left` to `right` is covered by at least one range.

Constraints: 1 ≤ ranges.length ≤ 50, 1 ≤ start ≤ end ≤ 50, 1 ≤ left ≤ right ≤ 50.""", isCovered,
 [[[[1, 2], [3, 4], [5, 6]], 2, 5], [[[1, 10], [10, 20]], 21, 21], [[[1, 50]], 1, 50]]
 + [(lambda a: [ivs(ri(1, 8), 1, 50, 10), a, ri(a, min(50, a + 15))])(ri(1, 50)) for _ in range(5)])

def numberOfPoints(nums):
    d = [0] * 102
    for a, b in nums: d[a] += 1; d[b + 1] -= 1
    return sum(1 for x in accumulate(d) if x > 0)
P(2848, "numberOfPoints", [["nums", "number[][]"]], "number",
"""Each car `[start, end]` covers every integer point from `start` to `end` on a number line. Return how many integer points are covered by at least one car.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ start ≤ end ≤ 100.""", numberOfPoints,
 [[[[3, 6], [1, 5], [4, 7]]], [[[1, 3], [5, 8]]], [[[4, 4]]]] + [[ivs(ri(1, 100), 1, 100, 10)] for _ in range(5)])

def maxSumRangeQuery(nums, requests):
    n = len(nums); d = [0] * (n + 1)
    for a, b in requests: d[a] += 1; d[b + 1] -= 1
    cnt = sorted(accumulate(d[:-1])); nums = sorted(nums)
    return sum(a * b for a, b in zip(cnt, nums)) % MOD
def msrq_b(nums, requests):
    return max(sum(sum(p[a:b + 1]) for a, b in requests) for p in permutations(nums)) % MOD
check(maxSumRangeQuery, msrq_b, lambda: (lambda n: [arr(n, 0, 9), ivs(ri(1, 4), 0, n - 1)])(ri(1, 6)), 150)
P(1589, "maxSumRangeQuery", [["nums", "number[]"], ["requests", "number[][]"]], "number",
"""Each request `[start, end]` asks for the sum of the elements from index `start` to index `end`. You may reorder `nums` in any way first. Return the largest possible total of all request sums, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁵, 1 ≤ requests.length ≤ 2000.""", maxSumRangeQuery,
 [[[1, 2, 3, 4, 5], [[1, 3], [0, 1]]], [[1, 2, 3, 4, 5, 6], [[0, 1]]], [[1, 2, 3, 4, 5, 10], [[0, 2], [1, 3], [1, 1]]]]
 + [(lambda n: [arr(n, 0, 10**5), ivs(ri(1, 40), 0, n - 1)])(ri(1, 100)) for _ in range(4)]
 + [[arr(3000, 0, 10**5), ivs(1500, 0, 2999)]])

def bestRotation(nums):
    n = len(nums); d = [0] * (n + 1)
    for i, x in enumerate(nums):
        # nums[i] scores for rotation k when (i - k) mod n >= x: k in [(i+1) % n, (i - x + n) % n] cyclically
        lo, hi = (i + 1) % n, (i - x + n) % n
        if x == 0 or True:
            if lo <= hi: d[lo] += 1; d[hi + 1] -= 1
            else: d[0] += 1; d[hi + 1] -= 1; d[lo] += 1; d[n] -= 1
    best, bk, cur = -1, 0, 0
    for k in range(n):
        cur += d[k]
        if cur > best: best, bk = cur, k
    return bk
def br_b(nums):
    n = len(nums); sc = [sum(1 for i in range(n) if nums[(i + k) % n] <= i) for k in range(n)]
    return sc.index(max(sc))
check(bestRotation, br_b, lambda: (lambda n: [arr(n, 0, n - 1)])(ri(1, 9)), 500)
P(798, "bestRotation", [["nums", "number[]"]], "number",
"""Rotating `nums` by `k` gives `[nums[k], nums[k+1], ..., nums[n-1], nums[0], ..., nums[k-1]]`. After rotating, every element that is less than or equal to its new index scores one point. Return the rotation `k` (0 ≤ k < n) with the most points; on ties, the smallest `k`.

Constraints: 1 ≤ nums.length ≤ 5000, 0 ≤ nums[i] < nums.length.""", bestRotation,
 [[[2, 3, 1, 4, 0]], [[1, 3, 0, 2, 4]], [[0]], [[1, 0]]] + [(lambda n: [arr(n, 0, n - 1)])(ri(1, 200)) for _ in range(4)] + [[arr(5000, 0, 4999)]])

def minKBitFlips(nums, k):
    n = len(nums); d = [0] * (n + 1); cur = res = 0
    for i in range(n):
        cur ^= d[i]
        if nums[i] ^ cur == 0:
            if i + k > n: return -1
            res += 1; cur ^= 1; d[i + k] ^= 1
    return res
def mkbf_b(nums, k):
    n = len(nums); best = None
    for mask in range(1 << max(0, n - k + 1)):
        a = nums[:]
        for i in range(n - k + 1):
            if mask >> i & 1:
                for j in range(i, i + k): a[j] ^= 1
        if all(a):
            c = bin(mask).count("1"); best = c if best is None else min(best, c)
    return -1 if best is None else best
check(minKBitFlips, mkbf_b, lambda: (lambda n: [arr(n, 0, 1), ri(1, n)])(ri(1, 8)), 300)
P(995, "minKBitFlips", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a binary array. A k-bit flip picks a subarray of length exactly `k` and flips every bit in it. Return the fewest flips needed to make every element 1, or -1 if it can't be done.

Constraints: 1 ≤ nums.length ≤ 10⁴, nums[i] is 0 or 1, 1 ≤ k ≤ nums.length.""", minKBitFlips,
 [[[0, 1, 0], 1], [[1, 1, 0], 2], [[0, 0, 0, 1, 0, 1, 1, 0], 3], [[1], 1], [[0], 1]]
 + [(lambda n: [arr(n, 0, 1), ri(1, n)])(ri(1, 200)) for _ in range(3)] + [[arr(10000, 0, 1), 137], [[0] * 5000, 2]])

def minOperations3191(nums):
    a = nums[:]; c = 0
    for i in range(len(a) - 2):
        if a[i] == 0:
            c += 1
            for j in range(i, i + 3): a[j] ^= 1
    return c if a[-1] and a[-2] else -1
check(minOperations3191, lambda nums: mkbf_b(nums, 3), lambda: [arr(ri(3, 9), 0, 1)], 300)
P(3191, "minOperations", [["nums", "number[]"]], "number",
"""`nums` is a binary array. One operation flips any 3 consecutive elements. Return the fewest operations needed to make every element 1, or -1 if it can't be done.

Constraints: 3 ≤ nums.length ≤ 1.5 × 10⁴, nums[i] is 0 or 1.""", minOperations3191,
 [[[0, 1, 1, 1, 0, 0]], [[0, 1, 1, 1]], [[1, 1, 1]], [[0, 0, 0]]] + [[arr(ri(3, 200), 0, 1)] for _ in range(4)] + [[arr(15000, 0, 1)]])

def checkArray(nums, k):
    n = len(nums); d = [0] * (n + 1); cur = 0
    for i in range(n):
        cur += d[i]; v = nums[i] - cur
        if v < 0: return False
        if v:
            if i + k > n: return False
            cur += v; d[i + k] -= v
    return True
def ca_b(nums, k):
    a = nums[:]
    for i in range(len(a) - k + 1):
        v = a[i]
        if v < 0: return False
        for j in range(i, i + k): a[j] -= v
    return all(x == 0 for x in a)
check(checkArray, ca_b, lambda: (lambda n: [arr(n, 0, 3), ri(1, n)])(ri(1, 8)), 400)
def zeroable(n, k, ops):
    a = [0] * n
    for _ in range(ops):
        i = ri(0, n - k)
        for j in range(i, i + k): a[j] += 1
    return a
P(2772, "checkArray", [["nums", "number[]"], ["k", "number"]], "boolean",
"""One operation picks any subarray of length exactly `k` and decreases each of its elements by 1. Decide whether some sequence of operations makes every element 0.

Constraints: 1 ≤ nums.length ≤ 5000, 0 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ nums.length.""", checkArray,
 [[[2, 2, 3, 1, 1, 0], 3], [[1, 3, 1, 1], 2], [[0], 1], [[5, 5], 2]]
 + [(lambda n: [arr(n, 0, 3), ri(1, n)])(ri(1, 30)) for _ in range(2)] + [[zeroable(60, 4, 100), 4], [zeroable(5000, 50, 3000), 50],
    [(lambda a: a[:2500] + [a[2500] + 1] + a[2501:])(zeroable(5000, 7, 4000)), 7]])

def minMoves1674(nums, limit):
    n = len(nums); d = [0] * (2 * limit + 3)
    for i in range(n // 2):
        a, b = sorted((nums[i], nums[n - 1 - i]))
        d[2] += 2; d[2 * limit + 1] -= 2
        d[a + 1] -= 1; d[b + limit + 1] += 1
        d[a + b] -= 1; d[a + b + 1] += 1
    return min(accumulate(d[2:2 * limit + 1]))
def mm_b(nums, limit):
    n = len(nums); best = 10**9
    for t in range(2, 2 * limit + 1):
        c = 0
        for i in range(n // 2):
            a, b = nums[i], nums[n - 1 - i]
            if a + b == t: continue
            c += 1 if (1 <= t - a <= limit or 1 <= t - b <= limit) else 2
        best = min(best, c)
    return best
check(minMoves1674, mm_b, lambda: (lambda L: [arr(2 * ri(1, 4), 1, L), L])(ri(1, 6)))
P(1674, "minMoves", [["nums", "number[]"], ["limit", "number"]], "number",
"""`nums` has even length and every element lies in `[1, limit]`. In one move you replace any element with any integer in `[1, limit]`. The array is complementary if `nums[i] + nums[n - 1 - i]` is the same for every `i`. Return the fewest moves to make it complementary.

Constraints: 2 ≤ nums.length ≤ 5000, nums.length is even, 1 ≤ nums[i] ≤ limit ≤ 10⁴.""", minMoves1674,
 [[[1, 2, 4, 3], 4], [[1, 2, 2, 1], 2], [[1, 2, 1, 2], 2], [[1, 1], 1]]
 + [(lambda L: [arr(2 * ri(1, 100), 1, L), L])(ri(1, 100)) for _ in range(4)] + [[arr(4000, 1, 10**4), 10**4], [arr(5000, 1, 50), 50]])

def minChanges3224(nums, k):
    n = len(nums); d = [0] * (k + 2)
    for i in range(n // 2):
        a, b = nums[i], nums[n - 1 - i]; diff = abs(a - b); m = max(a, b, k - a, k - b)
        # X = diff: 0 changes; X <= m: 1 change; X > m: 2 changes
        d[0] += 1; d[diff] -= 1; d[diff + 1] += 1; d[m + 1] += 1
    return min(accumulate(d[:k + 1]))
def mc_b(nums, k):
    n = len(nums); best = 10**9
    for X in range(k + 1):
        c = 0
        for i in range(n // 2):
            a, b = nums[i], nums[n - 1 - i]
            if abs(a - b) == X: continue
            c += 1 if any(0 <= y <= k for y in (a + X, a - X, b + X, b - X)) else 2
        best = min(best, c)
    return best
check(minChanges3224, mc_b, lambda: (lambda K: [arr(2 * ri(1, 4), 0, K), K])(ri(0, 6)))
P(3224, "minChanges", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` has even length and every element lies in `[0, k]`. In one change you replace any element with any integer in `[0, k]`. Return the fewest changes so that there is an integer `X` with `|nums[i] - nums[n - 1 - i]| = X` for every `i`.

Constraints: 2 ≤ nums.length ≤ 5000, nums.length is even, 0 ≤ nums[i] ≤ k ≤ 10⁵.""", minChanges3224,
 [[[1, 0, 1, 2, 4, 3], 4], [[0, 1, 2, 3, 3, 6, 5, 4], 6], [[0, 0], 0], [[3, 9], 9]]
 + [(lambda K: [arr(2 * ri(1, 100), 0, K), K])(ri(0, 100)) for _ in range(4)] + [[arr(3000, 0, 10**5), 10**5], [arr(5000, 0, 20), 20]])

def meetRequirement(n, lights, requirement):
    d = [0] * (n + 1)
    for p, r in lights: d[max(0, p - r)] += 1; d[min(n - 1, p + r) + 1] -= 1
    return sum(1 for b, q in zip(accumulate(d), requirement) if b >= q)
def mr_b(n, lights, requirement):
    return sum(1 for i in range(n) if sum(1 for p, r in lights if abs(p - i) <= r) >= requirement[i])
check(meetRequirement, mr_b, lambda: (lambda n: [n, [[ri(0, n - 1), ri(0, 3)] for _ in range(4)], arr(n, 0, 3)])(ri(1, 8)))
P(2237, "meetRequirement", [["n", "number"], ["lights", "number[][]"], ["requirement", "number[]"]], "number",
"""A street has positions 0 to `n - 1`. Each street lamp `[position, range]` lights every position from `position - range` to `position + range` (clipped to the street). The brightness of a position is the number of lamps lighting it. Count the positions `i` whose brightness is at least `requirement[i]`.

Constraints: 1 ≤ n ≤ 3000, 1 ≤ lights.length ≤ 2000, 0 ≤ position < n, 0 ≤ range ≤ 3000, 0 ≤ requirement[i] ≤ 10.""", meetRequirement,
 [[5, [[0, 1], [2, 1], [3, 2]], [0, 2, 1, 4, 1]], [1, [[0, 1]], [2]], [3, [[1, 0]], [0, 1, 1]]]
 + [(lambda n: [n, [[ri(0, n - 1), ri(0, n // 4)] for _ in range(ri(1, 30))], arr(n, 0, 6)])(ri(1, 100)) for _ in range(4)]
 + [[3000, [[ri(0, 2999), ri(0, 300)] for _ in range(1500)], arr(3000, 0, 10)]])

def maxPower(stations, r, k):
    n = len(stations); pre = [0] + list(accumulate(stations))
    power = [pre[min(n, i + r + 1)] - pre[max(0, i - r)] for i in range(n)]
    def ok(t):
        d = [0] * (n + 1); add = 0; used = 0
        for i in range(n):
            add += d[i]; cur = power[i] + add
            if cur < t:
                need = t - cur; used += need
                if used > k: return False
                add += need; d[min(n, i + 2 * r + 1)] -= need
        return True
    lo, hi = 0, pre[n] + k
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def mp2_b(stations, r, k):
    n = len(stations); best = 0
    for comb in product(range(n), repeat=k):
        s = stations[:]
        for c in comb: s[c] += 1
        best = max(best, min(sum(s[max(0, i - r):i + r + 1]) for i in range(n)))
    return best
check(maxPower, mp2_b, lambda: (lambda n: [arr(n, 0, 3), ri(0, 2), ri(0, 3)])(ri(1, 5)), 200)
P(2528, "maxPower", [["stations", "number[]"], ["r", "number"], ["k", "number"]], "number",
"""Cities stand in a row and `stations[i]` power stations are in city `i`. A station in city `j` supplies every city `i` with `|i - j| ≤ r`. A city's power is the number of stations supplying it. You may build `k` more stations, in any cities. Return the largest possible minimum power over all cities.

Constraints: 1 ≤ stations.length ≤ 3000, 0 ≤ stations[i] ≤ 10⁵, 0 ≤ r ≤ stations.length - 1, 0 ≤ k ≤ 10⁹.""", maxPower,
 [[[1, 2, 4, 5, 0], 1, 2], [[4, 4, 4, 4], 0, 3], [[0], 0, 7], [[1, 0, 0, 0, 1], 0, 0]]
 + [(lambda n: [arr(n, 0, 10**5), ri(0, n - 1), ri(0, 10**6)])(ri(1, 100)) for _ in range(3)]
 + [[arr(3000, 0, 10**5), 10, 10**9], [arr(3000, 0, 10), 3, 5000]])

def isZeroArray(nums, queries):
    d = [0] * (len(nums) + 1)
    for a, b in queries: d[a] += 1; d[b + 1] -= 1
    return all(c >= x for c, x in zip(accumulate(d), nums))
P(3355, "isZeroArray", [["nums", "number[]"], ["queries", "number[][]"]], "boolean",
"""Process the queries in order. For a query `[l, r]` you may choose any subset of the indices in `[l, r]` and decrease each chosen element by 1. Decide whether some choice of subsets turns `nums` into all zeros.

Constraints: 1 ≤ nums.length ≤ 1500, 0 ≤ nums[i] ≤ 1000, 1 ≤ queries.length ≤ 800.""", isZeroArray,
 [[[1, 0, 1], [[0, 2]]], [[4, 3, 2, 1], [[1, 3], [0, 2]]], [[0], [[0, 0]]], [[2], [[0, 0]]]]
 + [(lambda n: [arr(n, 0, 3), ivs(ri(1, 20), 0, n - 1)])(ri(1, 30)) for _ in range(3)]
 + [(lambda Q: [[max(0, c - ri(0, 1)) for c in getModifiedArray(1500, [x + [1] for x in Q])], Q])(ivs(800, 0, 1499))]
 + [(lambda Q: [[max(0, c - (1 if R.random() < .999 else -1)) for c in getModifiedArray(1500, [x + [1] for x in Q])], Q])(ivs(800, 0, 1499))])

def minZeroArray(nums, queries):
    n = len(nums)
    def ok(k):
        d = [0] * (n + 1)
        for a, b, v in queries[:k]: d[a] += v; d[b + 1] -= v
        return all(c >= x for c, x in zip(accumulate(d), nums))
    if not ok(len(queries)): return -1
    lo, hi = 0, len(queries)
    while lo < hi:
        m = (lo + hi) // 2
        if ok(m): hi = m
        else: lo = m + 1
    return lo
def mza_b(nums, queries):
    for k in range(len(queries) + 1):
        c = [0] * len(nums)
        for a, b, v in queries[:k]:
            for i in range(a, b + 1): c[i] += v
        if all(x >= y for x, y in zip(c, nums)): return k
    return -1
check(minZeroArray, mza_b, lambda: (lambda n: [arr(n, 0, 5), [x + [ri(1, 3)] for x in ivs(ri(1, 6), 0, n - 1)]])(ri(1, 6)))
P(3356, "minZeroArray", [["nums", "number[]"], ["queries", "number[][]"]], "number",
"""A query `[l, r, val]` lets you decrease each element with index in `[l, r]` by any amount from 0 to `val`, chosen independently per element. Return the smallest `k` such that, using only the first `k` queries in order, `nums` can become all zeros, or -1 if even all the queries are not enough.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁵, 1 ≤ queries.length ≤ 2000, 1 ≤ val ≤ 5.""", minZeroArray,
 [[[2, 0, 2], [[0, 2, 1], [0, 2, 1], [1, 1, 3]]], [[4, 3, 2, 1], [[1, 3, 2], [0, 2, 1]]], [[0, 0], [[0, 1, 1]]], [[1, 2, 3, 2, 1], [[0, 1, 1], [1, 2, 1], [2, 3, 2], [3, 4, 1], [4, 4, 1]]]]
 + [(lambda n: [arr(n, 0, 6), [x + [ri(1, 5)] for x in ivs(ri(1, 30), 0, n - 1)]])(ri(1, 30)) for _ in range(3)]
 + [[arr(3000, 0, 300), [x + [ri(1, 5)] for x in ivs(2000, 0, 2999)]]])

def maxRemoval(nums, queries):
    n = len(nums); by = [[] for _ in range(n)]
    for a, b in queries: by[a].append(b)
    d = [0] * (n + 1); cur = 0; avail = []; used = 0
    for i in range(n):
        cur += d[i]
        for b in by[i]: heapq.heappush(avail, -b)
        while cur < nums[i]:
            if not avail or -avail[0] < i: return -1
            b = -heapq.heappop(avail); cur += 1; d[b + 1] -= 1; used += 1
    return len(queries) - used
def mr3362_b(nums, queries):
    m = len(queries); best = -1
    for mask in range(1 << m):
        c = [0] * len(nums)
        for j in range(m):
            if mask >> j & 1:
                for i in range(queries[j][0], queries[j][1] + 1): c[i] += 1
        if all(x >= y for x, y in zip(c, nums)): best = max(best, m - bin(mask).count("1"))
    return best
check(maxRemoval, mr3362_b, lambda: (lambda n: [arr(n, 0, 2), ivs(ri(1, 7), 0, n - 1)])(ri(1, 6)), 300)
P(3362, "maxRemoval", [["nums", "number[]"], ["queries", "number[][]"]], "number",
"""Each query `[l, r]`, if kept, lets you decrease each element with index in `[l, r]` by at most 1 (independently per element). Return the largest number of queries you can remove so that the remaining queries can still turn `nums` into all zeros, or -1 if even all the queries are not enough.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 1000, 1 ≤ queries.length ≤ 2000.""", maxRemoval,
 [[[2, 0, 2], [[0, 2], [0, 2], [1, 1]]], [[1, 1, 1, 1], [[1, 3], [0, 2], [1, 3], [1, 2]]], [[1, 2, 3, 4], [[0, 3]]], [[0], [[0, 0]]]]
 + [(lambda n: [arr(n, 0, 2), ivs(ri(1, 30), 0, n - 1)])(ri(1, 30)) for _ in range(3)]
 + [(lambda Q: [[max(0, c - ri(0, 3)) for c in getModifiedArray(3000, [x + [1] for x in Q])], Q])(ivs(2000, 0, 2999, 200))])

# ======================= Level 6: sweep line over events =======================

def minMeetingRooms(intervals):
    ev = sorted([(a, 1) for a, b in intervals] + [(b, -1) for a, b in intervals])
    cur = best = 0
    for _, d in ev: cur += d; best = max(best, cur)
    return best
def mmr_b(intervals):
    return max(sum(1 for a, b in intervals if a <= t < b) for t in range(0, 101))
def mtg(m, hi):
    out = []
    for _ in range(m):
        a = ri(0, hi - 1); out.append([a, ri(a + 1, hi)])
    return out
check(minMeetingRooms, mmr_b, lambda: [mtg(ri(1, 6), 100)])
P(253, "minMeetingRooms", [["intervals", "number[][]"]], "number",
"""Each meeting `[start, end]` occupies a room from `start` up to, but not including, `end` (a meeting ending at time t frees its room for one starting at t). Return the smallest number of rooms that can host every meeting.

Constraints: 1 ≤ intervals.length ≤ 2000, 0 ≤ start < end ≤ 10⁶.""", minMeetingRooms,
 [[[[0, 30], [5, 10], [15, 20]]], [[[7, 10], [2, 4]]], [[[1, 5], [5, 9]]], [[[1, 2]]]]
 + [[mtg(ri(1, 50), 100)] for _ in range(4)] + [[mtg(2000, 10**6)]])

def myCalendarTwo(bookings):
    ev = defaultdict(int); out = []
    for s, e in bookings:
        ev[s] += 1; ev[e] -= 1; cur = 0; ok = True
        for t in sorted(ev):
            cur += ev[t]
            if cur >= 3: ok = False; break
        if not ok: ev[s] -= 1; ev[e] += 1
        out.append(ok)
    return out
def mct_b(bookings):
    kept, out = [], []
    for s, e in bookings:
        ok = all(sum(1 for a, b in kept + [[s, e]] if a <= t < b) < 3 for t in range(s, e))
        if ok: kept.append([s, e])
        out.append(ok)
    return out
check(myCalendarTwo, mct_b, lambda: [mtg(ri(1, 8), 20)])
P(731, "myCalendarTwo", [["bookings", "number[][]"]], "boolean[]",
"""Process calendar bookings in order. Each booking `[start, end]` covers the half-open interval `[start, end)`. Accept a booking unless adding it would make some moment covered by three accepted bookings; a rejected booking is not added. Return, for each booking, whether it was accepted.

Constraints: 1 ≤ bookings.length ≤ 600, 0 ≤ start < end ≤ 10⁹.""", myCalendarTwo,
 [[[[10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]]], [[[1, 2], [1, 2], [1, 2]]], [[[0, 1000000000]]]]
 + [[mtg(ri(1, 40), 100)] for _ in range(4)] + [[mtg(600, 10**9)], [mtg(600, 2000)]])

def myCalendarThree(bookings):
    ev = defaultdict(int); out = []
    for s, e in bookings:
        ev[s] += 1; ev[e] -= 1; cur = best = 0
        for t in sorted(ev): cur += ev[t]; best = max(best, cur)
        out.append(best)
    return out
def mc3_b(bookings):
    out = []
    for k in range(len(bookings)):
        out.append(max(sum(1 for a, b in bookings[:k + 1] if a <= t < b) for t in range(0, 41)))
    return out
check(myCalendarThree, mc3_b, lambda: [mtg(ri(1, 8), 40)])
P(732, "myCalendarThree", [["bookings", "number[][]"]], "number[]",
"""Add calendar bookings one at a time; every booking is accepted. Each booking `[start, end]` covers the half-open interval `[start, end)`. After each booking, output the largest number of bookings that cover a single moment so far.

Constraints: 1 ≤ bookings.length ≤ 400, 0 ≤ start < end ≤ 10⁹.""", myCalendarThree,
 [[[[10, 20], [50, 60], [10, 40], [5, 15], [5, 10], [25, 55]]], [[[1, 2], [2, 3]]], [[[0, 5]]]]
 + [[mtg(ri(1, 40), 100)] for _ in range(4)] + [[mtg(400, 10**9)], [mtg(400, 300)]])

def splitPainting(segments):
    d = defaultdict(int)
    for a, b, c in segments: d[a] += c; d[b] -= c
    ks = sorted(d); out = []; cur = 0
    for i in range(len(ks) - 1):
        cur += d[ks[i]]
        if cur: out.append([ks[i], ks[i + 1], cur])
    return out
P(1943, "splitPainting", [["segments", "number[][]"]], "number[][]",
"""A painting is a number line. Each segment `[start, end, color]` paints the half-open interval `[start, end)` with a distinct color value; overlapping colors mix. Describe a mix by the sum of its color values. Return the painting as a list of `[start, end, sum]` for the maximal half-open pieces where the set of colors is constant, skipping unpainted parts, in increasing order of `start`. Split pieces wherever the set of colors changes, even if the sum stays the same.

Constraints: 1 ≤ segments.length ≤ 400, 1 ≤ start < end ≤ 10⁵, 1 ≤ color ≤ 10⁹, colors are distinct.""", splitPainting,
 [[[[1, 4, 5], [4, 7, 7], [1, 7, 9]]], [[[1, 7, 9], [6, 8, 15], [8, 10, 7]]], [[[1, 4, 5], [1, 4, 7], [4, 7, 1], [4, 7, 11]]]]
 + [[[[a, b, c] for (a, b), c in zip(mtg(m, 50), R.sample(range(1, 10**9), m))]] for m in (ri(1, 20) for _ in range(4))]
 + [[[[a + 1, b + 1, c] for (a, b), c in zip(mtg(400, 10**5 - 1), R.sample(range(1, 10**9), 400))]]])

def averageHeightOfBuildings(buildings):
    cnt = defaultdict(int); sm = defaultdict(int)
    for a, b, h in buildings: cnt[a] += 1; cnt[b] -= 1; sm[a] += h; sm[b] -= h
    ks = sorted(cnt); out = []; c = s = 0
    for i in range(len(ks) - 1):
        c += cnt[ks[i]]; s += sm[ks[i]]
        if c:
            avg = s // c
            if out and out[-1][1] == ks[i] and out[-1][2] == avg: out[-1][1] = ks[i + 1]
            else: out.append([ks[i], ks[i + 1], avg])
    return out
def ahb_b(buildings):
    out = []
    for t in range(0, 61):
        hs = [h for a, b, h in buildings if a <= t < b]
        if hs:
            avg = sum(hs) // len(hs)
            if out and out[-1][1] == t and out[-1][2] == avg: out[-1][1] = t + 1
            else: out.append([t, t + 1, avg])
    return out
check(averageHeightOfBuildings, ahb_b, lambda: [[x + [ri(1, 6)] for x in mtg(ri(1, 6), 60)]])
P(2015, "averageHeightOfBuildings", [["buildings", "number[][]"]], "number[][]",
"""Each building `[start, end, height]` stands on the half-open interval `[start, end)` of a street. At any point, the average height is the sum of the heights of the buildings there divided by their count, rounded down. Describe the street as a list of `[left, right, average]` segments over the half-open interval `[left, right)`, in increasing order, covering every point that has at least one building and nothing else. Use as few segments as possible: two touching segments with the same average must be merged into one.

Constraints: 1 ≤ buildings.length ≤ 400, 0 ≤ start < end ≤ 10⁸, 1 ≤ height ≤ 10⁵.""", averageHeightOfBuildings,
 [[[[1, 4, 2], [3, 9, 4]]], [[[1, 3, 2], [2, 5, 3], [2, 8, 3]]], [[[1, 2, 1], [5, 6, 1]]], [[[0, 2, 3], [2, 5, 3]]]]
 + [[[x + [ri(1, 6)] for x in mtg(ri(1, 30), 100)]] for _ in range(4)] + [[[x + [ri(1, 10**5)] for x in mtg(400, 10**8)]]])

def brightestPosition(lights):
    ev = defaultdict(int)
    for p, r in lights: ev[p - r] += 1; ev[p + r + 1] -= 1
    cur = best = 0; bp = None
    for t in sorted(ev):
        cur += ev[t]
        if cur > best: best, bp = cur, t
    return bp
def bp_b(lights):
    lo = min(p - r for p, r in lights); hi = max(p + r for p, r in lights)
    b = [(sum(1 for p, r in lights if p - r <= t <= p + r), -t) for t in range(lo, hi + 1)]
    return -max(b)[1]
check(brightestPosition, bp_b, lambda: [[[ri(-20, 20), ri(0, 6)] for _ in range(ri(1, 6))]])
P(2021, "brightestPosition", [["lights", "number[][]"]], "number",
"""Each street lamp `[position, range]` lights every integer position from `position - range` to `position + range`. The brightness of a position is the number of lamps lighting it. Return the brightest position; on ties, the smallest one.

Constraints: 1 ≤ lights.length ≤ 1500, -10⁸ ≤ position ≤ 10⁸, 0 ≤ range ≤ 10⁸.""", brightestPosition,
 [[[[-3, 2], [1, 2], [3, 3]]], [[[1, 0], [0, 1]]], [[[1, 2]]], [[[5, 0], [-5, 0]]]]
 + [[[[ri(-100, 100), ri(0, 30)] for _ in range(ri(1, 40))]] for _ in range(3)] + [[[[ri(-10**8, 10**8), ri(0, 10**7)] for _ in range(1500)]]])

def fullBloomFlowers(flowers, people):
    st = sorted(a for a, b in flowers); en = sorted(b for a, b in flowers)
    return [bisect.bisect_right(st, t) - bisect.bisect_left(en, t) for t in people]
def fbf_b(flowers, people): return [sum(1 for a, b in flowers if a <= t <= b) for t in people]
check(fullBloomFlowers, fbf_b, lambda: [ivs(ri(1, 6), 1, 20), arr(ri(1, 6), 1, 20)])
P(2251, "fullBloomFlowers", [["flowers", "number[][]"], ["people", "number[]"]], "number[]",
"""Flower `i` is in full bloom from day `flowers[i][0]` to day `flowers[i][1]`, both inclusive. Person `j` arrives on day `people[j]`. Return, for each person, how many flowers are in full bloom when they arrive.

Constraints: 1 ≤ flowers.length ≤ 1000, 1 ≤ start ≤ end ≤ 10⁹, 1 ≤ people.length ≤ 800, 1 ≤ people[j] ≤ 10⁹.""", fullBloomFlowers,
 [[[[1, 6], [3, 7], [9, 12], [4, 13]], [2, 3, 7, 11]], [[[1, 10], [3, 3]], [3, 3, 2]], [[[5, 5]], [4, 5, 6]]]
 + [[ivs(ri(1, 30), 1, 50), arr(ri(1, 30), 1, 50)] for _ in range(4)] + [[ivs(1000, 1, 10**9), arr(800, 1, 10**9)]])

def minGroups(intervals):
    ev = sorted([(a, -1) for a, b in intervals] + [(b, 1) for a, b in intervals])   # starts before ends at the same time
    cur = best = 0
    for _, d in ev: cur -= d; best = max(best, cur)
    return best
def mg_b(intervals): return max(sum(1 for a, b in intervals if a <= t <= b) for t in range(1, 41))
check(minGroups, mg_b, lambda: [ivs(ri(1, 8), 1, 40)])
P(2406, "minGroups", [["intervals", "number[][]"]], "number",
"""Each interval `[left, right]` is closed (it includes both ends). Split the intervals into groups so that no two intervals in the same group intersect; intervals that share even one point intersect. Return the smallest number of groups.

Constraints: 1 ≤ intervals.length ≤ 2200, 1 ≤ left ≤ right ≤ 10⁶.""", minGroups,
 [[[[5, 10], [6, 8], [1, 5], [2, 3], [1, 10]]], [[[1, 3], [5, 6], [8, 10], [11, 13]]], [[[1, 1], [1, 1]]], [[[1, 2], [2, 3]]]]
 + [[ivs(ri(1, 40), 1, 100)] for _ in range(4)] + [[ivs(2200, 1, 10**6, 5000)]])

def maxFrequency3346(nums, k, numOperations):
    cnt = Counter(nums); d = defaultdict(int)
    for x in nums: d[x - k] += 1; d[x + k + 1] -= 1
    pts = sorted(set(d) | set(cnt)); cur = best = 0
    for t in pts:
        cur += d[t]
        best = max(best, min(cur, cnt[t] + numOperations))
    return best
def mf_b(nums, k, numOperations):
    best = 0
    for t in range(min(nums) - k, max(nums) + k + 1):
        same = sum(1 for x in nums if x == t); reach = sum(1 for x in nums if x != t and abs(x - t) <= k)
        best = max(best, same + min(reach, numOperations))
    return best
check(maxFrequency3346, mf_b, lambda: (lambda n: [arr(n, 1, 15), ri(0, 4), ri(0, n)])(ri(1, 8)))
MF = """In one operation you pick an index you have not picked before and add any integer in `[-k, k]` to that element. You perform exactly `numOperations` operations (adding 0 is allowed). Return the largest possible frequency of a single value in `nums` afterwards."""
P(3346, "maxFrequency", [["nums", "number[]"], ["k", "number"], ["numOperations", "number"]], "number", MF + """

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ 10⁵, 0 ≤ numOperations ≤ nums.length.""", maxFrequency3346,
 [[[1, 4, 5], 1, 2], [[5, 11, 20, 20], 5, 1], [[7], 0, 1], [[1, 2, 3, 4], 0, 4]]
 + [(lambda n: [arr(n, 1, 100), ri(0, 20), ri(0, n)])(ri(1, 50)) for _ in range(3)] + [[arr(3000, 1, 10**5), 500, 1200]])
P(3347, "maxFrequency", [["nums", "number[]"], ["k", "number"], ["numOperations", "number"]], "number", MF + """ Values and `k` can be large, so work with event points rather than every value.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹, 0 ≤ numOperations ≤ nums.length.""", maxFrequency3346,
 [[[1, 4, 5], 1, 2], [[5, 11, 20, 20], 5, 1], [[1000000000], 1000000000, 1], [[1, 90, 1000000000], 50, 3]]
 + [(lambda n: [arr(n, 1, 10**9), ri(0, 10**8), ri(0, n)])(ri(1, 50)) for _ in range(3)] + [[arr(2000, 1, 10**9), 10**6, 900]])

dump(__file__)

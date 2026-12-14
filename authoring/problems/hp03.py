from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ======================= 2530 =======================
def maxKelements(nums, k):
    h = [-x for x in nums]; heapq.heapify(h); s = 0
    for _ in range(k):
        x = -heapq.heappop(h); s += x; heapq.heappush(h, -((x + 2) // 3))
    return s
def mk_b(nums, k):
    a = nums[:]; s = 0
    for _ in range(k):
        i = a.index(max(a)); s += a[i]; a[i] = -(-a[i] // 3)
    return s
check(maxKelements, mk_b, lambda: [arr(ri(1, 6), 1, 50), ri(1, 10)])
P(2530, "maxKelements", [["nums", "number[]"], ["k", "number"]], "number",
"""You start with a score of 0. Do exactly `k` operations; in each one, pick any index `i`, add `nums[i]` to your score, then replace `nums[i]` with `ceil(nums[i] / 3)`. Return the largest score you can reach.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ k ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", maxKelements,
 [[[10, 10, 10, 10, 10], 5], [[1, 10, 3, 3, 3], 3], [[7], 4], [[1, 1, 1], 5], [[10**9], 1]]
 + [[arr(ri(1, 50), 1, 100), ri(1, 60)] for _ in range(3)] + [[arr(2000, 1, 10**9), 2000]])

# ======================= 2532 =======================
def findCrossingTime(n, k, time):
    key = lambda i: (-(time[i][0] + time[i][2]), -i)
    lw, rw, lwork, rwork = [], [], [], []
    for i in range(k): heapq.heappush(lw, (key(i), i))
    t = 0; last = 0
    while True:
        while lwork and lwork[0][0] <= t:
            _, i = heapq.heappop(lwork); heapq.heappush(lw, (key(i), i))
        while rwork and rwork[0][0] <= t:
            _, i = heapq.heappop(rwork); heapq.heappush(rw, (key(i), i))
        if rw:
            _, i = heapq.heappop(rw); t += time[i][2]; last = t
            heapq.heappush(lwork, (t + time[i][3], i))
        elif n > 0 and lw:
            _, i = heapq.heappop(lw); t += time[i][0]; n -= 1
            heapq.heappush(rwork, (t + time[i][1], i))
        else:
            cand = []
            if rwork: cand.append(rwork[0][0])
            if n > 0 and lwork: cand.append(lwork[0][0])
            if not cand: return last
            t = max(t, min(cand))
def fct_b(n, k, time):
    # unit-step simulation: state, busy-until
    st = ["LW"] * k; until = [0] * k; bridge = 0; left = n; done = 0; last = 0; t = 0
    eff = lambda i: (time[i][0] + time[i][2], i)
    while done < n:
        for i in range(k):
            if until[i] == t and st[i] in ("XL", "PUT", "XR", "PICK"):
                if st[i] == "XL": st[i] = "PUT"; until[i] = t + time[i][3]; done += 1; last = t
                elif st[i] == "PUT": st[i] = "LW"
                elif st[i] == "XR": st[i] = "PICK"; until[i] = t + time[i][1]
                else: st[i] = "RW"
        # a PUT that just started cannot finish at t (times >= 1)
        if bridge <= t:
            r = [i for i in range(k) if st[i] == "RW"]
            l = [i for i in range(k) if st[i] == "LW"]
            if r:
                i = max(r, key=eff); st[i] = "XL"; until[i] = bridge = t + time[i][2]
            elif left > 0 and l:
                i = max(l, key=eff); st[i] = "XR"; until[i] = bridge = t + time[i][0]; left -= 1
        t += 1
    return last
check(findCrossingTime, fct_b, lambda: (lambda k: [ri(1, 6), k, [arr(4, 1, 5) for _ in range(k)]])(ri(1, 4)), 300)
P(2532, "findCrossingTime", [["n", "number"], ["k", "number"], ["time", "number[][]"]], "number",
"""`n` boxes sit in an old warehouse on the right bank of a river and must be moved to a new warehouse on the left bank. There are `k` workers, all starting on the left bank, and a bridge that only one worker can be on at a time. `time[i] = [right, pick, left, put]` for worker `i`: crossing left to right takes `right` minutes, picking a box at the old warehouse takes `pick`, crossing right to left with the box takes `left`, and putting the box in the new warehouse takes `put`. Picking and putting can happen in parallel for any number of workers.

Worker `i` is less efficient than worker `j` if `right_i + left_i > right_j + left_j`, or the sums are equal and `i > j`. Whenever the bridge is free:
- if any worker is waiting on the right bank (done picking), the least efficient of them crosses to the left;
- otherwise, if some box has not yet been taken by any worker and someone waits on the left bank (done putting, or not started), the least efficient of them crosses to the right to fetch a box. Nobody crosses to the right once every box has been taken.

A worker who finishes an action at the same minute the bridge frees up is already waiting. Return the minute at which the last box reaches the left bank (the moment its carrier finishes crossing; putting time is not counted).

Constraints: 1 ≤ n, k ≤ 300, 1 ≤ each time value ≤ 1000.""", findCrossingTime,
 [[1, 3, [[1, 1, 2, 1], [1, 1, 3, 1], [1, 1, 4, 1]]], [3, 2, [[1, 9, 1, 8], [10, 10, 10, 10]]], [2, 1, [[2, 3, 4, 5]]],
  [1, 1, [[1, 1, 1, 1]]], [5, 3, [[2, 2, 2, 2]] * 3]]
 + [(lambda k: [ri(1, 30), k, [arr(4, 1, 20) for _ in range(k)]])(ri(1, 8)) for _ in range(4)]
 + [[300, 300, [arr(4, 1, 1000) for _ in range(300)]], [300, 5, [arr(4, 1, 1000) for _ in range(5)]]])

# ======================= 2542 =======================
def maxScore(nums1, nums2, k):
    pairs = sorted(zip(nums2, nums1), reverse=True); h = []; s = 0; best = 0
    for b, a in pairs:
        heapq.heappush(h, a); s += a
        if len(h) > k: s -= heapq.heappop(h)
        if len(h) == k: best = max(best, s * b)
    return best
def ms_b(nums1, nums2, k):
    return max(sum(nums1[i] for i in c) * min(nums2[i] for i in c) for c in combinations(range(len(nums1)), k))
check(maxScore, ms_b, lambda: (lambda n: [arr(n, 0, 10), arr(n, 0, 10), ri(1, n)])(ri(1, 7)))
P(2542, "maxScore", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number",
"""Two arrays `nums1` and `nums2` have the same length. Choose exactly `k` distinct indices. Their score is (the sum of `nums1` at those indices) × (the minimum of `nums2` at those indices). Return the largest possible score.

Constraints: 1 ≤ k ≤ nums1.length = nums2.length ≤ 2000, 0 ≤ nums1[i], nums2[i] ≤ 10⁵.""", maxScore,
 [[[1, 3, 3, 2], [2, 1, 3, 4], 3], [[4, 2, 3, 1, 1], [7, 5, 10, 9, 6], 1], [[5, 1], [1, 5], 2], [[0, 0], [0, 0], 1], [[7], [3], 1]]
 + [(lambda n: [arr(n, 0, 100), arr(n, 0, 100), ri(1, n)])(ri(1, 60)) for _ in range(3)]
 + [[arr(2000, 0, 10**5), arr(2000, 0, 10**5), 400]])

# ======================= 2551 =======================
def putMarbles(weights, k):
    p = sorted(weights[i] + weights[i + 1] for i in range(len(weights) - 1))
    return sum(p[len(p) - k + 1:]) - sum(p[:k - 1]) if k > 1 else 0
def pm_b(weights, k):
    n = len(weights); vals = []
    for cuts in combinations(range(1, n), k - 1):
        b = [0] + list(cuts) + [n]
        vals.append(sum(weights[b[i]] + weights[b[i + 1] - 1] for i in range(k)))
    return max(vals) - min(vals)
check(putMarbles, pm_b, lambda: (lambda n: [arr(n, 1, 20), ri(1, n)])(ri(1, 8)))
P(2551, "putMarbles", [["weights", "number[]"], ["k", "number"]], "number",
"""Marbles lie in a row with weights `weights`. Split the row into exactly `k` non-empty contiguous bags. A bag holding marbles `i..j` costs `weights[i] + weights[j]`, and a distribution's score is the total cost of its bags. Return the maximum score minus the minimum score over all distributions.

Constraints: 1 ≤ k ≤ weights.length ≤ 2500, 1 ≤ weights[i] ≤ 10⁹.""", putMarbles,
 [[[1, 3, 5, 1], 2], [[1, 3], 2], [[4, 9, 2, 7, 5], 3], [[5], 1], [[3, 3, 3, 3], 4], [[2, 8, 1], 1]]
 + [(lambda n: [arr(n, 1, 1000), ri(1, n)])(ri(1, 80)) for _ in range(3)]
 + [[arr(2500, 1, 10**9), 1200]])

# ======================= 2558 =======================
def pickGifts(gifts, k):
    h = [-x for x in gifts]; heapq.heapify(h)
    for _ in range(k): heapq.heapreplace(h, -math.isqrt(-h[0]))
    return -sum(h)
def pg_b(gifts, k):
    a = gifts[:]
    for _ in range(k):
        i = a.index(max(a)); a[i] = math.isqrt(a[i])
    return sum(a)
check(pickGifts, pg_b, lambda: [arr(ri(1, 6), 1, 200), ri(1, 10)])
P(2558, "pickGifts", [["gifts", "number[]"], ["k", "number"]], "number",
"""`gifts[i]` is the number of gifts in pile `i`. Each second, for `k` seconds, take the pile with the most gifts (any of them if several tie) and leave only `floor(sqrt(x))` gifts in it, where `x` is its current size. Return the total number of gifts left after `k` seconds.

Constraints: 1 ≤ gifts.length ≤ 3000, 1 ≤ gifts[i] ≤ 10⁹, 1 ≤ k ≤ 10⁴.""", pickGifts,
 [[[25, 64, 9, 4, 100], 4], [[1, 1, 1, 1], 4], [[1000000000], 3], [[7], 1], [[2, 2], 10]]
 + [[arr(ri(1, 60), 1, 10**4), ri(1, 100)] for _ in range(3)] + [[arr(3000, 1, 10**9), 10**4]])

# ======================= 2593 =======================
def findScore(nums):
    n = len(nums); mark = [False] * n; s = 0
    for v, i in sorted((v, i) for i, v in enumerate(nums)):
        if mark[i]: continue
        s += v; mark[i] = True
        if i > 0: mark[i - 1] = True
        if i + 1 < n: mark[i + 1] = True
    return s
def fs_b(nums):
    n = len(nums); mark = [False] * n; s = 0
    while not all(mark):
        i = min((nums[j], j) for j in range(n) if not mark[j])[1]
        s += nums[i]
        for j in (i - 1, i, i + 1):
            if 0 <= j < n: mark[j] = True
    return s
check(findScore, fs_b, lambda: [arr(ri(1, 9), 1, 5)])
P(2593, "findScore", [["nums", "number[]"]], "number",
"""Start with score 0 and no element marked. While some element is unmarked: choose the smallest unmarked value (the lowest index among ties), add it to the score, and mark it together with its two neighbours (those that exist). Return the final score.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁶.""", findScore,
 [[[2, 1, 3, 4, 5, 2]], [[2, 3, 5, 1, 3, 2]], [[4]], [[1, 1, 1, 1, 1]], [[5, 4, 3, 2, 1]]]
 + [[arr(ri(1, 80), 1, 10)] for _ in range(3)] + [[arr(4000, 1, 10**6)]])

# ======================= 2599 =======================
def makePrefSumNonNegative(nums):
    h = []; s = 0; ops = 0
    for x in nums:
        s += x
        if x < 0: heapq.heappush(h, x)
        while s < 0:
            s -= heapq.heappop(h); ops += 1
    return ops
def mp_b(nums):
    n = len(nums)
    for c in range(n + 1):
        for S in combinations(range(n), c):
            rest = [nums[i] for i in range(n) if i not in S] + sorted((nums[i] for i in S), reverse=True)
            if all(p >= 0 for p in accumulate(rest)): return c
def mpGen(n, lo=-10, hi=10):
    a = arr(n, lo, hi)
    while sum(a) < 0:
        i = ri(0, n - 1); a[i] = ri(0, hi)
    return a
check(makePrefSumNonNegative, mp_b, lambda: [mpGen(ri(1, 8))])
P(2599, "makePrefSumNonNegative", [["nums", "number[]"]], "number",
"""In one operation you may take any element of `nums` out of its place and append it to the end of the array. Return the minimum number of operations needed so that every prefix sum of the array is non-negative. The total sum of `nums` is non-negative, so this is always possible.

Constraints: 1 ≤ nums.length ≤ 2500, -10⁹ ≤ nums[i] ≤ 10⁹, sum(nums) ≥ 0.""", makePrefSumNonNegative,
 [[[2, 3, -5, 4]], [[3, -5, -2, 6]], [[0]], [[-1, 1]], [[-3, -2, -1, 10]], [[5, 5, 5]]]
 + [[mpGen(ri(1, 80), -100, 100)] for _ in range(3)] + [[mpGen(2500, -10**9, 10**9)]])

# ======================= 2611 =======================
def miceAndCheese(reward1, reward2, k):
    d = sorted((a - b for a, b in zip(reward1, reward2)), reverse=True)
    return sum(reward2) + sum(d[:k])
def mc_b(reward1, reward2, k):
    n = len(reward1)
    return max(sum(reward1[i] if i in c else reward2[i] for i in range(n)) for c in combinations(range(n), k))
check(miceAndCheese, mc_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, 10), ri(0, n)])(ri(1, 7)))
P(2611, "miceAndCheese", [["reward1", "number[]"], ["reward2", "number[]"], ["k", "number"]], "number",
"""Two mice share `n` pieces of cheese, and each piece is eaten by exactly one mouse. Piece `i` is worth `reward1[i]` points if the first mouse eats it and `reward2[i]` if the second does. The first mouse must eat exactly `k` pieces. Return the maximum total points.

Constraints: 1 ≤ n = reward1.length = reward2.length ≤ 3000, 1 ≤ reward1[i], reward2[i] ≤ 1000, 0 ≤ k ≤ n.""", miceAndCheese,
 [[[1, 1, 3, 4], [4, 4, 1, 1], 2], [[1, 1], [1, 1], 2], [[5, 2, 8], [3, 9, 1], 0], [[7], [2], 1], [[1, 2, 3], [3, 2, 1], 3]]
 + [(lambda n: [arr(n, 1, 1000), arr(n, 1, 1000), ri(0, n)])(ri(1, 60)) for _ in range(3)]
 + [[arr(3000, 1, 1000), arr(3000, 1, 1000), 1200]])

# ======================= 2679 =======================
def matrixSum(nums):
    rows = [sorted(r) for r in nums]
    return sum(max(c) for c in zip(*rows))
def msum_b(nums):
    a = [r[:] for r in nums]; s = 0
    while a[0]:
        s += max(r.pop(r.index(max(r))) for r in a)
    return s
check(matrixSum, msum_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 9)])
P(2679, "matrixSum", [["nums", "number[][]"]], "number",
"""`nums` is a matrix whose rows all have the same length. Repeat until the matrix is empty: remove the largest number from every row (any one of them on ties), then add the largest of the removed numbers to your score. Return the final score.

Constraints: 1 ≤ nums.length ≤ 80, 1 ≤ nums[i].length ≤ 80, 0 ≤ nums[i][j] ≤ 1000.""", matrixSum,
 [[[[7, 2, 1], [6, 4, 2], [6, 5, 3], [3, 2, 1]]], [[[1]]], [[[1, 8, 5], [9, 0, 2]]], [[[4, 4, 4]]], [[[3], [9], [2]]]]
 + [[grid(ri(1, 20), ri(1, 20), 0, 1000)] for _ in range(3)] + [[grid(80, 80, 0, 1000)]])

# ======================= 2931 =======================
def maxSpending(values):
    return sum(v * (i + 1) for i, v in enumerate(sorted(x for r in values for x in r)))
def msp_b(values):
    m, n = len(values), len(values[0])
    @lru_cache(None)
    def f(st):
        d = sum(n - x for x in st) + 1; best = 0
        for i, x in enumerate(st):
            if x > 0:
                nst = st[:i] + (x - 1,) + st[i + 1:]
                best = max(best, values[i][x - 1] * d + f(nst))
        return best
    return f(tuple([n] * m))
def spendGen(m, n, hi):
    return [sorted(arr(n, 1, hi), reverse=True) for _ in range(m)]
check(maxSpending, msp_b, lambda: [spendGen(ri(1, 3), ri(1, 3), 9)])
P(2931, "maxSpending", [["values", "number[][]"]], "number",
"""There are `m` shops with `n` items each; `values[i]` lists shop `i`'s item values in non-increasing order. On day `d` (days are numbered from 1), you buy exactly one item: pick any shop that still has items and buy its rightmost remaining item `j`, paying `values[i][j] * d`. After `m * n` days every item is bought. Return the maximum total amount you can spend.

Constraints: 1 ≤ m ≤ 10, 1 ≤ n ≤ 1000, m · n ≤ 2500, 1 ≤ values[i][j] ≤ 10⁶, each row is non-increasing.""", maxSpending,
 [[[[8, 5, 2], [6, 4, 1], [9, 7, 3]]], [[[10, 8, 6, 4, 2], [9, 7, 5, 3, 2]]], [[[1]]], [[[5, 5, 5]]]]
 + [[spendGen(ri(1, 10), ri(1, 30), 10**6)] for _ in range(3)] + [[spendGen(10, 250, 10**6)], [spendGen(1, 800, 10**6)]])

# ======================= 2974 =======================
def numberGame(nums):
    a = sorted(nums)
    for i in range(0, len(a), 2): a[i], a[i + 1] = a[i + 1], a[i]
    return a
def ng_b(nums):
    a = nums[:]; out = []
    while a:
        x = min(a); a.remove(x); y = min(a); a.remove(y); out += [y, x]
    return out
check(numberGame, ng_b, lambda: [arr(2 * ri(1, 5), 1, 9)])
P(2974, "numberGame", [["nums", "number[]"]], "number[]",
"""Alice and Bob play with an array `nums` of even length and an initially empty array `arr`. Each round, Alice removes the minimum element of `nums`, then Bob removes the minimum of what remains; then Bob appends his number to `arr`, and then Alice appends hers. The game ends when `nums` is empty. Return `arr`.

Constraints: 2 ≤ nums.length ≤ 100, nums.length is even, 1 ≤ nums[i] ≤ 100.""", numberGame,
 [[[5, 4, 2, 3]], [[2, 5]], [[7, 7, 1, 1]], [[1, 2, 3, 4, 5, 6]]]
 + [[arr(2 * ri(1, 50), 1, 100)] for _ in range(4)] + [[arr(100, 1, 100)]])

# ======================= 3066 =======================
def minOperations(nums, k):
    h = nums[:]; heapq.heapify(h); ops = 0
    while h[0] < k:
        x = heapq.heappop(h); y = heapq.heappop(h)
        heapq.heappush(h, 2 * x + y); ops += 1
    return ops
def mo_b(nums, k):
    a = nums[:]; ops = 0
    while min(a) < k:
        a.sort(); x, y = a[0], a[1]; a = a[2:] + [2 * x + y]; ops += 1
    return ops
def moCase(n, hi, khi):
    a = arr(n, 1, hi); k = ri(1, khi)
    # guarantee feasibility: at least one element already >= k, or answer reachable
    if max(a) < k: a[ri(0, n - 1)] = k
    return [a, k]
check(minOperations, mo_b, lambda: moCase(ri(1, 8), 20, 40))
P(3066, "minOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation, remove the two smallest numbers `x ≤ y` from `nums` and insert `2 * x + y`. An operation needs at least two numbers in the array. Return the minimum number of operations after which every element is at least `k`. The input guarantees this is reachable.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹, some element of `nums` is at least `k`.""", minOperations,
 [[[2, 11, 10, 1, 3], 10], [[1, 1, 2, 4, 9], 20], [[5], 5], [[1, 1, 1, 1], 1], [[1, 2, 1000000000], 1000000000]]
 + [moCase(ri(2, 60), 100, 500) for _ in range(3)] + [moCase(1500, 10**9, 10**9), moCase(2500, 1000, 10**9)])

# ======================= 3080 =======================
def unmarkedSumArray(nums, queries):
    n = len(nums); mark = [False] * n; order = sorted(range(n), key=lambda i: (nums[i], i))
    p = 0; s = sum(nums); out = []
    for idx, k in queries:
        if not mark[idx]: mark[idx] = True; s -= nums[idx]
        while k and p < n:
            i = order[p]; p += 1
            if not mark[i]: mark[i] = True; s -= nums[i]; k -= 1
        out.append(s)
    return out
def us_b(nums, queries):
    n = len(nums); mark = [False] * n; out = []
    for idx, k in queries:
        mark[idx] = True
        for _ in range(k):
            c = [(nums[j], j) for j in range(n) if not mark[j]]
            if c: mark[min(c)[1]] = True
        out.append(sum(nums[j] for j in range(n) if not mark[j]))
    return out
def usCase(n, m, hi, khi):
    return [arr(n, 1, hi), [[ri(0, n - 1), ri(0, khi)] for _ in range(m)]]
check(unmarkedSumArray, us_b, lambda: usCase(ri(1, 8), ri(1, 5), 5, 3))
P(3080, "unmarkedSumArray", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""All elements of `nums` start unmarked. Process the queries `[index, k]` in order: first mark element `index` if it is not already marked; then mark the `k` unmarked elements with the smallest values (lowest index among equal values), or all remaining unmarked elements if fewer than `k` are left. After each query, record the sum of the unmarked elements. Return the recorded sums.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ queries.length ≤ nums.length, 0 ≤ index < nums.length, 0 ≤ k ≤ nums.length.""", unmarkedSumArray,
 [[[1, 2, 2, 1, 2, 3, 1], [[1, 2], [3, 3], [4, 2]]], [[1, 4, 2, 3], [[0, 1]]], [[5, 5], [[1, 0], [1, 0], [0, 5]]], [[7], [[0, 1]]]]
 + [usCase(ri(1, 60), ri(1, 30), 20, 5) for _ in range(3)] + [usCase(2500, 600, 10**5, 10)])

# ======================= 3081 =======================
def minimizeStringValue(s):
    cnt = Counter(c for c in s if c != "?")
    h = [(cnt[c], c) for c in AZ]; heapq.heapify(h); pick = []
    for _ in range(s.count("?")):
        c, ch = heapq.heappop(h); pick.append(ch); heapq.heappush(h, (c + 1, ch))
    pick.sort(); it = iter(pick)
    return "".join(next(it) if c == "?" else c for c in s)
def msv_b(s):
    q = [i for i, c in enumerate(s) if c == "?"]; best = None
    for combo in product(AZ, repeat=len(q)):
        t = list(s)
        for i, c in zip(q, combo): t[i] = c
        seen = Counter(); v = 0
        for c in t: v += seen[c]; seen[c] += 1
        key = (v, "".join(t))
        if best is None or key < best: best = key
    return best[1]
def qmSmall():
    t = list(word(ri(0, 5), "abz") + "?" * ri(1, 2)); R.shuffle(t); return ["".join(t)]
check(minimizeStringValue, msv_b, qmSmall, 150)
def qmCase(n, pq, abc=AZ):
    return ["".join("?" if R.random() < pq else R.choice(abc) for _ in range(n))]
P(3081, "minimizeStringValue", [["s", "string"]], "string",
"""For a string `t`, let `cost(i)` be the number of positions before `i` holding the same letter as `t[i]`, and let the value of `t` be the sum of `cost(i)` over all positions. String `s` contains lowercase letters and `'?'`. Replace every `'?'` with a lowercase letter so that the value of the result is as small as possible; among all such results, return the lexicographically smallest.

Constraints: 1 ≤ s.length ≤ 15000, `s` contains only lowercase letters and `'?'`.""", minimizeStringValue,
 [["???"], ["a?a?"], ["abcdefghijklmnopqrstuvwxyz??"], ["?"], ["zzz"], ["?" * 60]]
 + [qmCase(ri(1, 80), .5, "abc") for _ in range(3)] + [qmCase(15000, .5, "ab")])

# ======================= 3092 =======================
def mostFrequentIDs(nums, freq):
    cnt = Counter(); h = []; out = []
    for x, f in zip(nums, freq):
        cnt[x] += f; heapq.heappush(h, (-cnt[x], x))
        while h and -h[0][0] != cnt[h[0][1]]: heapq.heappop(h)
        out.append(-h[0][0] if h else 0)
    return out
def mf_b(nums, freq):
    cnt = Counter(); out = []
    for x, f in zip(nums, freq):
        cnt[x] += f; out.append(max(cnt.values()))
    return out
def mfCase(n, ids, fhi):
    cnt = Counter(); a, b = [], []
    for _ in range(n):
        x = ri(1, ids)
        if cnt[x] and R.random() < .4: f = -ri(1, cnt[x])
        else: f = ri(1, fhi)
        cnt[x] += f; a.append(x); b.append(f)
    return [a, b]
check(mostFrequentIDs, mf_b, lambda: mfCase(ri(1, 10), 4, 5))
P(3092, "mostFrequentIDs", [["nums", "number[]"], ["freq", "number[]"]], "number[]",
"""A collection of IDs changes over `n` steps. At step `i`, if `freq[i] > 0` add `freq[i]` copies of ID `nums[i]`; if `freq[i] < 0` remove `-freq[i]` copies of it. No count ever drops below zero. After each step, record how many copies the most frequent ID has (0 if the collection is empty). Return the recorded values.

Constraints: 1 ≤ n = nums.length = freq.length ≤ 800, 1 ≤ nums[i] ≤ 10⁵, -10⁵ ≤ freq[i] ≤ 10⁵, freq[i] ≠ 0.""", mostFrequentIDs,
 [[[2, 3, 2, 1], [3, 2, -3, 1]], [[5, 5, 3], [2, -2, 1]], [[1], [7]], [[4, 4], [3, -3]]]
 + [mfCase(ri(1, 60), ri(1, 6), 10) for _ in range(4)] + [mfCase(800, 10**5, 10**5), mfCase(800, 30, 10**5)])

# ======================= 3264 / 3266 =======================
def getFinalState(nums, k, multiplier):
    h = [(v, i) for i, v in enumerate(nums)]; heapq.heapify(h); a = nums[:]
    for _ in range(k):
        v, i = heapq.heappop(h); a[i] = v * multiplier; heapq.heappush(h, (a[i], i))
    return a
def gfs_b(nums, k, multiplier):
    a = nums[:]
    for _ in range(k):
        i = a.index(min(a)); a[i] *= multiplier
    return a
check(getFinalState, gfs_b, lambda: [arr(ri(1, 6), 1, 10), ri(1, 10), ri(1, 5)])
P(3264, "getFinalState", [["nums", "number[]"], ["k", "number"], ["multiplier", "number"]], "number[]",
"""Do the following `k` times: find the minimum value in `nums` (its first occurrence if it appears several times) and multiply it by `multiplier`. Return the final array.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100, 1 ≤ k ≤ 10, 1 ≤ multiplier ≤ 5.""", getFinalState,
 [[[2, 1, 3, 5, 6], 5, 2], [[1, 2], 3, 4], [[3, 3, 3], 4, 1], [[7], 10, 5]]
 + [[arr(ri(1, 100), 1, 100), ri(1, 10), ri(1, 5)] for _ in range(5)])

def getFinalState2(nums, k, multiplier):
    n = len(nums)
    if multiplier == 1: return nums[:]
    h = [(v, i) for i, v in enumerate(nums)]; heapq.heapify(h); mx = max(nums)
    while k and h[0][0] * multiplier <= mx:
        v, i = heapq.heappop(h); heapq.heappush(h, (v * multiplier, i)); k -= 1
    order = sorted(h); q, r = divmod(k, n); a = [0] * n
    for j, (v, i) in enumerate(order):
        a[i] = v % MOD * pow(multiplier, q + (1 if j < r else 0), MOD) % MOD
    return a
def gfs2_b(nums, k, multiplier):
    return [x % MOD for x in gfs_b(nums, k, multiplier)]
check(getFinalState2, gfs2_b, lambda: [arr(ri(1, 6), 1, 30), ri(1, 40), ri(1, 4)], 300)
P(3266, "getFinalState", [["nums", "number[]"], ["k", "number"], ["multiplier", "number"]], "number[]",
"""Do the following `k` times: find the minimum value in `nums` (its first occurrence if it appears several times) and multiply it by `multiplier`. Then replace every value by itself modulo 10⁹ + 7 and return the array. The reduction happens only at the end, so the choices of minimum use the exact (unreduced) values.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹, 1 ≤ multiplier ≤ 10⁶.""", getFinalState2,
 [[[2, 1, 3, 5, 6], 5, 2], [[100000, 2000], 2, 1000000], [[5, 5, 5], 1000000000, 1], [[1], 1000000000, 2], [[3, 1], 7, 3]]
 + [[arr(ri(1, 50), 1, 100), ri(1, 300), ri(1, 5)] for _ in range(3)]
 + [[arr(1000, 1, 10**9), 10**9, 2], [arr(500, 1, 10**4), ri(1, 10**9), 10**6]])

# ======================= 3275 =======================
def resultsArray(queries, k):
    h = []; out = []
    for x, y in queries:
        d = abs(x) + abs(y)
        if len(h) < k: heapq.heappush(h, -d)
        elif d < -h[0]: heapq.heapreplace(h, -d)
        out.append(-h[0] if len(h) == k else -1)
    return out
def ra_b(queries, k):
    ds = []; out = []
    for x, y in queries:
        ds.append(abs(x) + abs(y)); s = sorted(ds); out.append(s[k - 1] if len(s) >= k else -1)
    return out
def raCase(m, hi, k):
    pts = set()
    while len(pts) < m: pts.add((ri(-hi, hi), ri(-hi, hi)))
    q = [list(p) for p in pts]; R.shuffle(q); return [q, k]
check(resultsArray, ra_b, lambda: raCase(ri(1, 10), 5, ri(1, 4)))
P(3275, "resultsArray", [["queries", "number[][]"], ["k", "number"]], "number[]",
"""On an infinite plane, obstacles are added one at a time: query `[x, y]` places one at `(x, y)`; all positions are distinct. The distance of an obstacle from the origin is `|x| + |y|`. After each query, record the `k`-th smallest distance among all obstacles placed so far, or −1 if fewer than `k` exist. Return the recorded values.

Constraints: 1 ≤ queries.length ≤ 700, -10⁹ ≤ x, y ≤ 10⁹, 1 ≤ k ≤ 200.""", resultsArray,
 [[[[1, 2], [3, 4], [2, 3], [-3, 0]], 2], [[[5, 5], [4, 4], [3, 3]], 1], [[[0, 1]], 2], [[[1, 0], [0, -1], [-1, 0]], 3]]
 + [raCase(ri(1, 60), 20, ri(1, 10)) for _ in range(4)] + [raCase(700, 10**9, 50), raCase(300, 10**6, 200)])

# ======================= 3391 =======================
def matrix3D(n, ops, args):
    cnt = [0] * n; on = set(); h = [(0, -x) for x in range(n)]; heapq.heapify(h); out = []
    for op, a in zip(ops, args):
        if op == "setCell" or op == "unsetCell":
            c = tuple(a); x = a[0]
            if op == "setCell" and c not in on: on.add(c); cnt[x] += 1
            elif op == "unsetCell" and c in on: on.discard(c); cnt[x] -= 1
            else: out.append(-1); continue
            heapq.heappush(h, (-cnt[x], -x)); out.append(-1)
        else:
            while -h[0][0] != cnt[-h[0][1]]: heapq.heappop(h)
            out.append(-h[0][1])
    return out
def m3_b(n, ops, args):
    on = set(); out = []
    for op, a in zip(ops, args):
        if op == "setCell": on.add(tuple(a)); out.append(-1)
        elif op == "unsetCell": on.discard(tuple(a)); out.append(-1)
        else:
            c = [sum(1 for p in on if p[0] == x) for x in range(n)]
            out.append(max(range(n), key=lambda x: (c[x], x)))
    return out
def m3Case(n, m, pl=.45):
    ops, args = [], []
    for _ in range(m):
        r = R.random()
        if r < pl: ops.append("setCell"); args.append(arr(3, 0, n - 1))
        elif r < .75: ops.append("unsetCell"); args.append(arr(3, 0, n - 1))
        else: ops.append("largestMatrix"); args.append([])
    return [n, ops, args]
check(matrix3D, m3_b, lambda: m3Case(ri(1, 3), ri(1, 15)))
P(3391, "matrix3D", [["n", "number"], ["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Maintain an `n × n × n` binary matrix, initially all zeros. Operations come in `ops` with their arguments in `args`:

- `"setCell"` `[x, y, z]`: set `matrix[x][y][z]` to 1.
- `"unsetCell"` `[x, y, z]`: set `matrix[x][y][z]` to 0.
- `"largestMatrix"` `[]`: return the layer index `x` whose 2D slice `matrix[x]` contains the most 1s; if several tie, return the largest such `x`.

Return one output per operation: the answer for `"largestMatrix"`, and −1 for the other two.

Constraints: 1 ≤ n ≤ 100, 1 ≤ ops.length ≤ 800, 0 ≤ x, y, z < n.""", matrix3D,
 [[3, ["setCell", "largestMatrix", "setCell", "setCell", "largestMatrix", "unsetCell", "largestMatrix"],
   [[0, 0, 0], [], [1, 1, 2], [1, 0, 0], [], [1, 1, 2], []]],
  [2, ["largestMatrix", "setCell", "unsetCell", "largestMatrix"], [[], [0, 1, 1], [0, 1, 1], []]],
  [1, ["setCell", "setCell", "largestMatrix"], [[0, 0, 0], [0, 0, 0], []]]]
 + [m3Case(ri(1, 5), ri(5, 60)) for _ in range(4)] + [m3Case(100, 800), m3Case(3, 600)])

# ======================= 3408 =======================
def taskManager(tasks, ops, args):
    info = {}; h = []; out = []
    def add(u, t, p): info[t] = (u, p); heapq.heappush(h, (-p, -t, u))
    for u, t, p in tasks: add(u, t, p)
    for op, a in zip(ops, args):
        if op == "add": add(*a); out.append(-1)
        elif op == "edit": add(info[a[0]][0], a[0], a[1]); out.append(-1)
        elif op == "rmv": del info[a[0]]; out.append(-1)
        else:
            while h and (-h[0][1] not in info or info[-h[0][1]] != (h[0][2], -h[0][0])): heapq.heappop(h)
            if not h: out.append(-1)
            else:
                _, t, u = heapq.heappop(h); del info[-t]; out.append(u)
    return out
def tm_b(tasks, ops, args):
    info = {t: [u, p] for u, t, p in tasks}; out = []
    for op, a in zip(ops, args):
        if op == "add": info[a[1]] = [a[0], a[2]]; out.append(-1)
        elif op == "edit": info[a[0]][1] = a[1]; out.append(-1)
        elif op == "rmv": del info[a[0]]; out.append(-1)
        elif not info: out.append(-1)
        else:
            t = max(info, key=lambda t: (info[t][1], t)); out.append(info.pop(t)[0])
    return out
def tmCaseOK(*a):
    # build ops incrementally, tracking live tasks via the brute force so ids stay valid
    n0, m, ids, users, phi = a
    free = list(range(ids)); R.shuffle(free); tasks = []
    for _ in range(min(n0, len(free))):
        tasks.append([ri(0, users), free.pop(), ri(0, phi)])
    info = {t: [u, p] for u, t, p in tasks}; ops, args = [], []
    for _ in range(m):
        r = R.random()
        if r < .3 and free:
            t = free.pop(); u, p = ri(0, users), ri(0, phi); info[t] = [u, p]; ops.append("add"); args.append([u, t, p])
        elif r < .5 and info:
            t = R.choice(list(info)); p = ri(0, phi); info[t][1] = p; ops.append("edit"); args.append([t, p])
        elif r < .65 and info:
            t = R.choice(list(info)); del info[t]; ops.append("rmv"); args.append([t])
        else:
            ops.append("execTop"); args.append([])
            if info:
                t = max(info, key=lambda t: (info[t][1], t)); del info[t]
    return [tasks, ops, args]
check(taskManager, tm_b, lambda: tmCaseOK(ri(0, 4), ri(1, 15), 8, 3, 4))
P(3408, "taskManager", [["tasks", "number[][]"], ["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Build a task manager. Each task has a user ID, a unique task ID and a priority. It starts with the tasks in `tasks`, each given as `[userId, taskId, priority]`. Operations then come in `ops` with their arguments in `args`:

- `"add"` `[userId, taskId, priority]`: add a new task (its `taskId` is not currently in the system).
- `"edit"` `[taskId, newPriority]`: change the priority of an existing task.
- `"rmv"` `[taskId]`: remove an existing task.
- `"execTop"` `[]`: execute the task with the highest priority across all users (the larger `taskId` if priorities tie), remove it, and return its `userId`; return −1 if there are no tasks.

Return one output per operation: the answer for `"execTop"`, and −1 for the others.

Constraints: 0 ≤ tasks.length ≤ 200, 1 ≤ ops.length ≤ 500, 0 ≤ userId, taskId ≤ 10⁵, 0 ≤ priority ≤ 10⁹; `edit` and `rmv` always name a task currently in the system.""", taskManager,
 [[[[1, 101, 10], [2, 102, 20], [3, 103, 15]], ["add", "edit", "execTop", "rmv", "add", "execTop"],
   [[4, 104, 5], [102, 8], [], [101], [5, 105, 15], []]],
  [[[7, 1, 5], [8, 2, 5]], ["execTop", "execTop", "execTop"], [[], [], []]],
  [[], ["add", "execTop"], [[3, 9, 0], []]]]
 + [tmCaseOK(ri(0, 10), ri(5, 60), 40, 5, 10) for _ in range(4)]
 + [tmCaseOK(200, 500, 10**5, 10**5, 10**9), tmCaseOK(30, 300, 1000, 10, 3)])

# ======================= 3462 =======================
def maxSum(grid, limits, k):
    pool = []
    for row, l in zip(grid, limits): pool += sorted(row, reverse=True)[:l]
    return sum(sorted(pool, reverse=True)[:k])
def mxs_b(grid, limits, k):
    cells = [(i, v) for i, r in enumerate(grid) for v in r]; best = 0
    for mask in range(1 << len(cells)):
        ch = [cells[j] for j in range(len(cells)) if mask >> j & 1]
        if len(ch) > k: continue
        c = Counter(i for i, _ in ch)
        if all(c[i] <= limits[i] for i in c): best = max(best, sum(v for _, v in ch))
    return best
def mxsCase(n, m, hi):
    g = grid(n, m, 0, hi); lim = [ri(0, m) for _ in range(n)]
    return [g, lim, ri(0, min(n * m, sum(lim)))]
check(maxSum, mxs_b, lambda: mxsCase(ri(1, 3), ri(1, 3), 9), 120)
P(3462, "maxSum", [["grid", "number[][]"], ["limits", "number[]"], ["k", "number"]], "number",
"""Choose at most `k` cells of the `n × m` matrix `grid`, taking at most `limits[i]` cells from row `i`. Return the maximum possible sum of the chosen values.

Constraints: 1 ≤ n, m ≤ 50, 0 ≤ grid[i][j] ≤ 10⁵, 0 ≤ limits[i] ≤ m, 0 ≤ k ≤ min(n · m, sum(limits)).""", maxSum,
 [[[[1, 2], [3, 4]], [1, 2], 2], [[[5, 3, 7], [8, 2, 6]], [2, 2], 3], [[[9]], [0], 0], [[[4, 4], [4, 4]], [2, 2], 4]]
 + [mxsCase(ri(1, 20), ri(1, 20), 100) for _ in range(4)] + [mxsCase(50, 50, 10**5)])

# ======================= 3476 =======================
def maxProfit3476(workers, tasks):
    have = Counter(workers); by = defaultdict(list)
    for s, p in tasks: by[s].append(p)
    total = 0; extra = 0
    for s, ps in by.items():
        ps.sort(reverse=True); c = have[s]
        total += sum(ps[:c])
        if len(ps) > c: extra = max(extra, ps[c])
    return total + extra
def mp3_b(workers, tasks):
    W = workers + [None]; best = 0
    def go(t, used, acc):
        nonlocal best
        if t == len(tasks): best = max(best, acc); return
        go(t + 1, used, acc)
        for w in range(len(W)):
            if not used >> w & 1 and (W[w] is None or W[w] == tasks[t][0]):
                go(t + 1, used | 1 << w, acc + tasks[t][1])
    go(0, 0, 0); return best
def mp3Case(nw, nt, sk, phi):
    return [arr(nw, 1, sk), [[ri(1, sk), ri(1, phi)] for _ in range(nt)]]
check(maxProfit3476, mp3_b, lambda: mp3Case(ri(1, 4), ri(1, 5), 3, 9), 150)
P(3476, "maxProfit", [["workers", "number[]"], ["tasks", "number[][]"]], "number",
"""`workers[i]` is the skill level of worker `i`, and `tasks[j] = [skill, profit]` describes a task that can only be done by a worker whose skill equals `skill`. There is also one additional worker who can do any task regardless of skill. Each worker (including the additional one) does at most one task and each task is done at most once. Return the maximum total profit of the completed tasks.

Constraints: 1 ≤ workers.length ≤ 1000, 1 ≤ tasks.length ≤ 1000, 1 ≤ workers[i], skill ≤ 10⁹, 1 ≤ profit ≤ 10⁹.""", maxProfit3476,
 [[[1, 2, 3, 4, 5], [[1, 100], [2, 400], [3, 100], [3, 400]]], [[10, 10000, 100000000], [[1, 100]]], [[7], [[3, 3], [3, 5], [7, 1]]],
  [[2, 2], [[2, 10], [2, 20]]], [[5], [[5, 8]]]]
 + [mp3Case(ri(1, 50), ri(1, 50), 8, 100) for _ in range(3)]
 + [mp3Case(1000, 800, 1000, 10**9), mp3Case(500, 500, 10**9, 10**9)])

# ======================= 3478 =======================
def findMaxSum(nums1, nums2, k):
    n = len(nums1); order = sorted(range(n), key=lambda i: nums1[i]); ans = [0] * n
    h = []; s = 0; j = 0
    for p, i in enumerate(order):
        while nums1[order[j]] < nums1[i]:
            v = nums2[order[j]]; heapq.heappush(h, v); s += v
            if len(h) > k: s -= heapq.heappop(h)
            j += 1
        ans[i] = s
    return ans
def fms_b(nums1, nums2, k):
    return [sum(sorted((nums2[j] for j in range(len(nums1)) if nums1[j] < nums1[i]), reverse=True)[:k]) for i in range(len(nums1))]
check(findMaxSum, fms_b, lambda: (lambda n: [arr(n, 1, 5), arr(n, 1, 9), ri(1, n)])(ri(1, 8)))
P(3478, "findMaxSum", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number[]",
"""For every index `i`, consider all indices `j` with `nums1[j] < nums1[i]`, and choose at most `k` of them so that the sum of their `nums2[j]` is as large as possible. Return an array whose `i`-th entry is that maximum sum (0 if no index qualifies).

Constraints: 1 ≤ n = nums1.length = nums2.length ≤ 1000, 1 ≤ nums1[i], nums2[i] ≤ 10⁶, 1 ≤ k ≤ n.""", findMaxSum,
 [[[4, 2, 1, 5, 3], [10, 20, 30, 40, 50], 2], [[2, 2, 2, 2], [3, 1, 2, 3], 1], [[1], [5], 1], [[3, 1, 2], [1, 1, 1], 3]]
 + [(lambda n: [arr(n, 1, 20), arr(n, 1, 100), ri(1, n)])(ri(1, 60)) for _ in range(4)]
 + [[arr(1000, 1, 10**6), arr(1000, 1, 10**6), 100]])

# ======================= 3506 =======================
def minEliminationTime(timeReq, splitTime):
    h = timeReq[:]; heapq.heapify(h)
    while len(h) > 1:
        heapq.heappop(h); b = heapq.heappop(h); heapq.heappush(h, b + splitTime)
    return h[0]
def met_b(timeReq, splitTime):
    n = len(timeReq)
    @lru_cache(None)
    def f(S):
        if S & (S - 1) == 0: return timeReq[S.bit_length() - 1]
        best = None; sub = (S - 1) & S
        while sub:
            if sub < S ^ sub:
                v = splitTime + max(f(sub), f(S ^ sub))
                if best is None or v < best: best = v
            sub = (sub - 1) & S
        return best
    return f((1 << n) - 1)
check(minEliminationTime, met_b, lambda: [arr(ri(2, 7), 1, 20), ri(1, 10)])
P(3506, "minEliminationTime", [["timeReq", "number[]"], ["splitTime", "number"]], "number",
"""There are `n` bacterial strains; killing strain `i` takes a white blood cell `timeReq[i]` units of time, after which that cell is used up. You start with one white blood cell. A cell can either kill one strain or split into two cells, which takes `splitTime`; cells act in parallel. Return the minimum time needed to kill every strain.

Constraints: 2 ≤ timeReq.length ≤ 3000, 1 ≤ timeReq[i] ≤ 10⁹, 1 ≤ splitTime ≤ 10⁹.""", minEliminationTime,
 [[[10, 4, 5], 2], [[10, 4], 5], [[1, 1, 1, 1], 1], [[1000000000, 1000000000], 1000000000], [[3, 9], 1]]
 + [[arr(ri(2, 60), 1, 100), ri(1, 20)] for _ in range(3)] + [[arr(3000, 1, 10**9), ri(1, 10**9)]])

# ======================= 3507 / 3510 =======================
def minimumPairRemoval(nums):
    a = nums[:]; ops = 0
    while any(a[i] > a[i + 1] for i in range(len(a) - 1)):
        i = min(range(len(a) - 1), key=lambda i: (a[i] + a[i + 1], i))
        a[i:i + 2] = [a[i] + a[i + 1]]; ops += 1
    return ops
def mpr_b(nums):
    a = nums[:]; ops = 0
    while a != sorted(a):
        best = None
        for i in range(len(a) - 1):
            if best is None or a[i] + a[i + 1] < a[best] + a[best + 1]: best = i
        a = a[:best] + [a[best] + a[best + 1]] + a[best + 2:]; ops += 1
    return ops
check(minimumPairRemoval, mpr_b, lambda: [arr(ri(1, 8), -5, 5)])
P(3507, "minimumPairRemoval", [["nums", "number[]"]], "number",
"""One operation picks the adjacent pair with the smallest sum (the leftmost such pair if several tie) and replaces the two elements with their sum. Return the number of operations performed until the array is non-decreasing.

Constraints: 1 ≤ nums.length ≤ 50, -1000 ≤ nums[i] ≤ 1000.""", minimumPairRemoval,
 [[[5, 2, 3, 1]], [[1, 2, 2]], [[3, -1, 2]], [[7]], [[5, 4, 3, 2, 1]]]
 + [[arr(ri(1, 50), -1000, 1000)] for _ in range(4)])

def minimumPairRemoval2(nums):
    n = len(nums); a = nums[:]; nx = list(range(1, n + 1)); pv = list(range(-1, n - 1)); alive = [True] * n
    bad = sum(1 for i in range(n - 1) if a[i] > a[i + 1])
    h = [(a[i] + a[i + 1], i, i + 1) for i in range(n - 1)]; heapq.heapify(h); ops = 0
    def b(i, j): return 1 if 0 <= i and j < n and a[i] > a[j] else 0
    while bad:
        s, L, Rr = heapq.heappop(h)
        if not alive[L] or nx[L] != Rr or Rr >= n or a[L] + a[Rr] != s: continue
        P_, N = pv[L], nx[Rr]
        bad -= b(P_, L) + b(L, Rr) + b(Rr, N)
        a[L] += a[Rr]; alive[Rr] = False; nx[L] = N
        if N < n: pv[N] = L
        bad += b(P_, L) + b(L, N); ops += 1
        if P_ >= 0: heapq.heappush(h, (a[P_] + a[L], P_, L))
        if N < n: heapq.heappush(h, (a[L] + a[N], L, N))
    return ops
check(minimumPairRemoval2, mpr_b, lambda: [arr(ri(1, 10), -6, 6)], 400)
P(3510, "minimumPairRemoval", [["nums", "number[]"]], "number",
"""One operation picks the adjacent pair with the smallest sum (the leftmost such pair if several tie) and replaces the two elements with their sum. Return the number of operations performed until the array is non-decreasing. The array can be long, so each operation must be fast.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁹ ≤ nums[i] ≤ 10⁹.""", minimumPairRemoval2,
 [[[5, 2, 3, 1]], [[1, 2, 2]], [[3, -1, 2]], [[7]], [list(range(300, 0, -1))]]
 + [[arr(ri(1, 80), -50, 50)] for _ in range(3)] + [[arr(1800, -10**9, 10**9)], [arr(3000, 1, 10)]])

# ======================= 3572 =======================
def maxSumDistinctTriplet(x, y):
    best = {}
    for a, b in zip(x, y): best[a] = max(best.get(a, 0), b)
    if len(best) < 3: return -1
    return sum(sorted(best.values(), reverse=True)[:3])
def mdt_b(x, y):
    n = len(x); r = -1
    for i, j, k in combinations(range(n), 3):
        if len({x[i], x[j], x[k]}) == 3: r = max(r, y[i] + y[j] + y[k])
    return r
check(maxSumDistinctTriplet, mdt_b, lambda: (lambda n: [arr(n, 1, 4), arr(n, 1, 9)])(ri(3, 8)))
P(3572, "maxSumDistinctTriplet", [["x", "number[]"], ["y", "number[]"]], "number",
"""Choose three distinct indices `i`, `j`, `k` such that `x[i]`, `x[j]` and `x[k]` are pairwise different. Return the largest possible value of `y[i] + y[j] + y[k]`, or −1 if no such triple exists.

Constraints: 3 ≤ n = x.length = y.length ≤ 2000, 1 ≤ x[i], y[i] ≤ 10⁶.""", maxSumDistinctTriplet,
 [[[1, 2, 1, 3, 2], [5, 3, 4, 6, 2]], [[1, 2, 1, 2], [4, 5, 6, 7]], [[7, 8, 9], [1, 1, 1]], [[5, 5, 5], [9, 9, 9]]]
 + [(lambda n: [arr(n, 1, 5), arr(n, 1, 100)])(ri(3, 60)) for _ in range(4)] + [[arr(2000, 1, 10**6), arr(2000, 1, 10**6)]])

# ======================= 3691 =======================
def maxTotalValue(nums, k):
    n = len(nums); LOG = max(1, n.bit_length()); mx = [nums[:]]; mn = [nums[:]]
    for j in range(1, LOG):
        p, q, w = mx[-1], mn[-1], 1 << (j - 1)
        mx.append([max(p[i], p[i + w]) for i in range(n - (1 << j) + 1)])
        mn.append([min(q[i], q[i + w]) for i in range(n - (1 << j) + 1)])
    def val(l, r):
        j = (r - l + 1).bit_length() - 1
        return max(mx[j][l], mx[j][r - (1 << j) + 1]) - min(mn[j][l], mn[j][r - (1 << j) + 1])
    h = [(-val(l, n - 1), l, n - 1) for l in range(n)]; heapq.heapify(h); tot = 0
    for _ in range(k):
        v, l, r = heapq.heappop(h); tot -= v
        if r > l: heapq.heappush(h, (-val(l, r - 1), l, r - 1))
    return tot
def mtv_b(nums, k):
    n = len(nums)
    v = sorted((max(nums[l:r + 1]) - min(nums[l:r + 1]) for l in range(n) for r in range(l, n)), reverse=True)
    return sum(v[:k])
check(maxTotalValue, mtv_b, lambda: (lambda n: [arr(n, 0, 9), ri(1, n * (n + 1) // 2)])(ri(1, 7)))
P(3691, "maxTotalValue", [["nums", "number[]"], ["k", "number"]], "number",
"""The value of a subarray `nums[l..r]` is its maximum minus its minimum. Choose exactly `k` distinct subarrays (two subarrays are distinct when their `(l, r)` pairs differ; they may overlap). Return the maximum possible total value.

Constraints: 1 ≤ nums.length ≤ 2500, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ min(10⁴, n(n+1)/2).""", maxTotalValue,
 [[[1, 3, 2], 2], [[4, 2, 5, 1], 3], [[7], 1], [[5, 5, 5], 6], [[1, 2], 3]]
 + [(lambda n: [arr(n, 0, 100), ri(1, min(10**4, n * (n + 1) // 2))])(ri(1, 60)) for _ in range(3)]
 + [[arr(2500, 0, 10**9), 10**4]])

# ======================= 3767 =======================
def maxPoints(technique1, technique2, k):
    base = sum(technique2); d = sorted((a - b for a, b in zip(technique1, technique2)), reverse=True)
    return base + sum(d[:k]) + sum(x for x in d[k:] if x > 0)
def mpts_b(technique1, technique2, k):
    n = len(technique1); best = None
    for mask in range(1 << n):
        if bin(mask).count("1") >= k:
            v = sum(technique1[i] if mask >> i & 1 else technique2[i] for i in range(n))
            best = v if best is None else max(best, v)
    return best
check(maxPoints, mpts_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, 10), ri(0, n)])(ri(1, 8)))
P(3767, "maxPoints", [["technique1", "number[]"], ["technique2", "number[]"], ["k", "number"]], "number",
"""Each of `n` tasks must be completed with exactly one of two techniques: task `i` earns `technique1[i]` points with the first and `technique2[i]` with the second. At least `k` tasks must use the first technique. Return the maximum total points.

Constraints: 1 ≤ n = technique1.length = technique2.length ≤ 2000, 1 ≤ technique1[i], technique2[i] ≤ 10⁵, 0 ≤ k ≤ n.""", maxPoints,
 [[[5, 2, 10], [10, 3, 8], 2], [[10, 20, 30], [5, 15, 25], 2], [[1, 2, 3], [4, 5, 6], 0], [[1], [9], 1], [[3, 3], [3, 3], 1]]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 100), ri(0, n)])(ri(1, 60)) for _ in range(3)]
 + [[arr(2000, 1, 10**5), arr(2000, 1, 10**5), 700]])

# ======================= 3780 =======================
def maximumSum(nums):
    g = [sorted((x for x in nums if x % 3 == r), reverse=True)[:3] for r in range(3)]; best = 0
    for a in range(3):
        for b in range(a, 3):
            c = (-(a + b)) % 3
            if c < b: continue
            need = Counter([a, b, c])
            if all(len(g[r]) >= m for r, m in need.items()):
                best = max(best, sum(sum(g[r][:m]) for r, m in need.items()))
    return best
def msum3_b(nums):
    return max([sum(c) for c in combinations(nums, 3) if sum(c) % 3 == 0], default=0)
check(maximumSum, msum3_b, lambda: [arr(ri(3, 8), 1, 20)])
P(3780, "maximumSum", [["nums", "number[]"]], "number",
"""Choose three elements of `nums` at distinct indices whose sum is divisible by 3. Return the largest such sum, or 0 if no such choice exists.

Constraints: 3 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵.""", maximumSum,
 [[[4, 2, 3, 1]], [[2, 1, 5]], [[1, 4, 7, 10]], [[3, 3, 3]], [[1, 1, 2, 2]]]
 + [[arr(ri(3, 60), 1, 100)] for _ in range(3)] + [[arr(4000, 1, 10**5)]])

# ======================= 3781 =======================
def maximumScore(nums, s):
    h = []; tot = 0
    for v, c in zip(nums, s):
        heapq.heappush(h, -v)
        if c == "1": tot -= heapq.heappop(h)
    return tot
def mscore_b(nums, s):
    seen = {s}; q = deque([s]); best = None
    while q:
        t = q.popleft(); v0 = sum(v for v, c in zip(nums, t) if c == "1"); best = v0 if best is None else max(best, v0)
        for i in range(len(t) - 1):
            if t[i] == "0" and t[i + 1] == "1":
                u = t[:i] + "10" + t[i + 2:]
                if u not in seen: seen.add(u); q.append(u)
    return best
check(maximumScore, mscore_b, lambda: (lambda n: [arr(n, 1, 9), word(n, "01")])(ri(1, 8)))
P(3781, "maximumScore", [["nums", "number[]"], ["s", "string"]], "number",
"""`s` is a binary string with the same length as `nums`. Any number of times, you may swap `s[i]` and `s[i + 1]` when `s[i] = '0'` and `s[i + 1] = '1'` (so a `'1'` moves one step left). The score is the sum of `nums[i]` over all positions where `s[i] = '1'`. Return the maximum score you can reach.

Constraints: 1 ≤ n = nums.length = s.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁹, `s` consists of `'0'` and `'1'`.""", maximumScore,
 [[[2, 1, 5, 2, 3], "01010"], [[4, 7, 2, 9], "0000"], [[1, 2, 3], "111"], [[5], "1"], [[3, 8, 1], "001"]]
 + [(lambda n: [arr(n, 1, 100), word(n, "01")])(ri(1, 60)) for _ in range(3)]
 + [[arr(2500, 1, 10**9), word(2500, "01")]])

# ======================= 3815 =======================
def auctionSystem(ops, args):
    bid = {}; heaps = defaultdict(list); out = []
    for op, a in zip(ops, args):
        if op in ("addBid", "updateBid"):
            u, i, amt = a; bid[(u, i)] = amt; heapq.heappush(heaps[i], (-amt, -u)); out.append(-1)
        elif op == "removeBid":
            del bid[(a[0], a[1])]; out.append(-1)
        else:
            h = heaps[a[0]]
            while h and bid.get((-h[0][1], a[0])) != -h[0][0]: heapq.heappop(h)
            out.append(-h[0][1] if h else -1)
    return out
def auc_b(ops, args):
    bid = {}; out = []
    for op, a in zip(ops, args):
        if op in ("addBid", "updateBid"): bid[(a[0], a[1])] = a[2]; out.append(-1)
        elif op == "removeBid": del bid[(a[0], a[1])]; out.append(-1)
        else:
            c = [(v, u) for (u, i), v in bid.items() if i == a[0]]
            out.append(max(c)[1] if c else -1)
    return out
def aucCase(m, users, items, ahi):
    bid = {}; ops, args = [], []
    for _ in range(m):
        r = R.random()
        if r < .35: u, i = ri(1, users), ri(1, items); bid[(u, i)] = 1; ops.append("addBid"); args.append([u, i, ri(1, ahi)])
        elif r < .5 and bid: u, i = R.choice(list(bid)); ops.append("updateBid"); args.append([u, i, ri(1, ahi)])
        elif r < .65 and bid: u, i = R.choice(list(bid)); del bid[(u, i)]; ops.append("removeBid"); args.append([u, i])
        else: ops.append("getHighestBidder"); args.append([ri(1, items)])
    return [ops, args]
check(auctionSystem, auc_b, lambda: aucCase(ri(1, 15), 3, 2, 5))
P(3815, "auctionSystem", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Run an auction system in which each user holds at most one bid per item. Operations come in `ops` with their arguments in `args`:

- `"addBid"` `[userId, itemId, bidAmount]`: user places a bid on the item; if the user already has a bid on it, that bid is replaced.
- `"updateBid"` `[userId, itemId, newAmount]`: change the user's existing bid on the item.
- `"removeBid"` `[userId, itemId]`: delete the user's existing bid on the item.
- `"getHighestBidder"` `[itemId]`: return the `userId` with the highest bid on the item (the larger `userId` if amounts tie), or −1 if the item has no bids.

Return one output per operation: the answer for `"getHighestBidder"`, and −1 for the others. `updateBid` and `removeBid` always refer to an existing bid.

Constraints: 1 ≤ ops.length ≤ 500, 1 ≤ userId, itemId ≤ 5 · 10⁴, 1 ≤ bidAmount ≤ 10⁹.""", auctionSystem,
 [[["addBid", "addBid", "getHighestBidder", "updateBid", "getHighestBidder", "removeBid", "getHighestBidder", "getHighestBidder"],
   [[1, 7, 5], [2, 7, 6], [7], [1, 7, 8], [7], [1, 7], [7], [3]]],
  [["addBid", "addBid", "getHighestBidder"], [[4, 1, 10], [9, 1, 10], [1]]],
  [["addBid", "addBid", "getHighestBidder"], [[2, 3, 50], [2, 3, 20], [3]]]]
 + [aucCase(ri(5, 60), 6, 3, 20) for _ in range(4)] + [aucCase(500, 5 * 10**4, 50, 10**9), aucCase(300, 20, 3, 5)])

dump(__file__)

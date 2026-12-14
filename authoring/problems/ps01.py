from pk import *

# ======================= Level 1: running sums =======================

def runningSum(nums):
    return list(accumulate(nums))
P(1480, "runningSum", [["nums", "number[]"]], "number[]",
"""Return an array whose `i`-th value is `nums[0] + nums[1] + ... + nums[i]`.

Constraints: 1 ≤ nums.length ≤ 1000, -10⁶ ≤ nums[i] ≤ 10⁶.""", runningSum,
 [[[1, 2, 3, 4]], [[3, 1, 2, 10, 1]], [[5]], [[-1, 1, -1, 1]], [[0, 0, 0]]] + [[arr(ri(1, 1000), -10**6, 10**6)] for _ in range(4)])

def largestAltitude(gain):
    return max(0, max(accumulate(gain)))
P(1732, "largestAltitude", [["gain", "number[]"]], "number",
"""A cyclist starts a ride at altitude 0. `gain[i]` is the change in altitude between point `i` and point `i + 1`. Return the highest altitude reached at any point, including the start.

Constraints: 1 ≤ gain.length ≤ 100, -100 ≤ gain[i] ≤ 100.""", largestAltitude,
 [[[-5, 1, 5, 0, -7]], [[-4, -3, -2, -1, 4, 3, 2]], [[3]], [[-1]], [[0, 0]]] + [[arr(ri(1, 100), -100, 100)] for _ in range(4)])

def minStartValue(nums):
    return max(1, 1 - min(accumulate(nums)))
def minStartValue_b(nums):
    s = 1
    while True:
        t, ok = s, True
        for x in nums:
            t += x
            if t < 1: ok = False; break
        if ok: return s
        s += 1
check(minStartValue, minStartValue_b, lambda: [arr(ri(1, 8), -10, 10)])
P(1413, "minStartValue", [["nums", "number[]"]], "number",
"""You pick a positive integer `start`, then add the elements of `nums` to it one by one, from left to right. Return the smallest positive `start` for which the running total never drops below 1 at any step.

Constraints: 1 ≤ nums.length ≤ 100, -100 ≤ nums[i] ≤ 100.""", minStartValue,
 [[[-3, 2, -3, 4, 2]], [[1, 2]], [[1, -2, -3]], [[-100] * 100], [[5]]] + [[arr(ri(1, 100), -100, 100)] for _ in range(4)])

def pivotIndex(nums):
    tot, left = sum(nums), 0
    for i, x in enumerate(nums):
        if left == tot - left - x: return i
        left += x
    return -1
def pivot_b(nums):
    for i in range(len(nums)):
        if sum(nums[:i]) == sum(nums[i + 1:]): return i
    return -1
check(pivotIndex, pivot_b, lambda: [arr(ri(1, 8), -3, 3)])
TXT_PIV = """Return the leftmost index `i` where the sum of the elements strictly to the left of `i` equals the sum of the elements strictly to the right of `i`. An empty side sums to 0. Return -1 if there is no such index."""
P(724, "pivotIndex", [["nums", "number[]"]], "number", TXT_PIV + """

Constraints: 1 ≤ nums.length ≤ 5000, -1000 ≤ nums[i] ≤ 1000.""", pivotIndex,
 [[[1, 7, 3, 6, 5, 6]], [[1, 2, 3]], [[2, 1, -1]], [[0]], [[0, 0, 0]], [[-1, -1, 0, 1, 1, 0]]]
 + [[arr(ri(1, 30), -2, 2)] for _ in range(4)] + [[arr(5000, -1000, 1000)]])
P(1991, "findMiddleIndex", [["nums", "number[]"]], "number", TXT_PIV + """

Constraints: 1 ≤ nums.length ≤ 100, -1000 ≤ nums[i] ≤ 1000.""", pivotIndex,
 [[[2, 3, -1, 8, 4]], [[1, -1, 4]], [[2, 5]], [[1]], [[0, 0]]] + [[arr(ri(1, 100), -3, 3)] for _ in range(4)])

def pivotInteger(n):
    tot = n * (n + 1) // 2
    for x in range(1, n + 1):
        if x * (x + 1) // 2 == tot - x * (x - 1) // 2: return x
    return -1
P(2485, "pivotInteger", [["n", "number"]], "number",
"""Return the integer `x` with `1 ≤ x ≤ n` such that `1 + 2 + ... + x` equals `x + (x + 1) + ... + n`, or -1 if there is none. At most one such `x` exists.

Constraints: 1 ≤ n ≤ 1000.""", pivotInteger, [[8], [1], [4], [49], [288], [2], [1000], [100]])

def leftRightDifference(nums):
    tot, left, out = sum(nums), 0, []
    for x in nums:
        out.append(abs(left - (tot - left - x))); left += x
    return out
P(2574, "leftRightDifference", [["nums", "number[]"]], "number[]",
"""For each index `i`, let `left` be the sum of the elements before `i` and `right` the sum of the elements after `i` (0 when there are none). Return the array of `|left - right|` for every index.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁵.""", leftRightDifference,
 [[[10, 4, 8, 3]], [[1]], [[5, 5]], [[1, 2, 3, 4, 5]]] + [[arr(ri(1, 1000), 1, 10**5)] for _ in range(4)])

def subarraySum3427(nums):
    pre = [0] + list(accumulate(nums))
    return sum(pre[i + 1] - pre[max(0, i - x)] for i, x in enumerate(nums))
def subarraySum3427_b(nums):
    return sum(sum(nums[max(0, i - x):i + 1]) for i, x in enumerate(nums))
check(subarraySum3427, subarraySum3427_b, lambda: [arr(ri(1, 10), 1, 6)])
P(3427, "subarraySum", [["nums", "number[]"]], "number",
"""For each index `i`, take the subarray that ends at `i` and starts at `max(0, i - nums[i])`. Return the sum of all these subarray sums.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 1000.""", subarraySum3427,
 [[[2, 3, 1]], [[3, 1, 1, 2]], [[1]], [[1000, 1000]]] + [[arr(ri(1, 100), 1, 50)] for _ in range(3)] + [[arr(5000, 1, 1000)]])

def countPartitions(nums):
    tot, left, c = sum(nums), 0, 0
    for x in nums[:-1]:
        left += x
        if (left - (tot - left)) % 2 == 0: c += 1
    return c
P(3432, "countPartitions", [["nums", "number[]"]], "number",
"""A split point `i` (with `0 ≤ i < n - 1`) cuts `nums` into a non-empty left part `nums[0..i]` and a non-empty right part `nums[i+1..n-1]`. Count the split points where the left sum minus the right sum is even.

Constraints: 2 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100.""", countPartitions,
 [[[10, 10, 3, 7, 6]], [[1, 2, 2]], [[2, 4, 6, 8]], [[1, 1]], [[1, 2]]] + [[arr(ri(2, 100), 1, 100)] for _ in range(4)])

def findPrefixScore(nums):
    out, m, s = [], 0, 0
    for x in nums:
        m = max(m, x); s += x + m; out.append(s)
    return out
P(2640, "findPrefixScore", [["nums", "number[]"]], "number[]",
"""For an array `a`, build `conv` where `conv[i] = a[i] + max(a[0..i])`; the score of `a` is the sum of `conv`. Return an array whose `i`-th value is the score of the prefix `nums[0..i]`.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹.""", findPrefixScore,
 [[[2, 3, 7, 5, 10]], [[1, 1, 2, 4, 8, 16]], [[5]], [[9, 1, 1]]] + [[arr(ri(1, 50), 1, 10**9)] for _ in range(3)] + [[arr(1000, 1, 10**9)]])

def sumOddLengthSubarrays(a):
    n = len(a)
    return sum(x * (((i + 1) * (n - i) + 1) // 2) for i, x in enumerate(a))
def sumOdd_b(a):
    return sum(sum(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1, 2))
check(sumOddLengthSubarrays, sumOdd_b, lambda: [arr(ri(1, 10), 1, 9)])
P(1588, "sumOddLengthSubarrays", [["arr", "number[]"]], "number",
"""Return the sum of all elements of every contiguous subarray of `arr` whose length is odd.

Constraints: 1 ≤ arr.length ≤ 1000, 1 ≤ arr[i] ≤ 1000.""", sumOddLengthSubarrays,
 [[[1, 4, 2, 5, 3]], [[1, 2]], [[10, 11, 12]], [[7]]] + [[arr(ri(1, 100), 1, 1000)] for _ in range(3)] + [[arr(1000, 1, 1000)]])

def numberOfArrays(differences, lower, upper):
    lo = hi = s = 0
    for d in differences:
        s += d; lo = min(lo, s); hi = max(hi, s)
    return max(0, (upper - lower) - (hi - lo) + 1)
def numberOfArrays_b(differences, lower, upper):
    c = 0
    for st in range(lower, upper + 1):
        v, ok = st, True
        for d in differences:
            v += d
            if not lower <= v <= upper: ok = False; break
        c += ok
    return c
check(numberOfArrays, numberOfArrays_b, lambda: (lambda l: [arr(ri(1, 6), -5, 5), l, l + ri(0, 15)])(ri(-5, 5)))
P(2145, "numberOfArrays", [["differences", "number[]"], ["lower", "number"], ["upper", "number"]], "number",
"""A hidden array `h` of length `n + 1` satisfies `h[i + 1] - h[i] = differences[i]` for every `i`, and every value of `h` lies in `[lower, upper]`. Return how many different hidden arrays are possible.

Constraints: 1 ≤ differences.length ≤ 10⁴, -10⁵ ≤ differences[i] ≤ 10⁵, -10⁵ ≤ lower ≤ upper ≤ 10⁵.""", numberOfArrays,
 [[[1, -3, 4], 1, 6], [[3, -4, 5, 1, -2], -4, 5], [[4, -7, 2], 3, 6], [[0], 0, 0], [[100000], -100000, 100000]]
 + [[arr(ri(1, 50), -20, 20), -100, ri(-100, 200)] for _ in range(3)] + [[arr(10**4, -10, 10), -10**5, 10**5]])

def returnToBoundaryCount(nums):
    return sum(1 for s in accumulate(nums) if s == 0)
P(3028, "returnToBoundaryCount", [["nums", "number[]"]], "number",
"""An ant starts on a boundary and reads `nums` from left to right. For a negative value it moves left by `-nums[i]` units; for a positive value it moves right by `nums[i]` units. Count how many times the ant is exactly on the boundary after finishing a move (passing over it mid-move does not count).

Constraints: 1 ≤ nums.length ≤ 100, -10 ≤ nums[i] ≤ 10, nums[i] ≠ 0.""", returnToBoundaryCount,
 [[[2, 3, -5]], [[3, 2, -3, -4]], [[1, -1, 1, -1]], [[5]]] + [[[R.choice([-1, 1]) * ri(1, 3) for _ in range(ri(1, 100))]] for _ in range(4)])

def valueAfterKSeconds(n, k):
    a = [1] * n
    for _ in range(k):
        for i in range(1, n): a[i] = (a[i] + a[i - 1]) % MOD
    return a[-1]
P(3179, "valueAfterKSeconds", [["n", "number"], ["k", "number"]], "number",
"""Start with an array of `n` ones. Every second, every element is replaced at the same time by the sum of itself and all elements before it. Return the last element after `k` seconds, modulo 10⁹ + 7.

Constraints: 1 ≤ n, k ≤ 300.""", valueAfterKSeconds,
 [[4, 5], [5, 3], [1, 7], [7, 1], [300, 300], [2, 300], [300, 1], [123, 77]])

def countValidSelections(nums):
    tot, left, c = sum(nums), 0, 0
    for x in nums:
        if x == 0:
            r = tot - left
            if left == r: c += 2
            elif abs(left - r) == 1: c += 1
        left += x
    return c
def countValid_b(nums):
    c = 0
    for s in range(len(nums)):
        if nums[s]: continue
        for d in (-1, 1):
            a, cur, dd = nums[:], s, d
            while 0 <= cur < len(a):
                if a[cur] == 0: cur += dd
                else: a[cur] -= 1; dd = -dd; cur += dd
            c += not any(a)
    return c
check(countValidSelections, countValid_b, lambda: [arr(ri(1, 7), 0, 3)], 400)
P(3354, "countValidSelections", [["nums", "number[]"]], "number",
"""Pick a starting index `cur` with `nums[cur] == 0` and a direction, left or right. Then repeat while `cur` is inside the array:

- If `nums[cur] == 0`, step one index in the current direction.
- Otherwise decrease `nums[cur]` by 1, reverse the direction, and step one index in the new direction.

A choice is valid if every element is 0 once `cur` leaves the array. Return the number of valid (start, direction) choices.

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 100, at least one element is 0.""", countValidSelections,
 [[[1, 0, 2, 0, 3]], [[2, 3, 4, 0, 4, 1, 0]], [[0]], [[0, 0, 0]], [[1, 0, 1]], [[3, 0, 2]]]
 + [[(lambda a: a[:ri(0, len(a) - 1)] + [0] + a)(arr(ri(1, 99), 0, 5))] for _ in range(4)])

# ======================= Level 2: prefix and suffix arrays =======================

def productExceptSelf(nums):
    n = len(nums); out = [1] * n; p = 1
    for i in range(n): out[i] = p; p *= nums[i]
    p = 1
    for i in range(n - 1, -1, -1): out[i] *= p; p *= nums[i]
    return out
P(238, "productExceptSelf", [["nums", "number[]"]], "number[]",
"""Return an array whose `i`-th value is the product of every element of `nums` except `nums[i]`. Do it in O(n) time without division.

Constraints: 2 ≤ nums.length ≤ 4000, -30 ≤ nums[i] ≤ 30, every product of a prefix or suffix fits in a 32-bit integer.""", productExceptSelf,
 [[[1, 2, 3, 4]], [[-1, 1, 0, -3, 3]], [[0, 0]], [[2, 3]], [[5, 0, 2]]]
 + [[[R.choice([-1, 1, 1, 2, -2, 1]) for _ in range(ri(2, 30))]] for _ in range(3)]
 + [[[R.choice([-1, 1]) for _ in range(4000 - 4)] + [2, 3, -2, 5]]])

def maxScore1422(s):
    z, o, best = 0, s.count("1"), -1
    for ch in s[:-1]:
        if ch == "0": z += 1
        else: o -= 1
        best = max(best, z + o)
    return best
def maxScore1422_b(s):
    return max(s[:i].count("0") + s[i:].count("1") for i in range(1, len(s)))
check(maxScore1422, maxScore1422_b, lambda: [word(ri(2, 10), "01")])
P(1422, "maxScore", [["s", "string"]], "number",
"""Split the binary string `s` into a non-empty left part and a non-empty right part. The score is the number of `'0'`s in the left part plus the number of `'1'`s in the right part. Return the highest score.

Constraints: 2 ≤ s.length ≤ 500, s contains only '0' and '1'.""", maxScore1422,
 [["011101"], ["00111"], ["1111"], ["00"], ["10"]] + [[word(ri(2, 500), "01")] for _ in range(4)])

def minimumAverageDifference(nums):
    n, tot, left = len(nums), sum(nums), 0; best, bi = None, 0
    for i, x in enumerate(nums):
        left += x
        a = left // (i + 1); b = (tot - left) // (n - i - 1) if i < n - 1 else 0
        d = abs(a - b)
        if best is None or d < best: best, bi = d, i
    return bi
def minAvgDiff_b(nums):
    n = len(nums)
    ds = [abs(sum(nums[:i + 1]) // (i + 1) - (sum(nums[i + 1:]) // (n - i - 1) if i < n - 1 else 0)) for i in range(n)]
    return ds.index(min(ds))
check(minimumAverageDifference, minAvgDiff_b, lambda: [arr(ri(1, 8), 0, 9)])
P(2256, "minimumAverageDifference", [["nums", "number[]"]], "number",
"""For index `i`, the average difference is `|floor(avg of nums[0..i]) - floor(avg of nums[i+1..n-1])|`, where the average of an empty part is 0. Return the index with the smallest average difference; on ties, the smallest index.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁵.""", minimumAverageDifference,
 [[[2, 5, 3, 9, 5, 3]], [[0]], [[4, 2, 0]], [[1, 1, 1, 1]], [[100000, 0]]] + [[arr(ri(1, 300), 0, 10**5)] for _ in range(3)] + [[arr(3000, 0, 10**5)]])

def waysToSplitArray(nums):
    tot, left, c = sum(nums), 0, 0
    for x in nums[:-1]:
        left += x; c += left >= tot - left
    return c
P(2270, "waysToSplitArray", [["nums", "number[]"]], "number",
"""Count the indices `i` with `0 ≤ i < n - 1` where the sum of `nums[0..i]` is at least the sum of `nums[i+1..n-1]`.

Constraints: 2 ≤ nums.length ≤ 3000, -10⁵ ≤ nums[i] ≤ 10⁵.""", waysToSplitArray,
 [[[10, 4, -8, 7]], [[2, 3, 1, 0]], [[0, 0]], [[-1, 5]], [[5, -1]]] + [[arr(ri(2, 300), -10**5, 10**5)] for _ in range(3)] + [[arr(3000, -10**5, 10**5)]])

def bestClosingTime(customers):
    pen = customers.count("Y"); best, bj = pen, 0
    for j, ch in enumerate(customers, 1):
        pen += 1 if ch == "N" else -1
        if pen < best: best, bj = pen, j
    return bj
def bestClosing_b(c):
    p = [c[:j].count("N") + c[j:].count("Y") for j in range(len(c) + 1)]
    return p.index(min(p))
check(bestClosingTime, bestClosing_b, lambda: [word(ri(1, 10), "YN")])
P(2483, "bestClosingTime", [["customers", "string"]], "number",
"""`customers[i]` is `'Y'` if customers come during hour `i` and `'N'` if none do. If the shop closes at hour `j` (`0 ≤ j ≤ n`), it is open during hours `0..j-1`. The penalty is the number of open hours with no customers plus the number of closed hours with customers. Return the earliest hour with the smallest penalty.

Constraints: 1 ≤ customers.length ≤ 2 × 10⁴, customers contains only 'Y' and 'N'.""", bestClosingTime,
 [["YYNY"], ["NNNNN"], ["YYYY"], ["N"], ["Y"]] + [[word(ri(1, 300), "YN")] for _ in range(3)] + [[word(20000, "YN")]])

def waysToMakeFair(nums):
    n = len(nums); e = o = 0
    re_ = sum(nums[0::2]); ro = sum(nums[1::2]); c = 0
    for i, x in enumerate(nums):
        if i % 2 == 0: re_ -= x
        else: ro -= x
        # after removal, elements to the right switch parity
        if e + ro == o + re_: c += 1
        if i % 2 == 0: e += x
        else: o += x
    return c
def fair_b(nums):
    c = 0
    for i in range(len(nums)):
        a = nums[:i] + nums[i + 1:]
        c += sum(a[0::2]) == sum(a[1::2])
    return c
check(waysToMakeFair, fair_b, lambda: [arr(ri(1, 9), 1, 4)])
P(1664, "waysToMakeFair", [["nums", "number[]"]], "number",
"""Remove exactly one element of `nums`; the elements after it shift left by one. The resulting array is fair if the sum of its even-indexed elements equals the sum of its odd-indexed elements. Count the indices whose removal leaves a fair array.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁴.""", waysToMakeFair,
 [[[2, 1, 6, 4]], [[1, 1, 1]], [[1, 2, 3]], [[7]], [[1, 1]]] + [[arr(ri(1, 200), 1, 3)] for _ in range(3)] + [[arr(10**4, 1, 2)]])

def gridGame(grid):
    top, bot, best = sum(grid[0]), 0, None
    for i in range(len(grid[0])):
        top -= grid[0][i]
        v = max(top, bot); best = v if best is None else min(best, v)
        bot += grid[1][i]
    return best
def gridGame_b(grid):
    n = len(grid[0])
    return min(max(sum(grid[0][i + 1:]), sum(grid[1][:i])) for i in range(n))
check(gridGame, gridGame_b, lambda: [grid(2, ri(1, 8), 0, 9)])
P(2017, "gridGame", [["grid", "number[][]"]], "number",
"""A 2 × n grid holds points. Two robots each walk from the top-left cell to the bottom-right cell, moving only right or down. The first robot goes first and collects every point on its path, setting those cells to 0. Then the second robot walks and collects what remains on its path. The first robot wants the second robot's total to be as small as possible; the second wants it as large as possible. Return the second robot's total when both play optimally.

Constraints: grid.length = 2, 1 ≤ n ≤ 1500, 1 ≤ grid[r][c] ≤ 10⁵.""", gridGame,
 [[[[2, 5, 4], [1, 5, 1]]], [[[3, 3, 1], [8, 5, 2]]], [[[1, 3, 1, 15], [1, 3, 3, 1]]], [[[7], [9]]]]
 + [[grid(2, ri(1, 300), 1, 10**5)] for _ in range(3)] + [[grid(2, 1500, 1, 10**5)]])

def maximumTripletValue(nums):
    best = pm = dm = 0
    for x in nums:
        best = max(best, dm * x); dm = max(dm, pm - x); pm = max(pm, x)
    return best
def triplet_b(nums):
    n = len(nums)
    return max([0] + [(nums[i] - nums[j]) * nums[k] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n)])
check(maximumTripletValue, triplet_b, lambda: [arr(ri(3, 8), 1, 20)])
TRIP = """Return the largest value of `(nums[i] - nums[j]) * nums[k]` over all index triples `i < j < k`. If every triple gives a negative value, return 0."""
P(2873, "maximumTripletValue", [["nums", "number[]"]], "number", TRIP + """

Constraints: 3 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 10⁶.""", maximumTripletValue,
 [[[12, 6, 1, 2, 7]], [[1, 10, 3, 4, 19]], [[1, 2, 3]], [[5, 5, 5]]] + [[arr(ri(3, 100), 1, 10**6)] for _ in range(4)])
P(2874, "maximumTripletValue", [["nums", "number[]"]], "number", TRIP + """ Aim for O(n).

Constraints: 3 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁶.""", maximumTripletValue,
 [[[12, 6, 1, 2, 7]], [[1, 10, 3, 4, 19]], [[1, 2, 3]], [[1000000, 1, 1000000]]] + [[arr(ri(3, 300), 1, 10**6)] for _ in range(3)] + [[arr(5000, 1, 1000)]])

def minimumSum2909(nums):
    n = len(nums); suf = [10**18] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = min(suf[i + 1], nums[i])
    pm, best = 10**18, 10**18
    for j in range(n):
        if pm < nums[j] and suf[j + 1] < nums[j]: best = min(best, pm + nums[j] + suf[j + 1])
        pm = min(pm, nums[j])
    return -1 if best == 10**18 else best
def mountain_b(nums):
    n = len(nums); b = [nums[i] + nums[j] + nums[k] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n) if nums[i] < nums[j] > nums[k]]
    return min(b) if b else -1
check(minimumSum2909, mountain_b, lambda: [arr(ri(3, 8), 1, 9)])
P(2909, "minimumSum", [["nums", "number[]"]], "number",
"""A mountain triplet is a triple of indices `i < j < k` with `nums[i] < nums[j]` and `nums[k] < nums[j]`. Return the smallest `nums[i] + nums[j] + nums[k]` over all mountain triplets, or -1 if there are none.

Constraints: 3 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 1000.""", minimumSum2909,
 [[[8, 6, 1, 5, 3]], [[5, 4, 8, 7, 10, 2]], [[6, 5, 4, 3, 4, 5]], [[1, 2, 1]], [[3, 3, 3]]]
 + [[arr(ri(3, 300), 1, 50)] for _ in range(3)] + [[arr(5000, 1, 1000)]])

def minimumLevels(possible):
    tot = sum(1 if x else -1 for x in possible); a = 0
    for i in range(len(possible) - 1):
        a += 1 if possible[i] else -1
        if a > tot - a: return i + 1
    return -1
P(3096, "minimumLevels", [["possible", "number[]"]], "number",
"""A game has `n` levels in order. Level `i` can be cleared if `possible[i] == 1` and never if it is 0. Clearing a level earns 1 point; failing one loses 1 point. Alice plays levels `0..k-1` and Bob plays the rest, and each must play at least one level. Return the smallest `k` for which Alice ends with strictly more points than Bob, or -1 if no `k` works.

Constraints: 2 ≤ possible.length ≤ 1.5 × 10⁴, possible[i] is 0 or 1.""", minimumLevels,
 [[[1, 0, 1, 0]], [[1, 1, 1, 1, 1]], [[0, 0]], [[1, 0]], [[0, 1, 1]]] + [[arr(ri(2, 300), 0, 1)] for _ in range(3)] + [[arr(15000, 0, 1)]])

def maximumSumScore(nums):
    tot, left, best = sum(nums), 0, None
    for x in nums:
        v = max(left + x, tot - left); left += x
        best = v if best is None else max(best, v)
    return best
P(2219, "maximumSumScore", [["nums", "number[]"]], "number",
"""The sum score at index `i` is the larger of two sums: the first `i + 1` elements, and the last `n - i` elements. Return the largest sum score over all indices.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁵ ≤ nums[i] ≤ 10⁵.""", maximumSumScore,
 [[[4, 3, -2, 5]], [[-3, -5]], [[7]], [[-1, -1, -1]]] + [[arr(ri(1, 300), -10**5, 10**5)] for _ in range(3)] + [[arr(3000, -10**5, 10**5)]])

def shiftingLetters(s, shifts):
    out, t = [], 0
    for i in range(len(s) - 1, -1, -1):
        t += shifts[i]; out.append(chr((ord(s[i]) - 97 + t) % 26 + 97))
    return "".join(reversed(out))
P(848, "shiftingLetters", [["s", "string"], ["shifts", "number[]"]], "string",
"""Shifting a letter moves it forward in the alphabet, wrapping from `'z'` to `'a'`. For every `i`, shift each of the first `i + 1` letters of `s` forward by `shifts[i]`. Return the final string.

Constraints: 1 ≤ s.length ≤ 2000, shifts.length = s.length, 0 ≤ shifts[i] ≤ 10⁹, s is lowercase letters.""", shiftingLetters,
 [["abc", [3, 5, 9]], ["aaa", [1, 2, 3]], ["z", [1]], ["az", [0, 0]]]
 + [(lambda n: [word(n, "abcdefghijklmnopqrstuvwxyz"), arr(n, 0, 10**9)])(ri(1, 200)) for _ in range(3)]
 + [[word(2000, "abcdefghijklmnopqrstuvwxyz"), arr(2000, 0, 10**9)]])

def minCharacters(a, b):
    ca = [0] * 26; cb = [0] * 26
    for ch in a: ca[ord(ch) - 97] += 1
    for ch in b: cb[ord(ch) - 97] += 1
    m, n = len(a), len(b)
    best = min(m + n - ca[i] - cb[i] for i in range(26))
    pa = list(accumulate(ca)); pb = list(accumulate(cb))
    for i in range(25):   # boundary: letters <= i on one side, > i on the other
        best = min(best, (m - pa[i]) + pb[i], (n - pb[i]) + pa[i])
    return best
def minChar_b(a, b):
    best = 10**9
    for c in range(26):
        best = min(best, sum(ord(x) - 97 != c for x in a) + sum(ord(x) - 97 != c for x in b))
    for i in range(25):
        best = min(best, sum(ord(x) - 97 > i for x in a) + sum(ord(x) - 97 <= i for x in b),
                   sum(ord(x) - 97 > i for x in b) + sum(ord(x) - 97 <= i for x in a))
    return best
check(minCharacters, minChar_b, lambda: [word(ri(1, 6), "abcdz"), word(ri(1, 6), "abcyz")])
P(1737, "minCharacters", [["a", "string"], ["b", "string"]], "number",
"""In one operation you change any character of `a` or `b` to any lowercase letter. Return the fewest operations so that at least one of these holds:

- every letter of `a` is strictly smaller than every letter of `b`;
- every letter of `b` is strictly smaller than every letter of `a`;
- `a` and `b` together use only one distinct letter.

Constraints: 1 ≤ a.length, b.length ≤ 10⁴, both are lowercase letters.""", minCharacters,
 [["aba", "caa"], ["dabadd", "cda"], ["a", "a"], ["z", "a"], ["az", "az"]]
 + [[word(ri(1, 300), "abcdefghijklmnopqrstuvwxyz"), word(ri(1, 300), "abcdefghijklmnopqrstuvwxyz")] for _ in range(3)]
 + [[word(10**4, "abcdefghijklmnopqrstuvwxyz"), word(10**4, "abcdefghijklmnopqrstuvwxyz")]])

def minOperations1769(boxes):
    n = len(boxes); out = [0] * n; c = m = 0
    for i in range(n):
        out[i] += m; c += boxes[i] == "1"; m += c
    c = m = 0
    for i in range(n - 1, -1, -1):
        out[i] += m; c += boxes[i] == "1"; m += c
    return out
def mo_b(boxes):
    return [sum(abs(i - j) for j, ch in enumerate(boxes) if ch == "1") for i in range(len(boxes))]
check(minOperations1769, mo_b, lambda: [word(ri(1, 10), "01")])
P(1769, "minOperations", [["boxes", "string"]], "number[]",
"""`boxes[i]` is `'1'` if box `i` holds a ball and `'0'` if it is empty. Moving one ball to an adjacent box costs one operation. For each box `i`, return the number of operations needed to move every ball into box `i` (each answer is computed from the original arrangement).

Constraints: 1 ≤ boxes.length ≤ 2000, boxes contains only '0' and '1'.""", minOperations1769,
 [["110"], ["001011"], ["0"], ["1"], ["11111"]] + [[word(ri(1, 300), "01")] for _ in range(3)] + [[word(2000, "01")]])

def countPalindromicSubsequence(s):
    c = 0
    for ch in set(s):
        i, j = s.find(ch), s.rfind(ch)
        if j - i > 1: c += len(set(s[i + 1:j]))
    return c
def cps_b(s):
    n = len(s)
    return len({s[i] + s[j] + s[k] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n) if s[i] == s[k]})
check(countPalindromicSubsequence, cps_b, lambda: [word(ri(3, 9), "abcd")])
P(1930, "countPalindromicSubsequence", [["s", "string"]], "number",
"""Return the number of distinct palindromes of length 3 that appear in `s` as a subsequence (not necessarily contiguous). Count each distinct string once, however many times it appears.

Constraints: 3 ≤ s.length ≤ 3 × 10⁴, s is lowercase letters.""", countPalindromicSubsequence,
 [["aabca"], ["adc"], ["bbcbaba"], ["aaa"], ["abcabc"]] + [[word(ri(3, 300), "abcdefghij")] for _ in range(3)] + [[word(30000, "abcdefghijklmnopqrstuvwxyz")]])

def maximumSubsequenceCount(text, pattern):
    a, b = pattern; ca = cb = res = 0
    for ch in text:
        if ch == b: res += ca; cb += 1
        if ch == a: ca += 1
    return res + max(ca, cb)
def msc_b(text, pattern):
    def cnt(t):
        a, b = pattern; ca = r = 0
        for ch in t:
            if ch == b: r += ca
            if ch == a: ca += 1
        return r
    return max(cnt(text[:i] + c + text[i:]) for i in range(len(text) + 1) for c in pattern)
check(maximumSubsequenceCount, msc_b, lambda: [word(ri(1, 8), "abc"), R.choice(["ab", "aa", "ca", "bb"])])
P(2207, "maximumSubsequenceCount", [["text", "string"], ["pattern", "string"]], "number",
"""`pattern` has two letters. Insert exactly one character, either `pattern[0]` or `pattern[1]`, anywhere in `text` (including at either end). Return the largest possible number of times `pattern` then appears in `text` as a subsequence, that is, the number of index pairs `i < j` with `text[i] = pattern[0]` and `text[j] = pattern[1]`.

Constraints: 1 ≤ text.length ≤ 3 × 10⁴, pattern.length = 2, both are lowercase letters.""", maximumSubsequenceCount,
 [["abdcdbc", "ac"], ["aabb", "ab"], ["x", "aa"], ["aaa", "aa"], ["ba", "ab"]]
 + [[word(ri(1, 300), "abc"), R.choice(["ab", "aa", "cb"])] for _ in range(3)] + [[word(30000, "ab"), "ab"]])

def garbageCollection(garbage, travel):
    pre = [0] + list(accumulate(travel)); tot = sum(len(g) for g in garbage)
    for t in "MPG":
        last = max((i for i, g in enumerate(garbage) if t in g), default=0)
        tot += pre[last]
    return tot
P(2391, "garbageCollection", [["garbage", "string[]"], ["travel", "number[]"]], "number",
"""Houses stand in a row. `garbage[i]` lists the units of garbage at house `i`: each character is `'M'` (metal), `'P'` (paper) or `'G'` (glass), one unit each. Driving from house `i` to house `i + 1` takes `travel[i]` minutes. There are three trucks, one per type; each starts at house 0, drives forward only as far as it needs, and spends 1 minute per unit of its type it picks up. Only one truck is in use at a time. Return the total minutes needed to collect all garbage.

Constraints: 2 ≤ garbage.length ≤ 2000, 1 ≤ garbage[i].length ≤ 10, travel.length = garbage.length - 1, 1 ≤ travel[i] ≤ 100.""", garbageCollection,
 [[["G", "P", "GP", "GG"], [2, 4, 3]], [["MMM", "PGM", "GP"], [3, 10]], [["G", "M"], [5]], [["P", "P"], [1]]]
 + [(lambda n: [[word(ri(1, 10), "MPG") for _ in range(n)], arr(n - 1, 1, 100)])(ri(2, 200)) for _ in range(3)]
 + [[[word(ri(1, 10), "MPG") for _ in range(2000)], arr(2000 - 1, 1, 100)]])

def maximumOr(nums, k):
    n = len(nums); suf = [0] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = suf[i + 1] | nums[i]
    pre = best = 0
    for i, x in enumerate(nums):
        best = max(best, pre | (x << k) | suf[i + 1]); pre |= x
    return best
def maximumOr_b(nums, k):
    best = 0
    def go(a, left):
        nonlocal best
        best = max(best, reduce(lambda p, q: p | q, a))
        if left:
            for i in range(len(a)):
                b = a[:]; b[i] *= 2; go(b, left - 1)
    go(nums, k); return best
check(maximumOr, maximumOr_b, lambda: [arr(ri(1, 4), 1, 20), ri(1, 3)])
P(2680, "maximumOr", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you pick an element and multiply it by 2. Apply at most `k` operations. Return the largest possible bitwise OR of all elements.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 15.""", maximumOr,
 [[[12, 9], 1], [[8, 1, 2], 2], [[1], 15], [[6, 6, 6], 3]] + [[arr(ri(1, 300), 1, 10**9), ri(1, 15)] for _ in range(3)] + [[arr(2500, 1, 10**9), 15]])

def constructProductMatrix(g):
    M = 12345; flat = [x for row in g for x in row]; n = len(flat); out = [1] * n; p = 1
    for i in range(n): out[i] = p; p = p * flat[i] % M
    p = 1
    for i in range(n - 1, -1, -1): out[i] = out[i] * p % M; p = p * flat[i] % M
    m = len(g[0])
    return [out[r * m:(r + 1) * m] for r in range(len(g))]
P(2906, "constructProductMatrix", [["grid", "number[][]"]], "number[][]",
"""Return a matrix of the same size where each cell holds the product of every other cell of `grid` (all cells except itself), modulo 12345. Note that 12345 is not prime, so division is not available.

Constraints: 2 ≤ rows × cols ≤ 1600, 1 ≤ grid[i][j] ≤ 10⁹.""", constructProductMatrix,
 [[[[1, 2], [3, 4]]], [[[12345], [2], [1]]], [[[5, 7]]], [[[1], [1]]]]
 + [[grid(ri(1, 8), ri(2, 8), 1, 10**9)] for _ in range(3)] + [[grid(40, 40, 1, 10**9)]])

def splitArray3698(nums):
    n = len(nums); inc = [False] * n; dec = [False] * n
    inc[0] = True
    for i in range(1, n): inc[i] = inc[i - 1] and nums[i] > nums[i - 1]
    dec[n - 1] = True
    for i in range(n - 2, -1, -1): dec[i] = dec[i + 1] and nums[i] > nums[i + 1]
    tot, left, best = sum(nums), 0, None
    for i in range(n - 1):
        left += nums[i]
        if inc[i] and dec[i + 1]:
            d = abs(left - (tot - left)); best = d if best is None else min(best, d)
    return -1 if best is None else best
def split3698_b(nums):
    best = None
    for i in range(1, len(nums)):
        L, Rr = nums[:i], nums[i:]
        if all(L[j] < L[j + 1] for j in range(len(L) - 1)) and all(Rr[j] > Rr[j + 1] for j in range(len(Rr) - 1)):
            d = abs(sum(L) - sum(Rr)); best = d if best is None else min(best, d)
    return -1 if best is None else best
check(splitArray3698, split3698_b, lambda: [arr(ri(2, 7), 1, 6)], 400)
def mountain(n):
    a = sorted(R.sample(range(1, 10**5), n)); p = ri(1, n - 1)
    return a[:p] + sorted(R.sample(range(1, 10**5), n - p), reverse=True)
P(3698, "splitArray", [["nums", "number[]"]], "number",
"""Split `nums` into a non-empty left part and a non-empty right part such that the left part is strictly increasing and the right part is strictly decreasing. Return the smallest possible absolute difference between the sums of the two parts, or -1 if no such split exists.

Constraints: 2 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵.""", splitArray3698,
 [[[1, 3, 2]], [[1, 2, 4, 3]], [[3, 1, 2]], [[5, 5]], [[1, 2]], [[2, 1]]] + [[mountain(ri(2, 200))] for _ in range(3)]
 + [[arr(ri(2, 8), 1, 5)] for _ in range(2)] + [[mountain(3000)]])

def scoreBalance(s):
    v = [ord(c) - 96 for c in s]; tot, left = sum(v), 0
    for x in v[:-1]:
        left += x
        if left * 2 == tot: return True
    return False
P(3707, "scoreBalance", [["s", "string"]], "boolean",
"""The score of a string is the sum of its letters' positions in the alphabet (`'a'` = 1, ..., `'z'` = 26). Return `true` if `s` can be split into a non-empty left part and a non-empty right part with equal scores, and `false` otherwise.

Constraints: 2 ≤ s.length ≤ 100, s is lowercase letters.""", scoreBalance,
 [["adcb"], ["bace"], ["aa"], ["ab"], ["zaaaaaaaaaaaaaaaaaaaaaaaaaa"]] + [[word(ri(2, 100), "abc")] for _ in range(4)])

dump(__file__)

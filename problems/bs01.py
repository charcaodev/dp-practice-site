from pk import *

def sarr(n, lo, hi):
    return sorted(arr(n, lo, hi))
def uarr(n, lo, hi):
    return sorted(R.sample(range(lo, hi + 1), n))
def rot(a):
    k = ri(0, len(a) - 1) if a else 0
    return a[k:] + a[:k]

# ======================= Binary search on an index =======================

def searchInsert(nums, target):
    lo, hi = 0, len(nums)
    while lo < hi:
        m = (lo + hi) // 2
        if nums[m] < target: lo = m + 1
        else: hi = m
    return lo
def si_b(nums, target):
    return sum(1 for x in nums if x < target)
check(searchInsert, si_b, lambda: [uarr(ri(1, 8), -10, 10), ri(-12, 12)])
P(35, "searchInsert", [["nums", "number[]"], ["target", "number"]], "number",
"""`nums` is sorted in strictly increasing order. If `target` is in `nums`, return its index; otherwise return the index where it would have to be inserted to keep the array sorted. Use O(log n) time.

Constraints: 1 ≤ nums.length ≤ 5000, -10⁴ ≤ nums[i], target ≤ 10⁴, values of nums are distinct.""", searchInsert,
 [[[2, 4, 7, 9], 7], [[2, 4, 7, 9], 5], [[2, 4, 7, 9], 11], [[3], 1], [[3], 3], [[-5, 0, 5], -5]]
 + [[uarr(n, -10**4, 10**4), ri(-10**4, 10**4)] for n in (ri(1, 50), ri(1, 50), ri(1, 500))]
 + [[uarr(5000, -10**4, 10**4), ri(-10**4, 10**4)]])

def searchRange(nums, target):
    a = bisect.bisect_left(nums, target)
    if a == len(nums) or nums[a] != target: return [-1, -1]
    return [a, bisect.bisect_right(nums, target) - 1]
def sr_b(nums, target):
    idx = [i for i, x in enumerate(nums) if x == target]
    return [idx[0], idx[-1]] if idx else [-1, -1]
check(searchRange, sr_b, lambda: [sarr(ri(0, 10), 0, 5), ri(-1, 6)])
P(34, "searchRange", [["nums", "number[]"], ["target", "number"]], "number[]",
"""`nums` is sorted in non-decreasing order. Return `[first, last]`: the first and last indices where `target` appears. If it does not appear, return `[-1, -1]`. Use O(log n) time.

Constraints: 0 ≤ nums.length ≤ 2500, -10⁶ ≤ nums[i], target ≤ 10⁶.""", searchRange,
 [[[1, 3, 3, 3, 6, 8], 3], [[1, 3, 3, 3, 6, 8], 5], [[], 0], [[4], 4], [[2, 2, 2, 2], 2], [[1, 2], 0]]
 + [(lambda a: [a, R.choice(a)])(sarr(ri(1, 60), 0, 20)) for _ in range(3)]
 + [(lambda a: [a, R.choice(a)])(sarr(2500, -10**6, 10**6)), (lambda a: [a, a[1200]])(sarr(2500, 0, 100))])

def search33(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        m = (lo + hi) // 2
        if nums[m] == target: return m
        if nums[lo] <= nums[m]:
            if nums[lo] <= target < nums[m]: hi = m - 1
            else: lo = m + 1
        else:
            if nums[m] < target <= nums[hi]: lo = m + 1
            else: hi = m - 1
    return -1
def s33_b(nums, target): return nums.index(target) if target in nums else -1
check(search33, s33_b, lambda: [rot(uarr(ri(1, 8), 0, 12)), ri(-1, 13)])
P(33, "search", [["nums", "number[]"], ["target", "number"]], "number",
"""A strictly increasing array of distinct integers was rotated at some unknown point: it became `nums[k], ..., nums[n-1], nums[0], ..., nums[k-1]` for some `0 ≤ k < n` (possibly `k = 0`). Given the rotated array, return the index of `target`, or -1 if it is absent. Use O(log n) time.

Constraints: 1 ≤ nums.length ≤ 5000, -10⁴ ≤ nums[i], target ≤ 10⁴, values are distinct.""", search33,
 [[[5, 6, 8, 0, 1, 3], 1], [[5, 6, 8, 0, 1, 3], 4], [[2], 2], [[1, 3], 3], [[3, 1], 1], [[1, 2, 3, 4, 5], 5]]
 + [(lambda a: [a, R.choice(a) if R.random() < .6 else ri(-10**4, 10**4)])(rot(uarr(ri(1, 100), -10**4, 10**4))) for _ in range(4)]
 + [(lambda a: [a, R.choice(a)])(rot(uarr(5000, -10**4, 10**4)))])

def search81(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        m = (lo + hi) // 2
        if nums[m] == target: return True
        if nums[lo] == nums[m] == nums[hi]: lo += 1; hi -= 1
        elif nums[lo] <= nums[m]:
            if nums[lo] <= target < nums[m]: hi = m - 1
            else: lo = m + 1
        else:
            if nums[m] < target <= nums[hi]: lo = m + 1
            else: hi = m - 1
    return False
check(search81, lambda a, t: t in a, lambda: [rot(sarr(ri(1, 9), 0, 4)), ri(-1, 5)], n=1000)
P(81, "search", [["nums", "number[]"], ["target", "number"]], "boolean",
"""A non-decreasing array (duplicates allowed) was rotated at some unknown point: it became `nums[k], ..., nums[n-1], nums[0], ..., nums[k-1]` for some `0 ≤ k < n`. Given the rotated array, return whether `target` occurs in it. Aim to use as few steps as possible (O(log n) when there are few duplicates).

Constraints: 1 ≤ nums.length ≤ 5000, -10⁴ ≤ nums[i], target ≤ 10⁴.""", search81,
 [[[3, 4, 4, 6, 0, 1, 1, 2], 0], [[3, 4, 4, 6, 0, 1, 1, 2], 5], [[1, 0, 1, 1, 1], 0], [[1], 1], [[1, 1, 1, 1], 2], [[2, 2, 3, 1, 2], 3]]
 + [(lambda a: [a, R.choice(a) if R.random() < .5 else ri(0, 10)])(rot(sarr(ri(1, 80), 0, 10))) for _ in range(4)]
 + [(lambda a: [a, R.choice(a)])(rot(sarr(5000, -10**4, 10**4))), [rot([7] * 4999 + [3]), 3]])

def findMin153(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if nums[m] > nums[hi]: lo = m + 1
        else: hi = m
    return nums[lo]
check(findMin153, min, lambda: [rot(uarr(ri(1, 9), -20, 20))])
P(153, "findMin", [["nums", "number[]"]], "number",
"""A strictly increasing array of distinct integers was rotated at some unknown point (possibly not at all): it became `nums[k], ..., nums[n-1], nums[0], ..., nums[k-1]`. Return the smallest element. Use O(log n) time.

Constraints: 1 ≤ nums.length ≤ 5000, -5000 ≤ nums[i] ≤ 5000, values are distinct.""", findMin153,
 [[[4, 6, 9, 1, 2]], [[1, 2, 3]], [[8]], [[2, 1]], [[3, 4, 5, 6, 0]]]
 + [[rot(uarr(ri(1, 100), -5000, 5000))] for _ in range(4)] + [[rot(uarr(5000, -5000, 5000))]])

def findMin154(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if nums[m] > nums[hi]: lo = m + 1
        elif nums[m] < nums[hi]: hi = m
        else: hi -= 1
    return nums[lo]
check(findMin154, min, lambda: [rot(sarr(ri(1, 9), 0, 4))], n=1000)
P(154, "findMin", [["nums", "number[]"]], "number",
"""A non-decreasing array (duplicates allowed) was rotated at some unknown point (possibly not at all): it became `nums[k], ..., nums[n-1], nums[0], ..., nums[k-1]`. Return the smallest element, using as few steps as you can.

Constraints: 1 ≤ nums.length ≤ 5000, -5000 ≤ nums[i] ≤ 5000.""", findMin154,
 [[[3, 3, 5, 1, 3]], [[2, 2, 2, 0, 1]], [[4, 4, 4]], [[1]], [[3, 1, 3, 3, 3]], [[1, 1, 2, 0, 0]]]
 + [[rot(sarr(ri(1, 100), 0, 8))] for _ in range(3)] + [[rot(sarr(5000, -5000, 5000))], [rot([5] * 4999 + [2])]])

def mySqrt(x):
    lo, hi = 0, x
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m * m <= x: lo = m
        else: hi = m - 1
    return lo
check(mySqrt, math.isqrt, lambda: [ri(0, 2000)])
P(69, "mySqrt", [["x", "number"]], "number",
"""Return the integer square root of the non-negative integer `x`: the largest integer `r` with `r * r ≤ x`. Do not use a built-in power or square-root function.

Constraints: 0 ≤ x ≤ 2³¹ - 1.""", mySqrt,
 [[10], [16], [0], [1], [2], [2**31 - 1], [99], [100], [2147395599], [2147395600]] + [[ri(0, 2**31 - 1)] for _ in range(4)])

def isPerfectSquare(num): return mySqrt(num) ** 2 == num
check(isPerfectSquare, lambda n: any(i * i == n for i in range(n + 1)), lambda: [ri(1, 500)])
P(367, "isPerfectSquare", [["num", "number"]], "boolean",
"""Return whether the positive integer `num` is the square of an integer. Do not use a built-in square-root function.

Constraints: 1 ≤ num ≤ 2³¹ - 1.""", isPerfectSquare,
 [[49], [50], [1], [2], [2147395600], [2**31 - 1], [808201], [808202]] + [[ri(1, 46340) ** 2] for _ in range(2)] + [[ri(1, 2**31 - 1)] for _ in range(2)])

def arrangeCoins(n):
    lo, hi = 0, 10**5
    while lo < hi:
        m = (lo + hi + 1) // 2
        if m * (m + 1) // 2 <= n: lo = m
        else: hi = m - 1
    return lo
def ac_b(n):
    k = 0
    while (k + 1) * (k + 2) // 2 <= n: k += 1
    return k
check(arrangeCoins, ac_b, lambda: [ri(1, 3000)])
P(441, "arrangeCoins", [["n", "number"]], "number",
"""You have `n` coins and build a staircase: row 1 gets 1 coin, row 2 gets 2 coins, row `i` gets `i` coins, and so on. Rows are built in order; the last row may be left incomplete. Return how many rows are complete.

Constraints: 1 ≤ n ≤ 2³¹ - 1.""", arrangeCoins,
 [[6], [9], [1], [2], [3], [2**31 - 1], [5050], [5049]] + [[ri(1, 2**31 - 1)] for _ in range(3)])

def searchMatrix74(matrix, target):
    m, n = len(matrix), len(matrix[0]); lo, hi = 0, m * n - 1
    while lo <= hi:
        mid = (lo + hi) // 2; v = matrix[mid // n][mid % n]
        if v == target: return True
        if v < target: lo = mid + 1
        else: hi = mid - 1
    return False
def m74(r, c, lo=-10**4, hi=10**4):
    a = uarr(r * c, lo, hi); return [a[i * c:(i + 1) * c] for i in range(r)]
check(searchMatrix74, lambda mt, t: any(t in row for row in mt), lambda: [m74(ri(1, 4), ri(1, 4), 0, 30), ri(-1, 31)])
P(74, "searchMatrix", [["matrix", "number[][]"], ["target", "number"]], "boolean",
"""In `matrix`, each row is sorted in increasing order and the first value of each row is greater than the last value of the row above (so reading the rows one after another gives a strictly increasing sequence). Return whether `target` is in the matrix, in O(log(m·n)) time.

Constraints: 1 ≤ m, n ≤ 60, -10⁴ ≤ matrix[i][j], target ≤ 10⁴.""", searchMatrix74,
 [[[[1, 4, 6], [9, 12, 15], [20, 31, 40]], 12], [[[1, 4, 6], [9, 12, 15], [20, 31, 40]], 13], [[[5]], 5], [[[5]], 2], [[[1, 3]], 3], [[[1], [3]], 2]]
 + [(lambda mt: [mt, R.choice(R.choice(mt)) if R.random() < .5 else ri(-10**4, 10**4)])(m74(ri(1, 10), ri(1, 10))) for _ in range(3)]
 + [(lambda mt: [mt, mt[37][41]])(m74(60, 60)), [m74(40, 40), 10**4]])

def searchMatrix240(matrix, target):
    r, c = 0, len(matrix[0]) - 1
    while r < len(matrix) and c >= 0:
        v = matrix[r][c]
        if v == target: return True
        if v > target: c -= 1
        else: r += 1
    return False
def m240(r, c, step=5):
    g = [[0] * c for _ in range(r)]
    for i in range(r):
        for j in range(c):
            g[i][j] = max(g[i - 1][j] if i else -10**4 // 2, g[i][j - 1] if j else -10**4 // 2) + ri(0, step)
    return g
check(searchMatrix240, lambda mt, t: any(t in row for row in mt), lambda: [m240(ri(1, 4), ri(1, 4), 3), ri(-5000, -4980)])
P(240, "searchMatrix", [["matrix", "number[][]"], ["target", "number"]], "boolean",
"""In `matrix`, every row is sorted in non-decreasing order from left to right, and every column is sorted in non-decreasing order from top to bottom. Return whether `target` is in the matrix. Aim for O(m + n) time.

Constraints: 1 ≤ m, n ≤ 60, -10⁴ ≤ matrix[i][j], target ≤ 10⁴.""", searchMatrix240,
 [[[[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 5], [[[1, 4, 7, 11], [2, 5, 8, 12], [3, 6, 9, 16], [10, 13, 14, 17]], 15], [[[-3]], -3],
  [[[1, 1], [1, 1]], 2], [[[1, 2, 3, 4, 5]], 4]]
 + [(lambda mt: [mt, R.choice(R.choice(mt)) if R.random() < .5 else ri(-5000, max(map(max, mt)))])(m240(ri(1, 12), ri(1, 12))) for _ in range(4)]
 + [(lambda mt: [mt, mt[50][3]])(m240(60, 60, 1)), (lambda mt: [mt, mt[20][20] + 1])(m240(40, 40, 2))])

def missingNumber(nums):
    n = len(nums); return n * (n + 1) // 2 - sum(nums)
def mn_case(n):
    m = ri(0, n); a = [x for x in range(n + 1) if x != m]; R.shuffle(a); return [a]
check(missingNumber, lambda a: min(set(range(len(a) + 1)) - set(a)), lambda: mn_case(ri(1, 10)))
P(268, "missingNumber", [["nums", "number[]"]], "number",
"""`nums` holds `n` distinct integers taken from the range `0..n`, so exactly one number of that range is missing. Return it, using O(1) extra space.

Constraints: 1 ≤ n = nums.length ≤ 5000, 0 ≤ nums[i] ≤ n, all values distinct.""", missingNumber,
 [[[3, 0, 1]], [[0, 1]], [[1]], [[0]], [[1, 2, 3, 4]]] + [mn_case(ri(2, 50)) for _ in range(3)] + [mn_case(5000)])

def hIndex(citations):
    n = len(citations); lo, hi = 0, n
    while lo < hi:
        m = (lo + hi) // 2
        if citations[m] >= n - m: hi = m
        else: lo = m + 1
    return n - lo
def hi_b(c): return max(h for h in range(len(c) + 1) if sum(x >= h for x in c) >= h)
check(hIndex, hi_b, lambda: [sarr(ri(1, 10), 0, 12)])
P(275, "hIndex", [["citations", "number[]"]], "number",
"""`citations[i]` is the number of citations of a researcher's `i`-th paper, and the array is sorted in non-decreasing order. The h-index is the largest `h` such that at least `h` papers have at least `h` citations each. Return it in O(log n) time.

Constraints: 1 ≤ citations.length ≤ 10⁵, 0 ≤ citations[i] ≤ 1000.""", hIndex,
 [[[0, 1, 3, 5, 6]], [[1, 2, 100]], [[0]], [[0, 0, 0]], [[7]], [[5, 5, 5, 5, 5]]]
 + [[sarr(ri(1, 100), 0, 60)] for _ in range(3)] + [[sarr(5000, 0, 1000)], [sarr(5000, 0, 20)]])

def firstBadVersion(versions):
    lo, hi = 0, len(versions) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if versions[m]: hi = m
        else: lo = m + 1
    return lo + 1
def fbv(n, bad): return [[i + 1 >= bad for i in range(n)]]
check(firstBadVersion, lambda v: v.index(True) + 1, lambda: (lambda n: fbv(n, ri(1, n)))(ri(1, 12)))
P(278, "firstBadVersion", [["versions", "boolean[]"]], "number",
"""Versions `1..n` of a product were released in order. From some version on, every version is bad (a bad version makes all later versions bad too). In the original problem you can only probe versions through an `isBadVersion(v)` call; here the hidden data is given directly: `versions[v - 1]` is the result of `isBadVersion(v)`. Return the first bad version number. At least one version is bad. A good solution probes only O(log n) entries.

Constraints: 1 ≤ n = versions.length ≤ 5000.""", firstBadVersion,
 [fbv(5, 4), fbv(1, 1), fbv(6, 1), fbv(6, 6), fbv(2, 2)] + [(lambda n: fbv(n, ri(1, n)))(ri(1, 200)) for _ in range(3)] + [fbv(5000, ri(1, 5000))])

def searchUnknown(secret, target):
    hi = 1
    while hi - 1 < len(secret) and secret[hi - 1] < target: hi *= 2
    lo, hi = hi // 2 - 1, min(hi - 1, len(secret) - 1)
    lo = max(lo, 0)
    while lo <= hi:
        m = (lo + hi) // 2
        if secret[m] == target: return m
        if secret[m] < target: lo = m + 1
        else: hi = m - 1
    return -1
check(searchUnknown, s33_b, lambda: [uarr(ri(1, 20), -15, 15), ri(-16, 16)], n=500)
P(702, "search", [["secret", "number[]"], ["target", "number"]], "number",
"""A sorted array of distinct integers is hidden behind a reader: in the original problem you can only call `reader.get(i)`, which returns the value at index `i` or 2³¹ - 1 if `i` is out of bounds, and you do not know the length. Here the hidden array `secret` is given directly. Return the index of `target` in `secret`, or -1 if it is absent. A good solution makes O(log k) probes, where `k` is the position of `target`, without relying on the array length.

Constraints: 1 ≤ secret.length ≤ 4000, -10⁴ ≤ secret[i], target ≤ 10⁴, values are sorted and distinct.""", searchUnknown,
 [[[-3, 0, 4, 7, 10, 15], 7], [[-3, 0, 4, 7, 10, 15], 2], [[5], 5], [[5], 6], [[1, 2], -1], [[1, 2, 3], 3]]
 + [(lambda a: [a, R.choice(a) if R.random() < .6 else ri(-10**4, 10**4)])(uarr(ri(1, 200), -10**4, 10**4)) for _ in range(3)]
 + [(lambda a: [a, a[-1]])(uarr(4000, -10**4, 10**4))])

def singleNonDuplicate(nums):
    lo, hi = 0, len(nums) - 1
    while lo < hi:
        m = (lo + hi) // 2
        if m % 2: m -= 1
        if nums[m] == nums[m + 1]: lo = m + 2
        else: hi = m
    return nums[lo]
def snd_case(k):
    v = R.sample(range(0, 10**5 + 1), k + 1); s = v[0]; a = [s] + [x for x in v[1:] for _ in range(2)]; return [sorted(a)]
check(singleNonDuplicate, lambda a: [x for x in a if a.count(x) == 1][0], lambda: snd_case(ri(0, 6)))
P(540, "singleNonDuplicate", [["nums", "number[]"]], "number",
"""`nums` is sorted. Every value appears exactly twice except one value, which appears once. Return that value, in O(log n) time and O(1) space.

Constraints: 1 ≤ nums.length ≤ 5001 (odd), 0 ≤ nums[i] ≤ 10⁵.""", singleNonDuplicate,
 [[[1, 1, 2, 3, 3, 4, 4, 8, 8]], [[3, 3, 7, 7, 10, 11, 11]], [[5]], [[1, 2, 2]], [[1, 1, 2]]] + [snd_case(ri(1, 40)) for _ in range(3)] + [snd_case(2500)])

# ======================= Binary search on the answer =======================

def findMedianSortedArrays(nums1, nums2):
    a, b = nums1, nums2
    if len(a) > len(b): a, b = b, a
    m, n = len(a), len(b); half = (m + n + 1) // 2; lo, hi = 0, m
    INF = float("inf")
    while True:
        i = (lo + hi) // 2; j = half - i
        al = a[i - 1] if i else -INF; ar = a[i] if i < m else INF
        bl = b[j - 1] if j else -INF; br = b[j] if j < n else INF
        if al > br: hi = i - 1
        elif bl > ar: lo = i + 1
        else:
            if (m + n) % 2: return round(float(max(al, bl)), 9)
            return round((max(al, bl) + min(ar, br)) / 2, 9)
def fm_b(a, b):
    c = sorted(a + b); k = len(c)
    return round(float(c[k // 2]) if k % 2 else (c[k // 2 - 1] + c[k // 2]) / 2, 9)
check(findMedianSortedArrays, fm_b, lambda: (lambda x: [sarr(x, -10, 10), sarr(ri(0 if x else 1, 6), -10, 10)])(ri(0, 6)), n=500)
P(4, "findMedianSortedArrays", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays are each sorted in non-decreasing order. Return the median of all their values together: the middle value if the total count is odd, otherwise the average of the two middle values. Use O(log(m + n)) time.

Constraints: 0 ≤ m, n ≤ 1000, 1 ≤ m + n, -10⁶ ≤ values ≤ 10⁶.""", findMedianSortedArrays,
 [[[1, 4, 9], [2, 3]], [[1, 4], [2, 6]], [[], [7]], [[5], []], [[1, 1, 1], [1, 1]], [[1, 2], [3, 4, 5, 6, 7, 8]]]
 + [[sarr(ri(0, 50), -10**6, 10**6), sarr(ri(1, 50), -10**6, 10**6)] for _ in range(4)]
 + [[sarr(1000, -10**6, 10**6), sarr(999, -10**6, 10**6)]], cmp="float")

def kthSmallest(matrix, k):
    n = len(matrix); lo, hi = matrix[0][0], matrix[-1][-1]
    while lo < hi:
        mid = (lo + hi) // 2; cnt = 0; j = n - 1
        for i in range(n):
            while j >= 0 and matrix[i][j] > mid: j -= 1
            cnt += j + 1
        if cnt >= k: hi = mid
        else: lo = mid + 1
    return lo
def sqm(n, step=4):
    g = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            g[i][j] = max(g[i - 1][j] if i else -10**4, g[i][j - 1] if j else -10**4) + ri(0, step)
    return g
check(kthSmallest, lambda mt, k: sorted(sum(mt, []))[k - 1], lambda: (lambda n: [sqm(n, 3), ri(1, n * n)])(ri(1, 5)))
P(378, "kthSmallest", [["matrix", "number[][]"], ["k", "number"]], "number",
"""`matrix` is `n × n`, and every row and every column is sorted in non-decreasing order. Return the `k`-th smallest value among all `n²` entries (counting duplicates; `k = 1` is the minimum). Use less than O(n²) memory.

Constraints: 1 ≤ n ≤ 50, -10⁴ ≤ matrix[i][j] ≤ 10⁴, 1 ≤ k ≤ n².""", kthSmallest,
 [[[[1, 5, 9], [10, 11, 13], [12, 13, 15]], 8], [[[1, 2], [1, 3]], 2], [[[-5]], 1], [[[2, 2], [2, 2]], 3], [[[1, 2], [3, 4]], 4]]
 + [(lambda n: [sqm(n), ri(1, n * n)])(ri(1, 15)) for _ in range(3)] + [[sqm(50, 2), 1300], [sqm(40, 2), 1]])

def findKthNumber(m, n, k):
    lo, hi = 1, m * n
    while lo < hi:
        mid = (lo + hi) // 2
        if sum(min(mid // i, n) for i in range(1, m + 1)) >= k: hi = mid
        else: lo = mid + 1
    return lo
check(findKthNumber, lambda m, n, k: sorted(i * j for i in range(1, m + 1) for j in range(1, n + 1))[k - 1],
      lambda: (lambda m, n: [m, n, ri(1, m * n)])(ri(1, 8), ri(1, 8)))
P(668, "findKthNumber", [["m", "number"], ["n", "number"], ["k", "number"]], "number",
"""The multiplication table of size `m × n` has `i * j` in row `i`, column `j` (1-indexed). Return the `k`-th smallest number in this table, counting duplicates.

Constraints: 1 ≤ m, n ≤ 3·10⁴, 1 ≤ k ≤ m·n.""", findKthNumber,
 [[3, 3, 5], [2, 3, 6], [1, 1, 1], [4, 1, 3], [5, 5, 25], [3, 4, 7]] + [(lambda m, n: [m, n, ri(1, m * n)])(ri(1, 300), ri(1, 300)) for _ in range(3)]
 + [[30000, 30000, 450000000], [30000, 1000, 12345678]])

def findNthDigit(n):
    d, cnt, start = 1, 9, 1
    while n > d * cnt:
        n -= d * cnt; d += 1; cnt *= 10; start *= 10
    num = start + (n - 1) // d
    return int(str(num)[(n - 1) % d])
_seq = "".join(map(str, range(1, 5000)))
check(findNthDigit, lambda n: int(_seq[n - 1]), lambda: [ri(1, 15000)])
P(400, "findNthDigit", [["n", "number"]], "number",
"""Write the positive integers one after another: `123456789101112...`. Return the `n`-th digit of this infinite string (1-indexed).

Constraints: 1 ≤ n ≤ 2³¹ - 1.""", findNthDigit,
 [[5], [11], [12], [1], [9], [10], [189], [190], [2**31 - 1]] + [[ri(1, 2**31 - 1)] for _ in range(3)])

def findRightInterval(intervals):
    st = sorted((s, i) for i, (s, e) in enumerate(intervals)); keys = [s for s, _ in st]
    out = []
    for s, e in intervals:
        p = bisect.bisect_left(keys, e); out.append(st[p][1] if p < len(st) else -1)
    return out
def fri_b(iv):
    out = []
    for s, e in iv:
        c = [(s2, j) for j, (s2, e2) in enumerate(iv) if s2 >= e]
        out.append(min(c)[1] if c else -1)
    return out
def fri_case(n, lo, hi):
    ss = R.sample(range(lo, hi + 1), n); return [[[s, ri(s, min(hi, s + (hi - lo) // 3))] for s in ss]]
check(findRightInterval, fri_b, lambda: fri_case(ri(1, 8), 0, 15))
P(436, "findRightInterval", [["intervals", "number[][]"]], "number[]",
"""Each `intervals[i] = [start, end]` has `start ≤ end`, and all starts are distinct. For each interval `i`, its right interval is the interval `j` with `start_j ≥ end_i` and `start_j` as small as possible (`j` may equal `i`). Return an array whose `i`-th entry is the index of the right interval of `i`, or -1 if there is none.

Constraints: 1 ≤ intervals.length ≤ 1200, -10⁶ ≤ start ≤ end ≤ 10⁶.""", findRightInterval,
 [[[[3, 4], [2, 3], [1, 2]]], [[[1, 4], [2, 3], [3, 4]]], [[[5, 5]]], [[[1, 2]]], [[[0, 10], [11, 12], [10, 10]]]]
 + [fri_case(ri(1, 30), -50, 50) for _ in range(3)] + [fri_case(1200, -10**6, 10**6)])

def smallestGoodBase(n):
    n = int(n)
    for m in range(n.bit_length(), 1, -1):   # m = number of digits
        k = int(round(n ** (1.0 / (m - 1))))
        for kk in (k - 1, k, k + 1):
            if kk < 2: continue
            s, p = 0, 1
            for _ in range(m): s += p; p *= kk
            if s == n: return str(kk)
    return str(n - 1)
def sgb_b(n):
    n = int(n)
    for k in range(2, n):
        x = n
        while x % k == 1: x //= k
        if x == 0: return str(k)
    return str(n - 1)
check(smallestGoodBase, sgb_b, lambda: [str(ri(3, 3000))], n=400)
for _ in range(100):
    k, m = ri(2, 1000), ri(2, 6); v = sum(k ** i for i in range(m))
    assert int(smallestGoodBase(str(v))) <= k
assert smallestGoodBase(str(2**60 - 1)) == "2" and smallestGoodBase("1000000000000000000") == "999999999999999999"
P(483, "smallestGoodBase", [["n", "string"]], "string",
"""A base `k ≥ 2` is good for `n` if writing `n` in base `k` gives only digits 1 (for example 13 is `111` in base 3). Given `n` as a decimal string, return the smallest good base, also as a decimal string. (Base `n - 1` always works, since `n` is `11` there.)

Constraints: 3 ≤ n ≤ 10¹⁸, n has no leading zeros.""", smallestGoodBase,
 [["13"], ["4681"], ["3"], ["1000000000000000000"], [str(2**60 - 1)], ["7"], [str(1 + 999 + 999**2 + 999**3)], ["100000000000000001"],
  [str(sum(10**6 ** i for i in range(3)))], [str(ri(10**17, 10**18))], [str(ri(3, 10**9))]])

# ======================= Counting with merge sort / BIT =======================

def _merge_count(a, cnt_fn):
    """generic merge sort; cnt_fn(left, right) counts cross pairs on sorted halves"""
    if len(a) <= 1: return a, 0
    m = len(a) // 2
    l, x = _merge_count(a[:m], cnt_fn); r, y = _merge_count(a[m:], cnt_fn)
    c = cnt_fn(l, r)
    out = []; i = j = 0
    while i < len(l) and j < len(r):
        if l[i] <= r[j]: out.append(l[i]); i += 1
        else: out.append(r[j]); j += 1
    out += l[i:] + r[j:]
    return out, x + y + c

def countSmaller(nums):
    vals = sorted(set(nums)); idx = {v: i + 1 for i, v in enumerate(vals)}; N = len(vals)
    bit = [0] * (N + 1); out = []
    for x in reversed(nums):
        i = idx[x] - 1; s = 0
        while i > 0: s += bit[i]; i -= i & -i
        out.append(s); i = idx[x]
        while i <= N: bit[i] += 1; i += i & -i
    return out[::-1]
check(countSmaller, lambda a: [sum(a[j] < a[i] for j in range(i + 1, len(a))) for i in range(len(a))], lambda: [arr(ri(1, 10), -5, 5)])
P(315, "countSmaller", [["nums", "number[]"]], "number[]",
"""For each index `i`, count the indices `j > i` with `nums[j] < nums[i]`. Return these counts as an array.

Constraints: 1 ≤ nums.length ≤ 2000, -10⁴ ≤ nums[i] ≤ 10⁴.""", countSmaller,
 [[[4, 1, 3, 1, 2]], [[-1, -1]], [[7]], [[1, 2, 3, 4]], [[4, 3, 2, 1]]] + [[arr(ri(1, 60), -10, 10)] for _ in range(3)]
 + [[arr(2000, -10**4, 10**4)], [list(range(1500, 0, -1))]])

def countRangeSum(nums, lower, upper):
    pre = [0] + list(accumulate(nums))
    def cross(l, r):
        c = 0; a = b = 0
        for x in l:
            while a < len(r) and r[a] - x < lower: a += 1
            while b < len(r) and r[b] - x <= upper: b += 1
            c += b - a
        return c
    return _merge_count(pre, cross)[1]
def crs_b(nums, lower, upper):
    n = len(nums); return sum(lower <= sum(nums[i:j + 1]) <= upper for i in range(n) for j in range(i, n))
check(countRangeSum, crs_b, lambda: (lambda lo: [arr(ri(1, 9), -6, 6), lo, lo + ri(0, 6)])(ri(-6, 6)))
P(327, "countRangeSum", [["nums", "number[]"], ["lower", "number"], ["upper", "number"]], "number",
"""Count the pairs `(i, j)` with `i ≤ j` whose subarray sum `nums[i] + ... + nums[j]` lies in `[lower, upper]` (both ends inclusive). Aim for O(n log n).

Constraints: 1 ≤ nums.length ≤ 3000, -2³¹ ≤ nums[i] ≤ 2³¹ - 1, -10⁵ ≤ lower ≤ upper ≤ 10⁵.""", countRangeSum,
 [[[-2, 5, -1], -2, 2], [[1, 2, 3], 3, 3], [[0], 0, 0], [[4], 0, 3], [[0, 0, 0], 0, 0], [[2**31 - 1, -2**31, 1], 0, 0]]
 + [[arr(ri(1, 60), -10, 10), -5, ri(-5, 10)] for _ in range(3)]
 + [[arr(3000, -100, 100), -300, 300], [arr(1500, -2**31, 2**31 - 1), -10**5, 10**5]])

def reversePairs(nums):
    def cross(l, r):
        c = j = 0
        for x in l:
            while j < len(r) and x > 2 * r[j]: j += 1
            c += j
        return c
    return _merge_count(nums, cross)[1]
check(reversePairs, lambda a: sum(a[i] > 2 * a[j] for i in range(len(a)) for j in range(i + 1, len(a))), lambda: [arr(ri(1, 10), -8, 8)])
P(493, "reversePairs", [["nums", "number[]"]], "number",
"""Count the pairs of indices `i < j` with `nums[i] > 2 * nums[j]`. Aim for O(n log n).

Constraints: 1 ≤ nums.length ≤ 2000, -2³¹ ≤ nums[i] ≤ 2³¹ - 1.""", reversePairs,
 [[[1, 3, 2, 3, 1]], [[2, 4, 3, 5, 1]], [[5]], [[-5, -5]], [[-1, -3]], [[2**31 - 1, 2**31 - 1, -2**31]]]
 + [[arr(ri(1, 60), -20, 20)] for _ in range(3)] + [[arr(2000, -2**31, 2**31 - 1)], [list(range(2000, 0, -1))]])

def find132pattern(nums):
    st, third = [], -float("inf")
    for x in reversed(nums):
        if x < third: return True
        while st and st[-1] < x: third = st.pop()
        st.append(x)
    return False
def f132_b(a):
    n = len(a); return any(a[i] < a[k] < a[j] for i in range(n) for j in range(i + 1, n) for k in range(j + 1, n))
check(find132pattern, f132_b, lambda: [arr(ri(1, 8), 0, 6)], n=500)
P(456, "find132pattern", [["nums", "number[]"]], "boolean",
"""Return whether there are indices `i < j < k` with `nums[i] < nums[k] < nums[j]` (a small value, then a large one, then one strictly between them). Aim for O(n).

Constraints: 1 ≤ nums.length ≤ 3000, -10⁹ ≤ nums[i] ≤ 10⁹.""", find132pattern,
 [[[3, 1, 4, 2]], [[1, 2, 3, 4]], [[-1, 3, 2, 0]], [[1]], [[1, 0, 1, -4, -3]], [[3, 5, 0, 3, 4]], [[2, 2, 2]]]
 + [[arr(ri(3, 40), 0, 10)] for _ in range(3)] + [[list(range(3000))], [list(range(1500, 0, -1)) + [10**9, 5]],
    [sorted(arr(1000, -10**9, 10**9), reverse=True)]])

# ======================= Design =======================

def summaryRanges(ops, vals):
    on = set(); out = []
    starts = []   # sorted list of interval starts
    ends = {}     # start -> end
    for op, v in zip(ops, vals):
        if op == "addNum":
            if v in on: continue
            on.add(v)
            p = bisect.bisect_right(starts, v)
            left = starts[p - 1] if p else None
            if left is not None and ends[left] >= v: continue
            joinL = left is not None and ends[left] == v - 1
            joinR = p < len(starts) and starts[p] == v + 1
            if joinL and joinR:
                ends[left] = ends.pop(starts[p]); starts.pop(p)
            elif joinL: ends[left] = v
            elif joinR:
                e = ends.pop(starts[p]); starts[p] = v; ends[v] = e
            else: starts.insert(p, v); ends[v] = v
        elif op == "getIntervals":
            out.append([x for s in starts for x in (s, ends[s])])
    return out
def sr352_b(ops, vals):
    on = set(); out = []
    for op, v in zip(ops, vals):
        if op == "addNum": on.add(v)
        elif op == "getIntervals":
            r = []
            for x in sorted(on):
                if r and r[-1] == x - 1: r[-1] = x
                else: r += [x, x]
            out.append(r)
    return out
def sr352_case(m, hi, pg=.3):
    ops, vals = ["SummaryRanges"], [0]
    for _ in range(m):
        if R.random() < pg: ops.append("getIntervals"); vals.append(0)
        else: ops.append("addNum"); vals.append(ri(0, hi))
    ops.append("getIntervals"); vals.append(0)
    return [ops, vals]
check(summaryRanges, sr352_b, lambda: sr352_case(ri(1, 25), 12), n=400)
P(352, "summaryRanges", [["ops", "string[]"], ["vals", "number[]"]], "number[][]",
"""Maintain a set of non-negative integers that arrive one by one and summarize it as disjoint intervals. Operations come in `ops`, with their argument in `vals` at the same index (the argument is 0 and ignored where unused):

- `"SummaryRanges"`: create an empty structure (always the first operation; produces no output).
- `"addNum"`: add `vals[i]` to the set (adding a value already present changes nothing; produces no output).
- `"getIntervals"`: output the set as a list of maximal intervals of consecutive integers, sorted by start. Since the output must be one row per call, flatten the intervals: `[[1, 3], [6, 6]]` becomes `[1, 3, 6, 6]`.

Return the outputs of the `getIntervals` calls in order.

Constraints: 2 ≤ ops.length ≤ 1100, 0 ≤ added value ≤ 10⁴, at most 30 getIntervals calls.""", summaryRanges,
 [[["SummaryRanges", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals", "addNum", "getIntervals"], [0, 1, 0, 3, 0, 7, 0, 2, 0]],
  [["SummaryRanges", "getIntervals"], [0, 0]], [["SummaryRanges", "addNum", "addNum", "addNum", "getIntervals"], [0, 5, 5, 4, 0]]]
 + [sr352_case(ri(10, 60), 30) for _ in range(4)]
 + [sr352_case(1000, 400, 0.003), sr352_case(400, 10**4, 0)])

def hitCounter(ops, vals):
    q = deque(); out = []
    for op, t in zip(ops, vals):
        if op == "hit": q.append(t)
        elif op == "getHits":
            while q and q[0] <= t - 300: q.popleft()
            out.append(len(q))
    return out
def hc_b(ops, vals):
    hits = []; out = []
    for op, t in zip(ops, vals):
        if op == "hit": hits.append(t)
        elif op == "getHits": out.append(sum(t - 300 < h <= t for h in hits))
    return out
def hc_case(m, step):
    ops, vals, t = ["HitCounter"], [0], 1
    for _ in range(m):
        t += ri(0, step)
        ops.append("hit" if R.random() < .7 else "getHits"); vals.append(t)
    return [ops, vals]
check(hitCounter, hc_b, lambda: hc_case(ri(1, 30), R.choice([5, 60, 200])), n=400)
P(362, "hitCounter", [["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""Count hits received in the last 5 minutes. Operations come in `ops`, with a timestamp in seconds in `vals` at the same index:

- `"HitCounter"`: create the counter (always the first operation, with value 0; no output).
- `"hit"`: record a hit at time `vals[i]` (no output). Several hits may share a timestamp.
- `"getHits"`: output the number of hits whose time `t` satisfies `vals[i] - 300 < t ≤ vals[i]`.

Timestamps after the first operation are non-decreasing. Return the outputs of the `getHits` calls in order.

Constraints: 2 ≤ ops.length ≤ 1500, 1 ≤ timestamp ≤ 2·10⁹.""", hitCounter,
 [[["HitCounter", "hit", "hit", "hit", "getHits", "hit", "getHits", "getHits"], [0, 1, 2, 3, 4, 300, 300, 301]],
  [["HitCounter", "getHits"], [0, 10]], [["HitCounter", "hit", "hit", "getHits", "getHits"], [0, 100, 100, 399, 400]]]
 + [hc_case(ri(10, 80), R.choice([3, 40, 150])) for _ in range(4)]
 + [hc_case(1500, 1), hc_case(1000, 10), [["HitCounter", "hit", "getHits"], [0, 2 * 10**9 - 1, 2 * 10**9]]])

# ======================= Premium: grid =======================

def minArea(image, x, y):
    m, n = len(image), len(image[0])
    def has_row(i): return "1" in image[i]
    def has_col(j): return any(image[i][j] == "1" for i in range(m))
    def first(lo, hi, f):   # first index in [lo, hi) with f true, f monotone false->true
        while lo < hi:
            mid = (lo + hi) // 2
            if f(mid): hi = mid
            else: lo = mid + 1
        return lo
    top = first(0, x, has_row)
    bot = first(x + 1, m, lambda i: not has_row(i))
    left = first(0, y, has_col)
    right = first(y + 1, n, lambda j: not has_col(j))
    return (bot - top) * (right - left)
def ma_b(image, x, y):
    cells = [(i, j) for i, r in enumerate(image) for j, c in enumerate(r) if c == "1"]
    rs = [i for i, _ in cells]; cs = [j for _, j in cells]
    return (max(rs) - min(rs) + 1) * (max(cs) - min(cs) + 1)
def blob(m, n, k):
    g = [["0"] * n for _ in range(m)]
    i, j = ri(0, m - 1), ri(0, n - 1); g[i][j] = "1"; cells = [(i, j)]
    for _ in range(k):
        i, j = R.choice(cells); di, dj = R.choice([(0, 1), (1, 0), (0, -1), (-1, 0)])
        a, b = i + di, j + dj
        if 0 <= a < m and 0 <= b < n and g[a][b] == "0": g[a][b] = "1"; cells.append((a, b))
    x, y = R.choice(cells)
    return [["".join(r) for r in g], x, y]
check(minArea, ma_b, lambda: blob(ri(1, 6), ri(1, 6), ri(0, 12)), n=400)
P(302, "minArea", [["image", "string[]"], ["x", "number"], ["y", "number"]], "number",
"""`image` is a binary picture: each string is a row of `'0'` (white) and `'1'` (black) characters. All black pixels form one connected region (pixels connect horizontally and vertically), and `image[x][y]` is one of them. Return the area of the smallest axis-aligned rectangle that contains every black pixel. Aim for better than scanning every pixel: use the given pixel and binary search on rows and columns.

Constraints: 1 ≤ m, n ≤ 100, image[x][y] = '1', exactly one connected black region.""", minArea,
 [[["0010", "0110", "0100"], 0, 2], [["1"], 0, 0], [["000", "010", "000"], 1, 1], [["11", "11"], 1, 0], [["01110"], 0, 3]]
 + [blob(ri(1, 12), ri(1, 12), ri(0, 40)) for _ in range(3)] + [blob(100, 100, 3000), blob(100, 100, 200)])

dump(__file__)

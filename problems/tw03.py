from pk import *
from fractions import Fraction

def srt(n, lo, hi): return sorted(arr(n, lo, hi))

# ---------------- 594 Longest Harmonious Subsequence ----------------
def findLHS(nums):
    c = Counter(nums)
    return max((c[x] + c[x + 1] for x in c if x + 1 in c), default=0)
def findLHS_b(nums):
    best = 0
    for lo in set(nums):
        sub = [x for x in nums if x == lo or x == lo + 1]
        if max(sub) - min(sub) == 1: best = max(best, len(sub))
    return best
check(findLHS, findLHS_b, lambda: [arr(ri(1, 10), 0, 5)])
P(594, "findLHS", [["nums", "number[]"]], "number",
"""A sequence is *harmonious* if its largest and smallest values differ by exactly 1. Return the length of the longest harmonious subsequence of `nums` (keep any elements in their order), or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 2500, -10⁹ ≤ nums[i] ≤ 10⁹.""", findLHS,
 [[[1, 3, 2, 2, 5, 2, 3, 7]], [[4, 4, 4]], [[1, 2, 1, 2]], [[5]], [[1000000000, -1000000000]]]
 + [[arr(ri(1, 200), 0, 10)] for _ in range(3)] + [[arr(1500, -10**9, 10**9)], [arr(2500, -50, 50)]])

# ---------------- 611 Valid Triangle Number ----------------
def triangleNumber(nums):
    a = sorted(nums); n = len(a); t = 0
    for k in range(n - 1, 1, -1):
        i, j = 0, k - 1
        while i < j:
            if a[i] + a[j] > a[k]: t += j - i; j -= 1
            else: i += 1
    return t
def tri_b(nums):
    return sum(1 for x, y, z in combinations(nums, 3) if x + y > z and x + z > y and y + z > x)
check(triangleNumber, tri_b, lambda: [arr(ri(1, 9), 0, 10)])
P(611, "triangleNumber", [["nums", "number[]"]], "number",
"""Count the triples of indices `i < j < k` such that `nums[i]`, `nums[j]` and `nums[k]` can be the side lengths of a triangle with positive area (each side shorter than the sum of the other two).

Constraints: 1 ≤ nums.length ≤ 600, 0 ≤ nums[i] ≤ 1000.""", triangleNumber,
 [[[3, 3, 4, 5]], [[1, 2, 3]], [[0, 0, 0, 1]], [[7]], [[5, 5, 5, 5, 5]]]
 + [[arr(ri(3, 60), 0, 50)] for _ in range(3)] + [[arr(600, 0, 1000)]])

# ---------------- 632 Smallest Range Covering Elements from K Lists ----------------
def smallestRange(nums):
    h = [(l[0], i, 0) for i, l in enumerate(nums)]; heapq.heapify(h)
    hi = max(l[0] for l in nums); best = [h[0][0], hi]
    while True:
        v, i, j = heapq.heappop(h)
        if hi - v < best[1] - best[0] or (hi - v == best[1] - best[0] and v < best[0]): best = [v, hi]
        if j + 1 == len(nums[i]): return best
        nv = nums[i][j + 1]; hi = max(hi, nv); heapq.heappush(h, (nv, i, j + 1))
def sr_b(nums):
    best = None
    for a in sorted({x for l in nums for x in l}):
        bs = []
        for l in nums:
            c = [x for x in l if x >= a]
            if not c: bs = None; break
            bs.append(min(c))
        if bs is None: continue
        b = max(bs)
        if best is None or b - a < best[1] - best[0]: best = [a, b]
    return best
check(smallestRange, sr_b, lambda: [[srt(ri(1, 5), -10, 10) for _ in range(ri(1, 4))]])
P(632, "smallestRange", [["nums", "number[][]"]], "number[]",
"""You have `k` lists of integers, each sorted in non-decreasing order. Find the smallest range `[a, b]` that contains at least one number from every list.

Range `[a, b]` is smaller than `[c, d]` if `b - a < d - c`, or if `b - a == d - c` and `a < c`. Return `[a, b]`.

Constraints: 1 ≤ k ≤ 100, 1 ≤ nums[i].length ≤ 30, -10⁵ ≤ nums[i][j] ≤ 10⁵, each list is sorted in non-decreasing order.""", smallestRange,
 [[[[3, 9, 20, 25], [0, 8, 18], [4, 6, 19, 30]]], [[[2, 2, 2], [2, 2, 2]]], [[[5], [1, 10]]], [[[-3, 7]]]]
 + [[[srt(ri(1, 8), -30, 30) for _ in range(ri(2, 6))]] for _ in range(3)]
 + [[[srt(ri(1, 30), -10**5, 10**5) for _ in range(100)]], [[srt(30, -1000, 1000) for _ in range(60)]]])

# ---------------- 633 Sum of Square Numbers ----------------
def judgeSquareSum(c):
    a, b = 0, math.isqrt(c)
    while a <= b:
        s = a * a + b * b
        if s == c: return True
        if s < c: a += 1
        else: b -= 1
    return False
def jss_b(c): return any(math.isqrt(c - a * a) ** 2 == c - a * a for a in range(math.isqrt(c) + 1))
check(judgeSquareSum, jss_b, lambda: [ri(0, 2000)])
P(633, "judgeSquareSum", [["c", "number"]], "boolean",
"""Given a non-negative integer `c`, decide whether there are integers `a ≥ 0` and `b ≥ 0` with `a² + b² = c`.

Constraints: 0 ≤ c ≤ 2³¹ - 1.""", judgeSquareSum,
 [[5], [3], [0], [1], [2147483647], [2147395600], [999999999], [1000000000], [ri(0, 2**31 - 1)], [ri(0, 2**31 - 1)]])

# ---------------- 643 Maximum Average Subarray I ----------------
def findMaxAverage(nums, k):
    s = best = sum(nums[:k])
    for i in range(k, len(nums)):
        s += nums[i] - nums[i - k]; best = max(best, s)
    return round(best / k, 9)
def fma_b(nums, k): return round(max(sum(nums[i:i + k]) for i in range(len(nums) - k + 1)) / k, 9)
check(findMaxAverage, fma_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 10), -20, 20)))
def fmaCase(n, lo, hi): return [arr(n, lo, hi), ri(1, n)]
P(643, "findMaxAverage", [["nums", "number[]"], ["k", "number"]], "number",
"""Among all contiguous subarrays of `nums` with exactly `k` elements, return the largest average. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ k ≤ nums.length ≤ 3000, -10⁴ ≤ nums[i] ≤ 10⁴.""", findMaxAverage,
 [[[2, 13, -6, -4, 51, 4], 4], [[-3], 1], [[1, 2, 3], 3], [[-1, -2, -3, -4], 2]]
 + [fmaCase(ri(1, 100), -10**4, 10**4) for _ in range(3)] + [fmaCase(3000, -10**4, 10**4), [arr(1500, -10**4, 10**4), 7]], cmp="float")

# ---------------- 658 Find K Closest Elements ----------------
def findClosestElements(arr_, k, x):
    lo, hi = 0, len(arr_) - k
    while lo < hi:
        m = (lo + hi) // 2
        if x - arr_[m] > arr_[m + k] - x: lo = m + 1
        else: hi = m
    return arr_[lo:lo + k]
def fce_b(arr_, k, x): return sorted(sorted(arr_, key=lambda v: (abs(v - x), v))[:k])
check(findClosestElements, fce_b, lambda: (lambda a: [a, ri(1, len(a)), ri(-15, 15)])(srt(ri(1, 10), -10, 10)))
def fceCase(n, lo, hi): return [srt(n, lo, hi), ri(1, n), ri(lo - 10, hi + 10)]
P(658, "findClosestElements", [["arr", "number[]"], ["k", "number"], ["x", "number"]], "number[]",
"""`arr` is sorted in non-decreasing order. Pick the `k` elements of `arr` closest to `x` and return them in ascending order.

Element `a` is closer to `x` than element `b` if `|a - x| < |b - x|`, or if the distances are equal and `a < b`.

Constraints: 1 ≤ k ≤ arr.length ≤ 3000, -10⁴ ≤ arr[i], x ≤ 10⁴, arr is sorted.""", findClosestElements,
 [[[1, 3, 5, 7, 9], 2, 6], [[1, 2, 3, 4, 5], 4, -1], [[2, 2, 4, 4, 4], 3, 3], [[7], 1, 100]]
 + [fceCase(ri(1, 50), -30, 30) for _ in range(3)] + [[srt(3000, -9990, 9990), ri(1, 300), ri(-10**4, 10**4)], [srt(1000, -10**4, 10**4), 500, 0]])

# ---------------- 680 Valid Palindrome II ----------------
def validPalindrome(s):
    i, j = 0, len(s) - 1
    while i < j:
        if s[i] != s[j]:
            a, b = s[i + 1:j + 1], s[i:j]
            return a == a[::-1] or b == b[::-1]
        i += 1; j -= 1
    return True
def vp_b(s): return s == s[::-1] or any((t := s[:i] + s[i + 1:]) == t[::-1] for i in range(len(s)))
check(validPalindrome, vp_b, lambda: [word(ri(1, 8), "ab")])
def nearPal(n, abc="abc"):
    h = word(n // 2, abc); s = h + word(n % 2, abc) + h[::-1]
    i = ri(0, len(s)); return s[:i] + R.choice(abc) + s[i:]
P(680, "validPalindrome", [["s", "string"]], "boolean",
"""Return `true` if the string `s` reads the same forwards and backwards after deleting at most one character from it.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", validPalindrome,
 [["abca"], ["abc"], ["racecar"], ["z"], ["ab"], ["deeee"]]
 + [[nearPal(ri(5, 40))] for _ in range(3)] + [[word(30, "ab")], [nearPal(9999)], [(lambda h: h + "xy" + h[::-1])(word(4999))]])

# ---------------- 683 K Empty Slots ----------------
def kEmptySlots(bulbs, k):
    n = len(bulbs); day = [0] * n
    for d, p in enumerate(bulbs, 1): day[p - 1] = d
    best = 10**9; l, r, i = 0, k + 1, 1
    while r < n:
        if i == r:
            best = min(best, max(day[l], day[r]))
            l, r = r, r + k + 1; i = l + 1
        elif day[i] < day[l] or day[i] < day[r]:
            l, r = i, i + k + 1; i = l + 1
        else: i += 1
    return -1 if best == 10**9 else best
def kes_b(bulbs, k):
    n = len(bulbs); on = [False] * n
    for d, p in enumerate(bulbs, 1):
        on[p - 1] = True
        ons = [i for i in range(n) if on[i]]
        if any(b - a - 1 == k for a, b in zip(ons, ons[1:])): return d
    return -1
def perm1(n): a = list(range(1, n + 1)); R.shuffle(a); return a
check(kEmptySlots, kes_b, lambda: (lambda n: [perm1(n), ri(0, n)])(ri(1, 9)))
P(683, "kEmptySlots", [["bulbs", "number[]"], ["k", "number"]], "number",
"""There are `n` bulbs in a row at positions 1 to `n`, all off. On day `i + 1` (for `i` from 0), the bulb at position `bulbs[i]` is turned on and stays on; `bulbs` is a permutation of 1..`n`.

Return the earliest day on which there are two lit bulbs with exactly `k` bulbs between them, all of which are off. Return -1 if this never happens.

Constraints: 1 ≤ n ≤ 2500, 0 ≤ k ≤ n.""", kEmptySlots,
 [[[1, 3, 2], 1], [[1, 2, 3], 1], [[4, 1, 3, 2], 0], [[1], 0], [[2, 1], 0], [[1, 5, 3, 2, 4], 3]]
 + [(lambda n: [perm1(n), ri(0, 4)])(ri(5, 60)) for _ in range(3)]
 + [[perm1(2500), 3], [perm1(1500), 200], [list(range(1, 1001)), 0], [list(range(1, 1001)), 5]])

# ---------------- 696 Count Binary Substrings ----------------
def countBinarySubstrings(s):
    runs = [len(list(g)) for _, g in __import__("itertools").groupby(s)]
    return sum(min(a, b) for a, b in zip(runs, runs[1:]))
def cbs_b(s):
    t = 0
    for i in range(len(s)):
        for j in range(i + 2, len(s) + 1, 2):
            u = s[i:j]; h = len(u) // 2
            if len(set(u[:h])) == 1 and len(set(u[h:])) == 1 and u[0] != u[-1]: t += 1
    return t
check(countBinarySubstrings, cbs_b, lambda: [word(ri(1, 12), "01")])
P(696, "countBinarySubstrings", [["s", "string"]], "number",
"""Count the non-empty substrings of the binary string `s` that consist of some number of `0`s and the same number of `1`s, with all the `0`s together and all the `1`s together (for example `"0011"` or `"10"`, but not `"0101"`). Equal substrings at different positions are counted separately.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, s[i] is '0' or '1'.""", countBinarySubstrings,
 [["00110011"], ["10101"], ["000"], ["1"], ["01"]]
 + [[word(ri(5, 60), "01")] for _ in range(3)] + [[word(15000, "01")], ["0" * 5000 + "1" * 5000]])

# ---------------- 719 Find K-th Smallest Pair Distance ----------------
def smallestDistancePair(nums, k):
    a = sorted(nums); n = len(a)
    lo, hi = 0, a[-1] - a[0]
    while lo < hi:
        m = (lo + hi) // 2; c = 0; i = 0
        for j in range(n):
            while a[j] - a[i] > m: i += 1
            c += j - i
        if c >= k: hi = m
        else: lo = m + 1
    return lo
def sdp_b(nums, k): return sorted(abs(x - y) for x, y in combinations(nums, 2))[k - 1]
check(smallestDistancePair, sdp_b, lambda: (lambda a: [a, ri(1, len(a) * (len(a) - 1) // 2)])(arr(ri(2, 9), 0, 20)))
def sdpCase(n, hi): return [arr(n, 0, hi), ri(1, n * (n - 1) // 2)]
P(719, "smallestDistancePair", [["nums", "number[]"], ["k", "number"]], "number",
"""The distance of a pair of elements is their absolute difference. Among all pairs `nums[i], nums[j]` with `i < j`, return the `k`-th smallest distance (counting pairs with equal distances separately).

Constraints: 2 ≤ nums.length ≤ 1500, 0 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ n·(n - 1)/2.""", smallestDistancePair,
 [[[1, 3, 1], 1], [[1, 6, 1], 3], [[4, 4, 4, 4], 6], [[0, 1000000], 1]]
 + [sdpCase(ri(2, 50), 100) for _ in range(3)] + [sdpCase(1500, 10**6), [arr(1000, 0, 10**6), 1], [arr(1000, 0, 10**6), 1000 * 999 // 2]])

# ---------------- 723 Candy Crush ----------------
def candyCrush(board):
    b = [r[:] for r in board]; m, n = len(b), len(b[0])
    while True:
        mark = set()
        for i in range(m):
            for j in range(n - 2):
                if b[i][j] and b[i][j] == b[i][j + 1] == b[i][j + 2]: mark |= {(i, j), (i, j + 1), (i, j + 2)}
        for i in range(m - 2):
            for j in range(n):
                if b[i][j] and b[i][j] == b[i + 1][j] == b[i + 2][j]: mark |= {(i, j), (i + 1, j), (i + 2, j)}
        if not mark: return b
        for i, j in mark: b[i][j] = 0
        for j in range(n):
            col = [b[i][j] for i in range(m) if b[i][j]]
            col = [0] * (m - len(col)) + col
            for i in range(m): b[i][j] = col[i]
def cc_b(board):
    b = [r[:] for r in board]; m, n = len(b), len(b[0])
    while True:
        def runlen(i, j, di, dj):
            v = b[i][j]; c = 0
            while 0 <= i < m and 0 <= j < n and b[i][j] == v: c += 1; i += di; j += dj
            return c
        crush = [[b[i][j] != 0 and (runlen(i, j, 0, 1) + runlen(i, j, 0, -1) - 1 >= 3 or runlen(i, j, 1, 0) + runlen(i, j, -1, 0) - 1 >= 3)
                  for j in range(n)] for i in range(m)]
        if not any(map(any, crush)): return b
        nb = [[0] * n for _ in range(m)]
        for j in range(n):
            k = m - 1
            for i in range(m - 1, -1, -1):
                if b[i][j] and not crush[i][j]: nb[k][j] = b[i][j]; k -= 1
        b = nb
check(candyCrush, cc_b, lambda: [grid(ri(3, 7), ri(3, 7), 0, 3)])
P(723, "candyCrush", [["board", "number[][]"]], "number[][]",
"""A board holds candies: `board[i][j] > 0` is a candy of that type and `0` is an empty cell. Stabilise it by repeating these steps:

1. Find every candy that belongs to a horizontal or vertical line of three or more adjacent candies of the same type. Mark all of them at once (lines may cross or overlap).
2. If nothing is marked, stop.
3. Remove all marked candies (the cells become empty).
4. In each column, let the candies fall straight down until no empty cell lies below a candy.

Return the final board.

Constraints: 3 ≤ rows, cols ≤ 50, 0 ≤ board[i][j] ≤ 2000.""", candyCrush,
 [[[[1, 1, 1], [2, 3, 2], [2, 3, 2]]], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[3, 1, 3], [3, 1, 2], [2, 2, 2], [1, 3, 3]]]]
 + [[grid(ri(3, 10), ri(3, 10), 0, 4)] for _ in range(3)] + [[grid(3, 3, 5, 5)], [grid(50, 50, 1, 5)], [grid(20, 20, 1, 2000)], [grid(40, 30, 1, 3)]])

# ---------------- 763 Partition Labels ----------------
def partitionLabels(s):
    last = {c: i for i, c in enumerate(s)}; out = []; st = e = 0
    for i, c in enumerate(s):
        e = max(e, last[c])
        if i == e: out.append(i - st + 1); st = i + 1
    return out
def pl_b(s):
    n = len(s); best = None
    for m in range(1 << (n - 1)):
        cuts = [i + 1 for i in range(n - 1) if m >> i & 1]
        parts = [s[a:b] for a, b in zip([0] + cuts, cuts + [n])]
        if all(not set(parts[i]) & set(parts[j]) for i in range(len(parts)) for j in range(i)):
            if best is None or len(parts) > len(best): best = parts
    return [len(p) for p in best]
check(partitionLabels, pl_b, lambda: [word(ri(1, 10), "abcde")])
P(763, "partitionLabels", [["s", "string"]], "number[]",
"""Cut `s` into as many contiguous pieces as possible so that each letter appears in at most one piece. Return the lengths of the pieces in order.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", partitionLabels,
 [["abacbdefegdhi"], ["aaaa"], ["xyzx"], ["q"], ["abcdef"]]
 + [[word(ri(5, 60), "abcdefghijklmnop")] for _ in range(3)]
 + [["".join(word(ri(1, 30), "abcdefghijklmnopqrstuvwxyz"[i:i + 2]) for i in range(0, 26, 2)) * 1]]
 + [[word(10000, "abcdefghijklmnopqrstuvwxyz")]])

# ---------------- 777 Swap Adjacent in LR String ----------------
def canTransform(start, result):
    if start.replace("X", "") != result.replace("X", ""): return False
    a = [(c, i) for i, c in enumerate(start) if c != "X"]
    b = [i for i, c in enumerate(result) if c != "X"]
    return all((i >= j) if c == "L" else (i <= j) for (c, i), j in zip(a, b))
def ct_b(start, result):
    seen = {start}; st = [start]
    while st:
        s = st.pop()
        if s == result: return True
        for i in range(len(s) - 1):
            p = s[i:i + 2]
            if p == "XL": t = s[:i] + "LX" + s[i + 2:]
            elif p == "RX": t = s[:i] + "XR" + s[i + 2:]
            else: continue
            if t not in seen: seen.add(t); st.append(t)
    return False
def ctCase(n):
    s = word(n, "XXLR")
    if R.random() < .5:
        t = list(s); R.shuffle(t); return [s, "".join(t)]
    return [s, word(n, "XXLR")]
check(canTransform, ct_b, lambda: ctCase(ri(1, 8)), 400)
def ctBig(n):
    # build a reachable target by moving each L left and each R right within its gap
    s = word(n, "XXXLR"); pos = [i for i, c in enumerate(s) if c != "X"]; t = ["X"] * n; prev = -1
    for k, i in enumerate(pos):
        nxt = pos[k + 1] if k + 1 < len(pos) else n
        j = ri(prev + 1, i) if s[i] == "L" else ri(i, nxt - 1)
        t[j] = s[i]; prev = j
    return [s, "".join(t)]
P(777, "canTransform", [["start", "string"], ["result", "string"]], "boolean",
"""Strings `start` and `result` consist of `'L'`, `'R'` and `'X'`. One move replaces a substring `"XL"` with `"LX"`, or a substring `"RX"` with `"XR"`. Return `true` if some sequence of moves turns `start` into `result`.

Constraints: 1 ≤ start.length = result.length ≤ 5000, both consist of 'L', 'R' and 'X'.""", canTransform,
 [["RXXLRXRXL", "XRLXXRRLX"], ["X", "L"], ["XXRXXLXXXX", "XXXXRXXLXX"], ["LX", "XL"], ["RX", "XR"]]
 + [ctCase(ri(5, 30)) for _ in range(3)] + [ctBig(30) for _ in range(2)] + [ctBig(5000), ctBig(4000), (lambda c: [c[0], c[1][::-1]])(ctBig(2000))])

# ---------------- 786 K-th Smallest Prime Fraction ----------------
PR = [p for p in range(2, 3000) if all(p % q for q in range(2, math.isqrt(p) + 1))]
def kthSmallestPrimeFraction(arr_, k):
    n = len(arr_); lo, hi = 0.0, 1.0
    while True:
        m = (lo + hi) / 2; c = 0; best = (0, 1); i = -1
        for j in range(1, n):
            while i + 1 < j and arr_[i + 1] < m * arr_[j]: i += 1
            c += i + 1
            if i >= 0 and arr_[i] * best[1] > best[0] * arr_[j]: best = (arr_[i], arr_[j])
        if c == k: return list(best)
        if c < k: lo = m
        else: hi = m
def kpf_b(arr_, k):
    f = sorted((Fraction(arr_[i], arr_[j]), i, j) for i in range(len(arr_)) for j in range(i + 1, len(arr_)))
    _, i, j = f[k - 1]; return [arr_[i], arr_[j]]
def kpfCase(n):
    a = [1] + sorted(R.sample(PR, n - 1)); return [a, ri(1, n * (n - 1) // 2)]
check(kthSmallestPrimeFraction, kpf_b, lambda: kpfCase(ri(2, 10)))
P(786, "kthSmallestPrimeFraction", [["arr", "number[]"], ["k", "number"]], "number[]",
"""`arr` is strictly increasing, starts with 1, and every other element is a prime. For every pair `i < j`, form the fraction `arr[i] / arr[j]`. Return the `k`-th smallest of these fractions as `[arr[i], arr[j]]`.

Constraints: 2 ≤ arr.length ≤ 400, arr[0] = 1, 1 < arr[i] < 3000 is prime for i > 0, 1 ≤ k ≤ n·(n - 1)/2.""", kthSmallestPrimeFraction,
 [[[1, 2, 3, 5], 3], [[1, 7], 1], [[1, 2, 3, 5, 7], 10]]
 + [kpfCase(ri(2, 30)) for _ in range(4)] + [kpfCase(400), [[1] + PR[:399], 1], [[1] + PR[:399], 399 * 400 // 2]])

# ---------------- 795 Number of Subarrays with Bounded Maximum ----------------
def numSubarrayBoundedMax(nums, left, right):
    t = 0; last_big = -1; last_ok = -1
    for i, x in enumerate(nums):
        if x > right: last_big = i
        if x >= left: last_ok = i
        t += max(0, last_ok - last_big) if last_ok > last_big else 0
    return t
def nsbm_b(nums, left, right):
    return sum(1 for i in range(len(nums)) for j in range(i, len(nums)) if left <= max(nums[i:j + 1]) <= right)
def nsbmCase(n, hi):
    a = ri(0, hi); b = ri(a, hi); return [arr(n, 0, hi), a, b]
check(numSubarrayBoundedMax, nsbm_b, lambda: nsbmCase(ri(1, 10), 8))
P(795, "numSubarrayBoundedMax", [["nums", "number[]"], ["left", "number"], ["right", "number"]], "number",
"""Count the non-empty contiguous subarrays of `nums` whose maximum element lies in `[left, right]`.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ left ≤ right ≤ 10⁹.""", numSubarrayBoundedMax,
 [[[2, 1, 4, 3], 2, 3], [[2, 9, 2, 5, 6], 2, 8], [[5, 5, 5], 6, 7], [[0], 0, 0]]
 + [nsbmCase(ri(5, 50), 20) for _ in range(3)] + [nsbmCase(1500, 10**9), [arr(3000, 0, 100), 20, 90], [[1] * 1000, 1, 1]])

# ---------------- 809 Expressive Words ----------------
def _groups(s): return [(c, len(list(g))) for c, g in __import__("itertools").groupby(s)]
def expressiveWords(s, words):
    gs = _groups(s); t = 0
    for w in words:
        gw = _groups(w)
        if len(gw) == len(gs) and all(a == c and (x == y or (x >= 3 and x > y)) for (a, x), (c, y) in zip(gs, gw)): t += 1
    return t
def ew_b(s, words):
    def can(w):
        seen = {w}; st = [w]
        while st:
            u = st.pop()
            if u == s: return True
            if len(u) >= len(s): continue
            for i, (c, ln) in enumerate(_groups(u)):
                start = sum(l for _, l in _groups(u)[:i])
                for add in range(max(1, 3 - ln), len(s) - len(u) + 1):
                    v = u[:start] + c * add + u[start:]
                    if v not in seen: seen.add(v); st.append(v)
        return False
    return sum(1 for w in words if can(w))
def ewCase(gn, wn, abc="abc"):
    gs = []
    for _ in range(gn):
        c = R.choice(abc)
        while gs and gs[-1][0] == c: c = R.choice(abc)
        gs.append((c, ri(1, 4)))
    s = "".join(c * l for c, l in gs); ws = []
    for _ in range(wn):
        if R.random() < .6: ws.append("".join(c * ri(1, l) for c, l in gs))
        else: ws.append(word(ri(1, len(s)), abc))
    return [s, ws]
check(expressiveWords, ew_b, lambda: ewCase(ri(1, 3), 4), 150)
P(809, "expressiveWords", [["s", "string"], ["words", "string[]"]], "number",
"""A *group* is a maximal run of equal adjacent letters. A word can be *stretched* by choosing a group and adding more copies of its letter, as long as the group ends up with at least 3 letters; this can be repeated on any groups. For example `"hey"` can become `"heeey"` but not `"heey"`.

Return how many strings in `words` can be stretched (zero or more times) into exactly `s`.

Constraints: 1 ≤ s.length ≤ 200, 1 ≤ words.length ≤ 100, 1 ≤ words[i].length ≤ 200, all lowercase English letters.""", expressiveWords,
 [["heeellooo", ["hello", "hi", "helo"]], ["zzzzzyyyyy", ["zzyy", "zy", "zyy"]], ["abcd", ["abc", "abcd", "aabcd"]]]
 + [ewCase(ri(1, 6), 10) for _ in range(4)] + [ewCase(50, 80, "abcdefghij"), ewCase(50, 60, "ab")])

# ---------------- 821 Shortest Distance to a Character ----------------
def shortestToChar(s, c):
    n = len(s); out = [n] * n; p = -n
    for i in range(n):
        if s[i] == c: p = i
        out[i] = i - p
    p = 2 * n
    for i in range(n - 1, -1, -1):
        if s[i] == c: p = i
        out[i] = min(out[i], p - i)
    return out
def stc_b(s, c):
    ps = [i for i, x in enumerate(s) if x == c]; return [min(abs(i - p) for p in ps) for i in range(len(s))]
def stcCase(n, abc="abc"):
    s = word(n, abc); return [s, R.choice(s)]
check(shortestToChar, stc_b, lambda: stcCase(ri(1, 10)))
P(821, "shortestToChar", [["s", "string"], ["c", "string"]], "number[]",
"""The character `c` occurs at least once in `s`. For each index `i` of `s`, find the distance `|i - j|` to the closest index `j` with `s[j] == c`. Return these distances as an array.

Constraints: 1 ≤ s.length ≤ 2000, s and c are lowercase English letters, c occurs in s.""", shortestToChar,
 [["loveleetcode", "e"], ["aaab", "b"], ["x", "x"], ["baaaab", "b"]]
 + [stcCase(ri(2, 40), "abcdefg") for _ in range(3)] + [["a" * 1999 + "z", "z"], stcCase(2000, "abcdefghijklmnopqrstuvwxyz")])

# ---------------- 825 Friends Of Appropriate Ages ----------------
def numFriendRequests(ages):
    cnt = [0] * 121
    for a in ages: cnt[a] += 1
    t = 0
    for x in range(1, 121):
        for y in range(1, 121):
            if cnt[x] and cnt[y] and not (y <= 0.5 * x + 7 or y > x or (y > 100 and x < 100)):
                t += cnt[x] * (cnt[y] - (x == y))
    return t
def nfr_b(ages):
    return sum(1 for i, x in enumerate(ages) for j, y in enumerate(ages)
               if i != j and not (y <= 0.5 * x + 7 or y > x or (y > 100 and x < 100)))
check(numFriendRequests, nfr_b, lambda: [arr(ri(1, 10), 1, 120)])
P(825, "numFriendRequests", [["ages", "number[]"]], "number",
"""Person `i` has age `ages[i]`. Person `x` sends a friend request to a different person `y` unless at least one of these holds:

- `ages[y] <= 0.5 * ages[x] + 7`
- `ages[y] > ages[x]`
- `ages[y] > 100` and `ages[x] < 100`

Requests are one-way (`x` asking `y` does not mean `y` asks `x`), and nobody asks themselves. Return the total number of requests.

Constraints: 1 ≤ ages.length ≤ 4000, 1 ≤ ages[i] ≤ 120.""", numFriendRequests,
 [[[16, 16]], [[16, 17, 18]], [[20, 30, 100, 110, 120]], [[1]], [[14, 14, 14]]]
 + [[arr(ri(2, 60), 1, 120)] for _ in range(3)] + [[arr(4000, 1, 120)], [[120] * 2000]])

# ---------------- 826 Most Profit Assigning Work ----------------
def maxProfitAssignment(difficulty, profit, worker):
    jobs = sorted(zip(difficulty, profit)); t = best = i = 0
    for w in sorted(worker):
        while i < len(jobs) and jobs[i][0] <= w: best = max(best, jobs[i][1]); i += 1
        t += best
    return t
def mpa_b(difficulty, profit, worker):
    return sum(max([p for d, p in zip(difficulty, profit) if d <= w], default=0) for w in worker)
def mpaCase(n, m, hi): return [arr(n, 1, hi), arr(n, 1, hi), arr(m, 1, hi)]
check(maxProfitAssignment, mpa_b, lambda: mpaCase(ri(1, 6), ri(1, 6), 20))
P(826, "maxProfitAssignment", [["difficulty", "number[]"], ["profit", "number[]"], ["worker", "number[]"]], "number",
"""Job `i` has difficulty `difficulty[i]` and pays `profit[i]`. Worker `j` can do only jobs with difficulty at most `worker[j]`, and does at most one job. A job may be done by any number of workers. Return the largest total pay.

Constraints: 1 ≤ difficulty.length = profit.length ≤ 1200, 1 ≤ worker.length ≤ 1200, 1 ≤ difficulty[i], profit[i], worker[j] ≤ 10⁵.""", maxProfitAssignment,
 [[[2, 4, 6, 8, 10], [10, 20, 30, 40, 50], [4, 5, 6, 7]], [[85, 47, 57], [24, 66, 99], [40, 25, 25]], [[5, 1], [1, 9], [3, 5, 1]]]
 + [mpaCase(ri(1, 40), ri(1, 40), 100) for _ in range(4)] + [mpaCase(1200, 1200, 10**5)])

# ---------------- 832 Flipping an Image ----------------
def flipAndInvertImage(image): return [[1 - x for x in reversed(r)] for r in image]
def fai_b(image):
    n = len(image); return [[1 - image[i][n - 1 - j] for j in range(n)] for i in range(n)]
check(flipAndInvertImage, fai_b, lambda: (lambda n: [grid(n, n, 0, 1)])(ri(1, 5)))
P(832, "flipAndInvertImage", [["image", "number[][]"]], "number[][]",
"""`image` is an `n x n` binary matrix. Reverse every row, then replace each 0 with 1 and each 1 with 0. Return the result.

Constraints: 1 ≤ n ≤ 20, image[i][j] is 0 or 1.""", flipAndInvertImage,
 [[[[1, 1, 0], [1, 0, 1], [0, 0, 0]]], [[[1]]], [[[1, 0], [0, 0]]]]
 + [(lambda n: [grid(n, n, 0, 1)])(ri(2, 8)) for _ in range(4)] + [[grid(20, 20, 0, 1)], [grid(20, 20, 1, 1)]])

# ---------------- 844 Backspace String Compare ----------------
def backspaceCompare(s, t):
    def ed(x):
        o = []
        for c in x:
            if c == "#":
                if o: o.pop()
            else: o.append(c)
        return o
    return ed(s) == ed(t)
def bc_b(s, t):
    def ed(x):
        while "#" in x:
            i = x.index("#"); x = x[:max(0, i - 1)] + x[i + 1:]
        return x
    return ed(s) == ed(t)
check(backspaceCompare, bc_b, lambda: [word(ri(1, 6), "ab#"), word(ri(1, 6), "ab#")], 400)
P(844, "backspaceCompare", [["s", "string"], ["t", "string"]], "boolean",
"""Type each string into an empty text editor, where `'#'` is a backspace (deleting the last character, if any). Return `true` if both end up with the same text.

Constraints: 1 ≤ s.length, t.length ≤ 5000, s and t consist of lowercase letters and '#'.""", backspaceCompare,
 [["ab#c", "ad#c"], ["a#c", "b"], ["ab##", "c#d#"], ["#", "a#"], ["xy", "xy#y"]]
 + [[word(ri(1, 12), "ab#"), word(ri(1, 12), "ab#")] for _ in range(3)]
 + [(lambda s: [s, s.replace("a#", "") + "z#"])(word(5000, "abc#")), [word(5000, "ab#"), word(5000, "ab#")]])

# ---------------- 870 Advantage Shuffle (count) ----------------
def maxAdvantage(nums1, nums2):
    a, b = sorted(nums1), sorted(nums2); j = 0
    for x in a:
        if x > b[j]: j += 1
    return j
def ma_b(nums1, nums2): return max(sum(x > y for x, y in zip(p, nums2)) for p in permutations(nums1))
check(maxAdvantage, ma_b, lambda: (lambda n: [arr(n, 0, 8), arr(n, 0, 8)])(ri(1, 6)))
P(870, "maxAdvantage", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays of equal length are given. The *advantage* of `nums1` over `nums2` is the number of indices `i` with `nums1[i] > nums2[i]`. You may reorder `nums1` (but not `nums2`). Return the largest advantage you can get.

Constraints: 1 ≤ nums1.length = nums2.length ≤ 1200, 0 ≤ nums1[i], nums2[i] ≤ 10⁹.""", maxAdvantage,
 [[[2, 7, 11, 15], [1, 10, 4, 11]], [[12, 24, 8, 32], [13, 25, 32, 11]], [[5, 5], [5, 5]], [[0], [1]]]
 + [(lambda n: [arr(n, 0, 30), arr(n, 0, 30)])(ri(2, 50)) for _ in range(3)]
 + [[arr(1200, 0, 10**9), arr(1200, 0, 10**9)], [arr(1000, 0, 100), arr(1000, 0, 100)]])

# ---------------- 876 Middle of the Linked List ----------------
def middleNode(head): return head[len(head) // 2:]
def mn_b(head):
    s = f = lnode(head)
    while f and f.next: s = s.next; f = f.next.next
    return llist(s)
check(middleNode, mn_b, lambda: [arr(ri(1, 12), 1, 100)])
P(876, "middleNode", [["head", "ListNode"]], "ListNode",
"""Return the middle node of a non-empty singly linked list (the returned node, with everything after it, is checked). If the list has two middle nodes, return the second one.

Constraints: 1 ≤ number of nodes ≤ 100, 1 ≤ Node.val ≤ 100.""", middleNode,
 [[[1, 2, 3, 4, 5]], [[1, 2, 3, 4, 5, 6]], [[9]], [[4, 8]]]
 + [[arr(ri(3, 30), 1, 100)] for _ in range(3)] + [[arr(100, 1, 100)], [arr(99, 1, 100)]])

# ---------------- 881 Boats to Save People ----------------
def numRescueBoats(people, limit):
    p = sorted(people); i, j = 0, len(p) - 1; t = 0
    while i <= j:
        if p[i] + p[j] <= limit: i += 1
        j -= 1; t += 1
    return t
def nrb_b(people, limit):
    @lru_cache(None)
    def go(m):
        if m == 0: return 0
        i = (m & -m).bit_length() - 1; r = m & ~(1 << i); best = 1 + go(r)
        for j in range(len(people)):
            if r >> j & 1 and people[i] + people[j] <= limit: best = min(best, 1 + go(r & ~(1 << j)))
        return best
    return go((1 << len(people)) - 1)
def nrbCase(n, hi):
    lim = ri(1, hi); return [arr(n, 1, lim), lim]
check(numRescueBoats, nrb_b, lambda: nrbCase(ri(1, 8), 10))
P(881, "numRescueBoats", [["people", "number[]"], ["limit", "number"]], "number",
"""Person `i` weighs `people[i]`. Each boat carries at most two people, with total weight at most `limit`. Every person weighs at most `limit`. Return the minimum number of boats needed to carry everyone.

Constraints: 1 ≤ people.length ≤ 3000, 1 ≤ people[i] ≤ limit ≤ 3·10⁴.""", numRescueBoats,
 [[[1, 2], 3], [[3, 2, 2, 1], 3], [[3, 5, 3, 4], 5], [[7], 7], [[1, 1, 1, 1], 2]]
 + [nrbCase(ri(2, 60), 50) for _ in range(3)] + [nrbCase(3000, 30000), [arr(2000, 1, 15000), 30000]])

# ---------------- 904 Fruit Into Baskets ----------------
def totalFruit(fruits):
    c = Counter(); l = best = 0
    for r, x in enumerate(fruits):
        c[x] += 1
        while len(c) > 2:
            c[fruits[l]] -= 1
            if not c[fruits[l]]: del c[fruits[l]]
            l += 1
        best = max(best, r - l + 1)
    return best
def tf_b(fruits):
    return max(j - i for i in range(len(fruits)) for j in range(i + 1, len(fruits) + 1) if len(set(fruits[i:j])) <= 2)
check(totalFruit, tf_b, lambda: [arr(ri(1, 10), 0, 4)])
P(904, "totalFruit", [["fruits", "number[]"]], "number",
"""Trees stand in a row and tree `i` bears fruit of type `fruits[i]`. You have two baskets, each holding only one type of fruit (any amount). Starting at any tree, you walk right, picking exactly one fruit from every tree, and must stop as soon as a fruit fits in neither basket. Return the most fruit you can pick.

Constraints: 1 ≤ fruits.length ≤ 5000, 0 ≤ fruits[i] < fruits.length.""", totalFruit,
 [[[1, 2, 1]], [[0, 1, 2, 2]], [[1, 2, 3, 2, 2]], [[0]], [[3, 3, 3, 1, 2, 1, 1, 2, 3, 3, 4]]]
 + [[arr(ri(5, 60), 0, 4)] for _ in range(3)] + [[arr(5000, 0, 2)], [arr(3000, 0, 2999)]])

# ---------------- 905 Sort Array By Parity ----------------
def sortArrayByParity(nums): return [x for x in nums if x % 2 == 0] + [x for x in nums if x % 2]
def sap_b(nums): return sorted(nums, key=lambda x: x % 2)
check(sortArrayByParity, sap_b, lambda: [arr(ri(1, 10), 0, 20)])
P(905, "sortArrayByParity", [["nums", "number[]"]], "number[]",
"""Rearrange `nums` so that every even number comes before every odd number. To make the answer unique, keep the even numbers in their original relative order, and the odd numbers too. Return the rearranged array.

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 5000.""", sortArrayByParity,
 [[[3, 1, 2, 4]], [[0]], [[7, 5, 3]], [[2, 4, 6, 1]]]
 + [[arr(ri(2, 40), 0, 50)] for _ in range(3)] + [[arr(2000, 0, 5000)]])

# ---------------- 917 Reverse Only Letters ----------------
def reverseOnlyLetters(s):
    a = list(s); i, j = 0, len(a) - 1
    while i < j:
        if not a[i].isalpha(): i += 1
        elif not a[j].isalpha(): j -= 1
        else: a[i], a[j] = a[j], a[i]; i += 1; j -= 1
    return "".join(a)
def rol_b(s):
    L = [c for c in s if c.isalpha()]; return "".join(L.pop() if c.isalpha() else c for c in s)
PRT = "abcXYZ-=!7_ "
check(reverseOnlyLetters, rol_b, lambda: [word(ri(1, 10), PRT)])
P(917, "reverseOnlyLetters", [["s", "string"]], "string",
"""Reverse the order of the English letters (`a`-`z`, `A`-`Z`) in `s`, leaving every other character where it is. Return the new string.

Constraints: 1 ≤ s.length ≤ 100, s consists of printable ASCII characters with codes 33 to 122.""", reverseOnlyLetters,
 [["ab-cd"], ["a-bC-dEf-ghIj"], ["7_28]"], ["Test1ng-Leet=code-Q!"], ["z"]]
 + [[word(ri(5, 40), "abcXYZ-=!7_?") ] for _ in range(3)] + [[word(100, "abcdefXYZ-=!7_?[]")]])

# ---------------- 922 Sort Array By Parity II ----------------
def sortArrayByParityII(nums):
    ev = [x for x in nums if x % 2 == 0]; od = [x for x in nums if x % 2]
    out = []
    for a, b in zip(ev, od): out += [a, b]
    return out
def sap2_b(nums):
    n = len(nums); out = [None] * n; e, o = 0, 1
    for x in nums:
        if x % 2: out[o] = x; o += 2
        else: out[e] = x; e += 2
    return out
def sap2Case(h, hi):
    a = [2 * ri(0, hi // 2) for _ in range(h)] + [2 * ri(0, (hi - 1) // 2) + 1 for _ in range(h)]; R.shuffle(a); return [a]
check(sortArrayByParityII, sap2_b, lambda: sap2Case(ri(1, 5), 20))
P(922, "sortArrayByParityII", [["nums", "number[]"]], "number[]",
"""Half the numbers in `nums` are even and half are odd. Rearrange them so that even numbers sit at even indices and odd numbers at odd indices. To make the answer unique, the even numbers must keep their original relative order, and so must the odd numbers. Return the rearranged array.

Constraints: 2 ≤ nums.length ≤ 2000, nums.length is even, 0 ≤ nums[i] ≤ 1000, exactly half of nums is even.""", sortArrayByParityII,
 [[[4, 2, 5, 7]], [[2, 3]], [[1, 3, 8, 6]]]
 + [sap2Case(ri(2, 20), 100) for _ in range(4)] + [sap2Case(1000, 1000)])

# ---------------- 923 3Sum With Multiplicity ----------------
def threeSumMulti(arr_, target):
    c = [0] * 101
    for x in arr_: c[x] += 1
    t = 0
    for x in range(101):
        for y in range(x, 101):
            z = target - x - y
            if z < y or z > 100: continue
            if x == y == z: t += c[x] * (c[x] - 1) * (c[x] - 2) // 6
            elif x == y: t += c[x] * (c[x] - 1) // 2 * c[z]
            elif y == z: t += c[x] * c[y] * (c[y] - 1) // 2
            else: t += c[x] * c[y] * c[z]
    return t % MOD
def tsm_b(arr_, target): return sum(1 for t in combinations(arr_, 3) if sum(t) == target) % MOD
check(threeSumMulti, tsm_b, lambda: [arr(ri(3, 10), 0, 6), ri(0, 18)])
P(923, "threeSumMulti", [["arr", "number[]"], ["target", "number"]], "number",
"""Count the triples of indices `i < j < k` with `arr[i] + arr[j] + arr[k] == target`. Return the count modulo 10⁹ + 7.

Constraints: 3 ≤ arr.length ≤ 3000, 0 ≤ arr[i] ≤ 100, 0 ≤ target ≤ 300.""", threeSumMulti,
 [[[1, 1, 2, 2, 3, 3, 4, 4, 5, 5], 8], [[1, 1, 2, 2, 2, 2], 5], [[2, 1, 3], 6], [[0, 0, 0], 1]]
 + [[arr(ri(3, 60), 0, 20), ri(0, 60)] for _ in range(3)] + [[arr(3000, 0, 100), 150], [[0] * 3000, 0], [arr(3000, 0, 2), 3]])

# ---------------- 925 Long Pressed Name ----------------
def isLongPressedName(name, typed):
    a, b = _groups(name), _groups(typed)
    return len(a) == len(b) and all(c == d and x <= y for (c, x), (d, y) in zip(a, b))
def lpn_b(name, typed):
    @lru_cache(None)
    def go(i, j):
        if j == len(typed): return i == len(name)
        if i < len(name) and name[i] == typed[j] and go(i + 1, j + 1): return True
        return i > 0 and typed[j] == name[i - 1] and go(i, j + 1)
    return go(0, 0)
def lpnCase(n, abc="abc"):
    s = word(n, abc)
    if R.random() < .6: return [s, "".join(c * ri(1, 3) for c in s)]
    return [s, word(ri(n, 2 * n), abc)]
check(isLongPressedName, lpn_b, lambda: lpnCase(ri(1, 5), "ab"), 400)
P(925, "isLongPressedName", [["name", "string"], ["typed", "string"]], "boolean",
"""A friend typed `name` on a keyboard where a key sometimes gets held down, so a character may come out one or more times instead of once. Return `true` if `typed` could be what came out when typing `name`.

Constraints: 1 ≤ name.length, typed.length ≤ 1000, both consist of lowercase English letters.""", isLongPressedName,
 [["alex", "aaleex"], ["saeed", "ssaaedd"], ["leelee", "lleeelee"], ["a", "b"], ["ab", "abb"], ["abc", "ab"]]
 + [lpnCase(ri(3, 20)) for _ in range(3)] + [lpnCase(400, "ab"), lpnCase(1000, "xyz"), ["a" * 999 + "b", "a" * 999 + "c"]])

# ---------------- 942 DI String Match (lexicographically smallest) ----------------
def diStringMatch(s):
    n = len(s); p = list(range(n + 1)); i = 0
    while i < n:
        if s[i] == "D":
            j = i
            while j < n and s[j] == "D": j += 1
            p[i:j + 1] = p[i:j + 1][::-1]; i = j
        else: i += 1
    return p
def dsm_b(s):
    for p in permutations(range(len(s) + 1)):
        if all((p[i] < p[i + 1]) == (c == "I") for i, c in enumerate(s)): return list(p)
check(diStringMatch, dsm_b, lambda: [word(ri(1, 6), "ID")])
P(942, "diStringMatch", [["s", "string"]], "number[]",
"""`s` has length `n` and consists of `'I'` and `'D'`. Find a permutation `perm` of the integers 0 to `n` such that `perm[i] < perm[i + 1]` whenever `s[i] == 'I'`, and `perm[i] > perm[i + 1]` whenever `s[i] == 'D'`. Several permutations may work; return the lexicographically smallest one.

Constraints: 1 ≤ s.length ≤ 2000, s[i] is 'I' or 'D'.""", diStringMatch,
 [["IDID"], ["III"], ["DDI"], ["D"], ["IDDDI"]]
 + [[word(ri(5, 30), "ID")] for _ in range(3)] + [[word(2000, "ID")], ["D" * 1000], [word(1000, "IDDD")]])

# ---------------- 948 Bag of Tokens ----------------
def bagOfTokensScore(tokens, power):
    t = sorted(tokens); i, j = 0, len(t) - 1; s = best = 0
    while i <= j:
        if power >= t[i]: power -= t[i]; i += 1; s += 1; best = max(best, s)
        elif s > 0 and i < j: power += t[j]; j -= 1; s -= 1
        else: break
    return best
def bts_b(tokens, power):
    n = len(tokens); best = 0; seen = set(); st = [(0, power, 0)]
    while st:
        m, p, s = st.pop()
        if (m, p, s) in seen: continue
        seen.add((m, p, s)); best = max(best, s)
        for i in range(n):
            if not m >> i & 1:
                if p >= tokens[i]: st.append((m | 1 << i, p - tokens[i], s + 1))
                if s >= 1: st.append((m | 1 << i, p + tokens[i], s - 1))
    return best
check(bagOfTokensScore, bts_b, lambda: [arr(ri(0, 6), 1, 20), ri(0, 25)], 150)
P(948, "bagOfTokensScore", [["tokens", "number[]"], ["power", "number"]], "number",
"""You start with `power` and a score of 0. Each token `tokens[i]` can be played at most once, in either of two ways:

- Face up: if your power is at least `tokens[i]`, lose `tokens[i]` power and gain 1 score.
- Face down: if your score is at least 1, gain `tokens[i]` power and lose 1 score.

You may play tokens in any order and need not play them all. Return the largest score you can reach at any point.

Constraints: 0 ≤ tokens.length ≤ 1000, 0 ≤ tokens[i], power < 10⁴.""", bagOfTokensScore,
 [[[100], 50], [[200, 100], 150], [[100, 200, 300, 400], 200], [[], 5], [[5, 5, 5], 0]]
 + [[arr(ri(1, 50), 0, 100), ri(0, 100)] for _ in range(3)] + [[arr(1000, 0, 9999), 3000], [arr(1000, 0, 9999), 0]])

# ---------------- 962 Maximum Width Ramp ----------------
def maxWidthRamp(nums):
    st = []
    for i, x in enumerate(nums):
        if not st or nums[st[-1]] > x: st.append(i)
    best = 0
    for j in range(len(nums) - 1, -1, -1):
        while st and nums[st[-1]] <= nums[j]: best = max(best, j - st.pop())
    return best
def mwr_b(nums): return max((j - i for i in range(len(nums)) for j in range(i, len(nums)) if nums[i] <= nums[j]), default=0)
check(maxWidthRamp, mwr_b, lambda: [arr(ri(2, 10), 0, 10)])
P(962, "maxWidthRamp", [["nums", "number[]"]], "number",
"""A *ramp* is a pair of indices `i < j` with `nums[i] <= nums[j]`; its width is `j - i`. Return the largest width of a ramp in `nums`, or 0 if there is none.

Constraints: 2 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 5·10⁴.""", maxWidthRamp,
 [[[6, 0, 8, 2, 1, 5]], [[9, 8, 1, 0, 1, 9, 4, 0, 4, 1]], [[5, 4, 3, 2]], [[1, 1]]]
 + [[arr(ri(2, 60), 0, 50)] for _ in range(3)] + [[list(range(3000, 0, -1))], [arr(2500, 0, 50000)]])

# ---------------- 977 Squares of a Sorted Array ----------------
def sortedSquares(nums):
    n = len(nums); out = [0] * n; i, j = 0, n - 1
    for k in range(n - 1, -1, -1):
        if abs(nums[i]) > abs(nums[j]): out[k] = nums[i] ** 2; i += 1
        else: out[k] = nums[j] ** 2; j -= 1
    return out
check(sortedSquares, lambda a: sorted(x * x for x in a), lambda: [srt(ri(1, 10), -10, 10)])
P(977, "sortedSquares", [["nums", "number[]"]], "number[]",
"""`nums` is sorted in non-decreasing order. Return the squares of its elements, also sorted in non-decreasing order. Aim for O(n) time.

Constraints: 1 ≤ nums.length ≤ 1200, -10⁴ ≤ nums[i] ≤ 10⁴, nums is sorted.""", sortedSquares,
 [[[-4, -1, 0, 3, 10]], [[-7, -3, 2, 3, 11]], [[-5, -5]], [[0]]]
 + [[srt(ri(2, 40), -50, 50)] for _ in range(3)] + [[srt(1200, -10**4, 10**4)], [list(range(-600, 0))]])

dump(__file__)

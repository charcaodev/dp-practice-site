from pk import *
from bisect import insort, bisect_left
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 220 Contains Duplicate III ----------------
def containsNearbyAlmostDuplicate(nums, indexDiff, valueDiff):
    w = valueDiff + 1; b = {}
    for i, x in enumerate(nums):
        k = x // w
        if k in b: return True
        if k - 1 in b and x - b[k - 1] <= valueDiff: return True
        if k + 1 in b and b[k + 1] - x <= valueDiff: return True
        b[k] = x
        if i >= indexDiff: del b[nums[i - indexDiff] // w]
    return False
def cnad_b(nums, indexDiff, valueDiff):
    n = len(nums)
    return any(abs(nums[i] - nums[j]) <= valueDiff for i in range(n) for j in range(i + 1, min(n, i + indexDiff + 1)))
check(containsNearbyAlmostDuplicate, cnad_b, lambda: (lambda n: [arr(n, -20, 20), ri(1, n), ri(0, 4)])(ri(2, 10)), 400)
P(220, "containsNearbyAlmostDuplicate", [["nums", "number[]"], ["indexDiff", "number"], ["valueDiff", "number"]], "boolean",
"""Return `true` if there are two different indices `i` and `j` with `|i - j| ≤ indexDiff` and `|nums[i] - nums[j]| ≤ valueDiff`, and `false` otherwise.

Constraints: 2 ≤ nums.length ≤ 1500, -10⁹ ≤ nums[i] ≤ 10⁹, 1 ≤ indexDiff ≤ nums.length, 0 ≤ valueDiff ≤ 10⁹.""", containsNearbyAlmostDuplicate,
 [[[4, 9, 1, 6], 2, 2], [[10, 20, 30, 40], 3, 5], [[3, -3, 8, 3], 3, 0], [[5, 5], 1, 0], [[1, 100], 1, 98],
  [[-1000000000, 1000000000], 2, 1000000000], [[-1000000000, 1000000000], 1, 2000000000 - 1000000000]]
 + [(lambda n: [arr(n, -50, 50), ri(1, 5), ri(0, 3)])(ri(2, 30)) for _ in range(4)]
 + [[R.sample(range(-10**8, 10**8, 1000), 1500), 50, 999], [R.sample(range(-10**8, 10**8, 1000), 1500), 1500, 1000]])

# ---------------- 234 Palindrome Linked List ----------------
def isPalindrome(head):
    return head == head[::-1]
P(234, "isPalindrome", [["head", "ListNode"]], "boolean",
"""Given the head of a singly linked list, return `true` if its values read the same forwards and backwards.

Try to do it in O(n) time and O(1) extra space.

Constraints: 1 ≤ number of nodes ≤ 10⁴, 0 ≤ Node.val ≤ 9.""", isPalindrome,
 [[[1, 2, 3, 2, 1]], [[1, 2]], [[4, 4]], [[7]], [[1, 2, 1, 1]], [[1, 0, 0, 1]]]
 + [(lambda a: [a + a[::-1]])(arr(ri(1, 20), 0, 2)) for _ in range(2)] + [[arr(ri(2, 20), 0, 1)] for _ in range(2)]
 + [(lambda a: [a + [5] + a[::-1]])(arr(4999, 0, 9))])

# ---------------- 239 Sliding Window Maximum ----------------
def maxSlidingWindow(nums, k):
    dq, out = deque(), []
    for i, x in enumerate(nums):
        while dq and nums[dq[-1]] <= x: dq.pop()
        dq.append(i)
        if dq[0] <= i - k: dq.popleft()
        if i >= k - 1: out.append(nums[dq[0]])
    return out
def msw_b(nums, k): return [max(nums[i:i + k]) for i in range(len(nums) - k + 1)]
check(maxSlidingWindow, msw_b, lambda: (lambda n: [arr(n, -5, 5), ri(1, n)])(ri(1, 12)))
P(239, "maxSlidingWindow", [["nums", "number[]"], ["k", "number"]], "number[]",
"""A window of size `k` slides over `nums` from left to right, one position at a time. Return the maximum of each window, in order (there are `nums.length - k + 1` of them).

Constraints: 1 ≤ k ≤ nums.length ≤ 1800, -10⁴ ≤ nums[i] ≤ 10⁴.""", maxSlidingWindow,
 [[[2, -1, 4, 3, 0, 5, 1], 3], [[9], 1], [[1, 2, 3, 4], 4], [[5, 4, 3, 2, 1], 2], [[3, 3, 3], 1]]
 + [(lambda n: [arr(n, -20, 20), ri(1, n)])(ri(1, 40)) for _ in range(3)]
 + [[arr(1800, -10**4, 10**4), 500], [list(range(1800, 0, -1)), 900]])

# ---------------- 244 Shortest Word Distance II ----------------
def shortestWordDistance(wordsDict, queries):
    pos = defaultdict(list)
    for i, w in enumerate(wordsDict): pos[w].append(i)
    out = []
    for a, b in queries:
        A, B = pos[a], pos[b]; i = j = 0; best = 10**9
        while i < len(A) and j < len(B):
            best = min(best, abs(A[i] - B[j]))
            if A[i] < B[j]: i += 1
            else: j += 1
        out.append(best)
    return out
def swd_b(wordsDict, queries):
    return [min(abs(i - j) for i, x in enumerate(wordsDict) for j, y in enumerate(wordsDict) if x == a and y == b) for a, b in queries]
WD = ["red", "blue", "green", "gold", "pink", "teal", "gray", "lime"]
def swdCase(n, m, k):
    d = [R.choice(WD[:k]) for _ in range(n)]; u = sorted(set(d))
    while len(u) < 2: d = [R.choice(WD[:k]) for _ in range(n)]; u = sorted(set(d))
    return [d, [R.sample(u, 2) for _ in range(m)]]
check(shortestWordDistance, swd_b, lambda: swdCase(ri(2, 10), 4, ri(2, 5)))
P(244, "shortestWordDistance", [["wordsDict", "string[]"], ["queries", "string[][]"]], "number[]",
"""You get a list of words `wordsDict` once, and then many queries. Each query `[word1, word2]` asks for the smallest `|i - j|` such that `wordsDict[i] = word1` and `wordsDict[j] = word2`. Return the answers in query order.

The two words of a query are different and both appear in `wordsDict`. Preprocess the list so that many queries are cheap.

Constraints: 2 ≤ wordsDict.length ≤ 2000, 1 ≤ queries.length ≤ 500, words are lowercase.""", shortestWordDistance,
 [[["red", "blue", "gold", "red", "green"], [["red", "green"], ["blue", "gold"], ["green", "blue"]]],
  [["a", "b"], [["a", "b"], ["b", "a"]]], [["x", "y", "y", "y", "x"], [["x", "y"]]]]
 + [swdCase(ri(2, 30), ri(1, 10), ri(2, 8)) for _ in range(4)] + [swdCase(2000, 500, 8), swdCase(800, 200, 3)])

# ---------------- 246 Strobogrammatic Number ----------------
def isStrobogrammatic(num):
    m = {"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}
    return all(c in m for c in num) and "".join(m[c] for c in reversed(num)) == num
P(246, "isStrobogrammatic", [["num", "string"]], "boolean",
"""A number is strobogrammatic if it looks the same after being rotated 180 degrees (turned upside down). Under rotation, `0`, `1` and `8` stay the same, `6` and `9` turn into each other, and the other digits become unreadable. Given a number as a string, return whether it is strobogrammatic.

Constraints: 1 ≤ num.length ≤ 50, num consists of digits and has no leading zeros unless it is "0".""", isStrobogrammatic,
 [["69"], ["818"], ["692"], ["0"], ["2"], ["6"], ["88"], ["9006"], ["6009"], ["1691"], ["1961"], ["101"], ["16891"], ["689"],
  (lambda h: [h + "".join({"0": "0", "1": "1", "6": "9", "8": "8", "9": "6"}[c] for c in reversed(h))])("6" + "".join(R.choice("01869") for _ in range(24))), ["1" + "".join(R.choice("01869") for _ in range(20)) + "1"]])

# ---------------- 251 Flatten 2D Vector ----------------
def vector2D(vec, ops):
    flat = [x for row in vec for x in row]; p = 0; out = []
    for op in ops:
        if op == "next": out.append(flat[p]); p += 1
        else: out.append(1 if p < len(flat) else 0)
    return out
def v2dCase(r, m):
    vec = [arr(ri(0, 3), -50, 50) for _ in range(r)]; tot = sum(map(len, vec)); ops = []; used = 0
    for _ in range(m):
        if used < tot and R.random() < .6: ops.append("next"); used += 1
        else: ops.append("hasNext")
    return [vec, ops]
P(251, "vector2D", [["vec", "number[][]"], ["ops", "string[]"]], "number[]",
"""Build an iterator over a 2D array `vec` that yields its elements row by row, left to right (some rows may be empty). Then run the operations in `ops`:

- `"next"`: output the next element and advance. It is only called when an element remains.
- `"hasNext"`: output `1` if an element remains, `0` otherwise.

Return the outputs in order. Do not copy `vec` into a flat list; keep two indices instead.

Constraints: 0 ≤ vec.length ≤ 200, 0 ≤ vec[i].length ≤ 3, -500 ≤ vec[i][j] ≤ 500, 1 ≤ ops.length ≤ 1000.""", vector2D,
 [[[[1, 2], [3], [4]], ["next", "next", "next", "hasNext", "hasNext", "next", "hasNext"]],
  [[[], [5], [], []], ["hasNext", "next", "hasNext"]], [[], ["hasNext"]], [[[], []], ["hasNext", "hasNext"]]]
 + [v2dCase(ri(0, 8), ri(1, 15)) for _ in range(4)] + [v2dCase(200, 1000)])

# ---------------- 259 3Sum Smaller ----------------
def threeSumSmaller(nums, target):
    a = sorted(nums); n = len(a); c = 0
    for i in range(n - 2):
        j, k = i + 1, n - 1
        while j < k:
            if a[i] + a[j] + a[k] < target: c += k - j; j += 1
            else: k -= 1
    return c
def tss_b(nums, target): return sum(1 for t in combinations(nums, 3) if sum(t) < target)
check(threeSumSmaller, tss_b, lambda: [arr(ri(0, 9), -6, 6), ri(-10, 10)])
P(259, "threeSumSmaller", [["nums", "number[]"], ["target", "number"]], "number",
"""Count the index triples `i < j < k` with `nums[i] + nums[j] + nums[k] < target`.

Constraints: 0 ≤ nums.length ≤ 1500, -100 ≤ nums[i] ≤ 100, -100 ≤ target ≤ 100.""", threeSumSmaller,
 [[[-3, 0, 2, 4], 3], [[], 0], [[1, 1, 1], 3], [[1, 1, 1], 4], [[5], 10]]
 + [[arr(ri(3, 40), -100, 100), ri(-100, 100)] for _ in range(3)] + [[arr(1500, -100, 100), ri(-100, 100)], [arr(1500, -100, 100), 100]])

# ---------------- 283 Move Zeroes ----------------
def moveZeroes(nums):
    nz = [x for x in nums if x != 0]
    return nz + [0] * (len(nums) - len(nz))
P(283, "moveZeroes", [["nums", "number[]"]], "number[]",
"""Move every `0` in `nums` to the end while keeping the non-zero elements in their original relative order. Do it in place without copying the array, then return `nums`.

Constraints: 1 ≤ nums.length ≤ 2000, -2³¹ ≤ nums[i] ≤ 2³¹ - 1.""", moveZeroes,
 [[[0, 4, 0, 2, 7]], [[0]], [[3, 1]], [[0, 0, 0, 5]], [[-2147483648, 0, 2147483647]]]
 + [[[R.choice([0, 0, ri(-9, 9)]) for _ in range(ri(1, 20))]] for _ in range(3)] + [[[R.choice([0, ri(-10**9, 10**9)]) for _ in range(2000)]]])

# ---------------- 287 Find the Duplicate Number ----------------
def findDuplicate(nums):
    s = f = nums[0]
    while True:
        s = nums[s]; f = nums[nums[f]]
        if s == f: break
    s = nums[0]
    while s != f: s = nums[s]; f = nums[f]
    return s
def fd_b(nums): return Counter(nums).most_common(1)[0][0]
def fdCase(n):
    d = ri(1, n); rest = [x for x in range(1, n + 1) if x != d]; R.shuffle(rest)
    keep = rest[:ri(0, n - 1)]; a = keep + [d] * (n + 1 - len(keep)); R.shuffle(a); return [a]
check(findDuplicate, fd_b, lambda: fdCase(ri(1, 10)))
P(287, "findDuplicate", [["nums", "number[]"]], "number",
"""`nums` has `n + 1` integers, each between `1` and `n`. Exactly one value appears more than once (it may appear many times); return it.

Do not modify `nums`, and use only O(1) extra space.

Constraints: 1 ≤ n ≤ 3000, nums.length = n + 1, 1 ≤ nums[i] ≤ n.""", findDuplicate,
 [[[1, 4, 2, 3, 4]], [[2, 2, 2]], [[3, 1, 3, 2]], [[1, 1]]] + [fdCase(ri(2, 30)) for _ in range(4)] + [fdCase(3000), fdCase(3000)])

# ---------------- 295 Find Median from Data Stream ----------------
def medianFinder(ops, args):
    lo, hi, out = [], [], []
    for op, a in zip(ops, args):
        if op == "addNum":
            heapq.heappush(lo, -a[0]); heapq.heappush(hi, -heapq.heappop(lo))
            if len(hi) > len(lo): heapq.heappush(lo, -heapq.heappop(hi))
        elif op == "findMedian":
            out.append(float(-lo[0]) if len(lo) > len(hi) else (-lo[0] + hi[0]) / 2)
    return out
def mf_b(ops, args):
    a, out = [], []
    for op, x in zip(ops, args):
        if op == "addNum": a.append(x[0])
        elif op == "findMedian":
            s = sorted(a); n = len(s); out.append(float(s[n // 2]) if n % 2 else (s[n // 2 - 1] + s[n // 2]) / 2)
    return out
def mfCase(m, lo=-20, hi=20):
    ops, args, n = ["MedianFinder"], [[]], 0
    for _ in range(m):
        if n == 0 or R.random() < .6: ops.append("addNum"); args.append([ri(lo, hi)]); n += 1
        else: ops.append("findMedian"); args.append([])
    return [ops, args]
check(medianFinder, mf_b, lambda: mfCase(ri(1, 20)))
P(295, "medianFinder", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Keep the median of a growing stream of integers. `ops[0]` is `"MedianFinder"` (start with an empty stream); then each operation uses its argument list in `args` at the same index:

- `"addNum"` with `[num]`: add `num` to the stream.
- `"findMedian"` with `[]`: output the median of all numbers added so far. With an even count, the median is the mean of the two middle values. It is only called when the stream is not empty.

Return the outputs of the `findMedian` calls in order. Aim for O(log n) per `addNum` and O(1) per `findMedian`.

Constraints: 1 ≤ ops.length ≤ 1200, -10⁵ ≤ num ≤ 10⁵.""", medianFinder,
 [[["MedianFinder", "addNum", "findMedian", "addNum", "findMedian", "addNum", "findMedian"], [[], [5], [], [1], [], [3], []]],
  [["MedianFinder", "addNum", "addNum", "addNum", "addNum", "findMedian"], [[], [-4], [10], [10], [2], []]],
  [["MedianFinder", "addNum", "findMedian"], [[], [0], []]]]
 + [mfCase(ri(5, 40)) for _ in range(4)] + [mfCase(1199, -10**5, 10**5)], cmp="float")

# ---------------- 321 Create Maximum Number ----------------
def maxNumber(nums1, nums2, k):
    def pick(a, t):
        st, drop = [], len(a) - t
        for x in a:
            while drop and st and st[-1] < x: st.pop(); drop -= 1
            st.append(x)
        return st[:t]
    def merge(a, b):
        out = []
        while a or b:
            if a > b: out.append(a.pop(0))
            else: out.append(b.pop(0))
        return out
    best = []
    for i in range(max(0, k - len(nums2)), min(k, len(nums1)) + 1):
        best = max(best, merge(pick(nums1, i), pick(nums2, k - i)))
    return best
def mn_b(nums1, nums2, k):
    best = []
    m, n = len(nums1), len(nums2)
    for i in range(0, min(k, m) + 1):
        if k - i > n: continue
        for A in combinations(nums1, i):
            for B in combinations(nums2, k - i):
                # all interleavings
                @lru_cache(None)
                def go(p, q):
                    if p == len(A) and q == len(B): return ()
                    r = []
                    if p < len(A): r.append((A[p],) + go(p + 1, q))
                    if q < len(B): r.append((B[q],) + go(p, q + 1))
                    return max(r)
                best = max(best, list(go(0, 0)))
    return best
def mnCase(m, n):
    return [arr(m, 0, 9), arr(n, 0, 9), ri(1, m + n)] if m + n else None
check(maxNumber, mn_b, lambda: (lambda m: mnCase(m, ri(1 if m == 0 else 0, 5)))(ri(0, 5)), 150)
P(321, "maxNumber", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number[]",
"""`nums1` and `nums2` are the digits of two numbers. Build the largest possible number of exactly `k` digits by choosing digits from both arrays, keeping the relative order of the digits taken from the same array. Return its digits as an array.

Constraints: 0 ≤ nums1.length, nums2.length ≤ 150, 1 ≤ k ≤ nums1.length + nums2.length, 0 ≤ nums[i] ≤ 9.""", maxNumber,
 [[[4, 7, 1, 5], [9, 2, 6, 3, 1], 5], [[6, 8], [6, 3, 9], 5], [[3, 9], [8, 9], 3], [[], [1, 0, 2], 2], [[0, 0], [0], 3], [[5], [], 1]]
 + [mnCase(ri(1, 10), ri(1, 10)) for _ in range(3)] + [mnCase(150, 150) for _ in range(1)] + [[arr(150, 7, 9), arr(150, 7, 9), 160]])

# ---------------- 340 Longest Substring with At Most K Distinct Characters ----------------
def lengthOfLongestSubstringKDistinct(s, k):
    c = Counter(); l = best = 0
    for r, ch in enumerate(s):
        c[ch] += 1
        while len(c) > k:
            c[s[l]] -= 1
            if not c[s[l]]: del c[s[l]]
            l += 1
        best = max(best, r - l + 1)
    return best
def lsk_b(s, k):
    return max([j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if len(set(s[i:j])) <= k], default=0)
check(lengthOfLongestSubstringKDistinct, lsk_b, lambda: [word(ri(1, 12), "abcd"), ri(0, 4)])
P(340, "lengthOfLongestSubstringKDistinct", [["s", "string"], ["k", "number"]], "number",
"""Return the length of the longest substring of `s` that contains at most `k` distinct characters.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, 0 ≤ k ≤ 50, s consists of lowercase English letters.""", lengthOfLongestSubstringKDistinct,
 [["abaccb", 2], ["zz", 1], ["xyz", 0], ["abc", 5], ["a", 1]]
 + [[word(ri(1, 40), "abcde"), ri(0, 5)] for _ in range(4)] + [[word(15000, AZ[:8]), 4], [word(15000, AZ), 20]])

# ---------------- 344 Reverse String ----------------
def reverseString(s): return s[::-1]
P(344, "reverseString", [["s", "string[]"]], "string[]",
"""`s` is an array of single characters. Reverse it in place using O(1) extra memory, then return `s`.

Constraints: 1 ≤ s.length ≤ 3500, each s[i] is a printable ASCII character.""", reverseString,
 [[list("stack")], [list("ab")], [list("x")], [list("Race car!")], [list("aaaa")]]
 + [[list(word(ri(1, 30), "abcXYZ019 .,"))] for _ in range(3)] + [[list(word(3500, AZ))]])

# ---------------- 345 Reverse Vowels of a String ----------------
def reverseVowels(s):
    a = list(s); i, j = 0, len(a) - 1; V = set("aeiouAEIOU")
    while i < j:
        if a[i] not in V: i += 1
        elif a[j] not in V: j -= 1
        else: a[i], a[j] = a[j], a[i]; i += 1; j -= 1
    return "".join(a)
def rv_b(s):
    v = [c for c in s if c in "aeiouAEIOU"]
    return "".join(v.pop() if c in "aeiouAEIOU" else c for c in s)
check(reverseVowels, rv_b, lambda: [word(ri(1, 12), "aeIOUbcXyz ")])
P(345, "reverseVowels", [["s", "string"]], "string",
"""Reverse the order of the vowels in `s` and leave every other character where it is. Vowels are `a`, `e`, `i`, `o`, `u` in lower or upper case.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, s consists of printable ASCII characters.""", reverseVowels,
 [["programming"], ["Audio"], ["xyz"], ["a"], ["aA"], ["hello world"]]
 + [[word(ri(1, 40), "aeiouAEIbcdXYZ .!")] for _ in range(3)] + [[word(15000, "aeiouAEIOUbcdfgh ")]])

# ---------------- 349 / 350 Intersection of Two Arrays ----------------
def intersection(nums1, nums2): return sorted(set(nums1) & set(nums2))
P(349, "intersection", [["nums1", "number[]"], ["nums2", "number[]"]], "number[]",
"""Return the values that appear in both `nums1` and `nums2`. Each value appears once in the result; any order is accepted.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 0 ≤ nums[i] ≤ 1000.""", intersection,
 [[[3, 1, 3, 5], [5, 3, 3]], [[1, 2], [3, 4]], [[7, 7, 7], [7]], [[0], [0, 0]]]
 + [[arr(ri(1, 20), 0, 15), arr(ri(1, 20), 0, 15)] for _ in range(3)] + [[arr(1000, 0, 1000), arr(1000, 0, 1000)]], cmp="sorted")

def intersect(nums1, nums2): return sorted((Counter(nums1) & Counter(nums2)).elements())
P(350, "intersect", [["nums1", "number[]"], ["nums2", "number[]"]], "number[]",
"""Return the intersection of `nums1` and `nums2` counting multiplicity: each value appears in the result as many times as it appears in both arrays (the smaller of its two counts). Any order is accepted.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 0 ≤ nums[i] ≤ 1000.""", intersect,
 [[[3, 1, 3, 5], [5, 3, 3]], [[2, 2, 2, 1], [2, 2]], [[1, 2], [3, 4]], [[0], [0, 0]]]
 + [[arr(ri(1, 20), 0, 8), arr(ri(1, 20), 0, 8)] for _ in range(3)] + [[arr(1000, 0, 100), arr(1000, 0, 100)]], cmp="sorted")

# ---------------- 360 Sort Transformed Array ----------------
def sortTransformedArray(nums, a, b, c):
    f = lambda x: a * x * x + b * x + c
    n = len(nums); i, j = 0, n - 1; out = [0] * n
    if a >= 0:
        p = n - 1
        while i <= j:
            if f(nums[i]) >= f(nums[j]): out[p] = f(nums[i]); i += 1
            else: out[p] = f(nums[j]); j -= 1
            p -= 1
    else:
        p = 0
        while i <= j:
            if f(nums[i]) <= f(nums[j]): out[p] = f(nums[i]); i += 1
            else: out[p] = f(nums[j]); j -= 1
            p += 1
    return out
def sta_b(nums, a, b, c): return sorted(a * x * x + b * x + c for x in nums)
check(sortTransformedArray, sta_b, lambda: [sorted(arr(ri(1, 10), -10, 10)), ri(-3, 3), ri(-5, 5), ri(-5, 5)], 400)
P(360, "sortTransformedArray", [["nums", "number[]"], ["a", "number"], ["b", "number"], ["c", "number"]], "number[]",
"""`nums` is sorted in non-decreasing order. Apply `f(x) = a·x² + b·x + c` to every element and return the results sorted in non-decreasing order. Aim for O(n) time.

Constraints: 1 ≤ nums.length ≤ 1200, -100 ≤ nums[i], a, b, c ≤ 100, nums is sorted.""", sortTransformedArray,
 [[[-3, -1, 0, 2, 5], 1, 2, -1], [[-3, -1, 0, 2, 5], -2, 0, 4], [[1, 2, 3], 0, -3, 0], [[4], 5, 5, 5], [[-2, -2, 2], 0, 0, 7]]
 + [[sorted(arr(ri(1, 30), -100, 100)), ri(-100, 100), ri(-100, 100), ri(-100, 100)] for _ in range(4)]
 + [[sorted(arr(1200, -100, 100)), 3, -50, 9], [sorted(arr(1200, -100, 100)), -7, 100, -100]])

# ---------------- 395 Longest Substring with At Least K Repeating Characters ----------------
def longestSubstring(s, k):
    best = 0
    for t in range(1, len(set(s)) + 1):
        c = Counter(); l = good = 0
        for r, ch in enumerate(s):
            c[ch] += 1
            if c[ch] == k: good += 1
            while len(c) > t:
                d = s[l]
                if c[d] == k: good -= 1
                c[d] -= 1
                if not c[d]: del c[d]
                l += 1
            if good == len(c) == t: best = max(best, r - l + 1)
    return best
def ls_b(s, k):
    return max([j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if min(Counter(s[i:j]).values()) >= k], default=0)
check(longestSubstring, ls_b, lambda: [word(ri(1, 12), "abc"), ri(1, 4)], 400)
P(395, "longestSubstring", [["s", "string"], ["k", "number"]], "number",
"""Return the length of the longest substring of `s` in which every character that occurs, occurs at least `k` times. Return 0 if there is none.

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ k ≤ 10⁵, s consists of lowercase English letters.""", longestSubstring,
 [["bbaabcbb", 2], ["abcd", 2], ["aaabb", 3], ["x", 1], ["ab", 100000]]
 + [[word(ri(1, 40), "abcd"), ri(1, 4)] for _ in range(4)] + [["".join(R.choice(["aaa", "bb", "ccc", "d"]) for _ in range(3000)), 3], [word(10000, "abcdefgh"), 2]])

# ---------------- 408 Valid Word Abbreviation ----------------
def validWordAbbreviation(word, abbr):
    i = j = 0
    while j < len(abbr):
        if abbr[j].isdigit():
            if abbr[j] == "0": return False
            n = 0
            while j < len(abbr) and abbr[j].isdigit(): n = n * 10 + int(abbr[j]); j += 1
            i += n
        else:
            if i >= len(word) or word[i] != abbr[j]: return False
            i += 1; j += 1
    return i == len(word)
def vwa_b(word, abbr):
    if re.search(r"(?<!\d)0", abbr): return False
    pat = "".join(".{%d}" % int(t) if t.isdigit() else t for t in re.findall(r"\d+|[a-z]", abbr))
    return re.fullmatch(pat, word) is not None
def vwaCase():
    w = word(ri(1, 8), "ab")
    if R.random() < .5:
        out = []; i = 0
        while i < len(w):
            if R.random() < .5: L = ri(1, len(w) - i); out.append(str(L)); i += L
            else: out.append(w[i]); i += 1
        a = "".join(out)
    else: a = "".join(R.choice(["a", "b", "1", "2", "0", "10", "01"]) for _ in range(ri(1, 4)))
    return [w, a]
check(validWordAbbreviation, vwa_b, vwaCase, 500)
P(408, "validWordAbbreviation", [["word", "string"], ["abbr", "string"]], "boolean",
"""An abbreviation of a word replaces some non-empty, non-adjacent substrings with their lengths. In `abbr`, each maximal run of digits is a number that stands for that many characters, and each letter must match the character at that position. A number may not have leading zeros (so `"0"` and `"02"` are invalid). Return `true` if `abbr` is a valid abbreviation of `word`.

Constraints: 1 ≤ word.length ≤ 20, 1 ≤ abbr.length ≤ 10, word is lowercase letters, abbr is lowercase letters and digits, and every number in abbr is at most 20.""", validWordAbbreviation,
 [["mountain", "m3t2n"], ["mountain", "m3t2"], ["apple", "a03e"], ["apple", "5"], ["apple", "0apple"], ["x", "x"], ["ab", "a1b"],
  ["substitution", "s10n"], ["substitution", "12"], ["substitution", "su3i1u2on"], ["internationalization", "i18n"], ["internationalization", "i5a11o1"]]
 + [vwaCase() for _ in range(4)])

# ---------------- 424 Longest Repeating Character Replacement ----------------
def characterReplacement(s, k):
    c = Counter(); l = mx = 0
    for r, ch in enumerate(s):
        c[ch] += 1; mx = max(mx, c[ch])
        if r - l + 1 - mx > k: c[s[l]] -= 1; l += 1
    return len(s) - l
def cr_b(s, k):
    return max(j - i for i in range(len(s)) for j in range(i + 1, len(s) + 1) if (j - i) - max(Counter(s[i:j]).values()) <= k)
check(characterReplacement, cr_b, lambda: [word(ri(1, 12), "ABC"), ri(0, 4)])
P(424, "characterReplacement", [["s", "string"], ["k", "number"]], "number",
"""You may change at most `k` characters of `s` to any other uppercase letter. Return the length of the longest substring made of a single repeated letter that you can obtain.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, 0 ≤ k ≤ s.length, s consists of uppercase English letters.""", characterReplacement,
 [["ABBAB", 1], ["AABA", 0], ["XYZ", 3], ["Q", 0], ["ABABABAB", 2]]
 + [[word(ri(1, 40), "ABC"), ri(0, 5)] for _ in range(4)] + [[word(15000, "ABCDE"), 1000], [word(15000, "AB"), 0]])

# ---------------- 438 Find All Anagrams in a String ----------------
def findAnagrams(s, p):
    m = len(p); need = Counter(p); c = Counter(); out = []
    for i, ch in enumerate(s):
        c[ch] += 1
        if i >= m:
            c[s[i - m]] -= 1
            if not c[s[i - m]]: del c[s[i - m]]
        if c == need: out.append(i - m + 1)
    return out
def fa_b(s, p): return [i for i in range(len(s) - len(p) + 1) if sorted(s[i:i + len(p)]) == sorted(p)]
check(findAnagrams, fa_b, lambda: [word(ri(1, 12), "ab"), word(ri(1, 4), "ab")])
P(438, "findAnagrams", [["s", "string"], ["p", "string"]], "number[]",
"""Return, in increasing order, every start index `i` such that the substring of `s` of length `p.length` starting at `i` is an anagram of `p` (the same letters with the same counts, in any order).

Constraints: 1 ≤ s.length, p.length ≤ 9000, s and p consist of lowercase English letters.""", findAnagrams,
 [["cbaebabacd", "abc"], ["abab", "ab"], ["aa", "aaa"], ["a", "a"], ["xyz", "q"]]
 + [[word(ri(1, 40), "abc"), word(ri(1, 4), "abc")] for _ in range(4)] + [[word(9000, "ab"), word(50, "ab")], [word(9000, AZ[:6]), word(6, AZ[:6])]])

# ---------------- 443 String Compression ----------------
def compress(chars):
    out = []; i = 0
    while i < len(chars):
        j = i
        while j < len(chars) and chars[j] == chars[i]: j += 1
        out.append(chars[i])
        if j - i > 1: out.extend(str(j - i))
        i = j
    return out
P(443, "compress", [["chars", "string[]"]], "string[]",
"""`chars` is an array of single characters. Compress it: for each maximal run of the same character, write the character, then, if the run is longer than 1, the run length as separate digit characters (so a run of 12 `"a"` becomes `"a", "1", "2"`). The compressed data must be written into `chars` itself with O(1) extra space; LeetCode asks for its new length. Here, return the first `newLength` elements of `chars` after compressing, that is, the compressed array.

Constraints: 1 ≤ chars.length ≤ 2000, chars[i] is a lowercase or uppercase letter, digit, or symbol.""", compress,
 [[list("aabcccdd")], [list("z")], [list("q" * 12 + "rr")], [list("abc")], [list("aA")], [list("1112")]]
 + [[list("".join(R.choice("ab#") * ri(1, 4) for _ in range(ri(1, 10))))] for _ in range(3)] + [[list("".join(R.choice("xyz1") * ri(1, 130) for _ in range(40)))[:2000]]])

# ---------------- 455 Assign Cookies ----------------
def findContentChildren(g, s):
    g = sorted(g); s = sorted(s); i = 0
    for x in s:
        if i < len(g) and x >= g[i]: i += 1
    return i
def fcc_b(g, s):
    @lru_cache(None)
    def go(i, used):
        if i == len(g): return 0
        best = go(i + 1, used)
        for j in range(len(s)):
            if not used >> j & 1 and s[j] >= g[i]: best = max(best, 1 + go(i + 1, used | 1 << j))
        return best
    return go(0, 0)
check(findContentChildren, fcc_b, lambda: [arr(ri(1, 6), 1, 8), arr(ri(0, 6), 1, 8)])
P(455, "findContentChildren", [["g", "number[]"], ["s", "number[]"]], "number",
"""Child `i` is happy with a cookie of size at least `g[i]`, and `s[j]` is the size of cookie `j`. Each child gets at most one cookie and each cookie goes to at most one child. Return the largest number of happy children.

Constraints: 1 ≤ g.length ≤ 1500, 0 ≤ s.length ≤ 1500, 1 ≤ g[i], s[j] ≤ 2³¹ - 1.""", findContentChildren,
 [[[1, 3, 2], [1, 1]], [[2, 4], [1, 3, 5]], [[5], []], [[1, 1, 1], [9]], [[4, 4], [4, 4, 4]]]
 + [[arr(ri(1, 20), 1, 10), arr(ri(0, 20), 1, 10)] for _ in range(3)] + [[arr(1500, 1, 2**31 - 1), arr(1500, 1, 2**31 - 1)]])

# ---------------- 457 Circular Array Loop ----------------
def circularArrayLoop(nums):
    n = len(nums); state = [0] * n
    for st in range(n):
        if state[st]: continue
        i = st; sign = nums[st] > 0
        while (nums[i] > 0) == sign:
            if state[i]:
                if state[i] == st + 1: return True
                break
            state[i] = st + 1; j = (i + nums[i]) % n
            if j == i: break
            i = j
    return False
def cal_b(nums):
    n = len(nums)
    for s in range(n):
        cyc = [s]; i = (s + nums[s]) % n
        while i != s and len(cyc) <= n: cyc.append(i); i = (i + nums[i]) % n
        if i == s and len(cyc) > 1 and len({nums[c] > 0 for c in cyc}) == 1: return True
    return False
check(circularArrayLoop, cal_b, lambda: [[R.choice([-1, 1]) * ri(1, 6) for _ in range(ri(1, 8))]], 2000)
P(457, "circularArrayLoop", [["nums", "number[]"]], "boolean",
"""`nums` is a circular array of non-zero integers. From index `i` you move `nums[i]` steps: forward if positive, backward if negative, wrapping around the ends. A cycle is a sequence of indices that you visit repeatedly by following these moves. Return `true` if there is a cycle that has length greater than 1 and whose elements are either all positive or all negative.

Constraints: 1 ≤ nums.length ≤ 3000, -1000 ≤ nums[i] ≤ 1000, nums[i] ≠ 0.""", circularArrayLoop,
 [[[2, -1, 1, 2, 2]], [[-1, -2, -3, -4, -5, 6]], [[1, -1, 5, 1, 4]], [[3]], [[1, 1]], [[2, 2, 2, 2]], [[-2, 1, -1, -2, -2]], [[2, -1, 1, -2, -2]]]
 + [[[R.choice([-1, 1]) * ri(1, 8) for _ in range(ri(2, 12))]] for _ in range(6)]
 + [[[R.choice([-1, 1]) * ri(1, 1000) for _ in range(3000)]], [[R.choice([-1, 1]) * ri(1, 1000) for _ in range(2999)] + [1]]])

# ---------------- 475 Heaters ----------------
def findRadius(houses, heaters):
    h = sorted(heaters); best = 0
    for x in houses:
        i = bisect_left(h, x); d = 10**18
        if i < len(h): d = h[i] - x
        if i: d = min(d, x - h[i - 1])
        best = max(best, d)
    return best
def fr_b(houses, heaters): return max(min(abs(x - y) for y in heaters) for x in houses)
check(findRadius, fr_b, lambda: [arr(ri(1, 8), 1, 30), arr(ri(1, 5), 1, 30)])
P(475, "findRadius", [["houses", "number[]"], ["heaters", "number[]"]], "number",
"""Houses and heaters stand at integer positions on a line. Every heater warms all positions within distance `r`, and all heaters share the same `r`. Return the smallest `r` such that every house is warmed.

Constraints: 1 ≤ houses.length, heaters.length ≤ 1200, 1 ≤ houses[i], heaters[i] ≤ 10⁹; positions may be unsorted and may repeat.""", findRadius,
 [[[1, 4, 9], [5]], [[3, 1, 8, 12], [2, 10]], [[5], [5]], [[1, 1000000000], [1]], [[7, 7, 7], [1, 13]]]
 + [[arr(ri(1, 30), 1, 100), arr(ri(1, 6), 1, 100)] for _ in range(3)] + [[arr(1200, 1, 10**9), arr(800, 1, 10**9)], [arr(1000, 1, 10**9), arr(3, 1, 10**9)]])

# ---------------- 480 Sliding Window Median ----------------
def medianSlidingWindow(nums, k):
    w = sorted(nums[:k]); out = []
    def med(): return float(w[k // 2]) if k % 2 else (w[k // 2 - 1] + w[k // 2]) / 2
    out.append(med())
    for i in range(k, len(nums)):
        del w[bisect_left(w, nums[i - k])]; insort(w, nums[i]); out.append(med())
    return out
def msm_b(nums, k):
    out = []
    for i in range(len(nums) - k + 1):
        s = sorted(nums[i:i + k]); out.append(float(s[k // 2]) if k % 2 else (s[k // 2 - 1] + s[k // 2]) / 2)
    return out
check(medianSlidingWindow, msm_b, lambda: (lambda n: [arr(n, -9, 9), ri(1, n)])(ri(1, 12)))
P(480, "medianSlidingWindow", [["nums", "number[]"], ["k", "number"]], "number[]",
"""A window of size `k` slides over `nums` from left to right, one position at a time. Return the median of each window, in order. For even `k`, the median is the mean of the two middle values (it may be a non-integer).

Constraints: 1 ≤ k ≤ nums.length ≤ 1000, -2³¹ ≤ nums[i] ≤ 2³¹ - 1.""", medianSlidingWindow,
 [[[1, 4, 2, -3, 5, 3, 6], 3], [[1, 2, 3, 4], 2], [[8], 1], [[2147483647, 2147483647], 2], [[-2147483648, -2147483648, 2147483647], 2]]
 + [(lambda n: [arr(n, -50, 50), ri(1, n)])(ri(1, 40)) for _ in range(3)]
 + [[arr(1000, -2**31, 2**31 - 1), 100], [arr(1000, -100, 100), 7]], cmp="float")

# ---------------- 481 Magical String ----------------
def magicalString(n):
    s = [1, 2, 2]; i = 2
    while len(s) < n:
        s.extend([3 - s[-1]] * s[i]); i += 1
    return s[:n].count(1)
assert [magicalString(x) for x in range(1, 11)] == [1, 1, 1, 2, 3, 3, 4, 4, 4, 5]   # 1221121221
P(481, "magicalString", [["n", "number"]], "number",
"""The magical string consists only of `1`s and `2`s and starts `1221121221221121122...`. It describes itself: if you group it into maximal runs of equal digits (`1`, `22`, `11`, `2`, `1`, `22`, ...) and write down the length of each run, you get the string itself back. Return how many `1`s are among its first `n` characters.

Constraints: 1 ≤ n ≤ 10⁵.""", magicalString,
 [[6], [1], [10], [2], [3], [4], [100], [999], [54321], [100000]])

# ---------------- 522 Longest Uncommon Subsequence II ----------------
def findLUSlength(strs):
    def sub(a, b):
        it = iter(b); return all(c in it for c in a)
    best = -1
    for i, a in enumerate(strs):
        if all(i == j or not sub(a, b) for j, b in enumerate(strs)): best = max(best, len(a))
    return best
def lus_b(strs):
    subs = [set("".join(c) for k in range(len(s) + 1) for c in combinations(s, k)) for s in strs]
    best = -1
    for i, S in enumerate(subs):
        for t in S:
            if t and all(t not in subs[j] for j in range(len(strs)) if j != i): best = max(best, len(t))
    return best
check(findLUSlength, lus_b, lambda: [[word(ri(1, 5), "ab") for _ in range(ri(2, 4))]], 300)
P(522, "findLUSlength", [["strs", "string[]"]], "number",
"""An uncommon subsequence of a list of strings is a string that is a subsequence of one of them but not a subsequence of any of the others. (A subsequence keeps some characters in order and deletes the rest.) Return the length of the longest uncommon subsequence, or -1 if there is none.

Constraints: 2 ≤ strs.length ≤ 50, 1 ≤ strs[i].length ≤ 10, strs[i] consists of lowercase English letters.""", findLUSlength,
 [[["aba", "cdc", "eae"]], [["xyy", "xyy", "xy"]], [["ab", "ab"]], [["a", "b", "ab"]], [["abc", "abc", "abcd"]]]
 + [[[word(ri(1, 5), "ab") for _ in range(ri(2, 6))]] for _ in range(4)] + [[[word(ri(1, 10), "abc") for _ in range(50)]], [["ab" * 5] * 25 + ["ba" * 5] * 25]])

# ---------------- 524 Longest Word in Dictionary through Deleting ----------------
def findLongestWord(s, dictionary):
    def sub(a):
        it = iter(s); return all(c in it for c in a)
    best = ""
    for w in dictionary:
        if (len(w) > len(best) or len(w) == len(best) and w < best) and sub(w): best = w
    return best
def flw_b(s, dictionary):
    ok = [w for w in dictionary if re.fullmatch(".*".join(w).join([".*", ".*"]), s)]
    return min(ok, key=lambda w: (-len(w), w)) if ok else ""
check(findLongestWord, flw_b, lambda: [word(ri(1, 10), "abc"), [word(ri(1, 4), "abc") for _ in range(ri(1, 5))]])
P(524, "findLongestWord", [["s", "string"], ["dictionary", "string[]"]], "string",
"""Return the longest word in `dictionary` that can be obtained by deleting some characters of `s` (that is, a subsequence of `s`). If several have the maximum length, return the lexicographically smallest of them. If none can be obtained, return the empty string.

Constraints: 1 ≤ s.length ≤ 1000, 1 ≤ dictionary.length ≤ 1000, 1 ≤ dictionary[i].length ≤ 1000, all strings are lowercase English letters.""", findLongestWord,
 [["abpcplea", ["ale", "apple", "monkey", "plea"]], ["abpcplea", ["c", "b", "a"]], ["xyz", ["w", "zz"]], ["aaa", ["aaa", "aaaa"]]]
 + [[word(ri(1, 30), "abc"), [word(ri(1, 6), "abc") for _ in range(ri(1, 10))]] for _ in range(4)]
 + [[word(1000, "abcd"), [word(ri(1, 15), "abcd") for _ in range(1000)]]])

# ---------------- 532 K-diff Pairs ----------------
def findPairs(nums, k):
    c = Counter(nums)
    if k == 0: return sum(1 for v in c.values() if v > 1)
    return sum(1 for x in c if x + k in c)
def fp_b(nums, k):
    n = len(nums)
    return len({(min(nums[i], nums[j]), max(nums[i], nums[j])) for i in range(n) for j in range(i + 1, n) if abs(nums[i] - nums[j]) == k})
check(findPairs, fp_b, lambda: [arr(ri(1, 10), -5, 5), ri(0, 4)])
P(532, "findPairs", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the distinct value pairs `(a, b)` with `a ≤ b` and `b - a = k` such that `a` and `b` are at two different indices of `nums`. Pairs with the same values count once.

Constraints: 1 ≤ nums.length ≤ 2000, -10⁷ ≤ nums[i] ≤ 10⁷, 0 ≤ k ≤ 10⁷.""", findPairs,
 [[[3, 1, 4, 1, 5], 2], [[1, 3, 1, 5, 4], 0], [[1, 2, 3, 4, 5], 1], [[7], 0], [[2, 2, 2], 1]]
 + [[arr(ri(1, 30), -10, 10), ri(0, 5)] for _ in range(4)] + [[arr(2000, -10**4, 10**4), 7], [arr(1800, -10**7, 10**7), 0]])

# ---------------- 541 Reverse String II ----------------
def reverseStr(s, k):
    return "".join(s[i:i + k][::-1] + s[i + k:i + 2 * k] for i in range(0, len(s), 2 * k))
P(541, "reverseStr", [["s", "string"], ["k", "number"]], "string",
"""Split `s` into consecutive blocks of `2k` characters (the last block may be shorter). In each block, reverse the first `k` characters and keep the rest as is; if the block has fewer than `k` characters, reverse all of it. Return the result.

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ k ≤ 10⁴, s consists of lowercase English letters.""", reverseStr,
 [["abcdefgh", 3], ["abcd", 2], ["xyz", 5], ["a", 1], ["abcdef", 1]]
 + [[word(ri(1, 30), AZ), ri(1, 8)] for _ in range(4)] + [[word(10000, AZ), 37]])

# ---------------- 556 Next Greater Element III ----------------
def nextGreaterElement(n):
    d = list(str(n)); i = len(d) - 2
    while i >= 0 and d[i] >= d[i + 1]: i -= 1
    if i < 0: return -1
    j = len(d) - 1
    while d[j] <= d[i]: j -= 1
    d[i], d[j] = d[j], d[i]; d[i + 1:] = reversed(d[i + 1:])
    r = int("".join(d)); return r if r < 2**31 else -1
def nge_b(n):
    c = [int("".join(p)) for p in permutations(str(n))]
    c = [x for x in c if x > n]
    return min(c) if c and min(c) < 2**31 else -1
check(nextGreaterElement, nge_b, lambda: [ri(1, 10**ri(1, 6))])
assert nextGreaterElement(2147483476) == 2147483647 and nextGreaterElement(2147483486) == -1
P(556, "nextGreaterElement", [["n", "number"]], "number",
"""Return the smallest integer greater than `n` that uses exactly the same digits as `n` (each digit the same number of times). If there is no such integer, or it does not fit in a signed 32-bit integer (it exceeds 2³¹ - 1), return -1.

Constraints: 1 ≤ n ≤ 2³¹ - 1.""", nextGreaterElement,
 [[1243], [4321], [115], [1], [2147483476], [2147483486], [2147483647], [12443322], [1999999999], [230241]] + [[ri(1, 2**31 - 1)] for _ in range(4)])

# ---------------- 557 Reverse Words in a String III ----------------
def reverseWords(s): return " ".join(w[::-1] for w in s.split(" "))
def rwCase(m, L): return [" ".join(word(ri(1, L), AZ + "ABC'!") for _ in range(m))]
P(557, "reverseWords", [["s", "string"]], "string",
"""`s` is a sentence of words separated by single spaces, with no leading or trailing spaces. Reverse the characters of every word, keeping the words in their original order.

Constraints: 1 ≤ s.length ≤ 2·10⁴, s consists of printable ASCII characters, words are separated by single spaces.""", reverseWords,
 [["Hello there friend"], ["x"], ["ab cd"], ["Don't panic!"]] + [rwCase(ri(1, 8), 7) for _ in range(4)] + [rwCase(2000, 8)])

# ---------------- 567 Permutation in String ----------------
def checkInclusion(s1, s2): return bool(findAnagrams(s2, s1))
P(567, "checkInclusion", [["s1", "string"], ["s2", "string"]], "boolean",
"""Return `true` if some permutation of `s1` appears in `s2` as a contiguous substring, and `false` otherwise.

Constraints: 1 ≤ s1.length, s2.length ≤ 1.2·10⁴, s1 and s2 consist of lowercase English letters.""", checkInclusion,
 [["ab", "eidbaooo"], ["ab", "eidboaoo"], ["abc", "ab"], ["a", "a"], ["aab", "abaa"]]
 + [[word(ri(1, 4), "abc"), word(ri(1, 30), "abc")] for _ in range(5)] + [[word(30, "ab"), word(12000, "ab")], ["z" + "a" * 999, "a" * 12000]])

# ---------------- 581 Shortest Unsorted Continuous Subarray ----------------
def findUnsortedSubarray(nums):
    n = len(nums); end, mx = -1, -10**18
    for i in range(n):
        if nums[i] < mx: end = i
        else: mx = nums[i]
    st, mn = 0, 10**18
    for i in range(n - 1, -1, -1):
        if nums[i] > mn: st = i
        else: mn = nums[i]
    return end - st + 1 if end != -1 else 0
def fus_b(nums):
    s = sorted(nums); d = [i for i in range(len(nums)) if s[i] != nums[i]]
    return d[-1] - d[0] + 1 if d else 0
check(findUnsortedSubarray, fus_b, lambda: [arr(ri(1, 10), 0, 5)])
P(581, "findUnsortedSubarray", [["nums", "number[]"]], "number",
"""Find the shortest contiguous subarray such that sorting just that subarray in non-decreasing order makes the whole array sorted in non-decreasing order. Return its length (0 if the array is already sorted).

Constraints: 1 ≤ nums.length ≤ 2000, -10⁵ ≤ nums[i] ≤ 10⁵.""", findUnsortedSubarray,
 [[[1, 5, 3, 4, 2, 8, 9]], [[1, 2, 3]], [[2, 1]], [[4]], [[1, 3, 3, 2, 2, 5]], [[3, 3, 3]]]
 + [[arr(ri(1, 30), 0, 10)] for _ in range(3)]
 + [[sorted(arr(2000, -10**5, 10**5))], [(lambda a: a[:600] + sorted(a[600:1400], reverse=True) + a[1400:])(sorted(arr(2000, -10**5, 10**5)))]])

dump(__file__)

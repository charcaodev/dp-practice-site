from pk import *
DIG = "0123456789"

# ---------------- 1689 ----------------
def minPartitions(n): return int(max(n))
def minPartitions_b(n):
    v = int(n); ds = [int(bin(i)[2:]) for i in range(1, 2 ** len(n)) if int(bin(i)[2:]) <= v]
    dp = [0] + [10**9] * v
    for s in range(1, v + 1):
        dp[s] = min(dp[s - d] + 1 for d in ds if d <= s)
    return dp[v]
check(minPartitions, minPartitions_b, lambda: [str(ri(1, 400))], 100)
def bigNum(L): return str(ri(1, 9)) + word(L - 1, DIG)
P(1689, "minPartitions", [["n", "string"]], "number",
"""A deci-binary number is a positive integer whose decimal digits are all 0 or 1, with no leading zeros (for example `101` or `1100`). Given a positive decimal integer `n` as a string, return the smallest number of deci-binary numbers that add up to `n`.

Constraints: 1 ≤ n.length ≤ 10⁴, `n` has only digits and no leading zeros.""", minPartitions,
 [["32"], ["82734"], ["1"], ["10000"], ["999"], ["111111"]] + [[bigNum(ri(1, 50))] for _ in range(3)] + [[bigNum(10**4)], ["1" * 9999 + "8"]])

# ---------------- 1702 ----------------
def maximumBinaryString(binary):
    n = len(binary); z = binary.count("0")
    if z <= 1: return binary
    i = binary.index("0")
    return "1" * (i + z - 1) + "0" + "1" * (n - i - z)
def mbs_b(binary):
    seen = {binary}; q = [binary]
    for s in q:
        for a, b in (("00", "10"), ("10", "01")):
            for k in range(len(s) - 1):
                if s[k:k + 2] == a:
                    t = s[:k] + b + s[k + 2:]
                    if t not in seen: seen.add(t); q.append(t)
    return max(seen)
check(maximumBinaryString, mbs_b, lambda: [word(ri(1, 8), "01")])
P(1702, "maximumBinaryString", [["binary", "string"]], "string",
"""You are given a binary string. You may apply these operations any number of times, in any order:

- replace a substring `"00"` with `"10"`;
- replace a substring `"10"` with `"01"`.

Return the binary string with the largest value (read as a binary number) that you can obtain.

Constraints: 1 ≤ binary.length ≤ 6000, `binary` has only `'0'` and `'1'`.""", maximumBinaryString,
 [["000110"], ["01"], ["1100"], ["0"], ["1111"], ["0000"], ["10101"]] + [[word(ri(1, 60), "01")] for _ in range(3)] + [[word(6000, "01")], ["1" * 3000 + "0" * 3000]])

# ---------------- 1708 ----------------
def largestSubarray(nums, k):
    n = len(nums); s = max(range(n - k + 1), key=lambda i: nums[i])
    return nums[s:s + k]
def ls_b(nums, k): return max(nums[i:i + k] for i in range(len(nums) - k + 1))
def distinct(n, lo, hi): return R.sample(range(lo, hi + 1), n)
check(largestSubarray, ls_b, lambda: (lambda a: [a, ri(1, len(a))])(distinct(ri(1, 8), 1, 20)))
P(1708, "largestSubarray", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Compare two arrays of the same length by their first index where they differ: the one with the larger element there is larger. Given an array `nums` of distinct integers, return its largest contiguous subarray of length `k`.

Constraints: 1 ≤ k ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁶, all values distinct.""", largestSubarray,
 [[[1, 4, 5, 2, 3], 3], [[1, 4, 5, 2, 3], 4], [[1, 4, 5, 2, 3], 1], [[7], 1], [[5, 4, 3, 2, 1], 5]]
 + [(lambda a: [a, ri(1, len(a))])(distinct(ri(1, 40), 1, 100)) for _ in range(4)] + [[distinct(2000, 1, 10**6), 600]])

# ---------------- 1710 ----------------
def maximumUnits(boxTypes, truckSize):
    tot = 0
    for c, u in sorted(boxTypes, key=lambda b: -b[1]):
        t = min(c, truckSize); tot += t * u; truckSize -= t
        if not truckSize: break
    return tot
def mu_b(boxTypes, truckSize):
    dp = [0] * (truckSize + 1)
    for c, u in boxTypes:
        for _ in range(c):
            for s in range(truckSize, 0, -1): dp[s] = max(dp[s], dp[s - 1] + u)
    return dp[truckSize]
check(maximumUnits, mu_b, lambda: [[[ri(1, 4), ri(1, 9)] for _ in range(ri(1, 4))], ri(1, 12)])
P(1710, "maximumUnits", [["boxTypes", "number[][]"], ["truckSize", "number"]], "number",
"""`boxTypes[i] = [count, units]` means there are `count` boxes of type `i`, each holding `units` units. A truck can carry at most `truckSize` boxes. Return the largest total number of units the truck can carry.

Constraints: 1 ≤ boxTypes.length ≤ 1000, 1 ≤ count, units ≤ 1000, 1 ≤ truckSize ≤ 10⁶.""", maximumUnits,
 [[[[1, 3], [2, 2], [3, 1]], 4], [[[5, 10], [2, 5], [4, 7], [3, 9]], 10], [[[2, 7]], 5], [[[1, 1]], 1], [[[3, 4], [3, 4]], 6]]
 + [[[[ri(1, 20), ri(1, 50)] for _ in range(ri(1, 20))], ri(1, 100)] for _ in range(3)]
 + [[[[ri(1, 1000), ri(1, 1000)] for _ in range(1000)], 10**6], [[[ri(1, 1000), ri(1, 1000)] for _ in range(1000)], 12345]])

# ---------------- 1727 ----------------
def largestSubmatrix(matrix):
    n = len(matrix[0]); h = [0] * n; best = 0
    for row in matrix:
        h = [h[j] + 1 if row[j] else 0 for j in range(n)]
        for i, v in enumerate(sorted(h, reverse=True)): best = max(best, v * (i + 1))
    return best
def lsm_b(matrix):
    m, n = len(matrix), len(matrix[0]); best = 0
    for p in permutations(range(n)):
        g = [[r[j] for j in p] for r in matrix]
        for a in range(m):
            for b in range(a, m):
                for c in range(n):
                    for d in range(c, n):
                        if all(g[i][j] for i in range(a, b + 1) for j in range(c, d + 1)):
                            best = max(best, (b - a + 1) * (d - c + 1))
    return best
check(largestSubmatrix, lsm_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 1)], 100)
P(1727, "largestSubmatrix", [["matrix", "number[][]"]], "number",
"""You are given an `m x n` binary matrix. You may reorder its columns however you like (the same reordering applies to every row). Return the largest area of a submatrix (a block of consecutive rows and consecutive columns) made only of 1s after the best reordering.

Constraints: 1 ≤ m, n ≤ 100, 1 ≤ m·n ≤ 6400, `matrix[i][j]` is 0 or 1.""", largestSubmatrix,
 [[[[0, 0, 1], [1, 1, 1], [1, 0, 1]]], [[[1, 0, 1, 0, 1]]], [[[1, 1, 0], [1, 0, 1]]], [[[0]]], [[[1, 1], [1, 1]]]]
 + [[grid(ri(1, 8), ri(1, 8), 0, 1)] for _ in range(3)] + [[[[1 if R.random() < .8 else 0 for _ in range(80)] for _ in range(80)]], [grid(40, 100, 0, 1)]])

# ---------------- 1733 ----------------
def minimumTeachings(n, languages, friendships):
    L = [set(l) for l in languages]; need = set()
    for u, v in friendships:
        if not (L[u - 1] & L[v - 1]): need.add(u - 1); need.add(v - 1)
    if not need: return 0
    cnt = Counter(x for u in need for x in L[u])
    return len(need) - max(cnt[l] for l in range(1, n + 1))
def mt_b(n, languages, friendships):
    m = len(languages); best = m
    for lang in range(1, n + 1):
        for mask in range(1 << m):
            L = [set(languages[i]) | ({lang} if mask >> i & 1 else set()) for i in range(m)]
            if all(L[u - 1] & L[v - 1] for u, v in friendships): best = min(best, bin(mask).count("1"))
    return best
def mtCase(n, m, f):
    langs = [R.sample(range(1, n + 1), ri(1, min(n, 3))) for _ in range(m)]
    pairs = set(); f = min(f, m * (m - 1) // 2)
    while len(pairs) < f:
        u, v = R.sample(range(1, m + 1), 2); pairs.add((min(u, v), max(u, v)))
    return [n, langs, [list(p) for p in pairs]]
check(minimumTeachings, mt_b, lambda: (lambda m: mtCase(ri(1, 4), m, ri(1, m * (m - 1) // 2)))(ri(2, 6)), 150)
P(1733, "minimumTeachings", [["n", "number"], ["languages", "number[][]"], ["friendships", "number[][]"]], "number",
"""There are `n` languages, numbered 1 to `n`, and `m` users, numbered 1 to `m`. User `i` knows the languages in `languages[i - 1]`. Each `friendships[j] = [u, v]` says users `u` and `v` are friends. Two friends can talk if they share at least one language.

You must pick exactly one language and teach it to some users so that every pair of friends can talk. Return the smallest number of users you need to teach.

Constraints: 2 ≤ n ≤ 300, 2 ≤ m ≤ 300, each user knows 1 to n distinct languages, 1 ≤ friendships.length ≤ 500, `u ≠ v`, no pair repeats.""", minimumTeachings,
 [[2, [[1], [2], [1, 2]], [[1, 2], [1, 3], [2, 3]]], [3, [[2], [1, 3], [1, 2], [3]], [[1, 4], [1, 2], [3, 4], [2, 3]]], [2, [[1], [1]], [[1, 2]]]]
 + [mtCase(ri(2, 5), ri(2, 10), ri(1, 10)) for _ in range(3)] + [mtCase(ri(2, 30), 60, 100) for _ in range(2)] + [mtCase(300, 300, 500), mtCase(20, 300, 500)])

# ---------------- 1736 ----------------
def maximumTime(time):
    t = list(time)
    if t[0] == "?": t[0] = "2" if t[1] in "?0123" else "1"
    if t[1] == "?": t[1] = "3" if t[0] == "2" else "9"
    if t[3] == "?": t[3] = "5"
    if t[4] == "?": t[4] = "9"
    return "".join(t)
def mtime_b(time):
    for h in range(23, -1, -1):
        for m in range(59, -1, -1):
            s = f"{h:02d}:{m:02d}"
            if all(a == "?" or a == b for a, b in zip(time, s)): return s
def tmask():
    s = list(f"{ri(0, 23):02d}:{ri(0, 59):02d}")
    for i in (0, 1, 3, 4):
        if R.random() < .5: s[i] = "?"
    return "".join(s)
check(maximumTime, mtime_b, lambda: [tmask()], 500)
P(1736, "maximumTime", [["time", "string"]], "string",
"""`time` is a clock time in the form `hh:mm` in which some digits are hidden and shown as `'?'`. Valid times run from `00:00` to `23:59`. Replace every `'?'` with a digit to get the latest valid time, and return it.

Constraints: `time` has the form `hh:mm`; some digits may be `'?'`; at least one valid time can be formed.""", maximumTime,
 [["2?:?0"], ["0?:3?"], ["1?:22"], ["??:??"], ["?4:5?"], ["?3:??"], ["23:59"], ["00:00"], ["?9:0?"], ["2?:??"]])

# ---------------- 1775 ----------------
def minOperations1775(nums1, nums2):
    s1, s2 = sum(nums1), sum(nums2)
    if s1 > s2: nums1, nums2, s1, s2 = nums2, nums1, s2, s1
    d = s2 - s1
    if d == 0: return 0
    gains = sorted([6 - x for x in nums1] + [x - 1 for x in nums2], reverse=True)
    for i, g in enumerate(gains):
        d -= g
        if d <= 0: return i + 1
    return -1
def mo_b(nums1, nums2):
    a = nums1 + nums2; k = len(nums1); best = -1
    for vals in product(range(1, 7), repeat=len(a)):
        if sum(vals[:k]) == sum(vals[k:]):
            c = sum(x != y for x, y in zip(a, vals))
            if best == -1 or c < best: best = c
    return best
check(minOperations1775, mo_b, lambda: (lambda k: [arr(k, 1, 6), arr(ri(1, 5 - k), 1, 6)])(ri(1, 4)), 100)
P(1775, "minOperations", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two arrays hold values from 1 to 6. In one operation you may change any element of either array to any value from 1 to 6. Return the smallest number of operations that makes the two arrays have equal sums, or -1 if that is impossible.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 5000, 1 ≤ nums1[i], nums2[i] ≤ 6.""", minOperations1775,
 [[[1, 2, 3, 4, 5, 6], [1, 1, 2, 2, 2, 2]], [[1, 1, 1, 1, 1, 1, 1], [6]], [[6, 6], [1]], [[3], [3]], [[1], [6]]]
 + [[arr(ri(1, 10), 1, 6), arr(ri(1, 10), 1, 6)] for _ in range(3)] + [[arr(5000, 1, 6), arr(4000, 1, 6)], [arr(4000, 1, 2), arr(2000, 5, 6)]])

# ---------------- 1785 ----------------
def minElements(nums, limit, goal): return (abs(goal - sum(nums)) + limit - 1) // limit
def me_b(nums, limit, goal):
    d = abs(goal - sum(nums)); k = 0
    while k * limit < d: k += 1
    return k
check(minElements, me_b, lambda: (lambda L: [arr(ri(1, 5), -L, L), L, ri(-50, 50)])(ri(1, 10)))
P(1785, "minElements", [["nums", "number[]"], ["limit", "number"], ["goal", "number"]], "number",
"""Every element of `nums` satisfies `|nums[i]| ≤ limit`. Return the smallest number of integers you must append to `nums`, each also with absolute value at most `limit`, so that the sum of the array becomes exactly `goal`.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ limit ≤ 10⁶, -limit ≤ nums[i] ≤ limit, -10⁹ ≤ goal ≤ 10⁹.""", minElements,
 [[[1, -1, 1], 3, -4], [[1, -10, 9, 1], 100, 0], [[5], 5, 5], [[-3], 3, 1000000000], [[2, 2], 2, -1000000000]]
 + [(lambda L: [arr(ri(1, 30), -L, L), L, ri(-1000, 1000)])(ri(1, 50)) for _ in range(3)] + [[arr(2500, -10**6, 10**6), 10**6, ri(-10**9, 10**9)], [arr(3000, -7, 7), 7, 123456789]])

# ---------------- 1794 ----------------
def countQuadruples(firstString, secondString):
    first, last = {}, {}
    for i, c in enumerate(firstString): first.setdefault(c, i)
    for i, c in enumerate(secondString): last[c] = i
    best, cnt = None, 0
    for c in first:
        if c in last:
            d = first[c] - last[c]
            if best is None or d < best: best, cnt = d, 1
            elif d == best: cnt += 1
    return cnt
def cq_b(a, b):
    best, cnt = None, 0
    for i in range(len(a)):
        for j in range(i, len(a)):
            for x in range(len(b)):
                for y in range(x, len(b)):
                    if a[i:j + 1] == b[x:y + 1]:
                        d = j - x
                        if best is None or d < best: best, cnt = d, 1
                        elif d == best: cnt += 1
    return cnt
check(countQuadruples, cq_b, lambda: [word(ri(1, 6), "abcd"), word(ri(1, 6), "abcd")])
AZ = "abcdefghijklmnopqrstuvwxyz"
P(1794, "countQuadruples", [["firstString", "string"], ["secondString", "string"]], "number",
"""Consider quadruples of indices `(i, j, a, b)` with `0 ≤ i ≤ j < firstString.length` and `0 ≤ a ≤ b < secondString.length` such that the substring `firstString[i..j]` equals the substring `secondString[a..b]`. Among all such quadruples, look at the value `j - a`. Return how many quadruples have the smallest possible value of `j - a` (0 if there are no quadruples at all).

Constraints: 1 ≤ firstString.length, secondString.length ≤ 10⁴, both strings have only lowercase English letters.""", countQuadruples,
 [["abcd", "bccda"], ["ab", "cd"], ["aaa", "aa"], ["z", "z"], ["abcabc", "cbacba"]]
 + [[word(ri(1, 20), "abcde"), word(ri(1, 20), "abcde")] for _ in range(3)] + [[word(10**4, AZ), word(10**4, AZ)], [word(6000, "xyz"), word(6000, "abcx")]])

# ---------------- 1798 ----------------
def getMaximumConsecutive(coins):
    r = 1
    for c in sorted(coins):
        if c > r: break
        r += c
    return r
def gmc_b(coins):
    s = {0}
    for c in coins: s |= {x + c for x in s}
    r = 0
    while r in s: r += 1
    return r
check(getMaximumConsecutive, gmc_b, lambda: [arr(ri(1, 8), 1, 10)])
P(1798, "getMaximumConsecutive", [["coins", "number[]"]], "number",
"""You have coins with the given values (each coin can be used at most once). A value `x` can be made if some subset of the coins sums to exactly `x`; the empty subset makes 0. Return the number of consecutive values `0, 1, 2, ...` that you can make, starting from 0.

Constraints: 1 ≤ coins.length ≤ 4000, 1 ≤ coins[i] ≤ 10⁴.""", getMaximumConsecutive,
 [[[1, 3]], [[1, 1, 1, 4]], [[1, 4, 10, 3, 1]], [[2]], [[1]], [[1, 2, 4, 8, 16]]]
 + [[arr(ri(1, 30), 1, 20)] for _ in range(3)] + [[arr(4000, 1, 10**4)], [[1] * 2000 + arr(2000, 1, 3000)]])

# ---------------- 1827 ----------------
def minOperations1827(nums):
    ops, prev = 0, -1
    for x in nums:
        if x <= prev: ops += prev + 1 - x; prev += 1
        else: prev = x
    return ops
def mo27_b(nums):
    a = nums[:]; ops = 0
    for i in range(1, len(a)):
        while a[i] <= a[i - 1]: a[i] += 1; ops += 1
    return ops
check(minOperations1827, mo27_b, lambda: [arr(ri(1, 8), 1, 10)])
P(1827, "minOperations", [["nums", "number[]"]], "number",
"""In one operation you may add 1 to any element of `nums`. Return the smallest number of operations that makes `nums` strictly increasing. An array of length 1 is strictly increasing.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁴.""", minOperations1827,
 [[[1, 1, 1]], [[1, 5, 2, 4, 1]], [[8]], [[1, 2, 3]], [[5, 5, 5, 5, 5, 5]]]
 + [[arr(ri(1, 30), 1, 50)] for _ in range(3)] + [[arr(4000, 1, 10**4)], [[10**4] * 3000]])

# ---------------- 1833 ----------------
def maxIceCream(costs, coins):
    k = 0
    for c in sorted(costs):
        if c > coins: break
        coins -= c; k += 1
    return k
def mic_b(costs, coins):
    return max(len(s) for r in range(len(costs) + 1) for s in combinations(costs, r) if sum(s) <= coins)
check(maxIceCream, mic_b, lambda: [arr(ri(1, 8), 1, 10), ri(1, 30)])
P(1833, "maxIceCream", [["costs", "number[]"], ["coins", "number"]], "number",
"""A shop sells ice cream bars; bar `i` costs `costs[i]`, and there is one of each. You have `coins` coins and can buy bars in any order. Return the largest number of bars you can buy.

Constraints: 1 ≤ costs.length ≤ 2500, 1 ≤ costs[i] ≤ 10⁵, 1 ≤ coins ≤ 10⁸.""", maxIceCream,
 [[[1, 3, 2, 4, 1], 7], [[10, 6, 8, 7, 7, 8], 5], [[1, 6, 3, 1, 2, 5], 20], [[5], 5], [[5], 4]]
 + [[arr(ri(1, 30), 1, 20), ri(1, 200)] for _ in range(3)] + [[arr(2500, 1, 10**5), 10**8], [arr(2500, 1, 10**5), 3 * 10**7]])

# ---------------- 1846 ----------------
def maximumElementAfterDecrementingAndRearranging(arr_):
    cur = 0
    for x in sorted(arr_): cur = min(cur + 1, x)
    return cur
def meadr_b(a):
    best = 0
    for p in permutations(a):
        cur = 1; m = 1
        for x in p[1:]: cur = min(x, cur + 1); m = max(m, cur)
        best = max(best, m)
    return best
check(maximumElementAfterDecrementingAndRearranging, meadr_b, lambda: [arr(ri(1, 6), 1, 8)])
P(1846, "maximumElementAfterDecrementingAndRearranging", [["arr", "number[]"]], "number",
"""You may rearrange the array `arr` in any order and decrease any element to any smaller positive integer, as many times as you like. The final array must start with 1, and adjacent elements must differ by at most 1. Return the largest possible maximum element of the final array.

Constraints: 1 ≤ arr.length ≤ 2500, 1 ≤ arr[i] ≤ 10⁹.""", maximumElementAfterDecrementingAndRearranging,
 [[[2, 2, 1, 2, 1]], [[100, 1, 1000]], [[1, 2, 3, 4, 5]], [[1000000000]], [[3, 3, 3]]]
 + [[arr(ri(1, 30), 1, 20)] for _ in range(3)] + [[arr(1500, 1, 10**9)], [arr(2500, 1, 2000)]])

# ---------------- 1864 ----------------
def minSwaps(s):
    n = len(s); ones = s.count("1"); best = -1
    for start in "01":
        t_ones = (n + (start == "1")) // 2
        if t_ones != ones: continue
        mism = sum(c != (start if i % 2 == 0 else "10"[int(start)]) for i, c in enumerate(s))
        if best == -1 or mism // 2 < best: best = mism // 2
    return best
def ms_b(s):
    n = len(s); good = lambda t: all(t[i] != t[i + 1] for i in range(n - 1))
    dist = {s: 0}; q = [s]
    for t in q:
        if good(t): return dist[t]
        for i in range(n):
            for j in range(i + 1, n):
                if t[i] != t[j]:
                    u = list(t); u[i], u[j] = u[j], u[i]; u = "".join(u)
                    if u not in dist: dist[u] = dist[t] + 1; q.append(u)
    return -1
check(minSwaps, ms_b, lambda: [word(ri(1, 8), "01")])
P(1864, "minSwaps", [["s", "string"]], "number",
"""A binary string is alternating if no two adjacent characters are equal. In one swap you may exchange any two characters of `s` (they need not be adjacent). Return the smallest number of swaps that makes `s` alternating, or -1 if it cannot be done.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has only `'0'` and `'1'`.""", minSwaps,
 [["111000"], ["010"], ["1110"], ["1"], ["0011"], ["1100110"]]
 + [[word(ri(1, 30), "01")] for _ in range(3)] + [["".join(R.sample("01" * 5000, 10000))], ["".join(R.sample("01" * 4999 + "1", 9999))], [word(10**4, "01")]])

# ---------------- 1874 ----------------
def minProductSum(nums1, nums2):
    return sum(a * b for a, b in zip(sorted(nums1), sorted(nums2, reverse=True)))
def mps_b(nums1, nums2): return min(sum(a * b for a, b in zip(p, nums2)) for p in permutations(nums1))
check(minProductSum, mps_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, 10)])(ri(1, 6)))
P(1874, "minProductSum", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""The product sum of two arrays `a` and `b` of equal length is `a[0]·b[0] + a[1]·b[1] + ...`. You may rearrange `nums1` in any order. Return the smallest possible product sum of `nums1` and `nums2`.

Constraints: 1 ≤ nums1.length = nums2.length ≤ 4000, 1 ≤ nums1[i], nums2[i] ≤ 100.""", minProductSum,
 [[[5, 3, 4, 2], [4, 2, 2, 5]], [[2, 1, 4, 5, 7], [3, 2, 4, 8, 6]], [[7], [3]], [[1, 1, 1], [9, 9, 9]]]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 100)])(ri(1, 30)) for _ in range(3)] + [[arr(4000, 1, 100), arr(4000, 1, 100)]])

# ---------------- 1881 ----------------
def maxValue(n, x):
    d = str(x)
    if n[0] == "-":
        for i in range(1, len(n)):
            if n[i] > d: return n[:i] + d + n[i:]
    else:
        for i in range(len(n)):
            if n[i] < d: return n[:i] + d + n[i:]
    return n + d
def mv_b(n, x):
    st = 1 if n[0] == "-" else 0
    return max((n[:i] + str(x) + n[i:] for i in range(st, len(n) + 1)), key=int)
check(maxValue, mv_b, lambda: [("-" if R.random() < .5 else "") + word(ri(1, 6), "123456789"), ri(1, 9)], 400)
P(1881, "maxValue", [["n", "string"], ["x", "number"]], "string",
"""`n` is a decimal integer written as a string; it may be negative (starting with `'-'`), and every digit is from 1 to 9. Insert the digit `x` once anywhere among the digits of `n` (not before a minus sign) so that the resulting number is as large as possible, and return it as a string.

Constraints: 1 ≤ number of digits of n ≤ 5000, every digit of n is in 1..9, 1 ≤ x ≤ 9.""", maxValue,
 [["99", 9], ["-13", 2], ["73", 6], ["5", 5], ["-5", 9], ["-999", 1], ["123", 9]]
 + [[("-" if R.random() < .5 else "") + word(ri(1, 30), "123456789"), ri(1, 9)] for _ in range(3)]
 + [[word(5000, "6789"), 5], ["-" + word(5000, "1234"), 5]])

# ---------------- 1899 ----------------
def mergeTriplets(triplets, target):
    got = [0, 0, 0]
    for t in triplets:
        if all(t[k] <= target[k] for k in range(3)):
            got = [max(got[k], t[k]) for k in range(3)]
    return got == target
def mt3_b(triplets, target):
    for r in range(1, len(triplets) + 1):
        for s in combinations(triplets, r):
            if [max(t[k] for t in s) for k in range(3)] == target: return True
    return False
check(mergeTriplets, mt3_b, lambda: [[arr(3, 1, 4) for _ in range(ri(1, 6))], arr(3, 1, 4)], 300)
P(1899, "mergeTriplets", [["triplets", "number[][]"], ["target", "number[]"]], "boolean",
"""Each element of `triplets` is a list of three integers. One operation picks two different indices `i` and `j` and sets `triplets[j]` to the element-wise maximum of `triplets[i]` and `triplets[j]`. Return whether, after some number of operations (possibly none), `target` can appear as one of the triplets.

Constraints: 1 ≤ triplets.length ≤ 1200, 1 ≤ every value ≤ 1000.""", mergeTriplets,
 [[[[2, 5, 3], [1, 8, 4], [1, 7, 5]], [2, 7, 5]], [[[3, 4, 5], [4, 5, 6]], [3, 2, 5]], [[[2, 5, 3], [2, 3, 4], [1, 2, 5], [5, 2, 3]], [5, 5, 5]],
  [[[1, 1, 1]], [1, 1, 1]], [[[1, 2, 3]], [1, 2, 4]]]
 + [[[arr(3, 1, 6) for _ in range(ri(1, 15))], arr(3, 3, 6)] for _ in range(3)]
 + [[[arr(3, 1, 1000) for _ in range(1200)], [999, 998, 997]], [[arr(3, 1, 1000) for _ in range(1200)], [700, 1000, 2]]])

# ---------------- 1903 ----------------
def largestOddNumber(num):
    for i in range(len(num) - 1, -1, -1):
        if int(num[i]) % 2: return num[:i + 1]
    return ""
def lon_b(num):
    best = ""
    for i in range(len(num)):
        for j in range(i + 1, len(num) + 1):
            t = num[i:j]
            if int(t) % 2 and (best == "" or int(t) > int(best)): best = t
    return best
check(largestOddNumber, lon_b, lambda: [str(ri(1, 9)) + word(ri(0, 6), DIG)])
P(1903, "largestOddNumber", [["num", "string"]], "string",
"""`num` is a large non-negative integer written as a string without leading zeros. Return the largest-valued odd integer that is a non-empty contiguous substring of `num`, as a string, or `""` if none exists.

Constraints: 1 ≤ num.length ≤ 10⁴, `num` has only digits and no leading zeros.""", largestOddNumber,
 [["52"], ["4206"], ["35427"], ["7"], ["8"], ["100000"]]
 + [[str(ri(1, 9)) + word(ri(0, 30), DIG)] for _ in range(3)] + [[str(ri(1, 9)) + word(9999, "02468")], ["1" + word(8000, DIG) + "3"]])

# ---------------- 1921 ----------------
def eliminateMaximum(dist, speed):
    t = sorted((d + s - 1) // s for d, s in zip(dist, speed))
    for i, x in enumerate(t):
        if x <= i: return i
    return len(t)
def em_b(dist, speed):
    best = 0
    for p in permutations(range(len(dist))):
        k = 0
        for minute, i in enumerate(p):
            if any(dist[j] <= minute * speed[j] for j in p[minute:]): break   # someone has arrived
            k += 1
        best = max(best, k)
    return best
check(eliminateMaximum, em_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, 5)])(ri(1, 6)))
P(1921, "eliminateMaximum", [["dist", "number[]"], ["speed", "number[]"]], "number",
"""Monster `i` starts `dist[i]` km from your city and walks toward it at a constant `speed[i]` km per minute. Your weapon is charged at minute 0 and can kill one monster each time it is charged; recharging takes exactly one minute, so you can kill at minutes 0, 1, 2, ... You lose as soon as a monster reaches the city; a monster that arrives at the very moment the weapon is charged still makes you lose. Return how many monsters you kill before losing, or `n` if you kill them all.

Constraints: 1 ≤ n = dist.length = speed.length ≤ 2500, 1 ≤ dist[i], speed[i] ≤ 10⁵.""", eliminateMaximum,
 [[[1, 3, 4], [1, 1, 1]], [[1, 1, 2, 3], [1, 1, 1, 1]], [[3, 2, 4], [5, 3, 2]], [[5], [100000]], [[4, 4, 4, 4, 4], [1, 1, 1, 1, 1]]]
 + [(lambda n: [arr(n, 1, 50), arr(n, 1, 5)])(ri(1, 30)) for _ in range(3)]
 + [[arr(2500, 1, 10**5), arr(2500, 1, 10)], [arr(2000, 10**4, 10**5), [1] * 2000]])

# ---------------- 1927 ----------------
def sumGame(num):
    h = len(num) // 2
    q1, q2 = num[:h].count("?"), num[h:].count("?")
    s1 = sum(int(c) for c in num[:h] if c != "?"); s2 = sum(int(c) for c in num[h:] if c != "?")
    if (q1 + q2) % 2: return True
    return (q1 - q2) * 9 != 2 * (s2 - s1)
def sg_b(num):
    h = len(num) // 2
    q1, q2 = num[:h].count("?"), num[h:].count("?")
    d = sum(int(c) for c in num[:h] if c != "?") - sum(int(c) for c in num[h:] if c != "?")
    @lru_cache(None)
    def alice_wins(a, b, d, alice):
        if a == 0 and b == 0: return d != 0
        res = []
        for g in range(10):
            if a: res.append(alice_wins(a - 1, b, d + g, not alice))
            if b: res.append(alice_wins(a, b - 1, d - g, not alice))
        return any(res) if alice else all(res)
    return alice_wins(q1, q2, d, True)
check(sumGame, sg_b, lambda: [word(2 * ri(1, 3), DIG + "???")], 300)
P(1927, "sumGame", [["num", "string"]], "boolean",
"""`num` is a string of even length made of digits and `'?'`. Alice and Bob take turns, Alice first. On a turn, while some `'?'` remains, the player replaces one `'?'` of their choice with any digit `0`–`9`. When no `'?'` is left the game ends: Bob wins if the sum of the digits in the first half equals the sum in the second half, otherwise Alice wins. Both play optimally. Return `true` if Alice wins.

Constraints: 2 ≤ num.length ≤ 10⁴, num.length is even, `num` has only digits and `'?'`.""", sumGame,
 [["5023"], ["25??"], ["?3295???"], ["??"], ["9?"], ["0??0"], ["????99"]]
 + [[word(2 * ri(1, 15), DIG + "??")] for _ in range(3)]
 + [["?" * 500 + "0" * 4500 + "9" * 500 + "0" * 4500], [word(10**4, DIG + "?")]])

# ---------------- 1936 ----------------
def addRungs(rungs, dist):
    prev = 0; k = 0
    for r in rungs: k += (r - prev - 1) // dist; prev = r
    return k
def ar_b(rungs, dist):
    pos = 0; k = 0; s = set(rungs); top = rungs[-1]
    while pos < top:
        nxt = max([r for r in rungs if pos < r <= pos + dist], default=None)
        if nxt is None: pos += dist; k += 1
        else: pos = nxt
    return k
check(addRungs, ar_b, lambda: [sorted(R.sample(range(1, 30), ri(1, 6))), ri(1, 5)])
P(1936, "addRungs", [["rungs", "number[]"], ["dist", "number"]], "number",
"""A ladder has rungs at the strictly increasing heights `rungs`. You start on the floor at height 0 and want to reach the last rung. You can climb from your current height to a rung only if it is at most `dist` higher. You may add new rungs at any positive integer heights. Return the smallest number of rungs to add.

Constraints: 1 ≤ rungs.length ≤ 2500, 1 ≤ rungs[i] ≤ 10⁹, rungs is strictly increasing, 1 ≤ dist ≤ 10⁹.""", addRungs,
 [[[1, 3, 5, 10], 2], [[3, 6, 8, 10], 3], [[3, 4, 6, 7], 2], [[5], 10], [[1000000000], 1]]
 + [[sorted(R.sample(range(1, 200), ri(1, 20))), ri(1, 20)] for _ in range(3)]
 + [[sorted(R.sample(range(1, 10**9), 2000)), ri(1, 10**4)], [sorted(R.sample(range(1, 10**6), 2500)), 1]])

# ---------------- 1946 ----------------
def maximumNumber(num, change):
    s = list(num); i = 0; n = len(s)
    while i < n and change[int(s[i])] <= int(s[i]): i += 1
    while i < n and change[int(s[i])] >= int(s[i]):
        s[i] = str(change[int(s[i])]); i += 1
    return "".join(s)
def mn_b(num, change):
    best = num
    for i in range(len(num)):
        for j in range(i + 1, len(num) + 1):
            t = num[:i] + "".join(str(change[int(c)]) for c in num[i:j]) + num[j:]
            best = max(best, t)
    return best
check(maximumNumber, mn_b, lambda: [word(ri(1, 7), "0123456789"), arr(10, 0, 9)], 400)
P(1946, "maximumNumber", [["num", "string"], ["change", "number[]"]], "string",
"""`num` is a string of digits and `change` maps each digit `d` to the digit `change[d]`. You may choose one contiguous substring of `num` (or none at all) and replace every digit `d` in it with `change[d]`. Return the largest number, as a string of the same length, that you can obtain.

Constraints: 1 ≤ num.length ≤ 8000, `num` has only digits, change.length = 10, 0 ≤ change[d] ≤ 9.""", maximumNumber,
 [["132", [9, 8, 5, 0, 3, 6, 4, 2, 6, 8]], ["021", [9, 4, 3, 5, 7, 2, 1, 9, 0, 6]], ["5", [1, 4, 7, 5, 3, 2, 5, 6, 9, 4]],
  ["334111", [0, 9, 2, 3, 3, 2, 5, 5, 5, 5]], ["9", [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]]]
 + [[word(ri(1, 30), DIG), arr(10, 0, 9)] for _ in range(3)]
 + [[word(8000, DIG), [d + (1 if d % 3 == 0 and d < 9 else 0) for d in range(10)]], [word(8000, "2345"), [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]]])

# ---------------- 1953 ----------------
def numberOfWeeks(milestones):
    m = max(milestones); rest = sum(milestones) - m
    return m + rest if m <= rest + 1 else 2 * rest + 1
def nw_b(milestones):
    @lru_cache(None)
    def go(cnt, last):
        best = 0
        for i, c in enumerate(cnt):
            if c and i != last:
                t = list(cnt); t[i] -= 1
                best = max(best, 1 + go(tuple(t), i))
        return best
    return go(tuple(milestones), -1)
check(numberOfWeeks, nw_b, lambda: [arr(ri(1, 4), 1, 4)], 150)
P(1953, "numberOfWeeks", [["milestones", "number[]"]], "number",
"""Project `i` has `milestones[i]` milestones. Each week you finish exactly one milestone of some project, and you may never work on the same project in two consecutive weeks. You stop when every milestone is done or when no allowed move remains. Return the largest number of weeks you can work.

Constraints: 1 ≤ milestones.length ≤ 4000, 1 ≤ milestones[i] ≤ 10⁹.""", numberOfWeeks,
 [[[1, 2, 3]], [[5, 2, 1]], [[7]], [[1, 1]], [[1000000000, 1]], [[3, 3, 3]]]
 + [[arr(ri(1, 10), 1, 20)] for _ in range(3)] + [[arr(2000, 1, 10**9)], [[10**9] + arr(4000, 1, 10)]])

# ---------------- 1969 ----------------
def minNonZeroProduct(p):
    m = (1 << p) - 1
    return m % MOD * pow((m - 1) % MOD, (1 << (p - 1)) - 1, MOD) % MOD
def mnzp_b(p):
    # brute over all bit-swap reachable arrays is infeasible; search all multisets reachable for p ≤ 3
    n = (1 << p) - 1; start = tuple(range(1, n + 1)); seen = {start}; q = [start]
    for t in q:
        for i in range(n):
            for j in range(n):
                if i == j: continue
                for b in range(p):
                    if (t[i] >> b & 1) != (t[j] >> b & 1):
                        u = list(t); u[i] ^= 1 << b; u[j] ^= 1 << b; u = tuple(sorted(u))
                        if u not in seen: seen.add(u); q.append(u)
    return min(reduce(lambda a, b: a * b, t) for t in seen if 0 not in t) % MOD
for p in (1, 2, 3): assert minNonZeroProduct(p) == mnzp_b(p)
assert [minNonZeroProduct(p) for p in (1, 2, 3)] == [1, 6, 1512]
P(1969, "minNonZeroProduct", [["p", "number"]], "number",
"""Take the array of all integers from 1 to `2^p - 1`, in binary. You may repeat this operation any number of times: pick two elements `x` and `y` and a bit position, and swap that bit between `x` and `y` (so if `x` has bit `b` set and `y` does not, afterwards `y` has it and `x` does not). Return the smallest positive product of all the elements you can reach, modulo 10⁹ + 7. Take the minimum of the real product before the modulus.

Constraints: 1 ≤ p ≤ 60.""", minNonZeroProduct,
 [[1], [2], [3], [4], [5], [10], [30], [31], [59], [60]])

# ---------------- 1974 ----------------
def minTimeToType(word_):
    cur = "a"; t = 0
    for c in word_:
        d = abs(ord(c) - ord(cur)); t += min(d, 26 - d) + 1; cur = c
    return t
def mttt_b(word_):
    t = 0; cur = 0
    for c in word_:
        tgt = ord(c) - 97; k = 0
        while (cur + k) % 26 != tgt and (cur - k) % 26 != tgt: k += 1
        t += k + 1; cur = tgt
    return t
check(minTimeToType, mttt_b, lambda: [word(ri(1, 10), AZ)])
P(1974, "minTimeToType", [["word", "string"]], "number",
"""A typewriter has the 26 lowercase letters arranged in a circle (`a` next to `b`, ..., `z` next to `a`) and a pointer that starts at `'a'`. Each second you may either move the pointer one letter clockwise or counterclockwise, or type the letter it points to. Return the smallest number of seconds needed to type `word`.

Constraints: 1 ≤ word.length ≤ 10⁴, `word` has only lowercase English letters.""", minTimeToType,
 [["abc"], ["bza"], ["zjpc"], ["a"], ["n"], ["aaaa"]] + [[word(ri(1, 30), AZ)] for _ in range(3)] + [[word(10**4, AZ)]])

# ---------------- 1975 ----------------
def maxMatrixSum(matrix):
    vals = [x for r in matrix for x in r]
    tot = sum(abs(x) for x in vals); neg = sum(x < 0 for x in vals)
    if neg % 2 == 0: return tot
    return tot - 2 * min(abs(x) for x in vals)
def mms_b(matrix):
    n = len(matrix); cells = [(i, j) for i in range(n) for j in range(n)]
    seen = {0}; q = [0]
    for m in q:
        for i, j in cells:
            for a, b in ((i + 1, j), (i, j + 1)):
                if a < n and b < n:
                    u = m ^ (1 << (i * n + j)) ^ (1 << (a * n + b))
                    if u not in seen: seen.add(u); q.append(u)
    return max(sum(-matrix[i][j] if m >> (i * n + j) & 1 else matrix[i][j] for i, j in cells) for m in seen)
check(maxMatrixSum, mms_b, lambda: (lambda n: [grid(n, n, -5, 5)])(ri(2, 3)), 100)
P(1975, "maxMatrixSum", [["matrix", "number[][]"]], "number",
"""You are given an `n x n` integer matrix. In one operation you pick two cells that share an edge and multiply both of their values by -1. Return the largest possible sum of all elements after any number of operations.

Constraints: 2 ≤ n ≤ 40, -10⁵ ≤ matrix[i][j] ≤ 10⁵.""", maxMatrixSum,
 [[[[1, -1], [-1, 1]]], [[[1, 2, 3], [-1, -2, -3], [1, 2, 3]]], [[[-1, 0], [-1, -1]]], [[[-5, -5], [-5, -5]]], [[[2, -3], [4, 5]]]]
 + [(lambda n: [grid(n, n, -20, 20)])(ri(2, 6)) for _ in range(3)] + [[grid(40, 40, -10**5, 10**5)], [grid(35, 35, -10**5, -1)]])

# ---------------- 2007 ----------------
def findOriginalArray(changed):
    if len(changed) % 2: return []
    cnt = Counter(changed); out = []
    for x in sorted(cnt):
        if x == 0:
            if cnt[0] % 2: return []
            out += [0] * (cnt[0] // 2); continue
        c = cnt[x]
        if c == 0: continue
        if cnt[2 * x] < c: return []
        cnt[2 * x] -= c; out += [x] * c
    return out
def foa_b(changed):
    n = len(changed)
    if n % 2: return []
    for idx in combinations(range(n), n // 2):
        o = [changed[i] for i in idx]
        if Counter(o + [2 * x for x in o]) == Counter(changed): return sorted(o)
    return []
def doubled(n, hi):
    o = arr(n, 0, hi); a = o + [2 * x for x in o]; R.shuffle(a); return a
check(lambda c: sorted(findOriginalArray(c)), foa_b, lambda: [arr(ri(1, 8), 0, 8)])
check(lambda c: sorted(findOriginalArray(c)), foa_b, lambda: [doubled(ri(1, 4), 6)])
P(2007, "findOriginalArray", [["changed", "number[]"]], "number[]",
"""An array `original` was turned into `changed` by appending twice the value of every element of `original` and then shuffling the result. Given `changed`, return `original` (in any order), or an empty array if `changed` cannot have been formed this way.

Constraints: 1 ≤ changed.length ≤ 3002, 0 ≤ changed[i] ≤ 10⁵.""", findOriginalArray,
 [[[1, 3, 4, 2, 6, 8]], [[6, 3, 0, 1]], [[1]], [[0, 0, 0, 0]], [[0, 0, 0]], [[2, 1, 2, 4, 2, 4]], [[4, 2, 2, 1]]]
 + [[doubled(ri(1, 15), 20)] for _ in range(3)] + [[arr(ri(2, 20), 0, 10)] for _ in range(2)]
 + [[doubled(1500, 5 * 10**4)], [doubled(1500, 50) + [7, 29]]], cmp="sorted")

# ---------------- 2027 ----------------
def minimumMoves(s):
    i = k = 0
    while i < len(s):
        if s[i] == "X": k += 1; i += 3
        else: i += 1
    return k
def mm_b(s):
    n = len(s); dist = {s: 0}; q = [s]
    for t in q:
        if "X" not in t: return dist[t]
        for i in range(n - 2):
            u = t[:i] + "OOO" + t[i + 3:]
            if u not in dist: dist[u] = dist[t] + 1; q.append(u)
check(minimumMoves, mm_b, lambda: [word(ri(3, 9), "XO")])
P(2027, "minimumMoves", [["s", "string"]], "number",
"""`s` is a string of `'X'` and `'O'`. One move picks three consecutive characters and turns all of them into `'O'` (characters that are already `'O'` stay `'O'`). Return the smallest number of moves that turns every character into `'O'`.

Constraints: 3 ≤ s.length ≤ 10⁴, `s` has only `'X'` and `'O'`.""", minimumMoves,
 [["XXX"], ["XXOX"], ["OOOO"], ["XOXOXO"], ["OOX"], ["XOOOX"]] + [[word(ri(3, 40), "XO")] for _ in range(3)] + [[word(10**4, "XOO")], ["X" * 10**4]])

# ---------------- 2029 ----------------
def stoneGameIX(stones):
    c = [0, 0, 0]
    for x in stones: c[x % 3] += 1
    if c[0] % 2 == 0: return c[1] >= 1 and c[2] >= 1
    return abs(c[1] - c[2]) > 2
def sg9_b(stones):
    c = [0, 0, 0]
    for x in stones: c[x % 3] += 1
    @lru_cache(None)
    def win(c0, c1, c2, s):   # player to move wins?
        if c0 + c1 + c2 == 0: return None
        res = []
        for r, cnt in ((0, c0), (1, c1), (2, c2)):
            if not cnt: continue
            ns = (s + r) % 3
            if ns == 0: res.append("lose"); continue
            nc = [c0, c1, c2]; nc[r] -= 1
            w = win(*nc, ns)
            res.append("bob_end" if w is None else ("win" if not w else "lose"))
        return res
    def alice(c0, c1, c2, s, turn):
        if c0 + c1 + c2 == 0: return False
        outs = []
        for r, cnt in ((0, c0), (1, c1), (2, c2)):
            if not cnt: continue
            ns = (s + r) % 3
            if ns == 0: outs.append(turn == 1); continue
            nc = [c0, c1, c2]; nc[r] -= 1
            outs.append(alice(*nc, ns, 1 - turn))
        return any(outs) if turn == 0 else all(outs)
    alice = lru_cache(None)(alice)
    return alice(c[0], c[1], c[2], 0, 0)
check(stoneGameIX, sg9_b, lambda: [arr(ri(1, 12), 1, 12)], 400)
P(2029, "stoneGameIX", [["stones", "number[]"]], "boolean",
"""Alice and Bob play with a row of stones; `stones[i]` is the value of stone `i`. They take turns, Alice first, and each turn the player removes any one remaining stone. A player loses if, right after their removal, the total value of all stones removed so far (by both players) is divisible by 3. If all stones are removed without that happening, Bob wins. Both play optimally. Return `true` if Alice wins.

Constraints: 1 ≤ stones.length ≤ 10⁴, 1 ≤ stones[i] ≤ 10⁴.""", stoneGameIX,
 [[[2, 1]], [[2]], [[5, 1, 2, 4, 3]], [[3, 3]], [[1, 1, 1, 1, 3]], [[3, 1, 1, 1, 1, 1]]]
 + [[arr(ri(1, 20), 1, 30)] for _ in range(4)] + [[arr(5000, 1, 10**4)], [[3] * 3 + [1] * 4000 + [2] * 3000]])

# ---------------- 2037 ----------------
def minMovesToSeat(seats, students): return sum(abs(a - b) for a, b in zip(sorted(seats), sorted(students)))
def mmts_b(seats, students): return min(sum(abs(a - b) for a, b in zip(p, students)) for p in permutations(seats))
check(minMovesToSeat, mmts_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, 10)])(ri(1, 6)))
P(2037, "minMovesToSeat", [["seats", "number[]"], ["students", "number[]"]], "number",
"""There are `n` seats and `n` students on a line; `seats[i]` and `students[j]` are positions (several may share a position). Moving a student one step left or right costs one move. Return the smallest number of moves so that every student sits in a different seat.

Constraints: 1 ≤ n ≤ 3000, 1 ≤ seats[i], students[j] ≤ 10⁴.""", minMovesToSeat,
 [[[3, 1, 5], [2, 7, 4]], [[4, 1, 5, 9], [1, 3, 2, 6]], [[2, 2, 6, 6], [1, 3, 2, 6]], [[7], [7]], [[1], [10000]]]
 + [(lambda n: [arr(n, 1, 50), arr(n, 1, 50)])(ri(1, 30)) for _ in range(3)] + [[arr(3000, 1, 10**4), arr(3000, 1, 10**4)]])

# ---------------- 2038 ----------------
def winnerOfGame(colors):
    a = b = 0
    for i in range(1, len(colors) - 1):
        if colors[i - 1] == colors[i] == colors[i + 1]:
            if colors[i] == "A": a += 1
            else: b += 1
    return a > b
def wog_b(colors):
    @lru_cache(None)
    def win(s, p):   # player p ('A' Alice / 'B' Bob) to move wins?
        for i in range(1, len(s) - 1):
            if s[i - 1] == s[i] == s[i + 1] == p:
                if not win(s[:i] + s[i + 1:], "B" if p == "A" else "A"): return True
        return False
    return win(colors, "A")
check(winnerOfGame, wog_b, lambda: [word(ri(1, 10), "AB")], 300)
P(2038, "winnerOfGame", [["colors", "string"]], "boolean",
"""A row of pieces is given as a string of `'A'` and `'B'`. Alice and Bob alternate turns, Alice first. On her turn Alice must remove one `'A'` whose left and right neighbours are both `'A'`; on his turn Bob must remove one `'B'` whose neighbours are both `'B'`. Pieces at either end can never be removed. A player who cannot move loses. Both play optimally. Return `true` if Alice wins.

Constraints: 1 ≤ colors.length ≤ 2·10⁴, `colors` has only `'A'` and `'B'`.""", winnerOfGame,
 [["AAABABB"], ["AA"], ["ABBBBBBBAAA"], ["A"], ["AAAABBBB"], ["AAAAABBBB"]]
 + [[word(ri(1, 40), "AB")] for _ in range(3)] + [[word(2 * 10**4, "AAB")], ["".join(R.choice(["AAA", "BBB", "AB"]) for _ in range(6000))]])

# ---------------- 2078 ----------------
def maxDistance(colors):
    n = len(colors); best = 0
    for i in range(n):
        if colors[i] != colors[0]: best = max(best, i)
        if colors[i] != colors[-1]: best = max(best, n - 1 - i)
    return best
def md_b(colors):
    n = len(colors)
    return max(j - i for i in range(n) for j in range(i, n) if colors[i] != colors[j])
check(maxDistance, md_b, lambda: (lambda n: [(lambda a: a if len(set(a)) > 1 else a + [a[0] + 1])(arr(n, 0, 3))])(ri(1, 8)))
def mdCase(n, hi):
    a = arr(n, 0, hi)
    if len(set(a)) == 1: a[R.randrange(n)] = a[0] + 1
    return a
P(2078, "maxDistance", [["colors", "number[]"]], "number",
"""Houses stand in a row and `colors[i]` is the colour of house `i`. Return the largest distance `|i - j|` between two houses with different colours. At least two colours appear.

Constraints: 2 ≤ colors.length ≤ 6000, 0 ≤ colors[i] ≤ 100, not all colours are equal.""", maxDistance,
 [[[1, 1, 1, 6, 1, 1, 1]], [[1, 8, 3, 8, 3]], [[0, 1]], [[4, 4, 4, 5, 4]], [[2, 9, 9, 9, 2]]]
 + [[mdCase(ri(2, 30), 3)] for _ in range(3)] + [[[7] * 3000 + [3] + [7] * 2999], [mdCase(5000, 100)]])

dump(__file__)

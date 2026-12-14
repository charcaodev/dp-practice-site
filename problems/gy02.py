from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 1053 Previous Permutation With One Swap ----------------
def prevPermOpt1(arr):
    a = arr[:]; n = len(a); i = n - 2
    while i >= 0 and a[i] <= a[i + 1]: i -= 1
    if i < 0: return a
    j = n - 1
    while a[j] >= a[i]: j -= 1
    while j - 1 > i and a[j - 1] == a[j]: j -= 1
    a[i], a[j] = a[j], a[i]
    return a
def ppo_b(arr):
    best = None
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            b = arr[:]; b[i], b[j] = b[j], b[i]
            if b < arr and (best is None or b > best): best = b
    return best if best is not None else arr
check(prevPermOpt1, ppo_b, lambda: [arr(ri(1, 7), 1, 4)], 400)
P(1053, "prevPermOpt1", [["arr", "number[]"]], "number[]",
"""You may swap two entries of `arr` (one swap only). Among all arrays you can get this way that are lexicographically smaller than `arr`, return the lexicographically largest one. If no swap gives a smaller array, return `arr` unchanged.

Constraints: 1 ≤ arr.length ≤ 2000, 1 ≤ arr[i] ≤ 10⁴.""", prevPermOpt1,
 [[[3, 2, 1]], [[1, 1, 5]], [[1, 9, 4, 6, 7]], [[3, 1, 1, 3]], [[7]], [[2, 2, 2]]]
 + [[arr(ri(2, 30), 1, 6)] for _ in range(4)] + [[arr(2000, 1, 10**4)], [sorted(arr(2000, 1, 10**4))]])

# ---------------- 1058 Minimize Rounding Error to Meet Target ----------------
def minimizeError(prices, target):
    fl, fr = 0, []
    for p in prices:
        a, b = p.split(".")
        fl += int(a); f = int(b)
        if f: fr.append(f)
    c = target - fl
    if c < 0 or c > len(fr): return "-1"
    fr.sort(reverse=True)
    err = sum(1000 - f for f in fr[:c]) + sum(fr[c:])
    return f"{err // 1000}.{err % 1000:03d}"
def me_b(prices, target):
    best = None
    vals = [(int(p.split(".")[0]), int(p.split(".")[1])) for p in prices]
    for ch in product([0, 1], repeat=len(vals)):
        s = err = 0
        for (a, f), c in zip(vals, ch):
            if c and f: s += a + 1; err += 1000 - f
            else: s += a; err += f
        if s == target and (best is None or err < best): best = err
    return "-1" if best is None else f"{best // 1000}.{best % 1000:03d}"
def price(hi): return f"{ri(0, hi)}.{R.choice([0, 0, ri(1, 999)]):03d}" if R.random() < .9 else f"{ri(0, hi)}.000"
check(minimizeError, me_b, lambda: [[price(5) for _ in range(ri(1, 6))], ri(0, 20)], 400)
def meCase(n, hi):
    ps = [price(hi) for _ in range(n)]
    fl = sum(int(p.split(".")[0]) for p in ps); nz = sum(p[-3:] != "000" for p in ps)
    return [ps, fl + ri(0, nz) if R.random() < .85 else fl + ri(-3, nz + 3)]
P(1058, "minimizeError", [["prices", "string[]"], ["target", "number"]], "string",
"""Each price is a string with exactly three decimal places. Round every price either down (floor) or up (ceil) so that the rounded prices add up to exactly `target`. The rounding error is the sum of `|rounded - price|` over all prices.

Return the smallest possible rounding error as a string with exactly three decimal places (for example `"1.250"`). If no rounding reaches `target`, return `"-1"`.

Constraints: 1 ≤ prices.length ≤ 500, each price is between 0.000 and 1000.000, 0 ≤ target ≤ 10⁶.""", minimizeError,
 [[["0.700", "2.800", "4.900"], 8], [["1.500", "2.500", "3.500"], 10], [["1.500", "2.500", "3.500"], 9],
  [["5.000"], 5], [["0.001"], 0], [["0.999", "0.999"], 2]]
 + [meCase(ri(2, 20), 20) for _ in range(4)] + [meCase(500, 1000), meCase(500, 1000)])

# ---------------- 1090 Largest Values From Labels ----------------
def largestValsFromLabels(values, labels, numWanted, useLimit):
    used = Counter(); s = took = 0
    for v, l in sorted(zip(values, labels), reverse=True):
        if took == numWanted: break
        if used[l] < useLimit: used[l] += 1; s += v; took += 1
    return s
def lvl_b(values, labels, numWanted, useLimit):
    n = len(values); best = 0
    for m in range(1 << n):
        idx = [i for i in range(n) if m >> i & 1]
        if len(idx) > numWanted: continue
        if any(v > useLimit for v in Counter(labels[i] for i in idx).values()): continue
        best = max(best, sum(values[i] for i in idx))
    return best
check(largestValsFromLabels, lvl_b, lambda: (lambda n: [arr(n, 0, 9), arr(n, 0, 3), ri(1, n), ri(1, n)])(ri(1, 8)))
P(1090, "largestValsFromLabels", [["values", "number[]"], ["labels", "number[]"], ["numWanted", "number"], ["useLimit", "number"]], "number",
"""Item `i` has value `values[i]` and label `labels[i]`. Choose a set of items with at most `numWanted` items in total and at most `useLimit` items of any one label. Return the largest possible sum of the chosen values (the empty set scores 0).

Constraints: 1 ≤ values.length = labels.length ≤ 2000, 0 ≤ values[i], labels[i] ≤ 2·10⁴, 1 ≤ numWanted, useLimit ≤ values.length.""", largestValsFromLabels,
 [[[5, 4, 3, 2, 1], [1, 1, 2, 2, 3], 3, 1], [[5, 4, 3, 2, 1], [1, 3, 3, 3, 2], 3, 2], [[9, 8, 8, 7, 6], [0, 0, 0, 1, 1], 3, 1],
  [[0], [0], 1, 1], [[4, 4, 4], [1, 1, 1], 3, 3]]
 + [(lambda n: [arr(n, 0, 50), arr(n, 0, 5), ri(1, n), ri(1, n)])(ri(2, 30)) for _ in range(4)]
 + [[arr(2000, 0, 2 * 10**4), arr(2000, 0, 300), 700, 3], [arr(1500, 0, 2 * 10**4), arr(1500, 0, 2 * 10**4), 1500, 1]])

# ---------------- 1144 Decrease Elements To Make Array Zigzag ----------------
def movesToMakeZigzag(nums):
    n = len(nums); res = []
    for p in (0, 1):
        c = 0
        for i in range(p, n, 2):
            m = min(nums[i - 1] if i > 0 else 10**9, nums[i + 1] if i + 1 < n else 10**9)
            c += max(0, nums[i] - m + 1)
        res.append(c)
    return min(res)
def mz_b(nums):
    n = len(nums); best = None
    for b in product(*[range(0, x + 1) for x in nums]):
        z1 = all(b[i] > b[i + 1] if i % 2 == 0 else b[i] < b[i + 1] for i in range(n - 1))
        z2 = all(b[i] < b[i + 1] if i % 2 == 0 else b[i] > b[i + 1] for i in range(n - 1))
        if z1 or z2:
            c = sum(x - y for x, y in zip(nums, b))
            if best is None or c < best: best = c
    return best
check(movesToMakeZigzag, mz_b, lambda: [arr(ri(1, 5), 1, 5)])
P(1144, "movesToMakeZigzag", [["nums", "number[]"]], "number",
"""One move decreases any element of `nums` by 1. An array is a *zigzag* if either every even-indexed element is greater than its neighbours (`A[0] > A[1] < A[2] > A[3] < ...`) or every odd-indexed element is greater than its neighbours (`A[0] < A[1] > A[2] < A[3] > ...`). Return the minimum number of moves that turn `nums` into a zigzag array.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 1000.""", movesToMakeZigzag,
 [[[1, 2, 3]], [[9, 6, 1, 6, 2]], [[2, 7, 10, 9, 8, 9]], [[5]], [[4, 4]], [[3, 3, 3, 3, 3]]]
 + [[arr(ri(2, 30), 1, 20)] for _ in range(4)] + [[arr(1000, 1, 1000)], [[1000] * 1000]])

# ---------------- 1196 How Many Apples Can You Put into the Basket ----------------
def maxNumberOfApples(weight):
    s = c = 0
    for w in sorted(weight):
        if s + w > 5000: break
        s += w; c += 1
    return c
def mna_b(weight):
    return max(len(c) for k in range(len(weight) + 1) for c in combinations(weight, k) if sum(c) <= 5000)
check(maxNumberOfApples, mna_b, lambda: [arr(ri(1, 8), 1, 2000)])
P(1196, "maxNumberOfApples", [["weight", "number[]"]], "number",
"""A basket holds at most 5000 units of weight. `weight[i]` is the weight of apple `i`. Return the largest number of apples you can put into the basket.

Constraints: 1 ≤ weight.length ≤ 1000, 1 ≤ weight[i] ≤ 1000.""", maxNumberOfApples,
 [[[100, 200, 150, 1000]], [[900, 950, 800, 1000, 700, 800]], [[1000, 1000, 1000, 1000, 1000, 1]], [[1]], [[1000] * 6]]
 + [[arr(ri(2, 40), 1, 1000)] for _ in range(3)] + [[arr(1000, 1, 1000)], [arr(1000, 1, 10)]])

# ---------------- 1217 Minimum Cost to Move Chips to The Same Position ----------------
def minCostToMoveChips(position):
    o = sum(p & 1 for p in position)
    return min(o, len(position) - o)
def mcc_b(position):
    return min(sum((p - t) % 2 for p in position) for t in range(min(position), max(position) + 1))
check(minCostToMoveChips, mcc_b, lambda: [arr(ri(1, 8), 1, 12)])
P(1217, "minCostToMoveChips", [["position", "number[]"]], "number",
"""Chip `i` sits at `position[i]` on a number line (several chips may share a position). Moving one chip by 2 in either direction is free; moving it by 1 costs 1. Return the minimum total cost to bring all chips to one position.

Constraints: 1 ≤ position.length ≤ 100, 1 ≤ position[i] ≤ 10⁹.""", minCostToMoveChips,
 [[[1, 2, 3]], [[2, 2, 2, 3, 3]], [[1, 1000000000]], [[7]], [[4, 6, 8]]]
 + [[arr(ri(2, 20), 1, 30)] for _ in range(3)] + [[arr(100, 1, 10**9)], [arr(100, 1, 10**9)]])

# ---------------- 1221 Split a String in Balanced Strings ----------------
def balancedStringSplit(s):
    b = c = 0
    for ch in s:
        b += 1 if ch == "L" else -1
        c += b == 0
    return c
def bss_b(s):
    n = len(s); dp = [-1] * (n + 1); dp[0] = 0
    for j in range(1, n + 1):
        for i in range(j):
            t = s[i:j]
            if dp[i] >= 0 and t.count("L") == t.count("R"): dp[j] = max(dp[j], dp[i] + 1)
    return dp[n]
def balanced(m):
    a = list("L" * m + "R" * m); R.shuffle(a); return "".join(a)
check(balancedStringSplit, bss_b, lambda: [balanced(ri(1, 6))])
P(1221, "balancedStringSplit", [["s", "string"]], "number",
"""A string of `'L'` and `'R'` characters is *balanced* if it has as many `'L'` as `'R'`. The given `s` is balanced. Split `s` into the largest possible number of non-empty contiguous pieces that are each balanced, and return that number.

Constraints: 2 ≤ s.length ≤ 1000, s is balanced.""", balancedStringSplit,
 [["RLRRLLRLRL"], ["RLRRRLLRLL"], ["LLLLRRRR"], ["LR"], ["RLRLRLRL"]]
 + [[balanced(ri(2, 20))] for _ in range(3)] + [[balanced(500)], ["LR" * 250 + "R" * 250 + "L" * 250]])

# ---------------- 1247 Minimum Swaps to Make Strings Equal ----------------
def minimumSwap(s1, s2):
    xy = sum(a == "x" and b == "y" for a, b in zip(s1, s2))
    yx = sum(a == "y" and b == "x" for a, b in zip(s1, s2))
    if (xy + yx) % 2: return -1
    return xy // 2 + yx // 2 + 2 * (xy % 2)
def ms_b(s1, s2):
    seen = {(s1, s2)}; q = deque([(s1, s2, 0)]); n = len(s1)
    while q:
        a, b, d = q.popleft()
        if a == b: return d
        for i in range(n):
            for j in range(n):
                x, y = list(a), list(b); x[i], y[j] = y[j], x[i]
                st = ("".join(x), "".join(y))
                if st not in seen: seen.add(st); q.append((st[0], st[1], d + 1))
    return -1
check(minimumSwap, ms_b, lambda: (lambda n: [word(n, "xy"), word(n, "xy")])(ri(1, 4)))
P(1247, "minimumSwap", [["s1", "string"], ["s2", "string"]], "number",
"""Two strings of equal length contain only `'x'` and `'y'`. In one swap you exchange `s1[i]` with `s2[j]` for any indices `i` and `j`. Return the minimum number of swaps that make the two strings equal, or -1 if it cannot be done.

Constraints: 1 ≤ s1.length = s2.length ≤ 1000, both strings contain only 'x' and 'y'.""", minimumSwap,
 [["xx", "yy"], ["xy", "yx"], ["xx", "xy"], ["xxyyxyxyxx", "xyyxyxxxyx"], ["y", "y"], ["xyxy", "yxyx"]]
 + [(lambda n: [word(n, "xy"), word(n, "xy")])(ri(2, 30)) for _ in range(3)] + [[word(1000, "xy"), word(1000, "xy")], [word(999, "xy"), word(999, "xy")]])

# ---------------- 1253 Reconstruct a 2-Row Binary Matrix ----------------
def reconstructMatrix(upper, lower, colsum):
    two = colsum.count(2); one = colsum.count(1)
    u = upper - two
    if u < 0 or lower - two < 0 or u + lower - two != one: return []
    top, bot = [], []
    for c in colsum:
        if c == 2: top.append(1); bot.append(1)
        elif c == 0: top.append(0); bot.append(0)
        elif u > 0: top.append(1); bot.append(0); u -= 1
        else: top.append(0); bot.append(1)
    return [top, bot]
def rm_b(upper, lower, colsum):
    best = None
    for t in product([0, 1], repeat=len(colsum)):
        b = [c - x for c, x in zip(colsum, t)]
        if all(0 <= x <= 1 for x in b) and sum(t) == upper and sum(b) == lower:
            if best is None or list(t) > best[0]: best = [list(t), b]
    return best or []
check(reconstructMatrix, rm_b, lambda: [ri(0, 5), ri(0, 5), arr(ri(1, 6), 0, 2)], 400)
def rmCase(n):
    cs = arr(n, 0, 2); t = [1 if c == 2 else (ri(0, 1) if c == 1 else 0) for c in cs]
    u = sum(t); l = sum(cs) - u
    if R.random() < .3: u += ri(-2, 2)
    return [max(0, u), l, cs]
P(1253, "reconstructMatrix", [["upper", "number"], ["lower", "number"], ["colsum", "number[]"]], "number[][]",
"""Build a binary matrix with 2 rows and `n = colsum.length` columns such that the top row contains exactly `upper` ones, the bottom row exactly `lower` ones, and column `j` contains exactly `colsum[j]` ones.

If several matrices work, return the one whose top row is lexicographically largest (put the top row's ones as far left as possible). Return the matrix as `[topRow, bottomRow]`, or an empty array if no matrix works.

Constraints: 1 ≤ colsum.length ≤ 2000, 0 ≤ upper, lower ≤ colsum.length, 0 ≤ colsum[j] ≤ 2.""", reconstructMatrix,
 [[2, 1, [1, 1, 1]], [2, 3, [2, 2, 1, 1]], [5, 5, [2, 1, 2, 0, 1, 0, 1, 2, 0, 1]], [0, 0, [0, 0]], [1, 0, [2]], [0, 1, [1]]]
 + [rmCase(ri(3, 30)) for _ in range(4)] + [rmCase(2000), rmCase(2000)])

# ---------------- 1282 Group the People Given the Group Size They Belong To ----------------
def groupThePeople(groupSizes):
    by = defaultdict(list)
    for i, s in enumerate(groupSizes): by[s].append(i)
    out = []
    for s, ids in by.items():
        for k in range(0, len(ids), s): out.append(ids[k:k + s])
    return sorted(out)
def gtp_b(groupSizes):
    cur, out = {}, []
    for i, s in enumerate(groupSizes):
        cur.setdefault(s, []).append(i)
        if len(cur[s]) == s: out.append(cur.pop(s))
    out.sort(key=lambda g: g[0]); return out
def gtpCase(n):
    a = [0] * n; idx = list(range(n)); R.shuffle(idx); k = 0
    while k < n:
        s = ri(1, min(n - k, 6))
        for i in idx[k:k + s]: a[i] = s
        k += s
    return [a]
check(groupThePeople, gtp_b, lambda: gtpCase(ri(1, 12)))
P(1282, "groupThePeople", [["groupSizes", "number[]"]], "number[][]",
"""People are numbered `0` to `n - 1`, and person `i` must be in a group of exactly `groupSizes[i]` people. Every person is in exactly one group. The input always admits a valid grouping.

To make the answer unique, form groups this way: for each size `s`, take the people whose size is `s` in increasing order and cut them into consecutive blocks of `s`. Return all groups, each listed in increasing order, with the groups sorted by their first member.

Constraints: 1 ≤ groupSizes.length ≤ 2000, 1 ≤ groupSizes[i] ≤ groupSizes.length.""", groupThePeople,
 [[[3, 3, 3, 3, 3, 1, 3]], [[2, 1, 3, 3, 3, 2]], [[2, 2, 2, 2]], [[1]], [[4, 4, 4, 4]]]
 + [gtpCase(ri(5, 40)) for _ in range(4)] + [gtpCase(2000), [[2000] * 2000]])

# ---------------- 1296 Divide Array in Sets of K Consecutive Numbers ----------------
def isPossibleDivide(nums, k):
    if len(nums) % k: return False
    c = Counter(nums)
    for x in sorted(c):
        m = c[x]
        if m == 0: continue
        for y in range(x, x + k):
            if c[y] < m: return False
            c[y] -= m
    return True
def ipd_b(nums, k):
    if len(nums) % k: return False
    def go(rest):
        if not rest: return True
        first, others = rest[0], rest[1:]
        for comb in combinations(range(len(others)), k - 1):
            g = sorted([first] + [others[i] for i in comb])
            if all(g[i] + 1 == g[i + 1] for i in range(k - 1)):
                if go([others[i] for i in range(len(others)) if i not in comb]): return True
        return False
    return go(nums)
def ipdCase(g, k, lo, hi, bad=False):
    a = []
    for _ in range(g):
        s = ri(lo, hi); a += list(range(s, s + k))
    if bad: a[ri(0, len(a) - 1)] += R.choice([-1, 1])
    R.shuffle(a); return [a, k]
check(isPossibleDivide, ipd_b, lambda: ipdCase(ri(1, 3), ri(1, 3), 1, 5, R.random() < .5))
check(isPossibleDivide, ipd_b, lambda: [arr(ri(1, 8), 1, 6), ri(1, 4)])
P(1296, "isPossibleDivide", [["nums", "number[]"], ["k", "number"]], "boolean",
"""Decide whether `nums` can be split into groups of exactly `k` elements each, where every group consists of `k` consecutive integers (`x, x+1, ..., x+k-1`). Every element must be used exactly once.

Constraints: 1 ≤ k ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹.""", isPossibleDivide,
 [[[1, 2, 3, 3, 4, 4, 5, 6], 4], [[3, 2, 1, 2, 3, 4, 3, 4, 5, 9, 10, 11], 3], [[1, 2, 3, 4], 3], [[5], 1], [[2, 2, 3, 3], 2], [[1, 1, 2, 3], 2]]
 + [ipdCase(ri(2, 8), ri(2, 4), 1, 10, R.random() < .5) for _ in range(4)]
 + [ipdCase(800, 3, 1, 2000), ipdCase(200, 10, 1, 10**9 - 20, True)])

# ---------------- 1323 Maximum 69 Number ----------------
def maximum69Number(num):
    return int(str(num).replace("6", "9", 1))
def m69_b(num):
    s = str(num); best = num
    for i in range(len(s)):
        t = s[:i] + ("9" if s[i] == "6" else "6") + s[i + 1:]
        best = max(best, int(t))
    return best
check(maximum69Number, m69_b, lambda: [int(word(ri(1, 4), "69"))])
P(1323, "maximum69Number", [["num", "number"]], "number",
"""`num` is a positive integer whose digits are all 6 or 9. You may change at most one digit (a 6 into a 9 or a 9 into a 6). Return the largest number you can get.

Constraints: 1 ≤ num ≤ 10⁴, every digit of num is 6 or 9.""", maximum69Number,
 [[9669], [9996], [9999], [6], [6666], [9]] + [[int(word(ri(1, 4), "69"))] for _ in range(4)])

# ---------------- 1328 Break a Palindrome ----------------
def breakPalindrome(palindrome):
    n = len(palindrome)
    if n == 1: return ""
    for i in range(n // 2):
        if palindrome[i] != "a": return palindrome[:i] + "a" + palindrome[i + 1:]
    return palindrome[:-1] + "b"
def bp_b(palindrome):
    best = None
    for i in range(len(palindrome)):
        for c in AZ:
            if c == palindrome[i]: continue
            t = palindrome[:i] + c + palindrome[i + 1:]
            if t != t[::-1] and (best is None or t < best): best = t
    return best or ""
def pal(n, abc):
    h = word(n // 2, abc); return h + (word(1, abc) if n % 2 else "") + h[::-1]
check(breakPalindrome, bp_b, lambda: [pal(ri(1, 6), "abc")])
P(1328, "breakPalindrome", [["palindrome", "string"]], "string",
"""Given a palindrome of lowercase letters, replace exactly one character with a different lowercase letter so that the result is not a palindrome and is lexicographically as small as possible. Return that string, or `""` if no replacement can make it a non-palindrome.

Constraints: 1 ≤ palindrome.length ≤ 1000, palindrome consists of lowercase English letters and is a palindrome.""", breakPalindrome,
 [["abccba"], ["a"], ["aba"], ["aa"], ["zzz"], ["aaaa"]]
 + [[pal(ri(2, 20), R.choice(["ab", "abc", AZ]))] for _ in range(4)] + [[pal(1000, "ab")], ["a" * 999]])

# ---------------- 1330 Reverse Subarray To Maximize Array Value ----------------
def maxValueAfterReverse(nums):
    a = nums; n = len(a)
    tot = sum(abs(a[i] - a[i + 1]) for i in range(n - 1)); best = 0
    mx, mn = -10**18, 10**18
    for i in range(n - 1):
        x, y = a[i], a[i + 1]; d = abs(x - y)
        best = max(best, abs(a[0] - y) - d, abs(a[-1] - x) - d)
        mx = max(mx, min(x, y)); mn = min(mn, max(x, y))
    best = max(best, 2 * (mx - mn))
    return tot + best
def mvr_b(nums):
    def v(a): return sum(abs(a[i] - a[i + 1]) for i in range(len(a) - 1))
    n = len(nums)
    return max(v(nums[:i] + nums[i:j + 1][::-1] + nums[j + 1:]) for i in range(n) for j in range(i, n))
check(maxValueAfterReverse, mvr_b, lambda: [arr(ri(1, 8), -10, 10)], 500)
P(1330, "maxValueAfterReverse", [["nums", "number[]"]], "number",
"""The value of an array is the sum of `|nums[i] - nums[i + 1]|` over all adjacent pairs. You may reverse one contiguous subarray of `nums` at most once. Return the largest value the array can have afterwards.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁵ ≤ nums[i] ≤ 10⁵.""", maxValueAfterReverse,
 [[[2, 3, 1, 5, 4]], [[2, 4, 9, 24, 2, 1, 10]], [[1, 2, 3, 4]], [[5]], [[7, 7, 7]], [[-3, 4]]]
 + [[arr(ri(2, 40), -100, 100)] for _ in range(4)] + [[arr(3000, -10**5, 10**5)], [sorted(arr(1000, -10**5, 10**5))]])

# ---------------- 1400 Construct K Palindrome Strings ----------------
def canConstruct(s, k):
    return k <= len(s) and sum(v & 1 for v in Counter(s).values()) <= k
def cc_b(s, k):
    n = len(s)
    for asg in product(range(k), repeat=n):
        gs = [Counter() for _ in range(k)]
        for ch, g in zip(s, asg): gs[g][ch] += 1
        if all(sum(g.values()) > 0 and sum(v & 1 for v in g.values()) <= 1 for g in gs): return True
    return False
check(canConstruct, cc_b, lambda: [word(ri(1, 6), "abc"), ri(1, 4)])
P(1400, "canConstruct", [["s", "string"], ["k", "number"]], "boolean",
"""Decide whether you can use every character of `s` exactly once to build exactly `k` non-empty palindrome strings.

Constraints: 1 ≤ s.length ≤ 5000, s consists of lowercase English letters, 1 ≤ k ≤ 10⁵.""", canConstruct,
 [["annabelle", 2], ["leetcode", 3], ["true", 4], ["a", 2], ["aabb", 1], ["abc", 2]]
 + [[word(ri(5, 40), "abcdef"), ri(1, 10)] for _ in range(4)]
 + [[word(5000, AZ), 20], [word(5000, AZ), 26], [word(5000, "ab"), 100000]])

# ---------------- 1403 Minimum Subsequence in Non-Increasing Order ----------------
def minSubsequence(nums):
    a = sorted(nums, reverse=True); tot = sum(a); s = 0; out = []
    for x in a:
        out.append(x); s += x
        if s > tot - s: return out
def msq_b(nums):
    tot = sum(nums); best = None
    for m in range(1, 1 << len(nums)):
        c = [nums[i] for i in range(len(nums)) if m >> i & 1]; s = sum(c)
        if s > tot - s:
            key = (len(c), -s)
            if best is None or key < best[0]: best = (key, sorted(c, reverse=True))
    return best[1]
check(minSubsequence, msq_b, lambda: [arr(ri(1, 8), 1, 6)])
P(1403, "minSubsequence", [["nums", "number[]"]], "number[]",
"""Choose some elements of `nums` whose sum is strictly greater than the sum of the elements not chosen. Use as few elements as possible; if several choices use that few elements, take the one with the largest sum. That choice is unique as a multiset of values. Return its values sorted in non-increasing order.

Constraints: 1 ≤ nums.length ≤ 500, 1 ≤ nums[i] ≤ 100.""", minSubsequence,
 [[[4, 3, 10, 9, 8]], [[4, 4, 7, 6, 7]], [[6]], [[1, 1]], [[5, 5, 5, 5]]]
 + [[arr(ri(2, 40), 1, 100)] for _ in range(3)] + [[arr(500, 1, 100)], [[1] * 499 + [100]]])

# ---------------- 1414 Find the Minimum Number of Fibonacci Numbers Whose Sum Is K ----------------
def findMinFibonacciNumbers(k):
    f = [1, 1]
    while f[-1] <= k: f.append(f[-1] + f[-2])
    c = 0
    for x in reversed(f):
        if x <= k: k -= x; c += 1
        if k == 0: break
    return c
FB = [1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144, 233, 377]
FD = [0] + [10**9] * 400
for v in range(1, 401): FD[v] = min(FD[v - x] + 1 for x in FB if x <= v)
check(findMinFibonacciNumbers, lambda k: FD[k], lambda: [ri(1, 400)])
P(1414, "findMinFibonacciNumbers", [["k", "number"]], "number",
"""The Fibonacci numbers are 1, 1, 2, 3, 5, 8, 13, ... (each is the sum of the two before it). Return the smallest count of Fibonacci numbers that add up to `k`; the same Fibonacci number may be used more than once.

Constraints: 1 ≤ k ≤ 10⁹.""", findMinFibonacciNumbers,
 [[7], [10], [19], [1], [4], [1000000000], [701408732], [999999999]] + [[ri(1, 10**9)] for _ in range(3)])

# ---------------- 1432 Max Difference You Can Get From Changing an Integer ----------------
def maxDiff(num):
    s = str(num)
    hi = s
    for c in s:
        if c != "9": hi = s.replace(c, "9"); break
    if s[0] != "1": lo = s.replace(s[0], "1")
    else:
        lo = s
        for c in s[1:]:
            if c not in "01": lo = s.replace(c, "0"); break
    return int(hi) - int(lo)
def md_b(num):
    s = str(num); vals = []
    for x in "0123456789":
        for y in "0123456789":
            t = s.replace(x, y)
            if t[0] != "0" and int(t) != 0: vals.append(int(t))
    return max(vals) - min(vals)
check(maxDiff, md_b, lambda: [int(str(ri(1, 9)) + word(ri(0, 5), "0123456789"[:R.choice([3, 10])]))], 500)
P(1432, "maxDiff", [["num", "number"]], "number",
"""Do this twice, each time starting from the original `num`: pick a digit `x` and a digit `y` (they may be equal), and replace every occurrence of `x` in `num` with `y`. The result must not have a leading zero and must not be 0. Call the two results `a` and `b`. Return the largest possible `a - b`.

Constraints: 1 ≤ num ≤ 10⁸.""", maxDiff,
 [[555], [9], [123456], [10000], [1101057], [99999999], [100000000], [9288]] + [[ri(1, 10**8)] for _ in range(3)])

# ---------------- 1433 Check If a String Can Break Another String ----------------
def checkIfCanBreak(s1, s2):
    a, b = sorted(s1), sorted(s2)
    return all(x >= y for x, y in zip(a, b)) or all(x <= y for x, y in zip(a, b))
def cib_b(s1, s2):
    for p in permutations(s1):
        for q in permutations(s2):
            if all(x >= y for x, y in zip(p, q)) or all(x <= y for x, y in zip(p, q)): return True
    return False
check(checkIfCanBreak, cib_b, lambda: (lambda n: [word(n, "abcd"), word(n, "abcd")])(ri(1, 4)))
P(1433, "checkIfCanBreak", [["s1", "string"], ["s2", "string"]], "boolean",
"""String `x` *breaks* string `y` (same length) if `x[i] >= y[i]` for every index `i`, comparing letters alphabetically. Return whether some rearrangement of `s1` breaks some rearrangement of `s2`, or some rearrangement of `s2` breaks some rearrangement of `s1`.

Constraints: 1 ≤ s1.length = s2.length ≤ 5000, both strings consist of lowercase English letters.""", checkIfCanBreak,
 [["abc", "xya"], ["abe", "acd"], ["leetcodee", "interview"], ["a", "a"], ["ab", "ba"], ["az", "by"]]
 + [(lambda n: [word(n, "abcde"), word(n, "abcde")])(ri(2, 20)) for _ in range(4)]
 + [[word(5000, AZ), word(5000, AZ)], ["".join(sorted(word(5000, AZ[:13]))), word(5000, AZ[13:])]])

# ---------------- 1465 Maximum Area of a Piece of Cake ----------------
def maxArea(h, w, horizontalCuts, verticalCuts):
    def gap(L, cuts):
        c = [0] + sorted(cuts) + [L]
        return max(c[i + 1] - c[i] for i in range(len(c) - 1))
    return gap(h, horizontalCuts) * gap(w, verticalCuts) % MOD
def ma_b(h, w, hc, vc):
    a = [0] + sorted(hc) + [h]; b = [0] + sorted(vc) + [w]
    return max((a[i + 1] - a[i]) * (b[j + 1] - b[j]) for i in range(len(a) - 1) for j in range(len(b) - 1)) % MOD
def cakeCase(h, w, nh, nv):
    return [h, w, R.sample(range(1, h), min(nh, h - 1)), R.sample(range(1, w), min(nv, w - 1))]
check(maxArea, ma_b, lambda: cakeCase(ri(2, 12), ri(2, 12), ri(1, 4), ri(1, 4)))
P(1465, "maxArea", [["h", "number"], ["w", "number"], ["horizontalCuts", "number[]"], ["verticalCuts", "number[]"]], "number",
"""A rectangular cake is `h` tall and `w` wide. You cut it fully along every horizontal line at distance `horizontalCuts[i]` from the top and every vertical line at distance `verticalCuts[j]` from the left. Return the area of the largest resulting piece, modulo 10⁹ + 7.

Constraints: 2 ≤ h, w ≤ 10⁹, 1 ≤ horizontalCuts.length, verticalCuts.length ≤ 1000, 0 < horizontalCuts[i] < h, 0 < verticalCuts[j] < w, the values in each cut array are distinct.""", maxArea,
 [[5, 4, [1, 2, 4], [1, 3]], [5, 4, [3, 1], [1]], [5, 4, [3], [3]], [2, 2, [1], [1]]]
 + [cakeCase(ri(5, 50), ri(5, 50), ri(1, 5), ri(1, 5)) for _ in range(3)]
 + [[10**9, 10**9, [1], [10**9 - 1]], cakeCase(10**9, 10**9, 600, 600), cakeCase(10**9, 7 * 10**8, 400, 500)])

# ---------------- 1481 Least Number of Unique Integers after K Removals ----------------
def findLeastNumOfUniqueInts(arr_, k):
    f = sorted(Counter(arr_).values()); left = len(f)
    for c in f:
        if k >= c: k -= c; left -= 1
        else: break
    return left
def flu_b(arr_, k):
    return min(len(set(arr_[i] for i in range(len(arr_)) if i not in rm)) for rm in combinations(range(len(arr_)), k))
check(findLeastNumOfUniqueInts, flu_b, lambda: (lambda n: [arr(n, 1, 4), ri(0, n)])(ri(1, 8)))
P(1481, "findLeastNumOfUniqueInts", [["arr", "number[]"], ["k", "number"]], "number",
"""Remove exactly `k` elements from `arr`. Return the smallest possible number of distinct values left in the array.

Constraints: 1 ≤ arr.length ≤ 2500, 1 ≤ arr[i] ≤ 10⁹, 0 ≤ k ≤ arr.length.""", findLeastNumOfUniqueInts,
 [[[5, 5, 4], 1], [[4, 3, 1, 1, 3, 3, 2], 3], [[1, 2, 3], 0], [[7], 1], [[2, 2, 2], 2]]
 + [(lambda n: [arr(n, 1, 10), ri(0, n)])(ri(3, 40)) for _ in range(3)]
 + [[arr(1500, 1, 10**9), 700], [arr(2500, 1, 300), 1000]])

# ---------------- 1505 Minimum Possible Integer After at Most K Adjacent Swaps ----------------
def minInteger(num, k):
    n = len(num); pos = [deque() for _ in range(10)]
    for i, c in enumerate(num): pos[int(c)].append(i)
    bit = [0] * (n + 1)
    def add(i):
        i += 1
        while i <= n: bit[i] += 1; i += i & -i
    def qry(i):  # removed count among indices < i
        s = 0
        while i > 0: s += bit[i]; i -= i & -i
        return s
    out = []
    for _ in range(n):
        for d in range(10):
            if pos[d]:
                p = pos[d][0]; cost = p - qry(p)
                if cost <= k:
                    k -= cost; pos[d].popleft(); add(p); out.append(str(d)); break
    return "".join(out)
def mi_b(num, k):
    best = num; seen = {num}; fr = [num]
    for _ in range(k):
        nf = []
        for s in fr:
            for i in range(len(s) - 1):
                t = s[:i] + s[i + 1] + s[i] + s[i + 2:]
                if t not in seen: seen.add(t); nf.append(t); best = min(best, t)
        fr = nf
    return best
check(minInteger, mi_b, lambda: [word(ri(1, 6), "0123456789"[:R.choice([3, 10])]), ri(1, 7)], 300)
P(1505, "minInteger", [["num", "string"], ["k", "number"]], "string",
"""`num` is a string of digits. One move swaps two adjacent digits. Using at most `k` moves, return the smallest number you can get, written as a string (leading zeros are allowed and kept).

Constraints: 1 ≤ num.length ≤ 3000, num consists of digits and has no leading zeros, 1 ≤ k ≤ 10⁹.""", minInteger,
 [["4321", 4], ["100", 1], ["36789", 1000], ["22", 22], ["9438957234785635408", 23], ["5", 3]]
 + [[str(ri(1, 9)) + word(ri(3, 30), "0123456789"), ri(1, 50)] for _ in range(4)]
 + [[str(ri(1, 9)) + word(2999, "0123456789"), 10**9], [str(ri(1, 9)) + word(2999, "0123456789"), 200000]])

# ---------------- 1509 Minimum Difference Between Largest and Smallest Value in Three Moves ----------------
def minDifference(nums):
    if len(nums) <= 4: return 0
    a = sorted(nums)
    return min(a[-4 + i] - a[i] for i in range(4))
def mdf_b(nums):
    n = len(nums)
    if n <= 3: return 0
    return min(max(r) - min(r) for rm in combinations(range(n), 3) for r in [[nums[i] for i in range(n) if i not in rm]])
check(minDifference, mdf_b, lambda: [arr(ri(1, 8), -20, 20)])
P(1509, "minDifference", [["nums", "number[]"]], "number",
"""In one move you may change any element of `nums` to any value. Using at most three moves, return the smallest possible difference between the largest and the smallest element of `nums`.

Constraints: 1 ≤ nums.length ≤ 2000, -10⁹ ≤ nums[i] ≤ 10⁹.""", minDifference,
 [[[5, 3, 2, 4]], [[1, 5, 0, 10, 14]], [[3, 100, 20]], [[6, 6, 0, 1, 1, 4, 6]], [[7]], [[1, 5, 6, 14, 15]]]
 + [[arr(ri(5, 40), -100, 100)] for _ in range(3)] + [[arr(2000, -10**9, 10**9)], [arr(2000, 1, 3)]])

# ---------------- 1520 Maximum Number of Non-Overlapping Substrings ----------------
def maxNumOfSubstrings(s):
    n = len(s); first, last = {}, {}
    for i, c in enumerate(s):
        first.setdefault(c, i); last[c] = i
    ivs = []
    for c in first:
        l, r = first[c], last[c]; i = l; ok = True
        while i <= r:
            if first[s[i]] < l: ok = False; break
            r = max(r, last[s[i]]); i += 1
        if ok: ivs.append((r, l))
    ivs.sort(); out = []; end = -1
    for r, l in ivs:
        if l > end: out.append(s[l:r + 1]); end = r
    return out
def mns_b(s):
    n = len(s); valid = {}
    for i in range(n):
        for j in range(i, n):
            t = set(s[i:j + 1])
            if all(s.find(c) >= i and s.rfind(c) <= j for c in t): valid.setdefault(i, []).append(j)
    @lru_cache(None)
    def go(i):
        if i >= n: return (0, 0, ())
        best = go(i + 1)
        for j in valid.get(i, []):
            c, L, st = go(j + 1); cand = (c + 1, L - (j - i + 1), (s[i:j + 1],) + st)
            if cand[:2] > best[:2]: best = cand
        return best
    return sorted(go(0)[2])
check(lambda s: sorted(maxNumOfSubstrings(s)), mns_b, lambda: [word(ri(1, 9), R.choice(["abc", "abcd", "abcdef"]))], 400)
P(1520, "maxNumOfSubstrings", [["s", "string"]], "string[]",
"""Choose substrings of `s` that do not overlap, such that whenever a chosen substring contains a character `c`, it contains every occurrence of `c` in `s`. Choose as many substrings as possible; among those choices, minimise their total length. That choice is unique. Return its substrings in any order.

Constraints: 1 ≤ s.length ≤ 4000, s consists of lowercase English letters.""", maxNumOfSubstrings,
 [["adefaddaccc"], ["abbaccd"], ["abab"], ["z"], ["abcabc"], ["aaaa"]]
 + [[word(ri(5, 30), R.choice(["abcd", "abcdefgh", AZ]))] for _ in range(4)]
 + [[word(4000, AZ)], ["".join(c * 150 for c in AZ) + "ab"], ["".join(c * 150 for c in AZ)]], cmp="sorted")

# ---------------- 1529 Minimum Suffix Flips ----------------
def minFlips(target):
    c, prev = 0, "0"
    for ch in target:
        if ch != prev: c += 1; prev = ch
    return c
def mf_b(target):
    n = len(target); start = "0" * n; seen = {start}; q = deque([(start, 0)])
    while q:
        s, d = q.popleft()
        if s == target: return d
        for i in range(n):
            t = s[:i] + "".join("1" if c == "0" else "0" for c in s[i:])
            if t not in seen: seen.add(t); q.append((t, d + 1))
check(minFlips, mf_b, lambda: [word(ri(1, 7), "01")])
P(1529, "minFlips", [["target", "string"]], "number",
"""A binary string `s` of the same length as `target` starts as all zeros. One operation picks an index `i` and flips every bit of `s` from index `i` to the end. Return the minimum number of operations that turn `s` into `target`.

Constraints: 1 ≤ target.length ≤ 10⁴, target consists of '0' and '1'.""", minFlips,
 [["10111"], ["101"], ["00000"], ["1"], ["0"], ["0101010"]]
 + [[word(ri(5, 40), "01")] for _ in range(3)] + [[word(10**4, "01")], ["0" * 5000 + "1" * 5000]])

# ---------------- 1536 Minimum Swaps to Arrange a Binary Grid ----------------
def minSwaps(grid):
    n = len(grid); tz = []
    for row in grid:
        c = 0
        for x in reversed(row):
            if x: break
            c += 1
        tz.append(c)
    res = 0
    for i in range(n):
        need = n - 1 - i; j = i
        while j < n and tz[j] < need: j += 1
        if j == n: return -1
        res += j - i; tz.insert(i, tz.pop(j))
    return res
def msw_b(grid):
    n = len(grid); start = tuple(map(tuple, grid))
    def ok(g): return all(g[i][j] == 0 for i in range(n) for j in range(i + 1, n))
    seen = {start}; q = deque([(start, 0)])
    while q:
        g, d = q.popleft()
        if ok(g): return d
        for i in range(n - 1):
            h = list(g); h[i], h[i + 1] = h[i + 1], h[i]; h = tuple(h)
            if h not in seen: seen.add(h); q.append((h, d + 1))
    return -1
def bgCase(n, p=.5):
    rows = []
    for _ in range(n):
        z = ri(0, n); row = [1 if R.random() < p else 0 for _ in range(n - z)] + [0] * z
        if n - z > 0: row[n - z - 1] = 1
        rows.append(row)
    return [rows]
check(minSwaps, msw_b, lambda: bgCase(ri(1, 5)), 300)
def bgGood(n):
    rows = [[1 if R.random() < .5 else 0 for _ in range(i)] + [1] + [0] * (n - 1 - i) for i in range(n)]
    R.shuffle(rows); return [rows]
P(1536, "minSwaps", [["grid", "number[][]"]], "number",
"""`grid` is an `n × n` binary matrix. One step swaps two adjacent rows. The grid is *valid* when every cell above the main diagonal (cells `(i, j)` with `j > i`) is 0. Return the minimum number of steps that make the grid valid, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 60, grid[i][j] is 0 or 1.""", minSwaps,
 [[[[0, 0, 1], [1, 1, 0], [1, 0, 0]]], [[[0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0], [0, 1, 1, 0]]], [[[1, 0, 0], [1, 1, 0], [1, 1, 1]]], [[[1]]]]
 + [bgCase(ri(3, 8)) for _ in range(3)] + [bgGood(ri(4, 10)) for _ in range(2)] + [bgGood(60), bgCase(60)])

# ---------------- 1561 Maximum Number of Coins You Can Get ----------------
def maxCoins(piles):
    a = sorted(piles); n = len(a) // 3
    return sum(a[n::2])
def mc_b(piles):
    best = 0
    for p in set(permutations(piles)):
        best = max(best, sum(sorted(p[i:i + 3])[1] for i in range(0, len(p), 3)))
    return best
check(maxCoins, mc_b, lambda: [arr(3 * ri(1, 2), 1, 9)], 150)
P(1561, "maxCoins", [["piles", "number[]"]], "number",
"""There are `3n` piles of coins. Repeat until no piles remain: choose any 3 piles; Alice takes the largest of them, you take the next largest, and Bob takes the last. Return the largest total number of coins you can collect.

Constraints: 3 ≤ piles.length ≤ 4500, piles.length is a multiple of 3, 1 ≤ piles[i] ≤ 10⁴.""", maxCoins,
 [[[2, 4, 1, 2, 7, 8]], [[2, 4, 5]], [[9, 8, 7, 6, 5, 1, 2, 3, 4]], [[1, 1, 1]], [[5, 5, 5, 5, 5, 5]]]
 + [[arr(3 * ri(2, 15), 1, 100)] for _ in range(3)] + [[arr(4500, 1, 10**4)], [arr(3000, 1, 3)]])

# ---------------- 1564 / 1580 Put Boxes Into the Warehouse ----------------
def maxBoxesInWarehouse(boxes, warehouse):
    pm = []; m = 10**18
    for h in warehouse: m = min(m, h); pm.append(m)
    b = sorted(boxes); i = c = 0
    for h in reversed(pm):
        if i < len(b) and b[i] <= h: i += 1; c += 1
    return c
def maxBoxesInWarehouse2(boxes, warehouse):
    b = sorted(boxes, reverse=True); l, r = 0, len(warehouse) - 1; c = 0
    for x in b:
        if l > r: break
        if x <= warehouse[l]: l += 1; c += 1
        elif x <= warehouse[r]: r -= 1; c += 1
    return c
def wh_b(boxes, warehouse, both):
    n = len(warehouse); k = len(boxes)
    @lru_cache(None)
    def go(occ, used):
        best = bin(used).count("1")
        for bi in range(k):
            if used >> bi & 1: continue
            x = boxes[bi]
            for start, step in ([(0, 1), (n - 1, -1)] if both else [(0, 1)]):
                p = start
                while 0 <= p < n and not occ >> p & 1 and warehouse[p] >= x:
                    best = max(best, go(occ | 1 << p, used | 1 << bi)); p += step
        return best
    return go(0, 0)
check(maxBoxesInWarehouse, lambda b, w: wh_b(b, w, False), lambda: [arr(ri(1, 4), 1, 6), arr(ri(1, 5), 1, 6)], 300)
check(maxBoxesInWarehouse2, lambda b, w: wh_b(b, w, True), lambda: [arr(ri(1, 4), 1, 6), arr(ri(1, 5), 1, 6)], 300)
WH_RULES = """Boxes have heights `boxes[i]` (each box is 1 unit wide). A warehouse is a row of rooms of width 1; room `i` has height `warehouse[i]`. Each room holds at most one box and boxes cannot be stacked. You may choose which boxes to use and in which order to insert them."""
P(1564, "maxBoxesInWarehouse", [["boxes", "number[]"], ["warehouse", "number[]"]], "number",
WH_RULES + """

Boxes enter from the left end only (room 0) and slide right. A box cannot pass a room that is lower than the box or that already holds a box, so it stops before that point. Return the largest number of boxes you can put into the warehouse.

Constraints: 1 ≤ boxes.length, warehouse.length ≤ 1000, 1 ≤ boxes[i], warehouse[i] ≤ 10⁹.""", maxBoxesInWarehouse,
 [[[4, 3, 4, 1], [5, 3, 3, 4, 1]], [[1, 2, 2, 3, 4], [3, 4, 1, 2]], [[1, 2, 3], [1, 2, 3, 4]], [[5], [4]], [[2, 2, 2], [9]]]
 + [[arr(ri(2, 30), 1, 20), arr(ri(2, 30), 1, 20)] for _ in range(3)]
 + [[arr(900, 1, 10**5), sorted(arr(900, 1, 10**5), reverse=True)], [arr(900, 1, 10**5), arr(900, 5 * 10**4, 10**5)]])
P(1580, "maxBoxesInWarehouse", [["boxes", "number[]"], ["warehouse", "number[]"]], "number",
WH_RULES + """

Each box may enter from either end of the warehouse. A box slides inward and cannot pass a room that is lower than the box or that already holds a box. Return the largest number of boxes you can put into the warehouse.

Constraints: 1 ≤ boxes.length, warehouse.length ≤ 1000, 1 ≤ boxes[i], warehouse[i] ≤ 10⁹.""", maxBoxesInWarehouse2,
 [[[1, 2, 2, 3, 4], [3, 4, 1, 2]], [[3, 5, 5, 2], [2, 1, 3, 4, 5]], [[1, 2, 3], [1, 2, 3, 4]], [[4, 5, 6], [3, 3, 3, 3, 3]], [[1], [1]]]
 + [[arr(ri(2, 30), 1, 20), arr(ri(2, 30), 1, 20)] for _ in range(3)]
 + [[arr(900, 1, 10**5), arr(900, 1, 10**5)], [arr(900, 1, 10**5), sorted(arr(450, 1, 10**5)) + sorted(arr(450, 1, 10**5), reverse=True)]])

# ---------------- 1585 Check If String Is Transformable With Substring Sort Operations ----------------
def isTransformable(s, t):
    pos = [deque() for _ in range(10)]
    for i, c in enumerate(s): pos[int(c)].append(i)
    for c in t:
        d = int(c)
        if not pos[d]: return False
        p = pos[d][0]
        for e in range(d):
            if pos[e] and pos[e][0] < p: return False
        pos[d].popleft()
    return True
def it_b(s, t):
    seen = {s}; st = [s]; n = len(s)
    while st:
        x = st.pop()
        if x == t: return True
        for i in range(n):
            for j in range(i + 2, n + 1):
                y = x[:i] + "".join(sorted(x[i:j])) + x[j:]
                if y not in seen: seen.add(y); st.append(y)
    return False
def itCase(n, abc):
    s = word(n, abc); a = list(s)
    if R.random() < .5: R.shuffle(a); return [s, "".join(a)]
    for _ in range(ri(1, 4)):
        i = ri(0, n - 1); j = ri(i, n); a[i:j] = sorted(a[i:j])
    if R.random() < .2: a[ri(0, n - 1)] = R.choice(abc)
    return [s, "".join(a)]
check(isTransformable, it_b, lambda: itCase(ri(1, 6), "0123"[:ri(2, 4)]), 300)
P(1585, "isTransformable", [["s", "string"], ["t", "string"]], "boolean",
"""`s` and `t` are digit strings of equal length. One operation picks a non-empty substring of `s` and sorts its characters in ascending order in place. Return whether `s` can be turned into `t` with any number of operations.

Constraints: 1 ≤ s.length = t.length ≤ 4000, s and t consist of digits.""", isTransformable,
 [["84532", "34852"], ["34521", "23415"], ["12345", "12435"], ["1", "1"], ["21", "12"], ["12", "21"]]
 + [itCase(ri(5, 30), "0123456789") for _ in range(4)]
 + [itCase(4000, "0123456789"), [(lambda s: [s, "".join(sorted(s))])(word(4000, "0123456789"))][0], itCase(4000, "0123456789")])

# ---------------- 1605 Find Valid Matrix Given Row and Column Sums ----------------
def restoreMatrix(rowSum, colSum):
    r, c = rowSum[:], colSum[:]; out = []
    for i in range(len(r)):
        row = []
        for j in range(len(c)):
            v = min(r[i], c[j]); row.append(v); r[i] -= v; c[j] -= v
        out.append(row)
    return out
def rmx_b(rowSum, colSum):
    m, n = len(rowSum), len(colSum); best = None
    for vals in product(*[range(min(rowSum[i // n], colSum[i % n]) + 1) for i in range(m * n)]):
        g = [list(vals[i * n:(i + 1) * n]) for i in range(m)]
        if [sum(x) for x in g] == rowSum and [sum(g[i][j] for i in range(m)) for j in range(n)] == colSum:
            if best is None or list(vals) > best: best = list(vals)
    return [best[i * n:(i + 1) * n] for i in range(m)]
def rsCase(m, n, hi):
    g = grid(m, n, 0, hi); return [[sum(x) for x in g], [sum(g[i][j] for i in range(m)) for j in range(n)]]
check(restoreMatrix, rmx_b, lambda: rsCase(ri(1, 2), ri(1, 3), 2), 150)
P(1605, "restoreMatrix", [["rowSum", "number[]"], ["colSum", "number[]"]], "number[][]",
"""Build a matrix of non-negative integers with `rowSum.length` rows and `colSum.length` columns whose `i`-th row sums to `rowSum[i]` and whose `j`-th column sums to `colSum[j]`. The input always admits such a matrix.

Many matrices may work. Return the one that is lexicographically largest when its cells are read row by row, left to right (make the first cell as large as possible, then the second, and so on).

Constraints: 1 ≤ rowSum.length, colSum.length ≤ 40, 0 ≤ rowSum[i], colSum[j] ≤ 10⁸, sum(rowSum) = sum(colSum).""", restoreMatrix,
 [[[3, 8], [4, 7]], [[5, 7, 10], [8, 6, 8]], [[0, 4], [2, 0, 2]], [[0], [0]], [[9], [2, 3, 4]]]
 + [rsCase(ri(2, 6), ri(2, 6), 20) for _ in range(3)] + [rsCase(40, 40, 60000), rsCase(40, 30, 10)])

# ---------------- 1647 Minimum Deletions to Make Character Frequencies Unique ----------------
def minDeletions(s):
    used = set(); d = 0
    for f in sorted(Counter(s).values(), reverse=True):
        while f > 0 and f in used: f -= 1; d += 1
        used.add(f)
    return d
def mdl_b(s):
    f = list(Counter(s).values()); best = None
    for g in product(*[range(x + 1) for x in f]):
        nz = [x for x in g if x]
        if len(nz) == len(set(nz)):
            c = sum(f) - sum(g)
            if best is None or c < best: best = c
    return best
check(minDeletions, mdl_b, lambda: [word(ri(1, 10), "abcd")])
P(1647, "minDeletions", [["s", "string"]], "number",
"""Delete characters from `s` so that no two distinct letters that remain appear the same number of times. Return the minimum number of deletions needed.

Constraints: 1 ≤ s.length ≤ 2·10⁴, s consists of lowercase English letters.""", minDeletions,
 [["aab"], ["aaabbbcc"], ["ceabaacb"], ["z"], ["abcdefghijklmnopqrstuvwxyz"], ["aabbccdd"]]
 + [[word(ri(5, 60), "abcdef")] for _ in range(3)] + [[word(15000, AZ)], ["".join(c * 500 for c in AZ)]])

# ---------------- 1663 Smallest String With A Given Numeric Value ----------------
def getSmallestString(n, k):
    out = []
    for i in range(n):
        rem = n - i - 1
        v = max(1, k - 26 * rem); out.append(AZ[v - 1]); k -= v
    return "".join(out)
def gss_b(n, k):
    for t in product(range(1, 27), repeat=n):
        if sum(t) == k: return "".join(AZ[x - 1] for x in t)
check(getSmallestString, gss_b, lambda: (lambda n: [n, ri(n, 26 * n)])(ri(1, 3)), 150)
P(1663, "getSmallestString", [["n", "number"], ["k", "number"]], "string",
"""Each lowercase letter has a value: `'a'` is 1, `'b'` is 2, ..., `'z'` is 26. The value of a string is the sum of its letters' values. Return the lexicographically smallest string of length `n` whose value is exactly `k`.

Constraints: 1 ≤ n ≤ 10⁴, n ≤ k ≤ 26·n.""", getSmallestString,
 [[3, 27], [5, 73], [1, 26], [1, 1], [4, 4], [4, 104]]
 + [(lambda n: [n, ri(n, 26 * n)])(ri(2, 40)) for _ in range(3)] + [[10**4, 123456], [10**4, 10**4 + 1]])

# ---------------- 1665 Minimum Initial Energy to Finish Tasks ----------------
def minimumEffort(tasks):
    need = 0
    for a, m in sorted(tasks, key=lambda t: t[1] - t[0]):
        need = max(m, need + a)
    return need
def mef_b(tasks):
    best = None
    for p in permutations(tasks):
        need = 0
        for a, m in reversed(p): need = max(m, need + a)
        if best is None or need < best: best = need
    return best
def task(hi):
    a = ri(1, hi); return [a, ri(a, hi)]
check(minimumEffort, mef_b, lambda: [[task(10) for _ in range(ri(1, 5))]])
P(1665, "minimumEffort", [["tasks", "number[][]"]], "number",
"""Task `i` is `[actual, minimum]`: you may start it only if your current energy is at least `minimum`, and finishing it uses up `actual` energy. You may do the tasks in any order and must do all of them. Return the smallest starting energy that lets you finish every task.

Constraints: 1 ≤ tasks.length ≤ 2500, 1 ≤ actual ≤ minimum ≤ 10⁴.""", minimumEffort,
 [[[[1, 2], [2, 4], [4, 8]]], [[[1, 3], [2, 4], [10, 11], [10, 12], [8, 9]]], [[[1, 7], [2, 8], [3, 9], [4, 10], [5, 11], [6, 12]]],
  [[[5, 5]]], [[[3, 3], [3, 3], [3, 3]]]]
 + [[[task(100) for _ in range(ri(2, 30))]] for _ in range(3)] + [[[task(10**4) for _ in range(2500)]]])

dump(__file__)

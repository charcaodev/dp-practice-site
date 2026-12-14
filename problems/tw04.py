from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

def disjoint(m, hi):
    pts = sorted(R.sample(range(0, hi + 1), 2 * m))
    return [[pts[2 * i], pts[2 * i + 1]] for i in range(m)]

# ---------------- 986 Interval List Intersections ----------------
def intervalIntersection(A, B):
    i = j = 0; out = []
    while i < len(A) and j < len(B):
        lo, hi = max(A[i][0], B[j][0]), min(A[i][1], B[j][1])
        if lo <= hi: out.append([lo, hi])
        if A[i][1] < B[j][1]: i += 1
        else: j += 1
    return out
def ii_b(A, B):
    out = []
    for a in A:
        for b in B:
            lo, hi = max(a[0], b[0]), min(a[1], b[1])
            if lo <= hi: out.append([lo, hi])
    return sorted(out)
check(intervalIntersection, ii_b, lambda: [disjoint(ri(0, 5), 30), disjoint(ri(0, 5), 30)])
P(986, "intervalIntersection", [["firstList", "number[][]"], ["secondList", "number[][]"]], "number[][]",
"""You get two lists of closed intervals `[start, end]`. Within each list the intervals are pairwise disjoint and sorted by start. Return every non-empty intersection of an interval from the first list with an interval from the second list, sorted by start. An intersection may be a single point `[x, x]`.

Constraints: 0 ≤ firstList.length, secondList.length ≤ 300, 0 ≤ start < end ≤ 10⁹, the intervals of each list are disjoint and sorted.""", intervalIntersection,
 [[[[0, 2], [5, 10], [13, 23], [24, 25]], [[1, 5], [8, 12], [15, 24], [25, 26]]], [[[1, 3], [5, 9]], []], [[[1, 7]], [[3, 10]]],
  [[[1, 2]], [[3, 4]]], [[], []]]
 + [[disjoint(ri(1, 30), 200), disjoint(ri(1, 30), 200)] for _ in range(4)]
 + [[disjoint(300, 10**9), disjoint(300, 10**9)]])

# ---------------- 992 Subarrays with K Different Integers ----------------
def subarraysWithKDistinct(nums, k):
    def atMost(k):
        cnt = Counter(); l = res = 0
        for r, x in enumerate(nums):
            cnt[x] += 1
            if cnt[x] == 1: k -= 1
            while k < 0:
                cnt[nums[l]] -= 1
                if cnt[nums[l]] == 0: k += 1
                l += 1
            res += r - l + 1
        return res
    return atMost(k) - atMost(k - 1)
def skd_b(nums, k):
    return sum(1 for i in range(len(nums)) for j in range(i, len(nums)) if len(set(nums[i:j + 1])) == k)
check(subarraysWithKDistinct, skd_b, lambda: (lambda n: [arr(n, 1, 4), ri(1, n)])(ri(1, 10)))
P(992, "subarraysWithKDistinct", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the contiguous non-empty subarrays of `nums` that contain exactly `k` distinct values.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ nums.length, 1 ≤ k ≤ nums.length.""", subarraysWithKDistinct,
 [[[1, 2, 1, 2, 3], 2], [[1, 2, 1, 3, 4], 3], [[5, 5, 5], 1], [[1], 1], [[1, 2, 3], 3], [[1, 1, 2], 3]]
 + [(lambda n: [arr(n, 1, min(n, 6)), ri(1, 4)])(ri(5, 100)) for _ in range(3)]
 + [[arr(5000, 1, 50), 20], [arr(2500, 1, 2500), 300]])

# ---------------- 1016 Binary String With Substrings Representing 1 To N ----------------
def queryString(s, n):
    for i in range(n, n // 2, -1):
        if bin(i)[2:] not in s: return False
    return True
def qs_b(s, n): return all(bin(i)[2:] in s for i in range(1, n + 1))
def qsGen():
    if R.random() < .5:
        m = ri(1, 12); s = "".join(bin(i)[2:] for i in R.sample(range(1, m + 1), m))
        return [s, ri(1, m + 3)]
    return [word(ri(1, 12), "01"), ri(1, 20)]
check(queryString, qs_b, qsGen, 400)
def qsBig(m):
    xs = list(range(m // 2 + 1, m + 1)); R.shuffle(xs)
    return "".join(bin(i)[2:] for i in xs)
P(1016, "queryString", [["s", "string"], ["n", "number"]], "boolean",
"""`s` is a string of `'0'` and `'1'`. Return true if, for every integer `x` from 1 to `n`, the binary representation of `x` (without leading zeros) appears as a contiguous substring of `s`.

Constraints: 1 ≤ s.length ≤ 1000, 1 ≤ n ≤ 10⁹.""", queryString,
 [["0110", 3], ["0110", 4], ["1", 1], ["0", 1], [qsBig(120), 120], [qsBig(120), 121], [word(1000, "01"), 10**9],
  [word(1000, "01"), 64], [qsBig(150)[:1000], 150], ["1" * 1000, 2]])

# ---------------- 1023 Camelcase Matching ----------------
def camelMatch(queries, pattern):
    out = []
    for q in queries:
        j = 0; ok = True
        for c in q:
            if j < len(pattern) and c == pattern[j]: j += 1
            elif c.isupper(): ok = False; break
        out.append(ok and j == len(pattern))
    return out
def cm_b(queries, pattern):
    rx = re.compile("^[a-z]*" + "".join(re.escape(c) + "[a-z]*" for c in pattern) + "$")
    return [bool(rx.match(q)) for q in queries]
def cmPat(n): return "".join(R.choice("ABab") for _ in range(n))
def cmQ(p):
    if R.random() < .5:
        out = ""
        for c in p: out += word(ri(0, 2), "ab") + c
        return out + word(ri(0, 2), "ab")
    return "".join(R.choice("ABab") for _ in range(ri(1, len(p) + 4)))
check(camelMatch, cm_b, lambda: (lambda p: [[cmQ(p) for _ in range(6)], p])(cmPat(ri(1, 5))))
def cmBig():
    p = "".join(R.choice("FBTxyz") for _ in range(30))
    return [[cmQ(p).replace("a", "x").replace("A", "F") for _ in range(100)], p]
P(1023, "camelMatch", [["queries", "string[]"], ["pattern", "string"]], "boolean[]",
"""A query matches `pattern` if you can turn `pattern` into the query by inserting lowercase English letters (any number, anywhere, possibly none). Return, for each query, whether it matches.

Constraints: 1 ≤ queries.length ≤ 100, 1 ≤ queries[i].length, pattern.length ≤ 100, all strings contain only English letters.""", camelMatch,
 [[["FooBar", "FooBarTest", "FootBall", "FrameBuffer", "ForceFeedBack"], "FB"], [["FooBar", "FooBarTest", "FootBall"], "FoBa"],
  [["aBc", "Bc", "aBC", "xyz"], "Bc"], [["a"], "a"], [["A"], "a"]]
 + [(lambda p: [[cmQ(p) for _ in range(20)], p])(cmPat(ri(1, 8))) for _ in range(3)] + [cmBig(), cmBig()])

# ---------------- 1040 Moving Stones Until Consecutive II ----------------
def numMovesStonesII(stones):
    s = sorted(stones); n = len(s)
    hi = max(s[-1] - s[1] - n + 2, s[-2] - s[0] - n + 2)
    lo = n; i = 0
    for j in range(n):
        while s[j] - s[i] + 1 > n: i += 1
        c = j - i + 1
        if c == n - 1 and s[j] - s[i] + 1 == n - 1: lo = min(lo, 2)
        else: lo = min(lo, n - c)
    return [lo, hi]
def nms_b(stones):
    @lru_cache(None)
    def go(t):
        n = len(t)
        if t[-1] - t[0] == n - 1: return (0, 0)
        best_lo, best_hi = 10**9, -1
        for idx in (0, n - 1):
            rest = t[1:] if idx == 0 else t[:-1]
            for p in range(rest[0] + 1, rest[-1]):
                if p in rest: continue
                a, b = go(tuple(sorted(rest + (p,))))
                best_lo = min(best_lo, a + 1); best_hi = max(best_hi, b + 1)
        return (best_lo, best_hi)
    return list(go(tuple(sorted(stones))))
check(numMovesStonesII, nms_b, lambda: [R.sample(range(1, 13), ri(3, 6))], 150)
P(1040, "numMovesStonesII", [["stones", "number[]"]], "number[]",
"""Stones sit at distinct integer positions `stones[i]` on a line. An *endpoint stone* is one at the smallest or largest position. In one move you pick an endpoint stone and move it to an empty integer position where it is no longer an endpoint stone. The game ends when no move is possible, which happens exactly when the stones occupy consecutive positions.

Return `[minimum, maximum]`: the fewest and the most moves the game can take.

Constraints: 3 ≤ stones.length ≤ 2000, 1 ≤ stones[i] ≤ 10⁹, all values distinct.""", numMovesStonesII,
 [[[7, 4, 9]], [[6, 5, 4, 3, 10]], [[100, 101, 104, 102, 103]], [[1, 2, 5]], [[1, 3, 5, 7]], [[1, 2, 3, 4, 10]]]
 + [[R.sample(range(1, 60), ri(3, 20))] for _ in range(3)]
 + [[R.sample(range(1, 10**9), 2000)], [R.sample(range(1, 1800), 1500)]])

# ---------------- 1044 Longest Duplicate Substring ----------------
def longestDupSubstring(s):
    n = len(s); sa = sorted(range(n), key=lambda i: s[i:])
    best, cand = 0, []
    for a, b in zip(sa, sa[1:]):
        x, y = s[a:], s[b:]; L = 0
        m = min(len(x), len(y))
        while L < m and x[L] == y[L]: L += 1
        if L > best: best, cand = L, [x[:L]]
        elif L == best and L: cand.append(x[:L])
    return min(cand) if cand else ""
def lds_b(s):
    for L in range(len(s) - 1, 0, -1):
        c = Counter(s[i:i + L] for i in range(len(s) - L + 1))
        d = [t for t, v in c.items() if v > 1]
        if d: return min(d)
    return ""
check(longestDupSubstring, lds_b, lambda: [word(ri(1, 12), R.choice(["ab", "abc", "abcd"]))], 300)
def ldsBig():
    a = word(2000, AZ); k = ri(0, 1500); return a[:k] + a[k:k + 200] + a[k:]
P(1044, "longestDupSubstring", [["s", "string"]], "string",
"""Find the longest substring that occurs at least twice in `s` (the occurrences may overlap). If several substrings have that longest length, return the lexicographically smallest of them. If no substring repeats, return `""`.

Constraints: 2 ≤ s.length ≤ 2500, s contains only lowercase English letters.""", longestDupSubstring,
 [["banana"], ["abcd"], ["abcabxyzab"], ["aa"], ["aaaaa"], ["zzabzzab"]]
 + [[word(ri(10, 200), "ab")] for _ in range(2)] + [[word(300, "abc")], [ldsBig()], [word(2500, "ab")]])

# ---------------- 1052 Grumpy Bookstore Owner ----------------
def maxSatisfied(customers, grumpy, minutes):
    base = sum(c for c, g in zip(customers, grumpy) if not g)
    cur = best = 0
    for i, (c, g) in enumerate(zip(customers, grumpy)):
        cur += c * g
        if i >= minutes: cur -= customers[i - minutes] * grumpy[i - minutes]
        best = max(best, cur)
    return base + best
def ms_b(customers, grumpy, minutes):
    n = len(customers)
    return max(sum(c for i, (c, g) in enumerate(zip(customers, grumpy)) if not g or s <= i < s + minutes) for s in range(n - minutes + 1))
gbGen = lambda n: [arr(n, 0, 20), arr(n, 0, 1), ri(1, n)]
check(maxSatisfied, ms_b, lambda: gbGen(ri(1, 10)))
P(1052, "maxSatisfied", [["customers", "number[]"], ["grumpy", "number[]"], ["minutes", "number"]], "number",
"""A shop is open for `n` minutes. In minute `i`, `customers[i]` customers come in, and they are satisfied unless the owner is grumpy that minute (`grumpy[i] = 1`). Once, the owner can stay calm for `minutes` consecutive minutes, making every customer in that window satisfied. Return the maximum number of satisfied customers.

Constraints: 1 ≤ minutes ≤ n ≤ 3000, 0 ≤ customers[i] ≤ 1000, grumpy[i] is 0 or 1.""", maxSatisfied,
 [[[1, 0, 1, 2, 1, 1, 7, 5], [0, 1, 0, 1, 0, 1, 0, 1], 3], [[1], [0], 1], [[4, 10, 10], [1, 1, 0], 2], [[5, 5], [1, 1], 2], [[3, 2, 1], [0, 0, 0], 1]]
 + [gbGen(ri(5, 100)) for _ in range(3)] + [[arr(3000, 0, 1000), arr(3000, 0, 1), 777], [arr(2000, 0, 1000), arr(2000, 0, 1), 1]])

# ---------------- 1055 Shortest Way to Form String ----------------
def shortestWay(source, target):
    n = len(source); nxt = [dict() for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        nxt[i] = dict(nxt[i + 1]); nxt[i][source[i]] = i
    res, i = 1, 0
    for c in target:
        if c not in nxt[0]: return -1
        if c not in nxt[i]: res += 1; i = 0
        i = nxt[i][c] + 1
    return res
def sw_b(source, target):
    def isSub(t):
        it = iter(source); return all(c in it for c in t)
    m = len(target); dp = [0] + [10**9] * m
    for j in range(1, m + 1):
        for i in range(j):
            if dp[i] + 1 < dp[j] and isSub(target[i:j]): dp[j] = dp[i] + 1
    return -1 if dp[m] >= 10**9 else dp[m]
check(shortestWay, sw_b, lambda: [word(ri(1, 5), "abc"), word(ri(1, 10), "abcd")], 300)
P(1055, "shortestWay", [["source", "string"], ["target", "string"]], "number",
"""A subsequence of a string is what remains after deleting some characters (possibly none) without changing the order of the rest. Return the minimum number of subsequences of `source` whose concatenation equals `target`, or -1 if it cannot be done.

Constraints: 1 ≤ source.length, target.length ≤ 1000, both contain only lowercase English letters.""", shortestWay,
 [["abc", "abcbc"], ["abc", "acdbc"], ["xyz", "xzyxz"], ["a", "aaaa"], ["ab", "ba"], ["abc", "abc"]]
 + [[word(ri(1, 10), "abc"), word(ri(1, 50), "abc")] for _ in range(2)]
 + [[word(1000, AZ), word(1000, AZ)], [word(30, "abcdef"), word(1000, "abcdef")]])

# ---------------- 1089 Duplicate Zeros ----------------
def duplicateZeros(a):
    out = []
    for x in a:
        out.append(x)
        if x == 0: out.append(0)
    return out[:len(a)]
def dz_b(a):
    a = a[:]; i = 0
    while i < len(a):
        if a[i] == 0: a.insert(i + 1, 0); a.pop(); i += 2
        else: i += 1
    return a
check(duplicateZeros, dz_b, lambda: [arr(ri(1, 10), 0, 3)])
P(1089, "duplicateZeros", [["arr", "number[]"]], "number[]",
"""Rewrite the array so that every zero is written twice, shifting the later elements right. The length stays the same, so elements pushed past the end are dropped. Do it in place in O(1) extra space, then return the array.

Constraints: 1 ≤ arr.length ≤ 7000, 0 ≤ arr[i] ≤ 9.""", duplicateZeros,
 [[[1, 0, 2, 3, 0, 4, 5, 0]], [[1, 2, 3]], [[0, 0, 0]], [[0]], [[8, 4, 5, 0, 0, 0, 0, 7]], [[1, 2, 0]]]
 + [[arr(ri(5, 50), 0, 3)] for _ in range(3)] + [[arr(7000, 0, 9)]])

# ---------------- 1099 Two Sum Less Than K ----------------
def twoSumLessThanK(nums, k):
    a = sorted(nums); i, j = 0, len(a) - 1; best = -1
    while i < j:
        if a[i] + a[j] < k: best = max(best, a[i] + a[j]); i += 1
        else: j -= 1
    return best
def ts_b(nums, k):
    return max([nums[i] + nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)) if nums[i] + nums[j] < k], default=-1)
check(twoSumLessThanK, ts_b, lambda: [arr(ri(1, 8), 1, 20), ri(1, 40)])
P(1099, "twoSumLessThanK", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the largest value of `nums[i] + nums[j]` with `i < j` that is strictly less than `k`. If no pair qualifies, return -1.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 1000, 1 ≤ k ≤ 2000.""", twoSumLessThanK,
 [[[34, 23, 1, 24, 75, 33, 54, 8], 60], [[10, 20, 30], 15], [[5], 100], [[1, 1], 3], [[1, 1], 2]]
 + [[arr(ri(2, 100), 1, 1000), ri(1, 2000)] for _ in range(5)])

# ---------------- 1100 Find K-Length Substrings With No Repeated Characters ----------------
def numKLenSubstrNoRepeats(s, k):
    cnt = Counter(); dup = 0; res = 0
    for i, c in enumerate(s):
        cnt[c] += 1
        if cnt[c] == 2: dup += 1
        if i >= k:
            d = s[i - k]; cnt[d] -= 1
            if cnt[d] == 1: dup -= 1
        if i >= k - 1 and dup == 0: res += 1
    return res
def nk_b(s, k): return sum(1 for i in range(len(s) - k + 1) if len(set(s[i:i + k])) == k)
check(numKLenSubstrNoRepeats, nk_b, lambda: [word(ri(1, 12), "abcde"), ri(1, 6)])
P(1100, "numKLenSubstrNoRepeats", [["s", "string"], ["k", "number"]], "number",
"""Count the substrings of `s` of length exactly `k` in which no character occurs twice. Substrings at different positions count separately.

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ k ≤ 10⁴, s contains only lowercase English letters.""", numKLenSubstrNoRepeats,
 [["havefunonleetcode", 5], ["home", 5], ["abab", 2], ["a", 1], ["abcdefghijklmnopqrstuvwxyza", 27], ["aaaa", 1]]
 + [[word(ri(10, 100), "abcdef"), ri(1, 6)] for _ in range(2)] + [[word(10000, AZ), 8], [word(10000, AZ), 3]])

# ---------------- 1151 Minimum Swaps to Group All 1's Together ----------------
def minSwaps(data):
    m = sum(data)
    if m == 0: return 0
    cur = sum(data[:m]); best = cur
    for i in range(m, len(data)):
        cur += data[i] - data[i - m]; best = max(best, cur)
    return m - best
def msw_b(data):
    # BFS over arrangements: a swap exchanges any two positions
    start = tuple(data)
    def ok(t):
        s = "".join(map(str, t)).strip("0"); return "0" not in s
    seen = {start}; q = deque([(start, 0)])
    while q:
        t, d = q.popleft()
        if ok(t): return d
        for i in range(len(t)):
            for j in range(i + 1, len(t)):
                if t[i] != t[j]:
                    u = list(t); u[i], u[j] = u[j], u[i]; u = tuple(u)
                    if u not in seen: seen.add(u); q.append((u, d + 1))
check(minSwaps, msw_b, lambda: [arr(ri(1, 9), 0, 1)], 150)
P(1151, "minSwaps", [["data", "number[]"]], "number",
"""`data` is an array of 0s and 1s. A swap exchanges the values at any two positions. Return the minimum number of swaps that put all the 1s into one contiguous block, anywhere in the array.

Constraints: 1 ≤ data.length ≤ 7000, data[i] is 0 or 1.""", minSwaps,
 [[[1, 0, 1, 0, 1]], [[0, 0, 0, 1, 0]], [[1, 0, 1, 0, 1, 0, 0, 1, 1, 0, 1]], [[0]], [[1, 1, 1]], [[1, 0, 0, 0, 0, 1]]]
 + [[arr(ri(10, 100), 0, 1)] for _ in range(3)] + [[arr(7000, 0, 1)], [[R.choice([0, 0, 0, 1]) for _ in range(7000)]]])

# ---------------- 1156 Swap For Longest Repeated Character Substring ----------------
def maxRepOpt1(text):
    cnt = Counter(text)
    g = [(c, len(list(it))) for c, it in __import__("itertools").groupby(text)]
    best = max(min(L + 1, cnt[c]) for c, L in g)
    for i in range(1, len(g) - 1):
        if g[i][1] == 1 and g[i - 1][0] == g[i + 1][0]:
            c = g[i - 1][0]
            best = max(best, min(g[i - 1][1] + g[i + 1][1] + 1, cnt[c]))
    return best
def run(t):
    best = cur = 1
    for i in range(1, len(t)):
        cur = cur + 1 if t[i] == t[i - 1] else 1; best = max(best, cur)
    return best
def mro_b(text):
    best = run(text); t = list(text)
    for i in range(len(t)):
        for j in range(i + 1, len(t)):
            t[i], t[j] = t[j], t[i]; best = max(best, run(t)); t[i], t[j] = t[j], t[i]
    return best
check(maxRepOpt1, mro_b, lambda: [word(ri(1, 10), R.choice(["ab", "abc"]))], 400)
P(1156, "maxRepOpt1", [["text", "string"]], "number",
"""You may swap two characters of `text` at most once. Return the length of the longest substring made of a single repeated character that you can obtain.

Constraints: 1 ≤ text.length ≤ 1.5·10⁴, text contains only lowercase English letters.""", maxRepOpt1,
 [["ababa"], ["aaabaaa"], ["aaabbaaa"], ["aaaaa"], ["abcdef"], ["a"], ["aabaa"]]
 + [[word(ri(10, 60), "ab")] for _ in range(2)] + [[word(15000, "ab")], [word(15000, "aaab")]])

# ---------------- 1163 Last Substring in Lexicographical Order ----------------
def lastSubstring(s):
    n = len(s); i, j, k = 0, 1, 0
    while j + k < n:
        if s[i + k] == s[j + k]: k += 1; continue
        if s[i + k] > s[j + k]: j = j + k + 1
        else: i = max(i + k + 1, j); j = i + 1
        k = 0
    return s[i:]
check(lastSubstring, lambda s: max(s[i:] for i in range(len(s))), lambda: [word(ri(1, 14), R.choice(["ab", "abc", "zab"]))], 500)
P(1163, "lastSubstring", [["s", "string"]], "string",
"""Return the substring of `s` that comes last in lexicographic order.

Constraints: 1 ≤ s.length ≤ 10⁴, s contains only lowercase English letters.""", lastSubstring,
 [["abab"], ["leetcode"], ["zzazz"], ["a"], ["aaaa"], ["cacacb"]]
 + [[word(ri(10, 80), "ab")] for _ in range(2)] + [["z" * 4999 + "y" + "z" * 5000], [word(8000, "yz")]])

# ---------------- 1176 Diet Plan Performance ----------------
def dietPlanPerformance(calories, k, lower, upper):
    cur = sum(calories[:k]); pts = 0
    for i in range(k - 1, len(calories)):
        if i >= k: cur += calories[i] - calories[i - k]
        pts += (cur > upper) - (cur < lower)
    return pts
def dp_b(calories, k, lower, upper):
    pts = 0
    for i in range(len(calories) - k + 1):
        t = sum(calories[i:i + k]); pts += (t > upper) - (t < lower)
    return pts
def dpGen(n, hi):
    k = ri(1, n); lo = ri(0, hi * k); return [arr(n, 0, hi), k, lo, ri(lo, hi * k)]
check(dietPlanPerformance, dp_b, lambda: dpGen(ri(1, 10), 10))
P(1176, "dietPlanPerformance", [["calories", "number[]"], ["k", "number"], ["lower", "number"], ["upper", "number"]], "number",
"""`calories[i]` is what a dieter ate on day `i`. For every block of `k` consecutive days, let `T` be the total calories in it: the dieter loses one point if `T < lower`, gains one point if `T > upper`, and nothing otherwise. Starting from 0 points, return the final score after looking at every such block.

Constraints: 1 ≤ k ≤ calories.length ≤ 3000, 0 ≤ calories[i] ≤ 20000, 0 ≤ lower ≤ upper.""", dietPlanPerformance,
 [[[1, 2, 3, 4, 5], 1, 3, 3], [[3, 2], 2, 0, 1], [[6, 5, 0, 0], 2, 1, 5], [[0], 1, 0, 0], [[7], 1, 8, 9]]
 + [dpGen(ri(5, 100), 50) for _ in range(3)] + [dpGen(3000, 20000), [arr(2000, 0, 20000), 100, 900000, 1100000]])

# ---------------- 1229 Meeting Scheduler ----------------
def minAvailableDuration(slots1, slots2, duration):
    a, b = sorted(slots1), sorted(slots2); i = j = 0
    while i < len(a) and j < len(b):
        lo, hi = max(a[i][0], b[j][0]), min(a[i][1], b[j][1])
        if hi - lo >= duration: return [lo, lo + duration]
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return []
def mad_b(slots1, slots2, duration):
    c = [max(x[0], y[0]) for x in slots1 for y in slots2 if min(x[1], y[1]) - max(x[0], y[0]) >= duration]
    return [min(c), min(c) + duration] if c else []
def mixed(m, hi):
    s = disjoint(m, hi); R.shuffle(s); return s
check(minAvailableDuration, mad_b, lambda: [mixed(ri(1, 5), 40), mixed(ri(1, 5), 40), ri(1, 8)])
P(1229, "minAvailableDuration", [["slots1", "number[][]"], ["slots2", "number[][]"], ["duration", "number"]], "number[]",
"""Two people list their free time as intervals `[start, end]` (not necessarily sorted; the intervals of one person never overlap). Find the earliest time slot of length `duration` that lies inside a free interval of both people, and return it as `[start, start + duration]`. If there is none, return an empty array.

Constraints: 1 ≤ slots1.length, slots2.length ≤ 400, 0 ≤ start < end ≤ 10⁹, 1 ≤ duration ≤ 10⁶.""", minAvailableDuration,
 [[[[10, 50], [60, 120], [140, 210]], [[0, 15], [60, 70]], 8], [[[10, 50], [60, 120], [140, 210]], [[0, 15], [60, 70]], 12],
  [[[0, 5]], [[5, 10]], 1], [[[0, 10]], [[2, 7]], 5], [[[1, 2]], [[1, 2]], 1]]
 + [[mixed(ri(5, 50), 1000), mixed(ri(5, 50), 1000), ri(1, 30)] for _ in range(3)]
 + [[mixed(300, 10**9), mixed(300, 10**9), 10**6], [mixed(400, 10**6), mixed(400, 10**6), 1000]])

# ---------------- 1234 Replace the Substring for Balanced String ----------------
def balancedString(s):
    n = len(s); q = n // 4; cnt = Counter(s)
    if all(cnt[c] <= q for c in "QWER"): return 0
    best = n; l = 0
    for r, c in enumerate(s):
        cnt[c] -= 1
        while l <= r and all(cnt[x] <= q for x in "QWER"):
            best = min(best, r - l + 1); cnt[s[l]] += 1; l += 1
    return best
def bs_b(s):
    n = len(s); q = n // 4
    if all(s.count(c) <= q for c in "QWER"): return 0
    best = n
    for i in range(n):
        for j in range(i, n):
            rest = s[:i] + s[j + 1:]
            if all(rest.count(c) <= q for c in "QWER"): best = min(best, j - i + 1)
    return best
check(balancedString, bs_b, lambda: [word(4 * ri(1, 3), "QWER")], 300)
P(1234, "balancedString", [["s", "string"]], "number",
"""`s` has length `n`, a multiple of 4, and contains only `'Q'`, `'W'`, `'E'` and `'R'`. It is balanced when each of the four letters appears exactly `n / 4` times. You may replace one contiguous substring with any string of the same length. Return the minimum length of such a substring that makes `s` balanced (0 if it already is).

Constraints: 4 ≤ s.length ≤ 1.6·10⁴, s.length is a multiple of 4.""", balancedString,
 [["QWER"], ["QQWE"], ["QQQW"], ["QQQQ"], ["WQWRQQQW"], ["QWERQQQQ"]]
 + [[word(4 * ri(3, 25), "QWER")] for _ in range(2)] + [[word(4 * ri(3, 25), "QQWER")]]
 + [[word(16000, "QWER")], [word(12000, "QQQWER")]])

# ---------------- 1237 Find Positive Integer Solution for a Given Equation ----------------
FS = {1: lambda x, y: x + y, 2: lambda x, y: x * y, 3: lambda x, y: x * x + y, 4: lambda x, y: x + y * y,
      5: lambda x, y: x * x + y * y, 6: lambda x, y: (x + y) ** 2, 7: lambda x, y: x ** 3 + y ** 3,
      8: lambda x, y: x * x * y, 9: lambda x, y: x * y * y}
def findSolution(functionId, z):
    f = FS[functionId]; x, y = 1, 1000; out = []
    while x <= 1000 and y >= 1:
        v = f(x, y)
        if v == z: out.append([x, y]); x += 1; y -= 1
        elif v < z: x += 1
        else: y -= 1
    return out
def fs_b(functionId, z):
    f = FS[functionId]
    return [[x, y] for x in range(1, z + 1) for y in range(1, z + 1) if f(x, y) == z]
for fid in range(1, 10):
    for z in range(1, 101): assert findSolution(fid, z) == fs_b(fid, z), (fid, z)
P(1237, "findSolution", [["functionId", "number"], ["z", "number"]], "number[][]",
"""A function `f(x, y)` on positive integers is strictly increasing in each argument. Treat it as a black box: `functionId` selects it from this list.

1: `x + y`  2: `x·y`  3: `x² + y`  4: `x + y²`  5: `x² + y²`  6: `(x + y)²`  7: `x³ + y³`  8: `x²·y`  9: `x·y²`

Return every pair `[x, y]` with `1 ≤ x, y ≤ 1000` and `f(x, y) = z`, sorted by `x`. A good solution uses only O(x range + y range) calls to `f` and relies only on its monotonicity.

Constraints: 1 ≤ functionId ≤ 9, 1 ≤ z ≤ 100.""", findSolution,
 [[1, 5], [2, 12], [5, 50], [3, 1], [6, 100], [7, 9], [8, 36], [9, 64], [4, 100], [2, 97]])

# ---------------- 1265 Print Immutable Linked List in Reverse ----------------
def printLinkedListInReverse(head): return head[::-1]
P(1265, "printLinkedListInReverse", [["head", "ListNode"]], "number[]",
"""You get the head of a linked list that you must not modify. Return its values from the last node to the first. Try to use less than O(n) extra space (for example O(√n) by remembering every √n-th node), at the cost of walking the list more than once.

Constraints: 1 ≤ number of nodes ≤ 1000, -1000 ≤ Node.val ≤ 1000.""", printLinkedListInReverse,
 [[[1, 2, 3, 4]], [[0, -4, -1, 3, -5]], [[-2, 0, 6, 4, 4, -6]], [[7]], [[5, 5]]]
 + [[arr(ri(10, 100), -1000, 1000)] for _ in range(3)] + [[arr(1000, -1000, 1000)]])

# ---------------- 1297 Maximum Number of Occurrences of a Substring ----------------
def maxFreq(s, maxLetters, minSize, maxSize):
    c = Counter(s[i:i + minSize] for i in range(len(s) - minSize + 1))
    return max([v for t, v in c.items() if len(set(t)) <= maxLetters], default=0)
def mf_b(s, maxLetters, minSize, maxSize):
    c = Counter(s[i:i + L] for L in range(minSize, maxSize + 1) for i in range(len(s) - L + 1))
    return max([v for t, v in c.items() if len(set(t)) <= maxLetters], default=0)
def mfGen(n, abc):
    a = ri(1, min(n, 26)); b = ri(a, min(n, 26)); return [word(n, abc), ri(1, 26), a, b]
check(maxFreq, mf_b, lambda: (lambda g: [g[0], ri(1, 4), g[2], g[3]])(mfGen(ri(1, 12), "abc")))
P(1297, "maxFreq", [["s", "string"], ["maxLetters", "number"], ["minSize", "number"], ["maxSize", "number"]], "number",
"""Consider the substrings of `s` that have at most `maxLetters` distinct characters and length between `minSize` and `maxSize` inclusive. Return the largest number of times any one of them occurs in `s` (occurrences may overlap), or 0 if there is none.

Constraints: 1 ≤ s.length ≤ 14000, 1 ≤ maxLetters ≤ 26, 1 ≤ minSize ≤ maxSize ≤ min(26, s.length), s contains only lowercase English letters.""", maxFreq,
 [["aababcaab", 2, 3, 4], ["aaaa", 1, 3, 3], ["abcde", 2, 3, 3], ["a", 1, 1, 1], ["abcabc", 3, 3, 6]]
 + [[word(ri(20, 200), "abc"), ri(1, 3), ri(1, 4), 6] for _ in range(3)]
 + [[word(14000, "ab"), 2, 10, 26], [word(14000, AZ), 26, 2, 26]])

# ---------------- 1332 Remove Palindromic Subsequences ----------------
def removePalindromeSub(s): return 0 if not s else 1 if s == s[::-1] else 2
P(1332, "removePalindromeSub", [["s", "string"]], "number",
"""`s` contains only `'a'` and `'b'`. In one step you may delete any subsequence of `s` that reads the same forwards and backwards (the characters need not be adjacent). Return the minimum number of steps that make `s` empty.

Constraints: 1 ≤ s.length ≤ 1000.""", removePalindromeSub,
 [["ababa"], ["abb"], ["baabb"], ["a"], ["ab"], ["bbbb"], ["a" * 500 + "b" * 500], ["ab" * 250 + "a" + "ba" * 250], [word(1000, "ab")]])

# ---------------- 1343 Number of Sub-arrays of Size K and Average >= Threshold ----------------
def numOfSubarrays(a, k, threshold):
    need = k * threshold; cur = sum(a[:k]); res = int(cur >= need)
    for i in range(k, len(a)):
        cur += a[i] - a[i - k]; res += cur >= need
    return res
def nos_b(a, k, threshold): return sum(1 for i in range(len(a) - k + 1) if sum(a[i:i + k]) >= k * threshold)
check(numOfSubarrays, nos_b, lambda: (lambda n: [arr(n, 1, 10), ri(1, n), ri(0, 10)])(ri(1, 10)))
P(1343, "numOfSubarrays", [["arr", "number[]"], ["k", "number"], ["threshold", "number"]], "number",
"""Count the contiguous subarrays of length exactly `k` whose average is at least `threshold`.

Constraints: 1 ≤ k ≤ arr.length ≤ 4000, 1 ≤ arr[i] ≤ 10⁴, 0 ≤ threshold ≤ 10⁴.""", numOfSubarrays,
 [[[2, 2, 2, 2, 5, 5, 5, 8], 3, 4], [[11, 13, 17, 23, 29, 31, 7, 5, 2, 3], 3, 5], [[1], 1, 2], [[4], 1, 4], [[1, 2, 3], 3, 2]]
 + [(lambda n: [arr(n, 1, 100), ri(1, n), ri(20, 80)])(ri(5, 100)) for _ in range(3)]
 + [[arr(4000, 1, 10**4), 1000, 5000], [arr(2500, 1, 10**4), 3, 5000]])

# ---------------- 1346 Check If N and Its Double Exist ----------------
def checkIfExist(a):
    seen = set()
    for x in a:
        if 2 * x in seen or (x % 2 == 0 and x // 2 in seen): return True
        seen.add(x)
    return False
def cie_b(a): return any(i != j and a[i] == 2 * a[j] for i in range(len(a)) for j in range(len(a)))
check(checkIfExist, cie_b, lambda: [arr(ri(2, 6), -10, 10)], 400)
P(1346, "checkIfExist", [["arr", "number[]"]], "boolean",
"""Return true if there are two different indices `i` and `j` with `arr[i] == 2 * arr[j]`.

Constraints: 2 ≤ arr.length ≤ 500, -1000 ≤ arr[i] ≤ 1000.""", checkIfExist,
 [[[10, 2, 5, 3]], [[3, 1, 7, 11]], [[0, 0]], [[0, 1]], [[-2, -1]], [[-3, -5, 7]]]
 + [[arr(ri(5, 20), -1000, 1000)] for _ in range(3)] + [[R.sample(range(1, 1000, 2), 500)], [arr(500, -1000, 1000)]])

# ---------------- 1358 Number of Substrings Containing All Three Characters ----------------
def numberOfSubstrings(s):
    last = {"a": -1, "b": -1, "c": -1}; res = 0
    for i, c in enumerate(s):
        last[c] = i; res += min(last.values()) + 1
    return res
def nsub_b(s): return sum(1 for i in range(len(s)) for j in range(i, len(s)) if set(s[i:j + 1]) == {"a", "b", "c"})
check(numberOfSubstrings, nsub_b, lambda: [word(ri(1, 10), "abc")])
P(1358, "numberOfSubstrings", [["s", "string"]], "number",
"""`s` contains only `'a'`, `'b'` and `'c'`. Count the substrings that contain each of the three letters at least once.

Constraints: 1 ≤ s.length ≤ 1.6·10⁴.""", numberOfSubstrings,
 [["abcabc"], ["aaacb"], ["abc"], ["a"], ["aaaa"], ["ccbbaa"]]
 + [[word(ri(10, 100), "abc")] for _ in range(2)] + [[word(16000, "abc")], [word(16000, "aaaaaaaabc")]])

# ---------------- 1385 Find the Distance Value Between Two Arrays ----------------
def findTheDistanceValue(arr1, arr2, d):
    b = sorted(arr2); res = 0
    for x in arr1:
        i = bisect.bisect_left(b, x - d)
        if i == len(b) or b[i] > x + d: res += 1
    return res
def fdv_b(arr1, arr2, d): return sum(1 for x in arr1 if all(abs(x - y) > d for y in arr2))
check(findTheDistanceValue, fdv_b, lambda: [arr(ri(1, 8), -20, 20), arr(ri(1, 8), -20, 20), ri(0, 10)])
P(1385, "findTheDistanceValue", [["arr1", "number[]"], ["arr2", "number[]"], ["d", "number"]], "number",
"""Return how many elements `x` of `arr1` have no element `y` in `arr2` with `|x - y| ≤ d`.

Constraints: 1 ≤ arr1.length, arr2.length ≤ 2000, -1000 ≤ arr1[i], arr2[j] ≤ 1000, 0 ≤ d ≤ 100.""", findTheDistanceValue,
 [[[4, 5, 8], [10, 9, 1, 8], 2], [[1, 4, 2, 3], [-4, -3, 6, 10, 20, 30], 3], [[2, 1, 100, 3], [-5, -2, 10, -3, 7], 6], [[0], [0], 0], [[5], [7], 1]]
 + [[arr(ri(5, 50), -100, 100), arr(ri(5, 50), -100, 100), ri(0, 10)] for _ in range(3)]
 + [[arr(2000, -1000, 1000), arr(2000, -1000, 1000), 0], [arr(2000, -1000, 1000), arr(300, -1000, 1000), 3]])

# ---------------- 1438 Longest Continuous Subarray With Absolute Diff <= Limit ----------------
def longestSubarray(nums, limit):
    mx, mn = deque(), deque(); l = best = 0
    for r, x in enumerate(nums):
        while mx and mx[-1] < x: mx.pop()
        mx.append(x)
        while mn and mn[-1] > x: mn.pop()
        mn.append(x)
        while mx[0] - mn[0] > limit:
            if nums[l] == mx[0]: mx.popleft()
            if nums[l] == mn[0]: mn.popleft()
            l += 1
        best = max(best, r - l + 1)
    return best
def ls_b(nums, limit):
    return max(j - i + 1 for i in range(len(nums)) for j in range(i, len(nums)) if max(nums[i:j + 1]) - min(nums[i:j + 1]) <= limit)
check(longestSubarray, ls_b, lambda: [arr(ri(1, 10), 1, 10), ri(0, 6)])
P(1438, "longestSubarray", [["nums", "number[]"], ["limit", "number"]], "number",
"""Return the length of the longest non-empty contiguous subarray in which the difference between the largest and the smallest element is at most `limit`.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ limit ≤ 10⁹.""", longestSubarray,
 [[[8, 2, 4, 7], 4], [[10, 1, 2, 4, 7, 2], 5], [[4, 2, 2, 2, 4, 4, 2, 2], 0], [[1], 0], [[1, 5], 3]]
 + [[arr(ri(10, 100), 1, 50), ri(0, 20)] for _ in range(3)]
 + [[arr(2000, 1, 10**9), 10**8], [arr(2000, 1, 1000), 30]])

# ---------------- 1455 Check If a Word Occurs As a Prefix of Any Word in a Sentence ----------------
def isPrefixOfWord(sentence, searchWord):
    for i, w in enumerate(sentence.split(" ")):
        if w.startswith(searchWord): return i + 1
    return -1
def sentence(m, abc): return " ".join(word(ri(1, 6), abc) for _ in range(m))
P(1455, "isPrefixOfWord", [["sentence", "string"], ["searchWord", "string"]], "number",
"""`sentence` is a list of words separated by single spaces. Return the 1-based index of the first word that starts with `searchWord`, or -1 if no word does.

Constraints: 1 ≤ sentence.length ≤ 100, 1 ≤ searchWord.length ≤ 10, both contain only lowercase English letters (and single spaces between words in sentence).""", isPrefixOfWord,
 [["i love eating burger", "burg"], ["this problem is an easy problem", "pro"], ["i am tired", "you"], ["a", "a"], ["ab", "abc"],
  ["hello world", "world"], ["aa aaa a", "aaa"]]
 + [[sentence(ri(3, 14), "ab"), word(ri(1, 3), "ab")] for _ in range(4)])

# ---------------- 1456 Maximum Number of Vowels in a Substring of Given Length ----------------
def maxVowels(s, k):
    v = set("aeiou"); cur = sum(c in v for c in s[:k]); best = cur
    for i in range(k, len(s)):
        cur += (s[i] in v) - (s[i - k] in v); best = max(best, cur)
    return best
def mv_b(s, k): return max(sum(c in "aeiou" for c in s[i:i + k]) for i in range(len(s) - k + 1))
check(maxVowels, mv_b, lambda: (lambda n: [word(n, "abeio"), ri(1, n)])(ri(1, 10)))
P(1456, "maxVowels", [["s", "string"], ["k", "number"]], "number",
"""Return the largest number of vowels (`a`, `e`, `i`, `o`, `u`) in any substring of `s` of length exactly `k`.

Constraints: 1 ≤ k ≤ s.length ≤ 1.6·10⁴, s contains only lowercase English letters.""", maxVowels,
 [["abciiidef", 3], ["aeiou", 2], ["leetcode", 3], ["x", 1], ["rhythm", 4]]
 + [(lambda n: [word(n, AZ), ri(1, n)])(ri(10, 100)) for _ in range(3)] + [[word(16000, AZ), 500], [word(16000, "aeioubcd"), 7]])

# ---------------- 1471 The k Strongest Values in an Array ----------------
def getStrongest(a, k):
    a = sorted(a); m = a[(len(a) - 1) // 2]; i, j = 0, len(a) - 1; out = []
    while len(out) < k:
        if m - a[i] > a[j] - m: out.append(a[i]); i += 1
        else: out.append(a[j]); j -= 1
    return out
def gs_b(a, k):
    m = sorted(a)[(len(a) - 1) // 2]
    return sorted(a, key=lambda x: (abs(x - m), x), reverse=True)[:k]
check(lambda a, k: sorted(getStrongest(a, k)), lambda a, k: sorted(gs_b(a, k)), lambda: (lambda n: [arr(n, -10, 10), ri(1, n)])(ri(1, 9)), 400)
P(1471, "getStrongest", [["arr", "number[]"], ["k", "number"]], "number[]",
"""Let `m` be the median of `arr`: the element at index `(n - 1) / 2` (rounded down) after sorting. A value `a` is stronger than `b` if `|a - m| > |b - m|`, or if `|a - m| == |b - m|` and `a > b`. Return the `k` strongest values of `arr`, in any order.

Constraints: 1 ≤ arr.length ≤ 2000, -10⁵ ≤ arr[i] ≤ 10⁵, 1 ≤ k ≤ arr.length.""", getStrongest,
 [[[1, 2, 3, 4, 5], 2], [[1, 1, 3, 5, 5], 2], [[6, 7, 11, 7, 6, 8], 5], [[6, -3, 7, 2, 11], 3], [[-7, 22, 17, 3], 2], [[5], 1]]
 + [(lambda n: [arr(n, -100, 100), ri(1, n)])(ri(10, 60)) for _ in range(2)] + [[arr(2000, -10**5, 10**5), 500], [arr(1500, -10, 10), 1500]],
 cmp="sorted")

# ---------------- 1498 Number of Subsequences That Satisfy the Given Sum Condition ----------------
def numSubseq(nums, target):
    a = sorted(nums); n = len(a); p2 = [1] * (n + 1)
    for i in range(1, n + 1): p2[i] = p2[i - 1] * 2 % MOD
    i, j, res = 0, n - 1, 0
    while i <= j:
        if a[i] + a[j] <= target: res = (res + p2[j - i]) % MOD; i += 1
        else: j -= 1
    return res
def nss_b(nums, target):
    n = len(nums); c = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        c += min(s) + max(s) <= target
    return c % MOD
check(numSubseq, nss_b, lambda: [arr(ri(1, 9), 1, 10), ri(1, 20)])
P(1498, "numSubseq", [["nums", "number[]"], ["target", "number"]], "number",
"""Count the non-empty subsequences of `nums` (chosen by index) whose smallest element plus largest element is at most `target`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ target ≤ 10⁶.""", numSubseq,
 [[[3, 5, 6, 7], 9], [[3, 3, 6, 8], 10], [[2, 3, 3, 4, 6, 7], 12], [[5], 9], [[5], 10], [[1, 1, 1, 1], 2]]
 + [[arr(ri(10, 100), 1, 100), ri(1, 200)] for _ in range(2)] + [[arr(2000, 1, 10**6), 10**6], [arr(1500, 1, 10**6), 300000]])

# ---------------- 1499 Max Value of Equation ----------------
def findMaxValueOfEquation(points, k):
    dq = deque(); best = -float("inf")
    for x, y in points:
        while dq and x - dq[0][1] > k: dq.popleft()
        if dq: best = max(best, dq[0][0] + x + y)
        while dq and dq[-1][0] <= y - x: dq.pop()
        dq.append((y - x, x))
    return best
def fmv_b(points, k):
    return max(points[i][1] + points[j][1] + points[j][0] - points[i][0]
               for i in range(len(points)) for j in range(i + 1, len(points)) if points[j][0] - points[i][0] <= k)
def eqGen(n, hx, hy):
    xs = sorted(R.sample(range(-hx, hx + 1), n)); k = ri(1, 2 * hx)
    k = max(k, min(b - a for a, b in zip(xs, xs[1:])))
    return [[[x, ri(-hy, hy)] for x in xs], k]
check(findMaxValueOfEquation, fmv_b, lambda: eqGen(ri(2, 9), 15, 20))
P(1499, "findMaxValueOfEquation", [["points", "number[][]"], ["k", "number"]], "number",
"""`points[i] = [xi, yi]` are given sorted by strictly increasing `xi`. Return the maximum of `yi + yj + |xi - xj|` over pairs `i < j` with `|xi - xj| ≤ k`. At least one such pair is guaranteed to exist.

Constraints: 2 ≤ points.length ≤ 700, -10⁸ ≤ xi, yi ≤ 10⁸, 0 ≤ k ≤ 2·10⁸.""", findMaxValueOfEquation,
 [[[[1, 3], [2, 0], [5, 10], [6, -10]], 1], [[[0, 0], [3, 0], [9, 2]], 3], [[[-5, 4], [0, -2]], 5], [[[1, 1], [2, 2], [3, 3]], 10]]
 + [eqGen(ri(10, 100), 200, 100) for _ in range(3)] + [eqGen(700, 10**8, 10**8), eqGen(700, 30000, 10**8)])

# ---------------- 1570 Dot Product of Two Sparse Vectors ----------------
def dotProduct(nums1, nums2):
    s1 = {i: v for i, v in enumerate(nums1) if v}
    return sum(v * nums2[i] for i, v in s1.items())
def sparse(n, p): return [ri(1, 100) if R.random() < p else 0 for _ in range(n)]
P(1570, "dotProduct", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Two vectors of the same length are mostly zeros. Return their dot product `sum(nums1[i] * nums2[i])`. (The original is a class that stores each vector compactly, keeping only its non-zero entries, and computes the product from that; aim for time proportional to the number of non-zero entries.)

Constraints: 1 ≤ n ≤ 4000, 0 ≤ nums1[i], nums2[i] ≤ 100.""", dotProduct,
 [[[1, 0, 0, 2, 3], [0, 3, 0, 4, 0]], [[0, 1, 0, 0, 0], [0, 0, 0, 0, 2]], [[0, 1, 0, 0, 2, 0, 0], [1, 0, 0, 0, 3, 0, 4]], [[0], [0]], [[7], [9]]]
 + [[sparse(50, .3), sparse(50, .3)] for _ in range(3)] + [[sparse(4000, .05), sparse(4000, .05)], [sparse(3000, .01), sparse(3000, .5)]])

# ---------------- 1574 Shortest Subarray to be Removed to Make Array Sorted ----------------
def findLengthOfShortestSubarray(a):
    n = len(a); r = n - 1
    while r > 0 and a[r - 1] <= a[r]: r -= 1
    if r == 0: return 0
    best = r; i = 0
    while i < n and (i == 0 or a[i - 1] <= a[i]):
        while r < n and a[r] < a[i]: r += 1
        best = min(best, r - i - 1); i += 1
    return best
def fls_b(a):
    n = len(a); best = n
    for i in range(n + 1):
        for j in range(i, n + 1):
            b = a[:i] + a[j:]
            if all(x <= y for x, y in zip(b, b[1:])): best = min(best, j - i)
    return best
check(findLengthOfShortestSubarray, fls_b, lambda: [arr(ri(1, 9), 0, 6)], 400)
P(1574, "findLengthOfShortestSubarray", [["arr", "number[]"]], "number",
"""Remove one contiguous subarray (possibly empty) so that the remaining elements are in non-decreasing order. Return the minimum length of the removed subarray.

Constraints: 1 ≤ arr.length ≤ 4050, 0 ≤ arr[i] ≤ 10⁹.""", findLengthOfShortestSubarray,
 [[[1, 2, 3, 10, 4, 2, 3, 5]], [[5, 4, 3, 2, 1]], [[1, 2, 3]], [[1]], [[1, 2, 3, 3, 10, 1, 3, 3, 5]], [[2, 2, 2, 1, 1, 1]]]
 + [[arr(ri(10, 50), 0, 20)] for _ in range(2)]
 + [[sorted(arr(2000, 0, 10**5)) + arr(50, 0, 10**5) + sorted(arr(2000, 0, 10**5))], [arr(800, 0, 10**5)]])

# ---------------- 1577 Number of Ways Where Square of Number Is Equal to Product of Two Numbers ----------------
def numTriplets(nums1, nums2):
    def count(a, b):
        cb = Counter(b); res = 0
        sq = Counter(x * x for x in a)
        keys = list(cb)
        for s, ca in sq.items():
            t = 0
            for v in keys:
                if s % v == 0:
                    w = s // v
                    if w == v: t += cb[v] * (cb[v] - 1)
                    elif w in cb: t += cb[v] * cb[w]
            res += ca * t // 2
        return res
    return count(nums1, nums2) + count(nums2, nums1)
def nt_b(nums1, nums2):
    def c(a, b): return sum(1 for x in a for j in range(len(b)) for k in range(j + 1, len(b)) if x * x == b[j] * b[k])
    return c(nums1, nums2) + c(nums2, nums1)
check(numTriplets, nt_b, lambda: [arr(ri(1, 7), 1, 12), arr(ri(1, 7), 1, 12)], 400)
P(1577, "numTriplets", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Count index triplets of two kinds:

- `(i, j, k)` with `nums1[i]² == nums2[j] * nums2[k]` and `j < k`;
- `(i, j, k)` with `nums2[i]² == nums1[j] * nums1[k]` and `j < k`.

Return the total number of triplets of both kinds.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 1 ≤ nums1[i], nums2[i] ≤ 10⁵.""", numTriplets,
 [[[7, 4], [5, 2, 8, 9]], [[1, 1], [1, 1, 1]], [[7, 7, 8, 3], [1, 2, 9, 7]], [[4, 7, 9, 11, 23], [3, 5, 1024, 12, 18]], [[5], [5]]]
 + [[arr(ri(10, 60), 1, 30), arr(ri(10, 60), 1, 30)] for _ in range(3)]
 + [[arr(1000, 1, 10**5), arr(1000, 1, 10**5)], [arr(1000, 1, 64), arr(1000, 1, 64)]])

# ---------------- 1610 Maximum Number of Visible Points ----------------
def visible(points, angle, location, eps=1e-9):
    lx, ly = location; same = 0; grp = Counter()
    for x, y in points:
        dx, dy = x - lx, y - ly
        if dx == 0 and dy == 0: same += 1; continue
        g = math.gcd(dx, dy); grp[(dx // g, dy // g)] += 1
    ang = sorted((math.degrees(math.atan2(dy, dx)), c) for (dx, dy), c in grp.items())
    ang += [(a + 360, c) for a, c in ang]
    best = l = cur = 0
    for r in range(len(ang)):
        cur += ang[r][1]
        while l <= r and ang[r][0] - ang[l][0] > angle + eps: cur -= ang[l][1]; l += 1
        best = max(best, cur)
    return best + same
def visiblePoints(points, angle, location): return visible(points, angle, location)
def vp_b(points, angle, location):
    lx, ly = location; same = sum(1 for p in points if p == location)
    ang = [math.degrees(math.atan2(y - ly, x - lx)) for x, y in points if [x, y] != location]
    best = 0
    for a in ang:
        best = max(best, sum(1 for b in ang if (b - a) % 360 <= angle + 1e-9 or (b - a) % 360 >= 360 - 1e-9))
    return best + same
def vpGen(n, hi):
    while True:
        c = [[[ri(0, hi), ri(0, hi)] for _ in range(n)], ri(0, 359), [ri(0, hi), ri(0, hi)]]
        if visible(*c, eps=1e-6) == visible(*c, eps=-1e-6 if c[1] else 1e-10): return c
check(visiblePoints, vp_b, lambda: vpGen(ri(1, 8), 6), 300)
for c in [[[[2, 1], [2, 2], [3, 3]], 90, [1, 1]], [[[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1]], [[[1, 0], [2, 1]], 13, [1, 1]], [[[1, 1], [1, 1]], 0, [1, 1]], [[[0, 0], [5, 5], [3, 3], [0, 9]], 0, [1, 1]]]:
    assert visible(*c, eps=1e-6) == visible(*c, eps=-1e-6 if c[1] else 1e-10)
P(1610, "visiblePoints", [["points", "number[][]"], ["angle", "number"], ["location", "number[]"]], "number",
"""You stand at `location = [px, py]` on the plane and can turn to face any direction. Your field of view is `angle` degrees wide: facing direction `d`, you see every point whose direction from you lies within `[d - angle/2, d + angle/2]` (boundaries included). Points at your own location are always seen, and points never block each other. Return the largest number of points from `points` you can see at once. (Tests avoid floating-point ties at the boundary.)

Constraints: 1 ≤ points.length ≤ 1500, 0 ≤ coordinates ≤ 100, 0 ≤ angle < 360.""", visiblePoints,
 [[[[2, 1], [2, 2], [3, 3]], 90, [1, 1]], [[[2, 1], [2, 2], [3, 4], [1, 1]], 90, [1, 1]], [[[1, 0], [2, 1]], 13, [1, 1]],
  [[[1, 1], [1, 1]], 0, [1, 1]], [[[0, 0], [5, 5], [3, 3], [0, 9]], 0, [1, 1]]]
 + [vpGen(ri(10, 60), 20) for _ in range(3)] + [vpGen(1500, 100), vpGen(1500, 100)])

dump(__file__)

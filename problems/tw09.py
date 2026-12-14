from pk import *
import re as _re

# ---------------- 3318 / 3321 Find X-Sum of All K-Long Subarrays ----------------
def _xs(win, x):
    c = Counter(win)
    items = sorted(c.items(), key=lambda t: (-t[1], -t[0]))[:x]
    return sum(v * f for v, f in items)
def findXSum_b(nums, k, x):
    return [_xs(nums[i:i + k], x) for i in range(len(nums) - k + 1)]
def findXSum(nums, k, x):
    freq = defaultdict(int); top = []; rest = []; s = 0
    def has(L, key):
        i = bisect.bisect_left(L, key); return i < len(L) and L[i] == key
    def upd(v, d):
        nonlocal s
        f = freq[v]
        if f:
            key = (f, v)
            if has(top, key): top.remove(key); s -= f * v
            else: rest.remove(key)
        f += d; freq[v] = f
        if f: bisect.insort(rest, (f, v))
        while len(top) < x and rest:
            f2, v2 = rest.pop(); bisect.insort(top, (f2, v2)); s += f2 * v2
        while top and rest and rest[-1] > top[0]:
            a = rest.pop(); b = top.pop(0)
            bisect.insort(top, a); s += a[0] * a[1]
            bisect.insort(rest, b); s -= b[0] * b[1]
    out = []
    for i, v in enumerate(nums):
        upd(v, 1)
        if i >= k: upd(nums[i - k], -1)
        if i >= k - 1: out.append(s)
    return out
def xsCase(n, hi, pool=None):
    k = ri(1, n); x = ri(1, k)
    a = [R.choice(pool) for _ in range(n)] if pool else arr(n, 1, hi)
    return [a, k, x]
check(findXSum, findXSum_b, lambda: xsCase(ri(1, 12), 6), 300)
X_TEXT = """The *x-sum* of an array is computed like this: count how often each value occurs, keep only the occurrences of the `x` most frequent values, and add up everything that is kept. When two values occur equally often, the larger value counts as more frequent. If the array has fewer than `x` distinct values, the x-sum is simply the sum of the whole array.

For every window `nums[i..i + k - 1]` of length `k`, compute its x-sum. Return the results in order of `i`."""
P(3318, "findXSum", [["nums", "number[]"], ["k", "number"], ["x", "number"]], "number[]",
X_TEXT + """

Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 50, 1 ≤ x ≤ k ≤ nums.length.""", findXSum,
 [[[1, 1, 2, 2, 3, 4, 2, 3], 6, 2], [[3, 8, 7, 8, 7, 5], 2, 2], [[4, 4, 9, 1, 9, 4], 4, 1],
  [[7], 1, 1], [[5, 5, 5, 5], 3, 2], [[1, 2, 3, 4, 5], 5, 5]]
 + [xsCase(ri(1, 50), 50) for _ in range(5)] + [xsCase(50, 6) for _ in range(2)])
pool = [ri(1, 10**9) for _ in range(40)]
P(3321, "findXSum", [["nums", "number[]"], ["k", "number"], ["x", "number"]], "number[]",
X_TEXT + """ Aim for about O(n log n).

Constraints: 1 ≤ nums.length ≤ 800, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ x ≤ k ≤ nums.length.""", findXSum,
 [[[1, 1, 2, 2, 3, 4, 2, 3], 6, 2], [[1000000000, 1000000000, 7], 2, 1], [[2, 9, 2, 9, 9], 3, 3],
  [[5], 1, 1], [[3, 3, 3], 2, 2]]
 + [xsCase(ri(5, 60), 0, pool) for _ in range(3)]
 + [[[R.choice(pool) for _ in range(800)], 200, 7], [[R.choice(pool[:15]) for _ in range(800)], 800, 10], [arr(400, 1, 10**9), 1, 1]])

# ---------------- 3323 Minimize Connected Groups by Inserting Interval ----------------
def _merge(iv):
    out = []
    for a, b in sorted(iv):
        if out and a <= out[-1][1]: out[-1][1] = max(out[-1][1], b)
        else: out.append([a, b])
    return out
def minConnectedGroups(intervals, k):
    m = _merge(intervals); S = [a for a, _ in m]; best = 0
    for i, (_, e) in enumerate(m):
        best = max(best, bisect.bisect_right(S, e + k) - 1 - i)
    return len(m) - best
def mcg_b(intervals, k):
    lo = min(a for a, _ in intervals); hi = max(b for _, b in intervals); best = 10**9
    for a in range(lo - 1, hi + 2):
        for b in range(a, a + k + 1):
            best = min(best, len(_merge(intervals + [[a, b]])))
    return best
def ivs(n, hi, L):
    out = []
    for _ in range(n):
        a = ri(1, hi); out.append([a, a + ri(0, L)])
    return out
check(minConnectedGroups, mcg_b, lambda: [ivs(ri(1, 6), 25, 4), ri(1, 8)], 300)
P(3323, "minConnectedGroups", [["intervals", "number[][]"], ["k", "number"]], "number",
"""You get closed intervals `intervals[i] = [start, end]` on the number line and an integer `k`. Intervals that overlap or touch (share even a single point) belong to the same *connected group*; a group is a maximal set of intervals whose union is one unbroken segment.

You must add exactly one new interval `[a, b]` with `a ≤ b` and `b - a ≤ k` (any integers). Return the smallest possible number of connected groups after adding it.

Constraints: 1 ≤ intervals.length ≤ 1000, 1 ≤ start ≤ end ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", minConnectedGroups,
 [[[[1, 3], [5, 6], [8, 10]], 3], [[[5, 10], [1, 1], [3, 3]], 1], [[[1, 2], [2, 4], [7, 9]], 2],
  [[[4, 4]], 1], [[[1, 2], [10, 11]], 7], [[[1, 2], [10, 11]], 8]]
 + [[ivs(ri(2, 30), 200, 10), ri(1, 30)] for _ in range(4)]
 + [[ivs(1000, 10**9, 10**5), 10**6], [ivs(1000, 10**6, 200), ri(1, 3000)]])

# ---------------- 3325 / 3329 Count Substrings With K-Frequency Characters ----------------
def numberOfSubstrings(s, k):
    n = len(s); cnt = [0] * 26; r = 0; ans = 0; hit = 0
    for l in range(n):
        while r < n and not hit:
            c = ord(s[r]) - 97; cnt[c] += 1
            if cnt[c] == k: hit = 1
            r += 1
        if hit: ans += n - r + 1
        c = ord(s[l]) - 97
        if cnt[c] == k: hit = 0
        cnt[c] -= 1
    return ans
def nos_b(s, k):
    n = len(s)
    return sum(1 for i in range(n) for j in range(i + 1, n + 1) if max(Counter(s[i:j]).values()) >= k)
check(numberOfSubstrings, nos_b, lambda: [word(ri(1, 12), "abc"), ri(1, 4)], 300)
KF = """Given a lowercase string `s` and an integer `k`, count the substrings of `s` in which at least one character appears at least `k` times. Substrings at different positions are counted separately."""
P(3325, "numberOfSubstrings", [["s", "string"], ["k", "number"]], "number",
KF + """

Constraints: 1 ≤ s.length ≤ 3000, 1 ≤ k ≤ s.length, s consists of lowercase English letters.""", numberOfSubstrings,
 [["abacb", 2], ["abcde", 1], ["aaa", 4], ["z", 1], ["zz", 2], ["abab", 3]]
 + [[word(ri(5, 60), "abcd"), ri(1, 5)] for _ in range(4)] + [[word(3000, "abcdefghijklmnopqrstuvwxyz"), 5], [word(3000, "ab"), 900]])
P(3329, "numberOfSubstrings", [["s", "string"], ["k", "number"]], "number",
KF + """ Aim for O(n) with a sliding window.

Constraints: 1 ≤ s.length ≤ 2·10⁴, 1 ≤ k ≤ s.length, s consists of lowercase English letters.""", numberOfSubstrings,
 [["abacb", 2], ["abcde", 1], ["xyzzy", 2], ["q", 2], ["aaaa", 1], ["abcabc", 2]]
 + [[word(ri(5, 60), "abc"), ri(1, 5)] for _ in range(3)] + [[word(20000, "abcdefghijklmnopqrstuvwxyz"), 30], [word(15000, "abcde"), 2000]])

# ---------------- 3400 Maximum Number of Matching Indices After Right Shifts ----------------
def maximumMatchingIndices(nums1, nums2):
    n = len(nums1); best = 0
    for s in range(n):
        c = 0
        for i in range(n):
            if nums1[(i - s) % n] == nums2[i]: c += 1
        if c > best: best = c
    return best
def mmi_b(nums1, nums2):
    best = 0; a = nums1[:]
    for _ in range(len(a)):
        best = max(best, sum(x == y for x, y in zip(a, nums2))); a = [a[-1]] + a[:-1]
    return best
check(maximumMatchingIndices, mmi_b, lambda: (lambda n: [arr(n, 1, 3), arr(n, 1, 3)])(ri(1, 8)))
P(3400, "maximumMatchingIndices", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""You get two integer arrays of the same length `n`. A right shift moves every element of `nums1` one place to the right, and the last element wraps to index 0. You may right-shift `nums1` any number of times (including zero).

Return the largest possible number of indices `i` with `nums1[i] == nums2[i]`.

Constraints: 1 ≤ n ≤ 500, 1 ≤ nums1[i], nums2[i] ≤ 10⁹.""", maximumMatchingIndices,
 [[[3, 1, 2, 3, 1, 2], [1, 2, 3, 1, 2, 3]], [[1, 4, 2, 5, 3, 1], [2, 3, 1, 2, 4, 6]], [[7], [8]],
  [[5, 5, 5], [5, 5, 5]], [[1, 2], [2, 1]]]
 + [(lambda n: [arr(n, 1, 4), arr(n, 1, 4)])(ri(5, 40)) for _ in range(4)]
 + [[arr(500, 1, 3), arr(500, 1, 3)], [arr(500, 1, 10**9), arr(500, 1, 10**9)]])

# ---------------- 3403 / 3406 Lexicographically Largest String From the Box ----------------
def answerString(word, numFriends):
    if numFriends == 1: return word
    L = len(word) - numFriends + 1
    return max(word[i:i + L] for i in range(len(word)))
def ans_b(word, numFriends):
    n = len(word); best = ""
    for cuts in combinations(range(1, n), numFriends - 1):
        b = (0,) + cuts + (n,)
        for i in range(len(b) - 1): best = max(best, word[b[i]:b[i + 1]])
    return best
check(answerString, ans_b, lambda: (lambda w: [w, ri(1, len(w))])(word(ri(1, 8), "abc")), 300)
def answerString2(word, numFriends):
    if numFriends == 1: return word
    n = len(word); i, j, k = 0, 1, 0
    while j + k < n:
        if word[i + k] == word[j + k]: k += 1; continue
        if word[i + k] > word[j + k]: j = j + k + 1
        else: i = max(i + k + 1, j); j = i + 1
        k = 0
    return word[i:i + n - numFriends + 1]
check(answerString2, answerString, lambda: (lambda w: [w, ri(1, len(w))])(word(ri(1, 30), R.choice(["ab", "abc", "a"]))), 400)
BOX = """A game is played with a string `word` and `numFriends` friends. In each round, `word` is split into exactly `numFriends` non-empty pieces (in order, covering the whole word), and every piece goes into a box. Each round uses a split that no earlier round used, and the game continues until every possible split has been used.

Return the lexicographically largest string in the box at the end."""
P(3403, "answerString", [["word", "string"], ["numFriends", "number"]], "string",
BOX + """

Constraints: 1 ≤ word.length ≤ 2000, 1 ≤ numFriends ≤ word.length, word consists of lowercase English letters.""", answerString,
 [["dbca", 2], ["gggg", 4], ["abc", 1], ["z", 1], ["ba", 2], ["azaz", 3]]
 + [(lambda w: [w, ri(1, len(w))])(word(ri(5, 40), "abcz")) for _ in range(4)]
 + [[word(2000, "xyz"), 700], [word(2000, "ab"), 2]])
P(3406, "answerString", [["word", "string"], ["numFriends", "number"]], "string",
BOX + """ Aim for O(n).

Constraints: 1 ≤ word.length ≤ 10⁴, 1 ≤ numFriends ≤ word.length, word consists of lowercase English letters.""", answerString2,
 [["dbca", 2], ["gggg", 4], ["abc", 1], ["y", 1], ["aab", 2], ["zazb", 2]]
 + [(lambda w: [w, ri(1, len(w))])(word(ri(5, 40), "ab")) for _ in range(3)]
 + [["z" * 3000 + "y" + "z" * 3000 + "a", 3], [word(6000, "abcdefghijklmnopqrstuvwxyz"), 4500], ["a" * 4000, 1]])

# ---------------- 3411 Maximum Subarray With Equal Products ----------------
def maxLength(nums):
    best = 0; n = len(nums)
    for i in range(n):
        p = 1; g = 0; l = 1
        for j in range(i, n):
            p *= nums[j]; g = math.gcd(g, nums[j]); l = l * nums[j] // math.gcd(l, nums[j])
            if p == g * l: best = max(best, j - i + 1)
            if p > 10**12 and best >= n - i: break
    return best
def ml_b(nums):
    n = len(nums); best = 0
    for i in range(n):
        for j in range(i, n):
            s = nums[i:j + 1]
            if math.prod(s) == reduce(math.gcd, s) * math.lcm(*s): best = max(best, j - i + 1)
    return best
check(maxLength, ml_b, lambda: [arr(ri(2, 10), 1, 10)])
P(3411, "maxLength", [["nums", "number[]"]], "number",
"""An array is *product equivalent* if the product of its elements equals the product of their GCD and their LCM.

Return the length of the longest contiguous subarray of `nums` that is product equivalent.

Constraints: 2 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 10.""", maxLength,
 [[[1, 2, 1, 2, 1, 1, 1]], [[2, 3, 4, 5, 6]], [[1, 2, 3, 1, 4, 5, 1]], [[2, 2]], [[1, 1, 1, 1]], [[4, 6, 8, 10]]]
 + [[arr(ri(2, 30), 1, 10)] for _ in range(3)] + [[arr(100, 1, 10)], [[R.choice([1, 1, 1, 7]) for _ in range(100)]]])

# ---------------- 3420 Count Non-Decreasing Subarrays After K Operations ----------------
def countNonDecreasingSubarrays(nums, k):
    n = len(nums); st = deque(); cost = 0; r = n - 1; ans = 0
    for l in range(n - 1, -1, -1):
        v = nums[l]
        while st and nums[st[-1]] <= v:
            j = st.pop()
            end = st[-1] if st else r + 1
            cost += (v - nums[j]) * (end - j)
        st.append(l)
        while cost > k:
            cost -= nums[st[0]] - nums[r]
            r -= 1
            if st[0] > r: st.popleft()
        ans += r - l + 1
    return ans
def cnd_b(nums, k):
    n = len(nums); ans = 0
    for i in range(n):
        m = 0; c = 0
        for j in range(i, n):
            m = max(m, nums[j]); c += m - nums[j]
            if c <= k: ans += 1
    return ans
check(countNonDecreasingSubarrays, cnd_b, lambda: [arr(ri(1, 12), 1, 9), ri(0, 12)], 500)
P(3420, "countNonDecreasingSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""For each contiguous subarray of `nums` separately, you may perform at most `k` operations, where one operation adds 1 to any element of that subarray. Count the subarrays that can be made non-decreasing this way. Each subarray starts again from the original values.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", countNonDecreasingSubarrays,
 [[[6, 3, 1, 2, 4, 4], 7], [[6, 3, 1, 3, 6], 4], [[1, 2, 3], 0], [[5], 0], [[3, 2, 1], 0], [[9, 1, 9, 1], 100]]
 + [[arr(ri(5, 60), 1, 20), ri(0, 40)] for _ in range(3)]
 + [[arr(1800, 1, 10**9), 10**9], [arr(1500, 1, 1000), 5000], [list(range(1500, 0, -1)), 10**6]])

# ---------------- 3422 Minimum Operations to Make Subarray Elements Equal ----------------
def minOperations3422(nums, k):
    vals = sorted(set(nums)); idx = {v: i + 1 for i, v in enumerate(vals)}; m = len(vals)
    cnt = [0] * (m + 1); sm = [0] * (m + 1)
    def add(i, c, s):
        while i <= m: cnt[i] += c; sm[i] += s; i += i & -i
    LOG = 1 << m.bit_length()
    def kth(t):   # position with t-th smallest; returns (pos, count before incl, sum incl) of prefix < pos
        pos = 0; c = 0; s = 0; step = LOG
        while step:
            np = pos + step
            if np <= m and c + cnt[np] < t: pos = np; c += cnt[np]; s += sm[np]
            step >>= 1
        return pos + 1, c, s
    tot = 0; best = None; h = (k + 1) // 2
    for i, v in enumerate(nums):
        add(idx[v], 1, v); tot += v
        if i >= k: w = nums[i - k]; add(idx[w], -1, -w); tot -= w
        if i >= k - 1:
            p, c, s = kth(h); med = vals[p - 1]
            # c elements < med with sum s; remaining k - c elements >= med with sum tot - s
            cost = med * c - s + (tot - s) - med * (k - c)
            best = cost if best is None else min(best, cost)
    return best
def mo_b(nums, k):
    best = None
    for i in range(len(nums) - k + 1):
        w = nums[i:i + k]
        for t in range(min(w), max(w) + 1):
            c = sum(abs(x - t) for x in w); best = c if best is None else min(best, c)
    return best
check(minOperations3422, mo_b, lambda: (lambda n: [arr(n, -6, 6), ri(2, n)])(ri(2, 9)), 400)
P(3422, "minOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you may add 1 to or subtract 1 from any element of `nums`. Return the minimum number of operations needed so that at least one contiguous subarray of length `k` has all its elements equal.

Constraints: 2 ≤ nums.length ≤ 2000, -10⁶ ≤ nums[i] ≤ 10⁶, 2 ≤ k ≤ nums.length.""", minOperations3422,
 [[[4, -3, 2, 1, -4, 6], 3], [[-2, -2, 3, 1, 4], 2], [[5, 5, 5, 1], 3], [[1, 1000000], 2], [[-1000000, 1000000, 0], 3], [[7, 3, 7, 3, 7], 4]]
 + [(lambda n: [arr(n, -50, 50), ri(2, n)])(ri(2, 60)) for _ in range(3)]
 + [[arr(1500, -10**6, 10**6), 600], [arr(2000, -100, 100), 2], [arr(1200, -10**6, 10**6), 1200]])

# ---------------- 3439 Reschedule Meetings for Maximum Free Time I ----------------
def maxFreeTime(eventTime, k, startTime, endTime):
    n = len(startTime); g = [startTime[0]]
    for i in range(1, n): g.append(startTime[i] - endTime[i - 1])
    g.append(eventTime - endTime[-1])
    w = min(k + 1, len(g)); s = sum(g[:w]); best = s
    for i in range(w, len(g)): s += g[i] - g[i - w]; best = max(best, s)
    return best
def mft_b(eventTime, k, startTime, endTime):
    n = len(startTime); best = 0
    def go(i, prev, moved, mx):
        nonlocal best
        if i == n:
            best = max(best, mx, eventTime - prev); return
        d = endTime[i] - startTime[i]
        if startTime[i] >= prev: go(i + 1, endTime[i], moved, max(mx, startTime[i] - prev))
        if moved < k:
            for s in range(prev, eventTime - d + 1):
                if s != startTime[i]: go(i + 1, s + d, moved + 1, max(mx, s - prev))
    go(0, 0, 0, 0)
    return best
def meet(n, T):
    while True:
        pts = sorted(R.sample(range(T + 1), 2 * n))
        return [T, [pts[2 * i] for i in range(n)], [pts[2 * i + 1] for i in range(n)]]
def mftCase(n, T, k):
    t, s, e = meet(n, T); return [t, k, s, e]
check(maxFreeTime, mft_b, lambda: mftCase(ri(1, 3), ri(6, 11), ri(1, 3)), 200)
P(3439, "maxFreeTime", [["eventTime", "number"], ["k", "number"], ["startTime", "number[]"], ["endTime", "number[]"]], "number",
"""An event runs from time 0 to time `eventTime`. During it there are `n` meetings; meeting `i` occupies `[startTime[i], endTime[i]]`. The meetings do not overlap and are sorted by time.

You may reschedule at most `k` meetings. Rescheduling moves a meeting to a new start time while keeping its duration. After all moves, the meetings must keep their original relative order, must not overlap, and must stay inside `[0, eventTime]`.

Return the length of the longest continuous stretch of time with no meeting that you can achieve.

Constraints: 1 ≤ n ≤ 1000, 1 ≤ k ≤ n, 1 ≤ eventTime ≤ 10⁹, 0 ≤ startTime[i] < endTime[i] ≤ eventTime, endTime[i] ≤ startTime[i + 1].""", maxFreeTime,
 [[5, 1, [1, 3], [2, 5]], [10, 1, [0, 2, 9], [1, 4, 10]], [5, 2, [0, 1, 2, 3, 4], [1, 2, 3, 4, 5]],
  [10, 1, [3], [7]], [20, 3, [2, 8, 15], [4, 9, 16]]]
 + [mftCase(ri(2, 20), 200, ri(1, 4)) for _ in range(3)]
 + [mftCase(700, 10**9, 37), mftCase(700, 10**5, 1), mftCase(300, 10**9, 300)])

# ---------------- 3455 Shortest Matching Substring ----------------
def _occ(s, t):
    if not t: return list(range(len(s) + 1))
    out = []; i = s.find(t)
    while i != -1: out.append(i); i = s.find(t, i + 1)
    return out
def shortestMatchingSubstring(s, p):
    a, b, c = p.split("*")
    A = [i + len(a) for i in _occ(s, a)]; B = _occ(s, b); C = _occ(s, c); best = -1
    for j in B:
        x = bisect.bisect_right(A, j) - 1
        if x < 0: continue
        y = bisect.bisect_left(C, j + len(b))
        if y == len(C): continue
        L = C[y] + len(c) - (A[x] - len(a))
        if best < 0 or L < best: best = L
    return best
def sms_b(s, p):
    rx = _re.compile(p.replace("*", ".*")); n = len(s)
    for L in range(n + 1):
        for i in range(n - L + 1):
            if rx.fullmatch(s[i:i + L]): return L
    return -1
def smsP(m, abc):
    w = word(m, abc); i, j = sorted([ri(0, m), ri(0, m)])
    return w[:i] + "*" + w[i:j] + "*" + w[j:]
check(shortestMatchingSubstring, sms_b, lambda: [word(ri(1, 10), "ab"), smsP(ri(0, 4), "ab")], 500)
P(3455, "shortestMatchingSubstring", [["s", "string"], ["p", "string"]], "number",
"""The pattern `p` contains exactly two `*` characters; every other character is a lowercase letter. Each `*` matches any sequence of characters, including the empty one, and every letter matches only itself.

Return the length of the shortest substring of `s` that the whole pattern matches, or `-1` if there is none. The empty substring counts (so `p = "**"` gives 0).

Constraints: 1 ≤ s.length ≤ 2·10⁴, 2 ≤ p.length ≤ 2·10⁴, s is lowercase letters, p is lowercase letters plus exactly two '*'.""", shortestMatchingSubstring,
 [["abaacbaecebce", "ba*c*ce"], ["baccbaadbc", "cc*baa*adb"], ["a", "**"], ["madlogic", "*adlogi*"], ["abc", "c*b*a"], ["aaaa", "a*a*a"]]
 + [[word(ri(5, 60), "ab"), smsP(ri(1, 6), "ab")] for _ in range(3)]
 + [[word(15000, "ab"), "ab*bba*aab"], ["a" * 10000, "a" * 50 + "**" + "a" * 50], [word(10000, "abc"), smsP(3000, "abc")]])

# ---------------- 3460 Longest Common Prefix After at Most One Removal ----------------
def longestCommonPrefix(s, t):
    i = j = 0; used = False
    while i < len(s) and j < len(t):
        if s[i] == t[j]: i += 1; j += 1
        elif not used: used = True; i += 1
        else: break
    return j
def lcp(a, b):
    n = 0
    while n < min(len(a), len(b)) and a[n] == b[n]: n += 1
    return n
def lcp_b(s, t): return max([lcp(s, t)] + [lcp(s[:i] + s[i + 1:], t) for i in range(len(s))])
check(longestCommonPrefix, lcp_b, lambda: [word(ri(1, 8), "ab"), word(ri(1, 8), "ab")], 500)
def lcpCase(n):
    t = word(n, "abcdefghijklmnopqrstuvwxyz"); s = list(t); i = ri(0, n - 1); s.insert(i, "q")
    if R.random() < .5: j = ri(0, n - 1); s[j] = "z"
    return ["".join(s), t]
P(3460, "longestCommonPrefix", [["s", "string"], ["t", "string"]], "number",
"""You may delete at most one character from `s` (or none). Return the length of the longest common prefix of the resulting `s` and `t`.

Constraints: 1 ≤ s.length, t.length ≤ 10⁴, s and t consist of lowercase English letters.""", longestCommonPrefix,
 [["madxa", "madam"], ["leetcode", "eetcode"], ["one", "one"], ["a", "b"], ["ab", "b"], ["xyz", "xyzabc"]]
 + [[word(ri(1, 20), "ab"), word(ri(1, 20), "ab")] for _ in range(3)] + [lcpCase(ri(10, 50)) for _ in range(2)]
 + [lcpCase(6000), ["a" * 5000, "a" * 4999 + "b"]])

# ---------------- 3555 Smallest Subarray to Sort in Every Sliding Window ----------------
def minSubarraySort(nums, k):
    out = []
    for s in range(len(nums) - k + 1):
        w = nums[s:s + k]; r = -1; mx = w[0]
        for i in range(1, k):
            if w[i] < mx: r = i
            else: mx = w[i]
        if r < 0: out.append(0); continue
        mn = w[-1]; l = k
        for i in range(k - 2, -1, -1):
            if w[i] > mn: l = i
            else: mn = w[i]
        out.append(r - l + 1)
    return out
def mss_b(nums, k):
    out = []
    for s in range(len(nums) - k + 1):
        w = nums[s:s + k]; d = [i for i in range(k) if w[i] != sorted(w)[i]]
        out.append(d[-1] - d[0] + 1 if d else 0)
    return out
check(minSubarraySort, mss_b, lambda: (lambda n: [arr(n, 1, 5), ri(1, n)])(ri(1, 10)), 400)
P(3555, "minSubarraySort", [["nums", "number[]"], ["k", "number"]], "number[]",
"""For every window `nums[i..i + k - 1]` of length `k`, find the length of the shortest contiguous part of that window which, if sorted in non-decreasing order on its own, makes the whole window non-decreasing. Use 0 when the window is already non-decreasing. Return the answers in order of `i`.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ k ≤ nums.length, 1 ≤ nums[i] ≤ 10⁶.""", minSubarraySort,
 [[[1, 3, 2, 4, 5], 3], [[5, 4, 3, 2, 1], 4], [[1, 2, 2, 3], 2], [[9], 1], [[2, 2, 2], 3], [[1, 5, 3, 3, 4, 2, 6], 7]]
 + [(lambda n: [arr(n, 1, 10), ri(1, n)])(ri(3, 40)) for _ in range(3)]
 + [[arr(1000, 1, 10**6), 500], [sorted(arr(1000, 1, 100)), 1000], [arr(1000, 1, 5), 40]])

# ---------------- 3584 Maximum Product of First and Last Elements of a Subsequence ----------------
def maximumProduct(nums, m):
    mx = -10**18; mn = 10**18; best = -10**18
    for j in range(m - 1, len(nums)):
        x = nums[j - m + 1]; mx = max(mx, x); mn = min(mn, x)
        best = max(best, nums[j] * mx, nums[j] * mn)
    return best
def mp_b(nums, m):
    n = len(nums)
    return max(nums[i] * nums[j] for i in range(n) for j in range(i + m - 1, n))
check(maximumProduct, mp_b, lambda: (lambda n: [arr(n, -9, 9), ri(1, n)])(ri(1, 9)), 400)
P(3584, "maximumProduct", [["nums", "number[]"], ["m", "number"]], "number",
"""Choose a subsequence of `nums` with exactly `m` elements (keep their original order). Its score is its first element times its last element. Return the largest possible score.

Constraints: 1 ≤ m ≤ nums.length ≤ 2500, -10⁵ ≤ nums[i] ≤ 10⁵.""", maximumProduct,
 [[[-1, -9, 2, 3, -2, -3, 1], 1], [[1, 3, -5, 5, 6, -4], 3], [[2, -1, 2, -6, 5, 2, -5, 7], 2], [[-4], 1], [[3, -2], 2], [[0, -7, 0], 3]]
 + [(lambda n: [arr(n, -100, 100), ri(1, n)])(ri(2, 50)) for _ in range(3)]
 + [[arr(2500, -10**5, 10**5), 800], [arr(1500, -10**5, -1), 1499]])

# ---------------- 3589 Count Prime-Gap Balanced Subarrays ----------------
PR = [True] * 50001; PR[0] = PR[1] = False
for i in range(2, 224):
    if PR[i]:
        for j in range(i * i, 50001, i): PR[j] = False
def primeSubarray(nums, k):
    mx = deque(); mn = deque(); L = 0; last = -1; last2 = -1; ans = 0
    for r, v in enumerate(nums):
        if PR[v]:
            last2, last = last, r
            while mx and nums[mx[-1]] <= v: mx.pop()
            mx.append(r)
            while mn and nums[mn[-1]] >= v: mn.pop()
            mn.append(r)
            while nums[mx[0]] - nums[mn[0]] > k:
                L += 1
                while mx[0] < L: mx.popleft()
                while mn[0] < L: mn.popleft()
        if last2 >= L: ans += last2 - L + 1
    return ans
def ps_b(nums, k):
    n = len(nums); c = 0
    for i in range(n):
        for j in range(i, n):
            p = [x for x in nums[i:j + 1] if PR[x]]
            if len(p) >= 2 and max(p) - min(p) <= k: c += 1
    return c
check(primeSubarray, ps_b, lambda: [arr(ri(1, 10), 1, 15), ri(0, 8)], 400)
P(3589, "primeSubarray", [["nums", "number[]"], ["k", "number"]], "number",
"""A contiguous subarray is *prime-gap balanced* if it contains at least two prime numbers (counting repeated values separately) and the largest prime in it minus the smallest prime in it is at most `k`. Count the prime-gap balanced subarrays of `nums`.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 5·10⁴, 0 ≤ k ≤ 5·10⁴.""", primeSubarray,
 [[[1, 2, 3], 1], [[2, 3, 5, 7], 3], [[4, 6, 8], 5], [[5, 5], 0], [[2], 10], [[7, 1, 1, 3, 2, 11], 4]]
 + [[arr(ri(5, 60), 1, 30), ri(0, 15)] for _ in range(3)]
 + [[arr(2500, 1, 50000), 5000], [arr(2500, 1, 200), 30], [[R.choice([2, 3, 4, 49999]) for _ in range(2500)], 1]])

# ---------------- 3633 / 3635 Earliest Finish Time for Land and Water Rides ----------------
def earliestFinishTime(landStartTime, landDuration, waterStartTime, waterDuration):
    def go(s1, d1, s2, d2):
        F = min(a + b for a, b in zip(s1, d1))
        return min(max(F, a) + b for a, b in zip(s2, d2))
    return min(go(landStartTime, landDuration, waterStartTime, waterDuration),
               go(waterStartTime, waterDuration, landStartTime, landDuration))
def eft_b(ls, ld, ws, wd):
    best = 10**18
    for a, b in zip(ls, ld):
        for c, d in zip(ws, wd):
            best = min(best, max(a + b, c) + d, max(c + d, a) + b)
    return best
def eftCase(n, m, hi):
    return [arr(n, 1, hi), arr(n, 1, hi), arr(m, 1, hi), arr(m, 1, hi)]
check(earliestFinishTime, eft_b, lambda: eftCase(ri(1, 5), ri(1, 5), 20), 400)
EFT = """A park has land rides and water rides. Land ride `i` opens at `landStartTime[i]` and takes `landDuration[i]` time; water ride `j` opens at `waterStartTime[j]` and takes `waterDuration[j]`. A ride can be started at its opening time or any time after it.

You must ride exactly one land ride and exactly one water ride, in either order. You can start the second ride the moment the first one ends (or later, if it has not opened yet). Return the earliest time at which you can finish both."""
P(3633, "earliestFinishTime", [["landStartTime", "number[]"], ["landDuration", "number[]"], ["waterStartTime", "number[]"], ["waterDuration", "number[]"]], "number",
EFT + """

Constraints: 1 ≤ n, m ≤ 100 (n land rides, m water rides), 1 ≤ every start time and duration ≤ 1000.""", earliestFinishTime,
 [[[2, 8], [4, 1], [6], [3]], [[5], [3], [1], [10]], [[1, 1], [9, 2], [3, 20], [1, 1]], [[7], [7], [7], [7]]]
 + [eftCase(ri(1, 10), ri(1, 10), 30) for _ in range(3)] + [eftCase(100, 100, 1000), eftCase(100, 37, 1000)])
P(3635, "earliestFinishTime", [["landStartTime", "number[]"], ["landDuration", "number[]"], ["waterStartTime", "number[]"], ["waterDuration", "number[]"]], "number",
EFT + """ Aim for O(n + m).

Constraints: 1 ≤ n, m ≤ 1000 (n land rides, m water rides), 1 ≤ every start time and duration ≤ 10⁵.""", earliestFinishTime,
 [[[2, 8], [4, 1], [6], [3]], [[5], [3], [1], [10]], [[3, 1], [1, 5], [2, 9], [4, 1]], [[100000], [100000], [1], [1]]]
 + [eftCase(ri(1, 10), ri(1, 10), 50) for _ in range(3)] + [eftCase(700, 700, 10**5), eftCase(400, 900, 10**5)])

# ---------------- 3634 Minimum Removals to Balance Array ----------------
def minRemoval(nums, k):
    a = sorted(nums); j = 0; best = 0
    for i in range(len(a)):
        while j < len(a) and a[j] <= a[i] * k: j += 1
        best = max(best, j - i)
    return len(a) - best
def mr_b(nums, k):
    n = len(nums); best = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        if max(s) <= k * min(s): best = max(best, len(s))
    return n - best
check(minRemoval, mr_b, lambda: [arr(ri(1, 9), 1, 20), ri(1, 4)], 400)
P(3634, "minRemoval", [["nums", "number[]"], ["k", "number"]], "number",
"""An array is *balanced* if its largest element is at most `k` times its smallest element. A single element is balanced. Return the minimum number of elements to remove from `nums` (it must stay non-empty) so that the rest is balanced.

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁵.""", minRemoval,
 [[[2, 1, 5], 2], [[1, 6, 2, 9], 3], [[4, 6], 2], [[10], 1], [[3, 3, 3], 1], [[1, 100, 10000], 99]]
 + [[arr(ri(5, 50), 1, 100), ri(1, 5)] for _ in range(3)]
 + [[arr(1200, 1, 10**9), 3], [arr(1000, 1, 10**9), 100000], [arr(1500, 1, 50), 1]])

# ---------------- 3641 Longest Semi-Repeating Subarray ----------------
def longestSubarray(nums, k):
    c = defaultdict(int); rep = 0; l = 0; best = 0
    for r, v in enumerate(nums):
        c[v] += 1
        if c[v] == 2: rep += 1
        while rep > k:
            w = nums[l]; c[w] -= 1
            if c[w] == 1: rep -= 1
            l += 1
        best = max(best, r - l + 1)
    return best
def lsr_b(nums, k):
    n = len(nums); best = 0
    for i in range(n):
        for j in range(i, n):
            if sum(1 for f in Counter(nums[i:j + 1]).values() if f > 1) <= k: best = max(best, j - i + 1)
    return best
check(longestSubarray, lsr_b, lambda: [arr(ri(1, 10), 1, 4), ri(0, 3)], 400)
P(3641, "longestSubarray", [["nums", "number[]"], ["k", "number"]], "number",
"""A contiguous subarray is *semi-repeating* if at most `k` distinct values occur more than once in it. Return the length of the longest semi-repeating subarray of `nums`.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ nums.length.""", longestSubarray,
 [[[1, 2, 3, 1, 2, 3, 4], 2], [[1, 1, 1, 1, 1], 4], [[1, 1, 1, 1, 1], 0], [[5], 0], [[1, 2, 3], 0], [[2, 2, 3, 3, 2], 1]]
 + [[arr(ri(5, 60), 1, 8), ri(0, 4)] for _ in range(3)]
 + [[arr(2500, 1, 300), 20], [arr(2000, 1, 100000), 0], [arr(2500, 1, 5), 4]])

# ---------------- 3643 Flip Square Submatrix Vertically ----------------
def reverseSubmatrix(grid, x, y, k):
    g = [row[:] for row in grid]
    for i in range(k):
        for j in range(k): g[x + i][y + j] = grid[x + k - 1 - i][y + j]
    return g
def rs_b(grid, x, y, k):
    rows = [grid[x + i][y:y + k] for i in range(k)][::-1]
    return [row[:y] + rows[i - x] + row[y + k:] if x <= i < x + k else row[:] for i, row in enumerate(grid)]
def rsCase(m, n, hi):
    k = ri(1, min(m, n)); return [grid(m, n, 1, hi), ri(0, m - k), ri(0, n - k), k]
check(reverseSubmatrix, rs_b, lambda: rsCase(ri(1, 5), ri(1, 5), 9))
P(3643, "reverseSubmatrix", [["grid", "number[][]"], ["x", "number"], ["y", "number"], ["k", "number"]], "number[][]",
"""Take the `k × k` square of `grid` whose top-left cell is `(x, y)` and flip it vertically: the order of its rows is reversed (the top row of the square becomes its bottom row), while cells outside the square stay put. Return the resulting grid.

Constraints: 1 ≤ m, n ≤ 50 (grid size m × n), 1 ≤ grid[i][j] ≤ 100, 0 ≤ x < m, 0 ≤ y < n, 1 ≤ k ≤ min(m - x, n - y).""", reverseSubmatrix,
 [[[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12], [13, 14, 15, 16]], 1, 0, 3], [[[3, 4, 2, 3], [2, 3, 4, 2]], 0, 2, 2], [[[5]], 0, 0, 1],
  [[[1, 2], [3, 4]], 0, 0, 2], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1, 1, 1]]
 + [rsCase(ri(1, 8), ri(1, 8), 100) for _ in range(3)] + [rsCase(50, 50, 100), rsCase(30, 50, 100)])

# ---------------- 3645 Maximum Total from Optimal Activation Order ----------------
def maxTotal(value, limit):
    g = defaultdict(list)
    for v, l in zip(value, limit): g[l].append(v)
    return sum(sum(sorted(vs, reverse=True)[:l]) for l, vs in g.items())
def mt_b(value, limit):
    n = len(value)
    @lru_cache(None)
    def go(active, dead):
        best = 0; cnt = bin(active).count("1")
        for i in range(n):
            if not (active >> i & 1) and not (dead >> i & 1) and cnt < limit[i]:
                a = active | 1 << i; x = cnt + 1; d = dead
                for j in range(n):
                    if limit[j] <= x: d |= 1 << j; a &= ~(1 << j)
                best = max(best, value[i] + go(a, d))
        return best
    return go(0, 0)
check(maxTotal, mt_b, lambda: (lambda n: [arr(n, 1, 10), arr(n, 1, n)])(ri(1, 7)), 300)
P(3645, "maxTotal", [["value", "number[]"], ["limit", "number[]"]], "number",
"""There are `n` elements, all inactive at the start. Element `i` has a value `value[i]` and a limit `limit[i]`.

You may repeatedly pick an inactive element `i` and activate it, but only if the number of currently active elements is strictly less than `limit[i]`. Activating it adds `value[i]` to your total. Right after each activation, let `x` be the number of active elements; every element `j` with `limit[j] ≤ x` is then permanently disabled: if it is active it stops counting as active, and it can never be activated again. Disabling does not take away value already gained.

Return the largest total you can collect by choosing the activations well.

Constraints: 1 ≤ n ≤ 1500, 1 ≤ value[i] ≤ 10⁵, 1 ≤ limit[i] ≤ n.""", maxTotal,
 [[[3, 5, 8], [2, 1, 3]], [[4, 2, 1, 5, 3], [3, 3, 2, 2, 1]], [[4, 1, 5, 2], [3, 3, 2, 3]], [[9], [1]], [[1, 2, 3], [1, 1, 1]], [[6, 6, 6], [3, 3, 3]]]
 + [(lambda n: [arr(n, 1, 50), arr(n, 1, n)])(ri(5, 40)) for _ in range(3)]
 + [(lambda n: [arr(n, 1, 10**5), arr(n, 1, 50)])(1500), (lambda n: [arr(n, 1, 10**5), arr(n, 1, n)])(1500)])

# ---------------- 3649 Number of Perfect Pairs ----------------
def perfectPairs(nums):
    a = sorted(abs(x) for x in nums); j = 0; c = 0
    for i in range(len(a)):
        while a[j] * 2 < a[i]: j += 1
        c += i - j
    return c
def pp_b(nums):
    n = len(nums); c = 0
    for i in range(n):
        for j in range(i + 1, n):
            a, b = nums[i], nums[j]
            if min(abs(a - b), abs(a + b)) <= min(abs(a), abs(b)) and max(abs(a - b), abs(a + b)) >= max(abs(a), abs(b)): c += 1
    return c
check(perfectPairs, pp_b, lambda: [arr(ri(2, 12), -20, 20)], 400)
P(3649, "perfectPairs", [["nums", "number[]"]], "number",
"""A pair of indices `i < j` with `a = nums[i]` and `b = nums[j]` is *perfect* if both hold:

- `min(|a - b|, |a + b|) ≤ min(|a|, |b|)`
- `max(|a - b|, |a + b|) ≥ max(|a|, |b|)`

Return the number of perfect pairs.

Constraints: 2 ≤ nums.length ≤ 1500, -10⁹ ≤ nums[i] ≤ 10⁹.""", perfectPairs,
 [[[0, 1, 2, 3]], [[-3, 2, -1, 4]], [[1, 10, 100, 1000]], [[0, 0]], [[5, -5, 5]], [[-7, 4, 14, 15]]]
 + [[arr(ri(5, 60), -50, 50)] for _ in range(3)] + [[arr(1500, -10**9, 10**9)], [arr(1500, -100, 100)]])

# ---------------- 3667 Sort Array By Absolute Value ----------------
def sortByAbsoluteValue(nums): return sorted(nums, key=abs)
def sba_b(nums):
    a = nums[:]
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if abs(a[j]) > abs(a[j + 1]): a[j], a[j + 1] = a[j + 1], a[j]
    return a
def sbaCase(n, hi):
    out = []
    for _ in range(n):
        v = ri(0, hi)
        out.append(v if R.random() < .5 else -v)
    sign = {}
    return [sign.setdefault(abs(v), v) for v in out]
check(sortByAbsoluteValue, sba_b, lambda: [sbaCase(ri(1, 10), 10)])
P(3667, "sortByAbsoluteValue", [["nums", "number[]"]], "number[]",
"""Return the elements of `nums` sorted by absolute value, smallest first. The input never contains both `v` and `-v` for any `v > 0`, so the order is unique.

Constraints: 1 ≤ nums.length ≤ 100, -100 ≤ nums[i] ≤ 100.""", sortByAbsoluteValue,
 [[[3, -1, -4, 2, 5, -9]], [[-100, 99]], [[0, -2, 1, 0]], [[7]], [[0, 0, -3]], [[-5, -4, -3, -2, -1]]]
 + [[sbaCase(ri(5, 40), 100)] for _ in range(4)] + [[sbaCase(100, 100)]])

# ---------------- 3672 Sum of Weighted Modes in Subarrays ----------------
def modeWeight(nums, k):
    c = defaultdict(int); h = []; tot = 0
    for i, v in enumerate(nums):
        c[v] += 1; heapq.heappush(h, (-c[v], v))
        if i >= k:
            w = nums[i - k]; c[w] -= 1
            if c[w]: heapq.heappush(h, (-c[w], w))
        if i >= k - 1:
            while -h[0][0] != c[h[0][1]]: heapq.heappop(h)
            tot += -h[0][0] * h[0][1]
    return tot
def mw_b(nums, k):
    tot = 0
    for i in range(len(nums) - k + 1):
        cn = Counter(nums[i:i + k]); f = max(cn.values()); tot += f * min(v for v in cn if cn[v] == f)
    return tot
check(modeWeight, mw_b, lambda: (lambda n: [arr(n, 1, 5), ri(1, n)])(ri(1, 12)), 400)
P(3672, "modeWeight", [["nums", "number[]"], ["k", "number"]], "number",
"""For each window of `k` consecutive elements of `nums`, find its *mode*: the value that occurs most often in the window, and among values tied for most occurrences, the smallest one. The window's weight is the mode times its number of occurrences in the window.

Return the sum of the weights of all windows.

Constraints: 1 ≤ k ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁵.""", modeWeight,
 [[[1, 2, 2, 3], 3], [[1, 2, 1, 2], 2], [[4, 3, 4, 3], 3], [[9], 1], [[5, 5, 5, 5], 4], [[3, 1, 2], 1]]
 + [(lambda n: [arr(n, 1, 6), ri(1, n)])(ri(5, 50)) for _ in range(3)]
 + [[arr(2500, 1, 100000), 700], [arr(2500, 1, 30), 100], [arr(2500, 1, 3), 2500]])

# ---------------- 3679 Minimum Discards to Balance Inventory ----------------
def minArrivalsToDiscard(arrivals, w, m):
    kept = [False] * len(arrivals); c = defaultdict(int); d = 0
    for i, t in enumerate(arrivals):
        if i >= w and kept[i - w]: c[arrivals[i - w]] -= 1
        if c[t] < m: kept[i] = True; c[t] += 1
        else: d += 1
    return d
def mad_b(arrivals, w, m):
    n = len(arrivals); best = n
    for mask in range(1 << n):
        ok = True
        for s in range(n):
            cn = Counter(arrivals[i] for i in range(s, min(n, s + w)) if mask >> i & 1)
            if cn and max(cn.values()) > m: ok = False; break
        if ok: best = min(best, n - bin(mask).count("1"))
    return best
check(minArrivalsToDiscard, mad_b, lambda: (lambda n: [arr(n, 1, 3), ri(1, n), ri(1, 3)])(ri(1, 10)), 300)
P(3679, "minArrivalsToDiscard", [["arrivals", "number[]"], ["w", "number"], ["m", "number"]], "number",
"""On day `i` (1-indexed by position in the array) one item of type `arrivals[i]` arrives. When an item arrives you either keep it or discard it right away; a discarded item never comes back.

You must make sure that, for every block of `w` consecutive days, each type appears at most `m` times among the items kept on those days. Return the minimum number of items you must discard.

Constraints: 1 ≤ arrivals.length ≤ 3000, 1 ≤ arrivals[i] ≤ 10⁵, 1 ≤ w ≤ arrivals.length, 1 ≤ m ≤ w.""", minArrivalsToDiscard,
 [[[1, 2, 1, 3, 1], 4, 2], [[1, 2, 3, 3, 3, 4], 3, 2], [[7, 7, 7, 7], 2, 1], [[5], 1, 1], [[1, 1, 1], 3, 3], [[2, 1, 2, 1, 2, 1], 3, 1]]
 + [(lambda n: [arr(n, 1, 4), ri(1, n), ri(1, 3)])(ri(5, 50)) for _ in range(3)]
 + [[arr(3000, 1, 20), 300, 10], [arr(3000, 1, 3), 3000, 100], [arr(2500, 1, 100000), 5, 1]])

# ---------------- 3722 Lexicographically Smallest String After Reverse ----------------
def lexSmallest(s):
    n = len(s); best = s
    for k in range(1, n + 1):
        a = s[:k][::-1] + s[k:]; b = s[:n - k] + s[n - k:][::-1]
        if a < best: best = a
        if b < best: best = b
    return best
def ls_b(s):
    n = len(s)
    return min([s[:k][::-1] + s[k:] for k in range(1, n + 1)] + [s[:n - k] + s[n - k:][::-1] for k in range(1, n + 1)])
check(lexSmallest, ls_b, lambda: [word(ri(1, 8), "abc")])
P(3722, "lexSmallest", [["s", "string"]], "string",
"""Choose an integer `k` with `1 ≤ k ≤ s.length` and then reverse either the first `k` characters of `s` or the last `k` characters of `s`. You must do this exactly once. Return the lexicographically smallest string you can get.

Constraints: 1 ≤ s.length ≤ 1000, s consists of lowercase English letters.""", lexSmallest,
 [["dcab"], ["abba"], ["zxy"], ["a"], ["ba"], ["aaab"]]
 + [[word(ri(5, 40), "abc")] for _ in range(3)] + [[word(1000, "abcdefghijklmnopqrstuvwxyz")], [word(1000, "ab")]])

# ---------------- 3730 Maximum Calories Burnt from Jumps ----------------
def maxCaloriesBurnt(heights):
    a = sorted(heights); i, j = 0, len(a) - 1; cur = 0; tot = 0; big = True
    while i <= j:
        if big: nxt = a[j]; j -= 1
        else: nxt = a[i]; i += 1
        tot += (cur - nxt) ** 2; cur = nxt; big = not big
    return tot
def mcb_b(heights):
    best = 0
    for p in permutations(heights):
        cur = 0; t = 0
        for h in p: t += (cur - h) ** 2; cur = h
        best = max(best, t)
    return best
check(maxCaloriesBurnt, mcb_b, lambda: [arr(ri(1, 7), 1, 20)], 300)
P(3730, "maxCaloriesBurnt", [["heights", "number[]"]], "number",
"""You start on the ground, at height 0. There are blocks with heights `heights[i]`, and you must jump onto every block exactly once, in any order you like. A jump from height `a` to height `b` burns `(a - b)²` calories. Return the most calories you can burn in total.

Constraints: 1 ≤ heights.length ≤ 3500, 1 ≤ heights[i] ≤ 10⁵.""", maxCaloriesBurnt,
 [[[1, 7, 9]], [[5, 2, 4]], [[3, 3]], [[100000]], [[1, 2, 3, 4, 5, 6]], [[10, 1, 10, 1]]]
 + [[arr(ri(5, 50), 1, 100)] for _ in range(3)] + [[arr(3500, 1, 10**5)], [arr(3000, 1, 3)]])

# ---------------- 3734 Lexicographically Smallest Palindromic Permutation Greater Than Target ----------------
def lexPalindromicPermutation(s, target):
    n = len(s); cnt = Counter(s); odd = [c for c in cnt if cnt[c] % 2]
    if len(odd) > n % 2: return ""
    mid = odd[0] if odd else ""; m = n // 2
    h = {c: cnt[c] // 2 for c in cnt}
    def pal(half): return half + mid + half[::-1]
    if Counter(target[:m]) == Counter({c: v for c, v in h.items() if v}):
        p = pal(target[:m])
        if p > target: return p
    rem = dict(h); best = None
    for i in range(m):
        t = target[i]
        if any(rem.get(c, 0) > 0 and c > t for c in rem): best = i
        if rem.get(t, 0) == 0: break
        rem[t] -= 1
    if best is None: return ""
    rem = dict(h)
    for c in target[:best]: rem[c] -= 1
    c = min(x for x in rem if rem[x] > 0 and x > target[best]); rem[c] -= 1
    half = target[:best] + c + "".join(x * rem[x] for x in sorted(rem))
    return pal(half)
def lpp_b(s, target):
    best = None
    for p in set(permutations(s)):
        p = "".join(p)
        if p == p[::-1] and p > target and (best is None or p < best): best = p
    return best or ""
def lppCase(n, abc):
    h = word(n // 2, abc); s = list(h + (R.choice(abc) if n % 2 else "") + h[::-1])
    if R.random() < .15: s[0] = R.choice(abc)
    R.shuffle(s); return ["".join(s), word(n, abc)]
check(lexPalindromicPermutation, lpp_b, lambda: lppCase(ri(1, 7), "abc"), 400)
P(3734, "lexPalindromicPermutation", [["s", "string"], ["target", "string"]], "string",
"""You get two lowercase strings `s` and `target` of the same length. Among all rearrangements of the letters of `s` that are palindromes and are lexicographically strictly greater than `target`, return the smallest one. Return the empty string `""` if there is none.

Constraints: 1 ≤ s.length = target.length ≤ 300, s and target consist of lowercase English letters.""", lexPalindromicPermutation,
 [["baba", "abba"], ["baba", "bbaa"], ["abc", "abb"], ["aac", "abb"], ["z", "a"], ["z", "z"]]
 + [lppCase(ri(2, 20), "abc") for _ in range(4)]
 + [lppCase(300, "abcdefghijklmnopqrstuvwxyz"), (lambda c: [c[0], "".join(sorted(c[0]))])(lppCase(299, "abcde"))])

# ---------------- 3750 Minimum Number of Flips to Reverse Binary String ----------------
def minimumFlips(n):
    b = bin(n)[2:]; return sum(x != y for x, y in zip(b, b[::-1]))
def mf_b(n):
    b = bin(n)[2:]; c = 0
    for i in range(len(b)):
        if b[i] != b[len(b) - 1 - i]: c += 1
    return c
check(minimumFlips, mf_b, lambda: [ri(1, 10**9)])
P(3750, "minimumFlips", [["n", "number"]], "number",
"""Write the positive integer `n` in binary without leading zeros, giving a string `s`. One flip changes a single bit of `s`. Return the minimum number of flips that make `s` equal to the reverse of the original `s`.

Constraints: 1 ≤ n ≤ 10⁹.""", minimumFlips,
 [[7], [10], [6], [1], [1000000000], [2], [12], [536870912]] + [[ri(1, 10**9)] for _ in range(4)])

# ---------------- 3752 Lexicographically Smallest Negated Permutation that Sums to Target ----------------
def lexSmallestNegatedPerm(n, target):
    S = n * (n + 1) // 2
    if abs(target) > S or (S - target) % 2: return []
    D = (S - target) // 2; neg = []; pos = []
    for i in range(n, 0, -1):
        if D >= i: D -= i; neg.append(-i)
        else: pos.append(i)
    return neg + pos[::-1]
def lsn_b(n, target):
    best = None
    for signs in product([1, -1], repeat=n):
        a = sorted(s * (i + 1) for i, s in enumerate(signs))
        if sum(a) == target and (best is None or a < best): best = a
    return best or []
check(lexSmallestNegatedPerm, lsn_b, lambda: (lambda n: [n, ri(-n * (n + 1) // 2 - 2, n * (n + 1) // 2 + 2)])(ri(1, 8)), 400)
P(3752, "lexSmallestNegatedPerm", [["n", "number"], ["target", "number"]], "number[]",
"""Build an array of length `n` that contains each of the numbers `1, 2, ..., n` exactly once, where each number may be written either as itself or negated, and placed in any order. The elements must add up to `target`.

Return the lexicographically smallest such array (compare element by element as integers), or an empty array if no such array exists.

Constraints: 1 ≤ n ≤ 2000, -10¹⁰ ≤ target ≤ 10¹⁰.""", lexSmallestNegatedPerm,
 [[3, 0], [1, 10000000000], [4, 4], [1, -1], [2, 1], [5, -15]]
 + [(lambda n: [n, ri(-n * (n + 1) // 2, n * (n + 1) // 2)])(ri(3, 40)) for _ in range(4)]
 + [[2000, 123457], [1500, -10**10], [1999, 1999 * 1000 - 2]])

# ---------------- 3766 Minimum Operations to Make Binary Palindrome ----------------
BPAL = [v for v in range(1, 1 << 14) if bin(v)[2:] == bin(v)[2:][::-1]]
def minOperations3766(nums):
    out = []
    for x in nums:
        i = bisect.bisect_left(BPAL, x)
        out.append(min(abs(BPAL[j] - x) for j in (i - 1, i) if 0 <= j < len(BPAL)))
    return out
def mo3766_b(nums):
    out = []
    for x in nums:
        d = 0
        while not any(y >= 1 and bin(y)[2:] == bin(y)[2:][::-1] for y in (x - d, x + d)): d += 1
        out.append(d)
    return out
check(minOperations3766, mo3766_b, lambda: [arr(ri(1, 10), 1, 5000)])
P(3766, "minOperations", [["nums", "number[]"]], "number[]",
"""A positive integer is a *binary palindrome* if its binary representation (without leading zeros) reads the same in both directions. For each `nums[i]` separately, an operation adds 1 or subtracts 1. Return an array whose `i`-th entry is the minimum number of operations to turn `nums[i]` into a binary palindrome.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 5000.""", minOperations3766,
 [[[1, 2, 4]], [[6, 7, 12]], [[5000]], [[3, 3]], [[10, 100, 1000]]]
 + [[arr(ri(5, 40), 1, 5000)] for _ in range(4)] + [[arr(3000, 1, 5000)], [list(range(1, 2001))]])

# ---------------- 3768 Minimum Inversion Count in Subarrays of Fixed Length ----------------
def minInversionCount(nums, k):
    vals = sorted(set(nums)); idx = {v: i + 1 for i, v in enumerate(vals)}; m = len(vals); bit = [0] * (m + 1)
    def add(i, d):
        while i <= m: bit[i] += d; i += i & -i
    def q(i):
        s = 0
        while i: s += bit[i]; i -= i & -i
        return s
    inv = 0; best = None
    for i, v in enumerate(nums):
        p = idx[v]
        if i >= k:
            w = idx[nums[i - k]]; add(w, -1); inv -= q(w - 1)
        sz = min(i, k - 1)
        inv += sz - q(p); add(p, 1)
        if i >= k - 1: best = inv if best is None else min(best, inv)
    return best
def mic_b(nums, k):
    return min(sum(1 for a in range(i, i + k) for b in range(a + 1, i + k) if nums[a] > nums[b]) for i in range(len(nums) - k + 1))
check(minInversionCount, mic_b, lambda: (lambda n: [arr(n, 1, 6), ri(1, n)])(ri(1, 10)), 400)
P(3768, "minInversionCount", [["nums", "number[]"], ["k", "number"]], "number",
"""An *inversion* in an array is a pair of indices `i < j` with `a[i] > a[j]`. Over all contiguous subarrays of `nums` of length exactly `k`, return the smallest number of inversions.

Constraints: 1 ≤ k ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹.""", minInversionCount,
 [[[3, 1, 2, 5, 4], 3], [[5, 3, 2, 1], 4], [[2, 1], 1], [[7], 1], [[4, 4, 4], 2], [[1, 3, 2, 6, 5, 4], 3]]
 + [(lambda n: [arr(n, 1, 20), ri(1, n)])(ri(5, 50)) for _ in range(3)]
 + [[arr(1500, 1, 10**9), 500], [list(range(1500, 0, -1)), 1200], [arr(1500, 1, 10), 40]])

# ---------------- 3775 Reverse Words With Same Vowel Count ----------------
def reverseWords(s):
    w = s.split(" "); vc = lambda x: sum(c in "aeiou" for c in x); t = vc(w[0])
    return " ".join([w[0]] + [x[::-1] if vc(x) == t else x for x in w[1:]])
def rw_b(s):
    out = []; first = None
    for x in s.split(" "):
        v = len([c for c in x if c in "aeiou"])
        if first is None: first = v; out.append(x)
        else: out.append("".join(reversed(x)) if v == first else x)
    return " ".join(out)
def sent(m, L): return " ".join(word(ri(1, L), "aeioubcdst") for _ in range(m))
check(reverseWords, rw_b, lambda: [sent(ri(1, 6), 5)])
P(3775, "reverseWords", [["s", "string"]], "string",
"""The string `s` is made of lowercase words separated by single spaces. Count the vowels (`a`, `e`, `i`, `o`, `u`) in the first word. Then reverse every later word that has exactly that many vowels, leaving the others unchanged. Return the new string.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase letters and single spaces, with no leading or trailing spaces.""", reverseWords,
 [["cat and mice"], ["book is nice"], ["banana healthy"], ["x"], ["rhythm myths crypt"], ["aa bb ab ba"]]
 + [[sent(ri(3, 12), 6)] for _ in range(3)] + [[sent(1500, 8)], [sent(2500, 3)]])

dump(__file__)

from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 2486 Append Characters to String to Make Subsequence ----------------
def appendCharacters(s, t):
    j = 0
    for ch in s:
        if j < len(t) and t[j] == ch: j += 1
    return len(t) - j
def appendCharacters_b(s, t):
    def sub(a, b):
        it = iter(b); return all(c in it for c in a)
    for k in range(len(t) + 1):
        if sub(t[:len(t) - k], s): return k
check(appendCharacters, appendCharacters_b, lambda: [word(ri(1, 8)), word(ri(1, 8))])
P(2486, "appendCharacters", [["s", "string"], ["t", "string"]], "number",
"""You may append characters to the end of `s`. Return the fewest characters you must append so that `t` becomes a subsequence of `s` (obtained by deleting zero or more characters of `s` without changing the order of the rest).

Constraints: 1 ≤ s.length, t.length ≤ 10⁴, both consist of lowercase English letters.""", appendCharacters,
 [["coaching", "coding"], ["abcde", "a"], ["z", "abcde"], ["a", "a"], ["aaa", "aaaa"]]
 + [[word(ri(1, 50)), word(ri(1, 20))] for _ in range(4)]
 + [[word(10**4, "ab"), word(5000, "ab")], [word(10**4, AZ), word(10**4, AZ)]])

# ---------------- 2491 Divide Players Into Teams of Equal Skill ----------------
def dividePlayers(skill):
    a = sorted(skill); n = len(a); s = a[0] + a[-1]; tot = 0
    for i in range(n // 2):
        if a[i] + a[n - 1 - i] != s: return -1
        tot += a[i] * a[n - 1 - i]
    return tot
def dividePlayers_b(skill):
    best = set()
    def go(rest, acc, tgt):
        if not rest: best.add(acc); return
        x = rest[0]
        for i in range(1, len(rest)):
            if tgt is None or x + rest[i] == tgt:
                go(rest[1:i] + rest[i + 1:], acc + x * rest[i], x + rest[i])
    go(skill, 0, None)
    return -1 if not best else best.pop() if len(best) == 1 else (_ for _ in ()).throw(AssertionError("ambiguous"))
check(dividePlayers, dividePlayers_b, lambda: [R.choice([arr(2 * ri(1, 4), 1, 5), (lambda h: h + [7 - x for x in h])(arr(ri(1, 4), 1, 6))])])
def dpCase(n, hi):
    h = arr(n // 2, 1, hi - 1); a = h + [hi - x for x in h]; R.shuffle(a); return [a]
P(2491, "dividePlayers", [["skill", "number[]"]], "number",
"""An even number of players have skills `skill[i]`. Split them into teams of exactly two so that every team has the same total skill. The chemistry of a team is the product of its two skills. Return the sum of the chemistry of all teams, or -1 if no such split exists.

Constraints: 2 ≤ skill.length ≤ 3000, skill.length is even, 1 ≤ skill[i] ≤ 1000.""", dividePlayers,
 [[[3, 2, 5, 1, 3, 4]], [[3, 4]], [[1, 1, 2, 3]], [[5, 5, 5, 5]], [[1, 2, 3, 5]]]
 + [dpCase(2 * ri(1, 30), 20) for _ in range(3)] + [[arr(40, 1, 10)]]
 + [dpCase(3000, 1000), [dpCase(3000, 1000)[0][:-1] + [1000]]])

# ---------------- 2503 Maximum Number of Points From Grid Queries ----------------
def maxPoints(grid, queries):
    m, n = len(grid), len(grid[0])
    order = sorted(range(len(queries)), key=lambda i: queries[i])
    seen = [[False] * n for _ in range(m)]; seen[0][0] = True
    pq = [(grid[0][0], 0, 0)]; cnt = 0; out = [0] * len(queries)
    for qi in order:
        q = queries[qi]
        while pq and pq[0][0] < q:
            _, r, c = heapq.heappop(pq); cnt += 1
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and not seen[nr][nc]:
                    seen[nr][nc] = True; heapq.heappush(pq, (grid[nr][nc], nr, nc))
        out[qi] = cnt
    return out
def maxPoints_b(grid, queries):
    m, n = len(grid), len(grid[0]); out = []
    for q in queries:
        if grid[0][0] >= q: out.append(0); continue
        seen = {(0, 0)}; st = [(0, 0)]
        while st:
            r, c = st.pop()
            for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in seen and grid[nr][nc] < q:
                    seen.add((nr, nc)); st.append((nr, nc))
        out.append(len(seen))
    return out
check(maxPoints, maxPoints_b, lambda: [grid(ri(1, 5), ri(1, 5), 1, 9), arr(ri(1, 6), 1, 11)])
P(2503, "maxPoints", [["grid", "number[][]"], ["queries", "number[]"]], "number[]",
"""You have an `m x n` grid of positive integers. For each query value `q`, start at the top-left cell and repeat: if `q` is strictly greater than the value of your current cell, you score a point the first time you are on that cell and may move to any of its 4 neighbours; otherwise the process stops. Return, for each query, the most points you can collect. Queries are independent.

Equivalently: the answer is the number of cells reachable from the top-left cell through cells whose values are all strictly less than `q` (0 if the top-left cell itself is not less than `q`).

Constraints: 1 ≤ m, n ≤ 60, m · n ≤ 3600, 1 ≤ grid[i][j] ≤ 10⁶, 1 ≤ queries.length ≤ 1000, 1 ≤ queries[i] ≤ 10⁶.""", maxPoints,
 [[[[1, 2, 3], [2, 5, 7], [3, 5, 1]], [5, 6, 2]], [[[5, 2, 1], [1, 1, 2]], [3]], [[[4]], [4, 5, 1]]]
 + [[grid(ri(1, 8), ri(1, 8), 1, 20), arr(ri(1, 10), 1, 22)] for _ in range(4)]
 + [[grid(60, 60, 1, 1000), arr(1000, 1, 1001)]])

# ---------------- 2511 Maximum Enemy Forts That Can Be Captured ----------------
def captureForts(forts):
    best, last = 0, -1
    for i, f in enumerate(forts):
        if f != 0:
            if last != -1 and forts[last] == -f: best = max(best, i - last - 1)
            last = i
    return best
def captureForts_b(forts):
    n, best = len(forts), 0
    for i in range(n):
        for j in range(n):
            if forts[i] == 1 and forts[j] == -1 and all(forts[k] == 0 for k in range(min(i, j) + 1, max(i, j))):
                best = max(best, abs(i - j) - 1)
    return best
check(captureForts, captureForts_b, lambda: [[R.choice([-1, 0, 0, 0, 1]) for _ in range(ri(1, 10))]])
fc = lambda n: [[R.choice([-1, 0, 0, 0, 0, 0, 1]) for _ in range(n)]]
P(2511, "captureForts", [["forts", "number[]"]], "number",
"""Positions on a line are described by `forts`: `1` is one of your forts, `-1` is an empty position, and `0` is an enemy fort. You may move an army from one of your forts at `i` to an empty position `j` provided every position strictly between `i` and `j` holds an enemy fort; all of those are captured. Return the most enemy forts a single such move can capture (0 if no move is possible or you have no fort).

Constraints: 1 ≤ forts.length ≤ 1000, forts[i] ∈ {-1, 0, 1}.""", captureForts,
 [[[1, 0, 0, -1, 0, 0, 0, 0, 1]], [[0, 0, 1, -1]], [[1, 1, 0, 0]], [[0]], [[-1, 0, 0, 0, 1]], [[1, 0, -1, 0, 0, 1]]]
 + [fc(ri(1, 40)) for _ in range(3)] + [fc(1000), [[1] + [0] * 998 + [-1]]])

# ---------------- 2516 Take K of Each Character From Left and Right ----------------
def takeCharacters(s, k):
    tot = Counter(s)
    if any(tot[c] < k for c in "abc"): return -1
    cnt = Counter(); l = 0; best = 0
    for r, ch in enumerate(s):
        cnt[ch] += 1
        while cnt[ch] > tot[ch] - k: cnt[s[l]] -= 1; l += 1
        best = max(best, r - l + 1)
    return len(s) - best
def takeCharacters_b(s, k):
    n, best = len(s), -1
    for i in range(n + 1):
        for j in range(n - i + 1):
            t = s[:i] + s[n - j:]
            if all(t.count(c) >= k for c in "abc") and (best == -1 or i + j < best): best = i + j
    return best
check(takeCharacters, takeCharacters_b, lambda: [word(ri(1, 9)), ri(0, 3)])
P(2516, "takeCharacters", [["s", "string"], ["k", "number"]], "number",
"""The string `s` contains only `'a'`, `'b'` and `'c'`. Each minute you remove either the leftmost or the rightmost remaining character. Return the fewest minutes needed to have removed at least `k` of each of the three letters, or -1 if that is impossible.

Constraints: 1 ≤ s.length ≤ 10⁴, 0 ≤ k ≤ s.length.""", takeCharacters,
 [["aabaaaacaabc", 2], ["a", 1], ["abc", 0], ["cbbaac", 1], ["abcabc", 2], ["aaab", 1]]
 + [[word(ri(5, 40)), ri(0, 6)] for _ in range(3)] + [[word(10**4), 3000], [word(10**4), 1]])

# ---------------- 2524 Maximum Frequency Score of a Subarray ----------------
def maxFrequencyScore(nums, k):
    cnt = Counter(); sc = 0; best = 0
    def add(x, d):
        nonlocal sc
        c = cnt[x]; old = pow(x, c, MOD) if c else 0
        cnt[x] = c + d; new = pow(x, c + d, MOD) if c + d else 0
        sc = (sc + new - old) % MOD
    for i, x in enumerate(nums):
        add(x, 1)
        if i >= k: add(nums[i - k], -1)
        if i >= k - 1: best = max(best, sc)
    return best
def maxFrequencyScore_b(nums, k):
    return max(sum(pow(v, c, MOD) for v, c in Counter(nums[i:i + k]).items()) % MOD for i in range(len(nums) - k + 1))
check(maxFrequencyScore, maxFrequencyScore_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 10), 1, 6)))
check(maxFrequencyScore, maxFrequencyScore_b, lambda: (lambda a: [a, ri(1, len(a))])([R.choice([999999, 10**6, 77777]) for _ in range(ri(1, 12))]), 100)
P(2524, "maxFrequencyScore", [["nums", "number[]"], ["k", "number"]], "number",
"""The frequency score of an array is the sum, over each distinct value `v` in it, of `v` raised to the number of times `v` occurs, with the whole sum taken modulo 10⁹ + 7. Return the largest frequency score among all subarrays of `nums` of length exactly `k`. Compare the scores after the modulo is applied.

Constraints: 1 ≤ k ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁶.""", maxFrequencyScore,
 [[[1, 1, 1, 2, 1, 2], 3], [[1, 1, 1, 1, 1, 1], 4], [[5, 3, 5], 1], [[1000000, 1000000], 2], [[2, 2, 2, 3], 4]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(1, 40), 1, 10)) for _ in range(3)]
 + [[arr(3000, 1, 50), 300], [[R.choice([999983, 10**6, 123456]) for _ in range(2000)], 700]])

# ---------------- 2537 Count the Number of Good Subarrays ----------------
def countGood(nums, k):
    cnt = Counter(); pairs = 0; l = 0; res = 0
    for x in nums:
        pairs += cnt[x]; cnt[x] += 1
        while pairs >= k:
            cnt[nums[l]] -= 1; pairs -= cnt[nums[l]]; l += 1
        res += l
    return res
def countGood_b(nums, k):
    n, res = len(nums), 0
    for i in range(n):
        for j in range(i, n):
            c = Counter(nums[i:j + 1])
            if sum(v * (v - 1) // 2 for v in c.values()) >= k: res += 1
    return res
check(countGood, countGood_b, lambda: [arr(ri(1, 10), 1, 3), ri(1, 6)])
P(2537, "countGood", [["nums", "number[]"], ["k", "number"]], "number",
"""A subarray is good if it contains at least `k` pairs of indices `(i, j)` with `i < j` and equal values. Return the number of good subarrays of `nums`.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", countGood,
 [[[1, 1, 1, 1, 1], 10], [[3, 1, 4, 3, 2, 2, 4], 2], [[1, 2, 3], 1], [[7, 7], 1]]
 + [[arr(ri(1, 50), 1, 4), ri(1, 30)] for _ in range(4)]
 + [[arr(3000, 1, 50), 1500], [arr(2000, 1, 10**9), 1], [[5] * 3000, 10**9]])

# ---------------- 2540 Minimum Common Value ----------------
def getCommon(nums1, nums2):
    i = j = 0
    while i < len(nums1) and j < len(nums2):
        if nums1[i] == nums2[j]: return nums1[i]
        if nums1[i] < nums2[j]: i += 1
        else: j += 1
    return -1
def getCommon_b(nums1, nums2):
    s = set(nums1) & set(nums2); return min(s) if s else -1
srt = lambda n, hi: sorted(arr(n, 1, hi))
check(getCommon, getCommon_b, lambda: [srt(ri(1, 8), 15), srt(ri(1, 8), 15)])
P(2540, "getCommon", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Both arrays are sorted in non-decreasing order. Return the smallest integer that appears in both, or -1 if they share no value.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹.""", getCommon,
 [[[1, 2, 3], [2, 4]], [[1, 2, 3, 6], [2, 3, 4, 5]], [[1, 3, 5], [2, 4, 6]], [[7], [7]]]
 + [[srt(ri(1, 30), 60), srt(ri(1, 30), 60)] for _ in range(4)]
 + [[sorted(R.sample(range(1, 10**6, 2), 1000)), sorted(R.sample(range(2, 10**6, 2), 1000))],
    [srt(1000, 10**5), srt(1000, 10**5)]])

# ---------------- 2555 Maximize Win From Two Segments ----------------
def maximizeWin(prizePositions, k):
    p = prizePositions; n = len(p); best = [0] * (n + 1); j = 0; ans = 0
    for i in range(n):
        while p[i] - p[j] > k: j += 1
        ans = max(ans, i - j + 1 + best[j])
        best[i + 1] = max(best[i], i - j + 1)
    return ans
def maximizeWin_b(prizePositions, k):
    st = sorted(set(prizePositions)); ans = 0
    for a in st:
        for b in st:
            ans = max(ans, sum(1 for x in prizePositions if a <= x <= a + k or b <= x <= b + k))
    return ans
check(maximizeWin, maximizeWin_b, lambda: [srt(ri(1, 10), 15), ri(0, 5)])
P(2555, "maximizeWin", [["prizePositions", "number[]"], ["k", "number"]], "number",
"""Prizes lie on the number line at the positions in `prizePositions` (sorted, possibly repeated). You choose two segments `[l1, l1 + k]` and `[l2, l2 + k]` with integer endpoints; they may overlap. You win every prize whose position is inside at least one segment (endpoints included). Return the most prizes you can win.

Constraints: 1 ≤ prizePositions.length ≤ 3000, 1 ≤ prizePositions[i] ≤ 10⁹, prizePositions is sorted in non-decreasing order, 0 ≤ k ≤ 10⁹.""", maximizeWin,
 [[[1, 1, 2, 2, 3, 3, 5], 2], [[1, 2, 3, 4], 0], [[5], 3], [[1, 10, 20, 30], 9]]
 + [[srt(ri(1, 50), 100), ri(0, 20)] for _ in range(4)]
 + [[srt(3000, 10**5), 200], [srt(1500, 10**9), 10**8]])

# ---------------- 2562 Find the Array Concatenation Value ----------------
def findTheArrayConcVal(nums):
    i, j, t = 0, len(nums) - 1, 0
    while i < j: t += int(str(nums[i]) + str(nums[j])); i += 1; j -= 1
    if i == j: t += nums[i]
    return t
def findTheArrayConcVal_b(nums):
    a = list(nums); t = 0
    while a:
        if len(a) == 1: t += a.pop()
        else: t += int(str(a.pop(0)) + str(a.pop()))
    return t
check(findTheArrayConcVal, findTheArrayConcVal_b, lambda: [arr(ri(1, 9), 1, 999)])
P(2562, "findTheArrayConcVal", [["nums", "number[]"]], "number",
"""Start with a total of 0. While `nums` is not empty: if it has at least two elements, write its first element followed by its last element as one decimal number (for example 15 and 49 give 1549), add that to the total and delete both; if it has one element, add it to the total and delete it. Return the total.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁴.""", findTheArrayConcVal,
 [[[7, 52, 2, 4]], [[5, 14, 13, 8, 12]], [[9]], [[10000, 10000]]]
 + [[arr(ri(1, 30), 1, 10**4)] for _ in range(4)] + [[arr(1000, 1, 10**4)], [arr(999, 1, 10**4)]])

# ---------------- 2563 Count the Number of Fair Pairs ----------------
def countFairPairs(nums, lower, upper):
    a = sorted(nums)
    def below(x):  # pairs with sum < x
        i, j, c = 0, len(a) - 1, 0
        while i < j:
            if a[i] + a[j] < x: c += j - i; i += 1
            else: j -= 1
        return c
    return below(upper + 1) - below(lower)
def countFairPairs_b(nums, lower, upper):
    return sum(1 for i, j in combinations(range(len(nums)), 2) if lower <= nums[i] + nums[j] <= upper)
check(countFairPairs, countFairPairs_b, lambda: (lambda l: [arr(ri(1, 10), -10, 10), l, l + ri(0, 10)])(ri(-20, 20)))
P(2563, "countFairPairs", [["nums", "number[]"], ["lower", "number"], ["upper", "number"]], "number",
"""Return the number of index pairs `(i, j)` with `i < j` and `lower ≤ nums[i] + nums[j] ≤ upper`.

Constraints: 1 ≤ nums.length ≤ 2000, -10⁹ ≤ nums[i] ≤ 10⁹, -10⁹ ≤ lower ≤ upper ≤ 10⁹.""", countFairPairs,
 [[[0, 1, 7, 4, 4, 5], 3, 6], [[1, 7, 9, 2, 5], 11, 11], [[5], 0, 100], [[2, 2, 2], 4, 4]]
 + [(lambda l: [arr(ri(1, 50), -30, 30), l, l + ri(0, 30)])(ri(-40, 40)) for _ in range(4)]
 + [[arr(2000, -10**6, 10**6), -5 * 10**5, 5 * 10**5], [arr(1200, -10**9, 10**9), -10**9, 10**9]])

# ---------------- 2565 Subsequence With the Minimum Score ----------------
def minimumScore(s, t):
    n, m = len(s), len(t)
    suf = [n] * (m + 1)  # suf[j]: largest start such that t[j:] is a subsequence of s[start:]; -1 if impossible
    i = n - 1
    for j in range(m - 1, -1, -1):
        while i >= 0 and s[i] != t[j]: i -= 1
        suf[j] = i; i -= 1
    best = m; j = 0
    while j <= m and suf[j] < 0: j += 1   # first j with t[j:] matchable
    best = j
    p = 0  # s pointer while matching prefix
    for i2 in range(m):
        while p < n and s[p] != t[i2]: p += 1
        if p == n: break
        p += 1
        # prefix t[:i2+1] uses s[:p]; need suffix start j > i2 with suf[j] >= p
        j = max(j, i2 + 1)
        while j < m and suf[j] < p: j += 1
        best = min(best, j - i2 - 1)
    return best
def minimumScore_b(s, t):
    def sub(a, b):
        it = iter(b); return all(c in it for c in a)
    m = len(t)
    return min(j - i for i in range(m + 1) for j in range(i, m + 1) if sub(t[:i] + t[j:], s))
check(minimumScore, minimumScore_b, lambda: [word(ri(1, 8)), word(ri(1, 8))], 400)
P(2565, "minimumScore", [["s", "string"], ["t", "string"]], "number",
"""You may delete any characters from `t`. If you delete none, the score is 0. Otherwise, let `left` be the smallest and `right` the largest index (in the original `t`) of a deleted character; the score is `right - left + 1`. Return the minimum score that makes `t` a subsequence of `s`.

Constraints: 1 ≤ s.length, t.length ≤ 10⁴, both consist of lowercase English letters.""", minimumScore,
 [["abacaba", "bzaa"], ["cde", "xyz"], ["abc", "abc"], ["a", "aaaa"], ["ab", "ba"]]
 + [[word(ri(5, 40)), word(ri(1, 20))] for _ in range(4)]
 + [[word(10**4), word(10**4)], [word(10**4, AZ), word(3000, AZ[:5])]])

# ---------------- 2570 Merge Two 2D Arrays by Summing Values ----------------
def mergeArrays(nums1, nums2):
    d = defaultdict(int)
    for i, v in nums1 + nums2: d[i] += v
    return [[i, d[i]] for i in sorted(d)]
def mergeArrays_b(nums1, nums2):
    i = j = 0; out = []
    while i < len(nums1) or j < len(nums2):
        if j == len(nums2) or (i < len(nums1) and nums1[i][0] < nums2[j][0]): out.append(nums1[i][:]); i += 1
        elif i == len(nums1) or nums2[j][0] < nums1[i][0]: out.append(nums2[j][:]); j += 1
        else: out.append([nums1[i][0], nums1[i][1] + nums2[j][1]]); i += 1; j += 1
    return out
def ida(n, hi): return [[x, ri(1, 1000)] for x in sorted(R.sample(range(1, hi + 1), n))]
check(mergeArrays, mergeArrays_b, lambda: [ida(ri(1, 6), 10), ida(ri(1, 6), 10)])
P(2570, "mergeArrays", [["nums1", "number[][]"], ["nums2", "number[][]"]], "number[][]",
"""Each array holds pairs `[id, val]`, sorted by `id` with distinct ids within the array. Merge them into one array sorted by `id` that contains each id appearing in either input exactly once, with its value equal to the sum of its values in the two inputs (an id missing from one input counts 0 there).

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 1 ≤ id ≤ 1000, 1 ≤ val ≤ 1000.""", mergeArrays,
 [[[[1, 2], [2, 3], [4, 5]], [[1, 4], [3, 2], [4, 1]]], [[[2, 4], [3, 6], [5, 5]], [[1, 3], [4, 3]]], [[[1, 1]], [[1, 1]]]]
 + [[ida(ri(1, 20), 40), ida(ri(1, 20), 40)] for _ in range(4)] + [[ida(1000, 1000), ida(600, 1000)]])

# ---------------- 2576 Find the Maximum Number of Marked Indices ----------------
def maxNumOfMarkedIndices(nums):
    a = sorted(nums); n = len(a); i = 0
    for j in range((n + 1) // 2, n):
        if i < n // 2 and 2 * a[i] <= a[j]: i += 1
    return 2 * i
def maxNumOfMarkedIndices_b(nums):
    n = len(nums)
    @lru_cache(None)
    def go(mask):
        best = 0
        for i in range(n):
            if mask >> i & 1: continue
            for j in range(n):
                if i != j and not mask >> j & 1 and 2 * nums[i] <= nums[j]:
                    best = max(best, 2 + go(mask | 1 << i | 1 << j))
        return best
    return go(0)
check(maxNumOfMarkedIndices, maxNumOfMarkedIndices_b, lambda: [arr(ri(1, 8), 1, 12)], 150)
P(2576, "maxNumOfMarkedIndices", [["nums", "number[]"]], "number",
"""All indices start unmarked. Repeatedly you may pick two different unmarked indices `i` and `j` with `2 · nums[i] ≤ nums[j]` and mark both. Return the largest number of indices you can mark.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹.""", maxNumOfMarkedIndices,
 [[[3, 5, 2, 4]], [[9, 2, 5, 4]], [[7, 6, 8]], [[1]], [[1, 2, 2, 4, 4, 8]]]
 + [[arr(ri(1, 50), 1, 30)] for _ in range(4)] + [[arr(2000, 1, 10**9)], [arr(2999, 1, 100)]])

# ---------------- 2592 Maximize Greatness of an Array ----------------
def maximizeGreatness(nums):
    a = sorted(nums); i = 0
    for x in a:
        if x > a[i]: i += 1
    return i
def maximizeGreatness_b(nums):
    return max(sum(p > q for p, q in zip(perm, nums)) for perm in set(permutations(nums)))
check(maximizeGreatness, maximizeGreatness_b, lambda: [arr(ri(1, 7), 0, 5)], 150)
P(2592, "maximizeGreatness", [["nums", "number[]"]], "number",
"""You may reorder `nums` into any permutation `perm`. The greatness of `perm` is the number of indices `i` with `perm[i] > nums[i]`. Return the largest greatness you can achieve.

Constraints: 1 ≤ nums.length ≤ 4000, 0 ≤ nums[i] ≤ 10⁹.""", maximizeGreatness,
 [[[1, 3, 5, 2, 1, 3, 1]], [[1, 2, 3, 4]], [[4, 4, 4]], [[0]], [[1, 1, 2, 2, 2, 3]]]
 + [[arr(ri(1, 50), 0, 10)] for _ in range(4)] + [[arr(1800, 0, 10**9)], [arr(4000, 0, 20)]])

# ---------------- 2604 Minimum Time to Eat All Grains ----------------
def minimumTime2604(hens, grains):
    h = sorted(hens); g = sorted(grains)
    def ok(T):
        j = 0
        for x in h:
            if j == len(g): return True
            if g[j] < x:
                d = x - g[j]
                if d > T: return False
                reach = max(x + T - 2 * d, x + (T - d) // 2)
            else:
                reach = x + T
            while j < len(g) and g[j] <= reach: j += 1
        return j == len(g)
    lo, hi = 0, 4 * 10**9
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
def minimumTime2604_b(hens, grains):
    best = None
    for asg in product(range(len(hens)), repeat=len(grains)):
        worst = 0
        for k, x in enumerate(hens):
            pts = [grains[i] for i in range(len(grains)) if asg[i] == k]
            if not pts: continue
            L, Rr = min(min(pts), x), max(max(pts), x)
            worst = max(worst, min(2 * (x - L) + (Rr - x), 2 * (Rr - x) + (x - L)))
        if best is None or worst < best: best = worst
    return best
check(minimumTime2604, minimumTime2604_b, lambda: [arr(ri(1, 3), 0, 20), arr(ri(1, 5), 0, 20)], 300)
P(2604, "minimumTime", [["hens", "number[]"], ["grains", "number[]"]], "number",
"""Hens and grains sit at integer positions on a line (`hens[i]` and `grains[j]`; several may share a position). Every second, each hen may move one unit left or right, or stay; all hens move at the same time and independently. A hen eats a grain instantly when it is at the grain's position, and one hen may eat any number of grains. Return the minimum number of seconds after which every grain can have been eaten.

Constraints: 1 ≤ hens.length, grains.length ≤ 1000, 0 ≤ hens[i], grains[j] ≤ 10⁹.""", minimumTime2604,
 [[[3, 6, 7], [2, 4, 7, 9]], [[4, 6, 109, 111, 213, 215], [5, 110, 214]], [[5], [5]], [[10], [0, 20]], [[0], [7, 3, 1]]]
 + [[arr(ri(1, 10), 0, 100), arr(ri(1, 30), 0, 100)] for _ in range(3)]
 + [[arr(800, 0, 10**9), arr(1000, 0, 10**9)], [arr(20, 0, 10**9), arr(1000, 0, 10**9)]])

# ---------------- 2653 Sliding Subarray Beauty ----------------
def getSubarrayBeauty(nums, k, x):
    cnt = [0] * 101; out = []
    for i, v in enumerate(nums):
        cnt[v + 50] += 1
        if i >= k: cnt[nums[i - k] + 50] -= 1
        if i >= k - 1:
            s, ans = 0, 0
            for t in range(50):
                s += cnt[t]
                if s >= x: ans = t - 50; break
            out.append(ans)
    return out
def getSubarrayBeauty_b(nums, k, x):
    out = []
    for i in range(len(nums) - k + 1):
        neg = sorted(v for v in nums[i:i + k] if v < 0)
        out.append(neg[x - 1] if len(neg) >= x else 0)
    return out
def sbCase(n):
    k = ri(1, n); return [arr(n, -50, 50), k, ri(1, k)]
check(getSubarrayBeauty, getSubarrayBeauty_b, lambda: sbCase(ri(1, 10)))
P(2653, "getSubarrayBeauty", [["nums", "number[]"], ["k", "number"], ["x", "number"]], "number[]",
"""For every subarray of `nums` of length `k`, from left to right, report its beauty: the `x`-th smallest negative number in the subarray (counting repeated values separately), or 0 if the subarray has fewer than `x` negative numbers.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ x ≤ k ≤ nums.length, -50 ≤ nums[i] ≤ 50.""", getSubarrayBeauty,
 [[[1, -1, -3, -2, 3], 3, 2], [[-1, -2, -3, -4, -5], 2, 2], [[-3, 1, 2, -3, 0, -3], 2, 1], [[5], 1, 1]]
 + [sbCase(ri(1, 40)) for _ in range(4)] + [[arr(2000, -50, 50), 300, 77], [arr(1500, -50, 50), 5, 2]])

# ---------------- 2674 Split a Circular Linked List ----------------
def splitCircularLinkedList(head, pos):
    h = (len(head) + 1) // 2
    return [head[:h], head[h:]]
P(2674, "splitCircularLinkedList", [["head", "ListNode"], ["pos", "number"]], "number[][]",
"""`head` is a circular linked list: its last node points back to the first one (`pos` is always 0 and is used only to build the input). Split it into two circular lists: the first takes the first `ceil(n / 2)` nodes, in order, and the second takes the remaining nodes, in order. Return the two lists as arrays of values, each listed starting from its first node: `[firstHalf, secondHalf]`.

Constraints: 2 ≤ n ≤ 1000 nodes, 0 ≤ node value ≤ 10⁹.""", splitCircularLinkedList,
 [[[1, 5, 7], 0], [[2, 6, 1, 5], 0], [[4, 4], 0], [[1, 2, 3, 4, 5, 6, 7, 8, 9], 0]]
 + [[arr(ri(2, 30), 0, 100), 0] for _ in range(4)] + [[arr(1000, 0, 10**9), 0], [arr(999, 0, 9), 0]], link=[0, 1])

# ---------------- 2697 Lexicographically Smallest Palindrome ----------------
def makeSmallestPalindrome(s):
    a = list(s); n = len(a)
    for i in range(n // 2):
        a[i] = a[n - 1 - i] = min(a[i], a[n - 1 - i])
    return "".join(a)
def makeSmallestPalindrome_b(s):
    n = len(s); best = None
    for t in product(*[sorted({s[i], s[n - 1 - i]}) for i in range(n)]):
        t = "".join(t)
        if t != t[::-1]: continue
        key = (sum(x != y for x, y in zip(s, t)), t)
        if best is None or key < best: best = key
    return best[1]
check(makeSmallestPalindrome, makeSmallestPalindrome_b, lambda: [word(ri(1, 8), "abcd")])
P(2697, "makeSmallestPalindrome", [["s", "string"]], "string",
"""In one operation you replace one character of `s` with any lowercase letter. Turn `s` into a palindrome using the fewest operations; among all palindromes reachable with that fewest number, return the lexicographically smallest.

Constraints: 1 ≤ s.length ≤ 1000, s consists of lowercase English letters.""", makeSmallestPalindrome,
 [["egcfe"], ["abcd"], ["seven"], ["a"], ["zz"], ["racecar"]]
 + [[word(ri(1, 30), AZ)] for _ in range(3)] + [[word(1000, AZ)], [word(999, "xy")]])

# ---------------- 2730 Find the Longest Semi-Repetitive Substring ----------------
def longestSemiRepetitiveSubstring(s):
    l, pairs, best = 0, 0, 0
    for r in range(len(s)):
        if r and s[r] == s[r - 1]: pairs += 1
        while pairs > 1:
            if s[l] == s[l + 1]: pairs -= 1
            l += 1
        best = max(best, r - l + 1)
    return best
def longestSemiRepetitiveSubstring_b(s):
    n = len(s)
    return max(j - i for i in range(n) for j in range(i + 1, n + 1) if sum(s[k] == s[k + 1] for k in range(i, j - 1)) <= 1)
check(longestSemiRepetitiveSubstring, longestSemiRepetitiveSubstring_b, lambda: [word(ri(1, 10), "012")])
P(2730, "longestSemiRepetitiveSubstring", [["s", "string"]], "number",
"""A string of digits is semi-repetitive if it has at most one pair of adjacent equal characters. Return the length of the longest semi-repetitive substring of `s`.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of digits `'0'`–`'9'`.""", longestSemiRepetitiveSubstring,
 [["52233"], ["5494"], ["1111111"], ["7"], ["0010"]]
 + [[word(ri(1, 40), "012")] for _ in range(4)] + [[word(10**4, "01")], [word(10**4, "0123456789")]])

# ---------------- 2743 Count Substrings Without Repeating Character ----------------
def numberOfSpecialSubstrings(s):
    last = {}; l = 0; res = 0
    for r, ch in enumerate(s):
        if ch in last and last[ch] >= l: l = last[ch] + 1
        last[ch] = r; res += r - l + 1
    return res
def numberOfSpecialSubstrings_b(s):
    n = len(s)
    return sum(1 for i in range(n) for j in range(i + 1, n + 1) if len(set(s[i:j])) == j - i)
check(numberOfSpecialSubstrings, numberOfSpecialSubstrings_b, lambda: [word(ri(1, 10), "abcd")])
P(2743, "numberOfSpecialSubstrings", [["s", "string"]], "number",
"""A substring is special if no character occurs in it more than once. Return the number of special non-empty substrings of `s` (substrings at different positions count separately).

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", numberOfSpecialSubstrings,
 [["abcd"], ["ooo"], ["abab"], ["z"], ["abcabcbb"]]
 + [[word(ri(1, 40), AZ[:ri(1, 8)])] for _ in range(4)] + [[word(10**4, AZ)], [AZ * 384]])

# ---------------- 2747 Count Zero Request Servers ----------------
def countServers(n, logs, x, queries):
    lg = sorted(logs, key=lambda e: e[1]); order = sorted(range(len(queries)), key=lambda i: queries[i])
    cnt = Counter(); out = [0] * len(queries); l = r = 0
    for qi in order:
        q = queries[qi]
        while r < len(lg) and lg[r][1] <= q: cnt[lg[r][0]] += 1; r += 1
        while l < r and lg[l][1] < q - x:
            cnt[lg[l][0]] -= 1
            if cnt[lg[l][0]] == 0: del cnt[lg[l][0]]
            l += 1
        out[qi] = n - len(cnt)
    return out
def countServers_b(n, logs, x, queries):
    return [n - len({s for s, t in logs if q - x <= t <= q}) for q in queries]
def csCase(n, m, T, Q):
    x = ri(1, T // 2)
    return [n, [[ri(1, n), ri(1, T)] for _ in range(m)], x, [ri(x + 1, T) for _ in range(Q)]]
check(countServers, countServers_b, lambda: csCase(ri(1, 5), ri(1, 8), ri(4, 20), ri(1, 5)))
P(2747, "countServers", [["n", "number"], ["logs", "number[][]"], ["x", "number"], ["queries", "number[]"]], "number[]",
"""There are `n` servers numbered 1 to `n`. Each entry `[serverId, time]` of `logs` says that server `serverId` received a request at `time`. For each query `q`, return how many servers received no request at any time in the closed interval `[q - x, q]`.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ logs.length ≤ 1000, 1 ≤ logs[i][1] ≤ 10⁶, 1 ≤ x ≤ 10⁵, x < queries[i] ≤ 10⁶, 1 ≤ queries.length ≤ 700.""", countServers,
 [[3, [[1, 3], [2, 6], [1, 5]], 5, [10, 11]], [3, [[2, 4], [2, 1], [1, 2], [3, 1]], 2, [3, 4]], [1, [[1, 1]], 1, [2, 3]]]
 + [csCase(ri(1, 10), ri(1, 30), 50, ri(1, 10)) for _ in range(4)]
 + [[10**5, [[ri(1, 10**5), ri(1, 10**6)] for _ in range(1000)], 10**5, [ri(10**5 + 1, 10**6) for _ in range(700)]],
    [20, [[ri(1, 20), ri(1, 10**6)] for _ in range(600)], 1000, [ri(1001, 10**6) for _ in range(500)]]])

# ---------------- 2760 Longest Even Odd Subarray With Threshold ----------------
def longestAlternatingSubarray(nums, threshold):
    best = cur = 0
    for i, v in enumerate(nums):
        if v > threshold: cur = 0
        elif cur and v % 2 != nums[i - 1] % 2: cur += 1
        elif v % 2 == 0: cur = 1
        else: cur = 0
        best = max(best, cur)
    return best
def longestAlternatingSubarray_b(nums, threshold):
    n, best = len(nums), 0
    for l in range(n):
        for r in range(l, n):
            a = nums[l:r + 1]
            if a[0] % 2 == 0 and all(v <= threshold for v in a) and all(a[i] % 2 != a[i + 1] % 2 for i in range(len(a) - 1)):
                best = max(best, r - l + 1)
    return best
check(longestAlternatingSubarray, longestAlternatingSubarray_b, lambda: [arr(ri(1, 10), 1, 8), ri(1, 8)])
P(2760, "longestAlternatingSubarray", [["nums", "number[]"], ["threshold", "number"]], "number",
"""Return the length of the longest subarray `nums[l..r]` such that `nums[l]` is even, every two neighbouring elements in it have different parity, and every element is at most `threshold`. Return 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 100, 1 ≤ threshold ≤ 100.""", longestAlternatingSubarray,
 [[[3, 2, 5, 4], 5], [[1, 2], 2], [[2, 3, 4, 5], 4], [[1, 3, 5], 10], [[2, 2, 2], 1]]
 + [[arr(ri(1, 40), 1, 10), ri(1, 10)] for _ in range(3)]
 + [[[ri(1, 49) * 2 + (i % 2) for i in range(4000)], 100], [arr(4000, 1, 100), 90]])

# ---------------- 2762 Continuous Subarrays ----------------
def continuousSubarrays(nums):
    mx, mn = deque(), deque(); l = 0; res = 0
    for r, v in enumerate(nums):
        while mx and nums[mx[-1]] <= v: mx.pop()
        mx.append(r)
        while mn and nums[mn[-1]] >= v: mn.pop()
        mn.append(r)
        while nums[mx[0]] - nums[mn[0]] > 2:
            l += 1
            if mx[0] < l: mx.popleft()
            if mn[0] < l: mn.popleft()
        res += r - l + 1
    return res
def continuousSubarrays_b(nums):
    n = len(nums)
    return sum(1 for i in range(n) for j in range(i, n) if max(nums[i:j + 1]) - min(nums[i:j + 1]) <= 2)
check(continuousSubarrays, continuousSubarrays_b, lambda: [arr(ri(1, 10), 1, 6)])
def walk(n):
    a = [ri(1, 10**9)]
    for _ in range(n - 1): a.append(min(10**9, max(1, a[-1] + ri(-2, 2))))
    return a
P(2762, "continuousSubarrays", [["nums", "number[]"]], "number",
"""A subarray is continuous if any two of its elements differ by at most 2 (that is, its maximum minus its minimum is at most 2). Return the number of continuous subarrays of `nums`.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁹.""", continuousSubarrays,
 [[[5, 4, 2, 4]], [[1, 2, 3]], [[1, 5, 9]], [[7]], [[3, 3, 3, 3]]]
 + [[arr(ri(1, 40), 1, 6)] for _ in range(4)] + [[walk(2000)], [arr(4000, 1, 4)]])

# ---------------- 2779 Maximum Beauty of an Array After Applying Operation ----------------
def maximumBeauty(nums, k):
    a = sorted(nums); l = 0; best = 0
    for r in range(len(a)):
        while a[r] - a[l] > 2 * k: l += 1
        best = max(best, r - l + 1)
    return best
def maximumBeauty_b(nums, k):
    return max(sum(1 for x in nums if abs(x - v) <= k) for v in range(min(nums) - k, max(nums) + k + 1))
check(maximumBeauty, maximumBeauty_b, lambda: [arr(ri(1, 10), 0, 20), ri(0, 5)])
P(2779, "maximumBeauty", [["nums", "number[]"], ["k", "number"]], "number",
"""For each index `i`, at most once, you may replace `nums[i]` with any integer in `[nums[i] - k, nums[i] + k]`. The beauty of the array is the length of its longest subsequence of equal elements. Return the largest beauty you can reach.

Constraints: 1 ≤ nums.length ≤ 2500, 0 ≤ nums[i], k ≤ 10⁵.""", maximumBeauty,
 [[[4, 6, 1, 2], 2], [[1, 1, 1, 1], 10], [[1, 10, 20], 0], [[0], 0], [[1, 4, 7, 10], 1]]
 + [[arr(ri(1, 40), 0, 50), ri(0, 10)] for _ in range(3)] + [[arr(2500, 0, 10**5), 3000], [arr(1500, 0, 10**5), 0]])

# ---------------- 2781 Length of the Longest Valid Substring ----------------
def longestValidSubstring(word, forbidden):
    fb = set(forbidden); n = len(word); r = n - 1; best = 0
    for l in range(n - 1, -1, -1):   # window [l, r]; shrink r when a forbidden word starts at l
        for e in range(l, min(l + 10, r + 1)):
            if word[l:e + 1] in fb: r = e - 1; break
        best = max(best, r - l + 1)
    return best
def longestValidSubstring_b(word, forbidden):
    n, best = len(word), 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = word[i:j]
            if not any(f in t for f in forbidden): best = max(best, j - i)
    return best
check(longestValidSubstring, longestValidSubstring_b, lambda: [word(ri(1, 10)), [word(ri(1, 3)) for _ in range(ri(1, 3))]])
P(2781, "longestValidSubstring", [["word", "string"], ["forbidden", "string[]"]], "number",
"""A string is valid if none of the strings in `forbidden` occurs in it as a substring. Return the length of the longest valid substring of `word` (possibly 0).

Constraints: 1 ≤ word.length ≤ 10⁴, 1 ≤ forbidden.length ≤ 1000, 1 ≤ forbidden[i].length ≤ 10, all strings consist of lowercase English letters.""", longestValidSubstring,
 [["cbaaaabc", ["aaa", "cb"]], ["leetcode", ["de", "le", "e"]], ["aaaa", ["a"]], ["xyz", ["q"]]]
 + [[word(ri(1, 40)), [word(ri(1, 3)) for _ in range(ri(1, 4))]] for _ in range(4)]
 + [[word(10**4, "ab"), [word(ri(5, 10), "ab") for _ in range(300)]], [word(10**4, "abc"), [word(ri(4, 10)) for _ in range(1000)]]])

# ---------------- 2799 Count Complete Subarrays in an Array ----------------
def countCompleteSubarrays(nums):
    d = len(set(nums)); cnt = Counter(); l = 0; res = 0
    for x in nums:
        cnt[x] += 1
        while len(cnt) == d:
            cnt[nums[l]] -= 1
            if cnt[nums[l]] == 0: del cnt[nums[l]]
            l += 1
        res += l
    return res
def countCompleteSubarrays_b(nums):
    d, n = len(set(nums)), len(nums)
    return sum(1 for i in range(n) for j in range(i, n) if len(set(nums[i:j + 1])) == d)
check(countCompleteSubarrays, countCompleteSubarrays_b, lambda: [arr(ri(1, 10), 1, 4)])
P(2799, "countCompleteSubarrays", [["nums", "number[]"]], "number",
"""A subarray is complete if it contains as many distinct values as the whole array does. Return the number of complete subarrays of `nums`.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 2000.""", countCompleteSubarrays,
 [[[1, 3, 1, 2, 2]], [[5, 5, 5, 5]], [[1, 2, 3]], [[9]]]
 + [[arr(ri(1, 40), 1, 5)] for _ in range(4)] + [[arr(5000, 1, 30)], [arr(5000, 1, 2000)]])

# ---------------- 2824 Count Pairs Whose Sum is Less than Target ----------------
def countPairs(nums, target):
    a = sorted(nums); i, j, c = 0, len(a) - 1, 0
    while i < j:
        if a[i] + a[j] < target: c += j - i; i += 1
        else: j -= 1
    return c
def countPairs_b(nums, target):
    return sum(1 for i, j in combinations(range(len(nums)), 2) if nums[i] + nums[j] < target)
check(countPairs, countPairs_b, lambda: [arr(ri(1, 10), -10, 10), ri(-15, 15)])
P(2824, "countPairs", [["nums", "number[]"], ["target", "number"]], "number",
"""Return the number of index pairs `(i, j)` with `0 ≤ i < j < nums.length` and `nums[i] + nums[j] < target`.

Constraints: 1 ≤ nums.length ≤ 2000, -50 ≤ nums[i], target ≤ 50.""", countPairs,
 [[[-1, 1, 2, 3, 1], 2], [[-6, 2, 5, -2, -7, -1, 3], -2], [[4], 10], [[0, 0, 0], 0]]
 + [[arr(ri(1, 40), -50, 50), ri(-50, 50)] for _ in range(4)] + [[arr(2000, -50, 50), 3], [arr(2000, -50, 50), 50]])

# ---------------- 2825 Make String a Subsequence Using Cyclic Increments ----------------
def canMakeSubsequence(str1, str2):
    j = 0
    for c in str1:
        if j < len(str2) and (c == str2[j] or chr((ord(c) - 97 + 1) % 26 + 97) == str2[j]): j += 1
    return j == len(str2)
def canMakeSubsequence_b(str1, str2):
    n = len(str1)
    for m in range(1 << n):
        t = "".join(chr((ord(c) - 97 + (m >> i & 1)) % 26 + 97) for i, c in enumerate(str1))
        it = iter(t)
        if all(c in it for c in str2): return True
    return False
check(canMakeSubsequence, canMakeSubsequence_b, lambda: [word(ri(1, 8), "abyz"), word(ri(1, 4), "abyz")], 300)
P(2825, "canMakeSubsequence", [["str1", "string"], ["str2", "string"]], "boolean",
"""You may perform the following at most once: choose any set of indices of `str1` and replace each chosen character by the next letter of the alphabet, cyclically (`'a'` → `'b'`, ..., `'z'` → `'a'`). Return whether `str2` can be made a subsequence of `str1` this way.

Constraints: 1 ≤ str1.length, str2.length ≤ 10⁴, both consist of lowercase English letters.""", canMakeSubsequence,
 [["abc", "ad"], ["zc", "ad"], ["ab", "d"], ["a", "a"], ["z", "a"], ["abc", "abcd"]]
 + [[word(ri(1, 30), "abyz"), word(ri(1, 8), "abyz")] for _ in range(3)]
 + [[word(10**4, AZ), word(400, AZ)], [word(10**4, "ab"), word(5000, "bc")]])

# ---------------- 2831 Find the Longest Equal Subarray ----------------
def longestEqualSubarray(nums, k):
    pos = defaultdict(list)
    for i, x in enumerate(nums): pos[x].append(i)
    best = 0
    for p in pos.values():
        l = 0
        for r in range(len(p)):
            while p[r] - p[l] - (r - l) > k: l += 1
            best = max(best, r - l + 1)
    return best
def longestEqualSubarray_b(nums, k):
    n, best = len(nums), 0
    for i in range(n):
        for j in range(i, n):
            c = Counter(nums[i:j + 1]); m = max(c.values())
            if (j - i + 1) - m <= k: best = max(best, m)
    return best
check(longestEqualSubarray, longestEqualSubarray_b, lambda: (lambda a: [a, ri(0, len(a))])(arr(ri(1, 10), 1, 3)))
P(2831, "longestEqualSubarray", [["nums", "number[]"], ["k", "number"]], "number",
"""An array is equal if all its elements are equal (the empty array counts as equal). You may delete at most `k` elements of `nums`. Return the length of the longest equal subarray you can obtain after the deletions.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ nums.length, 0 ≤ k ≤ nums.length.""", longestEqualSubarray,
 [[[1, 3, 2, 3, 1, 3], 3], [[1, 1, 2, 2, 1, 1], 2], [[4, 3, 2, 1], 0], [[1], 1]]
 + [(lambda a: [a, ri(0, len(a))])(arr(ri(1, 40), 1, 4)) for _ in range(4)]
 + [[arr(5000, 1, 20), 500], [arr(3000, 1, 3000), 3000]])

# ---------------- 2841 Maximum Sum of Almost Unique Subarray ----------------
def maxSum2841(nums, m, k):
    cnt = Counter(); s = 0; best = 0
    for i, x in enumerate(nums):
        cnt[x] += 1; s += x
        if i >= k:
            y = nums[i - k]; cnt[y] -= 1; s -= y
            if cnt[y] == 0: del cnt[y]
        if i >= k - 1 and len(cnt) >= m: best = max(best, s)
    return best
def maxSum2841_b(nums, m, k):
    return max([sum(nums[i:i + k]) for i in range(len(nums) - k + 1) if len(set(nums[i:i + k])) >= m] or [0])
def msCase(n, hi):
    k = ri(1, n); return [arr(n, 1, hi), ri(1, k), k]
check(maxSum2841, maxSum2841_b, lambda: msCase(ri(1, 10), 4))
P(2841, "maxSum", [["nums", "number[]"], ["m", "number"], ["k", "number"]], "number",
"""A subarray is almost unique if it contains at least `m` distinct values. Return the largest sum of an almost unique subarray of `nums` of length exactly `k`, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ m ≤ k ≤ nums.length, 1 ≤ nums[i] ≤ 10⁹.""", maxSum2841,
 [[[2, 6, 7, 3, 1, 7], 3, 4], [[5, 9, 9, 2, 4, 5, 4], 1, 3], [[1, 2, 1, 2, 1, 2, 1], 3, 3], [[8], 1, 1]]
 + [msCase(ri(1, 40), 6) for _ in range(4)] + [[arr(1500, 1, 10**9), 500, 600], [arr(4000, 1, 40), 30, 50]])

# ---------------- 2856 Minimum Array Length After Pair Removals ----------------
def minLengthAfterRemovals(nums):
    n = len(nums); m = max(Counter(nums).values())
    return 2 * m - n if 2 * m > n else n % 2
def minLengthAfterRemovals_b(nums):
    @lru_cache(None)
    def go(t):
        best = len(t)
        for i in range(len(t)):
            for j in range(i + 1, len(t)):
                if t[i] < t[j]: best = min(best, go(t[:i] + t[i + 1:j] + t[j + 1:]))
        return best
    return go(tuple(nums))
check(minLengthAfterRemovals, minLengthAfterRemovals_b, lambda: [srt(ri(1, 8), 4)], 150)
P(2856, "minLengthAfterRemovals", [["nums", "number[]"]], "number",
"""`nums` is sorted in non-decreasing order. Any number of times, you may pick two indices `i < j` with `nums[i] < nums[j]` and delete both elements (the rest keep their order and are re-indexed). Return the smallest possible length of `nums`.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁹, nums is sorted in non-decreasing order.""", minLengthAfterRemovals,
 [[[1, 2, 3, 4]], [[1, 1, 2, 2, 3, 3]], [[1000000000, 1000000000]], [[1, 1, 1, 2]], [[5]], [[1, 2, 2, 2, 3]]]
 + [[srt(ri(1, 40), 5)] for _ in range(3)] + [[srt(2000, 10**9)], [sorted([7] * 3000 + arr(2000, 1, 10))]])

# ---------------- 2868 The Wording Game ----------------
def canAliceWin(a, b):
    L = [a, b]; nxt = [[len(a)] * (len(a) + 1), [len(b)] * (len(b) + 1)]
    allw = sorted([(w, 0, i) for i, w in enumerate(a)] + [(w, 1, i) for i, w in enumerate(b)], reverse=True)
    win = {}
    for w, p, i in allw:
        q = 1 - p; ql = L[q]
        lo = bisect.bisect_right(ql, w)
        f = ord(w[0]) - 97
        hi = len(ql) if f + 2 >= 26 else bisect.bisect_left(ql, chr(97 + f + 2))
        can = nxt[q][lo] < hi if lo < hi else False   # opponent has a move into a position the opponent wins
        win[(p, i)] = not can
        nxt[p][i] = i if not can else nxt[p][i + 1]
    return win[(0, 0)]
def canAliceWin_b(a, b):
    L = [a, b]
    def closer(w, z): return w > z and ord(w[0]) - ord(z[0]) in (0, 1)
    def mover_wins(last, p):   # player p to move after `last` was played
        return any(not mover_wins(w, 1 - p) for w in L[p] if closer(w, last))
    return not mover_wins(a[0], 1)
def wgCase(na, nb, abc, ml):
    ws = set()
    while len(ws) < na + nb: ws.add(word(ri(1, ml), abc))
    ws = list(ws); R.shuffle(ws)
    return [sorted(ws[:na]), sorted(ws[na:])]
check(canAliceWin, canAliceWin_b, lambda: wgCase(ri(1, 5), ri(1, 5), "abc", 2), 300)
check(canAliceWin, canAliceWin_b, lambda: wgCase(ri(1, 6), ri(1, 6), "xyz", 3), 300)
P(2868, "canAliceWin", [["a", "string[]"], ["b", "string[]"]], "boolean",
"""Alice holds the words in `a` and Bob the words in `b`; both lists are sorted lexicographically and no word appears twice across both lists. A word `w` is *closely greater* than a word `z` if `w` is lexicographically greater than `z` and the first letter of `w` is either the first letter of `z` or the letter right after it in the alphabet (there is nothing after `'z'`).

Alice starts by playing `a[0]`. Then the players alternate, Bob first: on a turn the player must play one of their own words that is closely greater than the word played last. A player who cannot play loses. Return `true` if Alice wins when both play optimally.

Constraints: 1 ≤ a.length, b.length ≤ 1200, 1 ≤ word length ≤ 6, all words consist of lowercase English letters.""", canAliceWin,
 [[["avokado", "dabar"], ["brazil"]], [["ananas", "atlas", "banana"], ["albatros", "cikla", "nogomet"]], [["hrvatska", "zastava"], ["bijeli", "galeb"]],
  [["a"], ["b"]], [["z"], ["zz"]], [["b", "bb"], ["ba", "c"]]]
 + [wgCase(ri(1, 10), ri(1, 10), "abc", 3) for _ in range(3)] + [wgCase(ri(5, 30), ri(5, 30), "pqrs", 4) for _ in range(2)]
 + [wgCase(1200, 1200, "abcdefgh", 6), wgCase(800, 800, AZ, 5)])

# ---------------- 2903 Find Indices With Index and Value Difference I ----------------
def findIndices(nums, indexDifference, valueDifference):
    n = len(nums)
    for i in range(n):
        for j in range(n):
            if abs(i - j) >= indexDifference and abs(nums[i] - nums[j]) >= valueDifference: return [i, j]
    return [-1, -1]
def findIndices_b(nums, indexDifference, valueDifference):
    c = [[i, j] for i, j in product(range(len(nums)), repeat=2) if abs(i - j) >= indexDifference and abs(nums[i] - nums[j]) >= valueDifference]
    return min(c) if c else [-1, -1]
check(findIndices, findIndices_b, lambda: [arr(ri(1, 8), 0, 10), ri(0, 6), ri(0, 10)])
P(2903, "findIndices", [["nums", "number[]"], ["indexDifference", "number"], ["valueDifference", "number"]], "number[]",
"""Find indices `i` and `j` (they may be equal) with `|i - j| ≥ indexDifference` and `|nums[i] - nums[j]| ≥ valueDifference`. Several pairs may qualify: return the lexicographically smallest pair `[i, j]` (smallest `i`, then smallest `j`), or `[-1, -1]` if none exists.

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 50, 0 ≤ indexDifference ≤ 100, 0 ≤ valueDifference ≤ 50.""", findIndices,
 [[[5, 1, 4, 1], 2, 4], [[2, 1], 0, 0], [[1, 2, 3], 2, 4], [[7], 1, 0], [[3, 3, 3, 9], 1, 5]]
 + [[arr(ri(1, 100), 0, 50), ri(0, 100), ri(0, 50)] for _ in range(4)] + [[[25] * 100, 0, 1], [arr(100, 0, 50), 60, 45]])

# ---------------- 2904 Shortest and Lexicographically Smallest Beautiful String ----------------
def shortestBeautifulSubstring(s, k):
    ones = [i for i, c in enumerate(s) if c == "1"]
    if len(ones) < k: return ""
    best = None
    for i in range(len(ones) - k + 1):
        t = s[ones[i]:ones[i + k - 1] + 1]
        if best is None or (len(t), t) < (len(best), best): best = t
    return best
def shortestBeautifulSubstring_b(s, k):
    c = [s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1) if s[i:j].count("1") == k]
    return min(c, key=lambda t: (len(t), t)) if c else ""
check(shortestBeautifulSubstring, shortestBeautifulSubstring_b, lambda: [word(ri(1, 10), "01"), ri(1, 4)])
P(2904, "shortestBeautifulSubstring", [["s", "string"], ["k", "number"]], "string",
"""A substring of the binary string `s` is beautiful if it contains exactly `k` ones. Among the shortest beautiful substrings, return the lexicographically smallest one. Return an empty string if `s` has no beautiful substring.

Constraints: 1 ≤ s.length ≤ 2000, 1 ≤ k ≤ s.length.""", shortestBeautifulSubstring,
 [["100011001", 3], ["1011", 2], ["000", 1], ["1", 1], ["0101", 2]]
 + [[word(ri(1, 40), "01"), ri(1, 6)] for _ in range(4)] + [[word(2000, "0001"), 40], [word(2000, "01"), 300]])

dump(__file__)

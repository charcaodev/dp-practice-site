from pk import *

L26 = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 2262 Total Appeal ----------------
def appeal(s):
    last = {}; cur = tot = 0
    for i, ch in enumerate(s):
        cur += i - last.get(ch, -1); last[ch] = i; tot += cur
    return tot
def appeal_b(s):
    return sum(len(set(s[i:j])) for i in range(len(s)) for j in range(i + 1, len(s) + 1))
check(appeal, appeal_b, lambda: [word(ri(1, 10), "abcd")])
P(2262, "appealSum", [["s", "string"]], "number",
"""The appeal of a string is the number of different characters it contains. Return the sum of the appeals of all non-empty substrings of `s` (substrings at different positions count separately).

Constraints: 1 ≤ s.length ≤ 3·10⁴, `s` consists of lowercase English letters.""", appeal,
 [["abab"], ["z"], ["abc"], ["aaaa"], ["ab"]] + [[word(ri(1, 2000), L26[:ri(1, 26)])] for _ in range(5)] + [[word(30000, L26)]])

# ---------------- 2266 Count Number of Texts ----------------
def texts(p):
    n = len(p); dp = [0] * (n + 1); dp[0] = 1
    for i in range(1, n + 1):
        m = 4 if p[i - 1] in "79" else 3
        v = 0
        for l in range(1, m + 1):
            if i - l < 0 or p[i - l] != p[i - 1]: break
            v += dp[i - l]
        dp[i] = v % MOD
    return dp[n]
def texts_b(p):
    @lru_cache(None)
    def go(i):
        if i == len(p): return 1
        m = 4 if p[i] in "79" else 3; t = 0
        for l in range(1, m + 1):
            if i + l <= len(p) and p[i:i + l] == p[i] * l: t += go(i + l)
        return t
    return go(0) % MOD
check(texts, texts_b, lambda: ["".join(R.choice("2779") for _ in range(ri(1, 12)))])
P(2266, "countTexts", [["pressedKeys", "string"]], "number",
"""On an old phone keypad, digits `2`–`9` each carry letters: `7` and `9` carry four letters, every other digit carries three. To type the j-th letter on a key you press that key j times in a row. Someone typed a message (letters only, no spaces) and you only see the sequence of key presses `pressedKeys`. Return how many different messages could have produced it, modulo 10⁹ + 7.

Constraints: 1 ≤ pressedKeys.length ≤ 10⁴, `pressedKeys` consists of digits `2`–`9`.""", texts,
 [["22233"], ["7777"], ["2"], ["222222222222222222222222222222222222"], ["99999999"], ["23456789"]]
 + [["".join(R.choice("2379") for _ in range(ri(1, 3000)))] for _ in range(4)]
 + [["".join(R.choice("27") for _ in range(10000))], ["9" * 10000]])

# ---------------- 2311 Longest Binary Subsequence <= K ----------------
def lbs(s, k):
    n = len(s); cnt = s.count("0"); val = 0; p = 1
    for i in range(n - 1, -1, -1):
        if s[i] == "1":
            if p <= k and val + p <= k: val += p; cnt += 1
        if p <= k: p *= 2
        else: p = k + 1
    return cnt
def lbs_b(s, k):
    n = len(s); best = 0
    for m in range(1 << n):
        t = "".join(s[i] for i in range(n) if m >> i & 1)
        if (int(t, 2) if t else 0) <= k: best = max(best, len(t))
    return best
check(lbs, lbs_b, lambda: [word(ri(1, 11), "01"), ri(1, 300)])
P(2311, "longestSubsequence", [["s", "string"], ["k", "number"]], "number",
"""Given a binary string `s` and a positive integer `k`, return the length of the longest subsequence of `s` whose value, read as a binary number, is at most `k`. Leading zeros are allowed, and the empty subsequence has value 0.

Constraints: 1 ≤ s.length ≤ 1000, `s` consists of `0` and `1`, 1 ≤ k ≤ 10⁹.""", lbs,
 [["1001010", 5], ["00101001", 1], ["1", 1], ["1111", 1], ["0000", 7], ["111111111111111111111111111111111111", 10**9]]
 + [[word(ri(1, 1000), "01"), ri(1, 10**9)] for _ in range(5)] + [[word(1000, "01"), ri(1, 1000)]])

# ---------------- 2380 Rearrange Binary String ----------------
def rearr(s):
    z = t = 0
    for ch in s:
        if ch == "0": z += 1
        elif z: t = max(t + 1, z)
    return t
def rearr_b(s):
    t = 0
    while "01" in s: s = s.replace("01", "10"); t += 1
    return t
check(rearr, rearr_b, lambda: [word(ri(1, 14), "01")])
P(2380, "secondsToRemoveOccurrences", [["s", "string"]], "number",
"""You are given a binary string `s`. Every second, every occurrence of the pair `01` is replaced by `10`, all at the same time. This repeats until no `01` remains. Return the number of seconds this takes.

Constraints: 1 ≤ s.length ≤ 1000, `s` consists of `0` and `1`.""", rearr,
 [["0110101"], ["11100"], ["0"], ["01"], ["0001111"], ["0101010101"]]
 + [[word(ri(1, 1000), "01")] for _ in range(5)] + [["0" * 500 + "1" * 500]])

# ---------------- 2430 Maximum Deletions on a String ----------------
def deletes(s):
    n = len(s); dp = [1] * (n + 1); nxt = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        cur = [0] * (n + 1); ci = s[i]
        for j in range(i + 1, n):
            if s[j] == ci: cur[j] = nxt[j + 1] + 1
        best = 1
        for l in range(1, (n - i) // 2 + 1):
            if cur[i + l] >= l and dp[i + l] + 1 > best: best = dp[i + l] + 1
        dp[i] = best; nxt = cur
    return dp[0]
def deletes_b(s):
    @lru_cache(None)
    def go(t):
        b = 1
        for l in range(1, len(t) // 2 + 1):
            if t[:l] == t[l:2 * l]: b = max(b, 1 + go(t[l:]))
        return b
    return go(s)
check(deletes, deletes_b, lambda: [word(ri(1, 12), "ab")])
P(2430, "deleteString", [["s", "string"]], "number",
"""You may perform two kinds of operations on a string `s`: delete all of `s`, or delete its first `i` letters, allowed only when those first `i` letters are identical to the next `i` letters (1 ≤ i ≤ s.length / 2). Return the largest number of operations you can use to delete the whole string.

Constraints: 1 ≤ s.length ≤ 800, `s` consists of lowercase English letters.""", deletes,
 [["abcabcdabc"], ["aaabaab"], ["aaaaa"], ["z"], ["ab"], ["abababab"]]
 + [[word(ri(1, 300), "ab")] for _ in range(3)] + [[word(800, "ab")], ["a" * 800]])

# ---------------- 2573 Find the String with LCP ----------------
def lcp_of(w):
    n = len(w); m = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if w[i] == w[j]: m[i][j] = m[i + 1][j + 1] + 1
    return [r[:n] for r in m[:n]]
def findstr(lcp):
    n = len(lcp); w = [None] * n; nx = 0
    for i in range(n):
        if w[i] is not None: continue
        if nx == 26: return ""
        w[i] = L26[nx]
        for j in range(i + 1, n):
            if lcp[i][j] > 0 and w[j] is None: w[j] = L26[nx]
        nx += 1
    w = "".join(w)
    return w if lcp_of(w) == lcp else ""
def findstr_b(lcp):
    n = len(lcp)
    for t in product(L26[:n], repeat=n):
        if lcp_of("".join(t)) == lcp: return "".join(t)
    return ""
def lcpgen(n, abc, bad):
    m = lcp_of(word(n, abc))
    if bad:
        i, j = ri(0, n - 1), ri(0, n - 1); m[i][j] = ri(0, n)
    return m
check(findstr, findstr_b, lambda: [lcpgen(ri(1, 5), "abc", R.random() < .5)], 300)
P(2573, "findTheString", [["lcp", "number[][]"]], "string",
"""For a string `w` of length `n`, its LCP matrix is the `n × n` matrix where entry `[i][j]` is the length of the longest common prefix of the suffixes `w[i..]` and `w[j..]`. Given a matrix `lcp`, return the lexicographically smallest string of lowercase English letters whose LCP matrix equals `lcp`, or an empty string if no such string exists.

Constraints: 1 ≤ n ≤ 40, 0 ≤ lcp[i][j] ≤ n.""", findstr,
 [[lcp_of("abab")], [lcp_of("aaaa")], [[[4, 3, 2, 1], [3, 3, 2, 1], [2, 2, 2, 1], [1, 1, 1, 3]]], [[[0]]], [[[1]]],
  [lcp_of(L26 + "a")]]
 + [[lcpgen(ri(2, 40), L26[:ri(1, 4)], False)] for _ in range(5)] + [[lcpgen(ri(2, 40), "ab", True)] for _ in range(4)])

# ---------------- 2645 Minimum Additions ----------------
def addmin(w):
    k = 1
    for a, b in zip(w, w[1:]):
        if b <= a: k += 1
    return 3 * k - len(w)
def addmin_b(w):
    # dp over position in w and position in pattern
    @lru_cache(None)
    def go(i, p):
        if i == len(w): return (3 - p) % 3
        if w[i] == "abc"[p]: return go(i + 1, (p + 1) % 3)
        return 1 + go(i, (p + 1) % 3)
    return go(0, 0)
check(addmin, addmin_b, lambda: [word(ri(1, 12), "abc")])
P(2645, "addMinimum", [["word", "string"]], "number",
"""You are given a string `word` made of the letters `a`, `b` and `c`. You may insert any of these letters anywhere, any number of times. Return the minimum number of insertions needed so that the result is `abc` repeated one or more times.

Constraints: 1 ≤ word.length ≤ 2·10⁴, `word` consists of `a`, `b`, `c`.""", addmin,
 [["b"], ["aaa"], ["abc"], ["cba"], ["acbacb"], ["abcabcabc"]]
 + [[word(ri(1, 2000), "abc")] for _ in range(4)] + [[word(20000, "abc")]])

# ---------------- 2851 String Transformation ----------------
def strtrans(s, t, k):
    n = len(s)
    pat = t; txt = s + s[:-1]
    f = [0] * n; j = 0
    for i in range(1, n):
        while j and pat[i] != pat[j]: j = f[j - 1]
        if pat[i] == pat[j]: j += 1
        f[i] = j
    occ = []; j = 0
    for i, ch in enumerate(txt):
        while j and ch != pat[j]: j = f[j - 1]
        if ch == pat[j]: j += 1
        if j == n: occ.append(i - n + 1); j = f[j - 1]
    if not occ: return 0
    inv = pow(n, MOD - 2, MOD); a = pow(n - 1, k, MOD); sg = 1 if k % 2 == 0 else MOD - 1
    same = (a + (n - 1) * sg) * inv % MOD
    diff = (a - sg) * inv % MOD
    return sum(same if p == 0 else diff for p in occ) % MOD
def strtrans_b(s, t, k):
    n = len(s); cur = {s: 1}
    for _ in range(k):
        nx = defaultdict(int)
        for w, c in cur.items():
            for l in range(1, n): nx[w[n - l:] + w[:n - l]] += c
        cur = nx
    return cur.get(t, 0) % MOD
def stgen():
    n = ri(2, 6); s = word(n, R.choice(["a", "ab", "abc"]))
    r = ri(0, n - 1); t = s[r:] + s[:r] if R.random() < .8 else word(n, "ab")
    return [s, t, ri(1, 5)]
check(strtrans, strtrans_b, stgen)
def stbig(n, abc, k):
    s = word(n, abc); r = ri(0, n - 1); return [s, s[r:] + s[:r], k]
P(2851, "numberOfWays", [["s", "string"], ["t", "string"], ["k", "number"]], "number",
"""You are given two strings `s` and `t` of the same length `n`. In one operation you remove a suffix of `s` of length `l` (0 < l < n) and put it at the front of `s`. Return the number of ways to turn `s` into `t` using exactly `k` operations, modulo 10⁹ + 7. Two ways differ if at some step they choose a different `l`.

Constraints: 2 ≤ n ≤ 8000, `s` and `t` consist of lowercase English letters, 1 ≤ k ≤ 10¹⁵.""", strtrans,
 [["abcd", "cdab", 2], ["ababab", "ababab", 1], ["ab", "ba", 1], ["ab", "ab", 1], ["abc", "acb", 3], ["aaaa", "aaaa", 10**15]]
 + [stbig(ri(2, 1000), "ab", ri(1, 10**15)) for _ in range(4)]
 + [stbig(3000, "a", ri(1, 10**15)), [("ab" * 4000), ("ba" * 4000), 999999999999999]])

# ---------------- 2957 Remove Adjacent Almost-Equal ----------------
def almost(w):
    i = 1; c = 0
    while i < len(w):
        if abs(ord(w[i]) - ord(w[i - 1])) <= 1: c += 1; i += 2
        else: i += 1
    return c
def almost_b(w):
    n = len(w); INF = 10**9
    dp = {ch: (0 if ch == w[0] else 1) for ch in L26}
    for i in range(1, n):
        dp = {ch: min(v for p, v in dp.items() if abs(ord(p) - ord(ch)) > 1) + (ch != w[i]) for ch in L26}
    return min(dp.values())
check(almost, almost_b, lambda: [word(ri(1, 10), "abcdz")])
P(2957, "removeAlmostEqualCharacters", [["word", "string"]], "number",
"""Two letters are almost-equal if they are the same letter or neighbours in the alphabet (like `c` and `d`). In one operation you may change any character of `word` to any lowercase letter. Return the minimum number of operations so that no two adjacent characters are almost-equal.

Constraints: 1 ≤ word.length ≤ 10⁴, `word` consists of lowercase English letters.""", almost,
 [["aaaaa"], ["abddez"], ["zyxyxyz"], ["a"], ["az"], ["acegi"]]
 + [[word(ri(1, 3000), L26[:ri(2, 26)])] for _ in range(4)] + [[word(10000, "abc")]])

# ---------------- 3003 Maximize Partitions ----------------
def parts(s, k):
    n = len(s); b = [1 << (ord(c) - 97) for c in s]
    memo = {}
    def go(i, mask, can):
        if i == n: return 0
        key = (i, mask, can)
        if key in memo: return memo[key]
        nm = mask | b[i]
        r = 1 + go(i + 1, b[i], can) if bin(nm).count("1") > k else go(i + 1, nm, can)
        if can:
            for j in range(26):
                nm = mask | (1 << j)
                v = 1 + go(i + 1, 1 << j, False) if bin(nm).count("1") > k else go(i + 1, nm, False)
                if v > r: r = v
        memo[key] = r
        return r
    return go(0, 0, True) + 1
def simp(s, k):
    c = 1; seen = set()
    for ch in s:
        seen.add(ch)
        if len(seen) > k: c += 1; seen = {ch}
    return c
def parts_b(s, k):
    best = simp(s, k)
    for i in range(len(s)):
        for ch in L26: best = max(best, simp(s[:i] + ch + s[i + 1:], k))
    return best
check(parts, parts_b, lambda: [word(ri(1, 9), "abc"), ri(1, 4)])
P(3003, "maxPartitionsAfterOperations", [["s", "string"], ["k", "number"]], "number",
"""Starting from a string `s`, repeat until `s` is empty: remove the longest prefix of `s` that contains at most `k` different letters, and count one partition. Before you start, you may change at most one character of `s` to any other lowercase letter. Return the largest number of partitions you can get.

Constraints: 1 ≤ s.length ≤ 600, `s` consists of lowercase English letters, 1 ≤ k ≤ 26.""", parts,
 [["accca", 2], ["aabaab", 3], ["xxyz", 1], ["a", 1], ["abcdef", 26], ["aaaaaaa", 1]]
 + [[word(ri(1, 200), L26[:ri(1, 6)]), ri(1, 5)] for _ in range(4)] + [[word(600, "abcd"), 2], [word(600, L26), 5]])

# ---------------- 3335 Transformations I ----------------
def trans1(s, t):
    g = [1] * (t + 26)
    for m in range(26, t + 26): g[m] = (g[m - 26] + g[m - 25]) % MOD
    return sum(g[t + ord(c) - 97] for c in s) % MOD
def trans1_b(s, t):
    for _ in range(t): s = "".join("ab" if c == "z" else chr(ord(c) + 1) for c in s)
    return len(s) % MOD
check(trans1, trans1_b, lambda: [word(ri(1, 4), "axyz"), ri(1, 60)], 100)
P(3335, "lengthAfterTransformations", [["s", "string"], ["t", "number"]], "number",
"""In one transformation every character of `s` is replaced at once: `z` becomes the two letters `ab`, and every other letter becomes the next letter of the alphabet. Return the length of the string after exactly `t` transformations, modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of lowercase English letters, 1 ≤ t ≤ 10⁵.""", trans1,
 [["abcyy", 2], ["azbk", 1], ["z", 1], ["a", 25], ["a", 26], ["zzzz", 27]]
 + [[word(ri(1, 2000), L26), ri(1, 2000)] for _ in range(3)] + [[word(10000, L26), 10**5], [word(10000, "z"), 99999]])

# ---------------- 3337 Transformations II ----------------
def mmul(A, B):
    BT = list(zip(*B))
    return [[sum(a * b for a, b in zip(row, col)) % MOD for col in BT] for row in A]
def trans2(s, t, nums):
    M = [[0] * 26 for _ in range(26)]
    for c in range(26):
        for d in range(1, nums[c] + 1): M[c][(c + d) % 26] += 1
    v = [0] * 26
    for ch in s: v[ord(ch) - 97] += 1
    vec = [v]
    while t:
        if t & 1: vec = mmul(vec, M)
        t >>= 1
        if t: M = mmul(M, M)
    return sum(vec[0]) % MOD
def trans2_b(s, t, nums):
    for _ in range(t): s = "".join("".join(chr(97 + (ord(c) - 97 + d) % 26) for d in range(1, nums[ord(c) - 97] + 1)) for c in s)
    return len(s) % MOD
check(trans2, trans2_b, lambda: [word(ri(1, 3), "abyz"), ri(1, 4), arr(26, 1, 3)], 60)
P(3337, "lengthAfterTransformations", [["s", "string"], ["t", "number"], ["nums", "number[]"]], "number",
"""You are given a string `s`, an integer `t` and an array `nums` of 26 integers. In one transformation every character `c` of `s` is replaced at once by the next `nums[c − 'a']` letters of the alphabet after `c`, wrapping from `z` back to `a` (for example, if `nums` for `y` is 3, then `y` becomes `zab`). Return the length of the string after exactly `t` transformations, modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of lowercase English letters, 1 ≤ t ≤ 10⁹, `nums.length` = 26, 1 ≤ nums[i] ≤ 25.""", trans2,
 [["abcyy", 2, [1] * 25 + [2]], ["azbk", 1, [2] * 26], ["y", 1, [1] * 24 + [3, 1]], ["a", 10**9, [1] * 26], ["z", 5, [25] * 26]]
 + [[word(ri(1, 50), L26), ri(1, 20), arr(26, 1, 25)] for _ in range(2)]
 + [[word(10000, L26), ri(10**8, 10**9), arr(26, 1, 25)], [word(3000, "abc"), 10**9, arr(26, 1, 3)]])

# ---------------- 3388 Beautiful Splits ----------------
def bsplit(nums):
    n = len(nums); lc = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        row, nrow, x = lc[i], lc[i + 1], nums[i]
        for j in range(n - 1, i - 1, -1):
            if nums[j] == x: row[j] = nrow[j + 1] + 1
    c = 0
    for i in range(1, n - 1):          # nums2 starts at i
        for j in range(i + 1, n):      # nums3 starts at j
            if (j - i >= i and lc[0][i] >= i) or (n - j >= j - i and lc[i][j] >= j - i): c += 1
    return c
def bsplit_b(nums):
    n = len(nums); c = 0
    for i in range(1, n - 1):
        for j in range(i + 1, n):
            a, b, d = nums[:i], nums[i:j], nums[j:]
            if b[:len(a)] == a or d[:len(b)] == b: c += 1
    return c
check(bsplit, bsplit_b, lambda: [arr(ri(1, 10), 0, 2)])
P(3388, "beautifulSplits", [["nums", "number[]"]], "number",
"""Split the array `nums` into three non-empty consecutive parts `nums1`, `nums2`, `nums3` (in that order). The split is beautiful if `nums1` is a prefix of `nums2`, or `nums2` is a prefix of `nums3` (or both). Return the number of beautiful splits.

Constraints: 1 ≤ nums.length ≤ 400, 0 ≤ nums[i] ≤ 50.""", bsplit,
 [[[1, 1, 2, 1]], [[1, 2, 3, 4]], [[0, 0, 0]], [[5]], [[1, 2]], [[0] * 20]]
 + [[arr(ri(1, 400), 0, R.choice([1, 2, 50]))] for _ in range(4)] + [[arr(400, 0, 1)], [[7] * 400]])

# ---------------- 3389 Character Frequencies Equal ----------------
def freq(s):
    c = [0] * 26
    for ch in s: c[ord(ch) - 97] += 1
    best = len(s)
    for f in range(1, max(c) + 1):
        # state: target of previous letter (0 or f) -> (cost, excess passed on)
        prev = {0: (0, 0)}
        for i in range(26):
            cur = {}
            for tgt in (0, f):
                exc = c[i] if tgt == 0 else max(0, c[i] - f)
                dfc = 0 if tgt == 0 else max(0, f - c[i])
                b = min(cost + exc + max(0, dfc - e) for cost, e in prev.values())
                cur[tgt] = (b, exc)
            # keep only minima per state; prev passes excess
            prev = cur
        best = min(best, min(v[0] for v in prev.values()))
    return best
def freq_b(s):
    abc = 4
    start = tuple(s.count(ch) for ch in L26[:abc])
    def good(v): return len({x for x in v if x}) <= 1
    seen = {start}; q = deque([(start, 0)])
    while q:
        v, d = q.popleft()
        if good(v): return d
        for i in range(abc):
            for nv in ([v[:i] + (v[i] - 1,) + v[i + 1:]] if v[i] else []) + [v[:i] + (v[i] + 1,) + v[i + 1:]] + \
                      ([v[:i] + (v[i] - 1, v[i + 1] + 1) + v[i + 2:]] if v[i] and i + 1 < abc else []):
                if nv not in seen and sum(nv) <= 12: seen.add(nv); q.append((nv, d + 1))
check(freq, freq_b, lambda: [word(ri(1, 8), "abc")], 300)
P(3389, "makeStringGood", [["s", "string"]], "number",
"""A string is good if every letter that occurs in it occurs the same number of times. On a string `s` you may: delete a character, insert a character, or change a character to the next letter of the alphabet (`z` cannot be changed). Each operation costs 1. Return the minimum number of operations that make `s` good.

Constraints: 3 ≤ s.length ≤ 2000, `s` consists of lowercase English letters.""", freq,
 [["acab"], ["wddw"], ["aaabc"], ["abc"], ["aaabbbccc"], ["aaaaaaaaab"], ["abbccccd"]]
 + [[word(ri(3, 500), L26[:ri(1, 26)])] for _ in range(3)] + [[word(2000, L26)], [word(2000, "ab")]])

# ---------------- 3441 Minimum Cost Good Caption ----------------
def caption(cap):
    n = len(cap)
    if n < 3: return ""
    x = [ord(ch) - 97 for ch in cap]
    INF = float("inf")
    # f[i][c][k]: min cost for positions i..n-1, previous char c with run length k (k=3 means >=3)
    f = [[[INF] * 4 for _ in range(26)] for _ in range(n + 1)]
    for c in range(26): f[n][c][3] = 0
    for i in range(n - 1, -1, -1):
        xi = x[i]; nf = f[i + 1]
        g = min(abs(xi - d) + nf[d][1] for d in range(26))
        fi = f[i]
        for c in range(26):
            stay = abs(xi - c)
            nc = nf[c]
            fi[c][1] = stay + nc[2]
            fi[c][2] = stay + nc[3]
            fi[c][3] = min(stay + nc[3], g)
    out = []; best = min(abs(x[0] - d) + f[1][d][1] for d in range(26))
    c = min(d for d in range(26) if abs(x[0] - d) + f[1][d][1] == best); k = 1; out.append(c)
    for i in range(1, n):
        opts = []
        for d in range(26):
            if d == c: nk = min(k + 1, 3)
            elif k == 3: nk = 1
            else: continue
            opts.append((abs(x[i] - d) + f[i + 1][d][nk], d, nk))
        m = min(o[0] for o in opts)
        _, c, k = min(o for o in opts if o[0] == m)
        out.append(c)
    return "".join(chr(97 + c) for c in out)
def caption_b(cap):
    n = len(cap)
    best = None
    for t in product("abcd", repeat=n):
        t = "".join(t)
        if any(len(m.group()) < 3 for m in re.finditer(r"(.)\1*", t)): continue
        cost = sum(abs(ord(a) - ord(b)) for a, b in zip(t, cap))
        if best is None or (cost, t) < best: best = (cost, t)
    return best[1] if best else ""
check(caption, caption_b, lambda: [word(ri(1, 7), "abcd")], 150)
P(3441, "minCostGoodCaption", [["caption", "string"]], "string",
"""A string is good if every character belongs to a run of at least 3 equal consecutive characters (for example `aaabbbb` is good, `aabbb` is not). In one operation you may change one character of `caption` to the letter just before or just after it in the alphabet (`a` has no letter before it, `z` none after). Turn `caption` into a good string using the minimum number of operations; if several good strings need that minimum, return the lexicographically smallest one. Return an empty string if no good string can be reached.

Constraints: 1 ≤ caption.length ≤ 1500, `caption` consists of lowercase English letters.""", caption,
 [["cdcd"], ["aca"], ["bc"], ["aaa"], ["abcdefghi"], ["zzzzzza"]]
 + [[word(ri(1, 300), L26[:ri(2, 26)])] for _ in range(3)] + [[word(1500, L26)], [word(1500, "mn")]])

# ---------------- 3448 Divisible By Last Digit ----------------
def lastdig(s):
    cnt = [None] + [[0] * d for d in range(1, 10)]; tot = 0
    for ch in s:
        x = ord(ch) - 48
        for d in range(1, 10):
            old = cnt[d]; new = [0] * d
            for r in range(d):
                if old[r]: new[(r * 10 + x) % d] += old[r]
            new[x % d] += 1
            cnt[d] = new
        if x: tot += cnt[x][0]
    return tot
def lastdig_b(s):
    n = len(s)
    return sum(1 for i in range(n) for j in range(i + 1, n + 1) if s[j - 1] != "0" and int(s[i:j]) % int(s[j - 1]) == 0)
check(lastdig, lastdig_b, lambda: [word(ri(1, 12), "0123456789")])
P(3448, "countSubstrings", [["s", "string"]], "number",
"""Given a string of digits `s`, count the substrings whose value (as a decimal number, leading zeros allowed) is divisible by the substring's last digit. Substrings ending in `0` never count. Substrings at different positions count separately.

Constraints: 1 ≤ s.length ≤ 2000, `s` consists of digits.""", lastdig,
 [["12936"], ["5701283"], ["0"], ["1"], ["0000"], ["999999"]]
 + [[word(ri(1, 500), "0123456789")] for _ in range(4)] + [[word(2000, "0123456789")]])

# ---------------- 3458 K Disjoint Special Substrings ----------------
def special(s, k):
    n = len(s); first = {}; last = {}
    for i, ch in enumerate(s):
        first.setdefault(ch, i); last[ch] = i
    iv = []
    for ch, st in first.items():
        e = last[ch]; j = st; ok = True
        while j <= e:
            if first[s[j]] < st: ok = False; break
            e = max(e, last[s[j]]); j += 1
        if ok and not (st == 0 and e == n - 1): iv.append((e, st))
    iv.sort(); cnt = 0; end = -1
    for e, st in iv:
        if st > end: cnt += 1; end = e
    return cnt >= k
def special_b(s, k):
    n = len(s); iv = []
    for i in range(n):
        for j in range(i + 1, n + 1):
            if (i, j) != (0, n) and not (set(s[i:j]) & set(s[:i] + s[j:])): iv.append((i, j))
    best = [0] * (n + 1)
    for p in range(1, n + 1):
        best[p] = best[p - 1]
        for i, j in iv:
            if j == p: best[p] = max(best[p], best[i] + 1)
    return best[n] >= k
check(special, special_b, lambda: [word(ri(2, 10), "abcd"), ri(0, 3)], 300)
P(3458, "maxSubstringLength", [["s", "string"], ["k", "number"]], "boolean",
"""A substring of `s` is special if it is not the whole of `s` and none of its characters appears anywhere in `s` outside it. Return whether you can choose `k` special substrings of `s` that do not overlap.

Constraints: 2 ≤ s.length ≤ 2.5·10⁴, `s` consists of lowercase English letters, 0 ≤ k ≤ 26.""", special,
 [["abcdbaefab", 2], ["cdefdc", 3], ["abeabe", 0], ["aa", 1], ["ab", 2], ["abcabc", 1]]
 + [[word(ri(2, 40), L26[:ri(3, 10)]), ri(0, 4)] for _ in range(5)]
 + [["".join(ch * ri(1, 3) for ch in L26) * 1, 26], [word(25000, L26[:8]) + "xyz", 2]])

# ---------------- 3557 Non-Intersecting Substrings ----------------
def nonint(w):
    n = len(w); dp = [0] * (n + 1); pos = defaultdict(list)
    for i, ch in enumerate(w):
        dp[i + 1] = dp[i]
        pos[ch].append(i)
        # latest j with w[j]==ch and i-j+1>=4: dp nondecreasing, so latest is best
        p = pos[ch]; lo = bisect.bisect_right(p, i - 3) - 1
        if lo >= 0: dp[i + 1] = max(dp[i + 1], dp[p[lo]] + 1)
    return dp[n]
def nonint_b(w):
    n = len(w); dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        for j in range(i - 4 + 1):
            if w[j] == w[i - 1]: dp[i] = max(dp[i], dp[j] + 1)
    return dp[n]
check(nonint, nonint_b, lambda: [word(ri(1, 14), "abc")])
P(3557, "maxSubstrings", [["word", "string"]], "number",
"""Return the largest number of non-overlapping substrings of `word` you can choose such that each has length at least 4 and starts and ends with the same letter.

Constraints: 1 ≤ word.length ≤ 2.5·10⁴, `word` consists of lowercase English letters.""", nonint,
 [["abcdeafdef"], ["bcdaaaab"], ["aaa"], ["aaaa"], ["abcd"], ["aaaaaaaaaaaa"]]
 + [[word(ri(1, 2000), L26[:ri(1, 26)])] for _ in range(4)] + [[word(25000, "abcdef")]])

# ---------------- 3628 Subsequences After One Insert ----------------
def lctcount(s):
    l = c = lc = lct = 0
    for ch in s:
        if ch == "L": l += 1
        elif ch == "C": c += 1; lc += l
        elif ch == "T": lct += lc
    return lct
def lct(s):
    base = lctcount(s); n = len(s)
    totT = s.count("T"); nC = s.count("C")
    # insert L at front: + number of CT subsequences
    ct = 0; cc = 0
    for ch in s:
        if ch == "C": cc += 1
        elif ch == "T": ct += cc
    lcs = 0; ll = 0
    for ch in s:
        if ch == "L": ll += 1
        elif ch == "C": lcs += ll
    bestC = 0; ll = 0; tr = totT
    for i in range(n + 1):
        bestC = max(bestC, ll * tr)
        if i < n:
            if s[i] == "L": ll += 1
            elif s[i] == "T": tr -= 1
    return base + max(ct, lcs, bestC)
def lct_b(s):
    best = lctcount(s)
    for i in range(len(s) + 1):
        for ch in "LCT": best = max(best, lctcount(s[:i] + ch + s[i:]))
    return best
check(lct, lct_b, lambda: [word(ri(1, 12), "LCTA")])
P(3628, "numOfSubsequences", [["s", "string"]], "number",
"""You are given a string `s` of uppercase English letters. You may insert at most one uppercase letter anywhere in `s` (including the ends). Return the largest possible number of subsequences equal to `LCT` in the resulting string.

Constraints: 1 ≤ s.length ≤ 2.5·10⁴, `s` consists of uppercase English letters.""", lct,
 [["LMCT"], ["LCCT"], ["L"], ["LCT"], ["TCL"], ["CCCC"]]
 + [[word(ri(1, 2000), R.choice(["LCT", "LCTX", "LCTABCD"]))] for _ in range(4)] + [[word(25000, "LCT")]])

# ---------------- 838 Push Dominoes ----------------
def dominoes(d):
    n = len(d); force = [0] * n; f = 0
    for i, ch in enumerate(d):
        f = n if ch == "R" else 0 if ch == "L" else max(f - 1, 0)
        force[i] += f
    f = 0
    for i in range(n - 1, -1, -1):
        ch = d[i]
        f = n if ch == "L" else 0 if ch == "R" else max(f - 1, 0)
        force[i] -= f
    return "".join("R" if x > 0 else "L" if x < 0 else "." for x in force)
def dominoes_b(d):
    while True:
        s = list(d)
        for i in range(len(d)):
            if d[i] == ".":
                l = i > 0 and d[i - 1] == "R"; r = i + 1 < len(d) and d[i + 1] == "L"
                if l and not r: s[i] = "R"
                elif r and not l: s[i] = "L"
        s = "".join(s)
        if s == d: return d
        d = s
check(dominoes, dominoes_b, lambda: [word(ri(1, 14), "LR....")])
P(838, "pushDominoes", [["dominoes", "string"]], "string",
"""A row of dominoes stands upright. At time 0 some are pushed: `dominoes[i]` is `L` (pushed left), `R` (pushed right) or `.` (not pushed). Each second, a falling domino pushes its upright neighbour in the direction it falls. An upright domino pushed from both sides in the same second stays upright, and a fallen domino exerts no further force on dominoes already falling. Return the final state as a string in the same format.

Constraints: 1 ≤ dominoes.length ≤ 1.2·10⁴, `dominoes[i]` is `L`, `R` or `.`.""", dominoes,
 [["RR.L"], [".L.R...LR..L.."], ["."], ["R.L"], ["R..L"], ["L....R"]]
 + [[word(ri(1, 1000), R.choice(["LR..", "LR........", "L.R"]))] for _ in range(4)] + [[word(12000, "LR" + "." * 20)]])

# ---------------- 845 Longest Mountain ----------------
def mountain(a):
    n = len(a); up = [0] * n; dn = [0] * n
    for i in range(1, n):
        if a[i] > a[i - 1]: up[i] = up[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if a[i] > a[i + 1]: dn[i] = dn[i + 1] + 1
    return max([up[i] + dn[i] + 1 for i in range(n) if up[i] and dn[i]] or [0])
def mountain_b(a):
    n = len(a); best = 0
    for i in range(n):
        for j in range(i + 2, n):
            b = a[i:j + 1]
            for p in range(1, len(b) - 1):
                if all(b[q] < b[q + 1] for q in range(p)) and all(b[q] > b[q + 1] for q in range(p, len(b) - 1)):
                    best = max(best, len(b)); break
    return best
check(mountain, mountain_b, lambda: [arr(ri(1, 10), 0, 4)])
P(845, "longestMountain", [["arr", "number[]"]], "number",
"""A mountain is a run of consecutive elements of length at least 3 that strictly increases up to some peak and then strictly decreases, with at least one element on each side of the peak. Return the length of the longest mountain in `arr`, or 0 if there is none.

Constraints: 1 ≤ arr.length ≤ 4000, 0 ≤ arr[i] ≤ 10⁴.""", mountain,
 [[[2, 1, 4, 7, 3, 2, 5]], [[2, 2, 2]], [[1, 3, 2]], [[1]], [[1, 2, 3, 4]], [[0, 1, 0, 1, 0]]]
 + [[arr(ri(1, 500), 0, R.choice([3, 10000]))] for _ in range(4)] + [[list(range(2000)) + list(range(2000, 0, -1))]])

# ---------------- 907 Sum of Subarray Minimums ----------------
def summin(a):
    n = len(a); left = [0] * n; right = [0] * n; st = []
    for i in range(n):
        while st and a[st[-1]] > a[i]: st.pop()
        left[i] = i - (st[-1] if st else -1); st.append(i)
    st = []
    for i in range(n - 1, -1, -1):
        while st and a[st[-1]] >= a[i]: st.pop()
        right[i] = (st[-1] if st else n) - i; st.append(i)
    return sum(a[i] * left[i] * right[i] for i in range(n)) % MOD
def summin_b(a):
    return sum(min(a[i:j]) for i in range(len(a)) for j in range(i + 1, len(a) + 1)) % MOD
check(summin, summin_b, lambda: [arr(ri(1, 10), 1, 4)])
P(907, "sumSubarrayMins", [["arr", "number[]"]], "number",
"""Return the sum of the minimum element over every non-empty contiguous subarray of `arr`, modulo 10⁹ + 7.

Constraints: 1 ≤ arr.length ≤ 3000, 1 ≤ arr[i] ≤ 3·10⁴.""", summin,
 [[[3, 1, 2, 4]], [[11, 81, 94, 43, 3]], [[7]], [[2, 2, 2]], [[1, 2, 3, 4, 5]]]
 + [[arr(ri(1, 300), 1, R.choice([5, 30000]))] for _ in range(4)] + [[arr(3000, 1, 30000)], [list(range(30000, 28000, -1))]])

# ---------------- 926 Flip to Monotone ----------------
def flipmono(s):
    ones = flips = 0
    for ch in s:
        if ch == "1": ones += 1
        else: flips = min(flips + 1, ones)
    return flips
def flipmono_b(s):
    return min(s[:i].count("1") + s[i:].count("0") for i in range(len(s) + 1))
check(flipmono, flipmono_b, lambda: [word(ri(1, 14), "01")])
P(926, "minFlipsMonoIncr", [["s", "string"]], "number",
"""A binary string is monotone increasing if it is some `0`s followed by some `1`s (either part may be empty). You may flip any character of `s` from `0` to `1` or back. Return the minimum number of flips that make `s` monotone increasing.

Constraints: 1 ≤ s.length ≤ 2.5·10⁴, `s` consists of `0` and `1`.""", flipmono,
 [["00110"], ["010110"], ["00011000"], ["1"], ["10"], ["0000"]]
 + [[word(ri(1, 2000), "01")] for _ in range(4)] + [[word(25000, "01")]])

# ---------------- 1014 Best Sightseeing Pair ----------------
def sight(v):
    best = 0; bi = v[0]
    for j in range(1, len(v)):
        best = max(best, bi + v[j] - j); bi = max(bi, v[j] + j)
    return best
def sight_b(v):
    return max(v[i] + v[j] + i - j for i in range(len(v)) for j in range(i + 1, len(v)))
check(sight, sight_b, lambda: [arr(ri(2, 10), 1, 10)])
P(1014, "maxScoreSightseeingPair", [["values", "number[]"]], "number",
"""Spot `i` has value `values[i]`. The score of a pair of spots `i < j` is `values[i] + values[j] + i − j`: the two values minus the distance between them. Return the best score over all pairs.

Constraints: 2 ≤ values.length ≤ 6000, 1 ≤ values[i] ≤ 1000.""", sight,
 [[[8, 1, 5, 2, 6]], [[1, 2]], [[1, 1]], [[1000, 1, 1, 1000]], [[1, 3, 5, 7, 9]]]
 + [[arr(ri(2, 600), 1, 1000)] for _ in range(4)] + [[arr(6000, 1, 1000)]])

dump(__file__)

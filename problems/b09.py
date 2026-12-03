from pk import *

def is_sub(p, s):
    it = iter(s)
    return all(c in it for c in p)

def subseqs(s):
    n = len(s)
    for m in range(1, 1 << n):
        yield m, "".join(s[i] for i in range(n) if m >> i & 1)

def lps(s):
    n = len(s)
    if n == 0: return 0
    d = [0] * n
    for i in range(n - 1, -1, -1):
        prev = 0; d[i] = 1
        for j in range(i + 1, n):
            t = d[j]
            d[j] = prev + 2 if s[i] == s[j] else max(d[j], d[j - 1])
            prev = t
    return d[n - 1]

def lcs(a, b):
    d = [0] * (len(b) + 1)
    for x in a:
        prev = 0
        for j, y in enumerate(b):
            t = d[j + 1]
            d[j + 1] = prev + 1 if x == y else max(d[j + 1], d[j])
            prev = t
    return d[-1]

# ---------------- Two sequences ----------------
def findlen(a, b):
    best = 0; d = [0] * (len(b) + 1)
    for x in a:
        nd = [0] * (len(b) + 1)
        for j, y in enumerate(b):
            if x == y:
                v = d[j] + 1; nd[j + 1] = v
                if v > best: best = v
        d = nd
    return best
def findlen_b(a, b):
    best = 0
    for i in range(len(a)):
        for j in range(len(b)):
            k = 0
            while i + k < len(a) and j + k < len(b) and a[i + k] == b[j + k]: k += 1
            best = max(best, k)
    return best
check(findlen, findlen_b, lambda: [arr(ri(1, 8), 0, 3), arr(ri(1, 8), 0, 3)])
def _rep():
    base = arr(ri(20, 120), 0, 2); a = arr(ri(0, 150), 0, 2) + base + arr(ri(0, 150), 0, 2)
    b = arr(ri(0, 150), 0, 2) + base + arr(ri(0, 150), 0, 2); return [a, b]
P(718, "findLength", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Return the length of the longest run of consecutive elements that appears, in the same order, in both `nums1` and `nums2`. Return 0 if the arrays share no value.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 400, 0 ≤ nums1[i], nums2[i] ≤ 100.""", findlen,
 [[[4, 1, 2, 3, 7], [9, 1, 2, 3, 4]], [[5, 5, 5], [5, 5]], [[1, 2], [3, 4]], [[7], [7]], [[1, 2, 1, 2, 1], [2, 1, 2, 1, 2]]]
 + [[arr(ri(1, 60), 0, 3), arr(ri(1, 60), 0, 3)] for _ in range(4)] + [_rep() for _ in range(2)] + [[arr(400, 0, 100), arr(400, 0, 100)]])

def minwin(s1, s2):
    m = len(s2); last = [-1] * m; best = None
    for i, c in enumerate(s1):
        for j in range(m - 1, 0, -1):
            if c == s2[j] and last[j - 1] >= 0: last[j] = last[j - 1]
        if c == s2[0]: last[0] = i
        if last[m - 1] >= 0 and (best is None or i - last[m - 1] + 1 < best[1] - best[0]):
            best = (last[m - 1], i + 1)
    return "" if best is None else s1[best[0]:best[1]]
def minwin_b(s1, s2):
    n = len(s1)
    for L in range(1, n + 1):
        for i in range(n - L + 1):
            if is_sub(s2, s1[i:i + L]): return s1[i:i + L]
    return ""
check(minwin, minwin_b, lambda: [word(ri(1, 10)), word(ri(1, 4))], 400)
P(727, "minWindow", [["s1", "string"], ["s2", "string"]], "string",
"""Find the shortest contiguous substring `w` of `s1` such that `s2` is a subsequence of `w` (its characters appear in `w` in order, not necessarily next to each other). If several substrings have that shortest length, return the one that starts furthest left. If there is none, return the empty string.

Constraints: 1 ≤ s1.length ≤ 2000, 1 ≤ s2.length ≤ 100, both contain only lowercase English letters.""", minwin,
 [["abcdebdde", "bde"], ["xyz", "a"], ["cabbac", "ab"], ["a", "a"], ["aaa", "aaaa"], ["ba", "ab"]]
 + [[word(ri(1, 30)), word(ri(1, 4))] for _ in range(4)] + [[word(2000, "abcde"), word(6, "abcde")], [word(2000, "ab"), word(60, "ab")], [word(1500, "abcdefghij"), word(100, "abcdefghij")]])

def nms(s, words):
    pos = defaultdict(list)
    for i, c in enumerate(s): pos[c].append(i)
    cnt = 0
    for w in words:
        k = -1; ok = True
        for c in w:
            p = pos.get(c)
            if not p: ok = False; break
            t = bisect.bisect_right(p, k)
            if t == len(p): ok = False; break
            k = p[t]
        cnt += ok
    return cnt
check(nms, lambda s, ws: sum(is_sub(w, s) for w in ws), lambda: [word(ri(1, 10)), [word(ri(1, 5), "abcd") for _ in range(ri(1, 6))]])
P(792, "numMatchingSubseq", [["s", "string"], ["words", "string[]"]], "number",
"""Return how many strings in `words` are subsequences of `s`, that is, can be obtained from `s` by deleting some characters (possibly none) without changing the order of the rest. Repeated words are counted each time they appear.

Constraints: 1 ≤ s.length ≤ 5000, 1 ≤ words.length ≤ 500, 1 ≤ words[i].length ≤ 50, all strings contain only lowercase English letters.""", nms,
 [["abcde", ["a", "bb", "acd", "ace"]], ["dsahjpjauf", ["ahjpjau", "ja", "ahbwzgqnuk", "tnmlanowax"]], ["a", ["a", "a", "b"]], ["xyz", ["xyzz"]]]
 + [[word(ri(1, 20)), [word(ri(1, 5)) for _ in range(ri(1, 10))]] for _ in range(4)]
 + [[word(5000, "abcdefgh"), [word(ri(1, 50), "abcdefgh") for _ in range(400)]], [word(4000), [word(ri(1, 50), "abcd") for _ in range(400)]]])

def uncross_b(a, b):
    best = 0
    for m, s in subseqs([chr(65 + x) for x in a]):
        if is_sub(s, "".join(chr(65 + x) for x in b)): best = max(best, len(s))
    return best
check(lcs, uncross_b, lambda: [arr(ri(1, 7), 0, 3), arr(ri(1, 7), 0, 3)])
P(1035, "maxUncrossedLines", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Write `nums1` on one horizontal line and `nums2` on a second line below it. You may draw a straight segment from `nums1[i]` to `nums2[j]` when the two values are equal. Segments may not cross each other or share an endpoint. Return the largest number of segments you can draw.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 400, 1 ≤ nums1[i], nums2[j] ≤ 2000.""", lcs,
 [[[1, 4, 2], [1, 2, 4]], [[2, 5, 1, 2, 5], [10, 5, 2, 1, 5, 2]], [[1, 3, 7, 1, 7, 5], [1, 9, 2, 5, 1]], [[3], [4]], [[6, 6, 6], [6, 6]]]
 + [[arr(ri(1, 50), 1, 5), arr(ri(1, 50), 1, 5)] for _ in range(4)] + [[arr(400, 1, 10), arr(400, 1, 10)], [arr(400, 1, 2000), arr(400, 1, 2000)]])

def scs(a, b): return len(a) + len(b) - lcs(a, b)
def scs_b(a, b):
    for L in range(max(len(a), len(b)), len(a) + len(b) + 1):
        for t in product("ab", repeat=L):
            if is_sub(a, t) and is_sub(b, t): return L
check(scs, scs_b, lambda: [word(ri(1, 4), "ab"), word(ri(1, 4), "ab")])
P(1092, "shortestCommonSupersequence", [["str1", "string"], ["str2", "string"]], "number",
"""A string `t` is a common supersequence of `str1` and `str2` if both can be obtained from `t` by deleting some of its characters. Return the length of the shortest common supersequence.

(Many different shortest strings may exist, so only the length is asked for.)

Constraints: 1 ≤ str1.length, str2.length ≤ 500, both contain only lowercase English letters.""", scs,
 [["abac", "cab"], ["aaaa", "aaaa"], ["abc", "xyz"], ["a", "ab"]]
 + [[word(ri(1, 12)), word(ri(1, 12))] for _ in range(4)] + [[word(500, "abcd"), word(500, "abcd")], [word(500, "abcdefghijklmnopqrstuvwxyz"), word(300, "abcdefghijklmnopqrstuvwxyz")]])

def mdot(a, b):
    NEG = -10**18; m = len(b); d = [NEG] * (m + 1)
    for x in a:
        prev = NEG; nd = [NEG] * (m + 1)
        for j, y in enumerate(b):
            p = x * y
            nd[j + 1] = max(p, p + max(d[j], 0) if d[j] > NEG else p, d[j + 1], nd[j])
        d = nd
    return d[m]
def mdot_b(a, b):
    best = None
    for k in range(1, min(len(a), len(b)) + 1):
        for I in combinations(range(len(a)), k):
            for J in combinations(range(len(b)), k):
                v = sum(a[i] * b[j] for i, j in zip(I, J)); best = v if best is None else max(best, v)
    return best
check(mdot, mdot_b, lambda: [arr(ri(1, 5), -5, 5), arr(ri(1, 5), -5, 5)], 300)
P(1458, "maxDotProduct", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Choose a non-empty subsequence of `nums1` and a non-empty subsequence of `nums2` of the same length `k`. Their dot product is the sum of the products of the elements in matching positions. Return the largest dot product you can get.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 400, −1000 ≤ nums1[i], nums2[i] ≤ 1000.""", mdot,
 [[[2, 1, -2, 5], [3, 0, -6]], [[3, -2], [2, -6, 7]], [[-1, -1], [1, 1]], [[-5], [-4]], [[0], [-3, 2]]]
 + [[arr(ri(1, 30), -10, 10), arr(ri(1, 30), -10, 10)] for _ in range(4)] + [[arr(400, -1000, 1000), arr(400, -1000, 1000)], [arr(300, 1, 1000), arr(300, -1000, -1)]])

def cdiff(s, t):
    n, m = len(s), len(t); tot = 0
    for d in range(-(m - 1), n):
        i, j = max(d, 0), max(-d, 0)
        a = b = 0  # a: run length of matches ending here; b: count of starts with exactly one mismatch
        while i < n and j < m:
            if s[i] == t[j]: a += 1
            else: b = a + 1; a = 0
            tot += b; i += 1; j += 1
    return tot
def cdiff_b(s, t):
    c = 0
    for L in range(1, min(len(s), len(t)) + 1):
        for i in range(len(s) - L + 1):
            for j in range(len(t) - L + 1):
                c += sum(x != y for x, y in zip(s[i:i + L], t[j:j + L])) == 1
    return c
check(cdiff, cdiff_b, lambda: [word(ri(1, 8)), word(ri(1, 8))], 300)
P(1638, "countSubstrings", [["s", "string"], ["t", "string"]], "number",
"""Count the pairs (a non-empty substring of `s`, a substring of `t` of the same length) that differ in exactly one position. Substrings are identified by their positions, so equal text at different positions counts separately.

Constraints: 1 ≤ s.length, t.length ≤ 300, both contain only lowercase English letters.""", cdiff,
 [["aba", "baba"], ["ab", "bb"], ["a", "a"], ["abe", "bbc"], ["aaaa", "aaab"]]
 + [[word(ri(1, 30)), word(ri(1, 30))] for _ in range(4)] + [[word(300, "ab"), word(300, "ab")], [word(300), word(250)]])

def nways(words, target):
    L = len(words[0]); cnt = [Counter(w[k] for w in words) for k in range(L)]
    m = len(target); d = [1] + [0] * m
    for k in range(L):
        c = cnt[k]
        for i in range(min(m, k + 1), 0, -1):
            f = c.get(target[i - 1])
            if f: d[i] = (d[i] + d[i - 1] * f) % MOD
    return d[m]
def nways_b(words, target):
    L = len(words[0])
    def f(i, k):
        if i == len(target): return 1
        return sum(f(i + 1, kk + 1) for kk in range(k, L) for w in words if w[kk] == target[i])
    return f(0, 0) % MOD
def _nw():
    L = ri(1, 5); return [[word(L, "ab") for _ in range(ri(1, 3))], word(ri(1, L + 1), "ab")]
check(nways, nways_b, _nw, 300)
def _nwbig(cnt, L, m, abc):
    return [[word(L, abc) for _ in range(cnt)], word(m, abc)]
P(1639, "numWays", [["words", "string[]"], ["target", "string"]], "number",
"""All strings in `words` have the same length. Build `target` one character at a time, from left to right. To place `target[i]` you pick some word `words[j]` and some position `k` with `words[j][k] == target[i]`. After that, position `k` and every position before it become unusable in every word, so the next character must come from a position greater than `k`.

Return the number of different ways to build `target`, modulo 10⁹ + 7. Two ways differ if at some step they pick a different word or a different position.

Constraints: 1 ≤ words.length ≤ 40, 1 ≤ words[i].length ≤ 300, 1 ≤ target.length ≤ 150, all letters are lowercase English.""", nways,
 [[["acca", "bbbb", "caca"], "aba"], [["abba", "baab"], "bab"], [["abc"], "abcd"], [["a"], "a"], [["aaa", "aaa"], "aa"]]
 + [_nw() for _ in range(3)] + [_nwbig(40, 300, 150, "ab"), _nwbig(30, 300, 100, "abc"), _nwbig(20, 200, 150, "abcdefghijklmnopqrstuvwxyz")])

def flipops(s1, s2, x):
    p = [i for i in range(len(s1)) if s1[i] != s2[i]]
    if len(p) % 2: return -1
    # costs doubled: a single endpoint of a "pay x" pair costs x (half of 2x)
    a, b = 0, 0  # d[i-2], d[i-1]
    for i in range(len(p)):
        c = b + x
        if i: c = min(c, a + 2 * (p[i] - p[i - 1]))
        a, b = b, c
    return b // 2
def flipops_b(s1, s2, x):
    n = len(s1); st = sum(1 << i for i in range(n) if s1[i] != s2[i])
    dist = {st: 0}; pq = [(0, st)]
    while pq:
        d, u = heapq.heappop(pq)
        if u == 0: return d
        if d > dist[u]: continue
        for i in range(n):
            for j in range(i + 1, n):
                c = 1 if j == i + 1 else x
                if j == i + 1: c = min(1, x)
                v = u ^ (1 << i) ^ (1 << j)
                if d + c < dist.get(v, 10**9): dist[v] = d + c; heapq.heappush(pq, (d + c, v))
    return -1
check(flipops, flipops_b, lambda: [word(n := ri(1, 7), "01"), word(n, "01"), ri(1, 6)], 300)
P(2896, "minOperations", [["s1", "string"], ["s2", "string"], ["x", "number"]], "number",
"""`s1` and `s2` are binary strings of the same length `n`, and `x` is a positive integer. You may apply these operations to `s1` any number of times:

- pick any two indices `i` and `j` and flip both `s1[i]` and `s1[j]` (0 becomes 1 and 1 becomes 0), at a cost of `x`;
- pick an index `i < n − 1` and flip both `s1[i]` and `s1[i + 1]`, at a cost of 1.

Return the minimum total cost to make `s1` equal to `s2`, or −1 if it cannot be done.

Constraints: 1 ≤ n ≤ 500, 1 ≤ x ≤ 500, `s1` and `s2` consist of 0 and 1 only.""", flipops,
 [["1100011000", "0101001010", 2], ["10110", "00011", 4], ["0", "1", 3], ["0110", "0110", 5], ["1001", "0000", 1], ["10001", "00000", 2]]
 + [[word(n := ri(1, 40), "01"), word(n, "01"), ri(1, 20)] for _ in range(4)]
 + [[word(500, "01"), word(500, "01"), ri(1, 500)] for _ in range(2)] + [["1" * 500, "0" * 500, 500]])

def eqends(a, b): return len(a) + len(b) - 2 * findlen(list(a), list(b))
def eqends_b(a, b):
    lim = len(a) + len(b); dist = {a: 0}; q = deque([a])
    while q:
        u = q.popleft()
        if u == b: return dist[u]
        nx = [u[1:], u[:-1]] if u else []
        if len(u) < lim: nx += [c + u for c in "ab"] + [u + c for c in "ab"]
        for v in nx:
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
check(eqends, eqends_b, lambda: [word(ri(1, 4), "ab"), word(ri(1, 4), "ab")], 150)
P(3135, "minOperations", [["initial", "string"], ["target", "string"]], "number",
"""In one operation you may add one character to, or remove one character from, either the beginning or the end of `initial`. Return the minimum number of operations needed to turn `initial` into `target`.

Constraints: 1 ≤ initial.length, target.length ≤ 400, both contain only lowercase English letters.""", eqends,
 [["abcde", "cdef"], ["axxy", "yabx"], ["xyz", "xyz"], ["a", "b"], ["aaaa", "aa"]]
 + [[word(ri(1, 30)), word(ri(1, 30))] for _ in range(4)] + [[word(400, "ab"), word(400, "ab")], [word(400, "abcdefghij"), word(350, "abcdefghij")]])

def validseq(w1, w2):
    n, m = len(w1), len(w2); suf = [m] * (n + 1); j = m
    for i in range(n - 1, -1, -1):
        if j > 0 and w1[i] == w2[j - 1]: j -= 1
        suf[i] = j
    res = []; j = 0; used = False
    for i in range(n):
        if j == m: break
        if w1[i] == w2[j]: res.append(i); j += 1
        elif not used and suf[i + 1] <= j + 1: res.append(i); j += 1; used = True
    return res if j == m else []
def validseq_b(w1, w2):
    for I in combinations(range(len(w1)), len(w2)):
        if sum(w1[i] != c for i, c in zip(I, w2)) <= 1: return list(I)
    return []
check(validseq, validseq_b, lambda: [word(n := ri(2, 9)), word(ri(1, n - 1))], 500)
def _vs(n, m, abc):
    w1 = word(n, abc); I = sorted(R.sample(range(n), m)); w2 = list(w1[i] for i in I)
    k = ri(0, m - 1); w2[k] = R.choice(abc); return [w1, "".join(w2)]
P(3302, "validSequence", [["word1", "string"], ["word2", "string"]], "number[]",
"""Two strings are almost equal if they have the same length and you can make them equal by changing at most one character of one of them.

Find a strictly increasing list of indices `seq` into `word1` with `seq.length == word2.length` such that the string `word1[seq[0]] + word1[seq[1]] + ...` is almost equal to `word2`. Among all such lists return the lexicographically smallest one (compare the indices one by one). If no list works, return an empty array.

Constraints: 1 ≤ word2.length < word1.length ≤ 3000, both contain only lowercase English letters.""", validseq,
 [["vbcca", "abc"], ["bacdc", "abc"], ["aaaaaa", "aaabc"], ["abc", "ab"], ["ab", "c"], ["xyz", "zy"]]
 + [[word(n := ri(2, 20)), word(ri(1, n - 1))] for _ in range(4)]
 + [_vs(3000, 1500, "abc"), _vs(3000, 200, "abcdefghijklmnopqrstuvwxyz"), [word(3000, "ab"), word(2000, "ab")]])

def maxrem(source, pattern, targetIndices):
    T = set(targetIndices); m = len(pattern); INF = 10**9; d = [0] + [INF] * m
    for i, c in enumerate(source):
        w = 1 if i in T else 0
        for j in range(m - 1, -1, -1):
            if pattern[j] == c and d[j] + w < d[j + 1]: d[j + 1] = d[j] + w
    return len(targetIndices) - d[m]
def maxrem_b(source, pattern, targetIndices):
    best = 0
    for k in range(len(targetIndices) + 1):
        for S in combinations(targetIndices, k):
            S = set(S)
            if is_sub(pattern, [c for i, c in enumerate(source) if i not in S]): best = max(best, k)
    return best
def _mr(n, m, t, abc="ab"):
    s = word(n, abc); p = "".join(s[i] for i in sorted(R.sample(range(n), m)))
    return [s, p, sorted(R.sample(range(n), t))]
check(maxrem, maxrem_b, lambda: _mr(n := ri(1, 8), ri(1, n), ri(1, n)), 300)
P(3316, "maxRemovals", [["source", "string"], ["pattern", "string"], ["targetIndices", "number[]"]], "number",
"""`pattern` is a subsequence of `source`. `targetIndices` is a sorted list of distinct indices into `source`. You may delete characters of `source`, but only at indices listed in `targetIndices` (deleting does not shift the other indices' identities). Return the largest number of deletions you can make while `pattern` remains a subsequence of what is left.

Constraints: 1 ≤ source.length ≤ 1000, 1 ≤ pattern.length ≤ source.length, 1 ≤ targetIndices.length ≤ source.length, targetIndices is sorted ascending with distinct values in [0, source.length − 1], letters are lowercase English.""", maxrem,
 [["abbaa", "aba", [0, 1, 2]], ["bcda", "d", [0, 3]], ["dda", "dda", [0, 1, 2]], ["yeyeykyded", "yeyyd", [0, 2, 3, 4]], ["a", "a", [0]]]
 + [_mr(n := ri(1, 30), ri(1, n), ri(1, n)) for _ in range(4)] + [_mr(1000, 600, 500), _mr(800, 500, 400, "abc"), _mr(1000, 150, 700, "abcdefghijklmnopqrstuvwxyz")])

# ---------------- Palindromes ----------------
def ppart(s):
    n = len(s); out = []
    def go(i, cur):
        if i == n: out.append(cur[:]); return
        for j in range(i + 1, n + 1):
            t = s[i:j]
            if t == t[::-1]: cur.append(t); go(j, cur); cur.pop()
    go(0, []); return sorted(out)
def ppart_b(s):
    n = len(s); out = []
    for m in range(1 << (n - 1)):
        parts, st = [], 0
        for i in range(1, n):
            if m >> (i - 1) & 1: parts.append(s[st:i]); st = i
        parts.append(s[st:])
        if all(p == p[::-1] for p in parts): out.append(parts)
    return sorted(out)
check(ppart, ppart_b, lambda: [word(ri(1, 8), "ab")])
P(131, "partition", [["s", "string"]], "string[][]",
"""Cut `s` into pieces so that every piece is a palindrome (reads the same forwards and backwards). Return every possible way to do this; each way is the list of pieces in order. The ways may be returned in any order.

Constraints: 1 ≤ s.length ≤ 10, `s` contains only lowercase English letters.""", ppart,
 [["aab"], ["z"], ["abba"], ["abc"], ["aaaaaaaa"], ["racecarxx"]] + [[word(ri(1, 10), "ab")] for _ in range(4)] + [[word(10, "abc")]], cmp="sorted")

def cpal(s):
    n = len(s); abc = sorted(set(s))
    nxt = [[n] * len(abc) for _ in range(n + 1)]; prv = [[-1] * len(abc) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        nxt[i] = nxt[i + 1][:]; nxt[i][abc.index(s[i])] = i
    for i in range(n):
        prv[i + 1] = prv[i][:]; prv[i + 1][abc.index(s[i])] = i
    F = [[0] * (n + 1) for _ in range(n + 1)]  # F[i][j]: s[i:j]
    for L in range(1, n + 1):
        for i in range(n - L + 1):
            j = i + L; tot = 0; ni = nxt[i]; pj = prv[j]
            for c in range(len(abc)):
                l, r = ni[c], pj[c]
                if l < j:
                    tot += 1 if l == r else 2 + F[l + 1][r]
            F[i][j] = tot % MOD
    return F[0][n]
def cpal_b(s):
    return len({t for _, t in subseqs(s) if t == t[::-1]}) % MOD
check(cpal, cpal_b, lambda: [word(ri(1, 11), "abcd")])
P(730, "countPalindromicSubsequences", [["s", "string"]], "number",
"""Return the number of different non-empty palindromic subsequences of `s`, modulo 10⁹ + 7. A subsequence is formed by deleting zero or more characters without reordering the rest; two subsequences count once if they are the same string.

Constraints: 1 ≤ s.length ≤ 300, `s` contains only the letters `a`, `b`, `c` and `d`.""", cpal,
 [["bccb"], ["abcd"], ["aaaa"], ["a"], ["abba"], ["dcbaabcd"]] + [[word(ri(1, 30), "abcd")] for _ in range(4)] + [[word(300, "abcd")], [word(300, "ab")]])

def chunk(t):
    n = len(t); i, j = 0, n; k = 0
    while i < j:
        for L in range(1, (j - i) // 2 + 1):
            if t[i:i + L] == t[j - L:j]: k += 2; i += L; j -= L; break
        else: return k + 1
    return k
def chunk_b(t):
    @lru_cache(None)
    def f(s):
        best = 1
        for L in range(1, len(s) // 2 + 1):
            if s[:L] == s[-L:]: best = max(best, 2 + (f(s[L:-L]) if len(s) > 2 * L else 0))
        return best
    return f(t)
check(chunk, chunk_b, lambda: [word(ri(1, 12), "ab")], 400)
def _ch(k, abc):
    parts = [word(ri(1, 4), abc) for _ in range(k)]; mid = word(ri(0, 5), abc)
    return ["".join(parts) + mid + "".join(reversed(parts))]
P(1147, "longestDecomposition", [["text", "string"]], "number",
"""Split `text` into non-empty pieces `p1, p2, ..., pk` (in order, covering all of it) so that `p1 == pk`, `p2 == p(k−1)`, and so on: the i-th piece from the left equals the i-th piece from the right. Return the largest possible `k`.

Constraints: 1 ≤ text.length ≤ 1000, `text` contains only lowercase English letters.""", chunk,
 [["ghiabcdefhelloadamhelloabcdefghi"], ["merchant"], ["antaprezatepzapreanta"], ["a"], ["aaa"], ["abab"]]
 + [[word(ri(1, 20), "ab")] for _ in range(3)] + [_ch(150, "ab"), _ch(200, "abc"), [word(1000, "abcdefghij")]])

def kpal(s, k): return len(s) - lps(s) <= k
def kpal_b(s, k):
    n = len(s)
    for m in range(1 << n):
        if bin(m).count("1") <= k:
            t = "".join(s[i] for i in range(n) if not m >> i & 1)
            if t == t[::-1]: return True
    return False
check(kpal, kpal_b, lambda: [word(n := ri(1, 9)), ri(1, n)], 300)
P(1216, "isValidPalindrome", [["s", "string"], ["k", "number"]], "boolean",
"""Return whether you can make `s` a palindrome by deleting at most `k` of its characters.

Constraints: 1 ≤ s.length ≤ 500, 1 ≤ k ≤ s.length, `s` contains only lowercase English letters.""", kpal,
 [["abcdeca", 2], ["abbababa", 1], ["abc", 1], ["a", 1], ["ab", 1], ["abcd", 2]]
 + [[word(n := ri(1, 30)), ri(1, n)] for _ in range(4)] + [[(w := word(250, "abc")) + w[::-1][:240] + "xyzwvxyzwv", 10], [(w := word(250, "abc")) + w[::-1][:240] + "xyzwvxyzwv", 9], [word(500, "ab"), 150]])

def ppart3(s, k):
    n = len(s)
    c = [[0] * n for _ in range(n)]
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1; c[i][j] = (c[i + 1][j - 1] if L > 2 else 0) + (s[i] != s[j])
    INF = 10**9; d = [0] + [INF] * n
    for p in range(1, k + 1):
        nd = [INF] * (n + 1)
        for j in range(p, n + 1):
            nd[j] = min(d[i] + c[i][j - 1] for i in range(p - 1, j))
        d = nd
    return d[n]
def ppart3_b(s, k):
    n = len(s); best = 10**9
    for cuts in combinations(range(1, n), k - 1):
        b = (0,) + cuts + (n,)
        best = min(best, sum(sum(s[b[t] + q] != s[b[t + 1] - 1 - q] for q in range((b[t + 1] - b[t]) // 2)) for t in range(k)))
    return best
check(ppart3, ppart3_b, lambda: [word(n := ri(1, 9)), ri(1, n)], 300)
P(1278, "palindromePartition", [["s", "string"], ["k", "number"]], "number",
"""You may first change any characters of `s` to other lowercase letters, then you must split `s` into exactly `k` non-empty consecutive pieces that are all palindromes. Return the minimum number of characters you need to change.

Constraints: 1 ≤ k ≤ s.length ≤ 100, `s` contains only lowercase English letters.""", ppart3,
 [["abc", 2], ["aabbc", 3], ["leetcode", 8], ["a", 1], ["abcdef", 1], ["abab", 2]]
 + [[word(n := ri(1, 20)), ri(1, n)] for _ in range(4)] + [[word(100), 10], [word(100, "ab"), 30], [word(100), 1]])

def minins(s): return len(s) - lps(s)
def minins_b(s):
    n = len(s)
    for L in range(n, 2 * n + 1):
        h = (L + 1) // 2
        for half in product("ab", repeat=h):
            p = "".join(half) + "".join(half[:L // 2][::-1])
            if is_sub(s, p): return L - n
check(minins, minins_b, lambda: [word(ri(1, 6), "ab")])
P(1312, "minInsertions", [["s", "string"]], "number",
"""In one step you may insert any character at any position of `s`. Return the fewest steps needed to make `s` a palindrome.

Constraints: 1 ≤ s.length ≤ 500, `s` contains only lowercase English letters.""", minins,
 [["zzazz"], ["mbadm"], ["leetcode"], ["g"], ["ab"], ["abcba"]] + [[word(ri(1, 30))] for _ in range(4)] + [[word(500)], [word(500, "ab")]])

def goodpal(s):
    n = len(s); abc = sorted(set(s)); K = len(abc); id_ = [abc.index(ch) for ch in s]
    # f[i][j]: list over chars c of longest good palindromic subsequence of s[i..j] with outer char c
    f = [[None] * n for _ in range(n)]
    Z = [0] * K
    for i in range(n): f[i][i] = Z
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1; a, b = f[i + 1][j], f[i][j - 1]
            cur = [x if x > y else y for x, y in zip(a, b)]
            if s[i] == s[j]:
                c = id_[i]; inner = f[i + 1][j - 1] if L > 2 else Z
                v = 2 + max([inner[d] for d in range(K) if d != c] + [0])
                if v > cur[c]: cur[c] = v
            f[i][j] = cur
    return max(f[0][n - 1])
def goodpal_b(s):
    best = 0
    for _, t in subseqs(s):
        h = len(t) // 2
        if len(t) % 2 == 0 and t == t[::-1] and all(t[i] != t[i + 1] for i in range(len(t) - 1) if i != h - 1): best = max(best, len(t))
    return best
check(goodpal, goodpal_b, lambda: [word(ri(1, 11), "abc")])
P(1682, "longestPalindromeSubseq", [["s", "string"]], "number",
"""Call a subsequence of `s` good if it is a palindrome of even length and no two neighbouring characters in it are equal, except for the two characters in the very middle. For example `"abba"` is good, while `"bcb"` (odd length) and `"bbbb"` are not. Return the length of the longest good subsequence of `s` (0 if there is none).

Constraints: 1 ≤ s.length ≤ 150, `s` contains only lowercase English letters.""", goodpal,
 [["bbabab"], ["dcbccacdb"], ["abc"], ["a"], ["aaaa"], ["abba"]] + [[word(ri(1, 30), "abcd")] for _ in range(4)] + [[word(150, "abcdef")], [word(150, "ab")]])

def pal3(s):
    n = len(s); pal = [[False] * n for _ in range(n)]
    for c in range(2 * n - 1):
        l, r = c // 2, (c + 1) // 2
        while l >= 0 and r < n and s[l] == s[r]: pal[l][r] = True; l -= 1; r += 1
    for i in range(1, n - 1):
        if not pal[0][i - 1]: continue
        for j in range(i + 1, n):
            if pal[i][j - 1] and pal[j][n - 1]: return True
    return False
def pal3_b(s):
    n = len(s); ip = lambda t: t == t[::-1]
    return any(ip(s[:i]) and ip(s[i:j]) and ip(s[j:]) for i in range(1, n) for j in range(i + 1, n))
check(pal3, pal3_b, lambda: [word(ri(3, 10), "ab")], 300)
P(1745, "checkPartitioning", [["s", "string"]], "boolean",
"""Return whether `s` can be split into exactly three non-empty consecutive pieces that are each a palindrome.

Constraints: 3 ≤ s.length ≤ 400, `s` contains only lowercase English letters.""", pal3,
 [["abcbdd"], ["bcbddxy"], ["aaa"], ["abc"], ["abcd"], ["xyzzyxq"]]
 + [[word(ri(3, 20), "ab")] for _ in range(4)] + [[word(400)], ["ab" * 100 + "c" + "ba" * 99 + "x" * 2], ["a" * 199 + "b" + "a" * 199 + "cd"]])

def maxpal2(w1, w2):
    s = w1 + w2; n = len(s); n1 = len(w1)
    d = [[0] * n for _ in range(n)]; best = 0
    for i in range(n - 1, -1, -1):
        d[i][i] = 1; di = d[i]; dn = d[i + 1] if i + 1 < n else None
        for j in range(i + 1, n):
            if s[i] == s[j]:
                di[j] = (dn[j - 1] if j - 1 > i else 0) + 2
                if i < n1 <= j and di[j] > best: best = di[j]
            else: di[j] = max(dn[j], di[j - 1])
    return best
def maxpal2_b(w1, w2):
    best = 0
    for _, a in subseqs(w1):
        for _, b in subseqs(w2):
            t = a + b
            if t == t[::-1]: best = max(best, len(t))
    return best
check(maxpal2, maxpal2_b, lambda: [word(ri(1, 5)), word(ri(1, 5))], 300)
P(1771, "longestPalindrome", [["word1", "string"], ["word2", "string"]], "number",
"""Choose a non-empty subsequence `a` of `word1` and a non-empty subsequence `b` of `word2`. Return the length of the longest palindrome that `a + b` can be, or 0 if no choice gives a palindrome.

Constraints: 1 ≤ word1.length, word2.length ≤ 200, both contain only lowercase English letters.""", maxpal2,
 [["cacb", "cbba"], ["ab", "ab"], ["aa", "bb"], ["a", "a"], ["xyz", "x"]]
 + [[word(ri(1, 20)), word(ri(1, 20))] for _ in range(4)] + [[word(200, "abc"), word(200, "abc")], [word(200, "abcdefghijklmnopqrstuvwxyz"), word(200, "xyz")]])

def prod2(s):
    n = len(s); full = (1 << n) - 1; best = 0
    for m in range(1, full):
        t = "".join(s[i] for i in range(n) if m >> i & 1)
        if t == t[::-1]:
            rest = "".join(s[i] for i in range(n) if not m >> i & 1)
            best = max(best, len(t) * lps(rest))
    return best
def prod2_b(s):
    n = len(s); P_ = []
    for m, t in subseqs(s):
        if t == t[::-1]: P_.append((m, len(t)))
    return max([a * b for m1, a in P_ for m2, b in P_ if not m1 & m2] + [0])
check(prod2, prod2_b, lambda: [word(ri(2, 8), "abc")])
P(2002, "maxProduct", [["s", "string"]], "number",
"""Pick two palindromic subsequences of `s` that do not share any index of `s`. Return the largest possible product of their lengths.

Constraints: 2 ≤ s.length ≤ 12, `s` contains only lowercase English letters.""", prod2,
 [["leetcodecom"], ["bb"], ["accbcaxxcxx"], ["ab"], ["aaaaaaaaaaaa"]] + [[word(ri(2, 12), "abc")] for _ in range(3)] + [[word(12)], [word(12, "ab")], [word(12, "abcd")]])

dump(__file__)

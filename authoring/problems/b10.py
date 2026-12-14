from pk import *

INF = float("inf")
def ispal(x): return x == x[::-1]

# ---------------- Palindromes ----------------
def maxpal(s, k):
    n = len(s); dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i - 1]
        for L in (k, k + 1):
            if L <= i and ispal(s[i - L:i]): dp[i] = max(dp[i], dp[i - L] + 1)
    return dp[n]
def maxpal_b(s, k):
    @lru_cache(None)
    def f(i):
        if i >= len(s): return 0
        best = f(i + 1)
        for j in range(i + k, len(s) + 1):
            if ispal(s[i:j]): best = max(best, 1 + f(j))
        return best
    return f(0)
check(maxpal, maxpal_b, lambda: (lambda w: [w, ri(1, len(w))])(word(ri(1, 12), "ab")))
P(2472, "maxPalindromes", [["s", "string"], ["k", "number"]], "number",
"""Choose some substrings of `s` that do not overlap each other. Every chosen substring must be a palindrome and must have length at least `k`. Return the largest number of substrings you can choose.

Constraints: 1 ≤ k ≤ s.length ≤ 2000, `s` consists of lowercase English letters.""", maxpal,
 [["abaccdbbd", 3], ["abcd", 2], ["aaaaaa", 2], ["a", 1], ["z", 1], ["abc", 3], ["abba", 4]]
 + [[word(ri(5, 60), "ab"), ri(1, 5)] for _ in range(4)] + [[word(2000, "abc"), 3], [word(2000, "ab"), 5], ["a" * 2000, 7]])

def cpal5(s):
    n = len(s); c1 = [0] * 10; pre = [0] * 100; preAt = []
    for ch in s:
        preAt.append(pre[:]); d = ord(ch) - 48
        for a in range(10): pre[a * 10 + d] += c1[a]
        c1[d] += 1
    c1 = [0] * 10; suf = [0] * 100; ans = 0
    for k in range(n - 1, -1, -1):
        p = preAt[k]
        ans += sum(p[a * 10 + b] * suf[b * 10 + a] for a in range(10) for b in range(10) if p[a * 10 + b])
        d = ord(s[k]) - 48
        for a in range(10): suf[d * 10 + a] += c1[a]
        c1[d] += 1
    return ans % MOD
def cpal5_b(s):
    return sum(1 for c in combinations(s, 5) if c == c[::-1]) % MOD
check(cpal5, cpal5_b, lambda: [word(ri(1, 11), "0123")])
P(2484, "countPalindromes", [["s", "string"]], "number",
"""`s` is a string of digits. Count the subsequences of `s` that have length exactly 5 and read the same forwards and backwards. Two subsequences are different if they use different sets of indices, even when they spell the same string. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 3000, `s` consists of digits.""", cpal5,
 [["1213121"], ["00000"], ["98765"], ["1"], ["0000000000"], ["12321"]]
 + [[word(ri(6, 40), "0123456789")] for _ in range(3)] + [[word(3000, "0123456789")], [word(3000, "01")], ["7" * 3000]])

def lpsk(s, k):
    n = len(s)
    def cost(a, b):
        d = abs(ord(a) - ord(b)); return min(d, 26 - d)
    # f[i][j] = list over budget c of best length in s[i..j]
    f = [[None] * n for _ in range(n)]
    one = [1] * (k + 1)
    for i in range(n - 1, -1, -1):
        f[i][i] = one
        for j in range(i + 1, n):
            A, B = f[i + 1][j], f[i][j - 1]
            row = [x if x > y else y for x, y in zip(A, B)]
            d = cost(s[i], s[j])
            if d <= k:
                inner = f[i + 1][j - 1] if i + 1 <= j - 1 else None
                for c in range(d, k + 1):
                    v = 2 + (inner[c - d] if inner else 0)
                    if v > row[c]: row[c] = v
            f[i][j] = row
    return f[0][n - 1][k]
def lpsk_b(s, k):
    n = len(s); best = 0
    def cost(a, b):
        d = abs(ord(a) - ord(b)); return min(d, 26 - d)
    for m in range(1, 1 << n):
        t = [s[i] for i in range(n) if m >> i & 1]
        if sum(cost(t[i], t[-1 - i]) for i in range(len(t) // 2)) <= k: best = max(best, len(t))
    return best
check(lpsk, lpsk_b, lambda: [word(ri(1, 8), "abyz"), ri(1, 6)])
P(3472, "longestPalindromicSubsequence", [["s", "string"], ["k", "number"]], "number",
"""In one operation you may change any character of `s` to the letter just after it or just before it in the alphabet. The alphabet wraps around, so `'z'` can become `'a'` and `'a'` can become `'z'`. After performing at most `k` operations, return the length of the longest palindromic subsequence of `s`.

Constraints: 1 ≤ s.length ≤ 70, 1 ≤ k ≤ 70, `s` consists of lowercase English letters.""", lpsk,
 [["abcd", 1], ["azbz", 1], ["xyz", 3], ["q", 5], ["ab", 1], ["az", 1], ["abc", 70]]
 + [[word(ri(5, 30), "abcxyz"), ri(1, 10)] for _ in range(3)]
 + [[word(70, "abcdefghijklmnopqrstuvwxyz"), 70], [word(70, "abcdefghijklmnopqrstuvwxyz"), 15]])

def concat_pal(s, t):
    n, m = len(s), len(t)
    ps = [0] * (n + 1); pt = [0] * (m + 1)
    for x, L, mark in ((s, n, 0), (t, m, 1)):
        for c in range(2 * L - 1):
            l, r = c // 2, (c + 1) // 2
            while l >= 0 and r < L and x[l] == x[r]:
                if mark == 0: ps[l] = max(ps[l], r - l + 1)
                else: pt[r + 1] = max(pt[r + 1], r - l + 1)
                l -= 1; r += 1
    best = max(max(ps), max(pt))
    prev = [0] * (m + 1)
    for i in range(1, n + 1):
        cur = [0] * (m + 1); a = s[i - 1]
        for j in range(m):
            if a == t[j]:
                f = prev[j + 1] + 1; cur[j] = f
                v = 2 * f + (ps[i] if ps[i] > pt[j] else pt[j])
                if v > best: best = v
        prev = cur
    return best
def concat_pal_b(s, t):
    A = {s[i:j] for i in range(len(s) + 1) for j in range(i, len(s) + 1)}
    B = {t[i:j] for i in range(len(t) + 1) for j in range(i, len(t) + 1)}
    return max(len(a + b) for a in A for b in B if ispal(a + b))
check(concat_pal, concat_pal_b, lambda: [word(ri(1, 7), "abc"), word(ri(1, 7), "abc")])
CP_TEXT = """Pick a substring of `s` and a substring of `t`; either may be empty. Join them with the piece from `s` first. Return the length of the longest palindrome you can obtain this way.

Constraints: 1 ≤ s.length, t.length ≤ {N}, both consist of lowercase English letters."""
P(3503, "longestPalindrome", [["s", "string"], ["t", "string"]], "number", CP_TEXT.format(N=30), concat_pal,
 [["ab", "ba"], ["abc", "def"], ["xcd", "zcx"], ["a", "a"], ["abcde", "ecdba"], ["aaaa", "b"]]
 + [[word(ri(1, 30), "ab"), word(ri(1, 30), "ab")] for _ in range(3)] + [[word(30, "abc"), word(30, "abc")] for _ in range(2)])
P(3504, "longestPalindrome", [["s", "string"], ["t", "string"]], "number", CP_TEXT.format(N=400), concat_pal,
 [["ab", "ba"], ["abc", "def"], ["xcd", "zcx"], ["a", "a"], ["abcde", "ecdba"], ["aaaa", "b"]]
 + [[word(ri(1, 60), "ab"), word(ri(1, 60), "ab")] for _ in range(3)]
 + [[word(400, "abc"), word(400, "abc")], [word(400, "ab"), word(400, "ab")], ["a" * 400, "a" * 400]])

# ---------------- Interval DP ----------------
def scramble(s1, s2):
    @lru_cache(None)
    def f(a, b):
        if a == b: return True
        if sorted(a) != sorted(b): return False
        L = len(a)
        for i in range(1, L):
            if f(a[:i], b[:i]) and f(a[i:], b[i:]): return True
            if f(a[:i], b[L - i:]) and f(a[i:], b[:L - i]): return True
        return False
    return f(s1, s2)
@lru_cache(None)
def scr_all(t):
    if len(t) == 1: return frozenset([t])
    out = set()
    for i in range(1, len(t)):
        for x in scr_all(t[:i]):
            for y in scr_all(t[i:]): out.add(x + y); out.add(y + x)
    return frozenset(out)
def scramble_b(s1, s2): return s2 in scr_all(s1)
def rscr(t):
    if len(t) == 1: return t
    i = ri(1, len(t) - 1); a, b = rscr(t[:i]), rscr(t[i:])
    return b + a if R.random() < .5 else a + b
def g87():
    w = word(ri(1, 6), "abc")
    return [w, rscr(w) if R.random() < .5 else "".join(R.sample(w, len(w)))]
check(scramble, scramble_b, g87)
P(87, "isScramble", [["s1", "string"], ["s2", "string"]], "boolean",
"""A string can be scrambled as follows. A string of length 1 stays as it is. Otherwise, cut it into two non-empty parts at any position, optionally swap the two parts, and scramble each part independently (recursively). Given `s1` and `s2` of the same length, return whether `s2` can be obtained by scrambling `s1`.

Constraints: 1 ≤ s1.length = s2.length ≤ 30, both consist of lowercase English letters.""", scramble,
 [["dogs", "sgod"], ["abcd", "bdac"], ["k", "k"], ["ab", "ba"], ["abc", "bca"], ["aabb", "abab"], ["abcde", "caebd"]]
 + [(lambda w: [w, rscr(w)])(word(ri(10, 30), "abcde")) for _ in range(3)]
 + [(lambda w: [w, "".join(R.sample(w, len(w)))])(word(ri(10, 30), "abcde")) for _ in range(3)]
 + [[ "abcdefghijklmnopqrstuvwxyzabcd", "dcbazyxwvutsrqponmlkjihgfedcba"]])

def tokenize(e): return re.findall(r"\d+|[-+*]", e)
def addp(expression):
    tk = tokenize(expression)
    @lru_cache(None)
    def f(i, j):
        if i == j: return (int(tk[i]),)
        out = []
        for k in range(i + 1, j, 2):
            op = tk[k]
            for a in f(i, k - 1):
                for b in f(k + 1, j):
                    out.append(a + b if op == "+" else a - b if op == "-" else a * b)
        return tuple(out)
    return sorted(f(0, len(tk) - 1))
def addp_b(e):
    seen = set(); res = set()
    def go(tk):
        t = tuple(tk)
        if t in seen: return
        seen.add(t)
        if len(tk) == 1: res.add(tk[0]); return
        for k in range(1, len(tk), 2):
            a, op, b = tk[k - 1], tk[k], tk[k + 1]
            v = a + b if op == "+" else a - b if op == "-" else a * b
            go(tk[:k - 1] + [v] + tk[k + 2:])
    go([x if x in "+-*" else int(x) for x in tokenize(e)])
    return sorted(res)
def gexpr(ops, hi=99):
    s = str(ri(0, hi))
    for _ in range(ops): s += R.choice("+-*") + str(ri(0, hi))
    return s
for _ in range(150):
    e = gexpr(ri(0, 5), 12); r = addp(e)
    assert sorted(set(r)) == addp_b(e) and len(r) == math.comb(2 * (len(tokenize(e)) // 2), len(tokenize(e)) // 2) // (len(tokenize(e)) // 2 + 1)
P(241, "diffWaysToCompute", [["expression", "string"]], "number[]",
"""`expression` is a sequence of non-negative integers separated by the operators `+`, `-` and `*`, with no spaces. Consider every way to fully parenthesize it (every distinct binary evaluation tree). Return the value obtained from each way, one value per way, in any order. Equal values from different ways are listed separately.

Constraints: 1 ≤ expression.length ≤ 25, it contains at most 7 operators, every number is between 0 and 99 and has no leading zeros.""", addp,
 [["4-1-1"], ["3*4-2*5"], ["15"], ["0*7+3"], ["10+20"], ["2-3-4-5"]]
 + [[gexpr(ri(2, 5))] for _ in range(3)] + [[gexpr(7)] for _ in range(2)], cmp="sorted")

GUESS = [[0] * 202 for _ in range(202)]
for L in range(2, 201):
    for lo in range(1, 202 - L):
        hi = lo + L - 1; row = GUESS[lo]
        GUESS[lo][hi] = min(x + max(row[x - 1], GUESS[x + 1][hi]) for x in range(lo, hi + 1))
def guess(n): return GUESS[1][n]
def guess_b(n):
    @lru_cache(None)
    def f(lo, hi):
        if lo >= hi: return 0
        return min(x + max(f(lo, x - 1), f(x + 1, hi)) for x in range(lo, hi + 1))
    return f(1, n)
for n in range(1, 40): assert guess(n) == guess_b(n)
assert [guess(n) for n in range(1, 6)] == [0, 1, 2, 4, 6]
P(375, "getMoneyAmount", [["n", "number"]], "number",
"""A secret number is chosen from 1 to `n`. You find it by guessing. Each wrong guess `x` costs you `x` dollars, and you are then told whether the secret is higher or lower than `x`; a correct guess costs nothing and ends the game. Return the smallest amount of money that guarantees you can find the secret, no matter which number it is.

Constraints: 1 ≤ n ≤ 200.""", guess, [[4], [1], [7], [2], [3], [10], [57], [100], [150], [200]])

def enclen(s):
    n = len(s); d = [[0] * n for _ in range(n)]
    for L in range(1, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1; best = L
            for k in range(i, j):
                v = d[i][k] + d[k + 1][j]
                if v < best: best = v
            t = s[i:j + 1]
            for p in range(1, L // 2 + 1):
                if L % p == 0 and t[:p] * (L // p) == t:
                    v = len(str(L // p)) + 2 + d[i][i + p - 1]
                    if v < best: best = v
            d[i][j] = best
    return d[0][n - 1]
def enclen_b(t):
    @lru_cache(None)
    def f(t):
        L = len(t); best = L
        for k in range(1, L): best = min(best, f(t[:k]) + f(t[k:]))
        for p in range(1, L):
            if L % p == 0 and t[:p] * (L // p) == t: best = min(best, len(str(L // p)) + 2 + f(t[:p]))
        return best
    return f(t)
check(enclen, enclen_b, lambda: [R.choice(["a", "ab", "abc", "aab"]) * ri(1, 6) + word(ri(0, 3), "ab")], 100)
assert enclen("aaaaa") == 4 and enclen("a" * 10) == 5 and enclen("abbbabbbcabbbabbbc") == 11
P(471, "encode", [["s", "string"]], "number",
"""A string may be shortened with the rule `k[x]`, meaning the encoded string `x` repeated `k` times (`k` is a positive integer written in decimal). Encodings may be nested and combined with plain letters, for example `2[3[ab]c]d` stands for `abababcabababcd`. Among all encodings of `s` (including `s` itself, unencoded), return the length of the shortest one.

Constraints: 1 ≤ s.length ≤ 60, `s` consists of lowercase English letters.""", enclen,
 [["aaaaa"], ["abcabcabcabcx"], ["xyz"], ["a"], ["aaaa"], ["a" * 10], ["ababababcababababc"], ["a" * 60]]
 + [[(R.choice(["ab", "abc", "aab", "abab"]) * ri(2, 5) + word(ri(0, 4), "ab")) * ri(1, 2)] for _ in range(4)]
 + [[word(60, "ab")]])

ZC = "RYBGW"
def shrink(b):
    while True:
        i = 0; changed = False
        while i < len(b):
            j = i
            while j < len(b) and b[j] == b[i]: j += 1
            if j - i >= 3: b = b[:i] + b[j:]; changed = True; break
            i = j
        if not changed: return b
def zuma(board, hand):
    start = (board, "".join(sorted(hand))); seen = {start}; q = [start]; step = 0
    while q:
        nq = []
        for b, h in q:
            if not b: return step
            for ci, c in enumerate(h):
                if ci and h[ci - 1] == c: continue
                nh = h[:ci] + h[ci + 1:]
                for i in range(len(b) + 1):
                    if i and b[i - 1] == c: continue
                    if not (i < len(b) and b[i] == c) and not (0 < i < len(b) and b[i - 1] == b[i]): continue
                    st = (shrink(b[:i] + c + b[i:]), nh)
                    if st not in seen: seen.add(st); nq.append(st)
        q = nq; step += 1
    return -1
def zuma_b(board, hand):
    @lru_cache(None)
    def f(b, h):
        if not b: return 0
        best = INF
        for ci in range(len(h)):
            for i in range(len(b) + 1):
                best = min(best, 1 + f(shrink(b[:i] + h[ci] + b[i:]), h[:ci] + h[ci + 1:]))
        return best
    r = f(board, hand)
    return -1 if r == INF else r
def gboard(n, cols="RYB"):
    while True:
        b = word(n, cols)
        if shrink(b) == b: return b
def gzuma(n):
    while True:
        a = [gboard(n, "RYB"), word(5, "RYB")]
        if zuma(*a) > 0: return a
check(zuma, zuma_b, lambda: [gboard(ri(1, 6)), word(ri(1, 3), "RYB")], 150)
check(zuma, zuma_b, lambda: [gboard(ri(5, 9), "RYBG"), word(ri(2, 4), "RYBG")], 60)
assert zuma("WRRBBW", "RB") == -1 and zuma("G", "GGGGG") == 2
P(488, "findMinStep", [["board", "string"], ["hand", "string"]], "number",
"""A row of coloured balls is given by `board`, and the balls you hold are given by `hand`; colours are `'R'`, `'Y'`, `'B'`, `'G'` and `'W'`. In one move you take any ball from your hand and insert it anywhere in the row (at either end or between two balls). Then, as long as some group of three or more consecutive balls of the same colour exists, that group is removed and the remaining balls close the gap, which may form a new group. Return the fewest moves needed to remove every ball from the row, or `-1` if it cannot be done with the balls in your hand.

Constraints: 1 ≤ board.length ≤ 16, 1 ≤ hand.length ≤ 5, the initial board has no group of three or more equal consecutive balls.""", zuma,
 [["RRBBRR", "B"], ["RBYB", "RYB"], ["YYRRBB", "YR"], ["G", "GG"], ["G", "G"], ["RYBGW", "RYBGW"], ["RRWWRRBBRR", "WB"]]
 + [gzuma(ri(5, 12)) for _ in range(4)] + [gzuma(16)]
 + [[gboard(16, "RYB"), word(5, "RYB")], ["RRBBRRYYRRBBRRGG", "BYBGR"], ["RBRBRBRBRBRBRBRB", "RRBBR"]])

def boxes(b):
    n = len(b)
    @lru_cache(None)
    def f(l, r, k):
        if l > r: return 0
        while l < r and b[l + 1] == b[l]: l += 1; k += 1
        best = (k + 1) ** 2 + f(l + 1, r, 0)
        for m in range(l + 1, r + 1):
            if b[m] == b[l]: best = max(best, f(l + 1, m - 1, 0) + f(m, r, k + 1))
        return best
    return f(0, n - 1, 0)
def boxes_b(b):
    @lru_cache(None)
    def f(t):
        if not t: return 0
        best = 0; i = 0
        while i < len(t):
            j = i
            while j < len(t) and t[j] == t[i]: j += 1
            best = max(best, (j - i) ** 2 + f(t[:i] + t[j:])); i = j
        return best
    return f(tuple(b))
check(boxes, boxes_b, lambda: [arr(ri(1, 8), 1, 3)])
P(546, "removeBoxes", [["boxes", "number[]"]], "number",
"""Boxes stand in a row and `boxes[i]` is the colour of box `i`. In one move you remove a maximal block of consecutive boxes of the same colour; if it has `c` boxes you earn `c * c` points, and the boxes on either side become adjacent. Keep going until no boxes remain. Return the most points you can earn.

Constraints: 1 ≤ boxes.length ≤ 60, 1 ≤ boxes[i] ≤ 60.""", boxes,
 [[[1, 3, 2, 2, 2, 3, 4, 3, 1]], [[2, 2, 2]], [[5]], [[1, 2, 1, 2, 1]], [[1, 2, 3, 4]]]
 + [[arr(ri(5, 20), 1, 3)] for _ in range(3)] + [[arr(60, 1, 3)], [arr(60, 1, 2)], [[1] * 60], [arr(60, 1, 60)]])

def printer(s):
    t = [c for i, c in enumerate(s) if i == 0 or s[i - 1] != c]; n = len(t)
    d = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        d[i][i] = 1
        for j in range(i + 1, n):
            best = d[i + 1][j] + 1
            for k in range(i + 1, j + 1):
                if t[k] == t[i]:
                    v = d[i + 1][k - 1] + d[k][j] if k > i + 1 else d[k][j]
                    if v < best: best = v
            d[i][j] = best
    return d[0][n - 1]
def printer_b(s):
    n = len(s); al = sorted(set(s)); start = "." * n; dist = {start: 0}; q = deque([start])
    while q:
        x = q.popleft()
        if x == s: return dist[x]
        for i in range(n):
            for j in range(i, n):
                for c in al:
                    y = x[:i] + c * (j - i + 1) + x[j + 1:]
                    if y not in dist: dist[y] = dist[x] + 1; q.append(y)
check(printer, printer_b, lambda: [word(ri(1, 6), "abc")], 150)
P(664, "strangePrinter", [["s", "string"]], "number",
"""A printer works on a blank strip of paper. In one turn it prints a single character over any contiguous range of positions, overwriting whatever was there. Return the fewest turns needed to make the strip read exactly `s`.

Constraints: 1 ≤ s.length ≤ 100, `s` consists of lowercase English letters.""", printer,
 [["aaabbb"], ["aba"], ["abcabc"], ["z"], ["aaaa"], ["abab"]]
 + [[word(ri(5, 30), "abc")] for _ in range(3)] + [[word(100, "abc")], [word(100, "abcdefghij")], ["ab" * 50]])

def merge(stones, k):
    n = len(stones)
    if (n - 1) % (k - 1): return -1
    pre = [0] + list(accumulate(stones))
    d = [[0] * n for _ in range(n)]
    for L in range(k, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1
            d[i][j] = min(d[i][m] + d[m + 1][j] for m in range(i, j, k - 1))
            if (L - 1) % (k - 1) == 0: d[i][j] += pre[j + 1] - pre[i]
    return d[0][n - 1]
def merge_b(stones, k):
    @lru_cache(None)
    def f(t):
        if len(t) == 1: return 0
        best = INF
        for i in range(len(t) - k + 1):
            s = sum(t[i:i + k]); best = min(best, s + f(t[:i] + (s,) + t[i + k:]))
        return best
    r = f(tuple(stones))
    return -1 if r == INF else r
check(merge, merge_b, lambda: [arr(ri(1, 7), 1, 9), ri(2, 4)])
P(1000, "mergeStones", [["stones", "number[]"], ["k", "number"]], "number",
"""Piles of stones stand in a row; pile `i` has `stones[i]` stones. One move merges exactly `k` consecutive piles into a single pile and costs the total number of stones in those piles. Return the minimum total cost to end with a single pile, or `-1` if that is impossible.

Constraints: 1 ≤ stones.length ≤ 30, 2 ≤ k ≤ 30, 1 ≤ stones[i] ≤ 100.""", merge,
 [[[4, 1, 3, 2], 2], [[4, 1, 3, 2], 3], [[2, 6, 4, 1, 5], 3], [[7], 2], [[7], 5], [[1, 2, 3], 3]]
 + [[arr(ri(5, 15), 1, 100), ri(2, 4)] for _ in range(3)]
 + [[arr(30, 1, 100), 2], [arr(29, 1, 100), 3], [arr(29, 1, 100), 8], [arr(30, 1, 100), 30]])

def mct(a):
    st = [INF]; res = 0
    for x in a:
        while st[-1] <= x:
            m = st.pop(); res += m * min(st[-1], x)
        st.append(x)
    while len(st) > 2: res += st.pop() * st[-1]
    return res
def mct_b(a):
    n = len(a)
    @lru_cache(None)
    def f(i, j):
        if i == j: return 0
        return min(f(i, k) + f(k + 1, j) + max(a[i:k + 1]) * max(a[k + 1:j + 1]) for k in range(i, j))
    return f(0, n - 1)
check(mct, mct_b, lambda: [arr(ri(2, 9), 1, 15)])
P(1130, "mctFromLeafValues", [["arr", "number[]"]], "number",
"""Consider binary trees in which every node has either zero or two children, and whose leaves, read from left to right, have the values of `arr` in order. Every non-leaf node gets the value (largest leaf in its left subtree) × (largest leaf in its right subtree). Over all such trees, return the smallest possible sum of the non-leaf node values.

Constraints: 2 ≤ arr.length ≤ 40, 1 ≤ arr[i] ≤ 15.""", mct,
 [[[5, 2, 3]], [[4, 7]], [[1, 2, 3, 4]], [[15, 15, 15]], [[1, 15, 1, 15]]]
 + [[arr(ri(3, 15), 1, 15)] for _ in range(3)] + [[arr(40, 1, 15)], [list(range(1, 16)) + list(range(15, 0, -1))], [[1] * 40]])

def palrem(a):
    n = len(a); d = [[0] * n for _ in range(n)]
    for i in range(n - 1, -1, -1):
        d[i][i] = 1
        for j in range(i + 1, n):
            best = 1 + d[i + 1][j]
            if a[i] == a[i + 1]: best = min(best, 1 + (d[i + 2][j] if i + 2 <= j else 0))
            for k in range(i + 2, j + 1):
                if a[k] == a[i]:
                    v = d[i + 1][k - 1] + (d[k + 1][j] if k < j else 0)
                    if v < best: best = v
            d[i][j] = best
    return d[0][n - 1]
def palrem_b(a):
    start = tuple(a); dist = {start: 0}; q = deque([start])
    while q:
        t = q.popleft()
        if not t: return dist[t]
        for i in range(len(t)):
            for j in range(i + 1, len(t) + 1):
                if ispal(t[i:j]):
                    u = t[:i] + t[j:]
                    if u not in dist: dist[u] = dist[t] + 1; q.append(u)
check(palrem, palrem_b, lambda: [arr(ri(1, 7), 1, 3)])
P(1246, "minimumMoves", [["arr", "number[]"]], "number",
"""In one move you may delete any contiguous piece of `arr` that is a palindrome; the parts on either side then join up. Return the fewest moves needed to delete the whole array.

Constraints: 1 ≤ arr.length ≤ 100, 1 ≤ arr[i] ≤ 20.""", palrem,
 [[[3, 4]], [[2, 5, 2, 7]], [[1, 2, 3, 2, 1, 4, 4]], [[9]], [[1, 1, 1, 1]], [[1, 2, 1, 3, 1, 2, 1]]]
 + [[arr(ri(5, 20), 1, 3)] for _ in range(3)] + [[arr(100, 1, 3)], [arr(100, 1, 20)], [list(range(1, 21)) * 5]])

def cutstick(n, cuts):
    c = [0] + sorted(cuts) + [n]; m = len(c)
    d = [[0] * m for _ in range(m)]
    for L in range(2, m):
        for i in range(m - L):
            j = i + L
            d[i][j] = c[j] - c[i] + min(d[i][k] + d[k][j] for k in range(i + 1, j))
    return d[0][m - 1]
def cutstick_b(n, cuts):
    best = INF
    for p in permutations(cuts):
        pts = [0, n]; tot = 0
        for x in p:
            i = bisect.bisect(pts, x); tot += pts[i] - pts[i - 1]; pts.insert(i, x)
        best = min(best, tot)
    return best
check(cutstick, cutstick_b, lambda: (lambda n: [n, R.sample(range(1, n), ri(1, min(6, n - 1)))])(ri(2, 30)))
P(1547, "minCost", [["n", "number"], ["cuts", "number[]"]], "number",
"""A stick of length `n` has positions 0 to `n` marked along it. You must cut it at every position in `cuts`, in any order you like. Each cut splits one piece in two and costs the length of the piece being cut. Return the minimum total cost.

Constraints: 2 ≤ n ≤ 10⁶, 1 ≤ cuts.length ≤ min(n − 1, 100), all cuts are distinct and lie strictly between 0 and `n`.""", cutstick,
 [[7, [1, 3, 4, 5]], [9, [5, 6, 1, 4, 2]], [2, [1]], [10, [5]], [6, [1, 2, 3, 4, 5]]]
 + [(lambda n: [n, R.sample(range(1, n), ri(1, 15))])(ri(20, 1000)) for _ in range(3)]
 + [[10**6, R.sample(range(1, 10**6), 100)], [101, list(range(1, 101))]])

def mulops(nums, multipliers):
    n, m = len(nums), len(multipliers)
    dp = [0] * (m + 1)
    for i in range(m - 1, -1, -1):
        mu = multipliers[i]; nd = [0] * (i + 1)
        for l in range(i + 1):
            a = mu * nums[l] + dp[l + 1]; b = mu * nums[n - 1 - (i - l)] + dp[l]
            nd[l] = a if a > b else b
        dp = nd
    return dp[0]
def mulops_b(nums, mults):
    best = -INF
    for mask in range(1 << len(mults)):
        l, r, s = 0, len(nums) - 1, 0
        for i, mu in enumerate(mults):
            if mask >> i & 1: s += mu * nums[l]; l += 1
            else: s += mu * nums[r]; r -= 1
        best = max(best, s)
    return best
check(mulops, mulops_b, lambda: (lambda n: [arr(n, -9, 9), arr(ri(1, min(n, 8)), -9, 9)])(ri(1, 10)))
P(1770, "maximumScore", [["nums", "number[]"], ["multipliers", "number[]"]], "number",
"""You perform exactly `m = multipliers.length` operations, one for each `multipliers[i]` in order. In operation `i` you remove either the first or the last remaining element `x` of `nums` and add `multipliers[i] * x` to your score. The score starts at 0. Return the largest possible final score.

Constraints: 1 ≤ m ≤ 300, m ≤ nums.length ≤ 2000, −1000 ≤ nums[i], multipliers[i] ≤ 1000.""", mulops,
 [[[1, 2, 3], [3, 2, 1]], [[-5, -3, -3, -2, 7, 1], [-10, -5, 3, 4, 6]], [[4], [-2]], [[0, 0], [5, 5]], [[-1, 5, -1], [2]]]
 + [(lambda n: [arr(n, -1000, 1000), arr(ri(1, min(n, 50)), -1000, 1000)])(ri(1, 200)) for _ in range(3)]
 + [[arr(2000, -1000, 1000), arr(300, -1000, 1000)], [arr(300, -1000, 1000), arr(300, -1000, 1000)]])

def stud(s, answers):
    nums = [int(c) for c in s[::2]]; ops = s[1::2]; n = len(nums)
    v = nums[0]; tot = 0; terms = [nums[0]]
    for o, x in zip(ops, nums[1:]):
        if o == "*": terms[-1] *= x
        else: terms.append(x)
    correct = sum(terms)
    S = [[None] * n for _ in range(n)]
    for i in range(n): S[i][i] = {nums[i]}
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1; out = set()
            for k in range(i, j):
                A, B = S[i][k], S[k + 1][j]
                if ops[k] == "+": out.update(min(a + b, 1001) for a in A for b in B)
                else: out.update(min(a * b, 1001) for a in A for b in B)
            S[i][j] = out
    allv = S[0][n - 1]
    return sum(5 if a == correct else 2 if a in allv else 0 for a in answers)
def stud_b(s, answers):
    @lru_cache(None)
    def f(e):
        if len(e) == 1: return frozenset([int(e)])
        out = set()
        for k in range(1, len(e), 2):
            for a in f(e[:k]):
                for b in f(e[k + 1:]): out.add(a + b if e[k] == "+" else a * b)
        return frozenset(out)
    correct = eval(s)
    return sum(5 if a == correct else 2 if a in f(s) else 0 for a in answers)
def gstud(ops, nans):
    while True:
        s = str(ri(0, 9))
        for _ in range(ops): s += R.choice("+*") + str(ri(0, 9))
        if eval(s) <= 1000: break
    c = eval(s); pool = list(stud_pool(s)) or [c]
    return [s, [R.choice([c, R.choice(pool), ri(0, 1000)]) for _ in range(nans)]]
def stud_pool(s):
    nums = [int(c) for c in s[::2]]; n = len(nums); ops = s[1::2]
    @lru_cache(None)
    def f(i, j):
        if i == j: return frozenset([nums[i]])
        out = set()
        for k in range(i, j):
            for a in f(i, k):
                for b in f(k + 1, j): out.add(min(a + b if ops[k] == "+" else a * b, 1001))
        return frozenset(out)
    return {x for x in f(0, n - 1) if x <= 1000}
check(stud, stud_b, lambda: gstud(ri(0, 5), ri(1, 6)), 150)
P(2019, "scoreOfStudents", [["s", "string"], ["answers", "number[]"]], "number",
"""`s` is an arithmetic expression of single digits joined by `+` and `*`, with no spaces. Its correct value is computed with the usual precedence: all multiplications first, left to right, then all additions, left to right. Students submitted the answers in `answers`, which are graded as follows: an answer equal to the correct value earns 5 points; otherwise, an answer that could be obtained by evaluating the operators in some other order (some full parenthesization of `s`, with correct arithmetic) earns 2 points; any other answer earns 0. Return the total points of all students.

Constraints: 3 ≤ s.length ≤ 25, `s` has the form digit, operator, digit, ..., digit with at most 12 operators, the correct value of `s` is at most 1000, 1 ≤ answers.length ≤ 2000, 0 ≤ answers[i] ≤ 1000.""", stud,
 [["3+4*2", [11, 14, 9, 13]], ["2*3+1", [7, 8, 1]], ["1+1+1", [3, 4, 0]], ["0*9", [0, 9]], ["9*9*9", [729, 1000]], ["5+0*8+2", [7, 2, 47, 5, 21]]]
 + [gstud(ri(3, 7), ri(5, 30)) for _ in range(3)] + [gstud(12, 2000) for _ in range(2)])

def wood(m, n, prices):
    d = [[0] * (n + 1) for _ in range(m + 1)]
    for h, w, p in prices: d[h][w] = max(d[h][w], p)
    for h in range(1, m + 1):
        for w in range(1, n + 1):
            best = d[h][w]
            for a in range(1, h // 2 + 1):
                v = d[a][w] + d[h - a][w]
                if v > best: best = v
            row = d[h]
            for b in range(1, w // 2 + 1):
                v = row[b] + row[w - b]
                if v > best: best = v
            d[h][w] = best
    return d[m][n]
def wood_b(m, n, prices):
    pr = {}
    for h, w, p in prices: pr[(h, w)] = max(pr.get((h, w), 0), p)
    @lru_cache(None)
    def f(h, w):
        best = pr.get((h, w), 0)
        for a in range(1, h): best = max(best, f(a, w) + f(h - a, w))
        for b in range(1, w): best = max(best, f(h, b) + f(h, w - b))
        return best
    return f(m, n)
def gwood(m, n, k, hi):
    seen = set(); out = []
    for _ in range(k):
        h, w = ri(1, m), ri(1, n)
        if (h, w) not in seen: seen.add((h, w)); out.append([h, w, ri(1, hi)])
    return [m, n, out]
check(wood, wood_b, lambda: gwood(ri(1, 6), ri(1, 6), ri(1, 6), 20))
P(2312, "sellingWood", [["m", "number"], ["n", "number"], ["prices", "number[][]"]], "number",
"""You have an `m × n` rectangle of wood. Each entry `[h, w, price]` of `prices` means a piece of exactly height `h` and width `w` sells for `price`. You may cut any piece straight across its full height or full width into two smaller pieces, as many times as you like. Pieces cannot be rotated, so an `h × w` piece only matches entries with that exact height and width. Pieces that match no entry are worth nothing. Return the most money you can make.

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ prices.length ≤ 200, 1 ≤ h ≤ m, 1 ≤ w ≤ n, 1 ≤ price ≤ 10⁶, all (h, w) pairs in `prices` are distinct.""", wood,
 [[3, 4, [[1, 2, 3], [3, 1, 4], [2, 2, 8]]], [2, 2, [[2, 2, 5], [1, 1, 2]]], [1, 1, [[1, 1, 9]]], [2, 3, [[2, 3, 1]]], [5, 5, [[1, 3, 7]]]]
 + [gwood(ri(2, 15), ri(2, 15), ri(1, 15), 100) for _ in range(3)]
 + [gwood(40, 40, 200, 10**6), gwood(40, 40, 30, 1000), gwood(40, 1, 10, 50)])

def splitarr(nums, m):
    return len(nums) <= 2 or any(nums[i] + nums[i + 1] >= m for i in range(len(nums) - 1))
def splitarr_b(nums, m):
    pre = [0] + list(accumulate(nums))
    @lru_cache(None)
    def f(l, r):
        if r - l == 1: return True
        ok = lambda a, b: b - a == 1 or pre[b] - pre[a] >= m
        return any(ok(l, k) and ok(k, r) and f(l, k) and f(k, r) for k in range(l + 1, r))
    return f(0, len(nums))
check(splitarr, splitarr_b, lambda: [arr(ri(1, 8), 1, 6), ri(1, 15)])
P(2811, "canSplitArray", [["nums", "number[]"], ["m", "number"]], "boolean",
"""Start with the single array `nums`. In one step you take any array you currently have whose length is at least 2 and split it into two non-empty contiguous parts; this is allowed only if each part either has length 1 or has an element sum of at least `m`. Return whether you can end up with `nums.length` arrays of length 1.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100, 1 ≤ m ≤ 200.""", splitarr,
 [[[2, 2, 1], 4], [[2, 1, 3], 5], [[2, 3, 3, 2, 3], 6], [[7], 50], [[1, 1], 200], [[1, 1, 1], 3]]
 + [[arr(ri(3, 20), 1, 10), ri(5, 25)] for _ in range(4)] + [[arr(100, 1, 100), 200], [[100] * 100, 200], [arr(100, 1, 50), 150]])

def remq(nums, queries):
    n, q = len(nums), len(queries)
    dp = [[-1] * n for _ in range(n)]; dp[0][n - 1] = 0
    def step(c, x): return c + (c < q and x >= queries[c])
    best = 0
    for L in range(n, 0, -1):
        for i in range(n - L + 1):
            j = i + L - 1; v = -1
            if i > 0 and dp[i - 1][j] >= 0: v = max(v, step(dp[i - 1][j], nums[i - 1]))
            if j < n - 1 and dp[i][j + 1] >= 0: v = max(v, step(dp[i][j + 1], nums[j + 1]))
            if i == 0 and j == n - 1: v = 0
            dp[i][j] = v
            if L == 1: best = max(best, step(v, nums[i]))
    return best
def remq_b(nums, queries):
    n = len(nums); best = 0
    def sim(t, qi):
        if qi == len(queries) or not t: return qi
        r = qi
        if t[0] >= queries[qi]: r = max(r, sim(t[1:], qi + 1))
        if t[-1] >= queries[qi]: r = max(r, sim(t[:-1], qi + 1))
        return r
    for mk in range(1 << n):
        best = max(best, sim(tuple(nums[i] for i in range(n) if mk >> i & 1), 0))
    return best
check(remq, remq_b, lambda: [arr(ri(1, 7), 1, 6), arr(ri(1, 7), 1, 6)])
P(3018, "maximumProcessableQueries", [["nums", "number[]"], ["queries", "number[]"]], "number",
"""Before anything else you may, once, replace `nums` by any of its subsequences (or keep it). Then you process `queries` in order. For the current query `queries[i]`: if `nums` is empty, or both its first and last elements are smaller than `queries[i]`, you stop. Otherwise you delete the first or the last element of `nums`, choosing one that is at least `queries[i]`, and move to the next query. Return the largest number of queries you can process.

Constraints: 1 ≤ nums.length ≤ 300, 1 ≤ queries.length ≤ 300, 1 ≤ nums[i], queries[i] ≤ 10⁹.""", remq,
 [[[1, 2, 3, 4, 5], [1, 2, 3, 4, 6]], [[2, 3, 2], [2, 2, 3]], [[3, 4, 3], [4, 3, 2]], [[5], [6]], [[5], [5, 5]], [[1, 9, 1], [9]]]
 + [[arr(ri(5, 30), 1, 20), arr(ri(5, 30), 1, 20)] for _ in range(3)]
 + [[arr(300, 1, 10**9), sorted(arr(300, 1, 10**9))], [arr(300, 1, 100), arr(300, 1, 60)], [sorted(arr(300, 1, 1000)), sorted(arr(250, 1, 1000))]])

def sameops(nums):
    n = len(nums); best = 0
    for tgt in {nums[0] + nums[1], nums[-1] + nums[-2], nums[0] + nums[-1]}:
        @lru_cache(None)
        def f(l, r):
            if r - l < 1: return 0
            b = 0
            if nums[l] + nums[l + 1] == tgt: b = max(b, 1 + f(l + 2, r))
            if nums[r] + nums[r - 1] == tgt: b = max(b, 1 + f(l, r - 2))
            if nums[l] + nums[r] == tgt: b = max(b, 1 + f(l + 1, r - 1))
            return b
        best = max(best, f(0, n - 1))
    return best
def sameops_b(nums):
    best = 0
    def go(t, tgt, c):
        nonlocal best
        best = max(best, c)
        if len(t) < 2: return
        for s, u in ((t[0] + t[1], t[2:]), (t[-1] + t[-2], t[:-2]), (t[0] + t[-1], t[1:-1])):
            if tgt is None or s == tgt: go(u, s, c + 1)
    go(tuple(nums), None, 0)
    return best
check(sameops, sameops_b, lambda: [arr(ri(2, 9), 1, 3)])
P(3040, "maxOperations", [["nums", "number[]"]], "number",
"""While `nums` has at least two elements you may perform an operation: delete the first two elements, or the last two elements, or the first and the last element. The score of an operation is the sum of the two deleted elements. Every operation you perform must have the same score. Return the largest number of operations you can perform.

Constraints: 2 ≤ nums.length ≤ 300, 1 ≤ nums[i] ≤ 1000.""", sameops,
 [[[3, 2, 1, 2, 3, 4]], [[3, 2, 6, 1, 4]], [[1, 1]], [[1, 2, 3]], [[5, 5, 5, 5, 5, 5, 5]]]
 + [[arr(ri(5, 20), 1, 3)] for _ in range(3)] + [[arr(300, 1, 2)], [[1] * 300], [arr(299, 1, 3)], [arr(300, 1, 1000)]])

def cake(m, n, horizontalCut, verticalCut):
    cuts = sorted([(c, 0) for c in horizontalCut] + [(c, 1) for c in verticalCut], reverse=True)
    hp = vp = 1; tot = 0
    for c, t in cuts:
        if t == 0: tot += c * vp; hp += 1
        else: tot += c * hp; vp += 1
    return tot
def cake_b(m, n, H, V):
    @lru_cache(None)
    def f(r1, r2, c1, c2):
        if r1 == r2 and c1 == c2: return 0
        best = INF
        for r in range(r1, r2): best = min(best, H[r] + f(r1, r, c1, c2) + f(r + 1, r2, c1, c2))
        for c in range(c1, c2): best = min(best, V[c] + f(r1, r2, c1, c) + f(r1, r2, c + 1, c2))
        return best
    return f(0, m - 1, 0, n - 1)
check(cake, cake_b, lambda: (lambda m, n: [m, n, arr(m - 1, 1, 9), arr(n - 1, 1, 9)])(ri(1, 4), ri(1, 4)))
P(3218, "minimumCost", [["m", "number"], ["n", "number"], ["horizontalCut", "number[]"], ["verticalCut", "number[]"]], "number",
"""An `m × n` cake must be cut into `1 × 1` pieces. There are `m − 1` horizontal lines and `n − 1` vertical lines between the cells. Cutting one piece along horizontal line `i` costs `horizontalCut[i]`, and cutting one piece along vertical line `j` costs `verticalCut[j]`. Each cut goes fully across a single piece and splits it in two; cutting several pieces along the same line costs once per piece. Return the minimum total cost.

Constraints: 1 ≤ m, n ≤ 20, horizontalCut.length = m − 1, verticalCut.length = n − 1, 1 ≤ horizontalCut[i], verticalCut[j] ≤ 1000.""", cake,
 [[3, 2, [1, 3], [5]], [2, 2, [7], [4]], [1, 1, [], []], [1, 5, [], [2, 2, 2, 2]], [4, 4, [1, 1, 1], [1, 1, 1]]]
 + [(lambda m, n: [m, n, arr(m - 1, 1, 1000), arr(n - 1, 1, 1000)])(ri(2, 20), ri(2, 20)) for _ in range(4)]
 + [[20, 20, arr(19, 1, 1000), arr(19, 1, 1000)], [20, 20, [1000] * 19, [1] * 19]])

def xorq(nums, queries):
    n = len(nums); best = [[0] * n for _ in range(n)]; cur = nums[:]
    for i in range(n): best[i][i] = nums[i]
    for L in range(2, n + 1):
        cur = [cur[i] ^ cur[i + 1] for i in range(n - L + 1)]
        for i in range(n - L + 1):
            j = i + L - 1; v = cur[i]
            a, b = best[i][j - 1], best[i + 1][j]
            if a > v: v = a
            if b > v: v = b
            best[i][j] = v
    return [best[l][r] for l, r in queries]
def xorq_b(nums, queries):
    def score(a):
        while len(a) > 1: a = [a[i] ^ a[i + 1] for i in range(len(a) - 1)]
        return a[0]
    return [max(score(nums[i:j + 1]) for i in range(l, r + 1) for j in range(i, r + 1)) for l, r in queries]
def gq(n, k):
    out = []
    for _ in range(k):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out
check(xorq, xorq_b, lambda: (lambda n: [arr(n, 0, 63), gq(n, ri(1, 5))])(ri(1, 8)))
P(3277, "maximumSubarrayXor", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""The XOR score of an array is found by repeating the following until one element is left: replace every element except the last by its XOR with the element after it (all at the same time), then delete the last element. The remaining element is the score. For each query `[l, r]`, return the largest XOR score among all subarrays of `nums[l..r]` (inclusive).

Constraints: 1 ≤ nums.length ≤ 300, 0 ≤ nums[i] ≤ 2³¹ − 1, 1 ≤ queries.length ≤ 500, 0 ≤ l ≤ r < nums.length.""", xorq,
 [[[2, 8, 4, 32, 16, 1], [[0, 2], [1, 4], [0, 5]]], [[1, 2, 3], [[0, 0], [0, 2], [1, 2]]], [[7], [[0, 0]]], [[5, 5, 5, 5], [[0, 3], [1, 2]]], [[0, 0, 0], [[0, 2]]]]
 + [(lambda n: [arr(n, 0, 2**31 - 1), gq(n, 20)])(ri(5, 40)) for _ in range(3)]
 + [[arr(300, 0, 2**31 - 1), gq(300, 500)], [arr(300, 0, 15), gq(300, 300)]])

dump(__file__)

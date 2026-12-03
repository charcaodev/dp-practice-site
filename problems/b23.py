from pk import *

# ---------------- 1787 ----------------
def xorseg(nums, k):
    INF = 10**9; B = 256
    dp = [0] + [INF] * (B - 1)
    for g in range(k):
        grp = nums[g::k]; cnt = Counter(grp); sz = len(grp)
        base = min(dp) + sz
        nd = [base] * B
        for v, c in cnt.items():
            for x in range(B):
                t = dp[x ^ v] + sz - c
                if t < nd[x]: nd[x] = t
        dp = nd
    return dp[0]
def xorseg_b(nums, k):
    n = len(nums); best = n
    for first in product(range(4), repeat=k):
        if reduce(lambda a, b: a ^ b, first) != 0: continue
        best = min(best, sum(nums[i] != first[i % k] for i in range(n)))
    return best
def g1787():
    n = ri(1, 7); return [arr(n, 0, 3), ri(1, min(n, 3))]
check(xorseg, xorseg_b, g1787, 300)
P(1787, "minChanges", [["nums", "number[]"], ["k", "number"]], "number",
"""You may overwrite any element of `nums` with any non-negative integer. Return the fewest elements you must overwrite so that every window of `k` consecutive elements has a bitwise XOR of 0.

Constraints: 1 ≤ k ≤ nums.length ≤ 500, 0 ≤ nums[i] < 256.""", xorseg,
 [[[1, 2, 0, 3, 0], 1], [[3, 4, 5, 2, 1, 7, 3, 4, 7], 3], [[1, 2, 4, 1, 2, 5, 1, 2, 6], 3], [[0], 1], [[5, 5], 2], [[7, 7, 7, 7], 4]]
 + [(lambda n: [arr(n, 0, 255), ri(1, n)])(ri(1, 60)) for _ in range(4)]
 + [[arr(500, 0, 255), 1], [arr(500, 0, 255), 7], [arr(500, 0, 255), 250], [[R.choice([3, 9, 200]) for _ in range(500)], 13]])

# ---------------- 1884 ----------------
def egg(n):
    m = 0
    while m * (m + 1) // 2 < n: m += 1
    return m
def egg_b(n):
    one = list(range(n + 1)); d = [0] * (n + 1)
    for f in range(1, n + 1): d[f] = min(1 + max(one[x - 1], d[f - x]) for x in range(1, f + 1))
    return d[n]
check(egg, egg_b, lambda: [ri(1, 120)], 100)
P(1884, "twoEggDrop", [["n", "number"]], "number",
"""A building has floors 1..`n`. There is an unknown floor `f` (0 ≤ f ≤ n): an egg dropped from a floor above `f` breaks, and one dropped from floor `f` or lower survives and can be reused. You have exactly two identical eggs. Return the minimum number of drops that guarantees you find `f` in the worst case.

Constraints: 1 ≤ n ≤ 1000.""", egg, [[2], [100], [1], [3], [4], [6], [7], [1000], [999], [55], [56]])

# ---------------- 2310 ----------------
def units(num, k):
    if num == 0: return 0
    for c in range(1, 11):
        if c * k <= num and (num - c * k) % 10 == 0: return c
    return -1
def units_b(num, k):
    INF = 10**9; d = [0] + [INF] * num
    coins = [c for c in range(1, num + 1) if c % 10 == k]
    for s in range(1, num + 1):
        for c in coins:
            if c <= s and d[s - c] + 1 < d[s]: d[s] = d[s - c] + 1
    return -1 if d[num] >= INF else d[num]
check(units, units_b, lambda: [ri(0, 150), ri(0, 9)], 300)
P(2310, "minimumNumbers", [["num", "number"], ["k", "number"]], "number",
"""Return the smallest count of positive integers, each ending in the decimal digit `k`, whose sum is exactly `num`. The same integer may be used more than once. An empty collection sums to 0. Return -1 if it cannot be done.

Constraints: 0 ≤ num ≤ 3000, 0 ≤ k ≤ 9.""", units,
 [[58, 9], [37, 2], [0, 7], [10, 0], [5, 0], [3, 5], [2999, 1], [3000, 3], [7, 8]] + [[ri(0, 3000), ri(0, 9)] for _ in range(5)])

# ---------------- 2571 ----------------
def pow2ops(n):
    @lru_cache(None)
    def f(x):
        if x <= 1: return x
        if x % 2 == 0: return f(x // 2)
        return 1 + min(f(x // 2), f(x // 2 + 1))
    return f(n)
def pow2ops_b(n):
    lim = 1024; pw = [1 << i for i in range(11)]
    dist = {n: 0}; q = deque([n])
    while q:
        x = q.popleft()
        if x == 0: return dist[x]
        for p in pw:
            for y in (x + p, x - p):
                if 0 <= y <= lim and y not in dist: dist[y] = dist[x] + 1; q.append(y)
check(pow2ops, pow2ops_b, lambda: [ri(1, 300)], 200)
P(2571, "minOperations", [["n", "number"]], "number",
"""Starting from the positive integer `n`, each operation adds or subtracts some power of two (1, 2, 4, 8, ...). Return the fewest operations needed to reach 0.

Constraints: 1 ≤ n ≤ 10⁵.""", pow2ops, [[39], [54], [1], [2], [3], [7], [100000], [65535], [43690]] + [[ri(1, 100000)] for _ in range(4)])

# ---------------- 2979 ----------------
def frob(p, q): return p * q - p - q
def frob_b(p, q):
    lim = p * q; ok = [False] * (lim + 1); ok[0] = True
    for s in range(1, lim + 1): ok[s] = (s >= p and ok[s - p]) or (s >= q and ok[s - q])
    return max(s for s in range(lim + 1) if not ok[s])
PR = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31]
check(frob, frob_b, lambda: R.sample(PR, 2), 100)
P(2979, "mostExpensiveItem", [["primeOne", "number"], ["primeTwo", "number"]], "number",
"""You have an unlimited number of coins of two values, `primeOne` and `primeTwo`, which are distinct primes. An item with a positive integer price can be bought only by paying exactly its price with these coins. Return the highest price of an item that cannot be bought.

Constraints: 2 ≤ primeOne, primeTwo ≤ 10⁴, they are distinct primes, primeOne · primeTwo ≤ 10⁵.""", frob,
 [[2, 5], [5, 7], [2, 3], [3, 2], [11, 13], [2, 49999], [313, 317], [7, 9973], [97, 101]])

# ---------------- 3260 ----------------
def kpal(n, k):
    m = (n + 1) // 2; w = []
    for i in range(m):
        j = n - 1 - i
        w.append(pow(10, j, k) % k if i == j else (pow(10, i, k) + pow(10, j, k)) % k)
    f = [None] * (m + 1); f[m] = {0}
    for i in range(m - 1, -1, -1):
        f[i] = {(d * w[i] + r) % k for d in range(10) for r in f[i + 1]}
    cur = 0; half = []
    for i in range(m):
        for d in range(9, 0 if i == 0 else -1, -1):
            if (-(cur + d * w[i])) % k in f[i + 1]:
                half.append(str(d)); cur = (cur + d * w[i]) % k; break
    h = "".join(half)
    return h + h[:n // 2][::-1]
def kpal_b(n, k):
    for x in range(10**n - 1, 10**(n - 1) - 1, -1):
        s = str(x)
        if s == s[::-1] and x % k == 0: return s
check(kpal, kpal_b, lambda: [ri(1, 5), ri(1, 9)], 100)
P(3260, "largestPalindrome", [["n", "number"], ["k", "number"]], "string",
"""Return, as a string, the largest integer with exactly `n` digits (no leading zero) that reads the same forwards and backwards and is divisible by `k`.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ k ≤ 9.""", kpal,
 [[3, 5], [1, 4], [5, 6], [1, 1], [2, 7], [4, 8], [6, 7], [7, 9], [2000, 7], [1999, 8], [999, 6], [10, 3]])

# ---------------- 3336 ----------------
def gcdpairs(nums):
    M = max(nums); G = [[math.gcd(a, b) for b in range(M + 1)] for a in range(M + 1)]
    W = M + 1; dp = [0] * (W * W); dp[0] = 1
    for x in nums:
        nd = dp[:]; gx = G[x]
        for s in range(W * W):
            v = dp[s]
            if not v: continue
            a, b = divmod(s, W)
            t = gx[a] * W + b; nd[t] = (nd[t] + v) % MOD
            t = a * W + gx[b]; nd[t] = (nd[t] + v) % MOD
        dp = nd
    return sum(dp[g * W + g] for g in range(1, W)) % MOD
def gcdpairs_b(nums):
    n = len(nums); c = 0
    for asg in product(range(3), repeat=n):
        a = [nums[i] for i in range(n) if asg[i] == 1]; b = [nums[i] for i in range(n) if asg[i] == 2]
        if a and b and reduce(math.gcd, a) == reduce(math.gcd, b): c += 1
    return c
check(gcdpairs, gcdpairs_b, lambda: [arr(ri(1, 7), 1, 12)], 150)
P(3336, "subsequencePairCount", [["nums", "number[]"]], "number",
"""Count ordered pairs `(A, B)` of non-empty subsequences of `nums` that use no index in common and where the greatest common divisor of the elements of `A` equals that of `B`. Two subsequences are different if they use different sets of indices. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 30.""", gcdpairs,
 [[[1, 2, 3, 4]], [[10, 20, 30]], [[1, 1, 1, 1]], [[7]], [[2, 3]], [[6, 6]]]
 + [[arr(ri(1, 30), 1, 30)] for _ in range(3)] + [[arr(100, 1, 30)], [arr(100, 1, 30)], [[R.choice([6, 12, 18, 30]) for _ in range(100)]]])

# ---------------- 3725 ----------------
def coprows(mat):
    M = max(map(max, mat)); dp = [0] * (M + 1); dp[0] = 1
    for row in mat:
        cnt = Counter(row); nd = [0] * (M + 1)
        for g in range(M + 1):
            if dp[g]:
                for v, c in cnt.items():
                    t = math.gcd(g, v); nd[t] = (nd[t] + dp[g] * c) % MOD
        dp = nd
    return dp[1]
def coprows_b(mat):
    return sum(1 for ch in product(*mat) if reduce(math.gcd, ch) == 1)
check(coprows, coprows_b, lambda: [grid(ri(1, 4), ri(1, 4), 1, 12)], 200)
P(3725, "countCoprime", [["mat", "number[][]"]], "number",
"""`mat` is an `m × n` grid of positive integers. Pick exactly one entry from every row. Return how many ways of picking (choices of one column per row) make the greatest common divisor of the picked values equal to 1, modulo 10⁹ + 7.

Constraints: 1 ≤ m, n ≤ 50, 1 ≤ mat[i][j] ≤ 50.""", coprows,
 [[[[1, 2], [3, 4]]], [[[2, 2], [2, 2]]], [[[1]]], [[[4, 6, 9]]], [[[2, 4], [6, 8], [3, 9]]]]
 + [[grid(ri(1, 10), ri(1, 10), 1, 50)] for _ in range(3)] + [[grid(50, 50, 1, 50)], [grid(50, 50, 2, 50)], [[[R.choice([6, 10, 15, 30]) for _ in range(50)] for _ in range(50)]]])

# ---------------- 3857 ----------------
def split1(n): return n * (n - 1) // 2
def split1_b(n):
    d = [0] * (n + 1)
    for x in range(2, n + 1): d[x] = min(a * (x - a) + d[a] + d[x - a] for a in range(1, x))
    return d[n]
check(split1, split1_b, lambda: [ri(1, 60)], 60)
P(3857, "minCost", [["n", "number"]], "number",
"""You start with a single number `n`. An operation picks a number `x ≥ 2` you currently have and replaces it with two positive integers `a` and `b` where `a + b = x`; it costs `a · b`. Return the minimum total cost to end up with only ones.

Constraints: 1 ≤ n ≤ 500.""", split1, [[3], [4], [1], [2], [5], [500], [137], [64]])

# ---------------- 418 ----------------
def screen(sentence, rows, cols):
    s = " ".join(sentence) + " "; L = len(s); st = 0
    for _ in range(rows):
        st += cols
        if s[st % L] == " ": st += 1
        else:
            while st > 0 and s[(st - 1) % L] != " ": st -= 1
    return st // L
def screen_b(sentence, rows, cols):
    if max(map(len, sentence)) > cols: return 0
    i = cnt = 0
    for _ in range(rows):
        c = 0
        while c + len(sentence[i]) <= cols:
            c += len(sentence[i]) + 1; i += 1
            if i == len(sentence): i = 0; cnt += 1
    return cnt
def g418(): return [[word(ri(1, 5), "abcdefgh") for _ in range(ri(1, 5))], ri(1, 20), ri(1, 15)]
check(screen, screen_b, g418, 300)
P(418, "wordsTyping", [["sentence", "string[]"], ["rows", "number"], ["cols", "number"]], "number",
"""A screen has `rows` lines of `cols` characters. You type the words of `sentence` in order, over and over, starting at the top-left. A word is never split across lines; if it does not fit in the rest of the current line it moves to the start of the next line. Two words on the same line are separated by exactly one space. Return how many times the whole sentence is typed completely.

Constraints: 1 ≤ sentence.length ≤ 100, 1 ≤ sentence[i].length ≤ 10 (lowercase letters), 1 ≤ rows, cols ≤ 2·10⁴.""", screen,
 [[["hi", "there"], 2, 8], [["x", "yz", "pqr"], 3, 6], [["go", "far", "now"], 4, 5], [["toolong"], 5, 3], [["a"], 1, 1], [["ab", "c"], 1, 4]]
 + [g418() for _ in range(3)]
 + [[[word(ri(1, 10), "abcde") for _ in range(100)], 20000, 20000], [[word(ri(1, 3), "ab") for _ in range(ri(1, 6))], 20000, 17], [["abcdefghij", "a"], 15000, 12]])

# ---------------- 466 ----------------
def reps(s1, n1, s2, n2):
    m = len(s2); nxt = [0] * m; cnt = [0] * m
    for j0 in range(m):
        j, c = j0, 0
        for ch in s1:
            if ch == s2[j]:
                j += 1
                if j == m: j = 0; c += 1
        nxt[j0], cnt[j0] = j, c
    seen = {}; total = 0; j = 0; i = 0
    while i < n1:
        if j in seen:
            pi, pt = seen[j]; per = i - pi; gain = total - pt
            loops = (n1 - i) // per; total += loops * gain; i += loops * per
            seen = {}
            if i >= n1: break
        seen[j] = (i, total); total += cnt[j]; j = nxt[j]; i += 1
    return total // n2
def reps_b(s1, n1, s2, n2):
    t = s1 * n1; j = c = 0
    for ch in t:
        if ch == s2[j]:
            j += 1
            if j == len(s2): j = 0; c += 1
    return c // n2
def g466(): return [word(ri(1, 8), "abc"), ri(1, 40), word(ri(1, 5), "abc"), ri(1, 5)]
check(reps, reps_b, g466, 400)
P(466, "getMaxRepetitions", [["s1", "string"], ["n1", "number"], ["s2", "string"], ["n2", "number"]], "number",
"""Let `[s, c]` denote the string `s` written `c` times in a row. Let `A = [s1, n1]` and `B = [s2, n2]`. Return the largest integer `m` such that `[B, m]` can be obtained from `A` by deleting some characters (that is, `[B, m]` is a subsequence of `A`).

Constraints: 1 ≤ s1.length, s2.length ≤ 100, lowercase letters, 1 ≤ n1, n2 ≤ 10⁶.""", reps,
 [["acb", 4, "ab", 2], ["acb", 1, "acb", 1], ["ab", 3, "c", 1], ["aaa", 3, "aa", 1], ["bacaba", 3, "abacab", 1]]
 + [g466() for _ in range(4)]
 + [[word(100, "abc"), 10**6, word(7, "abc"), 3], [word(100, "ab"), 999983, word(100, "ab"), 7], ["a" * 100, 10**6, "a", 10**6]])

# ---------------- 467 ----------------
def wrap(s):
    best = [0] * 26; run = 0
    for i, c in enumerate(s):
        if i and (ord(c) - ord(s[i - 1])) % 26 == 1: run += 1
        else: run = 1
        k = ord(c) - 97; best[k] = max(best[k], run)
    return sum(best)
def wrap_b(s):
    ok = set()
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            t = s[i:j]
            if all((ord(t[x + 1]) - ord(t[x])) % 26 == 1 for x in range(len(t) - 1)): ok.add(t)
    return len(ok)
check(wrap, wrap_b, lambda: [word(ri(1, 15), "xyzabc")], 300)
P(467, "findSubstringInWraproundString", [["s", "string"]], "number",
"""Imagine the infinite string `...xyzabcdefghijklmnopqrstuvwxyzabc...`, the alphabet repeated forever. Return how many distinct non-empty substrings of `s` also appear as substrings of that infinite string (each letter is followed by the next letter, with `z` followed by `a`).

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, lowercase letters.""", wrap,
 [["a"], ["cac"], ["zab"], ["abcabc"], ["zzzz"], ["abcdefghijklmnopqrstuvwxyzabcd"]] + [[word(ri(1, 300), "xyzab")] for _ in range(3)]
 + [["".join(chr(97 + i % 26) for i in range(15000))], [word(15000, "abcdefghijklmnopqrstuvwxyz")]])

# ---------------- 639 ----------------
def dec2(s):
    def one(c): return 9 if c == "*" else (0 if c == "0" else 1)
    def two(a, b):
        if a == "*" and b == "*": return 15
        if a == "*": return 2 if b <= "6" else 1
        if b == "*": return 9 if a == "1" else (6 if a == "2" else 0)
        return 1 if 10 <= int(a + b) <= 26 else 0
    p2, p1 = 1, one(s[0])
    for i in range(1, len(s)):
        p2, p1 = p1, (p1 * one(s[i]) + p2 * two(s[i - 1], s[i])) % MOD
    return p1
def dec2_b(s):
    def ways(t):
        d = [1] + [0] * len(t)
        for i in range(1, len(t) + 1):
            if t[i - 1] != "0": d[i] += d[i - 1]
            if i >= 2 and 10 <= int(t[i - 2:i]) <= 26: d[i] += d[i - 2]
        return d[-1]
    idx = [i for i, c in enumerate(s) if c == "*"]; tot = 0
    for rep in product("123456789", repeat=len(idx)):
        t = list(s)
        for i, c in zip(idx, rep): t[i] = c
        tot += ways("".join(t))
    return tot % MOD
check(dec2, dec2_b, lambda: [word(ri(1, 6), "0126789*")], 300)
P(639, "numDecodings", [["s", "string"]], "number",
"""Letters are encoded as numbers: `A` → 1, `B` → 2, ..., `Z` → 26. The string `s` holds digits and the wildcard `*`, which stands for any single digit from 1 to 9. Return how many letter strings could have produced `s`, counting every way of filling in the wildcards and every way of splitting the digits into codes 1..26 (a code never has a leading zero). Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, s consists of digits and `*`.""", dec2,
 [["*"], ["1*"], ["2*"], ["0"], ["**"], ["*0"], ["30"], ["*1*1*0"], ["2839"]] + [[word(ri(1, 60), "0123456789*")] for _ in range(3)]
 + [[word(15000, "12*")], [word(10000, "0123456789**")]])

# ---------------- 678 ----------------
def paren(s):
    lo = hi = 0
    for c in s:
        if c == "(": lo += 1; hi += 1
        elif c == ")": lo -= 1; hi -= 1
        else: lo -= 1; hi += 1
        if hi < 0: return False
        lo = max(lo, 0)
    return lo == 0
def paren_b(s):
    idx = [i for i, c in enumerate(s) if c == "*"]
    for rep in product(["(", ")", ""], repeat=len(idx)):
        t = list(s)
        for i, c in zip(idx, rep): t[i] = c
        b = 0; ok = True
        for c in "".join(t):
            b += 1 if c == "(" else -1
            if b < 0: ok = False; break
        if ok and b == 0: return True
    return False
check(paren, paren_b, lambda: [word(ri(1, 9), "()*")], 400)
P(678, "checkValidString", [["s", "string"]], "boolean",
"""`s` contains only `(`, `)` and `*`. Each `*` may be read as `(`, as `)`, or as nothing. Return whether some reading turns `s` into a balanced parenthesis string (every `(` matched by a later `)` and vice versa; the empty string is balanced).

Constraints: 1 ≤ s.length ≤ 100.""", paren,
 [["()"], ["(*)"], ["(*))"], [")("], ["*"], ["((*"], ["(((**"], ["*)("], ["(*()"]] + [[word(ri(1, 100), "()*")] for _ in range(5)])

# ---------------- 828 ----------------
def uniq(s):
    last = defaultdict(lambda: [-1, -1]); n = len(s); res = 0
    for i, c in enumerate(s):
        a, b = last[c]
        if b >= 0: res += (b - a) * (i - b)
        last[c] = [b, i]
    for c, (a, b) in last.items():
        if b >= 0: res += (b - a) * (n - b)
    return res
def uniq_b(s):
    return sum(sum(1 for v in Counter(s[i:j]).values() if v == 1) for i in range(len(s)) for j in range(i + 1, len(s) + 1))
check(uniq, uniq_b, lambda: [word(ri(1, 12), "ABCD")], 300)
P(828, "uniqueLetterString", [["s", "string"]], "number",
"""For a string `t`, let `u(t)` be the number of characters that occur exactly once in `t`. Return the sum of `u(t)` over every non-empty substring `t` of `s` (substrings at different positions are counted separately, even if equal).

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, uppercase letters.""", uniq,
 [["ABC"], ["ABA"], ["LEETCODE"], ["Z"], ["AAAA"]] + [[word(ri(1, 200), "ABCDE")] for _ in range(3)]
 + [[word(15000, "ABCDEFGHIJKLMNOPQRSTUVWXYZ")], [word(15000, "AB")]])

# ---------------- 940 ----------------
def dsub(s):
    end = [0] * 26
    for c in s: end[ord(c) - 97] = (sum(end) + 1) % MOD
    return sum(end) % MOD
def dsub_b(s):
    return len({"".join(s[i] for i in range(len(s)) if m >> i & 1) for m in range(1, 1 << len(s))})
check(dsub, dsub_b, lambda: [word(ri(1, 10), "abc")], 200)
P(940, "distinctSubseqII", [["s", "string"]], "number",
"""Return how many different non-empty strings can be formed by deleting zero or more characters of `s` (without reordering the rest), modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 2000, lowercase letters.""", dsub,
 [["abc"], ["aba"], ["aaa"], ["z"], ["abab"]] + [[word(ri(1, 100), "abcd")] for _ in range(3)] + [[word(2000, "abcdefghijklmnopqrstuvwxyz")], [word(2000, "ab")]])

# ---------------- 1062 ----------------
def lrs(s):
    n = len(s)
    def ok(L):
        seen = set()
        for i in range(n - L + 1):
            t = s[i:i + L]
            if t in seen: return True
            seen.add(t)
        return False
    lo, hi = 0, n - 1
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if ok(mid): lo = mid
        else: hi = mid - 1
    return lo
def lrs_b(s):
    n = len(s); b = 0
    for i in range(n):
        for j in range(i + 1, n):
            k = 0
            while j + k < n and s[i + k] == s[j + k]: k += 1
            b = max(b, k)
    return b
check(lrs, lrs_b, lambda: [word(ri(1, 14), "ab")], 300)
P(1062, "longestRepeatingSubstring", [["s", "string"]], "number",
"""Return the length of the longest substring that occurs at least twice in `s` (the occurrences may overlap). Return 0 if no substring occurs twice.

Constraints: 1 ≤ s.length ≤ 2000, lowercase letters.""", lrs,
 [["abcd"], ["abbaba"], ["aabcaabdaab"], ["a"], ["aaaaa"]] + [[word(ri(1, 200), "abc")] for _ in range(3)]
 + [[word(2000, "abcdefghijklmnopqrstuvwxyz")], [(lambda t: t + word(500, "xyz") + t)(word(700, "ab"))], ["a" * 2000]])

# ---------------- 1416 ----------------
def restore(s, k):
    n = len(s); d = [0] * (n + 1); d[n] = 1
    for i in range(n - 1, -1, -1):
        if s[i] == "0": continue
        v = 0; t = 0
        for j in range(i, n):
            v = v * 10 + ord(s[j]) - 48
            if v > k: break
            t += d[j + 1]
        d[i] = t % MOD
    return d[0]
def restore_b(s, k):
    @lru_cache(None)
    def f(i):
        if i == len(s): return 1
        if s[i] == "0": return 0
        return sum(f(j) for j in range(i + 1, len(s) + 1) if int(s[i:j]) <= k)
    return f(0) % MOD
check(restore, restore_b, lambda: [word(ri(1, 12), "0123459"), ri(1, 2000)], 300)
P(1416, "numberOfArrays", [["s", "string"], ["k", "number"]], "number",
"""A list of integers, each between 1 and `k` inclusive, was written down with no separators, giving the digit string `s`. None of the integers had leading zeros. Return how many lists could have produced `s`, modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of digits, 1 ≤ k ≤ 10⁹.""", restore,
 [["1000", 10000], ["1000", 10], ["1317", 2000], ["2020", 30], ["0", 5], ["9", 8], ["1234567891011", 10**9]]
 + [[word(ri(1, 40), "0123456789"), ri(1, 10**4)] for _ in range(3)]
 + [[word(10000, "123456789"), 10**9], [word(10000, "100"), 1000]])

# ---------------- 1531 ----------------
def rle(t):
    out = 0; i = 0
    while i < len(t):
        j = i
        while j < len(t) and t[j] == t[i]: j += 1
        out += 1 + (len(str(j - i)) if j - i > 1 else 0); i = j
    return out
def comp(s, k):
    n = len(s)
    def L(c): return 1 if c == 1 else (2 if c < 10 else (3 if c < 100 else 4))
    @lru_cache(None)
    def f(i, k):
        if n - i <= k: return 0
        best = f(i + 1, k - 1) if k else 10**9
        same = dl = 0
        for j in range(i, n):
            if s[j] == s[i]: same += 1
            else:
                dl += 1
                if dl > k: break
            best = min(best, L(same) + f(j + 1, k - dl))
        return best
    return f(0, k)
def comp_b(s, k):
    n = len(s); b = rle(s)
    for r in range(1, k + 1):
        for drop in combinations(range(n), r):
            ds = set(drop); b = min(b, rle("".join(s[i] for i in range(n) if i not in ds)))
    return b
check(comp, comp_b, lambda: (lambda w: [w, ri(0, len(w))])(word(ri(1, 9), "ab")), 300)
P(1531, "getLengthOfOptimalCompression", [["s", "string"], ["k", "number"]], "number",
"""Run-length encoding replaces each maximal block of equal characters by the character followed by the block length, except that blocks of length 1 are written as just the character (so `aaabcc` becomes `a3bc2`, and `a` repeated 12 times becomes `a12`). You may delete at most `k` characters from `s` first. Return the shortest possible length of the encoded string.

Constraints: 1 ≤ s.length ≤ 100, 0 ≤ k ≤ s.length, lowercase letters.""", comp,
 [["aaabcccd", 2], ["aabbaa", 2], ["aaaaaaaaaaa", 0], ["a", 1], ["abc", 0], ["ab" * 5 + "a" * 9, 4]]
 + [(lambda w: [w, ri(0, len(w))])(word(ri(1, 30), "abc")) for _ in range(3)]
 + [[word(100, "ab"), 30], ["a" * 100, 1], [word(100, "abc"), 50]])

# ---------------- 1668 ----------------
def maxrep(sequence, word_):
    k = 0
    while word_ * (k + 1) in sequence: k += 1
    return k
def maxrep_b(sequence, word_):
    return max([k for k in range(len(sequence) + 1) if word_ * k in sequence])
check(maxrep, maxrep_b, lambda: [word(ri(1, 15), "ab"), word(ri(1, 3), "ab")], 300)
P(1668, "maxRepeating", [["sequence", "string"], ["word", "string"]], "number",
"""Return the largest integer `k ≥ 0` such that `word` written `k` times in a row is a substring of `sequence`.

Constraints: 1 ≤ sequence.length, word.length ≤ 100, lowercase letters.""", maxrep,
 [["ababc", "ab"], ["ababc", "ba"], ["ababc", "ac"], ["a", "a"], ["aaaaaaaaabaaaaaaaaaaaaaaa", "aaa"], ["ab", "abab"]]
 + [[word(ri(1, 100), "ab"), word(ri(1, 3), "ab")] for _ in range(4)] + [["xy" * 50, "xy"]])

# ---------------- 1896 ----------------
def evalexp(e):
    st = [[None, None]]  # [value, pending op]
    def push(v):
        top = st[-1]
        if top[0] is None: top[0] = v
        else: top[0] = (top[0] & v) if top[1] == "&" else (top[0] | v)
    for c in e:
        if c == "(": st.append([None, None])
        elif c == ")": v = st.pop()[0]; push(v)
        elif c in "&|": st[-1][1] = c
        else: push(int(c))
    return st[0][0]
def flipcost(e):
    st = [[None, None]]
    def comb(a, b, op):
        if op == "&": return (min(a[0], b[0]), min(a[1] + b[1], min(a[1], b[1]) + 1))
        return (min(a[0] + b[0], min(a[0], b[0]) + 1), min(a[1], b[1]))
    def push(v):
        top = st[-1]
        top[0] = v if top[0] is None else comb(top[0], v, top[1])
    for c in e:
        if c == "(": st.append([None, None])
        elif c == ")": v = st.pop()[0]; push(v)
        elif c in "&|": st[-1][1] = c
        else: push((0, 1) if c == "0" else (1, 0))
    return max(st[0][0])
def flipcost_b(e):
    pos = [i for i, c in enumerate(e) if c in "01&|"]; base = evalexp(e)
    FL = {"0": "1", "1": "0", "&": "|", "|": "&"}
    for r in range(1, len(pos) + 1):
        for sub in combinations(pos, r):
            t = list(e)
            for i in sub: t[i] = FL[t[i]]
            if evalexp("".join(t)) != base: return r
def mkexp(budget, depth=0):
    parts = []
    for i in range(ri(1, 4)):
        if i: parts.append(R.choice("&|"))
        if depth < 3 and budget > 3 and R.random() < .35: parts.append("(" + mkexp(budget // 2, depth + 1) + ")")
        else: parts.append(R.choice("01"))
    return "".join(parts)
def bigexp(n):
    parts = []
    while sum(map(len, parts)) < n:
        if parts: parts.append(R.choice("&|"))
        parts.append("(" + mkexp(20) + ")" if R.random() < .3 else R.choice("01"))
    return "".join(parts)
check(flipcost, flipcost_b, lambda: [mkexp(8)], 300)
P(1896, "minOperationsToFlip", [["expression", "string"]], "number",
"""`expression` is a valid boolean expression built from `1`, `0`, `&` (AND), `|` (OR), `(` and `)`. Parentheses are evaluated first; otherwise `&` and `|` have equal precedence and are applied from left to right. One operation turns a `1` into `0`, a `0` into `1`, a `&` into `|`, or a `|` into `&`. Return the fewest operations that change the value of the whole expression.

Constraints: 1 ≤ expression.length ≤ 10⁴; the expression is valid and has no empty parentheses.""", flipcost,
 [["1&(0|1)"], ["(0&0)&(0&0&0)"], ["(0|(1|0&1))"], ["1"], ["0|0"], ["1|1|1"], ["((1))&0"]]
 + [[mkexp(30)] for _ in range(3)] + [[bigexp(10000)], [bigexp(5000)]])

# ---------------- 1977 ----------------
def seps(num):
    n = len(num)
    if num[0] == "0": return 0
    lcp = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n - 1, -1, -1):
        li, li1 = lcp[i], lcp[i + 1]
        for j in range(n - 1, i, -1):
            if num[i] == num[j]: li[j] = li1[j + 1] + 1
    # f[i][j]: ways for num[:j] whose last number is num[i:j]; S[i][p] = sum_{q<p} f[q][i]
    f = [[0] * (n + 1) for _ in range(n + 1)]
    S = [[0] * (n + 2) for _ in range(n + 1)]
    for j in range(1, n + 1): f[0][j] = 1
    for i in range(1, n):
        row = S[i]
        for p in range(i): row[p + 1] = (row[p] + f[p][i]) % MOD
        if num[i] == "0": continue
        fi = f[i]
        for j in range(i + 1, n + 1):
            ln = j - i; lo = max(0, i - ln + 1)
            v = row[i] - row[lo]
            p = i - ln
            if p >= 0:
                l = lcp[p][i]
                if l >= ln or num[p + l] < num[i + l]: v += f[p][i]
            fi[j] = v % MOD
    return sum(f[i][n] for i in range(n)) % MOD
def seps_b(num):
    @lru_cache(None)
    def g(i, prev):
        if i == len(num): return 1
        if num[i] == "0": return 0
        return sum(g(j, int(num[i:j])) for j in range(i + 1, len(num) + 1) if int(num[i:j]) >= prev)
    return g(0, 0) % MOD
check(seps, seps_b, lambda: [word(ri(1, 12), "0123")], 300)
P(1977, "numberOfCombinations", [["num", "string"]], "number",
"""A list of positive integers in non-decreasing order, none with leading zeros, was written down without separators, giving the digit string `num`. Return how many such lists could have produced `num`, modulo 10⁹ + 7.

Constraints: 1 ≤ num.length ≤ 400, num consists of digits.""", seps,
 [["327"], ["094"], ["1111"], ["0"], ["9"], ["10"], ["9999999999"]] + [[word(ri(1, 50), "0123")] for _ in range(3)]
 + [["1" * 400], [word(400, "123456789")], [word(400, "01")]])

# ---------------- 1987 ----------------
def goodsub(b):
    e0 = e1 = 0; z = 0
    for c in b:
        if c == "1": e1 = (e0 + e1 + 1) % MOD
        else: e0 = (e0 + e1) % MOD; z = 1
    return (e0 + e1 + z) % MOD
def goodsub_b(b):
    ss = {"".join(b[i] for i in range(len(b)) if m >> i & 1) for m in range(1, 1 << len(b))}
    return sum(1 for t in ss if t == "0" or t[0] == "1")
check(goodsub, goodsub_b, lambda: [word(ri(1, 12), "01")], 300)
P(1987, "numberOfUniqueGoodSubsequences", [["binary", "string"]], "number",
"""A subsequence of `binary` is good if it is non-empty and has no leading zeros (the single string `0` counts as good). Return how many different good strings can be obtained as subsequences of `binary`, modulo 10⁹ + 7.

Constraints: 1 ≤ binary.length ≤ 1.5·10⁴, binary consists of `0` and `1`.""", goodsub,
 [["001"], ["11"], ["101"], ["0"], ["0000"], ["1"]] + [[word(ri(1, 60), "01")] for _ in range(3)] + [[word(15000, "01")], ["1" * 15000]])

# ---------------- 2060 ----------------
def enc(s1, s2):
    n1, n2 = len(s1), len(s2)
    @lru_cache(None)
    def f(i, j, d):
        if i == n1 and j == n2: return d == 0
        if i < n1 and s1[i].isdigit():
            v = 0; k = i
            while k < n1 and s1[k].isdigit():
                v = v * 10 + int(s1[k]); k += 1
                if f(k, j, d + v): return True
            return False
        if j < n2 and s2[j].isdigit():
            v = 0; k = j
            while k < n2 and s2[k].isdigit():
                v = v * 10 + int(s2[k]); k += 1
                if f(i, k, d - v): return True
            return False
        if d > 0: return j < n2 and f(i, j + 1, d - 1)
        if d < 0: return i < n1 and f(i + 1, j, d + 1)
        return i < n1 and j < n2 and s1[i] == s2[j] and f(i + 1, j + 1, 0)
    return f(0, 0, 0)
def pats(s):
    toks = re.findall(r"[a-z]|[0-9]+", s); res = [[]]
    for t in toks:
        if t.isalpha(): res = [r + [t] for r in res]; continue
        opts = []
        for cuts in product([0, 1], repeat=len(t) - 1):
            nums = []; cur = t[0]
            for c, ch in zip(cuts, t[1:]):
                if c: nums.append(int(cur)); cur = ch
                else: cur += ch
            nums.append(int(cur)); opts.append(sum(nums))
        res = [r + ["?"] * o for r in res for o in set(opts)]
    return res
def enc_b(s1, s2):
    for a in pats(s1):
        for b in pats(s2):
            if len(a) == len(b) and all(x == y or x == "?" or y == "?" for x, y in zip(a, b)): return True
    return False
def genc(n):
    out = []; i = 0
    while len("".join(out)) < n:
        if R.random() < .3 and (not out or not out[-1].isdigit()): out.append(word(ri(1, 3), "123456789"))
        else: out.append(word(1, "ab"))
    return "".join(out)
check(enc, enc_b, lambda: [genc(ri(1, 6)), genc(ri(1, 6))], 400)
P(2060, "possiblyEquals", [["s1", "string"], ["s2", "string"]], "boolean",
"""A lowercase string is encoded like this: split it into consecutive non-empty pieces, then replace any chosen pieces by their lengths written in decimal, and join everything back together. For example, `abcdefghijklmnop` split as `ab|cdefghijklmn|o|p` and with the second and third pieces replaced becomes `ab121p`.

Given two encoded strings `s1` and `s2`, return whether some single original string could have been encoded into both.

Constraints: 1 ≤ s1.length, s2.length ≤ 40; they contain lowercase letters and digits 1-9, with at most 3 digits in a row.""", enc,
 [["internationalization", "i18n"], ["l123e", "44"], ["a5b", "c5b"], ["a", "1"], ["112s", "g841"], ["ab", "a1b"], ["99a", "b9"]]
 + [[genc(ri(1, 10)), genc(ri(1, 10))] for _ in range(4)]
 + [["a" + "9" * 3 + "b" * 30, "a" + "333" + "b" * 30], [genc(38), genc(38)], ["abcdefghijklmnopqrstuvwxyzabcdefghijklmn", "40"]])

# ---------------- 2063 ----------------
def vow(word_):
    n = len(word_); return sum((i + 1) * (n - i) for i, c in enumerate(word_) if c in "aeiou")
def vow_b(word_):
    return sum(sum(c in "aeiou" for c in word_[i:j]) for i in range(len(word_)) for j in range(i + 1, len(word_) + 1))
check(vow, vow_b, lambda: [word(ri(1, 12), "abeiz")], 200)
P(2063, "countVowels", [["word", "string"]], "number",
"""For every non-empty substring of `word`, count its vowels (`a`, `e`, `i`, `o`, `u`). Return the total over all substrings (substrings at different positions count separately).

Constraints: 1 ≤ word.length ≤ 1.5·10⁴, lowercase letters.""", vow,
 [["aba"], ["abc"], ["ltcd"], ["a"], ["aeiou"]] + [[word(ri(1, 300), "abcdeiou")] for _ in range(3)] + [["a" * 15000], [word(15000, "aeioubcdxyz")]])

dump(__file__)

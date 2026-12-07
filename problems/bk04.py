from pk import *

# ---------------- 17 Letter Combinations of a Phone Number ----------------
KEYS = {"2": "abc", "3": "def", "4": "ghi", "5": "jkl", "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz"}
def letters(digits):
    if not digits: return []
    res = []
    def go(i, cur):
        if i == len(digits): res.append(cur); return
        for ch in KEYS[digits[i]]: go(i + 1, cur + ch)
    go(0, "")
    return res
def letters_b(digits):
    if not digits: return []
    return sorted("".join(p) for p in product(*[KEYS[d] for d in digits]))
check(lambda d: sorted(letters(d)), letters_b, lambda: [word(ri(0, 4), "23456789")])
P(17, "letterCombinations", [["digits", "string"]], "string[]",
"""On a phone keypad, each digit from 2 to 9 stands for some letters: 2 → `abc`, 3 → `def`, 4 → `ghi`, 5 → `jkl`, 6 → `mno`, 7 → `pqrs`, 8 → `tuv`, 9 → `wxyz`.

Given a string `digits`, return every string you can get by replacing each digit with one of its letters, in any order. If `digits` is empty, return an empty list.

Constraints: 0 ≤ digits.length ≤ 4, each character is a digit from 2 to 9.""", letters,
 [["23"], [""], ["7"], ["79"], ["2222"], ["9999"], ["5"]] + [[word(ri(2, 4), "23456789")] for _ in range(4)],
 cmp="sorted")

# ---------------- 89 Gray Code ----------------
def gray(n):
    return [i ^ (i >> 1) for i in range(1 << n)]
def gray_b(n):
    g = [0, 1]
    for b in range(1, n): g = g + [x | (1 << b) for x in reversed(g)]
    return g
check(gray, gray_b, lambda: [ri(1, 10)], 30)
P(89, "grayCode", [["n", "number"]], "number[]",
"""An `n`-bit Gray code is an ordering of all `2ⁿ` integers from 0 to `2ⁿ − 1` that starts at 0 and in which every two neighbours (including the last and the first) differ in exactly one bit.

Many such orderings exist; return the **reflected** Gray code, built like this: for `n = 1` it is `[0, 1]`; for larger `n`, take the code for `n − 1`, then append the same list in reverse order with bit `n − 1` (value `2ⁿ⁻¹`) added to every element.

Constraints: 1 ≤ n ≤ 10.""", gray,
 [[2], [1], [3]] + [[n] for n in range(4, 11)])

# ---------------- 1238 Circular Permutation in Binary Representation ----------------
def circ(n, start):
    # position of start in the reflected Gray code = inverse Gray transform
    idx, x = 0, start
    while x: idx ^= x; x >>= 1
    m = 1 << n
    return [((idx + i) % m) ^ (((idx + i) % m) >> 1) for i in range(m)]
def circ_b(n, start):
    g = gray_b(n); p = g.index(start)
    return g[p:] + g[:p]
check(circ, circ_b, lambda: (lambda n: [n, ri(0, (1 << n) - 1)])(ri(1, 8)), 100)
P(1238, "circularPermutation", [["n", "number"], ["start", "number"]], "number[]",
"""Given `n` and `start`, return an ordering of all integers from 0 to `2ⁿ − 1` that begins with `start` and in which every two neighbours, including the last and the first, differ in exactly one bit.

Many orderings work, so return this one: take the reflected Gray code of `n` bits (for `n = 1` it is `[0, 1]`; for larger `n`, the code for `n − 1` followed by the same list reversed with `2ⁿ⁻¹` added to every element) and rotate it so that it starts at `start`, keeping the cyclic order.

Constraints: 1 ≤ n ≤ 10, 0 ≤ start < 2ⁿ.""", circ,
 [[2, 3], [3, 2], [1, 1], [1, 0], [3, 0], [4, 15], [5, 17], [6, 40], [8, 200], [10, 0], [10, 777]])

# ---------------- 967 Numbers With Same Consecutive Differences ----------------
def samediff(n, k):
    res = []
    def go(num, last, left):
        if left == 0: res.append(num); return
        for d in {last - k, last + k}:
            if 0 <= d <= 9: go(num * 10 + d, d, left - 1)
    for s in range(1, 10): go(s, s, n - 1)
    return res
def samediff_b(n, k):
    out = []
    for x in range(10 ** (n - 1), 10 ** n):
        s = str(x)
        if all(abs(int(s[i]) - int(s[i + 1])) == k for i in range(n - 1)): out.append(x)
    return out
check(lambda n, k: sorted(samediff(n, k)), samediff_b, lambda: [ri(2, 5), ri(0, 9)], 100)
P(967, "numsSameConsecDiff", [["n", "number"], ["k", "number"]], "number[]",
"""Return every `n`-digit non-negative integer with no leading zero in which every two adjacent digits differ by exactly `k` (in absolute value). The order of the list does not matter.

Constraints: 2 ≤ n ≤ 8, 0 ≤ k ≤ 9.""", samediff,
 [[3, 7], [2, 1], [2, 0], [3, 9], [4, 5], [8, 0], [5, 2], [6, 3], [7, 1], [8, 4], [8, 8]],
 cmp="sorted")

# ---------------- 1215 Stepping Numbers ----------------
def stepping(low, high):
    res = [0] if low == 0 else []
    q = deque(range(1, 10))
    while q:
        x = q.popleft()
        if x > high: continue
        if x >= low: res.append(x)
        d = x % 10
        for nd in (d - 1, d + 1):
            if 0 <= nd <= 9: q.append(x * 10 + nd)
    return sorted(res)
def stepping_b(low, high):
    return [x for x in range(low, high + 1) if all(abs(int(a) - int(b)) == 1 for a, b in zip(str(x), str(x)[1:]))]
check(stepping, stepping_b, lambda: (lambda a, b: [min(a, b), max(a, b)])(ri(0, 3000), ri(0, 3000)), 100)
P(1215, "countSteppingNumbers", [["low", "number"], ["high", "number"]], "number[]",
"""A stepping number is a non-negative integer in which every two adjacent digits differ by exactly 1 (every one-digit number, including 0, is a stepping number). Return all stepping numbers in the range `[low, high]`, in increasing order.

Constraints: 0 ≤ low ≤ high ≤ 2·10⁹, and the answer has at most 300 numbers.""", stepping,
 [[0, 21], [10, 15], [5, 5], [0, 0], [100, 110], [11, 19], [1000, 9000], [98765, 123456],
  [10 ** 8, 13 * 10 ** 7], [1987654321, 2000000000], [0, 3000], [123456789, 123456789]])

# ---------------- 1415 k-th happy string ----------------
def happy(n, k):
    total = 3 << (n - 1)
    if k > total: return ""
    k -= 1; res = []
    block = total // 3
    first = k // block; res.append("abc"[first]); k %= block
    for i in range(1, n):
        block //= 2
        opts = [c for c in "abc" if c != res[-1]]
        res.append(opts[k // block]); k %= block
    return "".join(res)
def happy_b(n, k):
    a = ["".join(p) for p in product("abc", repeat=n) if all(p[i] != p[i + 1] for i in range(n - 1))]
    return a[k - 1] if k <= len(a) else ""
check(happy, happy_b, lambda: [ri(1, 7), ri(1, 100)])
P(1415, "getHappyString", [["n", "number"], ["k", "number"]], "string",
"""A happy string uses only the letters `a`, `b` and `c`, and no two adjacent letters are equal. List all happy strings of length `n` in lexicographic order. Return the `k`-th one (counting from 1), or an empty string if there are fewer than `k`.

Constraints: 1 ≤ n ≤ 10, 1 ≤ k ≤ 100.""", happy,
 [[1, 3], [1, 4], [3, 9], [2, 7], [10, 100], [10, 1], [6, 96], [6, 97], [4, 24], [4, 25], [8, 55]])

# ---------------- 3211 Binary strings without adjacent zeros ----------------
def noadj(n):
    res = []
    def go(s):
        if len(s) == n: res.append(s); return
        go(s + "1")
        if not s or s[-1] == "1": go(s + "0")
    go("")
    return res
def noadj_b(n):
    return sorted(s for s in ("".join(p) for p in product("01", repeat=n)) if "00" not in s)
check(lambda n: sorted(noadj(n)), noadj_b, lambda: [ri(1, 10)], 30)
P(3211, "validStrings", [["n", "number"]], "string[]",
"""Return every binary string of length `n` that never has two `0`s next to each other (every window of two characters contains at least one `1`). The order of the list does not matter.

Constraints: 1 ≤ n ≤ 12.""", noadj,
 [[3], [1], [2], [4], [5], [7], [9], [11], [12]], cmp="sorted")

# ---------------- 1980 Find Unique Binary String ----------------
def unique_bin(nums):
    n = len(nums)
    pre = Counter(x[:i] for x in nums for i in range(n + 1))
    def go2(s):
        if pre[s] >= (1 << (n - len(s))): return None  # subtree full
        if len(s) == n: return s
        return go2(s + "0") or go2(s + "1")
    return go2("")
def unique_bin_b(nums):
    n = len(nums); have = set(nums)
    for p in product("01", repeat=n):
        s = "".join(p)
        if s not in have: return s
def gen_ub(n):
    return ["".join(p) for p in R.sample(list(product("01", repeat=n)), n)] if n <= 12 else \
        list({format(R.getrandbits(n), "0%db" % n) for _ in range(n)})
def gen_low(n):  # the n smallest strings, shuffled, maybe one removed and replaced
    a = [format(i, "0%db" % n) for i in range(n)]
    R.shuffle(a); return a
check(unique_bin, unique_bin_b, lambda: [gen_ub(ri(1, 8))])
check(unique_bin, unique_bin_b, lambda: [gen_low(ri(1, 8))])
_c1980 = [[["01", "10"]], [["00", "01"]], [["111", "011", "001"]], [["0"]], [["1"]]] + \
    [[gen_low(n)] for n in (5, 16)] + [[gen_ub(n)] for n in (6, 10, 16)]
for c in _c1980: assert len(set(c[0])) == len(c[0])
P(1980, "findDifferentBinaryString", [["nums", "string[]"]], "string",
"""You are given `n` distinct binary strings, each of length `n`. Return the lexicographically smallest binary string of length `n` that is not in `nums`.

Constraints: 1 ≤ n ≤ 16, nums[i].length = n, all strings are distinct and contain only `0` and `1`.""", unique_bin,
 _c1980)

# ---------------- 2375 Construct Smallest Number From DI String ----------------
def di(pattern):
    res, st = [], []
    for i in range(len(pattern) + 1):
        st.append(str(i + 1))
        if i == len(pattern) or pattern[i] == "I":
            while st: res.append(st.pop())
    return "".join(res)
def di_b(pattern):
    n = len(pattern)
    for p in permutations(range(1, 10), n + 1):
        if all((p[i] < p[i + 1]) == (pattern[i] == "I") for i in range(n)): return "".join(map(str, p))
check(di, di_b, lambda: [word(ri(1, 5), "ID")])
P(2375, "smallestNumber", [["pattern", "string"]], "string",
"""You are given a string `pattern` of `I`s and `D`s with length `n`. Build a string `num` of length `n + 1` from the digits 1 to 9, using each digit at most once, such that `num[i] < num[i + 1]` when `pattern[i]` is `I` and `num[i] > num[i + 1]` when it is `D`. Return the smallest such `num` (as a number, which here is the same as lexicographically).

Constraints: 1 ≤ pattern.length ≤ 8, pattern contains only `I` and `D`.""", di,
 [["IIIDIDDD"], ["DDD"], ["I"], ["D"], ["IIIIIIII"], ["DDDDDDDD"], ["IDIDIDID"], ["DIDIDIDI"]] +
 [[word(ri(2, 8), "ID")] for _ in range(4)])

# ---------------- 1087 Brace Expansion ----------------
def brace1(s):
    groups, i = [], 0
    while i < len(s):
        if s[i] == "{":
            j = s.index("}", i); groups.append(sorted(s[i + 1:j].split(","))); i = j + 1
        else: groups.append([s[i]]); i += 1
    res = []
    def go(k, cur):
        if k == len(groups): res.append(cur); return
        for c in groups[k]: go(k + 1, cur + c)
    go(0, "")
    return res
def brace1_b(s):
    parts = re.split(r"[{}]", s)
    opts = [p.split(",") if idx % 2 else list(p) for idx, p in enumerate(parts)]
    flat = []
    for idx, o in enumerate(opts):
        if idx % 2: flat.append(o)
        else: flat.extend([[c] for c in o])
    return sorted(set("".join(p) for p in product(*flat)))
def gen_b1(groups, lit=3):
    out = []
    for _ in range(groups):
        if R.random() < .5: out.append(word(ri(1, lit), "abcdefghijklmnopqrstuvwxyz"))
        out.append("{" + ",".join(R.sample("abcdefghijklmnopqrstuvwxyz", ri(1, 4))) + "}")
    if R.random() < .5: out.append(word(ri(1, lit), "xyz"))
    return "".join(out)
check(brace1, brace1_b, lambda: [gen_b1(ri(0, 3))])
P(1087, "expand", [["s", "string"]], "string[]",
"""A string `s` describes a set of words. Each position of a word is either a single lowercase letter, or a group in braces such as `{a,b,c}` that offers a choice of one letter for that position. Groups are never nested and the letters inside one group are distinct.

Return all words described by `s`, in lexicographic order.

Constraints: 1 ≤ s.length ≤ 40, each group has 1 to 5 distinct letters, the answer has at most 400 words.""", brace1,
 [["{a,b}c{d,e}f"], ["abcd"], ["{z,y,x}"], ["{a}"], ["q{c,b,a}{z,y}w"], ["{a,b,c,d,e}{a,b,c,d,e}{x,y}"],
  ["{p,q}{r,s}{t,u}{v,w}{x,y}{a,b}"], ["hello{m,n}world{o,p,q}end"]] + [[gen_b1(ri(1, 4))] for _ in range(4)])

# ---------------- 1096 Brace Expansion II ----------------
def brace2(expression):
    stack, res, cur = [], [], {""}
    for c in expression:
        if c == "{":
            stack.append((res, cur)); res, cur = [], {""}
        elif c == "}":
            res.append(cur); inner = set().union(*res)
            res, cur = stack.pop()
            cur = {a + b for a in cur for b in inner}
        elif c == ",":
            res.append(cur); cur = {""}
        else:
            cur = {a + c for a in cur}
    res.append(cur)
    return sorted(set().union(*res))
def brace2_b(expression):
    pos = [0]
    def expr():  # concatenation of terms
        out = {""}
        while pos[0] < len(expression) and expression[pos[0]] not in ",}":
            t = term(); out = {a + b for a in out for b in t}
        return out
    def term():
        c = expression[pos[0]]
        if c == "{":
            pos[0] += 1; out = expr()
            while expression[pos[0]] == ",":
                pos[0] += 1; out = out | expr()
            pos[0] += 1; return out
        pos[0] += 1; return {c}
    return sorted(expr())
def gen_b2(depth, width=3):
    def g(d):
        parts = []
        for _ in range(ri(1, width)):
            if d > 0 and R.random() < .5:
                parts.append("{" + ",".join(g(d - 1) for _ in range(ri(2, 3))) + "}")
            else: parts.append(R.choice("abcd"))
        return "".join(parts)
    return g(depth)
def gen_b2_ok(depth, width=3, lim=60, maxw=300, minw=1):
    while True:
        e = gen_b2(depth, width)
        if len(e) <= lim and minw <= len(brace2_b(e)) <= maxw: return e
check(brace2, brace2_b, lambda: [gen_b2_ok(ri(0, 3))])
P(1096, "braceExpansionII", [["expression", "string"]], "string[]",
"""An expression describes a set of lowercase words, by these rules:

- A single letter `x` describes the set `{"x"}`.
- `{e1,e2,...,ek}` (two or more expressions separated by commas, in braces) describes the union of the sets of `e1`, ..., `ek`.
- Writing expressions next to each other, `e1e2`, describes every word `a + b` with `a` from the set of `e1` and `b` from the set of `e2` (and likewise for three or more).

Given a valid expression, return its set of words as a list of distinct strings in lexicographic order.

Constraints: 1 ≤ expression.length ≤ 60, it contains only `{`, `}`, `,` and lowercase letters, it is valid by the rules above, and the answer has at most 300 words.""", brace2,
 [["{a,b}{c,{d,e}}"], ["{{a,z},a{b,c},{ab,z}}"], ["x"], ["abc"], ["{a,a,a}"], ["{a,b}{a,b}{a,b}"],
  ["a{b,c{d,e}f}g"], ["{{a,b},{b,c}}{x,{y,{z}}}"]] + [[gen_b2_ok(3, 4, 60, 300, 20)] for _ in range(4)])

# ---------------- 1088 Confusing Number II ----------------
ROT = {0: 0, 1: 1, 6: 9, 8: 8, 9: 6}
def confusing(n):
    cnt = 0
    def go(x, rx, p):  # x built so far, rx = its rotation, p = 10^len(x)
        nonlocal cnt
        if x > n: return
        if x != rx: cnt += 1
        for d in (0, 1, 6, 8, 9):
            if x == 0 and d == 0: continue
            y = x * 10 + d
            if y > n: break
            go(y, ROT[d] * p + rx, p * 10)
    go(0, 0, 1)
    return cnt
def confusing_b(n):
    c = 0
    for x in range(1, n + 1):
        s = str(x)
        if all(ch in "01689" for ch in s):
            r = int("".join(str(ROT[int(ch)]) for ch in reversed(s)))
            if r != x: c += 1
    return c
check(confusing, confusing_b, lambda: [ri(1, 3000)], 60)
assert confusing(20) == 6 and confusing(100) == 19
P(1088, "confusingNumberII", [["n", "number"]], "number",
"""Rotating a digit by 180° turns 0, 1 and 8 into themselves, 6 into 9 and 9 into 6; the digits 2, 3, 4, 5 and 7 become invalid. A number is confusing if all its digits stay valid after rotating the whole number by 180° (reverse the digits and rotate each one), and the result, read as a number with leading zeros ignored, is different from the original.

Return how many confusing numbers lie in the range `[1, n]`.

Constraints: 1 ≤ n ≤ 10⁷.""", confusing,
 [[20], [100], [1], [6], [9], [10], [1000], [68986], [999999], [10 ** 6], [10 ** 7]])

# ---------------- 3646 Next Special Palindrome Number ----------------
def _all_special(maxlen=16):
    out = []
    for mask in range(1, 1 << 9):
        ds = [d for d in range(1, 10) if mask >> (d - 1) & 1]
        if sum(ds) > maxlen or sum(d % 2 for d in ds) > 1: continue
        mid = "".join(str(d) for d in ds if d % 2)
        half = []
        for d in ds: half += [str(d)] * (d // 2)
        def perms(cnt, left, cur):
            if left == 0:
                s = "".join(cur); out.append(int(s + mid + s[::-1])); return
            for c in sorted(cnt):
                if cnt[c]:
                    cnt[c] -= 1; cur.append(c); perms(cnt, left - 1, cur); cur.pop(); cnt[c] += 1
        perms(Counter(half), len(half), [])
    return sorted(out)
SPECIAL = _all_special()
def special(n):
    return SPECIAL[bisect.bisect_right(SPECIAL, n)]
def special_b(n):
    x = n + 1
    while True:
        s = str(x)
        if s == s[::-1] and all(s.count(c) == int(c) for c in set(s)): return x
        x += 1
check(special, special_b, lambda: [ri(0, 45000)], 40)
P(3646, "specialPalindrome", [["n", "number"]], "number",
"""Call a positive integer special if it is a palindrome and every digit `d` that appears in it appears exactly `d` times (so 0 can never appear). For example 4444, 212 and 23332 are special.

Return the smallest special integer strictly greater than `n`.

Constraints: 0 ≤ n ≤ 10¹⁵.""", special,
 [[2], [33], [4444], [0], [1], [22], [5000], [10 ** 6], [123456789], [10 ** 12], [999999999999999], [10 ** 15]])

# ---------------- 3348 Smallest Divisible Digit Product II ----------------
def _exp(d):
    v = []
    for p in (2, 3, 5, 7):
        e = 0
        while d % p == 0: d //= p; e += 1
        v.append(e)
    return tuple(v)
DIG = {d: _exp(d) for d in range(1, 10)}
@lru_cache(None)
def _best23(a, b):
    """smallest (length, sorted digit string) of digits from {2,3,4,6,8,9} whose product has 2^a 3^b"""
    if a <= 0 and b <= 0: return (0, "")
    best = None
    for d in (2, 3, 4, 6, 8, 9):
        e = DIG[d]
        if (e[0] and a > 0) or (e[1] and b > 0):
            l, s = _best23(max(0, a - e[0]), max(0, b - e[1]))
            cand = (l + 1, "".join(sorted(s + str(d))))
            if best is None or cand < best: best = cand
    return best
def _suffix(need):
    a, b, c, d = need
    l, s = _best23(a, b)
    return "".join(sorted(s + "5" * c + "7" * d))
def smallest_div(num, t):
    need = []
    for p in (2, 3, 5, 7):
        e = 0
        while t % p == 0: t //= p; e += 1
        need.append(e)
    if t != 1: return "-1"
    n = len(num); z = num.find("0")
    if z < 0: z = n
    pre = [tuple(need)]
    for i in range(z):
        e = DIG[int(num[i])]
        pre.append(tuple(max(0, pre[-1][j] - e[j]) for j in range(4)))
    if z == n and pre[n] == (0, 0, 0, 0): return num
    for i in range(min(z, n - 1), -1, -1):
        for dg in range(int(num[i]) + 1, 10):
            e = DIG[dg]
            rem = tuple(max(0, pre[i][j] - e[j]) for j in range(4))
            suf = _suffix(rem)
            if len(suf) <= n - i - 1:
                return num[:i] + str(dg) + "1" * (n - i - 1 - len(suf)) + suf
    suf = _suffix(tuple(need))
    return "1" * max(0, n + 1 - len(suf)) + suf
def smallest_div_b(num, t):
    x = int(num)
    while True:
        s = str(x)
        if "0" not in s and reduce(lambda a, c: a * int(c), s, 1) % t == 0: return s
        x += 1
        if x > 10 ** 7: return "-1"
def gen_sd():
    t = R.choice([ri(1, 60), 2 ** ri(0, 6) * 3 ** ri(0, 3) * 5 ** ri(0, 1) * 7 ** ri(0, 1)])
    num = str(ri(1, 10 ** ri(1, 4)))
    if R.random() < .3: num = num[0] + "0" * (len(num) - 1)
    return [num, t]
def _smooth(t):
    for p in (2, 3, 5, 7):
        while t % p == 0: t //= p
    return t == 1
check(smallest_div, smallest_div_b, lambda: (lambda a: a if _smooth(a[1]) else [a[0], 1])(gen_sd()), 300)
assert smallest_div("1234", 11) == "-1" and smallest_div("10", 2) == "12" and smallest_div("1", 7 ** 2) == "77"
_big = "1" * 300 + "0" + "9" * 299
P(3348, "smallestNumber", [["num", "string"], ["t", "number"]], "string",
"""A positive integer is zero-free if none of its digits is 0. You are given a positive integer as a decimal string `num` (no leading zeros) and an integer `t`. Return, as a string, the smallest zero-free integer that is greater than or equal to `num` and whose product of digits is divisible by `t`. If there is no such integer, return `"-1"`.

Constraints: 2 ≤ num.length ≤ 600, num has no leading zeros, 1 ≤ t ≤ 10¹⁴.""", smallest_div,
 [["1234", 256], ["12355", 50], ["11111", 26], ["10", 2], ["99", 1], ["2000", 7 ** 3], ["999", 10 ** 14],
  ["25", 100000000000000], [_big, 2 ** 20 * 3 ** 10 * 5 ** 2 * 7], ["9" * 600, 97],
  ["1" * 400 + "0" * 200, 6 ** 15], [str(ri(10 ** 500, 10 ** 501)), 2 ** 30 * 7 ** 3], ["987654321" * 30, 3 ** 25]])

# ---------------- 2014 Longest Subsequence Repeated k Times ----------------
def _issub(p, s):
    it = iter(s)
    return all(c in it for c in p)
def longest_rep(s, k):
    cnt = Counter(s)
    chars = sorted((c for c in cnt if cnt[c] >= k), reverse=True)
    best, level = "", [""]
    while level:
        nxt = []
        for cur in level:
            for c in chars:
                cand = cur + c
                if _issub(cand * k, s): nxt.append(cand)
        if nxt: best = nxt[0]
        level = nxt
    return best
def longest_rep_b(s, k):
    n = len(s); seen = set()
    for m in range(1 << n):
        sub = "".join(s[i] for i in range(n) if m >> i & 1)
        if len(sub) * k <= n: seen.add(sub)
    best = ""
    for sub in seen:
        if _issub(sub * k, s) and (len(sub), sub) > (len(best), best): best = sub
    return best
check(longest_rep, longest_rep_b, lambda: (lambda k: [word(ri(2, 13), "abc"), k])(ri(2, 4)))
def gen_rep(pat, k, noise, abc="abcdefghijklmnopqrstuvwxyz"):
    s = list(pat * k)
    for _ in range(noise): s.insert(ri(0, len(s)), R.choice(abc))
    return "".join(s)
P(2014, "longestSubsequenceRepeatedK", [["s", "string"], ["k", "number"]], "string",
"""Given a string `s` and an integer `k`, find the longest string `seq` such that `seq` repeated `k` times (`seq + seq + ... + seq`) is a subsequence of `s`. If several have the same greatest length, return the lexicographically largest one. If none is non-empty, return an empty string.

Constraints: 2 ≤ k ≤ 300, 2 ≤ s.length ≤ 2000, s.length < 8k, s contains lowercase letters.""", longest_rep,
 [["bacbcabca", 2], ["aaa", 2], ["ab", 2], ["zz", 2], ["abcabcabc", 3], [gen_rep("cba", 5, 10), 5],
  [gen_rep("bdac", 20, 50, "abcd"), 20], [gen_rep("zxyzxyw", 250, 200), 250], [word(1500, "ab"), 200],
  [gen_rep("hello", 300, 100, "ehlo"), 300], [word(2000, "abcdefgh"), 251], [gen_rep("qqqqqq", 40, 30), 40]])

dump(__file__)

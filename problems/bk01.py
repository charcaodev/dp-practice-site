from pk import *

# ---------------- 78 Subsets ----------------
def subsets(nums):
    a = sorted(nums); res = []; cur = []
    def go(i):
        if i == len(a): res.append(cur[:]); return
        cur.append(a[i]); go(i + 1); cur.pop()
        go(i + 1)
    go(0); return res
def subsets_b(nums):
    a = sorted(nums)
    return sorted(list(c) for k in range(len(a) + 1) for c in combinations(a, k))
check(lambda n: sorted(subsets(n)), subsets_b, lambda: [R.sample(range(-10, 11), ri(0, 6))])

P(78, "subsets", [["nums", "number[]"]], "number[][]",
"""All values in `nums` are distinct. Return every subset of `nums` (including the empty subset and `nums` itself), each exactly once.

Write the elements of each subset in increasing order. The subsets themselves may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 10, −10 ≤ nums[i] ≤ 10, all values distinct.""", subsets,
 [[[1, 2, 3]], [[0]], [[5, -2]], [[7]], [[-10, 10]], [[3, 1, 2, 0]]] +
 [[R.sample(range(-10, 11), ri(4, 8))] for _ in range(3)] + [[R.sample(range(-10, 11), 10)]], cmp="sorted")

# ---------------- 90 Subsets II ----------------
def subsetsWithDup(nums):
    a = sorted(nums); res = []; cur = []
    def go(i):
        res.append(cur[:])
        for j in range(i, len(a)):
            if j > i and a[j] == a[j - 1]: continue
            cur.append(a[j]); go(j + 1); cur.pop()
    go(0); return res
def subsetsWithDup_b(nums):
    a = sorted(nums); s = set()
    for m in range(1 << len(a)):
        s.add(tuple(a[i] for i in range(len(a)) if m >> i & 1))
    return sorted(list(t) for t in s)
check(lambda n: sorted(subsetsWithDup(n)), subsetsWithDup_b, lambda: [arr(ri(0, 8), -2, 2)])

P(90, "subsetsWithDup", [["nums", "number[]"]], "number[][]",
"""`nums` may contain repeated values. Return every distinct subset of `nums`, including the empty one. Two subsets are the same if they contain the same values with the same multiplicities, so each such multiset appears only once.

Write the elements of each subset in non-decreasing order. The subsets themselves may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 10, −10 ≤ nums[i] ≤ 10.""", subsetsWithDup,
 [[[1, 2, 2]], [[0]], [[3, 3, 3]], [[-1, 5]], [[4, 4, 1, 4, 4]], [[2, 1, 2, 1]]] +
 [[arr(ri(5, 10), -2, 2)] for _ in range(3)] + [[arr(10, -10, 10)], [[7] * 10]], cmp="sorted")

# ---------------- 491 Non-decreasing Subsequences ----------------
def findSubsequences(nums):
    res = []; cur = []
    def go(i):
        if len(cur) >= 2: res.append(cur[:])
        used = set()
        for j in range(i, len(nums)):
            if nums[j] in used or (cur and nums[j] < cur[-1]): continue
            used.add(nums[j]); cur.append(nums[j]); go(j + 1); cur.pop()
    go(0); return res
def findSubsequences_b(nums):
    n = len(nums); s = set()
    for m in range(1 << n):
        t = tuple(nums[i] for i in range(n) if m >> i & 1)
        if len(t) >= 2 and all(t[i] <= t[i + 1] for i in range(len(t) - 1)): s.add(t)
    return sorted(list(t) for t in s)
check(lambda n: sorted(findSubsequences(n)), findSubsequences_b, lambda: [arr(ri(1, 9), -3, 3)])

P(491, "findSubsequences", [["nums", "number[]"]], "number[][]",
"""Return every distinct subsequence of `nums` that has at least two elements and is non-decreasing (each element is at most the next one). A subsequence keeps the original order of the chosen elements. Two subsequences that pick different positions but give the same list of values count once.

Each subsequence is written in its original order. The subsequences may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 15, −100 ≤ nums[i] ≤ 100.""", findSubsequences,
 [[[4, 6, 7, 7]], [[4, 4, 3, 2, 1]], [[1, 2, 1, 1]], [[5]], [[3, 2, 1]], [[0, 0, 0, 0, 0]]] +
 [[arr(ri(6, 12), -3, 3)] for _ in range(3)] + [[arr(15, -100, 100)], [arr(15, 0, 2)],
  [[9, 8, 7, 6, 5, 4, 3, 2, 1, 1, 2, 3, 4, 5, 6]]], cmp="sorted")

# ---------------- 784 Letter Case Permutation ----------------
def letterCasePermutation(s):
    res = []; cur = list(s)
    def go(i):
        if i == len(s): res.append("".join(cur)); return
        go(i + 1)
        if s[i].isalpha():
            cur[i] = s[i].swapcase(); go(i + 1); cur[i] = s[i]
    go(0); return res
def letterCasePermutation_b(s):
    opts = [sorted({c.lower(), c.upper()}) for c in s]
    return sorted("".join(p) for p in product(*opts))
def lcgen(n): return "".join(R.choice("aBcZ019") for _ in range(n))
check(lambda s: sorted(letterCasePermutation(s)), letterCasePermutation_b, lambda: [lcgen(ri(1, 7))])

P(784, "letterCasePermutation", [["s", "string"]], "string[]",
"""`s` consists of English letters and digits. You may switch any letter between lowercase and uppercase; digits stay as they are. Return every distinct string you can make this way (including `s` itself), in any order.

Constraints: 1 ≤ s.length ≤ 10, s has at most 8 letters, s contains only English letters and digits.""", letterCasePermutation,
 [["a1b2"], ["3z4"], ["12345"], ["A"], ["0"], ["Ab"]] +
 [[lcgen(ri(3, 7))] for _ in range(3)] + [["aBcDeFgH"], ["x1Y2z3W4v5"]], cmp="sorted")

# ---------------- 1863 Sum of All Subset XOR Totals ----------------
def subsetXORSum(nums):
    def go(i, x):
        if i == len(nums): return x
        return go(i + 1, x ^ nums[i]) + go(i + 1, x)
    return go(0, 0)
def subsetXORSum_b(nums):
    return sum(reduce(lambda a, b: a ^ b, c, 0) for k in range(len(nums) + 1) for c in combinations(nums, k))
check(subsetXORSum, subsetXORSum_b, lambda: [arr(ri(1, 8), 1, 20)])

P(1863, "subsetXORSum", [["nums", "number[]"]], "number",
"""The XOR total of a list is the bitwise XOR of all its elements (0 for an empty list). For every subset of `nums` (choosing positions, so equal values at different positions give different subsets), take its XOR total. Return the sum of all these XOR totals.

Constraints: 1 ≤ nums.length ≤ 12, 1 ≤ nums[i] ≤ 20.""", subsetXORSum,
 [[[1, 3]], [[5, 1, 6]], [[3, 4, 5, 6, 7, 8]], [[1]], [[20]], [[7, 7, 7]]] +
 [[arr(ri(4, 10), 1, 20)] for _ in range(3)] + [[arr(12, 1, 20)], [[1] * 12]])

# ---------------- 2044 Count Number of Maximum Bitwise-OR Subsets ----------------
def countMaxOrSubsets(nums):
    target = reduce(lambda a, b: a | b, nums); n = len(nums)
    def go(i, x):
        if x == target: return 1 << (n - i)
        if i == n: return 0
        return go(i + 1, x | nums[i]) + go(i + 1, x)
    return go(0, 0)
def countMaxOrSubsets_b(nums):
    n = len(nums); ors = []
    for m in range(1, 1 << n):
        x = 0
        for i in range(n):
            if m >> i & 1: x |= nums[i]
        ors.append(x)
    return ors.count(max(ors))
check(countMaxOrSubsets, countMaxOrSubsets_b, lambda: [arr(ri(1, 9), 1, 16)])

P(2044, "countMaxOrSubsets", [["nums", "number[]"]], "number",
"""Among all non-empty subsets of `nums`, find the largest possible bitwise OR of a subset's elements. Return how many non-empty subsets reach that OR. Subsets are chosen by position, so equal values at different positions give different subsets.

Constraints: 1 ≤ nums.length ≤ 16, 1 ≤ nums[i] ≤ 10⁵.""", countMaxOrSubsets,
 [[[3, 1]], [[2, 2, 2]], [[3, 2, 1, 5]], [[7]], [[1, 2, 4, 8]], [[5, 5, 1, 4]]] +
 [[arr(ri(5, 12), 1, 64)] for _ in range(3)] + [[arr(16, 1, 10**5)], [[1] * 16], [arr(16, 1, 8)]])

# ---------------- 320 Generalized Abbreviation ----------------
def generateAbbreviations(word):
    res = []; n = len(word)
    def go(i, cur, cnt):
        if i == n: res.append(cur + (str(cnt) if cnt else "")); return
        go(i + 1, cur, cnt + 1)
        go(i + 1, cur + (str(cnt) if cnt else "") + word[i], 0)
    go(0, "", 0); return res
def abbr_of(word, m):
    """bit i of m set: keep letter i; runs of dropped letters become their length"""
    out = []; run = 0
    for i, c in enumerate(word):
        if m >> i & 1:
            if run: out.append(str(run)); run = 0
            out.append(c)
        else: run += 1
    if run: out.append(str(run))
    return "".join(out)
def generateAbbreviations_b(word):
    return sorted(abbr_of(word, m) for m in range(1 << len(word)))
check(lambda w: sorted(generateAbbreviations(w)), generateAbbreviations_b, lambda: [word(ri(1, 8), "abz")])

P(320, "generateAbbreviations", [["word", "string"]], "string[]",
"""An abbreviation of a word is made by choosing any set of positions to hide; every maximal run of consecutive hidden letters is replaced by the number of letters in it (written in decimal). For example, `"word"` can become `"w2d"`, `"1o1d"`, `"4"` or stay `"word"`, but never `"w11d"`, since two adjacent hidden runs always merge into one number.

Return every abbreviation of `word`, in any order.

Constraints: 1 ≤ word.length ≤ 10, word consists of lowercase English letters.""", generateAbbreviations,
 [["word"], ["a"], ["ab"], ["aaa"], ["leet"], ["z"]] +
 [[word(ri(5, 8), "abcdefghij")] for _ in range(3)] + [["abcdefghij"]], cmp="sorted")

# ---------------- 401 Binary Watch ----------------
def readBinaryWatch(turnedOn):
    res = []
    def go(i, k, h, m):
        if h > 11 or m > 59: return
        if k == 0: res.append(f"{h}:{m:02d}"); return
        if i == 10: return
        bit_val = 1 << i
        if i < 4: go(i + 1, k - 1, h + bit_val, m)
        else: go(i + 1, k - 1, h, m + (1 << (i - 4)))
        go(i + 1, k, h, m)
    go(0, turnedOn, 0, 0); return res
def readBinaryWatch_b(turnedOn):
    return sorted(f"{h}:{m:02d}" for h in range(12) for m in range(60)
                  if bin(h).count("1") + bin(m).count("1") == turnedOn)
for k in range(11): assert sorted(readBinaryWatch(k)) == readBinaryWatch_b(k)

P(401, "readBinaryWatch", [["turnedOn", "number"]], "string[]",
"""A binary watch shows the hour with 4 LEDs (values 8, 4, 2, 1, for hours 0 to 11) and the minute with 6 LEDs (values 32, 16, 8, 4, 2, 1, for minutes 0 to 59). Exactly `turnedOn` LEDs are lit. Return every time the watch could be showing, in any order.

Write each time as `"h:mm"`: the hour without a leading zero and the minute as exactly two digits, e.g. `"0:07"` or `"10:30"`. Patterns that give an hour above 11 or a minute above 59 are not valid times.

Constraints: 0 ≤ turnedOn ≤ 10.""", readBinaryWatch,
 [[1], [0], [9], [2], [3], [4], [5], [6], [7], [8], [10]], cmp="sorted")

# ---------------- 411 Minimum Unique Word Abbreviation ----------------
def minAbbreviation(target, dictionary):
    m = len(target); full = (1 << m) - 1
    diffs = {sum(1 << i for i in range(m) if w[i] != target[i]) for w in dictionary if len(w) == m}
    if not diffs: return 1
    # bad[mask]: keeping exactly the letters in mask fails to tell target apart from some word,
    # i.e. mask is a subset of the complement of some diff mask
    bad = bytearray(1 << m)
    for d in diffs: bad[full ^ d] = 1
    for b in range(m):
        bit = 1 << b
        for mask in range(1 << m):
            if not mask & bit and bad[mask | bit]: bad[mask] = 1
    best = m
    for mask in range(1 << m):
        if bad[mask]: continue
        ln = 0; prev = 1
        for i in range(m):
            cur = mask >> i & 1
            if cur: ln += 1
            elif prev: ln += 1
            prev = cur
        if ln < best: best = ln
    return best
def minAbbreviation_b(target, dictionary):
    def tokens(ab):
        return re.findall(r"\d+|[a-z]", ab)
    def matches(ab, w):
        pat = "".join(".{%s}" % t if t.isdigit() else t for t in tokens(ab))
        return re.fullmatch(pat, w) is not None
    best = None
    for ab in generateAbbreviations_b(target):
        if any(matches(ab, w) for w in dictionary): continue
        ln = len(tokens(ab))
        if best is None or ln < best: best = ln
    return best
def mua_gen(m, k, abc="ab"):
    t = word(m, abc); d = []
    while len(d) < k:
        w = word(R.choice([m, m, m, ri(1, m + 2)]), abc)
        if w != t: d.append(w)
    return [t, d]
check(minAbbreviation, minAbbreviation_b, lambda: mua_gen(ri(1, 7), ri(0, 6)), n=150)

P(411, "minAbbreviation", [["target", "string"], ["dictionary", "string[]"]], "number",
"""An abbreviation of a word hides any set of its letters; every maximal run of consecutive hidden letters is replaced by its length. For example `"apple"` can become `"a3e"`, `"2p1e"` or `"5"`. The length of an abbreviation counts each kept letter as 1 and each number as 1, however many digits it has: `"a3e"` has length 3 and `"5"` has length 1.

An abbreviation matches a word if the word can be obtained by replacing each number `k` with some `k` letters. So `"a3e"` matches `"apple"` and `"axxxe"` but not `"apples"`.

Return the smallest length of an abbreviation of `target` that matches no word in `dictionary`. No word in `dictionary` equals `target`, so such an abbreviation always exists (`target` itself works).

Constraints: 1 ≤ target.length ≤ 12, 0 ≤ dictionary.length ≤ 60, 1 ≤ dictionary[i].length ≤ 14, all strings consist of lowercase English letters, every dictionary word differs from target.""", minAbbreviation,
 [["apple", ["blade"]], ["apple", ["plain", "amber", "blade"]], ["cat", []], ["a", ["b"]],
  ["ab", ["a", "abc", "b"]], ["aaaa", ["aaab", "aaba", "abaa", "baaa"]]] +
 [mua_gen(ri(4, 8), ri(3, 10)) for _ in range(3)] +
 [mua_gen(12, 60), mua_gen(12, 60, "abc"), mua_gen(12, 40, "a" * 6 + "b"), mua_gen(11, 30, "ab")])

# ---------------- 1239 Maximum Length of a Concatenated String with Unique Characters ----------------
def maxLength(arr_):
    masks = []
    for s in arr_:
        m = 0
        for c in s:
            b = 1 << (ord(c) - 97)
            if m & b: m = -1; break
            m |= b
        if m >= 0: masks.append(m)
    best = 0
    def go(i, cur):
        nonlocal best
        if i == len(masks): best = max(best, bin(cur).count("1")); return
        if not cur & masks[i]: go(i + 1, cur | masks[i])
        go(i + 1, cur)
    go(0, 0); return best
def maxLength_b(arr_):
    best = 0
    for k in range(len(arr_) + 1):
        for c in combinations(arr_, k):
            s = "".join(c)
            if len(set(s)) == len(s): best = max(best, len(s))
    return best
def ml_gen(n, lmax, abc="abcdefghijklmnopqrstuvwxyz"):
    return [["".join(R.sample(abc, ri(1, lmax))) if R.random() < .8 else word(ri(1, lmax), abc) for _ in range(n)]]
check(maxLength, maxLength_b, lambda: ml_gen(ri(1, 8), 5, "abcdefgh"))

P(1239, "maxLength", [["arr", "string[]"]], "number",
"""Pick some of the strings in `arr` (any subset, possibly none) and concatenate them. The result must not contain any character twice. Return the greatest possible length of such a concatenation.

Constraints: 1 ≤ arr.length ≤ 16, 1 ≤ arr[i].length ≤ 26, arr[i] consists of lowercase English letters.""", maxLength,
 [[["un", "iq", "ue"]], [["cha", "r", "act", "ers"]], [["aa", "bb"]], [["abcdefghijklmnopqrstuvwxyz"]],
  [["a", "a", "a"]], [["ab", "cd", "ac", "bd", "e"]]] +
 [ml_gen(ri(6, 12), 6, "abcdefghijkl") for _ in range(3)] +
 [ml_gen(16, 4), ml_gen(16, 3), [[chr(97 + i) for i in range(16)]]])

# ---------------- 2212 Maximum Points in an Archery Competition ----------------
def maximumBobPoints(numArrows, aliceArrows):
    best = 0
    def go(k, left, pts):
        nonlocal best
        if k == 0: best = max(best, pts); return
        if pts + k * (k + 1) // 2 <= best: return
        need = aliceArrows[k] + 1
        if need <= left: go(k - 1, left - need, pts + k)
        go(k - 1, left, pts)
    go(11, numArrows, 0); return best
def maximumBobPoints_b(numArrows, aliceArrows):
    dp = [0] * (numArrows + 1)
    for k in range(12):
        w = aliceArrows[k] + 1
        for c in range(numArrows, w - 1, -1):
            dp[c] = max(dp[c], dp[c - w] + k)
    return dp[numArrows]
def arch_gen(n):
    cuts = sorted(ri(0, n) for _ in range(11))
    a = [y - x for x, y in zip([0] + cuts, cuts + [n])]
    return [n, a]
check(maximumBobPoints, maximumBobPoints_b, lambda: arch_gen(ri(1, 30)))

P(2212, "maximumBobPoints", [["numArrows", "number"], ["aliceArrows", "number[]"]], "number",
"""A target has 12 sections worth 0, 1, ..., 11 points. Alice and Bob each shoot `numArrows` arrows; `aliceArrows[k]` is how many of Alice's arrows hit section `k`, and these add up to `numArrows`.

For each section `k`, Bob earns `k` points if he puts strictly more arrows in section `k` than Alice did; otherwise he earns nothing from it. Bob may place his arrows however he likes (he does not have to use them all). Return the largest total score Bob can get.

Constraints: 1 ≤ numArrows ≤ 10⁵, aliceArrows.length = 12, 0 ≤ aliceArrows[k] ≤ numArrows, sum(aliceArrows) = numArrows.""", maximumBobPoints,
 [[9, [1, 1, 0, 1, 0, 0, 2, 1, 0, 1, 2, 0]], [3, [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2]], [1, [1] + [0] * 11],
  [1, [0] * 11 + [1]], [12, [1] * 12], [100000, [0] * 11 + [100000]]] +
 [arch_gen(ri(5, 40)) for _ in range(3)] + [arch_gen(100000), arch_gen(60), arch_gen(1000)])

# ---------------- 2397 Maximum Rows Covered by Columns ----------------
def maximumRows(matrix, numSelect):
    n = len(matrix[0])
    rows = [sum(v << j for j, v in enumerate(r)) for r in matrix]
    best = 0
    def go(j, left, sel):
        nonlocal best
        if left == 0 or j == n:
            if left == 0: best = max(best, sum(1 for r in rows if r & ~sel == 0))
            return
        if n - j > left: go(j + 1, left, sel)
        go(j + 1, left - 1, sel | 1 << j)
    go(0, numSelect, 0); return best
def maximumRows_b(matrix, numSelect):
    n = len(matrix[0]); best = 0
    for cols in combinations(range(n), numSelect):
        s = set(cols)
        best = max(best, sum(all(j in s for j in range(n) if r[j]) for r in matrix))
    return best
def mr_gen(m, n, p=.4):
    return [[[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)], ri(1, n)]
check(maximumRows, maximumRows_b, lambda: mr_gen(ri(1, 6), ri(1, 6)))

P(2397, "maximumRows", [["matrix", "number[][]"], ["numSelect", "number"]], "number",
"""`matrix` is an `m x n` grid of 0s and 1s. Choose exactly `numSelect` distinct columns. A row is covered if every 1 in that row lies in a chosen column (a row with no 1s is always covered). Return the largest number of rows that can be covered.

Constraints: 1 ≤ m, n ≤ 12, matrix[i][j] is 0 or 1, 1 ≤ numSelect ≤ n.""", maximumRows,
 [[[[0, 0, 0], [1, 0, 1], [0, 1, 1], [0, 0, 1]], 2], [[[1], [0]], 1], [[[1, 1, 0], [0, 1, 1]], 2],
  [[[0, 0], [0, 0]], 1], [[[1, 1, 1]], 3], [[[1, 0, 0], [0, 1, 0], [0, 0, 1]], 1]] +
 [mr_gen(ri(3, 8), ri(3, 8)) for _ in range(3)] +
 [[mr_gen(12, 12)[0], 6], [mr_gen(12, 12, .25)[0], 5], [mr_gen(12, 12, .15)[0], 3]])

# ---------------- 2151 Maximum Good People Based on Statements ----------------
def maximumGood(statements):
    n = len(statements)
    G = [sum(1 << j for j in range(n) if statements[i][j] == 1) for i in range(n)]
    B = [sum(1 << j for j in range(n) if statements[i][j] == 0) for i in range(n)]
    best = 0
    def go(i, good, bad):
        # good/bad: people already fixed; check each newly-chosen good person against everyone decided so far
        nonlocal best
        if i == n:
            for p in range(n):
                if good >> p & 1 and (G[p] & ~good or B[p] & good): return
            best = max(best, bin(good).count("1")); return
        if bin(good).count("1") + n - i <= best: return
        go(i + 1, good | 1 << i, bad)
        go(i + 1, good, bad | 1 << i)
    go(0, 0, 0); return best
def maximumGood_b(statements):
    n = len(statements); best = 0
    for role in product([True, False], repeat=n):
        ok = all(statements[i][j] == 2 or (statements[i][j] == 1) == role[j]
                 for i in range(n) if role[i] for j in range(n))
        if ok: best = max(best, sum(role))
    return best
def mg_gen(n, truth=None):
    if truth is None: truth = [R.random() < .5 for _ in range(n)]
    st = [[2] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j or R.random() < .4: continue
            st[i][j] = int(truth[j]) if truth[i] or R.random() < .5 else R.randint(0, 1)
    return [st]
check(maximumGood, maximumGood_b, lambda: mg_gen(ri(2, 7)))

P(2151, "maximumGood", [["statements", "number[][]"]], "number",
"""There are `n` people, numbered 0 to n − 1. Each is either good, and always tells the truth, or bad, and may tell the truth or lie. `statements[i][j]` is what person `i` said about person `j`: 1 means "j is good", 0 means "j is bad", and 2 means `i` said nothing about `j`. Nobody speaks about themselves, so `statements[i][i] = 2`.

Choose which people are good so that every statement made by a good person is true. Return the largest number of good people possible.

Constraints: 2 ≤ n ≤ 15, statements is n x n, statements[i][j] is 0, 1 or 2, statements[i][i] = 2.""", maximumGood,
 [[[[2, 1, 2], [1, 2, 2], [2, 0, 2]]], [[[2, 0], [0, 2]]], [[[2, 1], [1, 2]]],
  [[[2, 2], [2, 2]]], [[[2, 0, 0], [0, 2, 0], [0, 0, 2]]], [[[2, 1, 1], [0, 2, 1], [1, 1, 2]]]] +
 [mg_gen(ri(4, 9)) for _ in range(3)] +
 [mg_gen(15), mg_gen(15, [True] * 15), [[[2 if i == j else 0 for j in range(15)] for i in range(15)]]])

# ---------------- 1601 Maximum Number of Achievable Transfer Requests ----------------
def maximumRequests(n, requests):
    bal = [0] * n; best = 0; k = len(requests)
    def go(i, cnt):
        nonlocal best
        if cnt + k - i <= best: return
        if i == k:
            if not any(bal): best = cnt
            return
        f, t = requests[i]
        bal[f] -= 1; bal[t] += 1
        go(i + 1, cnt + 1)
        bal[f] += 1; bal[t] -= 1
        go(i + 1, cnt)
    go(0, 0); return best
def maximumRequests_b(n, requests):
    for size in range(len(requests), -1, -1):
        for c in combinations(requests, size):
            out = Counter(f for f, t in c); inc = Counter(t for f, t in c)
            if out == inc: return size
def mreq_gen(n, k):
    return [n, [[ri(0, n - 1), ri(0, n - 1)] for _ in range(k)]]
check(maximumRequests, maximumRequests_b, lambda: mreq_gen(ri(1, 4), ri(1, 8)))

P(1601, "maximumRequests", [["n", "number"], ["requests", "number[][]"]], "number",
"""There are `n` buildings numbered 0 to n − 1, all full. Each `requests[i] = [from, to]` is one employee asking to move from building `from` to building `to` (possibly the same building).

You may approve any subset of the requests, as long as afterwards every building has exactly as many employees as before: for each building, the number of approved requests leaving it equals the number arriving at it. Return the largest number of requests you can approve.

Constraints: 1 ≤ n ≤ 20, 1 ≤ requests.length ≤ 16, 0 ≤ from, to < n.""", maximumRequests,
 [[5, [[0, 1], [1, 0], [0, 1], [1, 2], [2, 0], [3, 4]]], [3, [[0, 0], [1, 2], [2, 1]]], [4, [[0, 3], [3, 1], [1, 2], [2, 0]]],
  [1, [[0, 0]]], [2, [[0, 1]]], [3, [[0, 1], [1, 2]]]] +
 [mreq_gen(ri(2, 5), ri(6, 12)) for _ in range(3)] +
 [mreq_gen(3, 16), mreq_gen(20, 16), mreq_gen(6, 16), [20, [[i, i + 1] for i in range(15)] + [[15, 0]]]])

dump(__file__)

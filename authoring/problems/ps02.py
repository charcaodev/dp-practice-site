from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"
def qs(n, m):
    out = []
    for _ in range(m):
        l = ri(0, n - 1); out.append([l, ri(l, n - 1)])
    return out

# ======================= Level 3: range queries in O(1) =======================

def sumRange(nums, queries):
    pre = [0] + list(accumulate(nums))
    return [pre[r + 1] - pre[l] for l, r in queries]
P(303, "sumRange", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""Answer many range-sum queries on a fixed array. For each query `[left, right]`, return `nums[left] + ... + nums[right]`. Return the answers in query order. Preprocess once so each query is O(1).

Constraints: 1 ≤ nums.length ≤ 1500, -10⁵ ≤ nums[i] ≤ 10⁵, 1 ≤ queries.length ≤ 1200, 0 ≤ left ≤ right < nums.length.""", sumRange,
 [[[-2, 0, 3, -5, 2, -1], [[0, 2], [2, 5], [0, 5]]], [[7], [[0, 0]]], [[1, 2, 3], [[1, 1], [0, 2]]]]
 + [(lambda n: [arr(n, -10**5, 10**5), qs(n, ri(1, 50))])(ri(1, 100)) for _ in range(4)]
 + [[arr(1500, -10**5, 10**5), qs(1500, 1200)]])

def productOfNumbers(ops, vals):
    pre, out = [1], []
    for op, v in zip(ops, vals):
        if op == "add":
            if v == 0: pre = [1]
            else: pre.append(pre[-1] * v)
        else:
            out.append(0 if v >= len(pre) else pre[-1] // pre[-1 - v])
    return out
def pon_b(ops, vals):
    a, out = [], []
    for op, v in zip(ops, vals):
        if op == "add": a.append(v)
        else: out.append(reduce(lambda x, y: x * y, a[-v:], 1))
    return out
def ponCase(m):
    ops, vals, n = [], [], 0
    for _ in range(m):
        if n == 0 or R.random() < .6: ops.append("add"); vals.append(R.choice([0, 1, 1, 1, 2, 2, 3])); n += 1
        else: ops.append("getProduct"); vals.append(ri(1, min(n, 15)))
    return [ops, vals]
check(productOfNumbers, pon_b, lambda: ponCase(ri(1, 20)))
P(1352, "productOfNumbers", [["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""Keep a stream of integers. Operations come in `ops`, with their argument in `vals` at the same index:

- `"add"`: append `vals[i]` to the stream.
- `"getProduct"`: output the product of the last `vals[i]` numbers in the stream. The stream always has at least that many numbers.

Return the outputs in order. Make both operations O(1).

Constraints: 1 ≤ ops.length ≤ 3000, 0 ≤ added value ≤ 3, 1 ≤ k ≤ 15, every product fits in a 32-bit integer.""", productOfNumbers,
 [[["add", "add", "add", "getProduct", "add", "getProduct", "getProduct", "add", "getProduct"], [3, 0, 2, 2, 5, 2, 3, 4, 2]],
  [["add", "getProduct"], [7, 1]], [["add", "add", "getProduct"], [0, 3, 2]]]
 + [ponCase(ri(5, 80)) for _ in range(4)] + [ponCase(3000)])

def canEat(candiesCount, queries):
    pre = [0] + list(accumulate(candiesCount)); out = []
    for t, d, cap in queries:
        out.append(d + 1 <= pre[t + 1] and (d + 1) * cap > pre[t])
    return out
def canEat_b(candiesCount, queries):
    out = []
    for t, d, cap in queries:
        # eat as slowly / as fast as possible over days 0..d
        lo, hi = d + 1, (d + 1) * cap   # candies eaten by the end of day d
        out.append(not (hi <= sum(candiesCount[:t]) or lo > sum(candiesCount[:t + 1])))
    return out
check(canEat, canEat_b, lambda: (lambda c: [c, [[ri(0, len(c) - 1), ri(0, 20), ri(1, 6)] for _ in range(5)]])(arr(ri(1, 5), 1, 8)))
P(1744, "canEat", [["candiesCount", "number[]"], ["queries", "number[][]"]], "boolean[]",
"""There are candies of several types; `candiesCount[i]` is how many of type `i` there are. You eat them by these rules: one or more candies per day, starting on day 0, and you never eat type `i` until every candy of type `i - 1` is gone. For each query `[type, day, cap]`, answer whether you can be eating a candy of type `type` on day `day` while never eating more than `cap` candies on any day. Queries are independent.

Constraints: 1 ≤ candiesCount.length ≤ 2000, 1 ≤ candiesCount[i] ≤ 10⁵, 1 ≤ queries.length ≤ 800, 0 ≤ day ≤ 10⁹, 1 ≤ cap ≤ 10⁹.""", canEat,
 [[[7, 4, 5, 3, 8], [[0, 2, 2], [4, 2, 4], [2, 13, 1000000000]]], [[5, 2, 6, 4, 1], [[3, 1, 2], [4, 10, 3], [3, 10, 100], [4, 100, 30], [1, 3, 1]]],
  [[1], [[0, 0, 1], [0, 1, 1]]]]
 + [(lambda c: [c, [[ri(0, len(c) - 1), ri(0, sum(c)), ri(1, 50)] for _ in range(40)]])(arr(ri(1, 50), 1, 20)) for _ in range(4)]
 + [(lambda c: [c, [[ri(0, 1999), ri(0, 10**9 if R.random() < .2 else sum(c)), ri(1, 10**9 if R.random() < .2 else 200)] for _ in range(800)]])(arr(2000, 1, 10**5))])

def sumOfFlooredPairs(nums):
    M = max(nums); cnt = [0] * (M + 1)
    for x in nums: cnt[x] += 1
    pre = list(accumulate(cnt)); tot = 0
    for d in range(1, M + 1):
        if not cnt[d]: continue
        for q in range(1, M // d + 1):
            lo, hi = q * d, min(M, (q + 1) * d - 1)
            tot += cnt[d] * q * (pre[hi] - pre[lo - 1])
    return tot % MOD
def sofp_b(nums): return sum(a // b for a in nums for b in nums) % MOD
check(sumOfFlooredPairs, sofp_b, lambda: [arr(ri(1, 10), 1, 30)])
P(1862, "sumOfFlooredPairs", [["nums", "number[]"]], "number",
"""Return the sum of `floor(nums[i] / nums[j])` over every ordered pair of indices `(i, j)`, including `i = j`, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵.""", sumOfFlooredPairs,
 [[[2, 5, 9]], [[7, 7, 7, 7, 7, 7, 7]], [[1]], [[1, 100000]]] + [[arr(ri(1, 300), 1, 1000)] for _ in range(3)] + [[arr(3000, 1, 10**5)]])

def minDifference1906(nums, queries):
    n = len(nums); pre = [[0] * 101]
    for x in nums:
        row = pre[-1][:]; row[x] += 1; pre.append(row)
    out = []
    for l, r in queries:
        last, best = None, 10**9
        for v in range(1, 101):
            if pre[r + 1][v] - pre[l][v]:
                if last is not None: best = min(best, v - last)
                last = v
        out.append(-1 if best == 10**9 else best)
    return out
def md_b(nums, queries):
    out = []
    for l, r in queries:
        s = sorted(set(nums[l:r + 1]))
        out.append(min((s[i + 1] - s[i] for i in range(len(s) - 1)), default=-1))
    return out
check(minDifference1906, md_b, lambda: (lambda n: [arr(n, 1, 12), qs(n, 5)])(ri(1, 10)))
P(1906, "minDifference", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[l, r]`, look at the subarray `nums[l..r]` and return the smallest `|a - b|` over two elements `a ≠ b` of it. If all its elements are equal, the answer is -1.

Constraints: 2 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 100, 1 ≤ queries.length ≤ 2000, 0 ≤ l < r < nums.length.""", minDifference1906,
 [[[1, 3, 4, 8], [[0, 1], [1, 2], [2, 3], [0, 3]]], [[4, 5, 2, 2, 7, 10], [[2, 3], [0, 2], [0, 5], [3, 5]]], [[5, 5], [[0, 1]]]]
 + [(lambda n: [arr(n, 1, 100), [[l, ri(l + 1, n - 1)] for l in (ri(0, n - 2) for _ in range(40))]])(ri(2, 60)) for _ in range(4)]
 + [[arr(2000, 1, 100), [[l, ri(l + 1, 1999)] for l in (ri(0, 1998) for _ in range(2000))]]])

def platesBetweenCandles(s, queries):
    n = len(s); pre = [0] * (n + 1); L = [-1] * n; Rr = [-1] * n; last = -1
    for i, ch in enumerate(s):
        pre[i + 1] = pre[i] + (ch == "*")
        if ch == "|": last = i
        L[i] = last
    last = -1
    for i in range(n - 1, -1, -1):
        if s[i] == "|": last = i
        Rr[i] = last
    out = []
    for l, r in queries:
        a, b = Rr[l], L[r]
        out.append(pre[b] - pre[a] if a != -1 and b != -1 and a < b else 0)
    return out
def pbc_b(s, queries):
    out = []
    for l, r in queries:
        t = s[l:r + 1]; a, b = t.find("|"), t.rfind("|")
        out.append(t[a:b].count("*") if a != -1 and a < b else 0)
    return out
check(platesBetweenCandles, pbc_b, lambda: (lambda n: [word(n, "*|"), qs(n, 5)])(ri(1, 12)))
P(2055, "platesBetweenCandles", [["s", "string"], ["queries", "number[][]"]], "number[]",
"""A table is a string of plates `'*'` and candles `'|'`. For each query `[l, r]`, consider only the substring `s[l..r]` and count the plates that have a candle somewhere to their left and somewhere to their right within that substring.

Constraints: 1 ≤ s.length ≤ 10⁴, 1 ≤ queries.length ≤ 1500, 0 ≤ l ≤ r < s.length.""", platesBetweenCandles,
 [["**|**|***|", [[2, 5], [5, 9]]], ["***|**|*****|**||**|*", [[1, 17], [4, 5], [14, 17], [5, 11], [15, 16]]], ["*", [[0, 0]]]]
 + [(lambda n: [word(n, "**|"), qs(n, 40)])(ri(1, 200)) for _ in range(4)] + [[word(10**4, "***|"), qs(10**4, 1500)]])

def productQueries(n, queries):
    p = [1 << b for b in range(31) if n >> b & 1]
    return [reduce(lambda a, b: a * b % MOD, p[l:r + 1], 1) for l, r in queries]
def productQueries_fast(n, queries):
    e = [b for b in range(31) if n >> b & 1]; pre = [0] + list(accumulate(e))
    return [pow(2, pre[r + 1] - pre[l], MOD) for l, r in queries]
check(productQueries_fast, productQueries, lambda: (lambda n: [n, qs(bin(n).count("1"), 5)])(ri(1, 10**9)))
P(2438, "productQueries", [["n", "number"], ["queries", "number[][]"]], "number[]",
"""Write `n` as a sum of distinct powers of two in the fewest terms, and let `powers` be those powers in increasing order. For each query `[l, r]`, return the product `powers[l] × ... × powers[r]` modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁹, 1 ≤ queries.length ≤ 2000, 0 ≤ l ≤ r < powers.length.""", productQueries_fast,
 [[15, [[0, 1], [2, 2], [0, 3]]], [2, [[0, 0]]], [6, [[0, 1], [1, 1]]], [1, [[0, 0]]]]
 + [(lambda n: [n, qs(bin(n).count("1"), 30)])(ri(1, 10**9)) for _ in range(3)] + [[2**30 - 1, qs(30, 2000)]])

def vowelStrings(words, queries):
    pre = [0] + list(accumulate(w[0] in "aeiou" and w[-1] in "aeiou" for w in words))
    return [pre[r + 1] - pre[l] for l, r in queries]
P(2559, "vowelStrings", [["words", "string[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[l, r]`, count the words among `words[l..r]` that both start and end with a vowel (`a`, `e`, `i`, `o`, `u`).

Constraints: 1 ≤ words.length ≤ 1500, 1 ≤ words[i].length ≤ 6, 1 ≤ queries.length ≤ 1200, 0 ≤ l ≤ r < words.length.""", vowelStrings,
 [[["aba", "bcb", "ece", "aa", "e"], [[0, 2], [1, 4], [1, 1]]], [["a", "e", "i"], [[0, 2], [0, 1], [2, 2]]], [["b"], [[0, 0]]]]
 + [(lambda n: [[word(ri(1, 6), "abeiu") for _ in range(n)], qs(n, 30)])(ri(1, 100)) for _ in range(4)]
 + [[[word(ri(1, 6), "abeoz") for _ in range(1500)], qs(1500, 1200)]])

def sameEndSubstringCount(s, queries):
    pre = [[0] * 26]
    for ch in s:
        row = pre[-1][:]; row[ord(ch) - 97] += 1; pre.append(row)
    out = []
    for l, r in queries:
        out.append(sum((c := pre[r + 1][k] - pre[l][k]) * (c + 1) // 2 for k in range(26)))
    return out
def ses_b(s, queries):
    return [sum(1 for i in range(l, r + 1) for j in range(i, r + 1) if s[i] == s[j]) for l, r in queries]
check(sameEndSubstringCount, ses_b, lambda: (lambda n: [word(n, "abc"), qs(n, 4)])(ri(1, 10)))
P(2955, "sameEndSubstringCount", [["s", "string"], ["queries", "number[][]"]], "number[]",
"""A substring is same-end if its first and last characters are equal (every single character counts). For each query `[l, r]`, count the same-end substrings of `s[l..r]`.

Constraints: 2 ≤ s.length ≤ 3000, s is lowercase letters, 1 ≤ queries.length ≤ 2000, 0 ≤ l ≤ r < s.length.""", sameEndSubstringCount,
 [["abcaab", [[0, 0], [1, 4], [2, 5], [0, 5]]], ["abcd", [[0, 3]]], ["aa", [[0, 1]]]]
 + [(lambda n: [word(n, "abcde"), qs(n, 30)])(ri(2, 100)) for _ in range(4)] + [[word(3000, AZ), qs(3000, 2000)]])

def isArraySpecial(nums, queries):
    bad = [0] + list(accumulate((nums[i] - nums[i - 1]) % 2 == 0 for i in range(1, len(nums))))
    return [bad[r] - bad[l] == 0 for l, r in queries]
def ias_b(nums, queries):
    return [all(nums[i] % 2 != nums[i + 1] % 2 for i in range(l, r)) for l, r in queries]
check(isArraySpecial, ias_b, lambda: (lambda n: [arr(n, 1, 6), qs(n, 5)])(ri(1, 10)))
P(3152, "isArraySpecial", [["nums", "number[]"], ["queries", "number[][]"]], "boolean[]",
"""An array is special if every pair of adjacent elements has different parity (one even, one odd); an array of one element is special. For each query `[from, to]`, answer whether `nums[from..to]` is special.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ queries.length ≤ 1200, 0 ≤ from ≤ to < nums.length.""", isArraySpecial,
 [[[3, 4, 1, 2, 6], [[0, 4]]], [[4, 3, 1, 6], [[0, 2], [2, 3]]], [[7], [[0, 0]]]]
 + [(lambda n: [[ri(1, 9) * 2 - (i % 2 if R.random() < .95 else 0) for i in range(n)], qs(n, 40)])(ri(1, 200)) for _ in range(4)]
 + [[[ri(1, 50) * 2 - (i % 2 if R.random() < .999 else 0) for i in range(4000)], qs(4000, 1200)]])

def shiftDistance(s, t, nextCost, previousCost):
    nx = nextCost * 2; pv = previousCost * 2
    pn = [0] + list(accumulate(nx)); pp = [0] + list(accumulate(pv))
    tot = 0
    for a, b in zip(s, t):
        x, y = ord(a) - 97, ord(b) - 97
        f = pn[x + (y - x) % 26] - pn[x]                     # forward: pay nextCost of x, x+1, ..., y-1
        g = pp[y + 26 - (y + 1) + 1 + (x - y) % 26] - pp[y + 1] if False else 0
        # backward from x to y: pay previousCost of x, x-1, ..., y+1
        k = (x - y) % 26; xs = x + 26
        g = pp[xs + 1] - pp[xs + 1 - k]
        tot += min(f, g)
    return tot
def sd_b(s, t, nextCost, previousCost):
    tot = 0
    for a, b in zip(s, t):
        x, y = ord(a) - 97, ord(b) - 97; f = g = 0; c = x
        while c != y: f += nextCost[c]; c = (c + 1) % 26
        c = x
        while c != y: g += previousCost[c]; c = (c - 1) % 26
        tot += min(f, g)
    return tot
check(shiftDistance, sd_b, lambda: (lambda n: [word(n, AZ), word(n, AZ), arr(26, 0, 9), arr(26, 0, 9)])(ri(1, 6)))
P(3361, "shiftDistance", [["s", "string"], ["t", "string"], ["nextCost", "number[]"], ["previousCost", "number[]"]], "number",
"""Turn `s` into `t` (same length) one character at a time. A single step on a character `c` either moves it to the next letter (`'z'` wraps to `'a'`), costing `nextCost[c]`, or to the previous letter (`'a'` wraps to `'z'`), costing `previousCost[c]`, where `c` is the letter's index before the step. Return the smallest total cost.

Constraints: 1 ≤ s.length = t.length ≤ 5000, lowercase letters, nextCost.length = previousCost.length = 26, 0 ≤ costs ≤ 10⁹.""", shiftDistance,
 [["abab", "baba", [100] + [0] * 25, [1] + [100] * 25], ["leet", "code", [1] * 26, [1] * 26], ["a", "a", [5] * 26, [5] * 26]]
 + [(lambda n: [word(n, AZ), word(n, AZ), arr(26, 0, 10**9), arr(26, 0, 10**9)])(ri(1, 100)) for _ in range(4)]
 + [[word(5000, AZ), word(5000, AZ), arr(26, 0, 10**9), arr(26, 0, 10**9)]])

def examTracker(ops, args):
    ts, pre, out = [], [0], []
    for op, a in zip(ops, args):
        if op == "record": ts.append(a[0]); pre.append(pre[-1] + a[1])
        else:
            i = bisect.bisect_left(ts, a[0]); j = bisect.bisect_right(ts, a[1]); out.append(pre[j] - pre[i])
    return out
def et_b(ops, args):
    rec, out = [], []
    for op, a in zip(ops, args):
        if op == "record": rec.append(a)
        else: out.append(sum(sc for t, sc in rec if a[0] <= t <= a[1]))
    return out
def etCase(m, T=10**9, S=10**9):
    ops, args, t = [], [], 0
    for _ in range(m):
        if t == 0 or R.random() < .5:
            t += ri(1, max(1, T // (m + 1))); ops.append("record"); args.append([t, ri(1, S)])
        else:
            a = ri(1, t + 3); ops.append("totalScore"); args.append([a, ri(a, t + 5)])
    return [ops, args]
check(examTracker, et_b, lambda: etCase(ri(1, 15), 40, 9))
P(3709, "examTracker", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Track exam scores over time. Operations come in `ops`, with arguments in `args` at the same index:

- `"record"` with `[time, score]`: record that a score was earned at `time`. Times of successive records strictly increase.
- `"totalScore"` with `[startTime, endTime]`: output the sum of recorded scores whose time lies in `[startTime, endTime]` (0 if none).

Return the outputs in order.

Constraints: 1 ≤ ops.length ≤ 800, 1 ≤ time ≤ 10⁹, 1 ≤ score ≤ 10⁹, 1 ≤ startTime ≤ endTime ≤ 10⁹ + 5.""", examTracker,
 [[["record", "totalScore", "record", "totalScore", "totalScore", "totalScore"], [[1, 98], [1, 1], [5, 99], [1, 3], [1, 5], [6, 9]]],
  [["totalScore", "record", "totalScore"], [[1, 10], [3, 7], [3, 3]]], [["record", "record", "totalScore"], [[2, 5], [4, 6], [1, 10]]]]
 + [etCase(ri(5, 60)) for _ in range(4)] + [etCase(800)])

def sumAndMultiply(s, queries):
    n = len(s); pre_s = [0] * (n + 1); pre_x = [0] * (n + 1); cnt = [0] * (n + 1)
    for i, ch in enumerate(s):
        d = ord(ch) - 48
        pre_s[i + 1] = pre_s[i] + d; cnt[i + 1] = cnt[i] + (d > 0)
        pre_x[i + 1] = (pre_x[i] * 10 + d) % MOD if d else pre_x[i]
    out = []
    for l, r in queries:
        k = cnt[r + 1] - cnt[l]
        x = (pre_x[r + 1] - pre_x[l] * pow(10, k, MOD)) % MOD
        out.append(x * (pre_s[r + 1] - pre_s[l]) % MOD)
    return out
def sam_b(s, queries):
    out = []
    for l, r in queries:
        t = s[l:r + 1].replace("0", ""); x = int(t) if t else 0
        out.append(x * sum(map(int, s[l:r + 1])) % MOD)
    return out
check(sumAndMultiply, sam_b, lambda: (lambda n: [word(n, "0012345789"), qs(n, 5)])(ri(1, 30)))
P(3756, "sumAndMultiply", [["s", "string"], ["queries", "number[][]"]], "number[]",
"""`s` is a string of digits. For each query `[l, r]`, take the substring `s[l..r]`: let `x` be the number formed by writing its non-zero digits in order (`x = 0` if there are none), and let `sum` be the sum of its digits. Return `x × sum` modulo 10⁹ + 7 for each query.

Constraints: 1 ≤ s.length ≤ 10⁴, s is digits, 1 ≤ queries.length ≤ 1000, 0 ≤ l ≤ r < s.length.""", sumAndMultiply,
 [["10203004", [[0, 7], [1, 3], [4, 6]]], ["1000", [[0, 3], [1, 1]]], ["9876543210", [[0, 9]]]]
 + [(lambda n: [word(n, "0123456789"), qs(n, 40)])(ri(1, 200)) for _ in range(4)] + [[word(10**4, "00123456789"), qs(10**4, 1000)]])

# ======================= Level 4: 2-D prefix sums =======================

def pre2(m):
    r, c = len(m), len(m[0]); p = [[0] * (c + 1) for _ in range(r + 1)]
    for i in range(r):
        for j in range(c): p[i + 1][j + 1] = m[i][j] + p[i][j + 1] + p[i + 1][j] - p[i][j]
    return p
def rect(p, r1, c1, r2, c2): return p[r2 + 1][c2 + 1] - p[r1][c2 + 1] - p[r2 + 1][c1] + p[r1][c1]

def sumRegion(matrix, queries):
    p = pre2(matrix); return [rect(p, *q) for q in queries]
def rq(r, c, m):
    out = []
    for _ in range(m):
        a, b = sorted([ri(0, r - 1), ri(0, r - 1)]); x, y = sorted([ri(0, c - 1), ri(0, c - 1)]); out.append([a, x, b, y])
    return out
P(304, "sumRegion", [["matrix", "number[][]"], ["queries", "number[][]"]], "number[]",
"""Answer many rectangle-sum queries on a fixed matrix. Each query `[row1, col1, row2, col2]` asks for the sum of the cells with `row1 ≤ r ≤ row2` and `col1 ≤ c ≤ col2`. Preprocess once so each query is O(1).

Constraints: 1 ≤ rows, cols ≤ 50, -10⁴ ≤ matrix[i][j] ≤ 10⁴, 1 ≤ queries.length ≤ 800.""", sumRegion,
 [[[[3, 0, 1, 4, 2], [5, 6, 3, 2, 1], [1, 2, 0, 1, 5], [4, 1, 0, 1, 7], [1, 0, 3, 0, 5]], [[2, 1, 4, 3], [1, 1, 2, 2], [1, 2, 2, 4]]],
  [[[5]], [[0, 0, 0, 0]]], [[[1, 2], [3, 4]], [[0, 0, 1, 1], [1, 0, 1, 1]]]]
 + [(lambda r, c: [grid(r, c, -10**4, 10**4), rq(r, c, 30)])(ri(1, 10), ri(1, 10)) for _ in range(4)]
 + [[grid(50, 50, -10**4, 10**4), rq(50, 50, 800)]])

def matrixBlockSum(mat, k):
    r, c = len(mat), len(mat[0]); p = pre2(mat)
    return [[rect(p, max(0, i - k), max(0, j - k), min(r - 1, i + k), min(c - 1, j + k)) for j in range(c)] for i in range(r)]
def mbs_b(mat, k):
    r, c = len(mat), len(mat[0])
    return [[sum(mat[a][b] for a in range(r) for b in range(c) if abs(a - i) <= k and abs(b - j) <= k) for j in range(c)] for i in range(r)]
check(matrixBlockSum, mbs_b, lambda: [grid(ri(1, 5), ri(1, 5), 0, 9), ri(1, 3)])
P(1314, "matrixBlockSum", [["mat", "number[][]"], ["k", "number"]], "number[][]",
"""Return a matrix of the same size where cell `(i, j)` holds the sum of every `mat[r][c]` with `|r - i| ≤ k` and `|c - j| ≤ k` (cells outside the matrix are ignored).

Constraints: 1 ≤ rows, cols ≤ 50, 1 ≤ k ≤ 50, 1 ≤ mat[i][j] ≤ 100.""", matrixBlockSum,
 [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 1], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]], 2], [[[5]], 1]]
 + [[grid(ri(1, 10), ri(1, 10), 1, 100), ri(1, 4)] for _ in range(4)] + [[grid(50, 50, 1, 100), 7]])

def maxSideLength(mat, threshold):
    r, c = len(mat), len(mat[0]); p = pre2(mat); best = 0
    for i in range(r):
        for j in range(c):
            while i - best >= 0 and j - best >= 0 and rect(p, i - best, j - best, i, j) <= threshold: best += 1
    return best
def msl_b(mat, threshold):
    r, c = len(mat), len(mat[0]); best = 0
    for k in range(1, min(r, c) + 1):
        if any(sum(mat[a][b] for a in range(i, i + k) for b in range(j, j + k)) <= threshold for i in range(r - k + 1) for j in range(c - k + 1)): best = k
    return best
check(maxSideLength, msl_b, lambda: [grid(ri(1, 5), ri(1, 5), 0, 9), ri(0, 40)])
P(1292, "maxSideLength", [["mat", "number[][]"], ["threshold", "number"]], "number",
"""Return the largest side length of a square sub-grid whose sum is at most `threshold`, or 0 if no such square exists.

Constraints: 1 ≤ rows, cols ≤ 80, 0 ≤ mat[i][j] ≤ 10⁴, 0 ≤ threshold ≤ 10⁵.""", maxSideLength,
 [[[[1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2], [1, 1, 3, 2, 4, 3, 2]], 4], [[[2, 2, 2, 2, 2]] * 5, 1], [[[0]], 0]]
 + [[grid(ri(1, 12), ri(1, 12), 0, 30), ri(0, 300)] for _ in range(4)] + [[grid(80, 80, 0, 20), 3000]])

def largestMagicSquare(g):
    r, c = len(g), len(g[0])
    for k in range(min(r, c), 1, -1):
        for i in range(r - k + 1):
            for j in range(c - k + 1):
                t = sum(g[i][j:j + k]); ok = True
                for a in range(i, i + k):
                    if sum(g[a][j:j + k]) != t: ok = False; break
                if ok:
                    for b in range(j, j + k):
                        if sum(g[a][b] for a in range(i, i + k)) != t: ok = False; break
                if ok and sum(g[i + d][j + d] for d in range(k)) == t and sum(g[i + d][j + k - 1 - d] for d in range(k)) == t: return k
    return 1
def magic(k):
    # k x k square with all row/col/diagonal sums equal: the constant matrix plus a zero-sum pattern
    v = ri(1, 50); return [[v] * k for _ in range(k)]
def embed(gr, sq, i, j):
    for a in range(len(sq)):
        for b in range(len(sq)): gr[i + a][j + b] = sq[a][b]
    return gr
P(1895, "largestMagicSquare", [["grid", "number[][]"]], "number",
"""A k × k magic square is a sub-grid where every row sum, every column sum and both diagonal sums are equal (the numbers need not be distinct). Every 1 × 1 sub-grid is magic. Return the largest `k` for which `grid` contains a k × k magic square.

Constraints: 1 ≤ rows, cols ≤ 30, 1 ≤ grid[i][j] ≤ 10⁶.""", largestMagicSquare,
 [[[[7, 1, 4, 5, 6], [2, 5, 1, 6, 4], [1, 5, 4, 3, 2], [1, 2, 7, 3, 4]]], [[[5, 1, 3, 1], [9, 3, 3, 1], [1, 3, 3, 8]]], [[[3]]],
  [[[2, 7, 6], [9, 5, 1], [4, 3, 8]]], [[[8, 1, 6, 1], [3, 5, 7, 1], [4, 9, 2, 1]]]]
 + [[grid(ri(1, 8), ri(1, 8), 1, 3)] for _ in range(3)]
 + [[embed(grid(30, 30, 1, 10**6), magic(6), 10, 17)], [embed(grid(25, 30, 1, 10**6), [[2, 7, 6], [9, 5, 1], [4, 3, 8]], 20, 2)]])

def maxSumHourglass(g):
    r, c = len(g), len(g[0])
    return max(sum(g[i][j:j + 3]) + g[i + 1][j + 1] + sum(g[i + 2][j:j + 3]) for i in range(r - 2) for j in range(c - 2))
P(2428, "maxSum", [["grid", "number[][]"]], "number",
"""An hourglass is a 3 × 3 sub-grid with the middle row's two side cells removed: three cells on top, the centre cell, three cells on the bottom. Return the largest hourglass sum in `grid`.

Constraints: 3 ≤ rows, cols ≤ 80, 0 ≤ grid[i][j] ≤ 10⁶.""", maxSumHourglass,
 [[[[6, 2, 1, 3], [4, 2, 1, 5], [9, 2, 8, 7], [4, 1, 2, 9]]], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[0, 0, 0]] * 3]]
 + [[grid(ri(3, 10), ri(3, 10), 0, 10**6)] for _ in range(4)] + [[grid(60, 60, 0, 10**6)]])

def countSubmatrices3070(g, k):
    p = pre2(g); return sum(1 for i in range(len(g)) for j in range(len(g[0])) if p[i + 1][j + 1] <= k)
P(3070, "countSubmatrices", [["grid", "number[][]"], ["k", "number"]], "number",
"""Count the sub-grids that contain the top-left cell of `grid` (so they are fixed by their bottom-right corner) and whose sum is at most `k`.

Constraints: 1 ≤ rows, cols ≤ 80, 0 ≤ grid[i][j] ≤ 1000, 1 ≤ k ≤ 10⁹.""", countSubmatrices3070,
 [[[[7, 6, 3], [6, 6, 1]], 18], [[[7, 2, 9], [1, 5, 0], [2, 6, 6]], 20], [[[5]], 4]]
 + [[grid(ri(1, 10), ri(1, 10), 0, 1000), ri(1, 20000)] for _ in range(4)] + [[grid(80, 80, 0, 1000), 10**6]])

def numberOfSubmatrices3212(g):
    r, c = len(g), len(g[0])
    px = pre2([[ch == "X" for ch in row] for row in g]); py = pre2([[ch == "Y" for ch in row] for row in g])
    return sum(1 for i in range(r) for j in range(c) if px[i + 1][j + 1] and px[i + 1][j + 1] == py[i + 1][j + 1])
P(3212, "numberOfSubmatrices", [["grid", "string[][]"]], "number",
"""Each cell of `grid` is `"X"`, `"Y"` or `"."`. Count the sub-grids that contain the top-left cell, hold as many `"X"` as `"Y"`, and hold at least one `"X"`.

Constraints: 1 ≤ rows, cols ≤ 50, grid[i][j] is "X", "Y" or ".".""", numberOfSubmatrices3212,
 [[[["X", "Y", "."], ["Y", ".", "."]]], [[["X", "X"], ["X", "Y"]]], [[[".", "."], [".", "."]]]]
 + [[[[R.choice("XY.") for _ in range(c)] for _ in range(r)]] for r, c in [(ri(1, 8), ri(1, 8)) for _ in range(4)]]
 + [[[[R.choice("XY.") for _ in range(50)] for _ in range(50)]]])

def maxTrailingZeros(g):
    r, c = len(g), len(g[0])
    def f(x, p):
        k = 0
        while x % p == 0: x //= p; k += 1
        return k
    two = [[f(x, 2) for x in row] for row in g]; five = [[f(x, 5) for x in row] for row in g]
    def rows_pre(a): return [[0] + list(accumulate(row)) for row in a]
    def cols_pre(a): return [[0] + list(accumulate(a[i][j] for i in range(r))) for j in range(c)]
    r2, r5, c2, c5 = rows_pre(two), rows_pre(five), cols_pre(two), cols_pre(five)
    best = 0
    for i in range(r):
        for j in range(c):
            L = (r2[i][j + 1], r5[i][j + 1]); Rt = (r2[i][c] - r2[i][j], r5[i][c] - r5[i][j])
            U = (c2[j][i], c5[j][i]); D = (c2[j][r] - c2[j][i + 1], c5[j][r] - c5[j][i + 1])
            for h in (L, Rt):
                for v in (U, D):
                    best = max(best, min(h[0] + v[0], h[1] + v[1]))
    return best
def mtz_b(g):
    r, c = len(g), len(g[0]); best = 0
    def tz(x):
        k = 0
        while x % 10 == 0: x //= 10; k += 1
        return k
    for i in range(r):
        for j in range(c):
            arms_h = [g[i][:j], g[i][j + 1:]]; arms_v = [[g[a][j] for a in range(i)], [g[a][j] for a in range(i + 1, r)]]
            for h in arms_h:
                for v in arms_v:
                    for a in range(len(h) + 1):
                        hh = h[len(h) - a:] if h is arms_h[0] else h[:a]
                        for b in range(len(v) + 1):
                            vv = v[len(v) - b:] if v is arms_v[0] else v[:b]
                            pr = g[i][j]
                            for x in hh + vv: pr *= x
                            best = max(best, tz(pr))
    return best
check(maxTrailingZeros, mtz_b, lambda: [grid(ri(1, 4), ri(1, 4), 1, 50)], 150)
P(2245, "maxTrailingZeros", [["grid", "number[][]"]], "number",
"""A cornered path is a sequence of adjacent cells that moves in one direction (horizontal or vertical), then optionally turns once into the other orientation and keeps going, never revisiting a cell. Its product is the product of all its cells. Return the largest number of trailing zeros that the product of any cornered path can have.

Constraints: 1 ≤ rows, cols ≤ 60, 1 ≤ grid[i][j] ≤ 1000.""", maxTrailingZeros,
 [[[[23, 17, 15, 3, 20], [8, 1, 20, 27, 11], [9, 4, 6, 2, 21], [40, 9, 1, 10, 6], [22, 7, 4, 5, 3]]], [[[4, 3, 2], [7, 6, 1], [8, 8, 8]]], [[[10]]]]
 + [[grid(ri(1, 10), ri(1, 10), 1, 1000)] for _ in range(4)] + [[grid(60, 60, 1, 1000)]])

def getBiggestThree(g):
    r, c = len(g), len(g[0]); s = set()
    for i in range(r):
        for j in range(c):
            s.add(g[i][j]); k = 1
            while i + 2 * k < r and j - k >= 0 and j + k < c:
                t = 0
                for d in range(k):
                    t += g[i + d][j + d] + g[i + k + d][j + k - d] + g[i + 2 * k - d][j - d] + g[i + k - d][j - k + d]
                s.add(t); k += 1
    return sorted(s, reverse=True)[:3]
P(1878, "getBiggestThree", [["grid", "number[][]"]], "number[]",
"""A rhombus is a square rotated 45°, drawn on the grid: its four corners lie on cells, and its sum is the sum of the cells on its border only. A single cell is a rhombus of size zero. Return the three largest distinct rhombus sums in decreasing order, or all of them if there are fewer than three.

Constraints: 1 ≤ rows, cols ≤ 30, 1 ≤ grid[i][j] ≤ 10⁵.""", getBiggestThree,
 [[[[3, 4, 5, 1, 3], [3, 3, 4, 2, 3], [20, 30, 200, 40, 10], [1, 5, 5, 4, 1], [4, 3, 2, 2, 5]]], [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[7, 7, 7]]]]
 + [[grid(ri(1, 8), ri(1, 8), 1, 20)] for _ in range(4)] + [[grid(30, 30, 1, 10**5)]])

def canPartitionGrid(g):
    tot = sum(map(sum, g)); s = 0
    for row in g[:-1]:
        s += sum(row)
        if 2 * s == tot: return True
    s = 0
    for j in range(len(g[0]) - 1):
        s += sum(row[j] for row in g)
        if 2 * s == tot: return True
    return False
P(3546, "canPartitionGrid", [["grid", "number[][]"]], "boolean",
"""Decide whether one straight cut, either between two rows or between two columns, splits `grid` into two non-empty parts with equal sums.

Constraints: 1 ≤ rows, cols ≤ 60, 1 ≤ grid[i][j] ≤ 10⁵.""", canPartitionGrid,
 [[[[1, 4], [2, 3]]], [[[1, 3], [2, 4]]], [[[5]]], [[[2, 2]]], [[[1], [2], [1]]]]
 + [[grid(ri(1, 6), ri(1, 6), 1, 3)] for _ in range(4)] + [[grid(60, 60, 1, 10**5)], [[[7] * 50 for _ in range(60)]]])

def canPartitionGrid2(g):
    def horiz(g):
        r, c = len(g), len(g[0]); tot = sum(map(sum, g))
        top = Counter(); bot = Counter(x for row in g for x in row); s = 0
        for i in range(r - 1):
            for x in g[i]: top[x] += 1; bot[x] -= 1
            s += sum(g[i]); b = tot - s
            if s == b: return True
            d = s - b
            if d > 0:   # remove d from top part rows 0..i
                h = i + 1
                if c == 1:
                    if g[0][0] == d or g[i][0] == d: return True
                elif h == 1:
                    if g[0][0] == d or g[0][c - 1] == d: return True
                elif top[d] > 0: return True
            else:
                d = -d; h = r - 1 - i
                if c == 1:
                    if g[i + 1][0] == d or g[r - 1][0] == d: return True
                elif h == 1:
                    if g[r - 1][0] == d or g[r - 1][c - 1] == d: return True
                elif bot[d] > 0: return True
        return False
    t = [list(x) for x in zip(*g)]
    return horiz(g) or horiz(t)
def cpg2_b(g):
    r, c = len(g), len(g[0])
    def conn(cells):
        cells = set(cells)
        if not cells: return False
        st = [next(iter(cells))]; seen = {st[0]}
        while st:
            a, b = st.pop()
            for nb in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                if nb in cells and nb not in seen: seen.add(nb); st.append(nb)
        return len(seen) == len(cells)
    parts = []
    for i in range(1, r): parts.append(([(a, b) for a in range(i) for b in range(c)], [(a, b) for a in range(i, r) for b in range(c)]))
    for j in range(1, c): parts.append(([(a, b) for a in range(r) for b in range(j)], [(a, b) for a in range(r) for b in range(j, c)]))
    for A, B in parts:
        sa, sb = sum(g[a][b] for a, b in A), sum(g[a][b] for a, b in B)
        if sa == sb: return True
        for X, Y, sx, sy in ((A, B, sa, sb), (B, A, sb, sa)):
            for cell in X:
                if sx - g[cell[0]][cell[1]] == sy and conn([x for x in X if x != cell]): return True
    return False
check(canPartitionGrid2, cpg2_b, lambda: [grid(ri(1, 4), ri(1, 4), 1, 4)], 600)
P(3548, "canPartitionGrid", [["grid", "number[][]"]], "boolean",
"""Decide whether one straight cut, either between two rows or between two columns, splits `grid` into two non-empty parts such that either their sums are equal, or they become equal after discounting (removing) at most one cell from one of the parts. A part that loses a cell must still be connected: its remaining cells must all be reachable from each other through up/down/left/right steps within the part.

Constraints: 1 ≤ rows, cols ≤ 60, 1 ≤ grid[i][j] ≤ 10⁵.""", canPartitionGrid2,
 [[[[1, 4], [2, 3]]], [[[1, 2], [3, 4]]], [[[1, 2, 4], [2, 3, 5]]], [[[4, 1, 8], [3, 2, 6]]], [[[5]]], [[[1], [5], [3], [1]]]]
 + [[grid(ri(1, 6), ri(1, 6), 1, 4)] for _ in range(4)] + [[grid(60, 60, 1, 10**5)], [grid(1, 60, 1, 5)]])

def kthLargestValue(matrix, k):
    r, c = len(matrix), len(matrix[0]); p = [[0] * (c + 1) for _ in range(r + 1)]; vals = []
    for i in range(r):
        for j in range(c):
            p[i + 1][j + 1] = matrix[i][j] ^ p[i][j + 1] ^ p[i + 1][j] ^ p[i][j]; vals.append(p[i + 1][j + 1])
    return sorted(vals, reverse=True)[k - 1]
def klv_b(matrix, k):
    r, c = len(matrix), len(matrix[0]); vals = []
    for a in range(r):
        for b in range(c):
            v = 0
            for i in range(a + 1):
                for j in range(b + 1): v ^= matrix[i][j]
            vals.append(v)
    return sorted(vals)[::-1][k - 1]
check(kthLargestValue, klv_b, lambda: (lambda r, c: [grid(r, c, 0, 15), ri(1, r * c)])(ri(1, 4), ri(1, 4)))
P(1738, "kthLargestValue", [["matrix", "number[][]"], ["k", "number"]], "number",
"""The value of coordinate `(a, b)` is the XOR of every `matrix[i][j]` with `i ≤ a` and `j ≤ b`. Return the `k`-th largest value over all coordinates (counting from 1, duplicates counted separately).

Constraints: 1 ≤ rows, cols ≤ 60, 0 ≤ matrix[i][j] ≤ 10⁶, 1 ≤ k ≤ rows × cols.""", kthLargestValue,
 [[[[5, 2], [1, 6]], 1], [[[5, 2], [1, 6]], 2], [[[5, 2], [1, 6]], 3], [[[0]], 1]]
 + [(lambda r, c: [grid(r, c, 0, 10**6), ri(1, r * c)])(ri(1, 10), ri(1, 10)) for _ in range(3)] + [[grid(60, 60, 0, 10**6), 1800]])

def rangeAddQueries(n, queries):
    d = [[0] * (n + 1) for _ in range(n + 1)]
    for r1, c1, r2, c2 in queries:
        d[r1][c1] += 1; d[r1][c2 + 1] -= 1; d[r2 + 1][c1] -= 1; d[r2 + 1][c2 + 1] += 1
    out = [[0] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            out[i][j] = d[i][j] + (out[i - 1][j] if i else 0) + (out[i][j - 1] if j else 0) - (out[i - 1][j - 1] if i and j else 0)
    return out
def raq_b(n, queries):
    m = [[0] * n for _ in range(n)]
    for r1, c1, r2, c2 in queries:
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1): m[i][j] += 1
    return m
check(rangeAddQueries, raq_b, lambda: (lambda n: [n, rq(n, n, 4)])(ri(1, 6)))
P(2536, "rangeAddQueries", [["n", "number"], ["queries", "number[][]"]], "number[][]",
"""Start with an n × n matrix of zeros. Each query `[row1, col1, row2, col2]` adds 1 to every cell with `row1 ≤ r ≤ row2` and `col1 ≤ c ≤ col2`. Return the matrix after all queries.

Constraints: 1 ≤ n ≤ 60, 1 ≤ queries.length ≤ 1000.""", rangeAddQueries,
 [[3, [[1, 1, 2, 2], [0, 0, 1, 1]]], [2, [[0, 0, 1, 1]]], [1, [[0, 0, 0, 0], [0, 0, 0, 0]]]]
 + [(lambda n: [n, rq(n, n, ri(1, 30))])(ri(1, 10)) for _ in range(4)] + [[60, rq(60, 60, 1000)]])

def possibleToStamp(g, h, w):
    r, c = len(g), len(g[0]); p = pre2(g); d = [[0] * (c + 2) for _ in range(r + 2)]
    for i in range(r - h + 1):
        for j in range(c - w + 1):
            if rect(p, i, j, i + h - 1, j + w - 1) == 0:
                d[i][j] += 1; d[i][j + w] -= 1; d[i + h][j] -= 1; d[i + h][j + w] += 1
    cov = [[0] * (c + 1) for _ in range(r + 1)]
    for i in range(r):
        for j in range(c):
            cov[i + 1][j + 1] = d[i][j] + cov[i][j + 1] + cov[i + 1][j] - cov[i][j]
            if g[i][j] == 0 and cov[i + 1][j + 1] == 0: return False
    return True
def pts_b(g, h, w):
    r, c = len(g), len(g[0]); cov = [[0] * c for _ in range(r)]
    for i in range(r - h + 1):
        for j in range(c - w + 1):
            if all(g[a][b] == 0 for a in range(i, i + h) for b in range(j, j + w)):
                for a in range(i, i + h):
                    for b in range(j, j + w): cov[a][b] = 1
    return all(g[a][b] or cov[a][b] for a in range(r) for b in range(c))
check(possibleToStamp, pts_b, lambda: [[[int(R.random() < .2) for _ in range(5)] for _ in range(5)], ri(1, 3), ri(1, 3)], 400)
P(2132, "possibleToStamp", [["grid", "number[][]"], ["stampHeight", "number"], ["stampWidth", "number"]], "boolean",
"""In a binary grid, 1 marks an occupied cell. You may place any number of `stampHeight × stampWidth` stamps (not rotated). A stamp must lie fully inside the grid and cover no occupied cell; stamps may overlap each other. Decide whether every empty cell can be covered by at least one stamp.

Constraints: 1 ≤ rows, cols ≤ 80, 1 ≤ stampHeight, stampWidth ≤ 80.""", possibleToStamp,
 [[[[1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]], 4, 3], [[[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]], 2, 2], [[[1]], 2, 2],
  [[[0, 0], [0, 0]], 2, 2]]
 + [[[[int(R.random() < .1) for _ in range(8)] for _ in range(8)], ri(1, 3), ri(1, 3)] for _ in range(4)]
 + [[[[int(i % 7 == 6 and j % 9 == 8) for j in range(80)] for i in range(80)], 3, 4], [[[int(i % 7 == 6) for j in range(80)] for i in range(80)], 6, 80]])

def maxSumSubmatrix(matrix, k):
    r, c = len(matrix), len(matrix[0]); best = -10**18
    for top in range(r):
        col = [0] * c
        for bot in range(top, r):
            for j in range(c): col[j] += matrix[bot][j]
            seen = [0]; s = 0
            for x in col:
                s += x; i = bisect.bisect_left(seen, s - k)
                if i < len(seen): best = max(best, s - seen[i])
                bisect.insort(seen, s)
    return best
def mss_b(matrix, k):
    r, c = len(matrix), len(matrix[0]); best = -10**18
    for a in range(r):
        for b in range(a, r):
            for x in range(c):
                for y in range(x, c):
                    s = sum(matrix[i][j] for i in range(a, b + 1) for j in range(x, y + 1))
                    if s <= k: best = max(best, s)
    return best
def mssCase(r, c, lo, hi):
    m = grid(r, c, lo, hi); return [m, ri(min(min(row) for row in m), 3 * hi)]
check(maxSumSubmatrix, mss_b, lambda: mssCase(ri(1, 4), ri(1, 4), -5, 5))
P(363, "maxSumSubmatrix", [["matrix", "number[][]"], ["k", "number"]], "number",
"""Return the largest sum of a rectangular sub-grid of `matrix` that is no larger than `k`. Some rectangle is guaranteed to qualify.

Constraints: 1 ≤ rows, cols ≤ 40, -100 ≤ matrix[i][j] ≤ 100, -10⁵ ≤ k ≤ 10⁵.""", maxSumSubmatrix,
 [[[[1, 0, 1], [0, -2, 3]], 2], [[[2, 2, -1]], 3], [[[-3]], -3], [[[5, -4, -3, 4], [-3, -4, 4, 5], [5, 1, 5, -4]], 8]]
 + [mssCase(ri(1, 10), ri(1, 10), -100, 100) for _ in range(3)] + [mssCase(40, 40, -100, 100)])

dump(__file__)

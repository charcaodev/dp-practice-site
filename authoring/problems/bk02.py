from pk import *

def S(f):
    """sort an answer that is a list of solutions (for check against brute force)"""
    return lambda *a: sorted(f(*a))

# ---------------- 77 Combinations ----------------
def combine(n, k):
    res, cur = [], []
    def go(start):
        if len(cur) == k: res.append(cur[:]); return
        for x in range(start, n - (k - len(cur)) + 2):
            cur.append(x); go(x + 1); cur.pop()
    go(1)
    return res
def combine_b(n, k):
    return sorted(list(c) for c in combinations(range(1, n + 1), k))
check(S(combine), combine_b, lambda: (lambda n: [n, ri(1, n)])(ri(1, 9)))
assert sorted(combine(4, 2)) == [[1, 2], [1, 3], [1, 4], [2, 3], [2, 4], [3, 4]]

P(77, "combine", [["n", "number"], ["k", "number"]], "number[][]",
"""Return every way to choose `k` different numbers from `1, 2, ..., n`.

Variant: each number may be used at most once, and there are no duplicates to choose from. A combination is a set, so `[1, 2]` and `[2, 1]` are the same combination and must appear only once.

Write each combination in increasing order. The combinations themselves may be listed in any order.

Constraints: 1 ≤ n ≤ 12, 1 ≤ k ≤ n.""", combine,
 [[4, 2], [3, 3], [5, 1], [1, 1], [12, 12], [12, 1], [6, 3], [7, 4], [9, 2], [10, 7], [11, 3], [12, 3]],
 cmp="sorted")

# ---------------- 39 Combination Sum ----------------
def combinationSum(candidates, target):
    c = sorted(candidates); res, cur = [], []
    def go(i, rem):
        if rem == 0: res.append(cur[:]); return
        for j in range(i, len(c)):
            if c[j] > rem: break
            cur.append(c[j]); go(j, rem - c[j]); cur.pop()   # j, not j + 1: reuse allowed
    go(0, target)
    return res
def cs_b(candidates, target):
    c = sorted(candidates); out = set()
    # enumerate multiplicity vectors directly
    ranges = [range(target // x + 1) for x in c]
    for mult in product(*ranges):
        if sum(m * x for m, x in zip(mult, c)) == target:
            out.add(tuple(x for m, x in zip(mult, c) for _ in range(m)))
    return sorted(list(t) for t in out)
check(S(combinationSum), cs_b, lambda: [R.sample(range(2, 13), ri(1, 4)), ri(1, 20)])
assert sorted(combinationSum([2, 3, 6, 7], 7)) == [[2, 2, 3], [7]]

P(39, "combinationSum", [["candidates", "number[]"], ["target", "number"]], "number[][]",
"""You are given an array of **distinct** positive integers `candidates` and a positive integer `target`. Return every combination of candidates whose sum is exactly `target`.

Variant: each candidate may be used **any number of times**, and the input has no duplicates. Two combinations are the same if they use every value the same number of times, so each combination must appear only once.

Write each combination in non-decreasing order. The combinations themselves may be listed in any order. If there is none, return an empty list.

Constraints: 1 ≤ candidates.length ≤ 30, 2 ≤ candidates[i] ≤ 40, all candidates are distinct, 1 ≤ target ≤ 35.""", combinationSum,
 [[[2, 3, 6, 7], 7], [[3, 5], 11], [[4, 6], 5], [[2], 1], [[7], 35], [[2, 3, 5], 8],
  [[8, 3, 2, 10], 20], [list(range(2, 32)), 31], [list(range(10, 40)), 35], [[5, 6, 7, 8, 9, 10, 11, 12], 35],
  [R.sample(range(2, 41), 15), 30], [[2, 3, 4], 25]],
 cmp="sorted")

# ---------------- 40 Combination Sum II ----------------
def combinationSum2(candidates, target):
    c = sorted(candidates); res, cur = [], []
    def go(i, rem):
        if rem == 0: res.append(cur[:]); return
        for j in range(i, len(c)):
            if j > i and c[j] == c[j - 1]: continue   # skip equal values at the same depth
            if c[j] > rem: break
            cur.append(c[j]); go(j + 1, rem - c[j]); cur.pop()
    go(0, target)
    return res
def cs2_b(candidates, target):
    n = len(candidates); out = set()
    for m in range(1 << n):
        pick = [candidates[i] for i in range(n) if m >> i & 1]
        if sum(pick) == target: out.add(tuple(sorted(pick)))
    return sorted(list(t) for t in out)
check(S(combinationSum2), cs2_b, lambda: [arr(ri(1, 12), 1, 6), ri(1, 15)])
assert sorted(combinationSum2([10, 1, 2, 7, 6, 1, 5], 8)) == [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]

P(40, "combinationSum2", [["candidates", "number[]"], ["target", "number"]], "number[][]",
"""You are given an array of positive integers `candidates`, which **may contain duplicates**, and a positive integer `target`. Return every combination of candidates whose sum is exactly `target`.

Variant: each array element may be used **at most once** (a value that appears twice in the array may be used up to twice), and the input may contain duplicates. Combinations are compared as multisets of values, so each distinct combination must appear only once even if it can be formed from different positions.

Write each combination in non-decreasing order. The combinations themselves may be listed in any order. If there is none, return an empty list.

Constraints: 1 ≤ candidates.length ≤ 100, 1 ≤ candidates[i] ≤ 50, 1 ≤ target ≤ 30.""", combinationSum2,
 [[[10, 1, 2, 7, 6, 1, 5], 8], [[2, 5, 2, 1, 2], 5], [[3, 3, 3], 5], [[1], 1], [[1] * 100, 30],
  [[4, 4, 2, 2, 2, 6], 8], [list(range(1, 51)) + list(range(1, 51)), 12], [arr(100, 1, 50), 30],
  [arr(100, 1, 10), 18], [arr(40, 1, 20), 30], [[50] * 10, 30], [arr(12, 1, 6), 14]],
 cmp="sorted")

# ---------------- 216 Combination Sum III ----------------
def combinationSum3(k, n):
    res, cur = [], []
    def go(start, rem):
        if len(cur) == k:
            if rem == 0: res.append(cur[:])
            return
        for x in range(start, 10):
            if x > rem: break
            cur.append(x); go(x + 1, rem - x); cur.pop()
    go(1, n)
    return res
def cs3_b(k, n):
    return sorted(list(c) for c in combinations(range(1, 10), k) if sum(c) == n)
check(S(combinationSum3), cs3_b, lambda: [ri(2, 9), ri(1, 60)])
assert combinationSum3(3, 7) == [[1, 2, 4]]

P(216, "combinationSum3", [["k", "number"], ["n", "number"]], "number[][]",
"""Return every set of exactly `k` numbers chosen from `1` to `9` whose sum is `n`.

Variant: each digit `1`–`9` may be used **at most once**, and there are no duplicates to choose from. Each set must appear only once.

Write each set in increasing order. The sets themselves may be listed in any order. If there is none, return an empty list.

Constraints: 2 ≤ k ≤ 9, 1 ≤ n ≤ 60.""", combinationSum3,
 [[3, 7], [3, 9], [4, 1], [9, 45], [9, 44], [2, 17], [2, 18], [4, 20], [5, 25], [3, 15], [6, 30], [2, 60], [7, 35]],
 cmp="sorted")

# ---------------- 254 Factor Combinations ----------------
def getFactors(n):
    res, cur = [], []
    def go(m, start):
        f = start
        while f * f <= m:
            if m % f == 0:
                cur.append(f); res.append(cur + [m // f]); go(m // f, f); cur.pop()
            f += 1
    go(n, 2)
    return res
def gf_b(n):
    out = set()
    def go(m, path):
        if m == 1:
            if len(path) >= 2: out.add(tuple(sorted(path)))
            return
        for d in range(2, m + 1):
            if m % d == 0: go(m // d, path + [d])
    go(n, [])
    return sorted(list(t) for t in out)
check(S(getFactors), gf_b, lambda: [ri(1, 200)])
assert sorted(getFactors(12)) == [[2, 2, 3], [2, 6], [3, 4]]

P(254, "getFactors", [["n", "number"]], "number[][]",
"""Write the positive integer `n` as a product of two or more integer factors, each between `2` and `n - 1` inclusive. Return every such factorization.

Variant: a factor value may be used any number of times, and factorizations that differ only in the order of factors are the same, so each must appear only once.

Write each factorization with its factors in non-decreasing order. The factorizations themselves may be listed in any order. If there is none (for example when `n` is 1 or prime), return an empty list.

Constraints: 1 ≤ n ≤ 5000.""", getFactors,
 [[12], [32], [37], [1], [2], [4], [36], [100], [97], [720], [1024], [2310], [4096], [5000]],
 cmp="sorted")

# ---------------- 1286 Iterator for Combination ----------------
def combIter(ops, args):
    out = []; idx = None; chars = ""; done = True
    for op, a in zip(ops, args):
        if op == "CombinationIterator":
            chars, L = a[0], int(a[1]); idx = list(range(L)); done = False
        elif op == "hasNext":
            out.append("true" if not done else "false")
        else:
            out.append("".join(chars[i] for i in idx))
            n, L = len(chars), len(idx); i = L - 1
            while i >= 0 and idx[i] == n - L + i: i -= 1
            if i < 0: done = True
            else:
                idx[i] += 1
                for j in range(i + 1, L): idx[j] = idx[j - 1] + 1
    return out
def combIter_b(ops, args):
    out = []; lst = []; p = 0
    for op, a in zip(ops, args):
        if op == "CombinationIterator":
            lst = sorted("".join(c) for c in combinations(a[0], int(a[1]))); p = 0
        elif op == "hasNext": out.append("true" if p < len(lst) else "false")
        else: out.append(lst[p]); p += 1
    return out
def gen_ci(nmax, calls):
    n = ri(1, nmax); chars = "".join(sorted(R.sample("abcdefghijklmnopqrstuvwxyz", n))); L = ri(1, n)
    total = math.comb(n, L); ops = ["CombinationIterator"]; args = [[chars, str(L)]]; used = 0
    for _ in range(calls):
        if used < total and R.random() < .6: ops.append("next"); args.append([]); used += 1
        else: ops.append("hasNext"); args.append([])
    return [ops, args]
check(combIter, combIter_b, lambda: gen_ci(7, ri(1, 40)))

P(1286, "combinationIterator", [["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Simulate an iterator over combinations. `ops[i]` is an operation and `args[i]` holds its arguments as strings:

- `"CombinationIterator"` with `[characters, combinationLength]`: `characters` is a string of distinct lowercase letters in sorted order. The iterator will produce every way to choose `combinationLength` of these letters (each letter used at most once), each written with its letters in the original order, in lexicographic order. Always the first operation; it produces no output.
- `"next"` with `[]`: output the next combination.
- `"hasNext"` with `[]`: output `"true"` if a further combination remains, otherwise `"false"`.

Return the outputs of the `next` and `hasNext` operations, in order. `next` is only called when a combination remains.

Constraints: 1 ≤ combinationLength ≤ characters.length ≤ 15, 2 ≤ ops.length ≤ 301.""", combIter,
 [[["CombinationIterator", "next", "hasNext", "next", "hasNext", "next", "hasNext"], [["abc", "2"], [], [], [], [], [], []]],
  [["CombinationIterator", "hasNext", "next", "hasNext"], [["xyz", "3"], [], [], []]],
  [["CombinationIterator", "next", "next", "next", "next", "hasNext"], [["abcd", "1"], [], [], [], [], []]],
  [["CombinationIterator", "hasNext", "next", "hasNext"], [["q", "1"], [], [], []]]] +
 [gen_ci(8, ri(5, 60)) for _ in range(4)] +
 [[["CombinationIterator"] + ["next"] * 150 + ["hasNext"] * 150, [["abcdefghijklmno", "7"]] + [[]] * 300],
  [["CombinationIterator"] + ["next", "hasNext"] * 150, [["bcdfghjklmnpqrs", "13"]] + [[]] * 300]])

# ---------------- 3669 Balanced K-Factor Decomposition ----------------
def minDifference(n, k):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    best = [None, None]; cur = []
    def go(m, start, left):
        if left == 1:
            if m >= start:
                cand = cur + [m]; d = m - cand[0]
                if best[0] is None or d < best[0]: best[0], best[1] = d, cand
            return
        for d in divs:
            if d < start: continue
            if d ** left > m: break          # remaining factors are all ≥ d
            if m % d == 0:
                if best[0] is not None and cur and d - cur[0] >= best[0]: break
                cur.append(d); go(m // d, d, left - 1); cur.pop()
    go(n, 1, k)
    return best[1]
def md_b(n, k):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    cands = [sorted(t) for t in product(divs, repeat=k) if math.prod(t) == n]
    return min(cands, key=lambda c: (c[-1] - c[0], c))
check(minDifference, md_b, lambda: [ri(4, 300), ri(2, 4)])
check(minDifference, md_b, lambda: [ri(4, 100), 5], n=40)
assert minDifference(100, 2) == [10, 10]
assert minDifference(44, 3) == [2, 2, 11]

P(3669, "minDifference", [["n", "number"], ["k", "number"]], "number[]",
"""Split the integer `n` into exactly `k` positive integers whose product is `n`. Among all such splits, choose one where the difference between the largest and the smallest of the `k` numbers is as small as possible.

Variant: the same value may be used several times (`1` is allowed too), and the order of the numbers does not matter.

Return the chosen split as a list in non-decreasing order. If several splits reach the smallest difference, return the lexicographically smallest of those lists.

Constraints: 4 ≤ n ≤ 10⁵, 2 ≤ k ≤ 5.""", minDifference,
 [[100, 2], [44, 3], [7, 2], [64, 3], [4, 5], [360, 4], [97, 3], [30030, 5], [65536, 5], [99991, 2],
  [83160, 4], [100000, 5], [ri(4, 10**5), 3], [ri(4, 10**5), 4], [2 * 3 * 5 * 7 * 11 * 13, 3]])

# ---------------- 2178 Maximum Split of Positive Even Integers ----------------
def maximumEvenSplit(finalSum):
    if finalSum % 2: return []
    res = []; x = 2; rem = finalSum
    while rem - x > x:       # keep x only if what is left is still a larger, distinct even number
        res.append(x); rem -= x; x += 2
    res.append(rem)
    return res
def mes_b(finalSum):
    if finalSum % 2: return []
    best = []
    def go(rem, start, path):
        nonlocal best
        if rem == 0:
            if len(path) > len(best) or (len(path) == len(best) and path < best): best = path[:]
            return
        for v in range(start, rem + 1, 2):
            path.append(v); go(rem - v, v + 2, path); path.pop()
    go(finalSum, 2, [])
    return best
check(maximumEvenSplit, mes_b, lambda: [ri(1, 60)])
assert maximumEvenSplit(28) == [2, 4, 6, 16]

P(2178, "maximumEvenSplit", [["finalSum", "number"]], "number[]",
"""Write the integer `finalSum` as a sum of as many **distinct** positive even integers as possible.

Variant: each even number may be used at most once, and the order does not matter.

Return the numbers in increasing order. If several splits have the maximum count, return the lexicographically smallest of those lists. If no split exists, return an empty list.

Constraints: 1 ≤ finalSum ≤ 10⁶.""", maximumEvenSplit,
 [[12], [7], [28], [1], [2], [4], [6], [10**6], [999999], [2 * ri(1, 5 * 10**5)],
  [2 * ri(1, 5 * 10**5)], [123456], [ri(1, 10**6)]])

# ---------------- 46 Permutations ----------------
def permute(nums):
    res = []; n = len(nums); a = nums[:]
    def go(i):
        if i == n: res.append(a[:]); return
        for j in range(i, n):
            a[i], a[j] = a[j], a[i]; go(i + 1); a[i], a[j] = a[j], a[i]
    go(0)
    return res
def permute_b(nums): return sorted(list(p) for p in permutations(nums))
check(S(permute), permute_b, lambda: [R.sample(range(-10, 11), ri(1, 6))])

P(46, "permute", [["nums", "number[]"]], "number[][]",
"""Given an array `nums` of **distinct** integers, return every possible ordering (permutation) of all of its elements. The orderings may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 6, −10 ≤ nums[i] ≤ 10, all values are distinct.""", permute,
 [[[1, 2, 3]], [[0, -1]], [[7]], [[1, 2, 3, 4, 5, 6]], [[-10, 10, 0, 5]], [[3, 1, 2, 4, 5]]] +
 [[R.sample(range(-10, 11), n)] for n in (2, 3, 4, 5)], cmp="sorted")

# ---------------- 47 Permutations II ----------------
def permuteUnique(nums):
    cnt = Counter(nums); keys = sorted(cnt); res = []; cur = []; n = len(nums)
    def go():
        if len(cur) == n: res.append(cur[:]); return
        for v in keys:
            if cnt[v]:
                cnt[v] -= 1; cur.append(v); go(); cur.pop(); cnt[v] += 1
    go()
    return res
def pu_b(nums): return sorted(list(p) for p in set(permutations(nums)))
check(S(permuteUnique), pu_b, lambda: [arr(ri(1, 7), -2, 2)])

P(47, "permuteUnique", [["nums", "number[]"]], "number[][]",
"""Given an array `nums` that **may contain duplicate values**, return every distinct ordering (permutation) of all of its elements. Two orderings are the same if they have the same value at every position, so each must appear only once. The orderings may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 8, −10 ≤ nums[i] ≤ 10, at most 560 distinct orderings.""", permuteUnique,
 [[[1, 1, 2]], [[1, 2, 3]], [[2, 2, 1, 1]], [[5]], [[0, 0, 0, 0, 0, 0, 0, 0]], [[3, 3, 3, 3, 3, 3, 3, -3]],
  [[1, 1, 1, 2, 2, 2, 3, 3]], [[-10, 10, -10, 10, 0, 0, 0]], [[4, 1, 4, 1, 4]], [[1, 2, 3, 4, 4, 4]]],
 cmp="sorted")

# ---------------- 3437 Permutations III ----------------
def permute3(n):
    res = []; cur = []; used = [False] * (n + 1)
    def go():
        if len(cur) == n: res.append(cur[:]); return
        for v in range(1, n + 1):
            if not used[v] and (not cur or (cur[-1] - v) % 2):
                used[v] = True; cur.append(v); go(); cur.pop(); used[v] = False
    go()
    return res
def p3_b(n):
    return [list(p) for p in permutations(range(1, n + 1)) if all((p[i] + p[i + 1]) % 2 for i in range(n - 1))]
check(permute3, p3_b, lambda: [ri(1, 7)], n=20)

P(3437, "permute", [["n", "number"]], "number[][]",
"""Consider the permutations of `1, 2, ..., n`. Call a permutation *alternating* if no two neighbouring elements have the same parity (never two odd numbers next to each other, and never two even numbers next to each other).

Return all alternating permutations of `1, 2, ..., n`, sorted in lexicographic order.

Constraints: 1 ≤ n ≤ 8.""", permute3,
 [[4], [2], [3], [1], [5], [6], [7], [8]])

# ---------------- 267 Palindrome Permutation II ----------------
def generatePalindromes(s):
    cnt = Counter(s); odd = [c for c in cnt if cnt[c] % 2]
    if len(odd) > 1: return []
    mid = odd[0] if odd else ""
    half = {c: cnt[c] // 2 for c in cnt}; m = len(s) // 2; res = []; cur = []
    def go():
        if len(cur) == m:
            h = "".join(cur); res.append(h + mid + h[::-1]); return
        for c in sorted(half):
            if half[c]:
                half[c] -= 1; cur.append(c); go(); cur.pop(); half[c] += 1
    go()
    return res
def gp_b(s): return sorted({"".join(p) for p in permutations(s) if "".join(p) == "".join(p)[::-1]})
check(S(generatePalindromes), gp_b, lambda: [word(ri(1, 8), "abc")])

P(267, "generatePalindromes", [["s", "string"]], "string[]",
"""Return every distinct rearrangement of the letters of `s` that reads the same forwards and backwards. Each palindrome must appear only once. The palindromes may be listed in any order; if there is none, return an empty list.

Constraints: 1 ≤ s.length ≤ 16, s consists of lowercase English letters, the answer has at most 840 strings.""", generatePalindromes,
 [["aabb"], ["abc"], ["aabbc"], ["a"], ["aaaaaaaaaaaaaaaa"], ["ab"], ["aabbccdd"], ["aaaaaaaabbbbbbcc"],
  ["aaaaaaaabbbbccdd"], ["abcdefghgfedcbaz"], ["racecar"], ["aabbccddeeffg"]],
 cmp="sorted")

# ---------------- 1079 Letter Tile Possibilities ----------------
def numTilePossibilities(tiles):
    cnt = Counter(tiles)
    def go():
        total = 0
        for c in cnt:
            if cnt[c]:
                cnt[c] -= 1; total += 1 + go(); cnt[c] += 1
        return total
    return go()
def ntp_b(tiles):
    return len({p for L in range(1, len(tiles) + 1) for p in permutations(tiles, L)})
check(numTilePossibilities, ntp_b, lambda: [word(ri(1, 6), "ABCD")])

P(1079, "numTilePossibilities", [["tiles", "string"]], "number",
"""You have some tiles, each printed with one uppercase letter; `tiles[i]` is the letter on the `i`-th tile. Laying some of the tiles in a row spells a sequence of letters.

Return how many distinct non-empty letter sequences can be spelled. Each tile can be used at most once, and tiles with the same letter are interchangeable.

Constraints: 1 ≤ tiles.length ≤ 7, tiles consists of uppercase English letters.""", numTilePossibilities,
 [["AAB"], ["V"], ["ABC"], ["AAAAAAA"], ["ABCDEFG"], ["AABBCCD"], ["ZZ"], ["AAABBBC"], [word(7, "ABCDEFGH")], [word(6, "XYZ")]])

# ---------------- 1718 Construct the Lexicographically Largest Valid Sequence ----------------
def constructDistancedSequence(n):
    L = 2 * n - 1; a = [0] * L; used = [False] * (n + 1)
    def go(i):
        while i < L and a[i]: i += 1
        if i == L: return True
        for v in range(n, 0, -1):
            if used[v]: continue
            if v == 1:
                a[i] = 1; used[1] = True
                if go(i + 1): return True
                a[i] = 0; used[1] = False
            elif i + v < L and not a[i + v]:
                a[i] = a[i + v] = v; used[v] = True
                if go(i + 1): return True
                a[i] = a[i + v] = 0; used[v] = False
        return False
    go(0)
    return a
def cds_b(n):
    L = 2 * n - 1; best = None; a = [0] * L
    def place(v):     # place values 1..n in increasing order, collecting every valid sequence
        nonlocal best
        if v > n:
            if best is None or a > best: best = a[:]
            return
        for i in range(L):
            if v == 1:
                if not a[i]: a[i] = 1; place(2); a[i] = 0
            elif i + v < L and not a[i] and not a[i + v]:
                a[i] = a[i + v] = v; place(v + 1); a[i] = a[i + v] = 0
    place(1)
    return best
for _n in range(1, 8): assert constructDistancedSequence(_n) == cds_b(_n)
assert constructDistancedSequence(3) == [3, 1, 2, 3, 2]

P(1718, "constructDistancedSequence", [["n", "number"]], "number[]",
"""Build a sequence of length `2n − 1` in which the value `1` appears exactly once and every value `v` from `2` to `n` appears exactly twice, with the two copies of `v` exactly `v` positions apart (if they are at indices `i < j`, then `j − i = v`).

Such a sequence always exists. Return the lexicographically largest one (compare sequences at the first index where they differ; the larger value wins).

Constraints: 1 ≤ n ≤ 20.""", constructDistancedSequence,
 [[3], [5], [1], [2], [4], [7], [10], [13], [16], [19], [20]])

# ---------------- 949 Largest Time for Given Digits ----------------
def largestTimeFromDigits(arr):
    best = ""; used = [False] * 4; cur = []
    def go():
        nonlocal best
        if len(cur) == 4:
            h, m = cur[0] * 10 + cur[1], cur[2] * 10 + cur[3]
            if h < 24 and m < 60:
                t = f"{h:02d}:{m:02d}"
                if t > best: best = t
            return
        for i in range(4):
            if not used[i]:
                used[i] = True; cur.append(arr[i]); go(); cur.pop(); used[i] = False
    go()
    return best
def lt_b(arr):
    want = sorted(arr)
    for t in range(23 * 60 + 59, -1, -1):
        h, m = divmod(t, 60)
        if sorted([h // 10, h % 10, m // 10, m % 10]) == want: return f"{h:02d}:{m:02d}"
    return ""
check(largestTimeFromDigits, lt_b, lambda: [arr(4, 0, 9)], n=500)

P(949, "largestTimeFromDigits", [["arr", "number[]"]], "string",
"""You are given four digits. Arrange all four of them, each used exactly once, into a 24-hour time `"HH:MM"`, where `HH` is from `00` to `23` and `MM` is from `00` to `59`.

Return the latest valid time you can make, written as `"HH:MM"`. If no arrangement gives a valid time, return an empty string.

Constraints: arr.length == 4, 0 ≤ arr[i] ≤ 9.""", largestTimeFromDigits,
 [[[1, 2, 3, 4]], [[5, 5, 5, 5]], [[0, 4, 0, 0]], [[0, 0, 0, 0]], [[2, 3, 5, 9]], [[2, 4, 6, 0]], [[1, 9, 6, 0]],
  [[2, 0, 6, 6]], [[9, 9, 9, 9]], [[2, 3, 5, 6]]] + [[arr(4, 0, 9)] for _ in range(4)])

dump(__file__)

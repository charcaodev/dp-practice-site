from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"
def pc(x): return bin(x).count("1")

# ---------- 1018 ----------
def prefixesDivBy5(nums):
    v, out = 0, []
    for b in nums:
        v = (v * 2 + b) % 5; out.append(v == 0)
    return out
def p1018_b(nums): return [int("".join(map(str, nums[:i + 1])), 2) % 5 == 0 for i in range(len(nums))]
check(prefixesDivBy5, p1018_b, lambda: [arr(ri(1, 30), 0, 1)])
P(1018, "prefixesDivBy5", [["nums", "number[]"]], "boolean[]",
"""`nums` is a list of bits. For each `i`, read `nums[0..i]` as a binary number with `nums[0]` as the most significant bit. Return a list whose `i`-th entry says whether that number is divisible by 5.

Constraints: 1 ≤ nums.length ≤ 3000, nums[i] is 0 or 1.""", prefixesDivBy5,
 [[[0, 1, 1]], [[1, 1, 1]], [[1, 0, 1, 0, 0, 1]], [[0]], [[1]], [[1] * 50]]
 + [[arr(ri(1, 200), 0, 1)] for _ in range(3)] + [[arr(3000, 0, 1)]])

# ---------- 1256 ----------
def encode(num): return bin(num + 1)[3:]
def enc_b(num):
    # enumerate strings by length then lexicographically
    k = 0; L = 0
    while True:
        for t in product("01", repeat=L):
            if k == num: return "".join(t)
            k += 1
        L += 1
check(encode, enc_b, lambda: [ri(0, 200)])
P(1256, "encode", [["num", "number"]], "string",
"""List all binary strings ordered first by length and then lexicographically: `""`, `"0"`, `"1"`, `"00"`, `"01"`, `"10"`, `"11"`, `"000"`, and so on. Number them from 0. Return the string with index `num`.

Constraints: 0 ≤ num ≤ 10⁹.""", encode,
 [[23], [107], [0], [1], [2], [6], [7], [10**9], [ri(0, 10**6)], [ri(0, 10**9)]])

# ---------- 1284 ----------
def minFlips1284(mat):
    m, n = len(mat), len(mat[0])
    st = sum(mat[i][j] << (i * n + j) for i in range(m) for j in range(n))
    masks = []
    for i in range(m):
        for j in range(n):
            k = 0
            for di, dj in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                a, b = i + di, j + dj
                if 0 <= a < m and 0 <= b < n: k |= 1 << (a * n + b)
            masks.append(k)
    dist = {st: 0}; q = deque([st])
    while q:
        s = q.popleft()
        if s == 0: return dist[s]
        for k in masks:
            t = s ^ k
            if t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return -1
def mf_b(mat):
    m, n = len(mat), len(mat[0]); best = -1
    for sub in range(1 << (m * n)):
        g = [r[:] for r in mat]
        for c in range(m * n):
            if sub >> c & 1:
                i, j = divmod(c, n)
                for di, dj in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n: g[a][b] ^= 1
        if not any(map(any, g)):
            if best < 0 or pc(sub) < best: best = pc(sub)
    return best
check(minFlips1284, mf_b, lambda: [grid(ri(1, 3), ri(1, 3), 0, 1)], 150)
P(1284, "minFlips", [["mat", "number[][]"]], "number",
"""`mat` is a small grid of 0s and 1s. One step picks a cell and flips it together with its up to four edge-neighbours (0 becomes 1 and 1 becomes 0). Return the minimum number of steps that turns every cell into 0, or -1 if that cannot be done.

Constraints: 1 ≤ m, n ≤ 3, mat[i][j] is 0 or 1.""", minFlips1284,
 [[[[0, 0], [0, 1]]], [[[0]]], [[[1, 0, 0], [1, 0, 0]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]], [[[1]]], [[[1, 1]]], [[[1, 0]]]]
 + [[grid(ri(1, 3), ri(1, 3), 0, 1)] for _ in range(5)] + [[grid(3, 3, 0, 1)] for _ in range(3)])

# ---------- 1318 ----------
def minFlips1318(a, b, c):
    r = 0
    for i in range(31):
        x, y, z = a >> i & 1, b >> i & 1, c >> i & 1
        r += (x + y) if z == 0 else (1 - (x | y))
    return r
def mf3_b(a, b, c):
    # min over choices of a', b' with a'|b' = c of popcount changes, bit-independent via DP on each bit by enumeration
    r = 0
    for i in range(31):
        x, y, z = a >> i & 1, b >> i & 1, c >> i & 1
        r += min((x != p) + (y != q) for p in (0, 1) for q in (0, 1) if (p | q) == z)
    return r
check(minFlips1318, mf3_b, lambda: [ri(1, 64), ri(1, 64), ri(1, 64)])
assert minFlips1318(2, 6, 5) == 3 and minFlips1318(1, 2, 3) == 0
P(1318, "minFlips", [["a", "number"], ["b", "number"], ["c", "number"]], "number",
"""You may flip single bits of the positive integers `a` and `b` in their binary representation. Return the minimum number of bit flips needed so that `a OR b` equals `c`.

Constraints: 1 ≤ a, b, c ≤ 10⁹.""", minFlips1318,
 [[2, 6, 5], [4, 2, 7], [1, 2, 3], [1, 1, 1], [10**9, 10**9, 1], [8, 3, 5]] + [[ri(1, 10**9), ri(1, 10**9), ri(1, 10**9)] for _ in range(4)])

# ---------- 1342 ----------
def numberOfSteps(num): return 0 if num == 0 else num.bit_length() - 1 + pc(num)
def nos_b(num):
    s = 0
    while num: num = num // 2 if num % 2 == 0 else num - 1; s += 1
    return s
check(numberOfSteps, nos_b, lambda: [ri(0, 5000)])
P(1342, "numberOfSteps", [["num", "number"]], "number",
"""Starting from `num`, repeat until the value is 0: if it is even, halve it; otherwise subtract 1. Return how many operations are performed.

Constraints: 0 ≤ num ≤ 10⁶.""", numberOfSteps,
 [[14], [8], [123], [0], [1], [10**6], [2**19 - 1], [524288]] + [[ri(0, 10**6)] for _ in range(2)])

# ---------- 1356 ----------
def sortByBits(arr_): return sorted(arr_, key=lambda x: (pc(x), x))
def sbb_b(a):
    a = a[:]
    for i in range(len(a)):
        for j in range(len(a) - 1 - i):
            if (pc(a[j]), a[j]) > (pc(a[j + 1]), a[j + 1]): a[j], a[j + 1] = a[j + 1], a[j]
    return a
check(sortByBits, sbb_b, lambda: [arr(ri(1, 12), 0, 100)])
P(1356, "sortByBits", [["arr", "number[]"]], "number[]",
"""Sort `arr` in ascending order of the number of 1 bits in each value's binary form. Values with the same number of 1 bits are ordered by value, smallest first. Return the sorted array.

Constraints: 1 ≤ arr.length ≤ 500, 0 ≤ arr[i] ≤ 10⁴.""", sortByBits,
 [[[0, 1, 2, 3, 4, 5, 6, 7, 8]], [[1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1]], [[7, 7, 3, 0]], [[5]], [[10000, 10000]]]
 + [[arr(ri(1, 50), 0, 10**4)] for _ in range(3)] + [[arr(500, 0, 10**4)]])

# ---------- 1386 ----------
def maxNumberOfFamilies(n, reservedSeats):
    rows = defaultdict(int)
    for r, c in reservedSeats: rows[r] |= 1 << c
    L, M, Rt = 0b111100, 0b11110000, 0b1111000000
    tot = 2 * (n - len(rows))
    for m in rows.values():
        if not m & L and not m & Rt: tot += 2
        elif not m & L or not m & Rt or not m & M: tot += 1
    return tot
def mnf_b(n, reservedSeats):
    rs = set(map(tuple, reservedSeats)); tot = 0
    blocks = [(2, 3, 4, 5), (4, 5, 6, 7), (6, 7, 8, 9)]
    for r in range(1, n + 1):
        free = [all((r, c) not in rs for c in b) for b in blocks]
        best = 0
        for k in range(1, 8):
            ch = [i for i in range(3) if k >> i & 1]
            if all(free[i] for i in ch) and not (0 in ch and 1 in ch) and not (1 in ch and 2 in ch):
                best = max(best, len(ch))
        tot += best
    return tot
def cineCase(n, k):
    s = set()
    for _ in range(k): s.add((ri(1, min(n, 2 * k + 1)), ri(1, 10)))
    return [n, [list(x) for x in s]]
check(maxNumberOfFamilies, mnf_b, lambda: cineCase(ri(1, 6), ri(1, 15)))
P(1386, "maxNumberOfFamilies", [["n", "number"], ["reservedSeats", "number[][]"]], "number",
"""A cinema has `n` rows numbered from 1, each with 10 seats numbered 1 to 10. There is an aisle between seats 3 and 4 and another between seats 7 and 8. Each `[row, seat]` in `reservedSeats` is already taken (no duplicates).

A group of four people must sit in four free seats of one row, and only three blocks are allowed: seats 2-5, seats 4-7, or seats 6-9 (so an aisle may only split a group into two and two). Groups may not overlap. Return the maximum number of groups that can be seated.

Constraints: 1 ≤ n ≤ 10⁹, 1 ≤ reservedSeats.length ≤ min(10n, 4000), 1 ≤ row ≤ n, 1 ≤ seat ≤ 10.""", maxNumberOfFamilies,
 [[3, [[1, 2], [1, 3], [1, 8], [2, 6], [3, 1], [3, 10]]], [2, [[2, 1], [1, 8], [2, 6]]], [4, [[4, 3], [1, 4], [4, 6], [1, 7]]],
  [1, [[1, 5]]], [1, [[1, 1], [1, 10]]], [10**9, [[1, 1]]]]
 + [cineCase(ri(1, 50), ri(1, 100)) for _ in range(3)] + [cineCase(10**9, 4000)])

# ---------- 1404 ----------
def numSteps(s):
    steps, carry = 0, 0
    for i in range(len(s) - 1, 0, -1):
        b = int(s[i]) + carry
        if b == 1: steps += 2; carry = 1
        else: steps += 1
    return steps + carry
def ns_b(s):
    v = int(s, 2); k = 0
    while v != 1: v = v // 2 if v % 2 == 0 else v + 1; k += 1
    return k
check(numSteps, ns_b, lambda: ["1" + word(ri(0, 20), "01")])
P(1404, "numSteps", [["s", "string"]], "number",
"""`s` is the binary form of a positive integer (no leading zeros). Repeat until the value is 1: if it is even, divide it by 2; if it is odd, add 1. Return the number of steps.

Constraints: 1 ≤ s.length ≤ 500, s[0] = '1', every character is '0' or '1'.""", numSteps,
 [["1101"], ["10"], ["1"], ["11"], ["1" * 500], ["1" + "0" * 499]] + [["1" + word(ri(0, 60), "01")] for _ in range(3)] + [["1" + word(499, "01")]])

# ---------- 1461 ----------
def hasAllCodes(s, k): return len({s[i:i + k] for i in range(len(s) - k + 1)}) == 1 << k
def hac_b(s, k): return all("".join(t) in s for t in product("01", repeat=k))
check(hasAllCodes, hac_b, lambda: [word(ri(1, 25), "01"), ri(1, 4)])
def debruijn(k):
    a = [0] * (2 * k); seq = []
    def db(t, p):
        if t > k:
            if k % p == 0: seq.extend(a[1:p + 1])
        else:
            a[t] = a[t - p]; db(t + 1, p)
            for j in range(a[t - p] + 1, 2): a[t] = j; db(t + 1, t)
    db(1, 1)
    s = "".join(map(str, seq)); return s + s[:k - 1]
P(1461, "hasAllCodes", [["s", "string"], ["k", "number"]], "boolean",
"""Given a binary string `s` and an integer `k`, return `true` if every one of the 2^k binary strings of length `k` appears in `s` as a contiguous substring, and `false` otherwise.

Constraints: 1 ≤ s.length ≤ 2·10⁴, 1 ≤ k ≤ 12, s consists of '0' and '1'.""", hasAllCodes,
 [["00110110", 2], ["0110", 1], ["0110", 2], ["1", 1], ["01", 1], ["0", 3], [debruijn(10), 10], [debruijn(12), 12], [debruijn(12)[1:], 12]]
 + [[word(ri(1, 100), "01"), ri(1, 4)] for _ in range(3)] + [[word(20000, "01"), 10]])

# ---------- 1486 ----------
def xorOperation(n, start): return reduce(lambda x, y: x ^ y, (start + 2 * i for i in range(n)))
check(xorOperation, lambda n, s: reduce(lambda x, y: x ^ y, [s + 2 * i for i in range(n)], 0), lambda: [ri(1, 20), ri(0, 50)])
P(1486, "xorOperation", [["n", "number"], ["start", "number"]], "number",
"""Build an array of length `n` where element `i` is `start + 2 * i` (0-indexed). Return the bitwise XOR of all its elements.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ start ≤ 1000.""", xorOperation,
 [[5, 0], [4, 3], [1, 7], [10, 5], [1000, 1000], [2, 0]] + [[ri(1, 1000), ri(0, 1000)] for _ in range(3)])

# ---------- 1542 ----------
def longestAwesome(s):
    first = {0: -1}; m = 0; best = 0
    for i, ch in enumerate(s):
        m ^= 1 << (ord(ch) - 48)
        if m in first: best = max(best, i - first[m])
        else: first[m] = i
        for d in range(10):
            t = m ^ (1 << d)
            if t in first: best = max(best, i - first[t])
    return best
def la_b(s):
    best = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if sum(v % 2 for v in Counter(s[i:j]).values()) <= 1: best = max(best, j - i)
    return best
check(longestAwesome, la_b, lambda: [word(ri(1, 15), "0123")])
P(1542, "longestAwesome", [["s", "string"]], "number",
"""`s` consists of digits. A substring is awesome if its characters can be rearranged (any number of swaps) into a palindrome. Return the length of the longest awesome substring of `s`.

Constraints: 1 ≤ s.length ≤ 2·10⁴, s consists of digits '0'-'9'.""", longestAwesome,
 [["3242415"], ["12345678"], ["213123"], ["00"], ["7"], ["0123456789" * 3]]
 + [[word(ri(1, 200), "0123")] for _ in range(3)] + [[word(10**4, "0123456789")], [word(2 * 10**4, "0123")]])

# ---------- 1558 ----------
def minOperations1558(nums): return sum(map(pc, nums)) + max(0, max(nums).bit_length() - 1)
def mo_b(nums):
    # reverse BFS from nums to all zeros
    st = tuple(nums); dist = {st: 0}; q = deque([st])
    while q:
        s = q.popleft()
        if not any(s): return dist[s]
        nxt = []
        if all(x % 2 == 0 for x in s): nxt.append(tuple(x // 2 for x in s))
        for i in range(len(s)):
            if s[i]: nxt.append(s[:i] + (s[i] - 1,) + s[i + 1:])
        for t in nxt:
            if t not in dist: dist[t] = dist[s] + 1; q.append(t)
check(minOperations1558, mo_b, lambda: [arr(ri(1, 3), 0, 9)], 100)
P(1558, "minOperations", [["nums", "number[]"]], "number",
"""Start with an array of zeros of the same length as `nums`. Two kinds of operation are allowed: add 1 to any single element, or double every element at once. Return the minimum number of operations that turns the zero array into `nums`.

Constraints: 1 ≤ nums.length ≤ 2500, 0 ≤ nums[i] ≤ 10⁹.""", minOperations1558,
 [[[1, 5]], [[2, 2]], [[4, 2, 5]], [[0]], [[0, 0, 0]], [[10**9]], [[3, 2, 2, 4]]]
 + [[arr(ri(1, 100), 0, 1000)] for _ in range(2)] + [[arr(2500, 0, 10**9)]])

# ---------- 1680 ----------
def concatenatedBinary(n):
    r = 0; L = 0
    for i in range(1, n + 1):
        if i & (i - 1) == 0: L += 1
        r = ((r << L) | i) % MOD
    return r
check(concatenatedBinary, lambda n: int("".join(bin(i)[2:] for i in range(1, n + 1)), 2) % MOD, lambda: [ri(1, 300)], 50)
P(1680, "concatenatedBinary", [["n", "number"]], "number",
"""Write the binary forms of 1, 2, ..., `n` one after another, without leading zeros, to form one long binary string. Return the value of that binary number modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁵.""", concatenatedBinary,
 [[1], [3], [12], [2], [64], [100000]] + [[ri(1, 1000)] for _ in range(2)] + [[ri(10**4, 5 * 10**4)]])

# ---------- 1684 ----------
def countConsistentStrings(allowed, words):
    a = set(allowed); return sum(set(w) <= a for w in words)
check(countConsistentStrings, lambda a, ws: len([w for w in ws if all(c in a for c in w)]),
      lambda: ["".join(R.sample("abcdef", ri(1, 6))), [word(ri(1, 5), "abcdef") for _ in range(ri(1, 8))]])
P(1684, "countConsistentStrings", [["allowed", "string"], ["words", "string[]"]], "number",
"""`allowed` is a string of distinct lowercase letters. A word is consistent if every letter in it appears in `allowed`. Return how many strings in `words` are consistent.

Constraints: 1 ≤ allowed.length ≤ 26, 1 ≤ words.length ≤ 2000, 1 ≤ words[i].length ≤ 10, all lowercase letters.""", countConsistentStrings,
 [["ab", ["ad", "bd", "aaab", "baa", "badab"]], ["abc", ["a", "b", "c", "ab", "ac", "bc", "abc"]], ["cad", ["cc", "acd", "b", "ba", "bac", "bad", "ac", "d"]],
  ["z", ["z"]], ["a", ["b", "bb"]]]
 + [["".join(R.sample(AZ[:8], ri(1, 8))), [word(ri(1, 6), AZ[:8]) for _ in range(ri(1, 30))]] for _ in range(3)]
 + [["".join(R.sample(AZ, 20)), [word(ri(1, 10), AZ) for _ in range(2000)]]])

# ---------- 1720 ----------
def decode1720(encoded, first):
    out = [first]
    for e in encoded: out.append(out[-1] ^ e)
    return out
def xorcase(n, hi):
    a = arr(n, 0, hi); return [[a[i] ^ a[i + 1] for i in range(n - 1)], a[0]], a
for _ in range(100):
    c, a = xorcase(ri(2, 10), 100); assert decode1720(*c) == a
P(1720, "decode", [["encoded", "number[]"], ["first", "number"]], "number[]",
"""A hidden array `arr` of `n` non-negative integers was encoded as `encoded` of length `n - 1`, where `encoded[i] = arr[i] XOR arr[i + 1]`. Given `encoded` and `first = arr[0]`, return `arr`.

Constraints: 2 ≤ n ≤ 2000, 0 ≤ arr[i] ≤ 10⁵.""", decode1720,
 [[[1, 2, 3], 1], [[6, 2, 7, 3], 4], [[0], 5], [[100000], 0]] + [xorcase(ri(2, 50), 10**5)[0] for _ in range(4)] + [xorcase(2000, 10**5)[0]])

# ---------- 1734 ----------
def decode1734(encoded):
    n = len(encoded) + 1; tot = 0
    for i in range(1, n + 1): tot ^= i
    rest = 0
    for i in range(1, n - 1, 2): rest ^= encoded[i]
    out = [tot ^ rest]
    for e in encoded: out.append(out[-1] ^ e)
    return out
def permcase(n):
    p = list(range(1, n + 1)); R.shuffle(p); return [[p[i] ^ p[i + 1] for i in range(n - 1)]], p
for _ in range(200):
    c, p = permcase(2 * ri(1, 10) + 1); assert decode1734(*c) == p
P(1734, "decode", [["encoded", "number[]"]], "number[]",
"""`perm` is a hidden permutation of the integers 1 to `n`, where `n` is odd. You are given `encoded` of length `n - 1` with `encoded[i] = perm[i] XOR perm[i + 1]`. Return `perm` (it is always uniquely determined).

Constraints: 3 ≤ n < 2000, n is odd.""", decode1734,
 [[[3, 1]], [[6, 5, 4, 6]], permcase(3)[0], permcase(5)[0]] + [permcase(2 * ri(1, 40) + 1)[0] for _ in range(4)] + [permcase(1999)[0]])

# ---------- 1835 ----------
def getXORSum(arr1, arr2): return reduce(lambda x, y: x ^ y, arr1) & reduce(lambda x, y: x ^ y, arr2)
check(getXORSum, lambda a, b: reduce(lambda x, y: x ^ y, [x & y for x in a for y in b]), lambda: [arr(ri(1, 8), 0, 100), arr(ri(1, 8), 0, 100)])
P(1835, "getXORSum", [["arr1", "number[]"], ["arr2", "number[]"]], "number",
"""For every pair `(i, j)` take `arr1[i] AND arr2[j]`. Return the XOR of all these values.

Constraints: 1 ≤ arr1.length, arr2.length ≤ 1500, 0 ≤ values ≤ 10⁹.""", getXORSum,
 [[[1, 2, 3], [6, 5]], [[12], [4]], [[7, 7], [5, 3]], [[0], [10**9]]] + [[arr(ri(1, 50), 0, 10**9), arr(ri(1, 50), 0, 10**9)] for _ in range(3)]
 + [[arr(1500, 0, 10**9), arr(1500, 0, 10**9)]])

# ---------- 2032 ----------
def twoOutOfThree(nums1, nums2, nums3):
    c = Counter(); [c.update(set(a)) for a in (nums1, nums2, nums3)]
    return sorted(v for v in c if c[v] >= 2)
P(2032, "twoOutOfThree", [["nums1", "number[]"], ["nums2", "number[]"], ["nums3", "number[]"]], "number[]",
"""Return the distinct values that appear in at least two of the three arrays. The answer may be in any order.

Constraints: 1 ≤ each length ≤ 100, 1 ≤ values ≤ 100.""", twoOutOfThree,
 [[[1, 1, 3, 2], [2, 3], [3]], [[3, 1], [2, 3], [1, 2]], [[1, 2, 2], [4, 3, 3], [5]], [[7], [7], [7]], [[1], [2], [3]]]
 + [[arr(ri(1, 20), 1, 30), arr(ri(1, 20), 1, 30), arr(ri(1, 20), 1, 30)] for _ in range(3)] + [[arr(100, 1, 100), arr(100, 1, 100), arr(100, 1, 100)]],
 cmp="sorted")

# ---------- 2128 ----------
def removeOnes(grid_):
    f = grid_[0]; inv = [1 - x for x in f]
    return all(r == f or r == inv for r in grid_)
def ro_b(g):
    m, n = len(g), len(g[0])
    for rm in range(1 << m):
        for cm in range(1 << n):
            if all(g[i][j] ^ (rm >> i & 1) ^ (cm >> j & 1) == 0 for i in range(m) for j in range(n)): return True
    return False
check(removeOnes, ro_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 1)])
def rocase(m, n, good):
    base = arr(n, 0, 1); g = [base[:] if R.random() < .5 else [1 - x for x in base] for _ in range(m)]
    if not good: i, j = ri(0, m - 1), ri(0, n - 1); g[i][j] ^= 1
    return [g]
P(2128, "removeOnes", [["grid", "number[][]"]], "boolean",
"""`grid` is an `m x n` matrix of 0s and 1s. One operation picks a whole row or a whole column and flips every value in it (0 becomes 1, 1 becomes 0). Return `true` if some sequence of operations can turn every cell into 0, otherwise `false`.

Constraints: 1 ≤ m, n ≤ 300, grid[i][j] is 0 or 1.""", removeOnes,
 [[[[0, 1, 0], [1, 0, 1], [0, 1, 0]]], [[[1, 1, 0], [0, 0, 0], [0, 0, 0]]], [[[0]]], [[[1]]], [[[1, 0], [0, 0]]]]
 + [[grid(ri(1, 4), ri(1, 4), 0, 1)] for _ in range(2)] + [rocase(ri(2, 20), ri(2, 20), R.random() < .5) for _ in range(3)]
 + [rocase(60, 60, True), rocase(60, 60, False)])

# ---------- 2135 ----------
def wordCount(startWords, targetWords):
    key = lambda w: sum(1 << (ord(c) - 97) for c in w)
    S = {key(w) for w in startWords}; r = 0
    for t in targetWords:
        k = key(t)
        if any(k >> b & 1 and (k ^ (1 << b)) in S for b in range(26)): r += 1
    return r
def wc_b(sw, tw):
    r = 0
    for t in tw:
        if any(len(s) + 1 == len(t) and set(s) < set(t) for s in sw): r += 1
    return r
def distinctWord(lo, hi, abc=AZ[:6]): return "".join(R.sample(abc, ri(lo, min(hi, len(abc)))))
check(wordCount, wc_b, lambda: [[distinctWord(1, 4) for _ in range(ri(1, 6))], [distinctWord(1, 5) for _ in range(ri(1, 6))]])
P(2135, "wordCount", [["startWords", "string[]"], ["targetWords", "string[]"]], "number",
"""Every string in both arrays consists of distinct lowercase letters. A target word can be obtained if you can pick some word from `startWords`, append one letter that does not already occur in it, and then reorder its letters to get the target. Words in `startWords` are not used up. Return how many strings in `targetWords` can be obtained.

Constraints: 1 ≤ startWords.length, targetWords.length ≤ 2000, 1 ≤ word length ≤ 26, letters inside one word are distinct.""", wordCount,
 [[["ant", "act", "tack"], ["tack", "act", "acti"]], [["ab", "a"], ["abc", "abcd"]], [["a"], ["a"]], [["x"], ["xy", "yx", "zxy"]]]
 + [[[distinctWord(1, 4) for _ in range(ri(1, 10))], [distinctWord(1, 5) for _ in range(ri(1, 10))]] for _ in range(4)]
 + [[[distinctWord(1, 6, AZ[:10]) for _ in range(2000)], [distinctWord(1, 7, AZ[:10]) for _ in range(2000)]]])

# ---------- 2157 ----------
def groupStrings(words):
    cnt = Counter(sum(1 << (ord(c) - 97) for c in w) for w in words)
    par = {k: k for k in cnt}; sz = dict(cnt)
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    def uni(a, b):
        a, b = find(a), find(b)
        if a != b: par[a] = b; sz[b] += sz[a]
    for k in cnt:
        for b in range(26):
            t = k ^ (1 << b)
            if t in cnt: uni(k, t)            # add or delete
            if k >> b & 1:
                for c in range(26):
                    if not k >> c & 1:
                        t2 = t | (1 << c)
                        if t2 in cnt: uni(k, t2)
    roots = [k for k in cnt if find(k) == k]
    return [len(roots), max(sz[r] for r in roots)]
def gs_b(words):
    n = len(words); S = [set(w) for w in words]
    def conn(a, b):
        if abs(len(a) - len(b)) == 1: return a < b or b < a
        return len(a) == len(b) and len(a - b) <= 1
    seen = [False] * n; groups = []
    for i in range(n):
        if seen[i]: continue
        st = [i]; seen[i] = True; c = 0
        while st:
            x = st.pop(); c += 1
            for y in range(n):
                if not seen[y] and conn(S[x], S[y]): seen[y] = True; st.append(y)
        groups.append(c)
    return [len(groups), max(groups)]
check(groupStrings, gs_b, lambda: [[distinctWord(1, 3, AZ[:5]) for _ in range(ri(1, 8))]])
P(2157, "groupStrings", [["words", "string[]"]], "number[]",
"""Each word consists of distinct lowercase letters; only the set of letters matters. Two words are connected if the letter set of one can be turned into the letter set of the other by exactly one of: adding one letter, removing one letter, or replacing one letter with any letter (the replacement may be the same letter, so words with equal letter sets are connected). Words fall into groups: the connected components of this relation.

Return `[number of groups, size of the largest group]`.

Constraints: 1 ≤ words.length ≤ 2000, 1 ≤ words[i].length ≤ 26, letters inside one word are distinct.""", groupStrings,
 [[["a", "b", "ab", "cde"]], [["a", "ab", "abc"]], [["ab", "ba", "xyz"]], [["q"]], [["abc", "def"]]]
 + [[[distinctWord(1, 3, AZ[:6]) for _ in range(ri(1, 15))]] for _ in range(3)]
 + [[[distinctWord(3, 8, AZ[:14]) for _ in range(2000)]], [[distinctWord(1, 26, AZ) for _ in range(500)]]])

# ---------- 2174 ----------
def removeOnes2174(grid_):
    m, n = len(grid_), len(grid_[0])
    st = sum(grid_[i][j] << (i * n + j) for i in range(m) for j in range(n))
    clr = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            k = 0
            for c in range(n): k |= 1 << (i * n + c)
            for r in range(m): k |= 1 << (r * n + j)
            clr[i][j] = k
    dist = {st: 0}; q = deque([st])
    while q:
        s = q.popleft()
        if s == 0: return dist[s]
        for b in range(m * n):
            if s >> b & 1:
                t = s & ~clr[b // n][b % n]
                if t not in dist: dist[t] = dist[s] + 1; q.append(t)
def ro2_b(g):
    m, n = len(g), len(g[0])
    @lru_cache(None)
    def f(s):
        if not s: return 0
        best = 99
        for b in range(m * n):
            if s >> b & 1:
                i, j = divmod(b, n)
                t = s
                for c in range(n): t &= ~(1 << (i * n + c))
                for r in range(m): t &= ~(1 << (r * n + j))
                best = min(best, 1 + f(t))
        return best
    return f(sum(g[i][j] << (i * n + j) for i in range(m) for j in range(n)))
def smallgrid(mx=15):
    m = ri(1, 5); n = ri(1, min(5, mx // m)); return [grid(m, n, 0, 1)]
check(removeOnes2174, ro2_b, lambda: smallgrid(12), 100)
P(2174, "removeOnes", [["grid", "number[][]"]], "number",
"""`grid` is an `m x n` matrix of 0s and 1s. One operation picks a cell `(i, j)` that currently holds 1 and sets every cell in row `i` and every cell in column `j` to 0. Return the minimum number of operations needed to make every cell 0.

Constraints: 1 ≤ m, n ≤ 15, m · n ≤ 15, grid[i][j] is 0 or 1.""", removeOnes2174,
 [[[[1, 1, 1], [1, 1, 1], [0, 1, 0]]], [[[0, 1, 0], [1, 0, 1], [0, 1, 0]]], [[[0, 0], [0, 0]]], [[[1]]], [[[1] * 15]], [[[1, 0, 0, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0]]]]
 + [smallgrid() for _ in range(4)] + [[grid(3, 5, 0, 1)], [grid(5, 3, 0, 1)], [[[1, 0, 1, 0, 1], [0, 1, 0, 1, 0], [1, 0, 1, 0, 1]]]])

# ---------- 2206 ----------
def divideArray(nums): return all(v % 2 == 0 for v in Counter(nums).values())
def da_b(nums):
    a = sorted(nums); return all(a[i] == a[i + 1] for i in range(0, len(a), 2))
check(divideArray, da_b, lambda: [arr(2 * ri(1, 5), 1, 4)])
P(2206, "divideArray", [["nums", "number[]"]], "boolean",
"""`nums` has `2n` integers. Return `true` if the elements can be split into `n` pairs so that the two numbers in every pair are equal; each element belongs to exactly one pair. Otherwise return `false`.

Constraints: 1 ≤ n ≤ 500, 1 ≤ nums[i] ≤ 500.""", divideArray,
 [[[3, 2, 3, 2, 2, 2]], [[1, 2, 3, 4]], [[5, 5]], [[1, 2]], [[7, 7, 7, 7]]]
 + [[arr(2 * ri(1, 10), 1, 3)] for _ in range(3)] + [[(lambda a: a + a)(arr(500, 1, 500))], [arr(1000, 1, 500)]])

# ---------- 2220 ----------
def minBitFlips(start, goal): return pc(start ^ goal)
check(minBitFlips, lambda a, b: sum((a >> i & 1) != (b >> i & 1) for i in range(40)), lambda: [ri(0, 1000), ri(0, 1000)])
P(2220, "minBitFlips", [["start", "number"], ["goal", "number"]], "number",
"""One bit flip changes a single bit of a number's binary representation (including leading zeros, as needed). Return the minimum number of bit flips that turn `start` into `goal`.

Constraints: 0 ≤ start, goal ≤ 10⁹.""", minBitFlips,
 [[10, 7], [3, 4], [0, 0], [0, 10**9], [10**9, 10**9]] + [[ri(0, 10**9), ri(0, 10**9)] for _ in range(4)])

# ---------- 2275 ----------
def largestCombination(candidates): return max(sum(x >> b & 1 for x in candidates) for b in range(24))
def lc_b(c):
    best = 0
    for k in range(1, 1 << len(c)):
        a = -1
        for i in range(len(c)):
            if k >> i & 1: a &= c[i]
        if a > 0: best = max(best, pc(k))
    return best
check(largestCombination, lc_b, lambda: [arr(ri(1, 9), 1, 40)])
P(2275, "largestCombination", [["candidates", "number[]"]], "number",
"""Choose a subset of the positive integers `candidates` (each element used at most once) whose bitwise AND is greater than 0. Return the size of the largest such subset.

Constraints: 1 ≤ candidates.length ≤ 3000, 1 ≤ candidates[i] ≤ 10⁷.""", largestCombination,
 [[[16, 17, 71, 62, 12, 24, 14]], [[8, 8]], [[1, 2, 4, 8]], [[1]], [[10**7, 1, 3]]]
 + [[arr(ri(1, 50), 1, 1000)] for _ in range(3)] + [[arr(3000, 1, 10**7)]])

# ---------- 2306 ----------
def distinctNames(ideas):
    g = defaultdict(set)
    for w in ideas: g[w[0]].add(w[1:])
    ks = list(g); r = 0
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            c = len(g[ks[i]] & g[ks[j]])
            r += 2 * (len(g[ks[i]]) - c) * (len(g[ks[j]]) - c)
    return r
def dn_b(ideas):
    S = set(ideas); r = 0
    for a in ideas:
        for b in ideas:
            if a == b: continue
            x, y = b[0] + a[1:], a[0] + b[1:]
            if x not in S and y not in S: r += 1
    return r
check(distinctNames, dn_b, lambda: [list({word(ri(1, 3), "abcd") for _ in range(ri(2, 12))})])
P(2306, "distinctNames", [["ideas", "string[]"]], "number",
"""`ideas` is a list of distinct lowercase names. Pick two different names `A` and `B` from it, in order, and swap their first letters to get `A'` and `B'`. If neither `A'` nor `B'` is in `ideas`, the string `"A' B'"` (joined by a space) is a valid company name. Return the number of distinct valid company names.

Constraints: 2 ≤ ideas.length ≤ 3000, 1 ≤ ideas[i].length ≤ 10, all distinct lowercase strings.""", distinctNames,
 [[["coffee", "donuts", "time", "toffee"]], [["lack", "back"]], [["ab", "b", "a"]], [["a", "b"]], [["aa", "ba", "ca"]]]
 + [[list({word(ri(1, 4), "abcde") for _ in range(ri(2, 60))})] for _ in range(3)]
 + [[list({R.choice(AZ) + word(ri(2, 5), "abcdefgh") for _ in range(3000)})]])

# ---------- 2317 ----------
def maximumXOR(nums): return reduce(lambda x, y: x | y, nums)
def mx_b(nums):
    # values reachable for each element: submasks of itself; brute over all choices (small)
    best = 0
    def subs(x):
        s = x; out = []
        while True:
            out.append(s)
            if s == 0: return out
            s = (s - 1) & x
    for ch in product(*[subs(x) for x in nums]): best = max(best, reduce(lambda a, b: a ^ b, ch))
    return best
check(maximumXOR, mx_b, lambda: [arr(ri(1, 3), 0, 15)], 100)
P(2317, "maximumXOR", [["nums", "number[]"]], "number",
"""In one operation, choose any non-negative integer `x` and an index `i`, and replace `nums[i]` with `nums[i] AND (nums[i] XOR x)`. You may perform any number of operations. Return the largest possible XOR of all elements of `nums`.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁸.""", maximumXOR,
 [[[3, 2, 4, 6]], [[1, 2, 3, 9, 2]], [[0]], [[5, 5]], [[10**8]]] + [[arr(ri(1, 50), 0, 10**8)] for _ in range(3)] + [[arr(3000, 0, 10**8)]])

# ---------- 2351 ----------
def repeatedCharacter(s):
    seen = set()
    for c in s:
        if c in seen: return c
        seen.add(c)
def rc_b(s): return min((j, s[j]) for j in range(len(s)) if s[j] in s[:j])[1]
def rccase(n):
    while True:
        w = word(n, AZ[:ri(2, 26)])
        if len(set(w)) < len(w): return [w]
check(repeatedCharacter, rc_b, lambda: rccase(ri(2, 15)))
P(2351, "repeatedCharacter", [["s", "string"]], "string",
"""`s` consists of lowercase letters and contains at least one letter twice. Return the letter whose second occurrence comes first, i.e. the letter that is the first to appear twice when reading left to right.

Constraints: 2 ≤ s.length ≤ 100, at least one letter repeats.""", repeatedCharacter,
 [["abccbaacz"], ["abcdd"], ["aa"], [AZ + "z"], ["zyxwz" + "y"]] + [rccase(ri(2, 100)) for _ in range(4)])

# ---------- 2419 ----------
def longestSubarray(nums):
    m = max(nums); best = cur = 0
    for x in nums:
        cur = cur + 1 if x == m else 0; best = max(best, cur)
    return best
def ls_b(nums):
    best, bl = -1, 0
    for i in range(len(nums)):
        a = -1
        for j in range(i, len(nums)):
            a &= nums[j]
            if a > best or (a == best and j - i + 1 > bl): best, bl = a, j - i + 1
    return bl
check(longestSubarray, ls_b, lambda: [arr(ri(1, 12), 1, 7)])
P(2419, "longestSubarray", [["nums", "number[]"]], "number",
"""Let `k` be the largest bitwise AND of any non-empty contiguous subarray of `nums`. Return the length of the longest contiguous subarray whose bitwise AND equals `k`.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁶.""", longestSubarray,
 [[[1, 2, 3, 3, 2, 2]], [[1, 2, 3, 4]], [[5, 5, 1, 5, 5, 5]], [[7]], [[2] * 10]] + [[arr(ri(1, 50), 1, 4)] for _ in range(3)]
 + [[[R.choice([10**6, ri(1, 10**6)]) for _ in range(4000)]]])

# ---------- 2425 ----------
def xorAllNums(nums1, nums2):
    r = 0
    if len(nums2) % 2: r ^= reduce(lambda x, y: x ^ y, nums1)
    if len(nums1) % 2: r ^= reduce(lambda x, y: x ^ y, nums2)
    return r
check(xorAllNums, lambda a, b: reduce(lambda x, y: x ^ y, [x ^ y for x in a for y in b]), lambda: [arr(ri(1, 6), 0, 100), arr(ri(1, 6), 0, 100)])
P(2425, "xorAllNums", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Form every pairing `nums1[i] XOR nums2[j]` (one value for each pair of indices). Return the bitwise XOR of all these values.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1500, 0 ≤ values ≤ 10⁹.""", xorAllNums,
 [[[2, 1, 3], [10, 2, 5, 0]], [[1, 2], [3, 4]], [[7], [9]], [[0, 0], [5]]] + [[arr(ri(1, 30), 0, 10**9), arr(ri(1, 30), 0, 10**9)] for _ in range(4)]
 + [[arr(1500, 0, 10**9), arr(1499, 0, 10**9)]])

# ---------- 2429 ----------
def minimizeXor(num1, num2):
    k = pc(num2); x = 0
    for b in range(31, -1, -1):
        if k and num1 >> b & 1: x |= 1 << b; k -= 1
    for b in range(32):
        if k and not x >> b & 1: x |= 1 << b; k -= 1
    return x
check(minimizeXor, lambda a, b: min((x ^ a, x) for x in range(1 << 12) if pc(x) == pc(b))[1], lambda: [ri(1, 300), ri(1, 300)])
P(2429, "minimizeXor", [["num1", "number"], ["num2", "number"]], "number",
"""Find the positive integer `x` that has the same number of 1 bits as `num2` and makes `x XOR num1` as small as possible. Return `x` (it is unique).

Constraints: 1 ≤ num1, num2 ≤ 10⁹.""", minimizeXor,
 [[3, 5], [1, 12], [25, 72], [1, 1], [10**9, 1], [1, 2**29 - 1], [2**29, 7]] + [[ri(1, 10**9), ri(1, 10**9)] for _ in range(3)])

# ---------- 2433 ----------
def findArray(pref): return [pref[0]] + [pref[i] ^ pref[i - 1] for i in range(1, len(pref))]
def prefcase(n):
    a = arr(n, 0, 10**6); return [list(accumulate(a, lambda x, y: x ^ y))], a
for _ in range(100):
    c, a = prefcase(ri(1, 10)); assert findArray(*c) == a
P(2433, "findArray", [["pref", "number[]"]], "number[]",
"""`pref` is the prefix-XOR of a hidden array `arr`: `pref[i] = arr[0] XOR arr[1] XOR ... XOR arr[i]`. Return `arr` (it is unique).

Constraints: 1 ≤ pref.length ≤ 2000, 0 ≤ pref[i] ≤ 10⁶.""", findArray,
 [[[5, 2, 0, 3, 1]], [[13]], [[0, 0, 0]], [[1, 1]]] + [prefcase(ri(1, 50))[0] for _ in range(4)] + [prefcase(2000)[0]])

# ---------- 2506 ----------
def similarPairs(words):
    c = Counter(frozenset(w) for w in words); return sum(v * (v - 1) // 2 for v in c.values())
check(similarPairs, lambda ws: sum(set(ws[i]) == set(ws[j]) for i in range(len(ws)) for j in range(i + 1, len(ws))),
      lambda: [[word(ri(1, 4), "abc") for _ in range(ri(1, 10))]])
P(2506, "similarPairs", [["words", "string[]"]], "number",
"""Two strings are similar if they use exactly the same set of letters (counts do not matter). Return the number of index pairs `(i, j)` with `i < j` such that `words[i]` and `words[j]` are similar.

Constraints: 1 ≤ words.length ≤ 100, 1 ≤ words[i].length ≤ 100, lowercase letters.""", similarPairs,
 [[["aba", "aabb", "abcd", "bac", "aabc"]], [["aabb", "ab", "ba"]], [["nba", "cba", "dba"]], [["z"]], [["a"] * 100]]
 + [[[word(ri(1, 5), "abc") for _ in range(ri(1, 30))]] for _ in range(3)] + [[[word(ri(1, 100), "abcde") for _ in range(100)]]])

dump(__file__)

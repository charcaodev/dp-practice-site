from pk import *
pc = lambda x: bin(x).count("1")

# ======================= 2527 =======================
def xorBeauty(nums):
    return reduce(lambda a, b: a ^ b, nums, 0)
def xb_b(nums):
    r = 0
    for a in nums:
        for b in nums:
            for c in nums: r ^= (a | b) & c
    return r
check(xorBeauty, xb_b, lambda: [arr(ri(1, 7), 0, 31)])
P(2527, "xorBeauty", [["nums", "number[]"]], "number",
"""For three indices `i`, `j`, `k` (not necessarily distinct), the effective value of the triple is `(nums[i] | nums[j]) & nums[k]`. The xor-beauty of the array is the XOR of the effective values of all `n³` ordered triples. Return it.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁹.""", xorBeauty,
 [[[1, 4]], [[15, 45, 20, 2, 34, 35, 5, 44, 32, 30]], [[7]], [[5, 5]], [[1, 2, 3]]]
 + [[arr(ri(1, 200), 1, 10**9)] for _ in range(3)] + [[arr(3000, 1, 10**9)]])

# ======================= 2546 =======================
def makeStringsEqual(s, target):
    return ("1" in s) == ("1" in target)
def mse_b(s, target):
    seen = {s}; q = deque([s])
    while q:
        t = q.popleft()
        if t == target: return True
        for i in range(len(t)):
            for j in range(len(t)):
                if i == j: continue
                a, b = int(t[i]), int(t[j]); u = list(t)
                u[i] = str(a | b); u[j] = str(a ^ b); u = "".join(u)
                if u not in seen: seen.add(u); q.append(u)
    return False
check(makeStringsEqual, mse_b, lambda: (lambda n: [word(n, "01"), word(n, "01")])(ri(2, 6)))
P(2546, "makeStringsEqual", [["s", "string"], ["target", "string"]], "boolean",
"""You get two binary strings `s` and `target` of the same length. In one operation you pick two different indices `i` and `j` and, at the same time, set `s[i]` to `s[i] OR s[j]` and `s[j]` to `s[i] XOR s[j]` (using the old values on the right-hand side). You may do any number of operations. Return true if `s` can be made equal to `target`.

Constraints: 2 ≤ s.length = target.length ≤ 6000, both strings contain only '0' and '1'.""", makeStringsEqual,
 [["1010", "0110"], ["11", "00"], ["000", "000"], ["0000", "0100"], ["01", "10"], ["0000000", "0000000"]]
 + [(lambda n: [word(n, "01"), word(n, "01")])(ri(2, 50)) for _ in range(3)]
 + [["0" * 3000 + "1" + "0" * 2999, "1" * 6000], ["0" * 6000, "0" * 5999 + "1"]])

# ======================= 2564 =======================
def substringXorQueries(s, queries):
    best = {}; n = len(s)
    for L in range(1, 31):
        for l in range(n - L + 1):
            if L > 1 and s[l] == "0": continue
            v = int(s[l:l + L], 2)
            if v not in best: best[v] = [l, l + L - 1]
    return [best.get(a ^ b, [-1, -1]) for a, b in queries]
def sxq_b(s, queries):
    out = []
    for a, b in queries:
        w = a ^ b; res = [-1, -1]
        for L in range(1, len(s) + 1):
            for l in range(len(s) - L + 1):
                if int(s[l:l + L], 2) == w: res = [l, l + L - 1]; break
            if res[0] != -1: break
        out.append(res)
    return out
def sxqCase(n, m):
    s = word(n, "01"); qs = []
    for _ in range(m):
        if R.random() < .7:
            l = ri(0, n - 1); v = int(s[l:l + ri(1, min(30, n - l))], 2)
        else: v = ri(0, 2**ri(1, 30) - 1)
        while True:
            a = ri(0, 10**9); b = a ^ v
            if b <= 10**9: break
        qs.append([a, b])
    return [s, qs]
check(substringXorQueries, sxq_b, lambda: sxqCase(ri(1, 10), 4))
P(2564, "substringXorQueries", [["s", "string"], ["queries", "number[][]"]], "number[][]",
"""You get a binary string `s` and queries `[first, second]`. For each query, find the shortest substring of `s` whose value, read as a binary number (leading zeros allowed), equals `val` with `val XOR first = second`. Answer with its endpoints `[left, right]` (0-indexed, inclusive). If several shortest substrings work, take the one with the smallest `left`. If none exists, answer `[-1, -1]`.

Constraints: 1 ≤ s.length ≤ 2000, 1 ≤ queries.length ≤ 500, 0 ≤ first, second ≤ 10⁹.""", substringXorQueries,
 [["101101", [[0, 5], [1, 2]]], ["0101", [[12, 8]]], ["1", [[4, 5]]], ["0", [[3, 3], [0, 1]]], ["000111", [[7, 0], [0, 15]]]]
 + [sxqCase(ri(1, 60), 20) for _ in range(3)] + [sxqCase(2000, 500)])

# ======================= 2568 =======================
def minImpossibleOR(nums):
    s = set(nums); p = 1
    while p in s: p *= 2
    return p
def mio_b(nums):
    ors = {0}
    for x in nums: ors |= {o | x for o in ors}
    v = 1
    while v in ors: v += 1
    return v
check(minImpossibleOR, mio_b, lambda: [arr(ri(1, 9), 1, 20)])
P(2568, "minImpossibleOR", [["nums", "number[]"]], "number",
"""A positive integer `x` is expressible if some non-empty subsequence of `nums` has bitwise OR equal to `x`. Return the smallest positive integer that is not expressible.

Constraints: 1 ≤ nums.length ≤ 1300, 1 ≤ nums[i] ≤ 10⁹.""", minImpossibleOR,
 [[[2, 1]], [[5, 3, 2]], [[1, 2, 4, 8, 3]], [[3]], [[1]]]
 + [[arr(ri(1, 50), 1, 40)] for _ in range(3)]
 + [[[2**i for i in range(30)] + arr(1200, 1, 10**9)], [[2**i for i in range(30) if i != 27] + arr(1200, 1, 10**8)]])

# ======================= 2595 =======================
def evenOddBit(n):
    return [pc(n & 0x55555555), pc(n & 0xAAAAAAAA)]
def eob_b(n):
    e = o = 0
    for i, c in enumerate(reversed(bin(n)[2:])):
        if c == "1":
            if i % 2: o += 1
            else: e += 1
    return [e, o]
check(evenOddBit, eob_b, lambda: [ri(1, 1000)])
P(2595, "evenOddBit", [["n", "number"]], "number[]",
"""Number the bits of a positive integer `n` from 0 at the least significant end. Return `[even, odd]`, where `even` is how many set bits sit at even positions and `odd` how many at odd positions.

Constraints: 1 ≤ n ≤ 1000.""", evenOddBit,
 [[50], [2], [1], [1000], [1023 & 1000], [341], [682], [999], [512]])

# ======================= 2657 =======================
def findThePrefixCommonArray(A, B):
    seen = [0] * (len(A) + 1); c = 0; out = []
    for a, b in zip(A, B):
        seen[a] += 1; c += seen[a] == 2
        seen[b] += 1; c += seen[b] == 2
        out.append(c)
    return out
def fpca_b(A, B): return [len(set(A[:i + 1]) & set(B[:i + 1])) for i in range(len(A))]
def perm(n): p = list(range(1, n + 1)); R.shuffle(p); return p
check(findThePrefixCommonArray, fpca_b, lambda: (lambda n: [perm(n), perm(n)])(ri(1, 8)))
P(2657, "findThePrefixCommonArray", [["A", "number[]"], ["B", "number[]"]], "number[]",
"""`A` and `B` are both permutations of `1..n`. Return an array `C` where `C[i]` is the number of values that appear in both `A[0..i]` and `B[0..i]`.

Constraints: 1 ≤ n ≤ 2000.""", findThePrefixCommonArray,
 [[[1, 3, 2, 4], [3, 1, 2, 4]], [[2, 3, 1], [3, 1, 2]], [[1], [1]], [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]], [[1, 2, 3], [1, 2, 3]]]
 + [(lambda n: [perm(n), perm(n)])(ri(2, 50)) for _ in range(3)] + [[perm(2000), perm(2000)]])

# ======================= 2683 =======================
def doesValidArrayExist(derived):
    return reduce(lambda a, b: a ^ b, derived, 0) == 0
def dvae_b(derived):
    n = len(derived)
    for o in product([0, 1], repeat=n):
        if all(o[i] ^ o[(i + 1) % n] == derived[i] for i in range(n)): return True
    return False
check(doesValidArrayExist, dvae_b, lambda: [arr(ri(1, 8), 0, 1)])
P(2683, "doesValidArrayExist", [["derived", "number[]"]], "boolean",
"""A hidden binary array `original` of length `n` produced `derived` of the same length: `derived[i] = original[i] XOR original[i + 1]` for `i < n - 1`, and `derived[n - 1] = original[n - 1] XOR original[0]`. Given `derived`, return true if some binary array `original` could have produced it.

Constraints: 1 ≤ n ≤ 8000, each derived[i] is 0 or 1.""", doesValidArrayExist,
 [[[1, 1, 0]], [[1, 0]], [[1, 1]], [[0]], [[1]]]
 + [[arr(ri(1, 50), 0, 1)] for _ in range(3)] + [[arr(8000, 0, 1)], [[1] * 8000]])

# ======================= 2732 =======================
def goodSubsetofBinaryMatrix(grid):
    masks = [sum(b << i for i, b in enumerate(r)) for r in grid]
    first = {}
    for i, m in enumerate(masks): first.setdefault(m, i)
    if 0 in first: return [first[0]]
    best = None
    for a in first:
        for b in first:
            if a & b == 0:
                c = sorted([first[a], first[b]])
                if best is None or c < best: best = c
    return best or []
def gs_b(grid):
    m, n = len(grid), len(grid[0])
    for k in range(1, m + 1):
        for c in combinations(range(m), k):
            if all(sum(grid[i][j] for i in c) <= k // 2 for j in range(n)): return list(c)
    return []
check(goodSubsetofBinaryMatrix, gs_b, lambda: [grid(ri(1, 8), ri(1, 4), 0, 1) if R.random() < .3 else [[1 if R.random() < .7 else 0 for _ in range(4)] for _ in range(ri(1, 9))]], 400)
P(2732, "goodSubsetofBinaryMatrix", [["grid", "number[][]"]], "number[]",
"""You get an `m x n` binary matrix. A non-empty set of rows is good when, for every column, the sum of that column over the chosen rows is at most `floor(k / 2)`, where `k` is the number of chosen rows.

Return a good set as a sorted list of row indices: among all good sets pick one with the fewest rows, and among those the one whose sorted index list is lexicographically smallest. Return an empty list if no good set exists.

Constraints: 1 ≤ m ≤ 900, 1 ≤ n ≤ 5, grid[i][j] is 0 or 1.""", goodSubsetofBinaryMatrix,
 [[[[0, 1, 1, 0], [0, 0, 0, 1], [1, 1, 1, 1]]], [[[0]]], [[[1, 1, 1]]], [[[1, 0], [1, 0], [0, 1]]], [[[1, 1], [0, 1], [1, 0], [0, 0]]]]
 + [[[[1 if R.random() < .6 else 0 for _ in range(5)] for _ in range(ri(2, 30))]] for _ in range(3)]
 + [[[[1 if R.random() < .5 else 0 for _ in range(5)] for _ in range(900)]],
    [[[1, 1, 1, 1, 1]] * 899 + [[0, 0, 0, 0, 1]]],
    [[[1, 1, 0, 1, 1]] * 500 + [[0, 1, 1, 0, 1]] * 399 + [[1, 0, 1, 0, 0]]]])

# ======================= 2749 =======================
def makeTheIntegerZero(num1, num2):
    for k in range(1, 61):
        x = num1 - k * num2
        if x >= k and pc(x) <= k: return k
    return -1
def mtiz_b(num1, num2):
    @lru_cache(None)
    def can(x, k):
        if k == 0: return x == 0
        p = 1
        while p <= x and p <= 2**60:
            if can(x - p, k - 1): return True
            p *= 2
        return False
    for k in range(1, 61):
        x = num1 - k * num2
        if x >= 0 and can(x, k): return k
    return -1
check(makeTheIntegerZero, mtiz_b, lambda: [ri(1, 40), ri(-4, 8)], 300)
assert makeTheIntegerZero(3, -2) == 3 and makeTheIntegerZero(5, 7) == -1
P(2749, "makeTheIntegerZero", [["num1", "number"], ["num2", "number"]], "number",
"""In one operation you pick an integer `i` with `0 ≤ i ≤ 60` and subtract `2^i + num2` from `num1`. Return the minimum number of operations needed to make `num1` exactly 0, or -1 if it cannot be done.

Constraints: 1 ≤ num1 ≤ 10⁹, -10⁹ ≤ num2 ≤ 10⁹.""", makeTheIntegerZero,
 [[3, -2], [5, 7], [1, 0], [8, 0], [1000000000, -1000000000], [1000000000, 1000000000], [7, 1], [1000000000, 1], [85, 42], [100, -3]]
 + [[ri(1, 10**9), ri(-10**9, 10**9)] for _ in range(4)] + [[ri(1, 10**9), ri(-100, 100)] for _ in range(6)])

# ======================= 2802 =======================
def kthLuckyNumber(k):
    return bin(k + 1)[3:].replace("0", "4").replace("1", "7")
def kln_b(k):
    out = []; L = 1
    while len(out) < k:
        out += ["".join(p) for p in product("47", repeat=L)]; L += 1
    return out[k - 1]
check(kthLuckyNumber, kln_b, lambda: [ri(1, 300)])
P(2802, "kthLuckyNumber", [["k", "number"]], "string",
"""A lucky number is a positive integer whose decimal digits are all 4 or 7. List the lucky numbers in increasing order: 4, 7, 44, 47, ... Return the `k`-th of them (1-indexed) as a string.

Constraints: 1 ≤ k ≤ 10⁹.""", kthLuckyNumber,
 [[4], [10], [1], [2], [3], [6], [1000000000], [123456789], [2**20 - 2], [2**20 - 1]])

# ======================= 2835 =======================
def minOperations2835(nums, target):
    if sum(nums) < target: return -1
    cnt = [0] * 64
    for x in nums: cnt[x.bit_length() - 1] += 1
    ops = 0
    for i in range(62):
        if target >> i & 1:
            if cnt[i]: cnt[i] -= 1
            else:
                j = i + 1
                while cnt[j] == 0: j += 1
                ops += j - i; cnt[j] -= 1
                for t in range(i, j): cnt[t] += 1
        cnt[i + 1] += cnt[i] // 2
    return ops
def mo2835_b(nums, target):
    def ok(t):
        s = 1
        for x in t: s |= s << x
        return s >> target & 1
    st = tuple(sorted(nums)); seen = {st}; q = deque([(st, 0)])
    while q:
        t, d = q.popleft()
        if ok(t): return d
        for i, x in enumerate(t):
            if x > 1:
                u = tuple(sorted(t[:i] + t[i + 1:] + (x // 2, x // 2)))
                if u not in seen: seen.add(u); q.append((u, d + 1))
    return -1
check(minOperations2835, mo2835_b, lambda: [[R.choice([1, 2, 4, 8, 16]) for _ in range(ri(1, 4))], ri(1, 40)])
P(2835, "minOperations", [["nums", "number[]"], ["target", "number"]], "number",
"""`nums` holds powers of two. In one operation you pick an element greater than 1, remove it, and append two copies of half its value. Return the minimum number of operations after which some subsequence of `nums` sums to exactly `target`, or -1 if that is impossible.

Constraints: 1 ≤ nums.length ≤ 1000, each nums[i] is a power of two with 1 ≤ nums[i] ≤ 2³⁰, 1 ≤ target < 2³¹.""", minOperations2835,
 [[[1, 2, 8], 7], [[1, 32, 1, 2], 12], [[1, 32, 1], 35], [[1], 1], [[2**30], 1], [[1, 1, 1], 4]]
 + [[[2**ri(0, 8) for _ in range(ri(1, 20))], ri(1, 600)] for _ in range(3)]
 + [[[2**ri(0, 30) for _ in range(1000)], ri(1, 2**31 - 1)] for _ in range(2)] + [[[2**30] * 2, 2**31 - 1]])

# ======================= 2857 =======================
def countPairs2857(coordinates, k):
    c = Counter(); res = 0
    for x, y in coordinates:
        for a in range(k + 1):
            res += c[(x ^ a, y ^ (k - a))]
        c[(x, y)] += 1
    return res
def cp2857_b(coordinates, k):
    n = len(coordinates)
    return sum((coordinates[i][0] ^ coordinates[j][0]) + (coordinates[i][1] ^ coordinates[j][1]) == k for i in range(n) for j in range(i + 1, n))
check(countPairs2857, cp2857_b, lambda: [grid(ri(2, 10), 2, 0, 7), ri(0, 8)])
P(2857, "countPairs", [["coordinates", "number[][]"], ["k", "number"]], "number",
"""Define the distance between points `(x1, y1)` and `(x2, y2)` as `(x1 XOR x2) + (y1 XOR y2)`. Given a list of points and an integer `k`, return the number of index pairs `i < j` whose points are at distance exactly `k`.

Constraints: 2 ≤ coordinates.length ≤ 1000, 0 ≤ x, y ≤ 10⁶, 0 ≤ k ≤ 100.""", countPairs2857,
 [[[[1, 2], [4, 2], [1, 3], [5, 2]], 5], [[[1, 3], [1, 3], [1, 3], [1, 3], [1, 3]], 0], [[[0, 0], [1, 1]], 1]]
 + [[grid(ri(2, 40), 2, 0, 15), ri(0, 20)] for _ in range(3)]
 + [[grid(1000, 2, 0, 127), ri(0, 100)], [grid(1000, 2, 0, 10**6), 100], [[[5, 5]] * 1000, 0]])

# ======================= 2859 =======================
def sumIndicesWithKSetBits(nums, k):
    return sum(v for i, v in enumerate(nums) if pc(i) == k)
P(2859, "sumIndicesWithKSetBits", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the sum of `nums[i]` over all indices `i` (0-indexed) whose binary representation has exactly `k` set bits.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ 10.""", sumIndicesWithKSetBits,
 [[[5, 10, 1, 5, 2], 1], [[4, 3, 2, 1], 2], [[7], 0], [[7, 8], 0], [[1] * 1000, 10], [[1] * 1000, 9]]
 + [[arr(ri(1, 100), 1, 10**5), ri(0, 6)] for _ in range(3)] + [[arr(1000, 1, 10**5), ri(0, 10)] for _ in range(2)])

# ======================= 2869 =======================
def minOperations2869(nums, k):
    seen = set()
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] <= k: seen.add(nums[i])
        if len(seen) == k: return len(nums) - i
def mo2869_b(nums, k):
    for t in range(1, len(nums) + 1):
        if set(range(1, k + 1)) <= set(nums[-t:]): return t
def mo2869Case(n):
    a = arr(n, 1, n); k = ri(1, n)
    for v, p in zip(range(1, k + 1), R.sample(range(n), k)): a[p] = v
    return [a, k]
check(minOperations2869, mo2869_b, lambda: mo2869Case(ri(1, 8)))
P(2869, "minOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you remove the last element of `nums` and put it into your collection. Return the minimum number of operations after which your collection contains every integer from 1 to `k`. The input guarantees this is possible.

Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ nums.length, 1 ≤ k ≤ nums.length.""", minOperations2869,
 [[[3, 1, 5, 4, 2], 2], [[3, 1, 5, 4, 2], 5], [[3, 2, 5, 3, 1], 3], [[1], 1], [[1, 2, 2, 2], 1]]
 + [mo2869Case(ri(2, 20)) for _ in range(3)] + [mo2869Case(50), [list(range(1, 51)), 50]])

# ======================= 2871 =======================
def maxSubarrays(nums):
    cnt = 0; cur = -1
    for x in nums:
        cur &= x
        if cur == 0: cnt += 1; cur = -1
    return max(cnt, 1)
def ms_b(nums):
    n = len(nums); best = None
    for cuts in product([0, 1], repeat=n - 1):
        segs, cur = [], nums[0]
        for i in range(1, n):
            if cuts[i - 1]: segs.append(cur); cur = nums[i]
            else: cur &= nums[i]
        segs.append(cur); key = (sum(segs), -len(segs))
        if best is None or key < best: best = key
    return -best[1]
check(maxSubarrays, ms_b, lambda: [arr(ri(1, 9), 0, 7)])
P(2871, "maxSubarrays", [["nums", "number[]"]], "number",
"""Split `nums` into one or more contiguous subarrays covering every element exactly once. The score of a subarray is the bitwise AND of its elements. Among all splits whose total score (sum of subarray scores) is as small as possible, return the largest possible number of subarrays.

Constraints: 1 ≤ nums.length ≤ 6000, 0 ≤ nums[i] ≤ 10⁶.""", maxSubarrays,
 [[[1, 0, 2, 0, 1, 2]], [[5, 7, 1, 3]], [[0]], [[0, 0, 0, 0]], [[6]], [[1, 2, 1, 2, 4]]]
 + [[arr(ri(1, 60), 0, 15)] for _ in range(3)] + [[arr(3000, 0, 10**6)], [arr(6000, 0, 3)]])

# ======================= 2897 =======================
def maxSum2897(nums, k):
    cnt = [0] * 31
    for x in nums:
        for b in range(31):
            if x >> b & 1: cnt[b] += 1
    res = 0
    for _ in range(k):
        x = 0
        for b in range(31):
            if cnt[b]: cnt[b] -= 1; x |= 1 << b
        res = (res + x * x) % MOD
    return res
def ms2897_b(nums, k):
    st = tuple(nums); seen = {st}; q = deque([st]); best = 0
    while q:
        t = q.popleft()
        best = max(best, sum(v * v for v in sorted(t)[-k:]))
        for i in range(len(t)):
            for j in range(len(t)):
                if i != j:
                    u = list(t); u[i], u[j] = t[i] & t[j], t[i] | t[j]; u = tuple(u)
                    if u not in seen: seen.add(u); q.append(u)
    return best % MOD
check(maxSum2897, ms2897_b, lambda: (lambda n: [arr(n, 1, 7), ri(1, n)])(ri(1, 4)))
P(2897, "maxSum", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you pick two different indices `i` and `j` and, simultaneously, set `nums[i]` to `nums[i] AND nums[j]` and `nums[j]` to `nums[i] OR nums[j]`. After any number of operations you choose `k` elements of the array. Return the maximum possible sum of their squares, modulo 10⁹ + 7.

Constraints: 1 ≤ k ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹.""", maxSum2897,
 [[[2, 6, 5, 8], 2], [[4, 5, 4, 7], 3], [[3], 1], [[1, 2, 4, 8], 1], [[1, 2, 4, 8], 4]]
 + [(lambda n: [arr(n, 1, 10**9), ri(1, n)])(ri(1, 50)) for _ in range(3)] + [[arr(1500, 1, 10**9), 1500], [arr(1500, 1, 10**9), 7]])

# ======================= 2917 =======================
def findKOr(nums, k):
    return sum(1 << b for b in range(31) if sum(x >> b & 1 for x in nums) >= k)
P(2917, "findKOr", [["nums", "number[]"], ["k", "number"]], "number",
"""The K-or of `nums` is the number whose bit `b` is set exactly when at least `k` elements of `nums` have bit `b` set. Return it.

Constraints: 1 ≤ nums.length ≤ 50, 0 ≤ nums[i] < 2³¹, 1 ≤ k ≤ nums.length.""", findKOr,
 [[[7, 12, 9, 8, 9, 15], 4], [[2, 12, 1, 11, 4, 5], 6], [[10, 8, 5, 9, 11, 6, 8], 1], [[0], 1], [[2**31 - 1] * 3, 3]]
 + [(lambda n: [arr(n, 0, 2**31 - 1), ri(1, n)])(ri(1, 50)) for _ in range(3)] + [(lambda n: [arr(n, 0, 15), ri(1, 10)])(50) for _ in range(2)])

# ======================= 2939 =======================
def maximumXorProduct(a, b, n):
    low = (1 << n) - 1
    ax, bx = a & ~low, b & ~low
    for i in range(n - 1, -1, -1):
        p, q = a >> i & 1, b >> i & 1
        if p == q: ax |= 1 << i; bx |= 1 << i
        elif ax > bx: bx |= 1 << i
        else: ax |= 1 << i
    return ax * bx % MOD
def mxp_b(a, b, n): return max((a ^ x) * (b ^ x) for x in range(1 << n)) % MOD
check(maximumXorProduct, mxp_b, lambda: [ri(0, 255), ri(0, 255), ri(0, 7)], 400)
P(2939, "maximumXorProduct", [["a", "number"], ["b", "number"], ["n", "number"]], "number",
"""Return the maximum of `(a XOR x) * (b XOR x)` over all integers `x` with `0 ≤ x < 2^n`, modulo 10⁹ + 7. Maximize the true product first, then take it modulo 10⁹ + 7.

Constraints: 0 ≤ a, b < 2⁵⁰, 0 ≤ n ≤ 50.""", maximumXorProduct,
 [[12, 5, 4], [6, 7, 5], [1, 6, 3], [0, 0, 0], [0, 0, 50], [5, 9, 0], [2**50 - 1, 0, 50]]
 + [[ri(0, 2**50 - 1), ri(0, 2**50 - 1), ri(0, 50)] for _ in range(6)] + [[ri(0, 1000), ri(0, 1000), ri(10, 50)] for _ in range(2)])

# ======================= 2980 =======================
def hasTrailingZeros(nums): return sum(x % 2 == 0 for x in nums) >= 2
def htz_b(nums): return any((nums[i] | nums[j]) % 2 == 0 for i in range(len(nums)) for j in range(i + 1, len(nums)))
check(hasTrailingZeros, htz_b, lambda: [arr(ri(2, 6), 1, 20)])
P(2980, "hasTrailingZeros", [["nums", "number[]"]], "boolean",
"""Return true if you can choose two or more elements of `nums` whose bitwise OR has at least one trailing zero in binary (that is, the OR is even).

Constraints: 2 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100.""", hasTrailingZeros,
 [[[1, 2, 3, 4, 5]], [[2, 4, 8, 16]], [[1, 3, 5, 7, 9]], [[2, 3]], [[2, 2]], [[1, 1]]]
 + [[arr(ri(2, 100), 1, 100)] for _ in range(3)] + [[[R.choice([1, 3, 5, 99]) for _ in range(99)] + [100]]])

# ======================= 2997 =======================
def minOperations2997(nums, k): return pc(reduce(lambda a, b: a ^ b, nums, k))
def mo2997_b(nums, k):
    x = reduce(lambda a, b: a ^ b, nums, 0)
    return sum((x >> b & 1) != (k >> b & 1) for b in range(25))
check(minOperations2997, mo2997_b, lambda: [arr(ri(1, 6), 0, 63), ri(0, 63)])
P(2997, "minOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you flip a single bit (including leading zero bits) of any element of `nums`. Return the minimum number of operations to make the XOR of all elements equal to `k`.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁶, 0 ≤ k ≤ 10⁶.""", minOperations2997,
 [[[2, 1, 3, 4], 1], [[2, 0, 2, 0], 0], [[0], 1000000], [[5], 5], [[1, 2, 4], 0]]
 + [[arr(ri(1, 100), 0, 10**6), ri(0, 10**6)] for _ in range(3)] + [[arr(3000, 0, 10**6), ri(0, 10**6)]])

# ======================= 3011 =======================
def canSortArray(nums):
    prev_max = 0; i = 0; n = len(nums)
    while i < n:
        j = i
        while j < n and pc(nums[j]) == pc(nums[i]): j += 1
        if min(nums[i:j]) < prev_max: return False
        prev_max = max(nums[i:j]); i = j
    return True
def csa_b(nums):
    a = nums[:]; ch = True
    while ch:
        ch = False
        for i in range(len(a) - 1):
            if a[i] > a[i + 1] and pc(a[i]) == pc(a[i + 1]): a[i], a[i + 1] = a[i + 1], a[i]; ch = True
    return a == sorted(a)
check(canSortArray, csa_b, lambda: [arr(ri(1, 7), 1, 16)], 400)
P(3011, "canSortArray", [["nums", "number[]"]], "boolean",
"""You may swap two adjacent elements of `nums` whenever they have the same number of set bits, any number of times. Return true if the array can be sorted in non-decreasing order this way.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 2⁸.""", canSortArray,
 [[[8, 4, 2, 30, 15]], [[1, 2, 3, 4, 5]], [[3, 16, 8, 4, 2]], [[7]], [[256, 1, 2]], [[5, 3, 6, 9]]]
 + [[arr(ri(1, 100), 1, 256)] for _ in range(3)]
 + [[sorted(arr(30, 1, 256), key=lambda v: (pc(v) > 3, v))], [[1, 2, 4, 8, 16, 32, 64, 128, 256] * 10 + [3, 5, 6]]])

# ======================= 3022 =======================
def minOrAfterOperations(nums, k):
    ans = 0; mask = 0
    for b in range(29, -1, -1):
        mask |= 1 << b; cnt = 0; cur = -1
        for x in nums:
            cur &= x
            if cur & mask: cnt += 1
            else: cur = -1
        if cnt > k: ans |= 1 << b; mask ^= 1 << b
    return ans
def moao_b(nums, k):
    n = len(nums); best = None
    for cuts in product([0, 1], repeat=n - 1):
        if n - 1 - sum(cuts) > k: continue
        o, cur = 0, nums[0]
        for i in range(1, n):
            if cuts[i - 1]: o |= cur; cur = nums[i]
            else: cur &= nums[i]
        o |= cur
        best = o if best is None else min(best, o)
    return best
check(minOrAfterOperations, moao_b, lambda: (lambda n: [arr(n, 0, 31), ri(0, n - 1)])(ri(1, 9)), 400)
P(3022, "minOrAfterOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you pick an index `i < nums.length - 1` and replace the two adjacent elements `nums[i]` and `nums[i + 1]` by the single element `nums[i] AND nums[i + 1]`. Doing at most `k` operations, return the smallest possible bitwise OR of the remaining elements.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] < 2³⁰, 0 ≤ k < nums.length.""", minOrAfterOperations,
 [[[3, 5, 3, 2, 7], 2], [[7, 3, 15, 14, 2, 8], 4], [[10, 7, 10, 3, 9, 14, 9, 4], 1], [[5], 0], [[6, 1], 1]]
 + [(lambda n: [arr(n, 0, 2**30 - 1), ri(0, n - 1)])(ri(1, 40)) for _ in range(3)]
 + [[arr(2000, 0, 2**30 - 1), 1000], [arr(3000, 0, 255), 2999]])

# ======================= 3133 =======================
def minEnd(n, x):
    r = x; m = n - 1; b = 0
    while m:
        if not (x >> b & 1):
            r |= (m & 1) << b; m >>= 1
        b += 1
    return r
def me_b(n, x):
    v = x
    for _ in range(n - 1): v = (v + 1) | x
    return v
check(minEnd, me_b, lambda: [ri(1, 50), ri(1, 64)], 400)
P(3133, "minEnd", [["n", "number"], ["x", "number"]], "number",
"""Build a strictly increasing array of `n` positive integers whose bitwise AND is exactly `x`. Return the smallest possible value of its last element.

Constraints: 1 ≤ n ≤ 10⁸, 1 ≤ x ≤ 10⁸.""", minEnd,
 [[3, 4], [2, 7], [1, 5], [100000000, 1], [100000000, 100000000], [5, 1], [10**8, 2**26 - 1]]
 + [[ri(1, 10**8), ri(1, 10**8)] for _ in range(5)] + [[ri(1, 1000), ri(1, 1000)] for _ in range(2)])

# ======================= 3141 =======================
def maxHammingDistances(nums, m):
    full = (1 << m) - 1; d = [-1] * (1 << m); q = deque()
    for x in nums:
        c = x ^ full
        if d[c] < 0: d[c] = 0; q.append(c)
    while q:
        v = q.popleft()
        for b in range(m):
            u = v ^ (1 << b)
            if d[u] < 0: d[u] = d[v] + 1; q.append(u)
    return [m - d[x] for x in nums]
def mhd_b(nums, m): return [max(pc(a ^ b) for j, b in enumerate(nums) if j != i) for i, a in enumerate(nums)]
check(maxHammingDistances, mhd_b, lambda: (lambda m: [arr(ri(2, 8), 0, 2**m - 1), m])(ri(1, 5)))
P(3141, "maxHammingDistances", [["nums", "number[]"], ["m", "number"]], "number[]",
"""Every element of `nums` satisfies `0 ≤ nums[i] < 2^m`. The Hamming distance of two numbers is the number of bit positions (among the `m` lowest) where they differ. Return an array whose `i`-th entry is the largest Hamming distance between `nums[i]` and any element at a different index `j ≠ i`.

Constraints: 1 ≤ m ≤ 14, 2 ≤ nums.length ≤ min(2^m, 2000).""", maxHammingDistances,
 [[[9, 12, 9, 11], 4], [[3, 4, 6, 10], 4], [[0, 1], 1], [[5, 5], 3], [[0, 7, 1], 3]]
 + [(lambda m: [arr(ri(2, min(2**m, 40)), 0, 2**m - 1), m])(ri(1, 10)) for _ in range(3)]
 + [[arr(2000, 0, 2**14 - 1), 14], [R.sample(range(2**14), 3) , 14], [arr(2000, 0, 2**12 - 1), 14]])

# ======================= 3158 =======================
def duplicateNumbersXOR(nums):
    return reduce(lambda a, b: a ^ b, [v for v, c in Counter(nums).items() if c == 2], 0)
def dnx_b(nums):
    r = 0
    for v in set(nums):
        if nums.count(v) == 2: r ^= v
    return r
def dnxCase(n):
    vals = R.sample(range(1, 51), n); out = []
    for v in vals: out += [v] * R.choice([1, 2])
    R.shuffle(out); return [out]
check(duplicateNumbersXOR, dnx_b, lambda: dnxCase(ri(1, 8)))
P(3158, "duplicateNumbersXOR", [["nums", "number[]"]], "number",
"""Each number in `nums` appears either once or twice. Return the XOR of all numbers that appear twice (each counted once), or 0 if there are none.

Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 50.""", duplicateNumbersXOR,
 [[[1, 2, 1, 3]], [[1, 2, 3]], [[1, 2, 2, 1]], [[7]], [[5, 5]]] + [dnxCase(ri(2, 25)) for _ in range(4)])

# ======================= 3173 =======================
def orArray(nums): return [nums[i] | nums[i + 1] for i in range(len(nums) - 1)]
P(3173, "orArray", [["nums", "number[]"]], "number[]",
"""Return an array of length `n - 1` whose `i`-th entry is `nums[i] OR nums[i + 1]`.

Constraints: 2 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 100.""", orArray,
 [[[1, 3, 7, 15]], [[8, 4, 2]], [[5, 4, 9, 11]], [[0, 0]], [[100, 0]]] + [[arr(ri(2, 100), 0, 100)] for _ in range(4)])

# ======================= 3199 / 3215 =======================
def tripletCount(a, b, c):
    def par(v):
        e = sum(pc(x) % 2 == 0 for x in v); return e, len(v) - e
    (ae, ao), (be, bo), (ce, co) = par(a), par(b), par(c)
    return ae * be * ce + ae * bo * co + ao * be * co + ao * bo * ce
def tc_b(a, b, c): return sum(pc(x ^ y ^ z) % 2 == 0 for x in a for y in b for z in c)
check(tripletCount, tc_b, lambda: [arr(ri(1, 6), 0, 100), arr(ri(1, 6), 0, 100), arr(ri(1, 6), 0, 100)])
TC_TXT = """You get three integer arrays `a`, `b` and `c`. Count the triples of indices `(i, j, k)` such that `a[i] XOR b[j] XOR c[k]` has an even number of set bits.

Constraints: """
P(3199, "tripletCount", [["a", "number[]"], ["b", "number[]"], ["c", "number[]"]], "number", TC_TXT +
"1 ≤ a.length, b.length, c.length ≤ 100, 0 ≤ a[i], b[i], c[i] ≤ 100.", tripletCount,
 [[[1], [2], [3]], [[1, 1], [2, 3], [1, 5]], [[0], [0], [0]], [[1], [1], [1]]]
 + [[arr(ri(1, 100), 0, 100), arr(ri(1, 100), 0, 100), arr(ri(1, 100), 0, 100)] for _ in range(4)])
P(3215, "tripletCount", [["a", "number[]"], ["b", "number[]"], ["c", "number[]"]], "number", TC_TXT +
"1 ≤ a.length, b.length, c.length ≤ 1000, 0 ≤ a[i], b[i], c[i] ≤ 10⁹.", tripletCount,
 [[[1], [2], [3]], [[1, 1], [2, 3], [1, 5]], [[0], [0], [0]], [[1], [1], [1]]]
 + [[arr(ri(1, 100), 0, 10**9), arr(ri(1, 100), 0, 10**9), arr(ri(1, 100), 0, 10**9)] for _ in range(3)]
 + [[arr(1000, 0, 10**9), arr(1000, 0, 10**9), arr(1000, 0, 10**9)]])

# ======================= 3226 =======================
def minChanges(n, k): return -1 if n & k != k else pc(n ^ k)
def mc_b(n, k):
    seen = {n: 0}; q = deque([n])
    while q:
        v = q.popleft()
        if v == k: return seen[v]
        for b in range(21):
            if v >> b & 1 and v ^ (1 << b) not in seen: seen[v ^ (1 << b)] = seen[v] + 1; q.append(v ^ (1 << b))
    return -1
check(minChanges, mc_b, lambda: [ri(1, 64), ri(1, 64)])
P(3226, "minChanges", [["n", "number"], ["k", "number"]], "number",
"""In one change you pick a bit of `n` that is 1 and turn it into 0. Return the minimum number of changes needed to make `n` equal to `k`, or -1 if it is impossible.

Constraints: 1 ≤ n, k ≤ 10⁶.""", minChanges,
 [[13, 4], [21, 21], [14, 13], [1, 1], [1000000, 1], [1000000, 999936], [7, 1]]
 + [[ri(1, 10**6), ri(1, 10**6)] for _ in range(3)] + [(lambda n: [n, n & ri(1, 10**6) or n])(ri(1, 10**6)) for _ in range(3)])

# ======================= 3283 =======================
KN = [(1, 2), (2, 1), (-1, 2), (-2, 1), (1, -2), (2, -1), (-1, -2), (-2, -1)]
def knight_bfs(sx, sy):
    d = [-1] * 2500; d[sx * 50 + sy] = 0; q = [(sx, sy)]
    for x, y in q:
        nd = d[x * 50 + y] + 1
        for dx, dy in KN:
            u, v = x + dx, y + dy
            if 0 <= u < 50 and 0 <= v < 50 and d[u * 50 + v] < 0: d[u * 50 + v] = nd; q.append((u, v))
    return d
def maxMoves(kx, ky, positions):
    n = len(positions); pts = positions + [[kx, ky]]
    D = []
    for x, y in pts:
        d = knight_bfs(x, y); D.append([d[p * 50 + q] for p, q in positions])
    full = (1 << n) - 1
    dp = [[0] * (n + 1) for _ in range(1 << n)]
    for mask in range(full - 1, -1, -1):
        alice = pc(mask) % 2 == 0
        for last in range(n + 1):
            if last < n and not mask >> last & 1: continue
            if last == n and mask: continue
            best = None; row = D[last]
            for j in range(n):
                if mask >> j & 1: continue
                v = row[j] + dp[mask | 1 << j][j]
                if best is None or (v > best if alice else v < best): best = v
            dp[mask][last] = best
    return dp[0][n]
def mm_b(kx, ky, positions):
    D = {}
    for x, y in positions + [[kx, ky]]:
        d = knight_bfs(x, y); D[(x, y)] = d
    def go(cur, rest, alice):
        if not rest: return 0
        vals = [D[cur][p[0] * 50 + p[1]] + go(tuple(p), [r for r in rest if r != p], not alice) for p in rest]
        return max(vals) if alice else min(vals)
    return go((kx, ky), positions, True)
def mmCase(n):
    cells = R.sample(range(2500), n + 1)
    return [cells[0] // 50, cells[0] % 50, [[c // 50, c % 50] for c in cells[1:]]]
check(maxMoves, mm_b, lambda: mmCase(ri(1, 4)), 30)
P(3283, "maxMoves", [["kx", "number"], ["ky", "number"], ["positions", "number[][]"]], "number",
"""A 50 x 50 board has a knight at `(kx, ky)` and pawns at the cells in `positions`. Alice and Bob take turns, Alice first. On a turn, the player picks any pawn still on the board, and the knight captures it using the fewest knight moves possible from where it stands; it may pass over other pawns without capturing them, and only the chosen pawn is captured. The game ends when no pawns remain. Alice wants the total number of knight moves made in the game to be as large as possible, Bob wants it as small as possible. Both play optimally. Return the total.

Constraints: 0 ≤ kx, ky ≤ 49, 1 ≤ positions.length ≤ 10, all positions are distinct cells on the board and none is `(kx, ky)`.""", maxMoves,
 [[1, 1, [[0, 0]]], [0, 2, [[1, 1], [2, 2], [3, 3]]], [0, 0, [[1, 2], [2, 4]]], [49, 49, [[0, 0]]]]
 + [mmCase(ri(2, 6)) for _ in range(3)] + [mmCase(10), mmCase(10)])

# ======================= 3304 =======================
def kthCharacter(k): return chr(97 + pc(k - 1) % 26)
def kc_b(k):
    w = "a"
    while len(w) < k: w += "".join(chr(97 + (ord(c) - 96) % 26) for c in w)
    return w[k - 1]
check(kthCharacter, kc_b, lambda: [ri(1, 500)])
P(3304, "kthCharacter", [["k", "number"]], "string",
"""Start with `word = "a"`. One step builds a new string by replacing every character of `word` with the next letter of the alphabet (`'z'` becomes `'a'`) and appends it to `word`; for example `"c"` becomes `"cd"` and `"zb"` becomes `"zbac"`. Repeat steps until `word` has at least `k` characters, then return its `k`-th character (1-indexed).

Constraints: 1 ≤ k ≤ 500.""", kthCharacter,
 [[5], [10], [1], [2], [500], [256], [255], [128]])

dump(__file__)

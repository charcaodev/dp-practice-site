from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 3307 Find the K-th Character in String Game II ----------------
def kthCharacter(k, operations):
    k -= 1; sh = 0; i = 0
    while k:
        if k & 1: sh += operations[i]
        k >>= 1; i += 1
    return AZ[sh % 26]
def kth_b(k, operations):
    w = "a"
    for op in operations:
        if len(w) >= k: break
        w += w if op == 0 else "".join(AZ[(AZ.index(c) + 1) % 26] for c in w)
    return w[k - 1]
check(kthCharacter, kth_b, lambda: (lambda ops: [ri(1, 1 << len(ops)), ops])(arr(ri(0, 9), 0, 1)))
def kcase(n, k=None):
    ops = arr(n, 0, 1)
    return [k if k else ri(1, min(10**14, 1 << n)), ops]
P(3307, "kthCharacter", [["k", "number"], ["operations", "number[]"]], "string",
"""A game starts with the string `word = "a"`. Then the operations in `operations` are applied in order:

- `0`: append a copy of `word` to itself.
- `1`: build a new string by replacing every letter of `word` with the next letter of the alphabet (`'z'` becomes `'a'`), and append it to `word`.

Return the `k`-th character (1-indexed) of `word` after all operations. It is guaranteed that `word` has at least `k` characters by then.

Constraints: 1 ≤ k ≤ 10¹⁴, 1 ≤ operations.length ≤ 100, operations[i] is 0 or 1.""", kthCharacter,
 [[5, [0, 0, 0]], [10, [0, 1, 0, 1]], [1, [1]], [2, [1]], [2, [0]], [4, [1, 1]], [10**14, [1] * 100]]
 + [kcase(ri(1, 20)) for _ in range(3)] + [kcase(100) for _ in range(3)] + [[2**47, [1] * 47 + [0, 1]]])

# ---------------- 3309 Maximum Possible Number by Binary Concatenation ----------------
def maxGoodNumber(nums):
    return max(int("".join(bin(x)[2:] for x in p), 2) for p in permutations(nums))
P(3309, "maxGoodNumber", [["nums", "number[]"]], "number",
"""You are given exactly three positive integers. Write each in binary (no leading zeros) and concatenate the three binary strings in some order. Return the largest value the resulting binary number can have.

Constraints: nums.length = 3, 1 ≤ nums[i] ≤ 127.""", maxGoodNumber,
 [[[1, 2, 3]], [[2, 8, 16]], [[1, 1, 1]], [[127, 127, 127]], [[64, 1, 3]], [[4, 5, 6]]] + [[arr(3, 1, 127)] for _ in range(6)])

# ---------------- 3314 / 3315 Construct the Minimum Bitwise Array ----------------
def minBitwiseArray(nums):
    out = []
    for x in nums:
        if x % 2 == 0: out.append(-1); continue
        t = 0
        while x >> t & 1: t += 1
        out.append(x - (1 << (t - 1)))
    return out
def mba_b(nums):
    return [next((a for a in range(x) if a | (a + 1) == x), -1) for x in nums]
def isprime(n):
    if n < 2: return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0: return n == p
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in (2, 3, 5, 7, 11, 13, 17):
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True
PR1000 = [p for p in range(2, 1001) if isprime(p)]
def rprime(lo, hi):
    while True:
        x = ri(lo, hi)
        if isprime(x): return x
check(minBitwiseArray, mba_b, lambda: [[R.choice(PR1000) for _ in range(ri(1, 6))]])
P(3314, "minBitwiseArray", [["nums", "number[]"]], "number[]",
"""You are given an array of prime numbers. For each `nums[i]`, find the smallest non-negative integer `a` such that `a OR (a + 1) == nums[i]` (bitwise OR). If no such `a` exists, use -1. Return the array of these values.

Constraints: 1 ≤ nums.length ≤ 100, 2 ≤ nums[i] ≤ 1000, every nums[i] is prime.""", minBitwiseArray,
 [[[2, 3, 5, 7]], [[11, 13, 31]], [[2]], [[997, 991, 127, 255 - 4]], [PR1000[:100]], [PR1000[-100:]]]
 + [[[R.choice(PR1000) for _ in range(ri(1, 100))]] for _ in range(4)])
P(3315, "minBitwiseArray", [["nums", "number[]"]], "number[]",
"""You are given an array of prime numbers. For each `nums[i]`, find the smallest non-negative integer `a` such that `a OR (a + 1) == nums[i]` (bitwise OR). If no such `a` exists, use -1. Return the array of these values.

The values are large, so trying every candidate `a` is too slow.

Constraints: 1 ≤ nums.length ≤ 100, 2 ≤ nums[i] ≤ 10⁹, every nums[i] is prime.""", minBitwiseArray,
 [[[2, 3, 5, 7]], [[11, 13, 31]], [[2]], [[131071, 524287, 8191]], [[999999937, 2]]]
 + [[[rprime(2, 10**9) for _ in range(ri(1, 100))]] for _ in range(4)] + [[[rprime(2, 10**4) for _ in range(100)]]])

# ---------------- 3370 Smallest Number With All Set Bits ----------------
def smallestNumber(n): return (1 << n.bit_length()) - 1
check(smallestNumber, lambda n: next(x for x in range(n, 5000) if (x & (x + 1)) == 0), lambda: [ri(1, 1000)])
P(3370, "smallestNumber", [["n", "number"]], "number",
"""Return the smallest integer `x ≥ n` whose binary representation consists only of `1` bits.

Constraints: 1 ≤ n ≤ 1000.""", smallestNumber,
 [[5], [10], [3], [1], [1000], [512], [511], [2]] + [[ri(1, 1000)] for _ in range(4)])

# ---------------- 3495 Minimum Operations to Make Array Elements Zero ----------------
def minOperations3495(queries):
    def S(n):   # sum of steps for 1..n
        t, d, lo = 0, 1, 1
        while lo <= n:
            hi = min(n, 4 * lo - 1); t += d * (hi - lo + 1); d += 1; lo *= 4
        return t
    return sum((S(r) - S(l - 1) + 1) // 2 for l, r in queries)
def mo_b(queries):
    tot = 0
    for l, r in queries:
        start = tuple(sorted(range(l, r + 1))); seen = {start}; q = deque([(start, 0)])
        while q:
            s, d = q.popleft()
            if not any(s): tot += d; break
            for i in range(len(s)):
                for j in range(i + 1, len(s)):
                    t = list(s); t[i] //= 4; t[j] //= 4; t = tuple(sorted(t))
                    if t not in seen: seen.add(t); q.append((t, d + 1))
    return tot
check(minOperations3495, mo_b, lambda: (lambda l: [[[l, l + ri(1, 4)]]])(ri(1, 40)), 60)
def mq(m, hi):
    out = []
    for _ in range(m):
        l = ri(1, hi - 1); out.append([l, ri(l + 1, hi)])
    return out
P(3495, "minOperations", [["queries", "number[][]"]], "number",
"""Each query `[l, r]` describes the array of all integers from `l` to `r` inclusive. In one operation you pick two elements of the array (at different positions) and replace each of them by its value divided by 4, rounded down. For each query, find the minimum number of operations that turn every element into 0. Queries are independent.

Return the sum of these minimums over all queries.

Constraints: 1 ≤ queries.length ≤ 2000, 1 ≤ l < r ≤ 10⁹.""", minOperations3495,
 [[[[1, 2], [2, 4]]], [[[2, 6]]], [[[1, 1000000000]]], [[[5, 6]]], [[[999999999, 1000000000]]]]
 + [[mq(ri(1, 20), 100)] for _ in range(2)] + [[mq(200, 10**6)], [mq(1200, 10**9)]])

# ---------------- 3513 / 3514 Number of Unique XOR Triplets ----------------
def uniqueXorTriplets(nums):
    s = set(nums); pairs = {a ^ b for a in s for b in s}
    return len({p ^ c for p in pairs for c in s})
def uxt1(nums):
    n = len(nums)
    return n if n < 3 else 1 << n.bit_length()
def uxt_b(nums):
    n = len(nums)
    return len({nums[i] ^ nums[j] ^ nums[k] for i in range(n) for j in range(i, n) for k in range(j, n)})
check(uxt1, uxt_b, lambda: (lambda n: [R.sample(range(1, n + 1), n)])(ri(1, 20)))
check(uniqueXorTriplets, uxt_b, lambda: [arr(ri(1, 9), 1, 40)])
def perm(n): return R.sample(range(1, n + 1), n)
P(3513, "uniqueXorTriplets", [["nums", "number[]"]], "number",
"""`nums` is a permutation of the integers `1..n`. Count the distinct values of `nums[i] XOR nums[j] XOR nums[k]` over all index triples with `i ≤ j ≤ k`.

Constraints: 1 ≤ n ≤ 2000.""", uxt1,
 [[[1, 2]], [[3, 1, 2]], [[1]], [perm(4)], [perm(7)], [perm(8)], [perm(2000)]] + [[perm(ri(3, 300))] for _ in range(3)])
P(3514, "uniqueXorTriplets", [["nums", "number[]"]], "number",
"""Count the distinct values of `nums[i] XOR nums[j] XOR nums[k]` over all index triples with `i ≤ j ≤ k`.

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 1500.""", uniqueXorTriplets,
 [[[1, 3]], [[6, 7, 8, 9]], [[5]], [[4, 4, 4]], [[1, 2, 4, 8, 16]], [[1024, 1500]]]
 + [[arr(ri(1, 30), 1, 1500)] for _ in range(3)] + [[arr(40, 1, 1500)], [arr(1500, 1, 1500)]])

# ---------------- 3566 Partition Array into Two Equal Product Subsets ----------------
def checkEqualPartitions(nums, target):
    n = len(nums); tot = reduce(lambda a, b: a * b, nums, 1)
    if tot != target * target: return False
    for m in range(1, (1 << n) - 1):
        p = 1
        for i in range(n):
            if m >> i & 1: p *= nums[i]
        if p == target: return True
    return False
def cep_case(n, yes):
    nums = R.sample(range(1, 101), n)
    if yes:
        m = ri(1, (1 << n) - 2); a = reduce(lambda x, y: x * y, [nums[i] for i in range(n) if m >> i & 1], 1)
        b = reduce(lambda x, y: x * y, [nums[i] for i in range(n) if not m >> i & 1], 1)
        if a == b and a <= 10**15: return [nums, a]
        return None
    return [nums, ri(1, 10**15)]
assert checkEqualPartitions([3, 1, 6, 8, 4], 24) is True
assert checkEqualPartitions([2, 5, 3, 7], 15) is False
assert checkEqualPartitions([1, 2, 3, 6], 6) is True
P(3566, "checkEqualPartitions", [["nums", "number[]"], ["target", "number"]], "boolean",
"""`nums` holds distinct positive integers. Decide whether they can be split into two non-empty groups (every element in exactly one group) such that the product of each group equals `target`.

Constraints: 3 ≤ nums.length ≤ 12, 1 ≤ nums[i] ≤ 100, all distinct, 1 ≤ target ≤ 10¹⁵.""", checkEqualPartitions,
 [[[3, 1, 6, 8, 4], 24], [[2, 5, 3, 7], 15], [[1, 2, 3, 6], 6], [[1, 4, 2], 2], [[2, 3, 6], 6], [[1, 4, 16, 64], 64],
  [[2, 3, 4, 6], 12], [[5, 10, 2, 25], 50], [[1, 2, 3, 5, 6, 10, 15, 30], 900], [[1, 2, 3, 5, 6, 10, 15, 30], 30],
  [[1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 36], 3 * 2**8 * 3**4 * 2**0], [[2, 3, 4, 6, 8, 9, 12, 16, 18, 24, 36, 48], 10**15],
  [[100, 99, 98, 97, 96, 95, 94, 93, 92, 91, 90, 89], 7]] + [cep_case(ri(3, 12), False) for _ in range(2)])

# ---------------- 3568 Minimum Moves to Clean the Classroom ----------------
def minMoves3568(classroom, energy):
    g = classroom; m, n = len(g), len(g[0]); lid = {}
    for i in range(m):
        for j in range(n):
            if g[i][j] == "L": lid[(i, j)] = len(lid)
            if g[i][j] == "S": si, sj = i, j
    full = (1 << len(lid)) - 1
    if full == 0: return 0
    best = {}; q = deque([(si, sj, energy, 0)]); best[(si, sj, 0)] = energy; d = 0
    while q:
        d += 1
        for _ in range(len(q)):
            i, j, e, mk = q.popleft()
            if e == 0: continue
            for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                if 0 <= a < m and 0 <= b < n and g[a][b] != "X":
                    ne = energy if g[a][b] == "R" else e - 1
                    nm = mk | (1 << lid[(a, b)]) if (a, b) in lid else mk
                    if nm == full: return d
                    if best.get((a, b, nm), -1) < ne:
                        best[(a, b, nm)] = ne; q.append((a, b, ne, nm))
    return -1
def mm_b(classroom, energy):
    g = classroom; m, n = len(g), len(g[0])
    lit = frozenset((i, j) for i in range(m) for j in range(n) if g[i][j] == "L")
    s = next((i, j) for i in range(m) for j in range(n) if g[i][j] == "S")
    if not lit: return 0
    start = (s, energy, frozenset()); seen = {start}; q = deque([(start, 0)])
    while q:
        (p, e, got), d = q.popleft()
        if got == lit: return d
        if e == 0: continue
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            a, b = p[0] + di, p[1] + dj
            if 0 <= a < m and 0 <= b < n and g[a][b] != "X":
                st = ((a, b), energy if g[a][b] == "R" else e - 1, got | ({(a, b)} & lit))
                if st not in seen: seen.add(st); q.append((st, d + 1))
    return -1
def room(m, n, nl, nr, px):
    cells = [["X" if R.random() < px else "." for _ in range(n)] for _ in range(m)]
    nl = min(nl, m * n - 1); nr = min(nr, m * n - 1 - nl)
    pos = R.sample([(i, j) for i in range(m) for j in range(n)], 1 + nl + nr)
    cells[pos[0][0]][pos[0][1]] = "S"
    for i, j in pos[1:1 + nl]: cells[i][j] = "L"
    for i, j in pos[1 + nl:]: cells[i][j] = "R"
    return ["".join(r) for r in cells]
check(minMoves3568, mm_b, lambda: [room(ri(1, 4), ri(1, 4), ri(0, 3), ri(0, 2), .2), ri(1, 6)], 300)
P(3568, "minMoves", [["classroom", "string[]"], ["energy", "number"]], "number",
"""A student walks on a grid `classroom`. Cells are `'S'` (the student's start, exactly one), `'L'` (litter), `'R'` (a reset spot), `'X'` (an obstacle that cannot be entered) and `'.'` (empty).

The student starts with `energy` units of energy, which is also the maximum. Each move goes to an adjacent cell (up, down, left, right) and costs 1 unit; a move is only allowed while the current energy is at least 1. Whenever the student enters an `'R'` cell, the energy is set back to `energy` (this can happen any number of times). Litter is collected by entering its cell.

Return the minimum number of moves to collect all litter, or -1 if it is impossible. With no litter, the answer is 0.

Constraints: 1 ≤ rows, columns ≤ 10, 1 ≤ energy ≤ 20, at most 8 litter cells.""", minMoves3568,
 [[["S.", "XL"], 2], [["LS", "RL"], 4], [["L.S", "RXL"], 3], [["S"], 1], [["SXL"], 5], [["S.L"], 1], [["S..R..L", "XXXXXX."], 3]]
 + [[room(ri(2, 6), ri(2, 6), ri(1, 5), ri(0, 3), .2), ri(2, 10)] for _ in range(3)]
 + [[room(10, 10, 8, 4, .15), 12], [room(10, 10, 8, 2, .1), 20]])

# ---------------- 3630 Partition Array for Maximum XOR and AND ----------------
def maximizeXorAndXor(nums):
    n = len(nums); best = 0
    for mb in range(1 << n):
        a = -1; X = 0; rest = []
        for i in range(n):
            if mb >> i & 1: a &= nums[i]
            else: X ^= nums[i]; rest.append(nums[i])
        if mb == 0: a = 0
        nm = ~X; basis = []
        for v in rest:
            v &= nm
            for b in basis: v = min(v, v ^ b)
            if v: basis.append(v); basis.sort(reverse=True)
        x = 0
        for b in basis: x = max(x, x ^ b)
        best = max(best, a + X + 2 * x)
    return best
def mxax_b(nums):
    best = 0
    for lab in product(range(3), repeat=len(nums)):
        A = C = 0; B = -1; nb = 0
        for v, l in zip(nums, lab):
            if l == 0: A ^= v
            elif l == 1: B &= v; nb += 1
            else: C ^= v
        best = max(best, A + (B if nb else 0) + C)
    return best
check(maximizeXorAndXor, mxax_b, lambda: [arr(ri(1, 6), 1, 30)], 150)
P(3630, "maximizeXorAndXor", [["nums", "number[]"]], "number",
"""Split the elements of `nums` into three groups `A`, `B` and `C` (any group may be empty; every element goes to exactly one group). Maximize `XOR(A) + AND(B) + XOR(C)`, where `XOR` and `AND` are the bitwise XOR and AND of all elements of a group, and an empty group counts as 0 for both. Return the maximum.

Constraints: 1 ≤ nums.length ≤ 12, 1 ≤ nums[i] ≤ 10⁹.""", maximizeXorAndXor,
 [[[2, 3]], [[1, 3, 2]], [[2, 3, 6, 7]], [[5]], [[7, 7, 7, 7]], [[1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 2048]]]
 + [[arr(ri(1, 8), 1, 100)] for _ in range(2)] + [[arr(12, 1, 10**9)], [arr(11, 10**8, 10**9)]])

# ---------------- 3644 Maximum K to Sort a Permutation ----------------
def sortPermutation(nums):
    k = -1
    for i, v in enumerate(nums):
        if v != i: k &= v
    return 0 if k == -1 else k
def sp_b(nums):
    n = len(nums)
    if all(v == i for i, v in enumerate(nums)): return 0
    for k in range(n, -1, -1):
        par = list(range(n))
        def f(x):
            while par[x] != x: x = par[x]
            return x
        for a in range(n):
            for b in range(a + 1, n):
                if a & b == k: par[f(a)] = f(b)
        if all(f(v) == f(i) for i, v in enumerate(nums)): return k
    return -1
check(sortPermutation, sp_b, lambda: (lambda n: [R.sample(range(n), n)])(ri(1, 9)))
def nearly(n, sw):
    p = list(range(n))
    for _ in range(sw):
        i, j = ri(0, n - 1), ri(0, n - 1); p[i], p[j] = p[j], p[i]
    return p
P(3644, "sortPermutation", [["nums", "number[]"]], "number",
"""`nums` is a permutation of `0..n-1`. For a fixed non-negative integer `k`, you may swap the elements at positions `i` and `j` any number of times, but only when `nums[i] AND nums[j] == k` (bitwise AND, using the current values). Return the largest `k` for which the array can be sorted in increasing order. If it is already sorted, return 0.

It can be shown that some `k` always works.

Constraints: 1 ≤ n ≤ 3000.""", sortPermutation,
 [[[0, 3, 2, 1]], [[0, 1, 3, 2]], [[3, 2, 1, 0]], [[0]], [[0, 1, 2, 3, 4]], [[1, 0]], [nearly(64, 1)], [[0, 1, 2, 7, 4, 5, 6, 3]]]
 + [[nearly(ri(2, 200), ri(1, 3))] for _ in range(2)] + [[nearly(3000, 2)], [R.sample(range(3000), 3000)]])

# ---------------- 3674 Minimum Operations to Equalize Array ----------------
def minOperations3674(nums): return 0 if len(set(nums)) == 1 else 1
P(3674, "minOperations", [["nums", "number[]"]], "number",
"""In one operation you choose a subarray `nums[l..r]` and replace every element in it by the bitwise AND of all elements of that subarray. Return the minimum number of operations to make all elements of `nums` equal.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁵.""", minOperations3674,
 [[[1, 2]], [[5, 5, 5]], [[7]], [[3, 1, 3]], [[100000] * 1000], [[4, 4, 4, 5]]] + [[arr(ri(2, 1000), 1, 10**5)] for _ in range(3)])

# ---------------- 3677 Count Binary Palindromic Numbers ----------------
def countBinaryPalindromes(n):
    if n == 0: return 1
    L = n.bit_length(); tot = 2   # 0 and 1
    for l in range(2, L): tot += 1 << ((l + 1) // 2 - 1)
    if L == 1: return 2
    h = (L + 1) // 2; pre = n >> (L - h)
    tot += pre - (1 << (h - 1))
    s = bin(pre)[2:]; pal = int(s + s[:L - h][::-1], 2)
    return tot + (1 if pal <= n else 0)
def cbp_b(n): return sum(1 for x in range(n + 1) if bin(x)[2:] == bin(x)[2:][::-1])
check(countBinaryPalindromes, cbp_b, lambda: [ri(0, 3000)], 300)
P(3677, "countBinaryPalindromes", [["n", "number"]], "number",
"""Count the integers `k` with `0 ≤ k ≤ n` whose binary representation (without leading zeros; 0 is written `"0"`) reads the same forwards and backwards.

Constraints: 0 ≤ n ≤ 10¹⁵.""", countBinaryPalindromes,
 [[9], [0], [1], [2], [3], [10**15], [2**49 - 1], [2**49], [2**50 - 2]] + [[ri(0, 10**15)] for _ in range(4)])

# ---------------- 3681 Maximum XOR of Subsequences ----------------
def maxXorSubsequences(nums):
    basis = []
    for v in nums:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v); basis.sort(reverse=True)
    x = 0
    for b in basis: x = max(x, x ^ b)
    return x
def mxs_b(nums):
    n = len(nums); xs = set()
    for m in range(1 << n):
        x = 0
        for i in range(n):
            if m >> i & 1: x ^= nums[i]
        xs.add(x)
    return max(a ^ b for a in xs for b in xs)
check(maxXorSubsequences, mxs_b, lambda: [arr(ri(1, 8), 0, 60)], 150)
P(3681, "maxXorSubsequences", [["nums", "number[]"]], "number",
"""Choose two subsequences `X` and `Y` of `nums` (each may be empty, and they may share indices). Let `x` and `y` be the bitwise XOR of the elements of `X` and of `Y` (0 for an empty one). Return the maximum possible `x XOR y`.

Constraints: 2 ≤ nums.length ≤ 2500, 0 ≤ nums[i] ≤ 10⁹.""", maxXorSubsequences,
 [[[1, 2, 3]], [[5, 2]], [[0, 0]], [[7, 7, 7]], [[1, 2, 4, 8, 16]], [[10**9, 10**9 - 1]]]
 + [[arr(ri(2, 50), 0, 1000)] for _ in range(3)] + [[arr(2500, 0, 10**9)], [[R.choice([3, 5, 6, 12, 10]) for _ in range(2500)]]])

# ---------------- 3688 Bitwise OR of Even Numbers in an Array ----------------
def evenNumberBitwiseORs(nums): return reduce(lambda a, b: a | b, [x for x in nums if x % 2 == 0], 0)
P(3688, "evenNumberBitwiseORs", [["nums", "number[]"]], "number",
"""Return the bitwise OR of all even numbers in `nums`, or 0 if there are none.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i] ≤ 100.""", evenNumberBitwiseORs,
 [[[1, 2, 3, 4, 5, 6]], [[7, 9, 11]], [[8, 2]], [[100]], [[1]], [list(range(1, 101))]] + [[arr(ri(1, 100), 1, 100)] for _ in range(3)])

# ---------------- 3702 Longest Subsequence With Non-Zero Bitwise XOR ----------------
def longestSubsequence(nums):
    x = reduce(lambda a, b: a ^ b, nums, 0)
    if x: return len(nums)
    return len(nums) - 1 if any(nums) else 0
def ls_b(nums):
    n = len(nums); best = 0
    for m in range(1, 1 << n):
        x = 0
        for i in range(n):
            if m >> i & 1: x ^= nums[i]
        if x: best = max(best, bin(m).count("1"))
    return best
check(longestSubsequence, ls_b, lambda: [arr(ri(1, 8), 0, 3)], 300)
def zx(n):
    a = arr(n - 1, 0, 10**9); a.append(reduce(lambda x, y: x ^ y, a, 0)); R.shuffle(a); return a
P(3702, "longestSubsequence", [["nums", "number[]"]], "number",
"""Return the length of the longest subsequence of `nums` whose elements have a non-zero bitwise XOR, or 0 if no such subsequence exists.

Constraints: 1 ≤ nums.length ≤ 1500, 0 ≤ nums[i] ≤ 10⁹.""", longestSubsequence,
 [[[1, 2, 3]], [[2, 3, 4]], [[0, 0]], [[0]], [[5]], [[4, 4]], [zx(10)]] + [[arr(ri(1, 30), 0, 7)] for _ in range(2)] + [[zx(1500)], [arr(1500, 0, 10**9)]])

# ---------------- 3806 Maximum Bitwise AND After Increment Operations ----------------
def _cost(x, T):
    if x & T == T: return 0
    i = (T & ~x).bit_length() - 1
    return ((x >> (i + 1)) << (i + 1) | (1 << i) | (T & ((1 << i) - 1))) - x
def maximumAND(nums, k, m):
    T = 0
    for b in range(31, -1, -1):
        c = T | (1 << b)
        if sum(sorted(_cost(x, c) for x in nums)[:m]) <= k: T = c
    return T
def mand_b(nums, k, m):
    for T in range(200, -1, -1):
        cs = []
        for x in nums:
            y = x
            while y & T != T: y += 1
            cs.append(y - x)
        if sum(sorted(cs)[:m]) <= k: return T
check(maximumAND, mand_b, lambda: (lambda a: [a, ri(0, 30), ri(1, len(a))])(arr(ri(1, 5), 0, 40)), 300)
P(3806, "maximumAND", [["nums", "number[]"], ["k", "number"], ["m", "number"]], "number",
"""You may perform at most `k` operations in total; each operation adds 1 to one element of `nums`. Afterwards, choose `m` elements (at different indices). Return the maximum possible bitwise AND of the chosen elements.

Constraints: 1 ≤ m ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", maximumAND,
 [[[3, 1, 2], 8, 2], [[1, 2, 8, 4], 7, 3], [[1, 1], 3, 2], [[5], 0, 1], [[10**9] * 4, 0, 4], [[1, 2, 4, 8], 0, 2], [[10**9, 1], 10**9, 2]]
 + [(lambda a: [a, ri(0, 100), ri(1, len(a))])(arr(ri(1, 20), 1, 100)) for _ in range(3)]
 + [(lambda a: [a, ri(0, 10**9), ri(1, 2000)])(arr(2000, 1, 10**9)) for _ in range(1)])

# ---------------- 3821 Find Nth Smallest Integer With K One Bits ----------------
def nthSmallest(n, k):
    ans = 0; rem = k
    for b in range(50, -1, -1):
        if rem == 0: break
        c = math.comb(b, rem)
        if n > c: ans |= 1 << b; n -= c; rem -= 1
    return ans
def ns_b(n, k):
    return sorted(sum(1 << b for b in c) for c in combinations(range(24), k))[n - 1]
check(nthSmallest, ns_b, lambda: [ri(1, 20), ri(1, 4)], 300)
P(3821, "nthSmallest", [["n", "number"], ["k", "number"]], "number",
"""Return the `n`-th smallest positive integer (1-indexed) whose binary representation has exactly `k` bits equal to 1. The answer is guaranteed to be below 2⁵⁰.

Constraints: 1 ≤ k ≤ 50, n ≥ 1, answer < 2⁵⁰.""", nthSmallest,
 [[4, 2], [3, 1], [1, 3], [1, 50], [50, 1], [math.comb(50, 25), 25], [10**12, 20], [10**14, 30]]
 + [(lambda k: [ri(1, math.comb(50, k)), k])(ri(1, 49)) for _ in range(4)])

# ---------------- 3827 Count Monobit Integers ----------------
def countMonobit(n): return 1 + (n + 1).bit_length() - 1
def cm_b(n): return sum(1 for x in range(n + 1) if len(set(bin(x)[2:])) == 1)
check(countMonobit, cm_b, lambda: [ri(0, 2000)], 300)
P(3827, "countMonobit", [["n", "number"]], "number",
"""An integer is *monobit* if every bit of its binary representation (without leading zeros; 0 is written `"0"`) is the same. Return how many integers in `[0, n]` are monobit.

Constraints: 0 ≤ n ≤ 1000.""", countMonobit,
 [[1], [4], [0], [7], [8], [1000], [511], [6]] + [[ri(0, 1000)] for _ in range(3)])

# ---------------- 3841 Palindromic Path Queries in a Tree ----------------
def palindromePath(n, edges, s, queries):
    adj = [[] for _ in range(n)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    par = [0] * n; dep = [0] * n; tin = [0] * n; tout = [0] * n; order = []
    st = [(0, -1, False)]; t = 0
    while st:
        u, p, done = st.pop()
        if done: tout[u] = t - 1; continue
        par[u] = max(p, 0); tin[u] = t; t += 1; order.append(u); st.append((u, p, True))
        for v in adj[u]:
            if v != p: dep[v] = dep[u] + 1; st.append((v, u, False))
    LOG = max(1, n.bit_length()); up = [par[:]]
    for _ in range(LOG - 1):
        pr = up[-1]; up.append([pr[pr[v]] for v in range(n)])
    def lca(a, b):
        if dep[a] < dep[b]: a, b = b, a
        d = dep[a] - dep[b]; j = 0
        while d:
            if d & 1: a = up[j][a]
            d >>= 1; j += 1
        if a == b: return a
        for j in range(LOG - 1, -1, -1):
            if up[j][a] != up[j][b]: a, b = up[j][a], up[j][b]
        return par[a]
    bit = [0] * (n + 2)
    def upd(i, v):
        i += 1
        while i <= n + 1: bit[i] ^= v; i += i & -i
    def qry(i):
        i += 1; r = 0
        while i: r ^= bit[i]; i -= i & -i
        return r
    ch = list(s)
    def apply(u, v): upd(tin[u], v); upd(tout[u] + 1, v)
    for u in range(n): apply(u, 1 << (ord(ch[u]) - 97))
    out = []
    for q in queries:
        w = q.split()
        if w[0] == "update":
            u = int(w[1]); c = w[2]
            apply(u, (1 << (ord(ch[u]) - 97)) ^ (1 << (ord(c) - 97))); ch[u] = c
        else:
            u, v = int(w[1]), int(w[2]); l = lca(u, v)
            m = qry(tin[u]) ^ qry(tin[v]) ^ (1 << (ord(ch[l]) - 97))
            out.append(m & (m - 1) == 0)
    return out
def pp_b(n, edges, s, queries):
    adj = [[] for _ in range(n)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    ch = list(s); out = []
    def path(u, v):
        prev = {u: None}; q = deque([u])
        while q:
            x = q.popleft()
            for y in adj[x]:
                if y not in prev: prev[y] = x; q.append(y)
        p = []
        while v is not None: p.append(v); v = prev[v]
        return p
    for q in queries:
        w = q.split()
        if w[0] == "update": ch[int(w[1])] = w[2]
        else:
            c = Counter(ch[x] for x in path(int(w[1]), int(w[2])))
            out.append(sum(v % 2 for v in c.values()) <= 1)
    return out
def ppcase(n, m, abc):
    edges = [[ri(0, i - 1), i] for i in range(1, n)]
    lab = R.sample(range(n), n); edges = [[lab[a], lab[b]] for a, b in edges]
    qs = []
    for _ in range(m):
        if R.random() < .4: qs.append(f"update {ri(0, n - 1)} {R.choice(abc)}")
        else: qs.append(f"query {ri(0, n - 1)} {ri(0, n - 1)}")
    if not any(q.startswith("query") for q in qs): qs.append("query 0 0")
    return [n, edges, word(n, abc), qs]
check(palindromePath, pp_b, lambda: ppcase(ri(1, 10), ri(1, 10), "abc"), 300)
P(3841, "palindromePath", [["n", "number"], ["edges", "number[][]"], ["s", "string"], ["queries", "string[]"]], "boolean[]",
"""A tree has `n` nodes `0..n-1` connected by `edges`; node `i` holds the lowercase letter `s[i]`. Process `queries` in order. Each is a string of one of two forms:

- `"update u c"`: set the letter of node `u` to `c`.
- `"query u v"`: take the letters of all nodes on the simple path from `u` to `v` (both ends included) and decide whether they can be rearranged into a palindrome.

Return the answers to the `query` operations, in order.

Constraints: 1 ≤ n ≤ 2000, edges form a tree, 1 ≤ queries.length ≤ 2000, at least one query of type `query`, 0 ≤ u, v < n.""", palindromePath,
 [[3, [[0, 1], [1, 2]], "aac", ["query 0 2", "update 1 b", "query 0 2", "update 2 a", "query 0 2"]],
  [4, [[0, 1], [0, 2], [0, 3]], "abaa", ["query 1 2", "query 1 1", "update 0 b", "query 2 3"]],
  [1, [], "z", ["query 0 0", "update 0 y", "query 0 0"]]]
 + [ppcase(ri(2, 30), ri(5, 30), "ab") for _ in range(2)] + [ppcase(ri(30, 200), 100, "abcd")]
 + [ppcase(700, 400, "abcd"), ppcase(700, 400, "ab")])

# ---------------- 3849 Maximum Bitwise XOR After Rearrangement ----------------
def maximumXor(s, t):
    one = t.count("1"); zero = len(t) - one; out = []
    for c in s:
        if c == "0":
            if one: one -= 1; out.append("1")
            else: zero -= 1; out.append("0")
        else:
            if zero: zero -= 1; out.append("1")
            else: one -= 1; out.append("0")
    return "".join(out)
def mx_b(s, t):
    return max(("".join("1" if a != b else "0" for a, b in zip(s, p)) for p in set(permutations(t))))
check(maximumXor, mx_b, lambda: (lambda n: [word(n, "01"), word(n, "01")])(ri(1, 7)), 200)
P(3849, "maximumXor", [["s", "string"], ["t", "string"]], "string",
"""`s` and `t` are binary strings of the same length. You may reorder the characters of `t` any way you like. Return the largest possible value of `s XOR t` (bit by bit, as binary numbers of that length), written as a binary string of the same length (keep leading zeros).

Constraints: 1 ≤ s.length = t.length ≤ 10⁴, s and t contain only '0' and '1'.""", maximumXor,
 [["101", "011"], ["0110", "1110"], ["0", "0"], ["1", "0"], ["1111", "1111"], ["0000", "1100"]]
 + [(lambda n: [word(n, "01"), word(n, "01")])(ri(1, 50)) for _ in range(3)] + [[word(10000, "01"), word(10000, "01")]])

# ---------------- 3858 Minimum Bitwise OR From Grid ----------------
def minimumOR(grid):
    forb = 0   # bits we managed to keep out of the OR, decided from the highest bit down
    for b in range(17, -1, -1):
        f = forb | (1 << b)
        if all(any(x & f == 0 for x in row) for row in grid): forb = f
    return ((1 << 18) - 1) & ~forb
def mo3858_b(grid):
    return min(reduce(lambda a, b: a | b, c, 0) for c in product(*grid))
check(minimumOR, mo3858_b, lambda: [grid(ri(1, 3), ri(1, 4), 1, 40)], 300)
P(3858, "minimumOR", [["grid", "number[][]"]], "number",
"""Pick exactly one number from each row of `grid`. Return the minimum possible bitwise OR of the picked numbers.

Constraints: 1 ≤ rows × columns ≤ 2100, 1 ≤ grid[i][j] ≤ 10⁵.""", minimumOR,
 [[[[1, 5], [2, 4]]], [[[3, 5], [6, 4]]], [[[7]]], [[[1, 2, 4], [8, 16, 32]]], [[[100000, 1], [1, 100000]]], [[[6, 6], [5, 3], [3, 5]]]]
 + [[grid(ri(1, 10), ri(1, 10), 1, 100)] for _ in range(3)] + [[grid(50, 40, 1, 10**5)], [grid(700, 3, 1, 10**5)]])

dump(__file__)

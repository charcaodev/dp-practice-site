from pk import *

def C(n, r):
    return math.comb(n, r) if 0 <= r <= n else 0

# ---------------- 1220 ----------------
VNEXT = {"a": "e", "e": "ai", "i": "aeou", "o": "iu", "u": "a"}
def vowperm(n):
    d = {c: 1 for c in "aeiou"}
    for _ in range(n - 1):
        e = dict.fromkeys("aeiou", 0)
        for c, v in d.items():
            for t in VNEXT[c]: e[t] += v
        d = {c: v % MOD for c, v in e.items()}
    return sum(d.values()) % MOD
def vowperm_b(n):
    return sum(all(s[i + 1] in VNEXT[s[i]] for i in range(n - 1)) for s in product("aeiou", repeat=n))
check(vowperm, vowperm_b, lambda: [ri(1, 6)], 30)
P(1220, "countVowelPermutation", [["n", "number"]], "number",
"""Count the strings of length `n` made only of the letters `a`, `e`, `i`, `o`, `u` that obey these rules about which letter may come directly after which:

- after `a` only `e` may follow;
- after `e` only `a` or `i` may follow;
- after `i` any letter except `i` may follow;
- after `o` only `i` or `u` may follow;
- after `u` only `a` may follow.

Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 2·10⁴.""", vowperm,
 [[1], [2], [5], [3], [4], [10], [144], [1000], [20000], [7777]])

# ---------------- 1223 ----------------
def dice(n, rollMax):
    tot = [1] + [0] * n
    f = [[0] * (n + 1) for _ in range(6)]
    S = [[0] * (n + 1) for _ in range(6)]  # S[j][t] = sum_{u<=t} (tot[u]-f[j][u])
    for j in range(6): S[j][0] = 1
    for i in range(1, n + 1):
        s = 0
        for j in range(6):
            lo = i - 1 - rollMax[j]
            v = S[j][i - 1] - (S[j][lo] if lo >= 0 else 0)
            f[j][i] = v % MOD; s += v
        tot[i] = s % MOD
        for j in range(6): S[j][i] = (S[j][i - 1] + tot[i] - f[j][i]) % MOD
    return tot[n]
def dice_b(n, rm):
    c = 0
    for s in product(range(6), repeat=n):
        ok = True; run = 0
        for i in range(n):
            run = run + 1 if i and s[i] == s[i - 1] else 1
            if run > rm[s[i]]: ok = False; break
        c += ok
    return c
check(dice, dice_b, lambda: [ri(1, 5), arr(6, 1, 4)], 60)
P(1223, "dieSimulator", [["n", "number"], ["rollMax", "number[]"]], "number",
"""A six-sided die shows the numbers 1 to 6. It is rolled `n` times, but a face `j` may never show up more than `rollMax[j − 1]` times in a row. Two roll sequences are different if they differ at some position. Return how many different sequences of `n` rolls are possible, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 5000, rollMax.length = 6, 1 ≤ rollMax[i] ≤ 15.""", dice,
 [[2, [1, 1, 2, 2, 2, 3]], [2, [1, 1, 1, 1, 1, 1]], [3, [1, 1, 1, 2, 2, 3]], [1, [1, 1, 1, 1, 1, 1]],
  [4, [15, 15, 15, 15, 15, 15]], [10, [1, 2, 3, 1, 2, 3]], [5000, [15, 15, 15, 15, 15, 15]], [5000, [1, 1, 1, 1, 1, 1]]]
 + [[ri(1, 2000), arr(6, 1, 15)] for _ in range(4)])

# ---------------- 1259 ----------------
def hands(numPeople):
    m = numPeople // 2
    d = [1] + [0] * m
    for i in range(1, m + 1):
        d[i] = sum(d[j] * d[i - 1 - j] for j in range(i)) % MOD
    return d[m]
def hands_b(n):
    @lru_cache(None)
    def f(k):
        if k == 0: return 1
        return sum(f(j) * f(k - 2 - j) for j in range(0, k - 1, 2))
    return f(n) % MOD
check(hands, hands_b, lambda: [2 * ri(1, 15)], 30)
P(1259, "numberOfWays", [["numPeople", "number"]], "number",
"""An even number `numPeople` of people sit around a round table. Everyone shakes hands with exactly one other person at the same moment, so there are `numPeople / 2` handshakes. Drawing each handshake as a straight chord across the table, count the pairings in which no two chords cross. Return the count modulo 10⁹ + 7.

Constraints: 2 ≤ numPeople ≤ 1000, numPeople is even.""", hands,
 [[4], [6], [2], [8], [10], [40], [100], [998], [1000], [500]])

# ---------------- 1269 ----------------
def stay(steps, arrLen):
    w = min(arrLen, steps // 2 + 1)
    d = [1] + [0] * (w - 1)
    for _ in range(steps):
        e = [0] * w
        for i in range(w):
            v = d[i]
            if i: v += d[i - 1]
            if i + 1 < w: v += d[i + 1]
            e[i] = v % MOD
        d = e
    return d[0]
def stay_b(steps, n):
    @lru_cache(None)
    def f(s, p):
        if p < 0 or p >= n: return 0
        if s == 0: return int(p == 0)
        return f(s - 1, p - 1) + f(s - 1, p) + f(s - 1, p + 1)
    return f(steps, 0) % MOD
check(stay, stay_b, lambda: [ri(1, 12), ri(1, 8)])
P(1269, "numWays", [["steps", "number"], ["arrLen", "number"]], "number",
"""A pointer starts at index 0 of an array with `arrLen` cells. In each step it moves one cell left, moves one cell right, or stays where it is, and it must never leave the array. Return the number of ways for the pointer to be back at index 0 after exactly `steps` steps, modulo 10⁹ + 7.

Constraints: 1 ≤ steps ≤ 500, 1 ≤ arrLen ≤ 10⁶.""", stay,
 [[3, 2], [2, 4], [4, 2], [1, 1], [500, 1], [27, 7], [430, 148488], [500, 1000000], [500, 3], [100, 50], [77, 10]])

# ---------------- 1359 ----------------
def orders(n):
    r = 1
    for i in range(1, n + 1): r = r * i * (2 * i - 1) % MOD
    return r
def orders_b(n):
    c = 0
    for p in permutations(range(2 * n)):
        pos = {v: i for i, v in enumerate(p)}
        c += all(pos[2 * i] < pos[2 * i + 1] for i in range(n))
    return c
check(orders, orders_b, lambda: [ri(1, 4)], 12)
P(1359, "countOrders", [["n", "number"]], "number",
"""There are `n` orders, each consisting of a pickup and a delivery. List all `2n` events in some sequence such that, for every order, its delivery comes after its pickup. Return how many such sequences exist, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 500.""", orders,
 [[1], [2], [3], [4], [10], [100], [499], [500]])

# ---------------- 1395 ----------------
def teams(rating):
    n = len(rating); ans = 0
    for j in range(n):
        ls = sum(rating[i] < rating[j] for i in range(j))
        rs = sum(rating[k] > rating[j] for k in range(j + 1, n))
        lb = j - ls; rb = n - 1 - j - rs
        ans += ls * rs + lb * rb
    return ans
def teams_b(r):
    return sum(r[i] < r[j] < r[k] or r[i] > r[j] > r[k] for i, j, k in combinations(range(len(r)), 3))
def distinct(n, hi): return R.sample(range(1, hi + 1), n)
check(teams, teams_b, lambda: [distinct(ri(1, 9), 20)])
P(1395, "numTeams", [["rating", "number[]"]], "number",
"""Soldiers stand in a line and soldier `i` has the distinct value `rating[i]`. A team is three soldiers at positions `i < j < k` whose ratings are either strictly increasing or strictly decreasing from left to right. Return the number of teams.

Constraints: 1 ≤ rating.length ≤ 1000, 1 ≤ rating[i] ≤ 10⁵, all ratings are distinct.""", teams,
 [[[2, 5, 3, 4, 1]], [[2, 1, 3]], [[1, 2, 3, 4]], [[7]], [[5, 4, 3, 2, 1]]]
 + [[distinct(ri(1, 50), 100)] for _ in range(4)] + [[distinct(1000, 100000)], [list(range(1, 1001))]])

# ---------------- 1411 ----------------
def paint3(n):
    a, b = 6, 6
    for _ in range(n - 1): a, b = (3 * a + 2 * b) % MOD, (2 * a + 2 * b) % MOD
    return (a + b) % MOD
def paint3_b(n):
    rows = [r for r in product(range(3), repeat=3) if r[0] != r[1] and r[1] != r[2]]
    d = {r: 1 for r in rows}
    for _ in range(n - 1):
        d = {r: sum(v for s, v in d.items() if all(x != y for x, y in zip(r, s))) for r in rows}
    return sum(d.values()) % MOD
check(paint3, paint3_b, lambda: [ri(1, 8)], 20)
P(1411, "numOfWays", [["n", "number"]], "number",
"""A grid has `n` rows and 3 columns. Paint every cell with one of three colours so that no two cells sharing a side have the same colour. Return the number of valid paintings modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 5000.""", paint3,
 [[1], [2], [3], [7], [100], [5000], [4999], [1234]])

# ---------------- 1420 ----------------
def kcmp(n, m, k):
    # d[v][c]: prefix with maximum v and cost c
    d = [[0] * (k + 2) for _ in range(m + 1)]
    for v in range(1, m + 1): d[v][1] = 1
    for _ in range(n - 1):
        e = [[0] * (k + 2) for _ in range(m + 1)]
        pre = [0] * (k + 2)  # sum over smaller maxima, cost c
        for v in range(1, m + 1):
            dv = d[v]; ev = e[v]
            for c in range(1, k + 1):
                ev[c] = (dv[c] * v + pre[c - 1]) % MOD
            for c in range(k + 1): pre[c] += dv[c]
        d = e
    return sum(d[v][k] for v in range(1, m + 1)) % MOD
def kcmp_b(n, m, k):
    c = 0
    for a in product(range(1, m + 1), repeat=n):
        mx = 0; cost = 0
        for x in a:
            if x > mx: mx = x; cost += 1
        c += cost == k
    return c
check(kcmp, kcmp_b, lambda: [ri(1, 4), ri(1, 4), ri(0, 4)])
P(1420, "numOfArrays", [["n", "number"], ["m", "number"], ["k", "number"]], "number",
"""Scan an array from left to right while tracking the largest value seen so far (it starts below every element). Each time an element is strictly larger than the current largest value, the largest value is updated; call the number of updates the search cost of the array.

Count the arrays of length `n` with every element between 1 and `m` whose search cost is exactly `k`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 50, 1 ≤ m ≤ 100, 0 ≤ k ≤ n.""", kcmp,
 [[2, 3, 1], [5, 2, 3], [9, 1, 1], [1, 1, 0], [3, 3, 3], [50, 100, 25], [50, 100, 1], [37, 17, 7], [4, 100, 2], [10, 5, 6]])

# ---------------- 1569 ----------------
def samebst(nums):
    def f(a):
        if len(a) <= 2: return 1
        l = [x for x in a if x < a[0]]; r = [x for x in a if x > a[0]]
        return C(len(a) - 1, len(l)) * f(l) % MOD * f(r) % MOD
    return (f(nums) - 1) % MOD
def bst_shape(a):
    root = None
    def ins(t, x):
        if t is None: return [x, None, None]
        if x < t[0]: t[1] = ins(t[1], x)
        else: t[2] = ins(t[2], x)
        return t
    for x in a: root = ins(root, x)
    return repr(root)
def samebst_b(nums):
    s = bst_shape(nums)
    return sum(bst_shape(p) == s for p in permutations(nums)) - 1
def rperm(n): p = list(range(1, n + 1)); R.shuffle(p); return p
check(samebst, samebst_b, lambda: [rperm(ri(1, 6))], 80)
P(1569, "numOfWays", [["nums", "number[]"]], "number",
"""`nums` is a permutation of 1..n. Build a binary search tree by inserting the values of `nums` one by one, in order, into an initially empty tree. Count the other orderings of `nums` (not counting `nums` itself) that, inserted the same way, give exactly the same tree. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 1000, nums is a permutation of 1..nums.length.""", samebst,
 [[[2, 1, 3]], [[3, 4, 5, 1, 2]], [[1, 2, 3]], [[1]], [[4, 2, 6, 1, 3, 5, 7]]]
 + [[rperm(ri(5, 60))] for _ in range(4)] + [[rperm(1000)], [rperm(800)]])

# ---------------- 1621 ----------------
def segs(n, k): return C(n + k - 1, 2 * k) % MOD
def segs_b(n, k):
    @lru_cache(None)
    def f(start, left):  # next segment may begin at any point >= start
        if left == 0: return 1
        return sum(f(r, left - 1) for l in range(start, n) for r in range(l + 1, n))
    return f(0, k) % MOD
check(segs, segs_b, lambda: (lambda n: [n, ri(1, n - 1)])(ri(2, 9)))
P(1621, "numberOfSets", [["n", "number"], ["k", "number"]], "number",
"""There are `n` points on a line at positions 0, 1, …, n − 1. Draw exactly `k` segments, each starting and ending at one of these points and covering at least two of them. Segments may not overlap, although one segment may end at the very point where the next one starts, and not every point has to be covered. Return the number of ways to draw the segments, modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ k ≤ n − 1.""", segs,
 [[4, 2], [3, 1], [5, 3], [2, 1], [30, 7], [1000, 999], [1000, 500], [1000, 1], [777, 300], [8, 4]])

# ---------------- 1641 ----------------
def vsorted(n): return C(n + 4, 4)
def vsorted_b(n): return sum(1 for _ in combinations_with_replacement("aeiou", n))
from itertools import combinations_with_replacement
check(vsorted, vsorted_b, lambda: [ri(1, 10)], 20)
P(1641, "countVowelStrings", [["n", "number"]], "number",
"""Count the strings of length `n` that use only the letters `a`, `e`, `i`, `o`, `u` and whose letters appear in alphabetical order (each letter is the same as or comes after the one before it).

Constraints: 1 ≤ n ≤ 50.""", vsorted,
 [[1], [2], [33], [3], [5], [10], [49], [50]])

# ---------------- 1643 ----------------
def kpath(destination, k):
    v, h = destination; out = []
    while h or v:
        if h and k <= C(h - 1 + v, v):
            out.append("H"); h -= 1
        else:
            if h: k -= C(h - 1 + v, v)
            out.append("V"); v -= 1
    return "".join(out)
def kpath_b(destination, k):
    v, h = destination
    return sorted(set(permutations("H" * h + "V" * v)))[k - 1] and "".join(sorted(set(permutations("H" * h + "V" * v)))[k - 1])
check(kpath, kpath_b, lambda: (lambda v, h: [[v, h], ri(1, C(v + h, v))])(ri(1, 4), ri(1, 4)))
P(1643, "kthSmallestPath", [["destination", "number[]"], ["k", "number"]], "string",
"""You start at cell (0, 0) of a grid and want to reach cell `destination = [row, column]`. A route is written as a string of moves: `H` moves one column right and `V` moves one row down, so every route has exactly `column` letters `H` and `row` letters `V`. Return the `k`-th route in alphabetical order (counting from 1).

Constraints: 1 ≤ row, column ≤ 15, 1 ≤ k ≤ C(row + column, row).""", kpath,
 [[[2, 3], 1], [[2, 3], 2], [[2, 3], 3], [[1, 1], 2], [[15, 15], 1], [[15, 15], C(30, 15)], [[15, 15], 77777777],
  [[7, 12], 31415], [[15, 1], 16], [[3, 9], 100]])

# ---------------- 1692 ----------------
def stir2(n, k):
    d = [1] + [0] * k
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            d[j] = (d[j - 1] + j * d[j]) % MOD
        d[0] = 0
    return d[k]
def stir2_b(n, k):
    c = sum(len(set(a)) == k for a in product(range(k), repeat=n))
    return c // math.factorial(k) % MOD
check(stir2, stir2_b, lambda: (lambda n: [n, ri(1, n)])(ri(1, 6)), 80)
P(1692, "waysToDistribute", [["n", "number"], ["k", "number"]], "number",
"""You have `n` different candies and `k` identical bags. Put every candy into a bag so that no bag is empty. Two distributions are the same if they group the candies the same way, whatever bag a group is in. Return the number of distributions modulo 10⁹ + 7.

Constraints: 1 ≤ k ≤ n ≤ 1000.""", stir2,
 [[3, 2], [4, 2], [20, 5], [1, 1], [5, 5], [7, 1], [1000, 500], [1000, 3], [600, 300], [50, 17]])

# ---------------- 1735 ----------------
def fillprod(queries):
    res = []
    for n, k in queries:
        r = 1; p = 2
        while p * p <= k:
            e = 0
            while k % p == 0: k //= p; e += 1
            if e: r = r * C(n - 1 + e, e) % MOD
            p += 1
        if k > 1: r = r * n % MOD
        res.append(r)
    return res
def fillprod_b(queries):
    def f(n, k):
        if n == 0: return int(k == 1)
        return sum(f(n - 1, k // d) for d in range(1, k + 1) if k % d == 0)
    return [f(n, k) % MOD for n, k in queries]
check(fillprod, fillprod_b, lambda: [[[ri(1, 5), ri(1, 60)] for _ in range(ri(1, 4))]], 60)
P(1735, "waysToFillArray", [["queries", "number[][]"]], "number[]",
"""Each query `[n, k]` asks: how many arrays of `n` positive integers have a product of exactly `k`? Return the answers to all queries in order, each modulo 10⁹ + 7.

Constraints: 1 ≤ queries.length ≤ 500, 1 ≤ n, k ≤ 10⁴.""", fillprod,
 [[[[2, 6], [5, 1], [73, 660]]], [[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]], [[[10000, 10000]]], [[[1, 9973], [10000, 1]]],
  [[[3, 8], [3, 12], [4, 7]]]]
 + [[[[ri(1, 10000), ri(1, 10000)] for _ in range(n)]] for n in (5, 50, 120, 500)]
 + [[[[ri(1, 10000), R.choice([4096, 8192, 6720, 9240])] for _ in range(300)]]])

# ---------------- 1866 ----------------
def sticks(n, k):
    d = [1] + [0] * k
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            d[j] = (d[j - 1] + (i - 1) * d[j]) % MOD
        d[0] = 0
    return d[k]
def sticks_b(n, k):
    c = 0
    for p in permutations(range(1, n + 1)):
        mx = 0; vis = 0
        for x in p:
            if x > mx: mx = x; vis += 1
        c += vis == k
    return c
check(sticks, sticks_b, lambda: (lambda n: [n, ri(1, n)])(ri(1, 6)), 80)
P(1866, "rearrangeSticks", [["n", "number"], ["k", "number"]], "number",
"""Sticks of lengths 1, 2, …, n (one of each) are placed in a row in some order. Looking from the left end, a stick is visible if every stick to its left is shorter. Return how many orderings have exactly `k` visible sticks, modulo 10⁹ + 7.

Constraints: 1 ≤ k ≤ n ≤ 1000.""", sticks,
 [[3, 2], [5, 5], [20, 11], [1, 1], [6, 1], [10, 3], [1000, 500], [1000, 1], [700, 350], [100, 37]])

# ---------------- 2147 ----------------
def corridor(s):
    seats = [i for i, c in enumerate(s) if c == "S"]
    if not seats or len(seats) % 2: return 0
    r = 1
    for i in range(1, len(seats) - 1, 2): r = r * (seats[i + 1] - seats[i]) % MOD
    return r
def corridor_b(s):
    n = len(s); c = 0
    for mask in range(1 << (n - 1)):
        parts = []; cur = s[0]
        for i in range(1, n):
            if mask >> (i - 1) & 1: parts.append(cur); cur = ""
            cur += s[i]
        parts.append(cur)
        c += all(p.count("S") == 2 for p in parts)
    return c
check(corridor, corridor_b, lambda: [word(ri(1, 11), "SP")])
P(2147, "numberOfWays", [["corridor", "string"]], "number",
"""A corridor is a row of positions, given as a string where `S` is a seat and `P` is a plant. Walls already stand before the first position and after the last. You may add walls in any of the gaps between neighbouring positions (at most one per gap) so that every section between consecutive walls contains exactly two seats (plants are unrestricted). Two ways differ if some gap has a wall in one and not in the other. Return the number of ways modulo 10⁹ + 7, or 0 if it cannot be done.

Constraints: 1 ≤ corridor.length ≤ 2·10⁴, corridor consists of `S` and `P`.""", corridor,
 [["SSPPSPS"], ["PPSPSP"], ["S"], ["P"], ["SS"], ["SSS"], ["PPPPP"],
  ["".join(R.choice("SPPP") for _ in range(20000))], ["SP" * 4000], ["S" * 6000], ["".join(R.choice("SP") for _ in range(30))]])

# ---------------- 2189 ----------------
def cards(n):
    d = [1] + [0] * n
    t = 1
    while 3 * t - 1 <= n:
        c = 3 * t - 1
        for x in range(n, c - 1, -1): d[x] += d[x - c]
        t += 1
    return d[n]
def cards_b(n):
    ts = [3 * t - 1 for t in range(1, n // 3 + 2) if 3 * t - 1 <= n]
    return sum(sum(c) == n for r in range(1, len(ts) + 1) for c in combinations(ts, r))
check(cards, cards_b, lambda: [ri(1, 45)])
P(2189, "houseOfCards", [["n", "number"]], "number",
"""A house of cards is built in rows. A row containing `t` triangles (`t ≥ 1`) uses `3t − 1` cards: two leaning cards per triangle, plus one flat card on top between each pair of neighbouring triangles. Every row above the bottom row must have strictly fewer triangles than the row directly beneath it, and triangles are always placed as far left as possible, so a house is determined by how many triangles each row has. Return the number of different houses that use exactly `n` cards (at least one row).

Constraints: 1 ≤ n ≤ 500.""", cards,
 [[16], [2], [4], [1], [5], [7], [100], [500], [499], [250], [27]])

# ---------------- 2222 ----------------
def selb(s):
    z = o = zo = oz = ans = 0
    for c in s:
        if c == "0": ans += zo; oz += o; z += 1
        else: ans += oz; zo += z; o += 1
    return ans
def selb_b(s):
    return sum(s[i] != s[j] != s[k] for i, j, k in combinations(range(len(s)), 3))
check(selb, selb_b, lambda: [word(ri(3, 12), "01")])
P(2222, "numberOfWays", [["s", "string"]], "number",
"""A street is described by a binary string `s`: `s[i]` is `0` for an office and `1` for a restaurant. Choose three buildings at positions `i < j < k` so that no two consecutive chosen buildings are of the same type (the chosen types read `010` or `101`). Return the number of such choices.

Constraints: 3 ≤ s.length ≤ 2·10⁴, s consists of `0` and `1`.""", selb,
 [["001101"], ["11100"], ["010"], ["000"], ["101"], ["0101010101"],
  [word(20000, "01")], ["01" * 3000], ["0" * 3000 + "1" * 3000], [word(500, "01")]])

# ---------------- 2318 ----------------
def rolls(n):
    if n == 1: return 6
    ok = lambda a, b: a != b and math.gcd(a, b) == 1
    d = {(a, b): 1 for a in range(1, 7) for b in range(1, 7) if ok(a, b)}
    nxt = {(a, b): [(b, c) for c in range(1, 7) if ok(b, c) and c != a] for (a, b) in d}
    for _ in range(n - 2):
        e = dict.fromkeys(d, 0)
        for st, v in d.items():
            if v:
                for t in nxt[st]: e[t] += v
        d = {k: v % MOD for k, v in e.items()}
    return sum(d.values()) % MOD
def rolls_b(n):
    c = 0
    for s in product(range(1, 7), repeat=n):
        if all(math.gcd(s[i], s[i + 1]) == 1 for i in range(n - 1)) and \
           all(s[i] != s[j] for i in range(n) for j in range(i + 1, min(n, i + 3))):
            c += 1
    return c
check(rolls, rolls_b, lambda: [ri(1, 5)], 25)
P(2318, "distinctSequences", [["n", "number"]], "number",
"""A six-sided die (faces 1 to 6) is rolled `n` times. A sequence of results is valid if:

- every two adjacent results have greatest common divisor 1, and
- whenever two results are equal, at least two other rolls lie between them (equal values at positions `i` and `j` need `|i − j| > 2`).

Return the number of valid sequences modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁴.""", rolls,
 [[4], [2], [1], [3], [5], [50], [10000], [9999], [1234]])

# ---------------- 2338 ----------------
def ideal(n, maxValue):
    N = n + 20
    f = [1] * (N + 1)
    for i in range(1, N + 1): f[i] = f[i - 1] * i % MOD
    inv = [1] * (N + 1); inv[N] = pow(f[N], MOD - 2, MOD)
    for i in range(N, 0, -1): inv[i - 1] = inv[i] * i % MOD
    cm = lambda a, b: f[a] * inv[b] % MOD * inv[a - b] % MOD
    spf = list(range(maxValue + 1))
    for i in range(2, int(maxValue ** .5) + 1):
        if spf[i] == i:
            for j in range(i * i, maxValue + 1, i):
                if spf[j] == j: spf[j] = i
    tot = 0
    for v in range(1, maxValue + 1):
        r = 1; x = v
        while x > 1:
            p = spf[x]; e = 0
            while x % p == 0: x //= p; e += 1
            r = r * cm(n - 1 + e, e) % MOD
        tot += r
    return tot % MOD
def ideal_b(n, m):
    @lru_cache(None)
    def g(len_, last):
        if len_ == n: return 1
        return sum(g(len_ + 1, y) for y in range(last, m + 1, last))
    return sum(g(1, x) for x in range(1, m + 1)) % MOD
check(ideal, ideal_b, lambda: [ri(2, 6), ri(1, 30)])
P(2338, "idealArrays", [["n", "number"], ["maxValue", "number"]], "number",
"""An array of length `n` is ideal if every element is an integer from 1 to `maxValue` and every element after the first is divisible by the element before it. Return the number of ideal arrays modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 10⁴, 1 ≤ maxValue ≤ 10⁴.""", ideal,
 [[2, 5], [5, 3], [3, 1], [2, 1], [10000, 10000], [10000, 1], [2, 10000], [5878, 2900], [100, 64], [7, 7]])

# ---------------- 2400 ----------------
def reach(startPos, endPos, k):
    d = abs(startPos - endPos)
    if d > k or (k - d) % 2: return 0
    return C(k, (k + d) // 2) % MOD
def reach_b(s, e, k):
    d = {s: 1}
    for _ in range(k):
        n = defaultdict(int)
        for p, v in d.items(): n[p - 1] += v; n[p + 1] += v
        d = n
    return d.get(e, 0) % MOD
check(reach, reach_b, lambda: [ri(1, 10), ri(1, 10), ri(1, 12)])
P(2400, "numberOfWays", [["startPos", "number"], ["endPos", "number"], ["k", "number"]], "number",
"""You stand at position `startPos` on an infinite number line. Each step moves you one unit left or one unit right. Count the different sequences of exactly `k` steps that finish at `endPos`, modulo 10⁹ + 7.

Constraints: 1 ≤ startPos, endPos, k ≤ 1000.""", reach,
 [[1, 2, 3], [2, 5, 10], [5, 5, 2], [1, 1000, 999], [1, 1000, 1000], [500, 500, 1000], [3, 8, 5], [10, 4, 2], [123, 456, 999]])

# ---------------- 2552 ----------------
def quad(nums):
    n = len(nums); dp = [0] * n; ans = 0
    for j in range(n):
        small = 0; x = nums[j]
        for i in range(j):
            if nums[i] < x: small += 1; ans += dp[i]
            else: dp[i] += small
    return ans
def quad_b(a):
    return sum(a[i] < a[k] < a[j] < a[l] for i, j, k, l in combinations(range(len(a)), 4))
check(quad, quad_b, lambda: [rperm(ri(4, 9))])
P(2552, "countQuadruplets", [["nums", "number[]"]], "number",
"""`nums` is a permutation of 1..n. Count the index quadruples `i < j < k < l` with `nums[i] < nums[k] < nums[j] < nums[l]`.

Constraints: 4 ≤ nums.length ≤ 800, nums is a permutation of 1..nums.length.""", quad,
 [[[1, 3, 2, 4, 5]], [[1, 2, 3, 4]], [[2, 4, 1, 3, 5, 6]], [[4, 3, 2, 1]]]
 + [[rperm(ri(4, 60))] for _ in range(4)] + [[rperm(800)], [rperm(700)]])

# ---------------- 2597 ----------------
def beaut(nums, k):
    groups = defaultdict(Counter)
    for x in nums: groups[x % k][x] += 1
    total = 1
    for g in groups.values():
        vals = sorted(g)
        take = skip = 0; prev = None  # ways (incl. empty) ending with last value taken / not taken
        skip = 1
        for v in vals:
            w = (1 << g[v]) - 1
            if prev is not None and v - prev == k:
                take, skip = skip * w, take + skip
            else:
                take, skip = (take + skip) * w, take + skip
            prev = v
        total *= take + skip
    return total - 1
def beaut_b(nums, k):
    n = len(nums); c = 0
    for m in range(1, 1 << n):
        s = [nums[i] for i in range(n) if m >> i & 1]
        c += all(abs(a - b) != k for a, b in combinations(s, 2))
    return c
check(beaut, beaut_b, lambda: [arr(ri(1, 10), 1, 12), ri(1, 5)])
P(2597, "beautifulSubsets", [["nums", "number[]"], ["k", "number"]], "number",
"""A subset of `nums` (choose any set of indices) is beautiful if it is non-empty and no two chosen elements differ by exactly `k`. Return the number of beautiful subsets. Subsets are different if they choose different indices, even when their values match.

Constraints: 1 ≤ nums.length ≤ 20, 1 ≤ nums[i], k ≤ 1000.""", beaut,
 [[[2, 4, 6], 2], [[1], 1], [[5, 5, 5], 3], [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20], 1],
  [[7] * 20, 1000], [list(range(1, 21)), 50]]
 + [[arr(ri(1, 20), 1, 30), ri(1, 6)] for _ in range(3)] + [[arr(20, 1, 1000), ri(1, 1000)]])

# ---------------- 2638 ----------------
def kfree(nums, k): return beaut(nums, k) + 1
def kfree_b(nums, k): return beaut_b(nums, k) + 1
check(kfree, kfree_b, lambda: [R.sample(range(1, 25), ri(1, 10)), ri(1, 6)])
P(2638, "countTheNumOfKFreeSubsets", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` holds distinct integers. A subset of `nums` is k-free if no two of its elements differ by exactly `k`. Return the number of k-free subsets, including the empty subset.

Constraints: 1 ≤ nums.length ≤ 50, 1 ≤ nums[i] ≤ 1000, 1 ≤ k ≤ 1000.""", kfree,
 [[[5, 4, 6], 1], [[2, 3, 5, 8], 5], [[10, 5, 9, 11], 20], [[1], 1], [list(range(1, 51)), 1], [list(range(1, 51)), 1000],
  [list(range(2, 101, 2)), 2]]
 + [[R.sample(range(1, 1001), ri(1, 50)), ri(1, 10)] for _ in range(3)] + [[R.sample(range(1, 61), 50), 3]])

# ---------------- 2681 ----------------
def heroes(nums):
    a = sorted(nums); s = 0; ans = 0
    for x in a:
        ans = (ans + x * x % MOD * (x + s)) % MOD
        s = (2 * s + x) % MOD
    return ans
def heroes_b(nums):
    n = len(nums); t = 0
    for m in range(1, 1 << n):
        g = [nums[i] for i in range(n) if m >> i & 1]
        t += max(g) ** 2 * min(g)
    return t % MOD
check(heroes, heroes_b, lambda: [arr(ri(1, 9), 1, R.choice([5, 10**9]))])
P(2681, "sumOfPower", [["nums", "number[]"]], "number",
"""The power of a non-empty group of heroes is the square of the largest strength in the group times the smallest strength in the group. `nums[i]` is the strength of hero `i`. Return the sum of the powers of all non-empty groups (every non-empty subset of indices), modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i] ≤ 10⁹.""", heroes,
 [[[2, 1, 4]], [[1, 1, 1]], [[5]], [[10**9]], [[3, 3, 7, 1]]]
 + [[arr(ri(2, 50), 1, 100)] for _ in range(3)] + [[arr(2500, 1, 10**9)], [arr(2000, 1, 5)]])

dump(__file__)

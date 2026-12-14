from pk import *

def perm(n): a = list(range(1, n + 1)); R.shuffle(a); return a
def distinct(n, lo, hi): return R.sample(range(lo, hi + 1), n)

# ---------------- 2087 ----------------
def minCost2087(startPos, homePos, rowCosts, colCosts):
    (sr, sc), (hr, hc) = startPos, homePos
    tot = 0
    if hr > sr: tot += sum(rowCosts[sr + 1:hr + 1])
    else: tot += sum(rowCosts[hr:sr])
    if hc > sc: tot += sum(colCosts[sc + 1:hc + 1])
    else: tot += sum(colCosts[hc:sc])
    return tot
def mc2087_b(startPos, homePos, rowCosts, colCosts):
    m, n = len(rowCosts), len(colCosts)
    dist = {tuple(startPos): 0}; pq = [(0, tuple(startPos))]
    while pq:
        d, (r, c) = heapq.heappop(pq)
        if d > dist[(r, c)]: continue
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n:
                nd = d + (rowCosts[nr] if nr != r else colCosts[nc])
                if nd < dist.get((nr, nc), 1 << 60): dist[(nr, nc)] = nd; heapq.heappush(pq, (nd, (nr, nc)))
    return dist[tuple(homePos)]
def g2087(m, n, hi):
    return [[ri(0, m - 1), ri(0, n - 1)], [ri(0, m - 1), ri(0, n - 1)], arr(m, 0, hi), arr(n, 0, hi)]
check(minCost2087, mc2087_b, lambda: g2087(ri(1, 5), ri(1, 5), 9))
P(2087, "minCost", [["startPos", "number[]"], ["homePos", "number[]"], ["rowCosts", "number[]"], ["colCosts", "number[]"]], "number",
"""A robot sits on an `m x n` grid at cell `startPos = [r, c]` and must reach `homePos`. It moves one cell up, down, left or right at a time and never leaves the grid. Entering a cell in row `r` by a vertical move costs `rowCosts[r]`; entering a cell in column `c` by a horizontal move costs `colCosts[c]`. Here `m = rowCosts.length` and `n = colCosts.length`. Return the minimum total cost to get home.

Constraints: 1 ≤ m, n ≤ 3000, 0 ≤ rowCosts[r], colCosts[c] ≤ 10⁴, both positions lie inside the grid.""", minCost2087,
 [[[1, 0], [2, 3], [5, 4, 3], [8, 2, 6, 7]], [[0, 0], [0, 0], [5], [26]], [[2, 2], [0, 1], [1, 2, 3], [4, 5, 6]]]
 + [g2087(ri(1, 30), ri(1, 30), 100) for _ in range(5)] + [g2087(3000, 3000, 10**4)])

# ---------------- 2091 ----------------
def minimumDeletions(nums):
    n = len(nums); i, j = nums.index(min(nums)), nums.index(max(nums))
    if i > j: i, j = j, i
    return min(j + 1, n - i, i + 1 + n - j)
def md2091_b(nums):
    n = len(nums); best = n
    for a in range(n + 1):
        for b in range(n + 1 - a):
            rest = nums[a:n - b]
            if min(nums) not in rest and max(nums) not in rest: best = min(best, a + b)
    return best
check(minimumDeletions, md2091_b, lambda: [distinct(ri(1, 8), -20, 20)])
P(2091, "minimumDeletions", [["nums", "number[]"]], "number",
"""`nums` holds distinct integers. One deletion removes either the first or the last element of the array. Return the minimum number of deletions needed so that both the minimum and the maximum element of the original array have been removed.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁵ ≤ nums[i] ≤ 10⁵, all values are distinct.""", minimumDeletions,
 [[[3, 9, -1, 5, 0, 7, 2]], [[4, 1, 8, 6, 2, 5, 3, 7]], [[42]], [[1, 2]], [[5, 1, 9, 3]]]
 + [[distinct(ri(2, 50), -100, 100)] for _ in range(4)] + [[distinct(3000, -10**5, 10**5)]])

# ---------------- 2098 ----------------
def largestEvenSum(nums, k):
    a = sorted(nums, reverse=True); top, rest = a[:k], a[k:]
    s = sum(top)
    if s % 2 == 0: return s
    best = -1
    to = [x for x in top if x % 2]; te = [x for x in top if x % 2 == 0]
    ro = [x for x in rest if x % 2]; re_ = [x for x in rest if x % 2 == 0]
    if to and re_: best = max(best, s - min(to) + max(re_))
    if te and ro: best = max(best, s - min(te) + max(ro))
    return best
def les_b(nums, k):
    best = -1
    for c in combinations(nums, k):
        if sum(c) % 2 == 0: best = max(best, sum(c))
    return best
check(largestEvenSum, les_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 8), 0, 12)))
P(2098, "largestEvenSum", [["nums", "number[]"], ["k", "number"]], "number",
"""Pick exactly `k` elements of `nums` (a subsequence of length `k`; order does not matter for the sum). Return the largest even sum such a choice can have, or -1 if every choice of `k` elements has an odd sum.

Constraints: 1 ≤ k ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 10⁵.""", largestEvenSum,
 [[[4, 1, 5, 3, 1], 3], [[4, 6, 2], 3], [[1, 3, 5], 1], [[7], 1], [[2, 9], 2], [[1, 1], 2]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(1, 40), 0, 50)) for _ in range(4)] + [[arr(2000, 0, 10**5), 1001]])

# ---------------- 2126 ----------------
def asteroidsDestroyed(mass, asteroids):
    for a in sorted(asteroids):
        if mass < a: return False
        mass += a
    return True
def ad_b(mass, asteroids):
    return any(sim(mass, p) for p in permutations(asteroids))
def sim(m, p):
    for a in p:
        if m < a: return False
        m += a
    return True
check(asteroidsDestroyed, ad_b, lambda: [ri(1, 10), arr(ri(1, 6), 1, 30)])
P(2126, "asteroidsDestroyed", [["mass", "number"], ["asteroids", "number[]"]], "boolean",
"""A planet of mass `mass` meets the asteroids in `asteroids`, one at a time, in any order you choose. If the planet's mass is at least the asteroid's mass, the asteroid is destroyed and its mass is added to the planet; otherwise the planet is destroyed. Return whether some order lets the planet destroy every asteroid.

Constraints: 1 ≤ mass ≤ 10⁵, 1 ≤ asteroids.length ≤ 2000, 1 ≤ asteroids[i] ≤ 10⁵.""", asteroidsDestroyed,
 [[10, [3, 9, 19, 5, 21]], [5, [4, 9, 23, 4]], [1, [1]], [1, [2]], [3, [3, 3, 3]]]
 + [[ri(1, 20), arr(ri(1, 30), 1, 60)] for _ in range(4)] + [[50, sorted(arr(2000, 1, 10**5))], [1, [1] * 800 + [10**5] * 1200]])

# ---------------- 2131 ----------------
def longestPalindrome(words):
    c = Counter(words); tot = 0; mid = False
    for w, k in c.items():
        if w[0] == w[1]:
            tot += k // 2 * 4
            if k % 2: mid = True
        elif w < w[::-1]:
            tot += min(k, c.get(w[::-1], 0)) * 4
    return tot + (2 if mid else 0)
def lp_b(words):
    best = 0; n = len(words)
    for r in range(1, n + 1):
        for p in permutations(range(n), r):
            s = "".join(words[i] for i in p)
            if s == s[::-1]: best = max(best, len(s))
    return best
check(longestPalindrome, lp_b, lambda: [[word(2, "ab") for _ in range(ri(1, 5))]], n=150)
P(2131, "longestPalindrome", [["words", "string[]"]], "number",
"""Each string in `words` has exactly two lowercase letters. Choose some of the words, each at most once, and concatenate them in any order. Return the length of the longest palindrome you can build this way, or 0 if you cannot build any.

Constraints: 1 ≤ words.length ≤ 2000, words[i].length = 2, lowercase English letters.""", longestPalindrome,
 [[["ab", "cc", "ba", "cc", "cc", "xy"]], [["gg", "ab", "ba", "ba", "ab", "kk"]], [["pq", "rs"]], [["zz"]], [["ab", "ab", "ab"]]]
 + [[[word(2, "abc") for _ in range(ri(1, 30))]] for _ in range(4)] + [[[word(2, "abcdefgh") for _ in range(2000)]]])

# ---------------- 2136 ----------------
def earliestFullBloom(plantTime, growTime):
    t = best = 0
    for g, p in sorted(zip(growTime, plantTime), reverse=True):
        t += p; best = max(best, t + g)
    return best
def efb_b(plantTime, growTime):
    best = 1 << 60
    for o in permutations(range(len(plantTime))):
        t = m = 0
        for i in o: t += plantTime[i]; m = max(m, t + growTime[i])
        best = min(best, m)
    return best
check(earliestFullBloom, efb_b, lambda: (lambda n: [arr(n, 1, 6), arr(n, 1, 6)])(ri(1, 6)))
P(2136, "earliestFullBloom", [["plantTime", "number[]"], ["growTime", "number[]"]], "number",
"""You have `n` seeds. Planting seed `i` takes `plantTime[i]` full days of work (not necessarily consecutive), and you can work on only one seed per day. Once its planting is complete, seed `i` grows for `growTime[i]` full days and then blooms. Starting on day 0, return the earliest day on which every seed is in bloom. Concretely, if you plant the seeds one after another in some order, a seed whose planting ends after `T` total work days blooms on day `T + growTime[i]`; minimize the largest bloom day.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ plantTime[i], growTime[i] ≤ 10⁴.""", earliestFullBloom,
 [[[1, 4, 3], [2, 3, 1]], [[2, 2], [5, 1]], [[3], [4]], [[1, 1, 1], [1, 1, 1]]]
 + [(lambda n: [arr(n, 1, 20), arr(n, 1, 20)])(ri(1, 40)) for _ in range(4)] + [[arr(2000, 1, 10**4), arr(2000, 1, 10**4)]])

# ---------------- 2139 ----------------
def minMoves(target, maxDoubles):
    m = 0
    while target > 1 and maxDoubles:
        if target % 2: target -= 1; m += 1
        target //= 2; m += 1; maxDoubles -= 1
    return m + target - 1
def mm_b(target, maxDoubles):
    seen = {(1, 0)}; q = deque([(1, 0, 0)])
    while q:
        v, d, s = q.popleft()
        if v == target: return s
        for nv, nd in ((v + 1, d), (v * 2, d + 1)):
            if nv <= target and nd <= maxDoubles and (nv, nd) not in seen: seen.add((nv, nd)); q.append((nv, nd, s + 1))
check(minMoves, mm_b, lambda: [ri(1, 80), ri(0, 7)])
P(2139, "minMoves", [["target", "number"], ["maxDoubles", "number"]], "number",
"""You start with the integer 1 and want to reach `target`. In one move you either add 1 to the current value, or double it. You may double at most `maxDoubles` times in total. Return the minimum number of moves.

Constraints: 1 ≤ target ≤ 10⁹, 0 ≤ maxDoubles ≤ 100.""", minMoves,
 [[5, 0], [19, 2], [10, 4], [1, 0], [1, 5], [1000000000, 0], [1000000000, 100], [1000000000, 3], [999999999, 30], [123456789, 10], [2, 100], [77, 1]])

# ---------------- 2144 ----------------
def minimumCost2144(cost):
    a = sorted(cost, reverse=True)
    return sum(x for i, x in enumerate(a) if i % 3 != 2)
def mc2144_b(cost):
    n = len(cost)
    @lru_cache(None)
    def f(mask):
        if mask == 0: return 0
        i = (mask & -mask).bit_length() - 1; m2 = mask ^ (1 << i)
        best = cost[i] + f(m2)
        js = [j for j in range(n) if m2 >> j & 1]
        for a, b in combinations(js, 2):
            for paid, free in (((i, a), b), ((i, b), a), ((a, b), i)):
                if cost[free] <= min(cost[paid[0]], cost[paid[1]]):
                    best = min(best, cost[paid[0]] + cost[paid[1]] + f(m2 ^ (1 << a) ^ (1 << b)))
        return best
    return f((1 << n) - 1)
check(minimumCost2144, mc2144_b, lambda: [arr(ri(1, 8), 1, 10)])
P(2144, "minimumCost", [["cost", "number[]"]], "number",
"""A shop runs an offer: whenever a customer pays for two candies, they may take a third candy for free, as long as its price is at most the cheaper of the two paid candies. `cost[i]` is the price of candy `i`. Return the minimum total amount needed to get every candy.

Constraints: 1 ≤ cost.length ≤ 2000, 1 ≤ cost[i] ≤ 100.""", minimumCost2144,
 [[[1, 2, 3]], [[6, 5, 7, 9, 2, 2]], [[5, 5]], [[7]], [[4, 4, 4, 4, 4, 4]]]
 + [[arr(ri(1, 40), 1, 100)] for _ in range(4)] + [[arr(2000, 1, 100)]])

# ---------------- 2160 ----------------
def minimumSum(num):
    d = sorted(str(num))
    return int(d[0] + d[2]) + int(d[1] + d[3])
def ms_b(num):
    best = 1 << 30
    for p in permutations(str(num)):
        for k in range(1, 4): best = min(best, int("".join(p[:k])) + int("".join(p[k:])))
    return best
check(minimumSum, ms_b, lambda: [ri(1000, 9999)])
P(2160, "minimumSum", [["num", "number"]], "number",
"""`num` is a positive four-digit integer. Split its four digits into two new integers `new1` and `new2`, using every digit exactly once and in any order; leading zeros are allowed in the new integers. Return the minimum possible value of `new1 + new2`.

Constraints: 1000 ≤ num ≤ 9999.""", minimumSum,
 [[2932], [4009], [1000], [9999], [1234], [5059], [8271], [3300], [7016], [1111]])

# ---------------- 2170 ----------------
def minimumOperations2170(nums):
    def top2(c):
        a = c.most_common(2) + [(None, 0), (None, 0)]
        return a[0], a[1]
    (e1, ec1), (e2, ec2) = top2(Counter(nums[0::2]))
    (o1, oc1), (o2, oc2) = top2(Counter(nums[1::2]))
    n = len(nums)
    if e1 != o1: return n - ec1 - oc1
    return n - max(ec1 + oc2, ec2 + oc1)
def mo2170_b(nums):
    n = len(nums); best = n
    for a in range(1, 6):
        for b in range(1, 6):
            if a != b:
                best = min(best, sum(x != (a if i % 2 == 0 else b) for i, x in enumerate(nums)))
    return best
check(minimumOperations2170, mo2170_b, lambda: [arr(ri(1, 9), 1, 4)])
P(2170, "minimumOperations", [["nums", "number[]"]], "number",
"""An array is alternating when `nums[i - 2] == nums[i]` for every `2 ≤ i < n` and `nums[i - 1] != nums[i]` for every `1 ≤ i < n`. In one operation you may change any element to any positive integer. Return the minimum number of operations that make `nums` alternating.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵.""", minimumOperations2170,
 [[[3, 1, 3, 2, 4, 3]], [[1, 2, 2, 2, 2]], [[7]], [[5, 5]], [[2, 2, 2, 2, 2, 2, 2]]]
 + [[arr(ri(1, 40), 1, 4)] for _ in range(4)] + [[arr(2000, 1, 3)], [arr(2000, 1, 10**5)]])

# ---------------- 2195 ----------------
def minimalKSum(nums, k):
    tot = 0; nxt = 1
    for x in sorted(set(nums)):
        if x < nxt: continue
        take = min(k, x - nxt)
        tot += (nxt + nxt + take - 1) * take // 2; k -= take
        if k == 0: return tot
        nxt = x + 1
    return tot + (nxt + nxt + k - 1) * k // 2
def mk_b(nums, k):
    s = set(nums); tot = 0; v = 1
    while k:
        if v not in s: tot += v; k -= 1
        v += 1
    return tot
check(minimalKSum, mk_b, lambda: [arr(ri(1, 8), 1, 20), ri(1, 15)])
P(2195, "minimalKSum", [["nums", "number[]"], ["k", "number"]], "number",
"""Append exactly `k` distinct positive integers to `nums`, none of which already appears in `nums`, so that the sum of the appended integers is as small as possible. Return that sum.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁸.""", minimalKSum,
 [[[1, 4, 25, 10, 25], 2], [[5, 6], 6], [[1], 1], [[2, 3, 4], 1], [[1000000000], 100000000]]
 + [[arr(ri(1, 40), 1, 60), ri(1, 50)] for _ in range(4)] + [[arr(2000, 1, 10**9), 10**8], [arr(2000, 1, 10**4), 10**8]])

# ---------------- 2202 ----------------
def maximumTop(nums, k):
    n = len(nums)
    if k == 0: return nums[0]
    if n == 1: return -1 if k % 2 else nums[0]
    best = max(nums[:k - 1], default=-1)
    if k < n: best = max(best, nums[k])
    return best
def mt_b(nums, k):
    states = {(tuple(nums), ())}
    for _ in range(k):
        nxt = set()
        for pile, rem in states:
            if pile: nxt.add((pile[1:], tuple(sorted(rem + (pile[0],)))))
            for i in range(len(rem)):
                nxt.add(((rem[i],) + pile, rem[:i] + rem[i + 1:]))
        states = nxt
    return max((p[0] for p, _ in states if p), default=-1)
check(maximumTop, mt_b, lambda: [arr(ri(1, 4), 0, 9), ri(0, 6)])
P(2202, "maximumTop", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums` is a pile, with `nums[0]` on top. A move is one of: remove the top element of the pile (if the pile is not empty), or put any one previously removed element back on top of the pile. Return the largest value that can be on top of the pile after exactly `k` moves, or -1 if the pile must be empty after `k` moves.

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", maximumTop,
 [[[5, 2, 2, 4, 0, 6], 4], [[2], 1], [[3, 8], 1], [[9], 2], [[4, 7], 0], [[1, 2, 3], 4], [[1, 9, 3], 2]]
 + [[arr(ri(1, 30), 0, 100), ri(0, 35)] for _ in range(4)] + [[arr(1500, 0, 10**9), ri(1, 1500)], [arr(1500, 0, 10**9), 10**9]])

# ---------------- 2214 ----------------
def minimumHealth(damage, armor):
    return sum(damage) - min(max(damage), armor) + 1
def mh_b(damage, armor):
    best = 1 << 60
    for i in range(len(damage)):
        d = damage[:]; d[i] = max(0, d[i] - armor); best = min(best, sum(d) + 1)
    return best
check(minimumHealth, mh_b, lambda: [arr(ri(1, 8), 0, 10), ri(0, 12)])
P(2214, "minimumHealth", [["damage", "number[]"], ["armor", "number"]], "number",
"""A game has levels `0..n-1` played in order; level `i` costs `damage[i]` health. Your health must stay strictly positive at all times. You may use your armor at most once, on a single level, to block up to `armor` of that level's damage. Return the minimum starting health needed to finish the game.

Constraints: 1 ≤ damage.length ≤ 2000, 0 ≤ damage[i] ≤ 10⁵, 0 ≤ armor ≤ 10⁵.""", minimumHealth,
 [[[2, 7, 4, 3], 4], [[2, 5, 3, 4], 7], [[3, 3, 3], 0], [[0], 5], [[0, 0], 0]]
 + [[arr(ri(1, 30), 0, 100), ri(0, 120)] for _ in range(4)] + [[arr(2000, 0, 10**5), 10**5], [arr(2000, 0, 10**5), 3]])

# ---------------- 2224 ----------------
def convertTime(current, correct):
    f = lambda s: int(s[:2]) * 60 + int(s[3:])
    d = f(correct) - f(current); m = 0
    for step in (60, 15, 5, 1): m += d // step; d %= step
    return m
def ct_b(current, correct):
    f = lambda s: int(s[:2]) * 60 + int(s[3:])
    d = f(correct) - f(current); dp = [0] + [1 << 30] * d
    for x in range(1, d + 1):
        dp[x] = 1 + min(dp[x - s] for s in (1, 5, 15, 60) if s <= x)
    return dp[d]
def tcase():
    a = ri(0, 1439); b = ri(a, 1439)
    h = lambda t: f"{t // 60:02d}:{t % 60:02d}"
    return [h(a), h(b)]
check(convertTime, ct_b, tcase)
P(2224, "convertTime", [["current", "string"], ["correct", "string"]], "number",
"""Two times of the same day are given as `"HH:MM"` strings (24-hour clock), with `current` not later than `correct`. In one operation you may add 1, 5, 15 or 60 minutes to `current`. Return the minimum number of operations to turn `current` into `correct`.

Constraints: both strings have the form "HH:MM" with 00 ≤ HH ≤ 23 and 00 ≤ MM ≤ 59, current ≤ correct.""", convertTime,
 [["02:30", "04:35"], ["11:00", "11:01"], ["07:15", "07:15"], ["00:00", "23:59"]] + [tcase() for _ in range(8)])

# ---------------- 2241 ----------------
NOTES = [20, 50, 100, 200, 500]
def atm(ops, args):
    cnt = [0] * 5; out = []
    for op, a in zip(ops, args):
        if op == "ATM": out.append([])
        elif op == "deposit":
            for i in range(5): cnt[i] += a[i]
            out.append([])
        else:
            amt = a[0]; take = [0] * 5
            for i in range(4, -1, -1):
                take[i] = min(cnt[i], amt // NOTES[i]); amt -= take[i] * NOTES[i]
            if amt: out.append([-1])
            else:
                for i in range(5): cnt[i] -= take[i]
                out.append(take)
    return out
def atm_b(ops, args):
    cnt = [0] * 5; out = []
    for op, a in zip(ops, args):
        if op == "ATM": out.append([])
        elif op == "deposit":
            cnt = [x + y for x, y in zip(cnt, a)]; out.append([])
        else:
            amt = a[0]; take = [0] * 5
            for i in range(4, -1, -1):
                while take[i] < cnt[i] and NOTES[i] <= amt: take[i] += 1; amt -= NOTES[i]
            if amt: out.append([-1])
            else: cnt = [x - y for x, y in zip(cnt, take)]; out.append(take)
    return out
def atmCase(m, hi, amax):
    ops, args = ["ATM"], [[]]
    for _ in range(m):
        if R.random() < .4: ops.append("deposit"); args.append(arr(5, 0, hi))
        else: ops.append("withdraw"); args.append([10 * ri(1, amax // 10)])
    return [ops, args]
check(atm, atm_b, lambda: atmCase(ri(1, 10), 3, 1500))
P(2241, "atm", [["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""Simulate a cash machine that holds banknotes of 5 values: 20, 50, 100, 200 and 500, and starts empty. Operations come in `ops`, with arguments in `args` at the same index:

- `"ATM"`: create the machine (always first; `args[0] = []`). Output `[]`.
- `"deposit"`: `args[i]` is an array of 5 counts, the number of new notes of each value in the order above. Add them. Output `[]`.
- `"withdraw"`: `args[i] = [amount]`. The machine tries notes from the largest value down: at each value it takes as many notes as it has and as fit in the remaining amount. It never backtracks to try another combination. If this leaves nothing remaining, the notes are handed out and the output is the 5 counts taken; otherwise the request is rejected, nothing changes, and the output is `[-1]`.

Return the list of outputs.

Constraints: 1 ≤ ops.length ≤ 700, 0 ≤ deposit counts ≤ 10⁶, 1 ≤ amount ≤ 10⁹.""", atm,
 [[["ATM", "deposit", "withdraw", "deposit", "withdraw", "withdraw"], [[], [0, 0, 1, 2, 1], [600], [0, 1, 0, 1, 1], [600], [550]]],
  [["ATM", "withdraw"], [[], [20]]],
  [["ATM", "deposit", "withdraw", "withdraw"], [[], [3, 1, 0, 0, 0], [60], [110]]]]
 + [atmCase(ri(5, 40), 4, 2000) for _ in range(4)] + [atmCase(450, 10**6, 10**9), atmCase(450, 5, 3000)])

# ---------------- 2244 ----------------
def minimumRounds(tasks):
    tot = 0
    for c in Counter(tasks).values():
        if c == 1: return -1
        tot += (c + 2) // 3
    return tot
def mr_b(tasks):
    INF = 1 << 30; tot = 0
    for c in Counter(tasks).values():
        dp = [0] + [INF] * c
        for x in range(1, c + 1):
            dp[x] = min(dp[x - 2] + 1 if x >= 2 else INF, dp[x - 3] + 1 if x >= 3 else INF)
        if dp[c] >= INF: return -1
        tot += dp[c]
    return tot
check(minimumRounds, mr_b, lambda: [arr(ri(1, 15), 1, 4)])
P(2244, "minimumRounds", [["tasks", "number[]"]], "number",
"""`tasks[i]` is the difficulty of task `i`. In one round you complete either 2 or 3 tasks that all have the same difficulty. Return the minimum number of rounds to complete every task, or -1 if it is impossible.

Constraints: 1 ≤ tasks.length ≤ 2000, 1 ≤ tasks[i] ≤ 10⁹.""", minimumRounds,
 [[[2, 2, 3, 3, 2, 4, 4, 4, 4, 4]], [[2, 3, 3]], [[7, 7]], [[1]], [[5, 5, 5, 5]]]
 + [[arr(ri(2, 40), 1, 6)] for _ in range(4)] + [[arr(2000, 1, 50)], [arr(2000, 1, 10**9)]])

# ---------------- 2259 ----------------
def removeDigit(number, digit):
    idx = [i for i, c in enumerate(number) if c == digit]
    for i in idx:
        if i + 1 < len(number) and number[i + 1] > digit: return number[:i] + number[i + 1:]
    i = idx[-1]; return number[:i] + number[i + 1:]
def rd_b(number, digit):
    return max((number[:i] + number[i + 1:] for i, c in enumerate(number) if c == digit), key=int)
def rdCase(n):
    s = word(n, "123456789"); return [s, R.choice(s)]
check(removeDigit, rd_b, lambda: rdCase(ri(2, 8)))
P(2259, "removeDigit", [["number", "string"], ["digit", "string"]], "string",
"""`number` is a string of digits for a positive integer, and `digit` is a single character that occurs in it at least once. Remove exactly one occurrence of `digit` from `number` so that the resulting number, read in decimal, is as large as possible, and return it as a string.

Constraints: 2 ≤ number.length ≤ 100, number consists of digits '1' to '9', digit is one of '1' to '9' and occurs in number.""", removeDigit,
 [["4373", "3"], ["551", "5"], ["12", "1"], ["99", "9"], ["1231", "1"]]
 + [rdCase(ri(2, 15)) for _ in range(4)] + [rdCase(100) for _ in range(2)] + [["123" * 33 + "4", "3"]])

# ---------------- 2268 ----------------
def minimumKeypresses(s):
    f = sorted(Counter(s).values(), reverse=True)
    return sum(c * (i // 9 + 1) for i, c in enumerate(f))
assert minimumKeypresses("apple") == 5
assert minimumKeypresses("abcdefghijkl") == 15
assert minimumKeypresses("abcdefghijklmnopqrstuvwxyz") == 9 + 18 + 24
assert minimumKeypresses("a" * 5 + "bcdefghij" + "k") == 5 + 8 + 4
P(2268, "minimumKeypresses", [["s", "string"]], "number",
"""A keypad has 9 buttons. You assign each of the 26 lowercase letters to exactly one button, with at most 3 letters per button, and choose an order for the letters on each button. Typing the first letter of a button takes 1 press, the second 2 presses, the third 3 presses. Return the minimum total number of presses needed to type `s` under the best possible assignment.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", minimumKeypresses,
 [["apple"], ["abcdefghijkl"], ["z"], ["abcdefghijklmnopqrstuvwxyz"], ["aaaaabcdefghijk"]]
 + [[word(ri(1, 60), "abcdefghijklmnopqrstuvwxyz"[:ri(1, 26)])] for _ in range(5)]
 + [["".join(R.choice("abcdefghijklmnopqrstuvwxyz") * ri(1, 3) for _ in range(2000))[:10**4]]])

# ---------------- 2279 ----------------
def maximumBags(capacity, rocks, additionalRocks):
    k = 0
    for need in sorted(c - r for c, r in zip(capacity, rocks)):
        if need > additionalRocks: break
        additionalRocks -= need; k += 1
    return k
def mb_b(capacity, rocks, additionalRocks):
    n = len(capacity); best = 0
    for m in range(1 << n):
        need = sum(capacity[i] - rocks[i] for i in range(n) if m >> i & 1)
        if need <= additionalRocks: best = max(best, bin(m).count("1"))
    return best
def mbCase(n, hi, add):
    cap = arr(n, 1, hi); return [cap, [ri(0, c) for c in cap], ri(1, add)]
check(maximumBags, mb_b, lambda: mbCase(ri(1, 8), 10, 20))
P(2279, "maximumBags", [["capacity", "number[]"], ["rocks", "number[]"], ["additionalRocks", "number"]], "number",
"""Bag `i` can hold `capacity[i]` rocks and already holds `rocks[i]`. You have `additionalRocks` extra rocks to put into any bags. Return the maximum number of bags that can be completely full.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ capacity[i] ≤ 10⁹, 0 ≤ rocks[i] ≤ capacity[i], 1 ≤ additionalRocks ≤ 10⁹.""", maximumBags,
 [[[2, 3, 4, 5], [1, 2, 4, 4], 2], [[10, 2, 2], [2, 2, 0], 100], [[5], [0], 4], [[3, 3], [3, 3], 1]]
 + [mbCase(ri(1, 40), 50, 200) for _ in range(4)] + [mbCase(1200, 10**9, 10**9), mbCase(2000, 1000, 10**6)])

# ---------------- 2294 ----------------
def partitionArray(nums, k):
    cnt = 0; start = None
    for x in sorted(nums):
        if start is None or x - start > k: cnt += 1; start = x
    return cnt
def pa_b(nums, k):
    n = len(nums); best = n
    def rec(i, groups):
        nonlocal best
        if len(groups) >= best: return
        if i == n: best = len(groups); return
        for g in groups:
            if max(g[1], nums[i]) - min(g[0], nums[i]) <= k:
                o = g[:]; g[0] = min(g[0], nums[i]); g[1] = max(g[1], nums[i]); rec(i + 1, groups); g[:] = o
        groups.append([nums[i], nums[i]]); rec(i + 1, groups); groups.pop()
    rec(0, []); return best
check(partitionArray, pa_b, lambda: [arr(ri(1, 7), 0, 12), ri(0, 5)])
P(2294, "partitionArray", [["nums", "number[]"], ["k", "number"]], "number",
"""Split the elements of `nums` into groups (subsequences) so that every element is in exactly one group and, in each group, the largest minus the smallest element is at most `k`. Return the minimum number of groups.

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ 10⁵.""", partitionArray,
 [[[3, 6, 1, 2, 5], 2], [[1, 2, 3], 1], [[2, 2, 4, 5], 0], [[9], 0], [[1, 100000], 100000]]
 + [[arr(ri(1, 40), 0, 50), ri(0, 8)] for _ in range(4)] + [[arr(2000, 0, 10**5), 37], [arr(2000, 0, 10**5), 0]])

# ---------------- 2323 ----------------
def minimumTime2323(jobs, workers):
    return max((j + w - 1) // w for j, w in zip(sorted(jobs), sorted(workers)))
def mt2323_b(jobs, workers):
    return min(max((j + w - 1) // w for j, w in zip(jobs, p)) for p in permutations(workers))
check(minimumTime2323, mt2323_b, lambda: (lambda n: [arr(n, 1, 20), arr(n, 1, 6)])(ri(1, 6)))
P(2323, "minimumTime", [["jobs", "number[]"], ["workers", "number[]"]], "number",
"""Job `i` needs `jobs[i]` units of work, and worker `j` does `workers[j]` units of work per day. The two arrays have the same length. Assign each job to exactly one worker so that every worker gets exactly one job. A worker finishes a job of `x` units in `ceil(x / speed)` days, and all workers work at the same time. Return the minimum number of days until every job is done.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ jobs[i], workers[j] ≤ 10⁵.""", minimumTime2323,
 [[[5, 2, 4], [1, 7, 5]], [[3, 18, 15, 9], [6, 5, 1, 3]], [[1], [100]], [[100000], [1]]]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 20)])(ri(1, 40)) for _ in range(4)] + [[arr(2000, 1, 10**5), arr(2000, 1, 10**5)]])

# ---------------- 2340 ----------------
def minimumSwaps(nums):
    n = len(nums); i = nums.index(min(nums)); j = n - 1 - nums[::-1].index(max(nums))
    return i + (n - 1 - j) - (1 if i > j else 0)
def msw_b(nums):
    ok = lambda a: a[0] == min(a) and a[-1] == max(a)
    seen = {tuple(nums)}; q = deque([(tuple(nums), 0)])
    while q:
        a, d = q.popleft()
        if ok(a): return d
        for k in range(len(a) - 1):
            b = list(a); b[k], b[k + 1] = b[k + 1], b[k]; b = tuple(b)
            if b not in seen: seen.add(b); q.append((b, d + 1))
check(minimumSwaps, msw_b, lambda: [arr(ri(1, 6), 1, 5)])
P(2340, "minimumSwaps", [["nums", "number[]"]], "number",
"""An array is valid when its first element is a smallest element of the array and its last element is a largest element of the array (ties allowed). In one swap you exchange two adjacent elements. Return the minimum number of swaps needed to make `nums` valid.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵.""", minimumSwaps,
 [[[3, 4, 5, 5, 3, 1]], [[9]], [[2, 1]], [[1, 1, 1]], [[5, 2, 1, 4]]]
 + [[arr(ri(1, 40), 1, 10)] for _ in range(4)] + [[arr(2000, 1, 10**5)], [[10**5] + arr(1998, 2, 99999) + [1]]])

# ---------------- 2350 ----------------
def shortestSequence(rolls, k):
    seen = set(); ans = 1
    for r in rolls:
        seen.add(r)
        if len(seen) == k: ans += 1; seen = set()
    return ans
def ss_b(rolls, k):
    def sub(seq):
        it = iter(rolls); return all(x in it for x in seq)
    L = 1
    while True:
        if any(not sub(s) for s in product(range(1, k + 1), repeat=L)): return L
        L += 1
check(shortestSequence, ss_b, lambda: (lambda k: [arr(ri(1, 9), 1, k), k])(ri(1, 3)))
P(2350, "shortestSequence", [["rolls", "number[]"], ["k", "number"]], "number",
"""A `k`-sided die (faces `1..k`) was rolled `n` times, giving `rolls`. Return the length of the shortest sequence of values from `1..k` that does not appear in `rolls` as a subsequence (not necessarily contiguous).

Constraints: 1 ≤ n ≤ 3000, 1 ≤ k ≤ 10⁴, 1 ≤ rolls[i] ≤ k.""", shortestSequence,
 [[[4, 2, 1, 2, 3, 3, 2, 4, 1], 4], [[1, 1, 2, 2], 2], [[1, 1, 3, 2, 2, 2, 3, 3], 4], [[1], 1], [[1, 1, 1], 1]]
 + [(lambda k: [arr(ri(1, 60), 1, k), k])(ri(1, 5)) for _ in range(4)] + [[arr(3000, 1, 30), 30], [arr(3000, 1, 10**4), 10**4]])

# ---------------- 2366 ----------------
def minimumReplacement(nums):
    prev = nums[-1]; ops = 0
    for x in reversed(nums[:-1]):
        p = (x + prev - 1) // prev; ops += p - 1; prev = x // p
    return ops
def mrp_b(nums):
    @lru_cache(None)
    def f(i, bound):
        if i < 0: return 0
        x = nums[i]; best = 1 << 60
        for p in range(1, x + 1):
            if (x + p - 1) // p <= bound: best = min(best, p - 1 + f(i - 1, x // p))
        return best
    return f(len(nums) - 1, 10**18)
check(minimumReplacement, mrp_b, lambda: [arr(ri(1, 6), 1, 20)])
P(2366, "minimumReplacement", [["nums", "number[]"]], "number",
"""In one operation you take any element of `nums` and replace it with two positive integers that sum to it, placed in its position (so the array grows by one). Return the minimum number of operations needed to make the array sorted in non-decreasing order.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", minimumReplacement,
 [[[3, 9, 3]], [[1, 2, 3, 4, 5]], [[7, 2]], [[10]], [[5, 5, 5]]]
 + [[arr(ri(1, 40), 1, 50)] for _ in range(4)] + [[arr(1500, 1, 10**9)], [[10**9] * 1499 + [1]]])

# ---------------- 2383 ----------------
def minNumberOfHours(initialEnergy, initialExperience, energy, experience):
    h = max(0, sum(energy) + 1 - initialEnergy); x = initialExperience
    for e in experience:
        if x <= e: h += e + 1 - x; x = e + 1
        x += e
    return h
def mnh_b(initialEnergy, initialExperience, energy, experience):
    def ok(a, b):
        en, ex = initialEnergy + a, initialExperience + b
        for e, x in zip(energy, experience):
            if en <= e or ex <= x: return False
            en -= e; ex += x
        return True
    lim = sum(energy) + max(experience) + 2
    return min(a + b for a in range(lim) for b in range(lim) if ok(a, b))
def mnhCase(n, hi):
    return [ri(1, hi), ri(1, hi), arr(n, 1, hi), arr(n, 1, hi)]
check(minNumberOfHours, mnh_b, lambda: mnhCase(ri(1, 4), 6), n=100)
P(2383, "minNumberOfHours", [["initialEnergy", "number"], ["initialExperience", "number"], ["energy", "number[]"], ["experience", "number[]"]], "number",
"""You face `n` opponents in order. Opponent `i` has energy `energy[i]` and experience `experience[i]`. To beat an opponent, your current energy and your current experience must both be strictly greater than theirs; after beating it, your energy drops by `energy[i]` and your experience grows by `experience[i]`. Before the first fight you may train: each hour of training adds 1 to either your energy or your experience. Return the minimum number of training hours needed to beat every opponent.

Constraints: 1 ≤ n ≤ 100, 1 ≤ initialEnergy, initialExperience, energy[i], experience[i] ≤ 100.""", minNumberOfHours,
 [[5, 3, [1, 4, 3, 2], [2, 6, 3, 1]], [2, 4, [1], [3]], [100, 100, [1, 1], [1, 1]], [1, 1, [1], [1]]]
 + [mnhCase(ri(1, 20), 100) for _ in range(4)] + [mnhCase(100, 100), mnhCase(100, 100)])

# ---------------- 2384 ----------------
def largestPalindromic(num):
    c = Counter(num); half = ""
    for d in "987654321":
        half += d * (c[d] // 2)
    if half: half += "0" * (c["0"] // 2)
    mid = next((d for d in "9876543210" if c[d] % 2), "")
    res = half + mid + half[::-1]
    return res if res else "0"
def lpn_b(num):
    best = None
    for r in range(1, len(num) + 1):
        for comb in set(combinations(sorted(num), r)):
            for p in set(permutations(comb)):
                s = "".join(p)
                if s == s[::-1] and (len(s) == 1 or s[0] != "0"):
                    if best is None or int(s) > int(best): best = s
    return best
check(largestPalindromic, lpn_b, lambda: [word(ri(1, 6), "0123")], n=150)
P(2384, "largestPalindromic", [["num", "string"]], "string",
"""`num` is a string of digits. Using some of its digits (at least one, each digit occurrence at most once) in any order, build the largest possible integer that reads the same forwards and backwards and has no leading zeros. Return it as a string.

Constraints: 1 ≤ num.length ≤ 10⁴, num consists of digits.""", largestPalindromic,
 [["444947137"], ["00009"], ["00"], ["5"], ["1200"], ["0011"], ["9876"]]
 + [[word(ri(1, 30), "0123456789")] for _ in range(3)] + [[word(10**4, "0123456789")], [word(10**4, "0")]])

# ---------------- 2405 ----------------
def partitionString(s):
    cnt, seen = 1, set()
    for ch in s:
        if ch in seen: cnt += 1; seen = set()
        seen.add(ch)
    return cnt
def ps_b(s):
    n = len(s); dp = [0] + [1 << 30] * n
    for i in range(1, n + 1):
        for j in range(i):
            t = s[j:i]
            if len(set(t)) == len(t): dp[i] = min(dp[i], dp[j] + 1)
    return dp[n]
check(partitionString, ps_b, lambda: [word(ri(1, 12), "abcd")])
P(2405, "partitionString", [["s", "string"]], "number",
"""Split `s` into contiguous substrings so that no letter appears twice within the same substring. Every character must belong to exactly one substring. Return the minimum number of substrings.

Constraints: 1 ≤ s.length ≤ 3·10⁴, s consists of lowercase English letters.""", partitionString,
 [["abacaba"], ["ssssss"], ["abcde"], ["z"], ["abba"]]
 + [[word(ri(1, 50), "abcdef")] for _ in range(4)] + [[word(3 * 10**4, "abcdefghijklmnopqrstuvwxyz")]])

# ---------------- 2412 ----------------
def minimumMoney(transactions):
    loss = sum(c - b for c, b in transactions if c > b)
    return loss + max(min(c, b) for c, b in transactions)
def mmo_b(transactions):
    best = 0
    for p in permutations(transactions):
        need = acc = 0
        for c, b in p: need = max(need, acc + c); acc += c - b
        best = max(best, need)
    return best
check(minimumMoney, mmo_b, lambda: [[arr(2, 0, 9) for _ in range(ri(1, 6))]])
P(2412, "minimumMoney", [["transactions", "number[][]"]], "number",
"""Each transaction is `[cost, cashback]`. To perform it you must currently hold at least `cost` money; afterwards your money becomes `money - cost + cashback`. Every transaction is performed exactly once, in an order you do not control. Return the minimum starting money that guarantees all transactions can be completed whatever the order is.

Constraints: 1 ≤ transactions.length ≤ 2000, 0 ≤ cost, cashback ≤ 10⁹.""", minimumMoney,
 [[[[2, 1], [5, 0], [4, 2]]], [[[3, 0], [0, 3]]], [[[0, 0]]], [[[7, 7], [1, 9]]]]
 + [[[arr(2, 0, 30) for _ in range(ri(1, 40))]] for _ in range(4)] + [[[arr(2, 0, 10**9) for _ in range(1500)]]])

# ---------------- 2449 ----------------
def makeSimilar(nums, target):
    tot = 0
    for par in (0, 1):
        a = sorted(x for x in nums if x % 2 == par); b = sorted(x for x in target if x % 2 == par)
        tot += sum(abs(x - y) for x, y in zip(a, b))
    return tot // 4
def msim_b(nums, target):
    goal = tuple(sorted(target)); lo, hi = min(nums + target), max(nums + target)
    st = tuple(sorted(nums)); seen = {st}; q = deque([(st, 0)])
    while q:
        a, d = q.popleft()
        if a == goal: return d
        n = len(a)
        for i in range(n):
            for j in range(n):
                if i != j and a[i] + 2 <= hi and a[j] - 2 >= lo:
                    b = list(a); b[i] += 2; b[j] -= 2; b = tuple(sorted(b))
                    if b not in seen: seen.add(b); q.append((b, d + 1))
def msCase(n, hi, steps):
    a = arr(n, 1, hi); t = a[:]
    for _ in range(steps):
        i, j = ri(0, n - 1), ri(0, n - 1)
        if i != j and t[j] > 2: t[i] += 2; t[j] -= 2
    R.shuffle(t); return [a, t]
check(makeSimilar, msim_b, lambda: msCase(ri(1, 4), 8, ri(0, 6)))
P(2449, "makeSimilar", [["nums", "number[]"], ["target", "number[]"]], "number",
"""`nums` and `target` have the same length and contain positive integers. In one operation you pick two different indices `i` and `j` of `nums`, add 2 to `nums[i]` and subtract 2 from `nums[j]`. Two arrays are similar when every value occurs the same number of times in both. Return the minimum number of operations that make `nums` similar to `target`. The input guarantees this is possible.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums[i], target[i] ≤ 10⁶.""", makeSimilar,
 [[[8, 12, 6], [2, 14, 10]], [[1, 2, 5], [4, 1, 3]], [[1, 1, 1, 1], [1, 1, 1, 1]], [[3], [3]]]
 + [msCase(ri(2, 40), 50, ri(0, 100)) for _ in range(4)] + [msCase(2000, 10**6 - 10**5, 20000)])

# ---------------- 2457 ----------------
def makeIntegerBeautiful(n, target):
    ds = lambda v: sum(map(int, str(v)))
    m, p = n, 10
    while ds(m) > target: m = (m // p + 1) * p; p *= 10
    return m - n
def mib_b(n, target):
    x = 0
    while sum(map(int, str(n + x))) > target: x += 1
    return x
check(makeIntegerBeautiful, mib_b, lambda: [ri(1, 2000), ri(1, 20)])
P(2457, "makeIntegerBeautiful", [["n", "number"], ["target", "number"]], "number",
"""An integer is beautiful when the sum of its decimal digits is at most `target`. Return the smallest non-negative integer `x` such that `n + x` is beautiful. Such an `x` always exists.

Constraints: 1 ≤ n ≤ 10¹², 1 ≤ target ≤ 150.""", makeIntegerBeautiful,
 [[16, 6], [467, 6], [1, 1], [999999999999, 1], [1000000000000, 1], [123456789012, 20], [999999999999, 108], [555, 15], [555, 14], [19, 10], [8, 7], [987654321, 3]])

# ---------------- 2499 ----------------
def minimumTotalCost(nums1, nums2):
    n = len(nums1); tot = cnt = 0; freq = Counter()
    for i in range(n):
        if nums1[i] == nums2[i]: tot += i; cnt += 1; freq[nums1[i]] += 1
    if not cnt: return 0
    v, m = freq.most_common(1)[0]
    for i in range(n):
        if 2 * m <= cnt: break
        if nums1[i] != nums2[i] and nums1[i] != v and nums2[i] != v: tot += i; cnt += 1
    return tot if 2 * m <= cnt else -1
def mtc_b(nums1, nums2):
    n = len(nums1); st = tuple(nums1); dist = {st: 0}; pq = [(0, st)]
    while pq:
        d, a = heapq.heappop(pq)
        if d > dist[a]: continue
        if all(a[i] != nums2[i] for i in range(n)): return d
        for i in range(n):
            for j in range(i + 1, n):
                b = list(a); b[i], b[j] = b[j], b[i]; b = tuple(b)
                if d + i + j < dist.get(b, 1 << 60): dist[b] = d + i + j; heapq.heappush(pq, (d + i + j, b))
    return -1
check(minimumTotalCost, mtc_b, lambda: (lambda n: [arr(n, 1, n), arr(n, 1, n)])(ri(1, 6)), n=150)
def mtcCase(n, k):
    a = arr(n, 1, k); b = [x if R.random() < .4 else ri(1, k) for x in a]; return [a, b]
P(2499, "minimumTotalCost", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` have the same length `n`. In one operation you swap the values at any two indices `i` and `j` of `nums1`; it costs `i + j` (0-indexed). Return the minimum total cost to reach a state where `nums1[i] != nums2[i]` for every index `i`, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums1[i], nums2[i] ≤ n.""", minimumTotalCost,
 [[[1, 2, 3, 4, 5], [1, 2, 3, 4, 5]], [[2, 2, 2, 1, 3], [1, 2, 2, 3, 3]], [[1, 2, 2], [1, 2, 2]], [[1], [2]], [[1], [1]]]
 + [mtcCase(ri(2, 40), ri(1, 5)) for _ in range(4)] + [mtcCase(2000, 3), mtcCase(2000, 2000)])

# ---------------- 2541 ----------------
def minOperations(nums1, nums2, k):
    if k == 0: return 0 if nums1 == nums2 else -1
    pos = neg = 0
    for a, b in zip(nums1, nums2):
        d = a - b
        if d % k: return -1
        if d > 0: pos += d // k
        else: neg -= d // k
    return pos if pos == neg else -1
def mo_b(nums1, nums2, k):
    st, goal = tuple(nums1), tuple(nums2)
    if k == 0: return 0 if st == goal else -1
    lo, hi = min(nums1 + nums2), max(nums1 + nums2)
    seen = {st}; q = deque([(st, 0)])
    while q:
        a, d = q.popleft()
        if a == goal: return d
        for i in range(len(a)):
            for j in range(len(a)):
                if i != j and a[i] + k <= hi and a[j] - k >= lo:
                    b = list(a); b[i] += k; b[j] -= k; b = tuple(b)
                    if b not in seen: seen.add(b); q.append((b, d + 1))
    return -1
def moCase(n, hi, k, good):
    a = arr(n, 0, hi)
    if not good or k == 0: return [a, [x if R.random() < .5 else ri(0, hi) for x in a] if R.random() < .5 else a[:], k]
    b = a[:]
    for _ in range(ri(0, 3 * n)):
        i, j = ri(0, n - 1), ri(0, n - 1)
        if i != j and b[j] >= k: b[i] += k; b[j] -= k
    return [a, b, k]
check(minOperations, mo_b, lambda: moCase(ri(1, 4), 8, ri(0, 3), R.random() < .7))
P(2541, "minOperations", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number",
"""`nums1` and `nums2` have the same length. In one operation you choose indices `i` and `j` and set `nums1[i] += k` and `nums1[j] -= k`. Return the minimum number of operations that make `nums1` equal to `nums2` (equal at every index), or -1 if it cannot be done.

Constraints: 2 ≤ n ≤ 2000, 0 ≤ nums1[i], nums2[i] ≤ 10⁹, 0 ≤ k ≤ 10⁵.""", minOperations,
 [[[4, 3, 1, 4], [1, 3, 7, 1], 3], [[3, 8, 5, 2], [2, 4, 1, 6], 1], [[5, 5], [5, 5], 0], [[1, 2], [2, 1], 0], [[1, 2], [2, 1], 2]]
 + [moCase(ri(2, 30), 50, ri(0, 4), R.random() < .7) for _ in range(4)] + [moCase(700, 10**9, 7, True), moCase(700, 10**9, 100000, True)])

# ---------------- 2548 ----------------
def maxPrice(items, capacity):
    if sum(w for _, w in items) < capacity: return -1
    tot = 0.0
    for p, w in sorted(items, key=lambda t: t[0] / t[1], reverse=True):
        take = min(w, capacity); tot += p * take / w; capacity -= take
        if capacity == 0: break
    return round(tot, 9)
assert maxPrice([[50, 1], [10, 8]], 5) == 55.0
assert maxPrice([[100, 30]], 50) == -1
assert maxPrice([[10, 4], [6, 2]], 4) == 11.0
assert maxPrice([[1, 3]], 1) == round(1 / 3, 9)
P(2548, "maxPrice", [["items", "number[][]"], ["capacity", "number"]], "number",
"""Each item is `[price, weight]`. An item may be cut into two parts with weights `weight·r` and `weight·(1 - r)` for any real `0 < r < 1`, and the parts get prices `price·r` and `price·(1 - r)`; parts can be cut again. Fill a bag so that the total weight inside is exactly `capacity`, using each item (or pieces of it) at most once overall. Return the maximum total price in the bag, or -1 if the bag cannot be filled exactly. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ items.length ≤ 2000, 1 ≤ price, weight ≤ 10⁴, 1 ≤ capacity ≤ 10⁹.""", maxPrice,
 [[[[50, 1], [10, 8]], 5], [[[100, 30]], 50], [[[10, 4], [6, 2]], 4], [[[1, 3]], 1]]
 + [[[arr(2, 1, 100) for _ in range(ri(1, 30))], ri(1, 600)] for _ in range(4)] + [[[arr(2, 1, 10**4) for _ in range(2000)], ri(10**6, 2 * 10**7)]], cmp="float")

# ---------------- 2561 ----------------
def minCost2561(basket1, basket2):
    c = Counter(basket1) + Counter(basket2)
    if any(v % 2 for v in c.values()): return -1
    c1 = Counter(basket1); ex = []
    for v, t in c.items():
        d = c1[v] - t // 2
        ex += [v] * abs(d)
    ex.sort(); m = min(c)
    return sum(min(x, 2 * m) for x in ex[:len(ex) // 2])
def mc2561_b(basket1, basket2):
    st = (tuple(sorted(basket1)), tuple(sorted(basket2))); dist = {st: 0}; pq = [(0, st)]
    while pq:
        d, (a, b) = heapq.heappop(pq)
        if d > dist[(a, b)]: continue
        if a == b: return d
        for i in range(len(a)):
            for j in range(len(b)):
                na = list(a); nb = list(b); na[i], nb[j] = nb[j], na[i]
                s = (tuple(sorted(na)), tuple(sorted(nb))); nd = d + min(a[i], b[j])
                if nd < dist.get(s, 1 << 60): dist[s] = nd; heapq.heappush(pq, (nd, s))
    return -1
def mcCase(n, hi, good):
    if not good: return [arr(n, 1, hi), arr(n, 1, hi)]
    pool = arr(n, 1, hi) * 2; R.shuffle(pool); return [pool[:n], pool[n:]]
check(minCost2561, mc2561_b, lambda: mcCase(ri(1, 4), 6, R.random() < .7), n=150)
P(2561, "minCost", [["basket1", "number[]"], ["basket2", "number[]"]], "number",
"""Two baskets hold `n` fruits each; `basket1[i]` and `basket2[i]` are fruit costs. Any number of times, you may swap fruit `i` of the first basket with fruit `j` of the second basket, paying `min(basket1[i], basket2[j])`. Two baskets are equal when sorting both by cost gives the same array. Return the minimum total cost to make the baskets equal, or -1 if that is impossible.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ basket1[i], basket2[i] ≤ 10⁹.""", minCost2561,
 [[[4, 2, 2, 2], [1, 4, 1, 2]], [[2, 3, 4, 1], [3, 2, 5, 1]], [[1], [1]], [[5, 5], [9, 9]], [[1, 8, 8], [1, 20, 20]]]
 + [mcCase(ri(1, 30), 10, R.random() < .8) for _ in range(4)] + [mcCase(1200, 10**9, True), mcCase(2000, 50, True)])

dump(__file__)

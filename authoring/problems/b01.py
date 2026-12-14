from pk import *
from fractions import Fraction

# ---------------- 45 Jump Game II ----------------
def jump2(nums):
    n = len(nums); jumps = end = far = 0
    for i in range(n - 1):
        far = max(far, i + nums[i])
        if i == end: jumps += 1; end = far
    return jumps
def jump2_b(nums):
    n = len(nums); d = [0] + [10**9] * (n - 1)
    for i in range(n):
        for j in range(i + 1, min(n, i + nums[i] + 1)): d[j] = min(d[j], d[i] + 1)
    return d[-1]
check(jump2, jump2_b, lambda: [arr(ri(1, 10), 1, 4)])
P(45, "jump", [["nums", "number[]"]], "number",
"""You start at index 0 of `nums`. From index `i` you may jump forward by any distance from 1 up to `nums[i]`. The last index is guaranteed to be reachable. Return the fewest jumps needed to reach it.

Constraints: 1 ≤ nums.length ≤ 5000, 0 ≤ nums[i] ≤ 1000, the last index is reachable.""", jump2,
 [[[2, 3, 1, 1, 4]], [[1, 1, 1, 1]], [[0]], [[5, 0, 0, 0, 0, 0]], [[1000, 1]], [[1, 2]]] +
 [[arr(ri(1, 500), 1, 6)] for _ in range(4)] + [[arr(5000, 1, 3)]])

# ---------------- 403 Frog Jump ----------------
def frog(stones):
    S = {s: set() for s in stones}; S[stones[0]].add(0)
    for s in stones:
        for k in S[s]:
            for st in (k - 1, k, k + 1):
                if st > 0 and s + st in S: S[s + st].add(st)
    return bool(S[stones[-1]])
def frog_b(stones):
    st = set(stones)
    @lru_cache(None)
    def go(p, k):
        if p == stones[-1]: return True
        return any(s > 0 and p + s in st and go(p + s, s) for s in (k - 1, k, k + 1))
    return go(0, 0)
def mkstones(n, maxgap):
    a = [0];
    for _ in range(n - 1): a.append(a[-1] + ri(1, maxgap))
    return a
check(frog, frog_b, lambda: [mkstones(ri(2, 9), 3)])
P(403, "canCross", [["stones", "number[]"]], "boolean",
"""A frog crosses a river on stones. `stones` lists the stone positions in strictly increasing order, and the first stone is at position 0, where the frog starts. Its first jump must be exactly 1 unit. After a jump of `k` units, its next jump must be `k − 1`, `k` or `k + 1` units, always forward, and it must land on a stone. Return whether the frog can reach the last stone.

Constraints: 2 ≤ stones.length ≤ 1500, stones[0] = 0, positions are strictly increasing and at most 10⁶.""", frog,
 [[[0, 1, 3, 5, 6, 8, 12, 17]], [[0, 1, 2, 3, 4, 8, 9, 11]], [[0, 2]], [[0, 1]], [[0, 1, 3, 6, 10, 15, 21, 28]],
  [list(range(1500))], [[0, 1, 3, 6, 10, 15, 16, 21]]] +
 [[mkstones(ri(5, 400), 3)] for _ in range(4)] + [[mkstones(1500, 2)]])

# ---------------- 509 Fibonacci ----------------
def fib(n):
    a, b = 0, 1
    for _ in range(n): a, b = b, a + b
    return a
assert [fib(i) for i in range(8)] == [0, 1, 1, 2, 3, 5, 8, 13]
P(509, "fib", [["n", "number"]], "number",
"""The Fibonacci numbers are defined by `F(0) = 0`, `F(1) = 1` and `F(n) = F(n − 1) + F(n − 2)` for `n ≥ 2`. Return `F(n)`.

Constraints: 0 ≤ n ≤ 30.""", fib, [[2], [5], [0], [1], [3], [10], [20], [29], [30]])

# ---------------- 651 4 Keys Keyboard ----------------
def keys4(n):
    d = [0] * (n + 1)
    for i in range(1, n + 1):
        d[i] = d[i - 1] + 1
        for j in range(1, i - 2): d[i] = max(d[i], d[j] * (i - j - 1))
    return d[n]
def keys4_b(n):
    st = {(0, 0, 0)}  # (screen, selected, buffer)
    for _ in range(n):
        nx = set()
        for s, sel, b in st:
            nx.add((s + 1, 0, b)); nx.add((s, s, b)); nx.add((s, sel, sel)); nx.add((s + b, 0, b))
        st = nx
    return max(s for s, _, _ in st)
for n in range(1, 13): assert keys4(n) == keys4_b(n)
P(651, "maxA", [["n", "number"]], "number",
"""A special keyboard has four keys: one types the letter `A` on screen; one selects everything on screen; one copies the selection to the buffer; one pastes the buffer after what is on screen. You may press keys exactly `n` times in total (pressing fewer is never worse than pressing an A). Return the largest number of `A`s that can be on screen.

Constraints: 1 ≤ n ≤ 50.""", keys4, [[3], [7], [1], [2], [6], [9], [11], [20], [35], [50]])

# ---------------- 656 Coin Path ----------------
def coinpath(coins, maxJump):
    n = len(coins); INF = float("inf"); d = [INF] * n; nxt = [-1] * n
    if coins[-1] != -1: d[-1] = coins[-1]
    for i in range(n - 2, -1, -1):
        if coins[i] == -1: continue
        for j in range(i + 1, min(n, i + maxJump + 1)):
            if d[j] + coins[i] < d[i]: d[i] = d[j] + coins[i]; nxt[i] = j
    if d[0] == INF: return []
    out = []; i = 0
    while i != -1: out.append(i + 1); i = nxt[i]
    return out
def coinpath_b(coins, maxJump):
    n = len(coins); best = None
    def go(i, path, c):
        nonlocal best
        if i == n - 1:
            cand = (c, path[:])
            if best is None or cand < best: best = cand
            return
        for j in range(i + 1, min(n, i + maxJump + 1)):
            if coins[j] != -1: path.append(j + 1); go(j, path, c + coins[j]); path.pop()
    if coins[0] != -1: go(0, [1], coins[0])
    return best[1] if best else []
def mkcoins(n, p):
    a = [-1 if R.random() < p else ri(0, 5) for _ in range(n)]; a[0] = ri(0, 5); return a
check(coinpath, coinpath_b, lambda: [mkcoins(ri(1, 9), .3), ri(1, 4)], 400)
P(656, "cheapestJump", [["coins", "number[]"], ["maxJump", "number"]], "number[]",
"""Positions are numbered 1 to `n`, and position `i` holds the value `coins[i − 1]`. A value of −1 means the position cannot be stepped on. You start on position 1 and want to reach position `n`. From position `i` you may jump to any position `i + k` with `1 ≤ k ≤ maxJump` that exists and is not −1. Stepping on a position (including the first and the last) costs its value.

Return the list of positions visited on a cheapest route, from 1 to `n`. If several routes are equally cheap, return the lexicographically smallest list. If `n` cannot be reached, return an empty list.

Constraints: 1 ≤ coins.length ≤ 1000, −1 ≤ coins[i] ≤ 100, coins[0] ≠ −1, 1 ≤ maxJump ≤ 100.""", coinpath,
 [[[1, 2, 4, -1, 2], 2], [[1, 2, 4, -1, 2], 1], [[0, 0, 0, 0], 3], [[5], 1], [[3, -1, -1, 4], 2], [[0, 1, 0, 1, 0], 2]] +
 [[mkcoins(ri(5, 300), .2), ri(1, 6)] for _ in range(4)] + [[mkcoins(1000, .1), 100], [[ri(0, 2) for _ in range(1000)], 100]])

# ---------------- 740 Delete and Earn ----------------
def dearn(nums):
    c = Counter(nums); a = b = 0; prev = None
    for v in sorted(c):
        g = v * c[v]
        if prev is not None and prev == v - 1: a, b = b, max(b, a + g)
        else: a, b = b, b + g
        prev = v
    return b
def dearn_b(nums):
    @lru_cache(None)
    def go(t):
        if not t: return 0
        best = 0
        for i, x in enumerate(t):
            if i and t[i - 1] == x: continue
            r = list(t); r.pop(i)
            best = max(best, x + go(tuple(y for y in r if y != x - 1 and y != x + 1)))
        return best
    return go(tuple(sorted(nums)))
check(dearn, dearn_b, lambda: [arr(ri(1, 8), 1, 6)])
P(740, "deleteAndEarn", [["nums", "number[]"]], "number",
"""Repeat the following as often as you like: pick any element `x` of `nums`, earn `x` points, delete that one element, and also delete every element equal to `x − 1` or `x + 1`. Return the most points you can earn.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁴.""", dearn,
 [[[3, 4, 2]], [[2, 2, 3, 3, 3, 4]], [[7]], [[1, 1, 1, 1]], [[1, 2, 3, 4, 5, 6]], [[10, 1, 10]]] +
 [[arr(ri(1, 500), 1, 20)] for _ in range(3)] + [[arr(3000, 1, 10000)], [arr(4000, 1, 50)]])

# ---------------- 818 Race Car ----------------
def racecar(target):
    d = [0] * (target + 1)
    for t in range(1, target + 1):
        n = t.bit_length()
        if (1 << n) - 1 == t: d[t] = n; continue
        best = n + 1 + d[(1 << n) - 1 - t]
        for m in range(n - 1):
            best = min(best, n - 1 + 2 + m + d[t - ((1 << (n - 1)) - 1) + ((1 << m) - 1)])
        d[t] = best
    return d[target]
def racecar_b(target):
    lim = 4 * target + 10; seen = {(0, 1)}; q = deque([(0, 1, 0)])
    while q:
        p, s, k = q.popleft()
        if p == target: return k
        for np_, ns in ((p + s, 2 * s), (p, -1 if s > 0 else 1)):
            if abs(np_) <= lim and (np_, ns) not in seen: seen.add((np_, ns)); q.append((np_, ns, k + 1))
for t in range(1, 120): assert racecar(t) == racecar_b(t), t
P(818, "racecar", [["target", "number"]], "number",
"""A car starts at position 0 with speed +1 on an infinite number line (negative positions allowed). It obeys two instructions:

`A` (accelerate): position += speed, then speed *= 2.

`R` (reverse): if speed is positive, speed becomes −1; otherwise speed becomes +1. Position does not change.

Return the length of the shortest instruction sequence that brings the car to position `target`.

Constraints: 1 ≤ target ≤ 10⁴.""", racecar, [[3], [6], [1], [2], [4], [5], [7], [100], [1000], [5478], [10000]])

# ---------------- 871 Refueling ----------------
def refuel(target, startFuel, stations):
    h = []; fuel = startFuel; stops = 0; i = 0; n = len(stations)
    while fuel < target:
        while i < n and stations[i][0] <= fuel: heapq.heappush(h, -stations[i][1]); i += 1
        if not h: return -1
        fuel -= heapq.heappop(h); stops += 1
    return stops
def refuel_b(target, startFuel, stations):
    n = len(stations); best = -1
    for mask in range(1 << n):
        fuel = startFuel; ok = True
        for i in range(n):
            if fuel >= target: break
            if stations[i][0] > fuel: ok = False; break
            if mask >> i & 1: fuel += stations[i][1]
        if ok and fuel >= target:
            k = bin(mask).count("1")
            if best == -1 or k < best: best = k
    return best
def mkst(n, tgt, fmax):
    ps = sorted(R.sample(range(1, tgt), min(n, tgt - 1))); return [[p, ri(1, fmax)] for p in ps]
def g871():
    t = ri(2, 40); return [t, ri(1, t), mkst(ri(0, 7), t, 15)]
check(refuel, refuel_b, g871, 400)
P(871, "minRefuelStops", [["target", "number"], ["startFuel", "number"], ["stations", "number[][]"]], "number",
"""A car drives east from position 0 toward position `target`. It burns one liter of fuel per mile and starts with `startFuel` liters in a tank of unlimited size. `stations[i] = [position, fuel]` describes a gas station at that position (strictly increasing, all between 0 and `target`) where the car may stop and take all of that station's fuel. The car may reach a station or the target with exactly 0 fuel left. Return the fewest stops needed to reach `target`, or −1 if it cannot be reached.

Constraints: 1 ≤ target, startFuel ≤ 10⁹, 0 ≤ stations.length ≤ 500, 0 < position < target, 1 ≤ fuel ≤ 10⁹.""", refuel,
 [[1, 1, []], [100, 1, [[10, 100]]], [100, 10, [[10, 60], [20, 30], [30, 30], [60, 40]]], [50, 50, [[25, 10]]],
  [100, 25, [[25, 25], [50, 25], [75, 24]]], [10**9, 10**9 - 1, [[10**9 - 1, 1]]]] +
 [g871() for _ in range(3)] + [[10**6, ri(1000, 5000), mkst(500, 10**6, 6000)] for _ in range(2)] +
 [[10**9, 10**7, mkst(500, 10**9, 10**7)]])

# ---------------- 975 Odd Even Jump ----------------
def oddeven(a):
    n = len(a)
    def nexts(order):
        res = [None] * n; st = []
        for i in order:
            while st and st[-1] < i: res[st.pop()] = i
            st.append(i)
        return res
    up = nexts(sorted(range(n), key=lambda i: (a[i], i)))
    dn = nexts(sorted(range(n), key=lambda i: (-a[i], i)))
    odd = [False] * n; even = [False] * n; odd[-1] = even[-1] = True
    for i in range(n - 2, -1, -1):
        if up[i] is not None: odd[i] = even[up[i]]
        if dn[i] is not None: even[i] = odd[dn[i]]
    return sum(odd)
def oddeven_b(a):
    n = len(a); cnt = 0
    for s in range(n):
        i = s; k = 1
        while i is not None and i != n - 1:
            if k % 2: c = [j for j in range(i + 1, n) if a[j] >= a[i]]; i = min(c, key=lambda j: (a[j], j)) if c else None
            else: c = [j for j in range(i + 1, n) if a[j] <= a[i]]; i = min(c, key=lambda j: (-a[j], j)) if c else None
            k += 1
        cnt += i == n - 1
    return cnt
check(oddeven, oddeven_b, lambda: [arr(ri(1, 9), 0, 5)], 400)
P(975, "oddEvenJumps", [["arr", "number[]"]], "number",
"""From a starting index you make jumps numbered 1, 2, 3, … and every jump goes to a later index.

On an odd-numbered jump from `i`, go to the index `j > i` whose value `arr[j]` is the smallest value with `arr[j] ≥ arr[i]`; if several indices share that value, take the smallest such `j`.

On an even-numbered jump from `i`, go to the index `j > i` whose value `arr[j]` is the largest value with `arr[j] ≤ arr[i]`; ties again go to the smallest `j`.

If no such `j` exists, you are stuck. A starting index is good if you can reach the last index from it (the last index itself is good with zero jumps). Return the number of good starting indices.

Constraints: 1 ≤ arr.length ≤ 4000, 0 ≤ arr[i] < 10⁵.""", oddeven,
 [[[10, 13, 12, 14, 15]], [[2, 3, 1, 1, 4]], [[5, 1, 3, 4, 2]], [[1]], [[7, 7, 7, 7]], [[5, 4, 3, 2, 1]]] +
 [[arr(ri(1, 300), 0, 20)] for _ in range(3)] + [[arr(4000, 0, 99999)], [arr(4000, 0, 30)]])

# ---------------- 983 Tickets ----------------
def tickets(days, costs):
    ds = set(days); d = [0] * 366
    for x in range(1, 366):
        if x not in ds: d[x] = d[x - 1]; continue
        d[x] = min(d[x - 1] + costs[0], d[max(0, x - 7)] + costs[1], d[max(0, x - 30)] + costs[2])
    return d[365]
def tickets_b(days, costs):
    @lru_cache(None)
    def go(i):
        if i == len(days): return 0
        best = 10**9
        for c, L in zip(costs, (1, 7, 30)):
            j = i
            while j < len(days) and days[j] < days[i] + L: j += 1
            best = min(best, c + go(j))
        return best
    return go(0)
def mkdays(k): return sorted(R.sample(range(1, 366), k))
check(tickets, tickets_b, lambda: [mkdays(ri(1, 15)), arr(3, 1, 30)])
P(983, "mincostTickets", [["days", "number[]"], ["costs", "number[]"]], "number",
"""You will travel on the days of the year listed in `days` (strictly increasing, from 1 to 365). Passes come in three kinds: a 1-day pass for `costs[0]`, a 7-day pass for `costs[1]` and a 30-day pass for `costs[2]`. A pass bought for day `d` covers `d` and the following days up to its length (a 7-day pass covers `d` through `d + 6`). Return the least total cost to cover every travel day.

Constraints: 1 ≤ days.length ≤ 365, 1 ≤ days[i] ≤ 365, costs.length = 3, 1 ≤ costs[i] ≤ 1000.""", tickets,
 [[[1, 4, 6, 7, 8, 20], [2, 7, 15]], [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 30, 31], [2, 7, 15]], [[100], [5, 3, 20]], [[1, 365], [10, 1, 1]],
  [list(range(1, 366)), [1, 100, 1000]], [list(range(1, 366)), [3, 10, 25]]] +
 [[mkdays(ri(1, 365)), arr(3, 1, 1000)] for _ in range(5)])

# ---------------- 1137 Tribonacci ----------------
def trib(n):
    a, b, c = 0, 1, 1
    for _ in range(n): a, b, c = b, c, a + b + c
    return a
assert [trib(i) for i in range(6)] == [0, 1, 1, 2, 4, 7]
P(1137, "tribonacci", [["n", "number"]], "number",
"""The Tribonacci sequence is `T(0) = 0`, `T(1) = 1`, `T(2) = 1`, and `T(n) = T(n − 1) + T(n − 2) + T(n − 3)` for `n ≥ 3`. Return `T(n)`.

Constraints: 0 ≤ n ≤ 37.""", trib, [[4], [10], [0], [1], [2], [3], [25], [36], [37]])

# ---------------- 1340 Jump Game V ----------------
def jump5(a, d):
    n = len(a); best = [1] * n
    for i in sorted(range(n), key=lambda i: a[i]):
        for step in (1, -1):
            j = i + step
            while 0 <= j < n and abs(j - i) <= d and a[j] < a[i]:
                best[i] = max(best[i], best[j] + 1); j += step
    return max(best)
def jump5_b(a, d):
    n = len(a)
    def go(i):
        r = 1
        for j in range(max(0, i - d), min(n, i + d + 1)):
            if j != i and all(a[k] < a[i] for k in range(min(i, j) + 1, max(i, j) + 1) if k != i) and a[j] < a[i]:
                r = max(r, 1 + go(j))
        return r
    return max(go(i) for i in range(n))
check(jump5, jump5_b, lambda: [arr(ri(1, 8), 1, 6), ri(1, 8)])
P(1340, "maxJumps", [["arr", "number[]"], ["d", "number"]], "number",
"""From index `i` you may jump to index `j` when `1 ≤ |i − j| ≤ d`, `j` is inside the array, `arr[j] < arr[i]`, and every index strictly between `i` and `j` also has a value smaller than `arr[i]`. You may start anywhere. Return the largest number of indices you can visit (counting the start) on one route.

Constraints: 1 ≤ arr.length ≤ 1000, 1 ≤ arr[i] ≤ 10⁵, 1 ≤ d ≤ arr.length.""", jump5,
 [[[6, 4, 14, 6, 8, 13, 9, 7, 10, 6, 12], 2], [[3, 3, 3, 3], 3], [[7, 6, 5, 4, 3, 2, 1], 1], [[5], 1], [[1, 2, 3, 4], 4], [[2, 1, 2, 1, 2], 4]] +
 [[arr(n, 1, 50), ri(1, n)] for n in (20, 100, 300)] + [[arr(1000, 1, 10**5), 1000], [list(range(1000, 0, -1)), 1000], [arr(1000, 1, 100000), 40]])

# ---------------- 1388 Pizza 3n slices ----------------
def pizza(s):
    k = len(s) // 3
    def lin(a):
        m = len(a); d = [[0] * (k + 1) for _ in range(m + 2)]
        NEG = -10**18
        for c in range(1, k + 1): d[0][c] = d[1][c] = NEG
        for i in range(m):
            for c in range(1, k + 1):
                d[i + 2][c] = max(d[i + 1][c], d[i][c - 1] + a[i])
        return d[m + 1][k]
    return max(lin(s[1:]), lin(s[:-1]))
def pizza_b(s):
    @lru_cache(None)
    def go(t):
        if not t: return 0
        m = len(t); best = 0
        for i in range(m):
            rm = {(i - 1) % m, i, (i + 1) % m}
            best = max(best, t[i] + go(tuple(t[j] for j in range(m) if j not in rm)))
        return best
    return go(tuple(s))
check(pizza, pizza_b, lambda: [arr(3 * ri(1, 4), 1, 9)], 150)
P(1388, "maxSizeSlices", [["slices", "number[]"]], "number",
"""A circular pizza is cut into `3n` slices whose sizes, going around the circle, are `slices`. You and two friends take turns as follows until no slice remains: you take any remaining slice, then one friend takes the remaining slice immediately counterclockwise of yours and the other takes the remaining slice immediately clockwise of yours. Return the largest total size you can collect.

Constraints: 3 ≤ slices.length ≤ 500, slices.length is a multiple of 3, 1 ≤ slices[i] ≤ 1000.""", pizza,
 [[[1, 2, 3, 4, 5, 6]], [[8, 9, 8, 6, 1, 1]], [[4, 1, 2]], [[5, 5, 5]], [[9, 1, 1, 9, 1, 1, 9, 1, 1]]] +
 [[arr(3 * ri(2, 40), 1, 1000)] for _ in range(4)] + [[arr(498, 1, 1000)], [arr(300, 1, 5)]])

# ---------------- 1537 Max Score ----------------
def maxsum2(a, b):
    i = j = 0; s1 = s2 = 0
    while i < len(a) or j < len(b):
        if j == len(b) or (i < len(a) and a[i] < b[j]): s1 += a[i]; i += 1
        elif i == len(a) or b[j] < a[i]: s2 += b[j]; j += 1
        else: s1 = s2 = max(s1, s2) + a[i]; i += 1; j += 1
    return max(s1, s2) % MOD
def maxsum2_b(a, b):
    A = {v: i for i, v in enumerate(a)}; B = {v: i for i, v in enumerate(b)}; best = 0
    def go(arrs, i, s):
        nonlocal best
        x = arrs[i]; s += x
        cur, other = (a, b) if arrs is a else (b, a)
        idx = {id(a): A, id(b): B}
        res = [s]
        if i + 1 < len(cur): go(cur, i + 1, s)
        else: best = max(best, s)
        oi = idx[id(other)]
        if x in oi and oi[x] + 1 < len(other): go(other, oi[x] + 1, s)
        elif x in oi: best = max(best, s)
    go(a, 0, 0); go(b, 0, 0)
    return best % MOD
def g1537():
    pool = R.sample(range(1, 15), ri(2, 12)); k = len(pool)
    x = sorted(R.sample(pool, ri(1, k))); y = sorted(R.sample(pool, ri(1, k))); return [x, y]
check(maxsum2, maxsum2_b, g1537, 400)
def big1537(n, hi, share):
    pool = R.sample(range(1, hi), 2 * n); common = set(R.sample(pool, int(share * n)))
    rest = [v for v in pool if v not in common]
    x = sorted(list(common) + rest[: n - len(common)]); y = sorted(list(common) + rest[n - len(common): 2 * n - 2 * len(common)])
    return [x, y]
P(1537, "maxSum", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` are each sorted in strictly increasing order. A route starts at index 0 of either array and walks left to right through it. Whenever the route stands on a value that appears in both arrays, it may switch to the other array at that same value and continue walking right from there (the shared value is counted once). The route ends when it walks off the end of the array it is in. Its score is the sum of the distinct values it visited.

Return the largest possible score, modulo 10⁹ + 7 (take the maximum first, then the remainder).

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁷.""", maxsum2,
 [[[2, 4, 5, 8, 10], [4, 6, 8, 9]], [[1, 3, 5, 7, 9], [3, 5, 100]], [[1, 2, 3], [4, 5, 6]], [[7], [7]], [[1, 4, 9], [9]]] +
 [g1537() for _ in range(3)] + [big1537(1000, 10**7, .3), big1537(400, 3000, .5)])

# ---------------- 1696 Jump Game VI ----------------
def jump6(nums, k):
    n = len(nums); d = [0] * n; d[0] = nums[0]; q = deque([0])
    for i in range(1, n):
        while q[0] < i - k: q.popleft()
        d[i] = nums[i] + d[q[0]]
        while q and d[q[-1]] <= d[i]: q.pop()
        q.append(i)
    return d[-1]
def jump6_b(nums, k):
    n = len(nums); d = [nums[0]] + [None] * (n - 1)
    for i in range(1, n): d[i] = nums[i] + max(d[max(0, i - k):i])
    return d[-1]
check(jump6, jump6_b, lambda: [arr(ri(1, 10), -9, 9), ri(1, 5)])
P(1696, "maxResult", [["nums", "number[]"], ["k", "number"]], "number",
"""You start at index 0 of `nums` and must finish at the last index. From index `i` you may jump forward to any index from `i + 1` to `i + k` that lies inside the array. Your score is the sum of `nums[j]` over every index `j` you stand on, including the first and the last. Return the largest possible score.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ k ≤ 2500, −10⁴ ≤ nums[i] ≤ 10⁴.""", jump6,
 [[[1, -1, -2, 4, -7, 3], 2], [[10, -5, -2, 4, 0, 3], 3], [[1, -5, -20, 4, -1, 3, -6, -3], 2], [[5], 1], [[-1, -1, -1], 1], [[3, -9, -9, 2], 5]] +
 [[arr(ri(10, 500), -100, 100), ri(1, 20)] for _ in range(3)] + [[arr(2500, -10000, 10000), 100], [arr(2500, -500, 50), 2500]])

# ---------------- 1824 Minimum Sideway Jumps ----------------
def sideway(ob):
    INF = 10**9; d = [1, 0, 1]
    for x in ob[1:]:
        if x: d[x - 1] = INF
        m = min(d)
        for l in range(3):
            if l != x - 1: d[l] = min(d[l], m + 1)
    return min(d)
def sideway_b(ob):
    n = len(ob) - 1; dist = {(0, 1): 0}; h = [(0, 0, 1)]
    while h:
        c, p, l = heapq.heappop(h)
        if c > dist[(p, l)]: continue
        if p == n: return c
        moves = []
        if ob[p + 1] != l + 1: moves.append((c, p + 1, l))
        for l2 in range(3):
            if l2 != l and ob[p] != l2 + 1: moves.append((c + 1, p, l2))
        for c2, p2, l2 in moves:
            if c2 < dist.get((p2, l2), 10**9): dist[(p2, l2)] = c2; heapq.heappush(h, (c2, p2, l2))
def mkob(n, p=.6):
    return [0] + [ri(1, 3) if R.random() < p else 0 for _ in range(n - 1)] + [0]
check(sideway, sideway_b, lambda: [mkob(ri(1, 10))], 400)
P(1824, "minSideJumps", [["obstacles", "number[]"]], "number",
"""A road has three lanes, numbered 1 to 3, and points 0 to `n`. `obstacles[i]` is the lane blocked at point `i`, or 0 if no lane is blocked there; at most one lane is blocked at each point, and points 0 and `n` are always clear. A frog starts at point 0 in lane 2 and wants to reach point `n` in any lane. It may move from point `i` to point `i + 1` in the same lane if that lane is clear at `i + 1`, or, staying at point `i`, jump sideways to any other lane that is clear at `i`. Return the fewest sideways jumps needed.

Constraints: `obstacles.length = n + 1`, 1 ≤ n ≤ 5000, 0 ≤ obstacles[i] ≤ 3, obstacles[0] = obstacles[n] = 0.""", sideway,
 [[[0, 1, 2, 3, 0]], [[0, 1, 1, 3, 3, 0]], [[0, 2, 1, 0, 3, 0]], [[0, 0]], [[0, 2, 0]], [[0, 0, 0, 0, 0]]] +
 [[mkob(ri(5, 300))] for _ in range(3)] + [[mkob(5000, .7)], [mkob(5000, .3)]])

# ---------------- 1871 Jump Game VII ----------------
def jump7(s, lo, hi):
    n = len(s); ok = [False] * n; ok[0] = True; pre = [0] * (n + 1); pre[1] = 1
    for i in range(1, n):
        if s[i] == "0":
            l, r = i - hi, i - lo
            if r >= 0: ok[i] = pre[r + 1] - pre[max(0, l)] > 0
        pre[i + 1] = pre[i] + ok[i]
    return ok[-1]
def jump7_b(s, lo, hi):
    n = len(s); ok = [False] * n; ok[0] = True
    for i in range(n):
        if ok[i]:
            for j in range(i + lo, min(n - 1, i + hi) + 1):
                if s[j] == "0": ok[j] = True
    return ok[-1]
def g1871(n, p):
    s = "0" + "".join("1" if R.random() < p else "0" for _ in range(n - 1)); lo = ri(1, max(1, n - 1)); return [s, lo, ri(lo, max(lo, n - 1))]
check(jump7, jump7_b, lambda: g1871(ri(2, 12), .4), 400)
P(1871, "canReach", [["s", "string"], ["minJump", "number"], ["maxJump", "number"]], "boolean",
"""`s` is a string of `0`s and `1`s with `s[0] = '0'`. You start at index 0. From index `i` you may jump to index `j` if `i + minJump ≤ j ≤ min(i + maxJump, s.length − 1)` and `s[j] = '0'`. Return whether you can reach the last index.

Constraints: 2 ≤ s.length ≤ 1.5·10⁴, 1 ≤ minJump ≤ maxJump < s.length.""", jump7,
 [["011010", 2, 3], ["01101110", 2, 3], ["00", 1, 1], ["01", 1, 1], ["0000000", 3, 3], ["0001000", 2, 2]] +
 [g1871(ri(10, 300), .4) for _ in range(3)] +
 [["0" + "".join("1" if R.random() < .3 else "0" for _ in range(14999)), 5, 9], ["0" + "1" * 7498 + "0" * 7500 + "0", 3, 7499]])

# ---------------- 1883 Minimum Skips ----------------
def minskips(dist, speed, hours):
    n = len(dist); INF = float("inf"); d = [0] + [INF] * n
    for i, x in enumerate(dist):
        nd = [INF] * (n + 1)
        for k in range(i + 1):
            if d[k] == INF: continue
            t = d[k] + x
            r = t if i == n - 1 else -(-t // speed) * speed
            nd[k] = min(nd[k], r)
            if k + 1 <= n: nd[k + 1] = min(nd[k + 1], t)
        d = nd
    for k in range(n + 1):
        if d[k] <= hours * speed: return k
    return -1
def minskips_b(dist, speed, hours):
    n = len(dist); best = -1
    for mask in range(1 << max(0, n - 1)):
        t = Fraction(0)
        for i, x in enumerate(dist):
            t += Fraction(x, speed)
            if i < n - 1 and not (mask >> i & 1): t = Fraction(math.ceil(t))
        if t <= hours:
            k = bin(mask).count("1")
            if best == -1 or k < best: best = k
    return best
check(minskips, minskips_b, lambda: [arr(ri(1, 8), 1, 9), ri(1, 6), ri(1, 15)], 400)
P(1883, "minSkips", [["dist", "number[]"], ["speed", "number"], ["hoursBefore", "number"]], "number",
"""You drive along `n` roads in order; road `i` is `dist[i]` km long and you always drive at `speed` km/h. After finishing each road except the last, you must rest until the next whole hour (if you finish exactly on a whole hour, there is no wait). You may skip some of these rests, continuing immediately. You must arrive within `hoursBefore` hours of starting. Return the fewest rests you must skip, or −1 if it is impossible.

Constraints: 1 ≤ n ≤ 600, 1 ≤ dist[i] ≤ 10⁵, 1 ≤ speed ≤ 10⁶, 1 ≤ hoursBefore ≤ 10⁷.""", minskips,
 [[[1, 3, 2], 4, 2], [[7, 3, 5, 5], 2, 10], [[7, 3, 5, 5], 1, 10], [[5], 5, 1], [[1, 1, 1, 1], 3, 4], [[2, 2, 2], 3, 3]] +
 [[arr(ri(5, 60), 1, 100), ri(1, 50), ri(5, 200)] for _ in range(3)] +
 [[arr(600, 1, 10**5), 10**5, 400], [arr(600, 1, 1000), 997, 450], [arr(600, 1, 10**5), 10**6, 1]])

# ---------------- 1997 First Day All Rooms ----------------
def firstday(nv):
    n = len(nv); d = [0] * n
    for i in range(n - 1): d[i + 1] = (2 * d[i] - d[nv[i]] + 2) % MOD
    return d[-1]
def firstday_b(nv):
    n = len(nv); cnt = [0] * n; seen = 0; i = 0; day = 0
    while True:
        cnt[i] += 1
        if cnt[i] == 1: seen += 1
        if seen == n: return day % MOD
        i = nv[i] if cnt[i] % 2 else (i + 1) % n; day += 1
def mknv(n): return [ri(0, i) for i in range(n)]
check(firstday, firstday_b, lambda: [mknv(ri(2, 12))], 300)
P(1997, "firstDayBeenInAllRooms", [["nextVisit", "number[]"]], "number",
"""There are `n` rooms numbered 0 to `n − 1`, visited one per day starting from day 0. On day 0 you are in room 0. Each day, after visiting room `i`: if you have now visited room `i` an odd number of times in total, the next day you visit room `nextVisit[i]`; otherwise the next day you visit room `(i + 1) mod n`. Return the first day on which every room has been visited at least once, modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 3000, 0 ≤ nextVisit[i] ≤ i.""", firstday,
 [[[0, 0]], [[0, 0, 2]], [[0, 1, 2, 0]], [[0, 1]], [[0, 0, 0, 0, 0]]] +
 [[mknv(ri(5, 40))] for _ in range(3)] + [[mknv(3000)], [list(range(3000))], [[0] * 3000]])

# ---------------- 2140 Brainpower ----------------
def brain(q):
    n = len(q); d = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        p, b = q[i]; d[i] = max(d[i + 1], p + d[min(n, i + b + 1)])
    return d[0]
def brain_b(q):
    n = len(q); best = 0
    for mask in range(1 << n):
        last = -1; ok = True; s = 0
        for i in range(n):
            if mask >> i & 1:
                if i <= last: ok = False; break
                s += q[i][0]; last = i + q[i][1]
        if ok: best = max(best, s)
    return best
check(brain, brain_b, lambda: [[[ri(1, 9), ri(1, 4)] for _ in range(ri(1, 9))]])
P(2140, "mostPoints", [["questions", "number[][]"]], "number",
"""An exam has questions in order, `questions[i] = [points, brainpower]`. Go through them from first to last; for each one you either solve it, earning `points` but then being forced to skip the next `brainpower` questions, or you pass it and move to the next one. Return the most points you can earn.

Constraints: 1 ≤ questions.length ≤ 1500, 1 ≤ points, brainpower ≤ 10⁵.""", brain,
 [[[[3, 2], [4, 3], [4, 4], [2, 5]]], [[[1, 1], [2, 2], [3, 3], [4, 4], [5, 5]]], [[[7, 1]]], [[[1, 100], [1, 100], [5, 1]]]] +
 [[[[ri(1, 100), ri(1, 5)] for _ in range(ri(10, 300))]] for _ in range(3)] +
 [[[[ri(1, 10**5), ri(1, 10)] for _ in range(1500)]], [[[ri(1, 10**5), ri(1, 10**5)] for _ in range(1000)]]])

# ---------------- 2188 Min Time Race ----------------
def race(tires, change, laps):
    INF = float("inf"); best = [INF] * (laps + 1)
    for f, r in tires:
        t = tot = f; x = 1
        while x <= laps and t <= change + f:
            best[x] = min(best[x], tot); x += 1; t *= r; tot += t
    d = [INF] * (laps + 1); d[0] = 0
    for i in range(1, laps + 1):
        for j in range(1, i + 1):
            if best[j] == INF: break
            d[i] = min(d[i], d[i - j] + best[j] + change)
    return d[laps] - change
def race_b(tires, change, laps):
    @lru_cache(None)
    def go(left):
        if left == 0: return 0
        res = None
        for f, r in tires:
            for x in range(1, left + 1):
                c = sum(f * r ** e for e in range(x)) + (change if x < left else 0) + go(left - x)
                res = c if res is None else min(res, c)
        return res
    return go(laps)
check(race, race_b, lambda: [[[ri(1, 10), ri(2, 4)] for _ in range(ri(1, 3))], ri(1, 20), ri(1, 8)])
P(2188, "minimumFinishTime", [["tires", "number[][]"], ["changeTime", "number"], ["numLaps", "number"]], "number",
"""A race has `numLaps` laps. `tires[i] = [f, r]` describes a tire type you may use any number of times: a fresh tire of this type finishes its `x`-th consecutive lap in `f · r^(x−1)` seconds. You start on any fresh tire you choose. After any lap you may change to a fresh tire of any type (including the same type), which takes `changeTime` seconds. Return the minimum total time to finish the race.

Constraints: 1 ≤ tires.length ≤ 1000, 1 ≤ f ≤ 10⁵, 2 ≤ r ≤ 10⁵, 1 ≤ changeTime ≤ 10⁵, 1 ≤ numLaps ≤ 1000.""", race,
 [[[[2, 3], [3, 4]], 5, 4], [[[1, 10], [2, 2], [3, 4]], 6, 5], [[[5, 2]], 100, 1], [[[1, 2]], 1, 10], [[[100000, 100000]], 100000, 1000]] +
 [[[[ri(1, 20), ri(2, 5)] for _ in range(ri(1, 10))], ri(1, 50), ri(1, 60)] for _ in range(3)] +
 [[[[ri(1, 10**5), ri(2, 10**5)] for _ in range(1000)], ri(1, 10**5), 1000], [[[ri(1, 3), 2] for _ in range(500)], 10**5, 1000]])

# ---------------- 2209 Carpets ----------------
def carpets(floor, k, L):
    n = len(floor)
    if k * L >= n: return 0
    w = [0] * (n + 1)
    for i, c in enumerate(floor): w[i + 1] = w[i] + (c == "1")
    prev = w[:]  # 0 carpets
    for c in range(1, k + 1):
        cur = [0] * (n + 1)
        for i in range(1, n + 1):
            cur[i] = min(cur[i - 1] + (floor[i - 1] == "1"), prev[max(0, i - L)])
        prev = cur
    return prev[n]
def carpets_b(floor, k, L):
    n = len(floor); best = n
    for starts in product(range(n), repeat=k):
        cov = [False] * n
        for s in starts:
            for j in range(s, min(n, s + L)): cov[j] = True
        best = min(best, sum(1 for i in range(n) if floor[i] == "1" and not cov[i]))
    return best
def g2209():
    n = ri(1, 9); return [word(n, "01"), ri(1, min(3, n)), ri(1, n)]
check(carpets, carpets_b, g2209, 300)
P(2209, "minimumWhiteTiles", [["floor", "string"], ["numCarpets", "number"], ["carpetLen", "number"]], "number",
"""`floor` is a row of tiles: `'0'` is black and `'1'` is white. You have `numCarpets` carpets, each covering `carpetLen` consecutive tiles; carpets may overlap and may hang over the ends. Place them to minimise the number of white tiles left visible, and return that number.

Constraints: 1 ≤ floor.length ≤ 1000, 1 ≤ numCarpets, carpetLen ≤ floor.length.""", carpets,
 [["10110101", 2, 2], ["11111", 2, 3], ["0", 1, 1], ["1", 1, 1], ["101", 1, 1], ["1001001", 3, 1]] +
 [[word(n, "01"), ri(1, 10), ri(1, 8)] for n in (30, 100, 200)] +
 [[word(1000, "01"), 30, 7], [word(1000, "0001"), 100, 5], [word(1000, "01"), 2, 999]])

# ---------------- 2263 Non-decreasing / non-increasing ----------------
def mono(nums):
    def nd(a):
        h = []; res = 0
        for x in a:
            if h and -h[0] > x: res += -h[0] - x; heapq.heapreplace(h, -x)
            heapq.heappush(h, -x)
        return res
    return min(nd(nums), nd(nums[::-1]))
def mono_b(nums):
    n = len(nums); vs = range(min(nums), max(nums) + 1); best = 10**9
    for b in product(vs, repeat=n):
        if all(b[i] <= b[i + 1] for i in range(n - 1)) or all(b[i] >= b[i + 1] for i in range(n - 1)):
            best = min(best, sum(abs(x - y) for x, y in zip(nums, b)))
    return best
check(mono, mono_b, lambda: [arr(ri(1, 5), 0, 5)], 300)
P(2263, "convertArray", [["nums", "number[]"]], "number",
"""In one operation you may add 1 to or subtract 1 from any element of `nums`. Return the fewest operations needed to make `nums` either non-decreasing or non-increasing.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 1000.""", mono,
 [[[3, 2, 4, 5, 0]], [[2, 2, 3, 4]], [[0]], [[5, 5, 5]], [[1, 3, 2, 4]], [[4, 1, 4, 1, 4]]] +
 [[arr(ri(5, 100), 0, 50)] for _ in range(3)] + [[arr(1000, 0, 1000)], [sorted(arr(1000, 0, 1000))[::-1][:500] + arr(500, 0, 1000)]])

# ---------------- 2297 Jump Game VIII ----------------
def jump8(nums, costs):
    n = len(nums); INF = float("inf"); d = [INF] * n; d[0] = 0
    ge = [None] * n; lt = [None] * n; s1 = []; s2 = []
    for j in range(n):
        while s1 and nums[s1[-1]] <= nums[j]: ge[s1.pop()] = j
        s1.append(j)
        while s2 and nums[s2[-1]] > nums[j]: lt[s2.pop()] = j
        s2.append(j)
    for i in range(n):
        for j in (ge[i], lt[i]):
            if j is not None: d[j] = min(d[j], d[i] + costs[j])
    return d[-1]
def jump8_b(nums, costs):
    n = len(nums); d = [0] + [float("inf")] * (n - 1)
    for i in range(n):
        for j in range(i + 1, n):
            mid = nums[i + 1:j]
            if (nums[i] <= nums[j] and all(x < nums[i] for x in mid)) or (nums[i] > nums[j] and all(x >= nums[i] for x in mid)):
                d[j] = min(d[j], d[i] + costs[j])
    return d[-1]
check(jump8, jump8_b, lambda: (lambda n: [arr(n, 0, 5), arr(n, 0, 9)])(ri(1, 9)), 400)
P(2297, "minCost", [["nums", "number[]"], ["costs", "number[]"]], "number",
"""You start at index 0 and want to reach index `n − 1`. From index `i` you may jump to an index `j > i` when either

`nums[i] ≤ nums[j]` and every `nums[k]` with `i < k < j` is less than `nums[i]`, or

`nums[i] > nums[j]` and every `nums[k]` with `i < k < j` is at least `nums[i]`.

Landing on index `j` costs `costs[j]`. Return the minimum total cost to reach index `n − 1`.

Constraints: 1 ≤ n ≤ 2000, `nums.length = costs.length = n`, 0 ≤ nums[i], costs[i] ≤ 10⁵.""", jump8,
 [[[3, 2, 4, 4, 1], [3, 7, 6, 4, 2]], [[0, 1, 2], [1, 1, 1]], [[5], [9]], [[2, 2, 2, 2], [1, 2, 3, 4]], [[5, 4, 3, 2, 1], [0, 1, 1, 1, 1]], [[1, 5, 1, 5], [9, 1, 9, 1]]] +
 [(lambda n: [arr(n, 0, 20), arr(n, 0, 100)])(ri(10, 300)) for _ in range(3)] +
 [[arr(1500, 0, 10**5), arr(1500, 0, 10**5)], [arr(2000, 0, 5), arr(2000, 0, 1000)]])

# ---------------- 2320 Houses ----------------
def houses(n):
    a, b = 1, 2
    for _ in range(n - 1): a, b = b, (a + b) % MOD
    return b * b % MOD
def houses_b(n):
    one = sum(1 for m in range(1 << n) if m & (m >> 1) == 0); return one * one % MOD
for n in range(1, 15): assert houses(n) == houses_b(n)
P(2320, "countHousePlacements", [["n", "number"]], "number",
"""A street has `n` plots on each side, numbered 1 to `n` on both sides. You may build a house on any set of plots, as long as no two houses stand on adjacent plots on the same side of the street (plots facing each other across the street may both have houses). Return the number of ways to choose the set of plots, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 10⁴.""", houses, [[1], [2], [3], [4], [5], [10], [100], [5000], [10000]])

dump(__file__)

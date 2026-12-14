from pk import *
from fractions import Fraction
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 1500 Design a File Sharing System ----------------
def fileSharing(m, ops, args):
    free, nxt, own, chunks, out = [], 1, {}, defaultdict(set), []
    for op, a in zip(ops, args):
        if op == "join":
            if free: u = heapq.heappop(free)
            else: u = nxt; nxt += 1
            own[u] = set(a)
            for c in a: chunks[c].add(u)
            out.append([u])
        elif op == "leave":
            u = a[0]
            for c in own.pop(u): chunks[c].discard(u)
            heapq.heappush(free, u)
        else:
            u, c = a; res = sorted(chunks[c]); out.append(res)
            if res and c not in own[u]: own[u].add(c); chunks[c].add(u)
    return out
def fs_b(m, ops, args):
    users, out = {}, []
    for op, a in zip(ops, args):
        if op == "join":
            u = 1
            while u in users: u += 1
            users[u] = set(a); out.append([u])
        elif op == "leave": del users[a[0]]
        else:
            u, c = a; res = [v for v in sorted(users) if c in users[v]]; out.append(res)
            if res: users[u].add(c)
    return out
def gen_fs(m, q):
    ops, args, live = [], [], []; nid = []
    for _ in range(q):
        r = R.random()
        if not live or r < .3:
            ops.append("join"); args.append(sorted(R.sample(range(1, m + 1), ri(0, min(m, 4)))))
            u = 1
            while u in live: u += 1
            live.append(u)
        elif r < .45:
            u = R.choice(live); live.remove(u); ops.append("leave"); args.append([u])
        else:
            ops.append("request"); args.append([R.choice(live), ri(1, m)])
    return [m, ops, args]
check(fileSharing, fs_b, lambda: gen_fs(ri(1, 6), ri(1, 25)))
P(1500, "fileSharing", [["m", "number"], ["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""A file is split into chunks numbered `1` to `m`. Users join and leave a sharing system. Process the operations in `ops`, with the arguments of each in `args` at the same index:

- `"join"` with `ownedChunks`: a new user joins owning the listed chunks. Give them the smallest positive user ID not held by a current user (IDs of users who left can be reused). Output `[id]`.
- `"leave"` with `[userID]`: that user leaves and their chunks leave with them. No output.
- `"request"` with `[userID, chunkID]`: output the sorted list of IDs of all current users who own that chunk (this may include the requester, and may be empty). If the list is non-empty, the requester now owns the chunk too.

Return the outputs of `join` and `request`, in order. `leave` and `request` always name a current user.

Constraints: 1 ≤ m ≤ 1000, 1 ≤ ops.length ≤ 400, each join lists at most 4 distinct chunks.""", fileSharing,
 [[4, ["join", "join", "join", "request", "request", "leave", "request", "join", "request"],
   [[1, 2], [2, 3], [4], [1, 3], [2, 2], [1], [3, 1], [], [3, 2]]],
  [3, ["join", "request", "request"], [[], [1, 1], [1, 3]]],
  [2, ["join", "join", "leave", "join", "request"], [[1], [2], [1], [2], [2, 1]]]]
 + [gen_fs(ri(1, 10), ri(5, 60)) for _ in range(4)] + [gen_fs(1000, 400), gen_fs(20, 300)])

# ---------------- 1606 Find Servers That Handled Most Number of Requests ----------------
def busiestServers(k, arrival, load):
    freel = list(range(k)); busy = []; cnt = [0] * k
    for i, (a, l) in enumerate(zip(arrival, load)):
        while busy and busy[0][0] <= a:
            _, s = heapq.heappop(busy); bisect.insort(freel, s)
        if not freel: continue
        j = bisect.bisect_left(freel, i % k)
        if j == len(freel): j = 0
        s = freel.pop(j); cnt[s] += 1; heapq.heappush(busy, (a + l, s))
    mx = max(cnt)
    return [i for i in range(k) if cnt[i] == mx]
def bs_b(k, arrival, load):
    endt = [0] * k; cnt = [0] * k
    for i, (a, l) in enumerate(zip(arrival, load)):
        for d in range(k):
            s = (i + d) % k
            if endt[s] <= a: endt[s] = a + l; cnt[s] += 1; break
    return [i for i in range(k) if cnt[i] == max(cnt)]
def gen_bs(k, n, gap, L):
    arr_ = sorted(R.sample(range(1, n * gap + 1), n)); return [k, arr_, arr(n, 1, L)]
check(busiestServers, bs_b, lambda: gen_bs(ri(1, 5), ri(1, 12), 2, 8))
P(1606, "busiestServers", [["k", "number"], ["arrival", "number[]"], ["load", "number[]"]], "number[]",
"""There are `k` servers numbered `0` to `k - 1`, each able to handle one request at a time. Request `i` arrives at time `arrival[i]` (strictly increasing) and needs `load[i]` time units, so a server taking it is busy during `[arrival[i], arrival[i] + load[i])`.

Request `i` goes to server `i % k` if it is free; otherwise to the next free server after it, wrapping around (`i % k + 1`, `i % k + 2`, ..., `k - 1`, `0`, ...). If every server is busy, the request is dropped.

Return the IDs of all servers that handled the most requests, in increasing order.

Constraints: 1 ≤ k ≤ 300, 1 ≤ arrival.length = load.length ≤ 1500, 1 ≤ arrival[i] ≤ 10⁹ strictly increasing, 1 ≤ load[i] ≤ 10⁹.""", busiestServers,
 [[3, [1, 2, 3, 4, 5], [5, 2, 3, 3, 3]], [3, [1, 2, 3, 4], [1, 2, 1, 2]], [3, [1, 2, 3], [10, 12, 11]],
  [1, [1], [1]], [2, [1, 2, 3, 4, 8], [2, 2, 2, 2, 1]]]
 + [gen_bs(ri(1, 10), ri(5, 50), 3, 20) for _ in range(3)]
 + [gen_bs(300, 1500, 2, 1000), gen_bs(20, 1500, 1, 100)])

# ---------------- 1642 Furthest Building You Can Reach ----------------
def furthestBuilding(heights, bricks, ladders):
    h = []
    for i in range(len(heights) - 1):
        d = heights[i + 1] - heights[i]
        if d <= 0: continue
        heapq.heappush(h, d)
        if len(h) > ladders:
            bricks -= heapq.heappop(h)
            if bricks < 0: return i
    return len(heights) - 1
def fb_b(heights, bricks, ladders):
    best = 0
    for j in range(len(heights)):
        cl = sorted((max(0, heights[i + 1] - heights[i]) for i in range(j)), reverse=True)
        if sum(cl[ladders:]) <= bricks: best = j
        else: break
    return best
check(furthestBuilding, fb_b, lambda: [arr(ri(1, 10), 1, 10), ri(0, 15), ri(0, 3)])
P(1642, "furthestBuilding", [["heights", "number[]"], ["bricks", "number"], ["ladders", "number"]], "number",
"""You walk along buildings `0, 1, 2, ...` with heights `heights`, starting on building 0. Moving from building `i` to `i + 1` is free if `heights[i + 1] ≤ heights[i]`. Otherwise you must climb `d = heights[i + 1] - heights[i]`, either by spending `d` bricks or by using one ladder (each ladder is used once). You have `bricks` bricks and `ladders` ladders.

Return the largest index of a building you can reach if you use them optimally.

Constraints: 1 ≤ heights.length ≤ 3000, 1 ≤ heights[i] ≤ 10⁶, 0 ≤ bricks ≤ 10⁹, 0 ≤ ladders ≤ heights.length.""", furthestBuilding,
 [[[4, 2, 7, 6, 9, 14, 12], 5, 1], [[3, 19, 3, 3, 5, 17, 14], 10, 2], [[1, 5, 9], 0, 0], [[7], 0, 0], [[5, 4, 3, 2], 0, 0], [[1, 2, 3, 4], 3, 0]]
 + [[arr(ri(5, 60), 1, 50), ri(0, 100), ri(0, 5)] for _ in range(3)]
 + [[arr(3000, 1, 10**6), 10**8, 500], [arr(2000, 1, 10**6), 10**9, 1000]])

# ---------------- 1675 Minimize Deviation in Array ----------------
def minimumDeviation(nums):
    h = []; lo = 10**18
    for x in nums:
        if x % 2: x *= 2
        h.append(-x); lo = min(lo, x)
    heapq.heapify(h); best = -h[0] - lo
    while True:
        x = -heapq.heappop(h); best = min(best, x - lo)
        if x % 2: break
        x //= 2; lo = min(lo, x); heapq.heappush(h, -x)
    return best
def md_b(nums):
    opts = []
    for x in nums:
        if x % 2: opts.append([x, 2 * x])
        else:
            s = []
            while x % 2 == 0: s.append(x); x //= 2
            s.append(x); opts.append(s)
    return min(max(c) - min(c) for c in product(*opts))
check(minimumDeviation, md_b, lambda: [arr(ri(2, 5), 1, 40)])
P(1675, "minimumDeviation", [["nums", "number[]"]], "number",
"""You may repeat these operations on any elements of `nums`, as often as you like: halve an even element, or double an odd element. The deviation of the array is its maximum minus its minimum.

Return the smallest deviation you can reach.

Constraints: 2 ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹.""", minimumDeviation,
 [[[1, 2, 3, 4]], [[4, 1, 5, 20, 3]], [[2, 10, 8]], [[7, 7]], [[1, 1024]], [[3, 5]]]
 + [[arr(ri(2, 50), 1, 1000)] for _ in range(3)] + [[arr(1500, 1, 10**9)], [[R.choice([1, 3, 5]) << ri(0, 29) for _ in range(1500)]]])

# ---------------- 1686 Stone Game VI ----------------
def stoneGameVI(aliceValues, bobValues):
    order = sorted(range(len(aliceValues)), key=lambda i: -(aliceValues[i] + bobValues[i]))
    d = sum(aliceValues[i] if t % 2 == 0 else -bobValues[i] for t, i in enumerate(order))
    return (d > 0) - (d < 0)
def sg_b(a, b):
    n = len(a)
    @lru_cache(None)
    def go(mask, turn):
        if mask == (1 << n) - 1: return 0
        r = [ (a[i] + go(mask | 1 << i, 1)) if turn == 0 else (-b[i] + go(mask | 1 << i, 0)) for i in range(n) if not mask >> i & 1]
        return max(r) if turn == 0 else min(r)
    d = go(0, 0); return (d > 0) - (d < 0)
check(stoneGameVI, sg_b, lambda: (lambda n: [arr(n, 1, 6), arr(n, 1, 6)])(ri(1, 7)))
P(1686, "stoneGameVI", [["aliceValues", "number[]"], ["bobValues", "number[]"]], "number",
"""Alice and Bob take turns, Alice first, removing one stone each from a pile of `n` stones. Stone `i` is worth `aliceValues[i]` points to Alice and `bobValues[i]` points to Bob; whoever removes it gains their own value for it. When the stones run out, the higher total wins.

Both play optimally. Return `1` if Alice wins, `-1` if Bob wins, and `0` for a draw.

Constraints: 1 ≤ n ≤ 3000, aliceValues.length = bobValues.length = n, 1 ≤ aliceValues[i], bobValues[i] ≤ 100.""", stoneGameVI,
 [[[1, 3], [2, 1]], [[1, 2], [3, 1]], [[2, 4, 3], [1, 6, 7]], [[5], [5]], [[3, 3], [3, 3]], [[1, 1, 1], [9, 9, 9]]]
 + [(lambda n: [arr(n, 1, 10), arr(n, 1, 10)])(ri(5, 40)) for _ in range(3)]
 + [(lambda n: [arr(n, 1, 100), arr(n, 1, 100)])(3000) for _ in range(2)])

# ---------------- 1705 Maximum Number of Eaten Apples ----------------
def eatenApples(apples, days):
    h = []; n = len(apples); d = 0; eaten = 0
    while d < n or h:
        if d < n and apples[d]: heapq.heappush(h, [d + days[d], apples[d]])
        while h and (h[0][0] <= d or h[0][1] == 0): heapq.heappop(h)
        if h: h[0][1] -= 1; eaten += 1
        d += 1
    return eaten
def ea_b(apples, days):
    units = [(i, i + days[i]) for i in range(len(apples)) for _ in range(apples[i])]
    T = max([e for _, e in units], default=0); match = [-1] * len(units)
    def aug(day, seen):
        for u, (s, e) in enumerate(units):
            if s <= day < e and u not in seen:
                seen.add(u)
                if match[u] < 0 or aug(match[u], seen): match[u] = day; return True
        return False
    return sum(aug(day, set()) for day in range(T))
def gen_ea(n, A, D):
    a = arr(n, 0, A); return [a, [0 if x == 0 else ri(1, D) for x in a]]
check(eatenApples, ea_b, lambda: gen_ea(ri(1, 6), 3, 5))
P(1705, "eatenApples", [["apples", "number[]"], ["days", "number[]"]], "number",
"""A tree grows `apples[i]` apples on day `i` (for `i` from 0 to `n - 1`). Those apples rot after `days[i]` days: they can be eaten on days `i` to `i + days[i] - 1`. Some days the tree grows nothing, shown by `apples[i] = 0` and `days[i] = 0`.

You can eat at most one apple a day, and you may keep eating after day `n - 1`. Return the largest number of apples you can eat.

Constraints: 1 ≤ n ≤ 3000, apples.length = days.length = n, 0 ≤ apples[i], days[i] ≤ 2000, days[i] = 0 exactly when apples[i] = 0.""", eatenApples,
 [[[1, 2, 3, 5, 2], [3, 2, 1, 4, 2]], [[3, 0, 0, 0, 0, 2], [3, 0, 0, 0, 0, 2]], [[0, 4], [0, 1]], [[0], [0]], [[5], [10]]]
 + [gen_ea(ri(5, 40), 6, 8) for _ in range(3)] + [gen_ea(3000, 2000, 2000), gen_ea(3000, 3, 4)])

# ---------------- 1753 Maximum Score From Removing Stones ----------------
def maximumScore(a, b, c):
    return min((a + b + c) // 2, a + b + c - max(a, b, c))
@lru_cache(None)
def ms_b(a, b, c):
    x, y, z = sorted((a, b, c)); best = 0
    if y: best = max(best, 1 + ms_b(x, y - 1, z - 1))
    if x: best = max(best, 1 + ms_b(x - 1, y, z - 1), 1 + ms_b(x - 1, y - 1, z))
    return best
check(maximumScore, ms_b, lambda: [ri(1, 12), ri(1, 12), ri(1, 12)])
P(1753, "maximumScore", [["a", "number"], ["b", "number"], ["c", "number"]], "number",
"""There are three piles of `a`, `b` and `c` stones. Each turn, take one stone from two different non-empty piles and score 1 point. The game ends when fewer than two piles are non-empty.

Return the largest score you can get.

Constraints: 1 ≤ a, b, c ≤ 10⁵.""", maximumScore,
 [[2, 4, 6], [4, 4, 6], [1, 8, 8], [1, 1, 1], [1, 1, 100000], [100000, 100000, 100000], [3, 3, 7], [5, 9, 2]]
 + [[ri(1, 10**5), ri(1, 10**5), ri(1, 10**5)] for _ in range(3)])

# ---------------- 1792 Maximum Average Pass Ratio ----------------
def maxAverageRatio(classes, extraStudents):
    g = lambda p, t: (p + 1) / (t + 1) - p / t
    h = [(-g(p, t), p, t) for p, t in classes]; heapq.heapify(h)
    for _ in range(extraStudents):
        _, p, t = heapq.heappop(h); p += 1; t += 1; heapq.heappush(h, (-g(p, t), p, t))
    return round(sum(p / t for _, p, t in h) / len(h), 9)
def mar_b(classes, extra):
    @lru_cache(None)
    def go(i, e):
        p, t = classes[i]
        if i == len(classes) - 1: return (p + e) / (t + e)
        return max((p + x) / (t + x) + go(i + 1, e - x) for x in range(e + 1))
    return round(go(0, extra) / len(classes), 9)
def gen_mar(n, T):
    c = []
    for _ in range(n):
        t = ri(1, T); c.append([ri(1, t), t])
    return c
check(maxAverageRatio, mar_b, lambda: [gen_mar(ri(1, 4), 8), ri(1, 6)])
P(1792, "maxAverageRatio", [["classes", "number[][]"], ["extraStudents", "number"]], "number",
"""Each class `i` is `[pass_i, total_i]`: `pass_i` of its `total_i` students will pass the exam. You also have `extraStudents` brilliant students, each certain to pass, and you assign each of them to some class (adding 1 to both numbers of that class).

The pass ratio of a class is passes divided by total. Return the largest possible average pass ratio over all classes. Answers within 10⁻⁵ of the expected value are accepted.

Constraints: 1 ≤ classes.length ≤ 2000, 1 ≤ pass_i ≤ total_i ≤ 10⁵, 1 ≤ extraStudents ≤ 3000.""", maxAverageRatio,
 [[[[1, 2], [3, 5], [2, 2]], 2], [[[2, 4], [3, 9], [4, 5], [2, 10]], 4], [[[1, 1]], 5], [[[1, 100000]], 1], [[[5, 5], [5, 5]], 3]]
 + [[gen_mar(ri(2, 30), 50), ri(1, 40)] for _ in range(3)] + [[gen_mar(2000, 10**5), 3000]], cmp="float")

# ---------------- 1801 Number of Orders in the Backlog ----------------
def getNumberOfBacklogOrders(orders):
    buy, sell = [], []
    for p, a, t in orders:
        if t == 0:
            while a and sell and sell[0][0] <= p:
                x = min(a, sell[0][1]); a -= x; sell[0][1] -= x
                if sell[0][1] == 0: heapq.heappop(sell)
            if a: heapq.heappush(buy, [-p, a])
        else:
            while a and buy and -buy[0][0] >= p:
                x = min(a, buy[0][1]); a -= x; buy[0][1] -= x
                if buy[0][1] == 0: heapq.heappop(buy)
            if a: heapq.heappush(sell, [p, a])
    return sum(a for _, a in buy + sell) % MOD
def gb_b(orders):
    buy, sell = [], []
    for p, a, t in orders:
        for _ in range(a):
            if t == 0:
                if sell and min(sell) <= p: sell.remove(min(sell))
                else: buy.append(p)
            else:
                if buy and max(buy) >= p: buy.remove(max(buy))
                else: sell.append(p)
    return (len(buy) + len(sell)) % MOD
check(getNumberOfBacklogOrders, gb_b, lambda: [[[ri(1, 10), ri(1, 5), ri(0, 1)] for _ in range(ri(1, 10))]])
P(1801, "getNumberOfBacklogOrders", [["orders", "number[][]"]], "number",
"""Orders arrive in sequence; `orders[i] = [price, amount, orderType]` is a batch of `amount` orders at `price`, of type buy (`0`) or sell (`1`). A backlog of unmatched orders starts empty.

When a buy order arrives, if the backlog holds a sell order with price ≤ the buy price, the buy is matched with the cheapest such sell order and both disappear; otherwise the buy order joins the backlog. When a sell order arrives, if the backlog holds a buy order with price ≥ the sell price, it is matched with the highest-priced buy order and both disappear; otherwise the sell joins the backlog. Each order in a batch is handled one after another.

Return the number of orders in the backlog after all batches, modulo 10⁹ + 7.

Constraints: 1 ≤ orders.length ≤ 800, 1 ≤ price, amount ≤ 10⁹, orderType is 0 or 1.""", getNumberOfBacklogOrders,
 [[[[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]], [[[7, 1000000000, 1], [15, 3, 0], [5, 999999995, 0], [5, 1, 1]]], [[[3, 2, 0], [4, 1, 1]]], [[[1, 1, 0]]]]
 + [[[[ri(1, 50), ri(1, 20), ri(0, 1)] for _ in range(ri(5, 60))]] for _ in range(3)]
 + [[[[ri(1, 10**9), ri(1, 10**9), ri(0, 1)] for _ in range(800)]], [[[ri(1, 1000), ri(1, 10**9), ri(0, 1)] for _ in range(800)]]])

# ---------------- 1825 Finding MK Average ----------------
def mkAverage(m, k, ops, vals):
    win = deque(); srt = []; out = []
    for op, v in zip(ops, vals):
        if op == "addElement":
            win.append(v); bisect.insort(srt, v)
            if len(win) > m: srt.pop(bisect.bisect_left(srt, win.popleft()))
        else:
            out.append(-1 if len(win) < m else sum(srt[k:m - k]) // (m - 2 * k))
    return out
def mk_b(m, k, ops, vals):
    a, out = [], []
    for op, v in zip(ops, vals):
        if op == "addElement": a.append(v)
        elif len(a) < m: out.append(-1)
        else:
            s = sorted(a[-m:])[k:m - k]; out.append(sum(s) // len(s))
    return out
def gen_mk(q, M, V):
    m = ri(3, M); k = ri(1, (m - 1) // 2)
    while 2 * k >= m: k -= 1
    ops = [R.choice(["addElement", "addElement", "calculateMKAverage"]) for _ in range(q)]
    return [m, k, ops, [ri(1, V) if o == "addElement" else 0 for o in ops]]
check(mkAverage, mk_b, lambda: gen_mk(ri(1, 30), 7, 20))
P(1825, "mkAverage", [["m", "number"], ["k", "number"], ["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""Keep a stream of integers and answer MK-average queries. Operations come in `ops`, with their argument in `vals` at the same index:

- `"addElement"`: append `vals[i]` to the stream.
- `"calculateMKAverage"` (`vals[i]` is 0 and unused): if the stream has fewer than `m` numbers, output -1. Otherwise take the last `m` numbers, remove the `k` smallest and the `k` largest of them, and output the average of the rest, rounded down.

Return the outputs of `calculateMKAverage`, in order.

Constraints: 3 ≤ m ≤ 500, 1 ≤ k, 2k < m, 1 ≤ ops.length ≤ 700, 1 ≤ added value ≤ 10⁵.""", mkAverage,
 [[3, 1, ["addElement", "addElement", "calculateMKAverage", "addElement", "calculateMKAverage", "addElement", "addElement", "addElement", "calculateMKAverage"], [3, 1, 0, 10, 0, 5, 5, 5, 0]],
  [4, 1, ["calculateMKAverage", "addElement", "addElement", "addElement", "addElement", "calculateMKAverage"], [0, 9, 1, 4, 6, 0]],
  [3, 1, ["addElement", "addElement", "addElement", "calculateMKAverage"], [7, 7, 7, 0]]]
 + [gen_mk(ri(10, 80), 12, 100) for _ in range(4)] + [gen_mk(700, 500, 10**5), gen_mk(700, 60, 10**5)])

# ---------------- 1834 Single-Threaded CPU ----------------
def getOrder(tasks):
    idx = sorted(range(len(tasks)), key=lambda i: tasks[i][0]); h = []; t = 0; j = 0; out = []
    while len(out) < len(tasks):
        if not h and t < tasks[idx[j]][0]: t = tasks[idx[j]][0]
        while j < len(idx) and tasks[idx[j]][0] <= t:
            heapq.heappush(h, (tasks[idx[j]][1], idx[j])); j += 1
        p, i = heapq.heappop(h); out.append(i); t += p
    return out
def go_b(tasks):
    left = set(range(len(tasks))); t = 0; out = []
    while left:
        av = [i for i in left if tasks[i][0] <= t]
        if not av: t = min(tasks[i][0] for i in left); continue
        i = min(av, key=lambda i: (tasks[i][1], i)); out.append(i); left.remove(i); t += tasks[i][1]
    return out
check(getOrder, go_b, lambda: [[[ri(1, 15), ri(1, 5)] for _ in range(ri(1, 8))]])
P(1834, "getOrder", [["tasks", "number[][]"]], "number[]",
"""Task `i` is `[enqueueTime_i, processingTime_i]`: it becomes available at time `enqueueTime_i` and takes `processingTime_i` units to run. A single CPU runs one task at a time, to completion, and starts the next one immediately after.

Whenever the CPU is free and some available task is waiting, it picks the one with the shortest processing time, breaking ties by smaller index. If no task is available, it waits until the next one becomes available.

Return the task indices in the order the CPU runs them.

Constraints: 1 ≤ tasks.length ≤ 1200, 1 ≤ enqueueTime_i, processingTime_i ≤ 10⁹.""", getOrder,
 [[[[1, 2], [2, 4], [3, 2], [4, 1]]], [[[7, 10], [7, 12], [7, 5], [7, 4], [7, 2]]], [[[5, 2], [1, 1]]], [[[3, 3]]]]
 + [[[[ri(1, 30), ri(1, 8)] for _ in range(ri(5, 40))]] for _ in range(3)]
 + [[[[ri(1, 10**9), ri(1, 10**9)] for _ in range(700)]], [[[ri(1, 10000), ri(1, 5)] for _ in range(1200)]]])

# ---------------- 1845 Seat Reservation Manager ----------------
def seatManager(n, ops, vals):
    h = list(range(1, n + 1)); out = []
    for op, v in zip(ops, vals):
        if op == "reserve": out.append(heapq.heappop(h))
        else: heapq.heappush(h, v)
    return out
def sm_b(n, ops, vals):
    taken = set(); out = []
    for op, v in zip(ops, vals):
        if op == "reserve":
            s = min(set(range(1, n + 1)) - taken); taken.add(s); out.append(s)
        else: taken.discard(v)
    return out
def gen_sm(n, q):
    taken = set(); ops, vals = [], []; nxt = []
    for _ in range(q):
        if len(taken) < n and (not taken or R.random() < .6):
            s = min(set(range(1, n + 1)) - taken) if n <= 200 else None
            ops.append("reserve"); vals.append(0)
            if s is None:
                s = 1
                while s in taken: s += 1
            taken.add(s)
        else:
            s = R.choice(sorted(taken)); taken.remove(s); ops.append("unreserve"); vals.append(s)
    return [n, ops, vals]
check(seatManager, sm_b, lambda: gen_sm(ri(1, 8), ri(1, 20)))
P(1845, "seatManager", [["n", "number"], ["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""Seats are numbered `1` to `n` and all start free. Process the operations in `ops`, with arguments in `vals` at the same index:

- `"reserve"` (`vals[i]` is 0 and unused): reserve the free seat with the smallest number and output that number.
- `"unreserve"`: free seat `vals[i]`. No output.

Return the outputs of `reserve`, in order. `reserve` is only called when a seat is free, and `unreserve` only on a reserved seat.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ ops.length ≤ 1200.""", seatManager,
 [[5, ["reserve", "reserve", "unreserve", "reserve", "reserve", "reserve", "reserve", "unreserve"], [0, 0, 2, 0, 0, 0, 0, 5]],
  [1, ["reserve", "unreserve", "reserve"], [0, 1, 0]], [3, ["reserve", "reserve", "reserve", "unreserve", "unreserve", "reserve"], [0, 0, 0, 3, 1, 0]]]
 + [gen_sm(ri(2, 20), ri(10, 60)) for _ in range(4)] + [gen_sm(10**5, 1200), gen_sm(1000, 1200)])

# ---------------- 1882 Process Tasks Using Servers ----------------
def assignTasks(servers, tasks):
    free = [(w, i) for i, w in enumerate(servers)]; heapq.heapify(free); busy = []; out = []; t = 0
    for j, d in enumerate(tasks):
        t = max(t, j)
        if not free: t = max(t, busy[0][0])
        while busy and busy[0][0] <= t:
            _, w, i = heapq.heappop(busy); heapq.heappush(free, (w, i))
        w, i = heapq.heappop(free); out.append(i); heapq.heappush(busy, (t + d, w, i))
    return out
def at_b(servers, tasks):
    endt = [0] * len(servers); out = []; t = 0
    for j, d in enumerate(tasks):
        t = max(t, j)
        if all(e > t for e in endt): t = min(endt)
        i = min((i for i in range(len(servers)) if endt[i] <= t), key=lambda i: (servers[i], i))
        endt[i] = t + d; out.append(i)
    return out
check(assignTasks, at_b, lambda: [arr(ri(1, 4), 1, 5), arr(ri(1, 12), 1, 8)])
P(1882, "assignTasks", [["servers", "number[]"], ["tasks", "number[]"]], "number[]",
"""Server `i` has weight `servers[i]`. Task `j` enters a waiting queue at second `j` and needs `tasks[j]` seconds on one server.

Whenever there are free servers and waiting tasks, the task at the front of the queue goes to the free server with the smallest weight, breaking ties by smaller index; this repeats while both remain. A server given a task at second `t` becomes free again at second `t + tasks[j]`. If no server is free, tasks wait until one is.

Return `ans`, where `ans[j]` is the index of the server that runs task `j`.

Constraints: 1 ≤ servers.length ≤ 1200, 1 ≤ tasks.length ≤ 2200, 1 ≤ servers[i], tasks[j] ≤ 2·10⁵.""", assignTasks,
 [[[3, 3, 2], [1, 2, 3, 2, 1, 2]], [[5, 1, 4, 3, 2], [2, 1, 2, 4, 5, 2, 1]], [[1], [3, 1, 1]], [[2, 2], [1]]]
 + [[arr(ri(1, 8), 1, 10), arr(ri(5, 40), 1, 10)] for _ in range(3)]
 + [[arr(1200, 1, 2 * 10**5), arr(1200, 1, 2 * 10**5)], [arr(50, 1, 10), arr(2200, 1, 200)]])

# ---------------- 1912 Design Movie Rental System ----------------
def movieRentingSystem(n, entries, ops, args):
    price = {(s, m): p for s, m, p in entries}; un = defaultdict(list); rented = []; out = []
    for s, m, p in entries: un[m].append((p, s))
    for m in un: un[m].sort()
    for op, a in zip(ops, args):
        if op == "search": out.append([s for _, s in un[a[0]][:5]])
        elif op == "rent":
            s, m = a; p = price[s, m]; un[m].pop(bisect.bisect_left(un[m], (p, s))); bisect.insort(rented, (p, s, m))
        elif op == "drop":
            s, m = a; p = price[s, m]; rented.pop(bisect.bisect_left(rented, (p, s, m))); bisect.insort(un[m], (p, s))
        else: out.append([x for p, s, m in rented[:5] for x in (s, m)])
    return out
def mr_b(n, entries, ops, args):
    st = {(s, m): [p, False] for s, m, p in entries}; out = []
    for op, a in zip(ops, args):
        if op == "search": out.append([s for p, s in sorted((v[0], s) for (s, m), v in st.items() if m == a[0] and not v[1])[:5]])
        elif op == "rent": st[tuple(a)][1] = True
        elif op == "drop": st[tuple(a)][1] = False
        else: out.append([x for p, s, m in sorted((v[0], s, m) for (s, m), v in st.items() if v[1])[:5] for x in (s, m)])
    return out
def gen_mr(n, M, E, q, P_):
    pairs = R.sample([(s, m) for s in range(n) for m in range(1, M + 1)], min(E, n * M))
    entries = [[s, m, ri(1, P_)] for s, m in pairs]; rented = set(); ops, args = [], []
    for _ in range(q):
        r = R.random()
        if r < .35: ops.append("search"); args.append([ri(1, M)])
        elif r < .65 and len(rented) < len(pairs):
            s, m = R.choice([p for p in pairs if p not in rented]); rented.add((s, m)); ops.append("rent"); args.append([s, m])
        elif r < .85 and rented:
            s, m = R.choice(sorted(rented)); rented.remove((s, m)); ops.append("drop"); args.append([s, m])
        else: ops.append("report"); args.append([])
    return [n, entries, ops, args]
check(movieRentingSystem, mr_b, lambda: gen_mr(ri(1, 4), ri(1, 4), ri(1, 10), ri(1, 25), 5))
P(1912, "movieRentingSystem", [["n", "number"], ["entries", "number[][]"], ["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""A movie rental company has `n` shops. Each `entries[i] = [shop, movie, price]` says the shop has one copy of the movie, rented at that price; a shop has at most one copy of each movie. Process the operations in `ops`, with arguments in `args` at the same index:

- `"search"` with `[movie]`: output the shops (up to 5) that have an unrented copy of the movie, cheapest first, ties broken by smaller shop.
- `"rent"` with `[shop, movie]`: rent that copy, which is currently unrented. No output.
- `"drop"` with `[shop, movie]`: return that copy, which is currently rented. No output.
- `"report"` with `[]`: take the (up to 5) cheapest rented copies, ordered by price, then shop, then movie, and output them flattened as `[shop1, movie1, shop2, movie2, ...]`.

Return the outputs of `search` and `report`, in order.

Constraints: 1 ≤ n ≤ 100, 1 ≤ entries.length ≤ 500, 1 ≤ movie ≤ 100, 1 ≤ price ≤ 10⁴, 1 ≤ ops.length ≤ 400.""", movieRentingSystem,
 [[3, [[0, 1, 5], [0, 2, 6], [0, 3, 7], [1, 1, 4], [1, 2, 7], [2, 1, 5]], ["search", "rent", "rent", "report", "drop", "search"], [[1], [0, 1], [1, 2], [], [1, 2], [2]]],
  [2, [[0, 1, 3], [1, 1, 3]], ["search", "rent", "search", "report"], [[1], [0, 1], [1], []]],
  [1, [[0, 7, 9]], ["report", "search", "search"], [[], [7], [8]]]]
 + [gen_mr(ri(2, 8), ri(2, 6), ri(5, 30), ri(10, 60), 20) for _ in range(4)]
 + [gen_mr(100, 100, 500, 400, 10**4), gen_mr(50, 3, 120, 400, 50)])

# ---------------- 1942 The Number of the Smallest Unoccupied Chair ----------------
def smallestChair(times, targetFriend):
    order = sorted(range(len(times)), key=lambda i: times[i][0]); free = []; nxt = 0; busy = []
    for i in order:
        a, l = times[i]
        while busy and busy[0][0] <= a: heapq.heappush(free, heapq.heappop(busy)[1])
        if free: c = heapq.heappop(free)
        else: c = nxt; nxt += 1
        if i == targetFriend: return c
        heapq.heappush(busy, (l, c))
def sc_b(times, target):
    seat = {}
    for t in range(max(l for _, l in times) + 1):
        for i, (a, l) in enumerate(times):
            if l == t: seat.pop(i, None)
        for i, (a, l) in enumerate(times):
            if a == t:
                c = 0
                while c in seat.values(): c += 1
                seat[i] = c
                if i == target: return c
def gen_sc(n, T):
    ar = R.sample(range(1, T), n); t = [[a, ri(a + 1, T + 5)] for a in ar]; return [t, ri(0, n - 1)]
check(smallestChair, sc_b, lambda: gen_sc(ri(1, 8), 20))
P(1942, "smallestChair", [["times", "number[][]"], ["targetFriend", "number"]], "number",
"""Friends arrive at a party with infinitely many chairs numbered `0, 1, 2, ...`. Friend `i` arrives at `times[i][0]` and leaves at `times[i][1]`; all arrival times are distinct. On arrival, a friend sits on the unoccupied chair with the smallest number. On leaving, their chair is free at once, so a friend arriving at that same moment can take it.

Return the chair number friend `targetFriend` sits on.

Constraints: 2 ≤ times.length ≤ 1500, 1 ≤ arrival < leaving ≤ 10⁵, all arrival times distinct, 0 ≤ targetFriend < times.length.""", smallestChair,
 [[[[1, 4], [2, 3], [4, 6]], 1], [[[3, 10], [1, 5], [2, 6]], 0], [[[1, 2], [2, 3]], 1], [[[5, 6], [1, 9]], 0]]
 + [gen_sc(ri(3, 40), 60) for _ in range(3)] + [gen_sc(1500, 10**5 - 10), gen_sc(1500, 1505)])

# ---------------- 1962 Remove Stones to Minimize the Total ----------------
def minStoneSum(piles, k):
    h = [-p for p in piles]; heapq.heapify(h)
    for _ in range(k):
        x = -h[0]; heapq.heapreplace(h, -(x - x // 2))
    return -sum(h)
def mss_b(piles, k):
    @lru_cache(None)
    def go(t, k):
        if k == 0: return sum(t)
        return min(go(tuple(sorted(t[:i] + (t[i] - t[i] // 2,) + t[i + 1:])), k - 1) for i in range(len(t)))
    return go(tuple(sorted(piles)), k)
check(minStoneSum, mss_b, lambda: [arr(ri(1, 4), 1, 20), ri(1, 5)])
P(1962, "minStoneSum", [["piles", "number[]"], ["k", "number"]], "number",
"""`piles[i]` is the number of stones in pile `i`. Exactly `k` times, choose a pile with `x` stones and remove `floor(x / 2)` of them (the same pile may be chosen again).

Return the smallest possible total number of stones left.

Constraints: 1 ≤ piles.length ≤ 5000, 1 ≤ piles[i] ≤ 10⁴, 1 ≤ k ≤ 10⁵.""", minStoneSum,
 [[[5, 4, 9], 2], [[4, 3, 6, 7], 3], [[1], 3], [[10000, 10000], 100000], [[2, 2, 2], 1]]
 + [[arr(ri(1, 30), 1, 100), ri(1, 40)] for _ in range(3)] + [[arr(5000, 1, 10**4), 10**5]])

# ---------------- 1985 Find the Kth Largest Integer in the Array ----------------
def kthLargestNumber(nums, k):
    return sorted(nums, key=lambda s: (len(s), s))[-k]
def kl_b(nums, k): return str(sorted(map(int, nums), reverse=True)[k - 1])
def numstr(L): return str(ri(1, 9)) + word(L - 1, "0123456789") if L > 1 else str(ri(0, 9))
check(kthLargestNumber, kl_b, lambda: (lambda a: [a, ri(1, len(a))])([numstr(ri(1, 3)) for _ in range(ri(1, 8))]))
P(1985, "kthLargestNumber", [["nums", "string[]"], ["k", "number"]], "string",
"""Each string in `nums` is a non-negative integer written without leading zeros. Return the string for the `k`-th largest integer, counting duplicates separately (so in `["2", "2", "1"]` both the first and second largest are `"2"`).

Numbers can be far too long for built-in integer types.

Constraints: 1 ≤ k ≤ nums.length ≤ 2000, 1 ≤ nums[i].length ≤ 100.""", kthLargestNumber,
 [[["3", "6", "7", "10"], 4], [["2", "21", "12", "1"], 3], [["0", "0"], 2], [["5"], 1], [["9", "10", "9"], 2]]
 + [(lambda a: [a, ri(1, len(a))])([numstr(ri(1, 4)) for _ in range(ri(5, 30))]) for _ in range(3)]
 + [(lambda a: [a, ri(1, 2000)])([numstr(ri(1, 30)) for _ in range(2000)])])

# ---------------- 2034 Stock Price Fluctuation ----------------
def stockPrice(ops, args):
    cur = {}; latest = 0; mx, mn = [], []; out = []
    for op, a in zip(ops, args):
        if op == "update":
            t, p = a; cur[t] = p; latest = max(latest, t)
            heapq.heappush(mx, (-p, t)); heapq.heappush(mn, (p, t))
        elif op == "current": out.append(cur[latest])
        elif op == "maximum":
            while cur[mx[0][1]] != -mx[0][0]: heapq.heappop(mx)
            out.append(-mx[0][0])
        else:
            while cur[mn[0][1]] != mn[0][0]: heapq.heappop(mn)
            out.append(mn[0][0])
    return out
def sp_b(ops, args):
    cur = {}; out = []
    for op, a in zip(ops, args):
        if op == "update": cur[a[0]] = a[1]
        elif op == "current": out.append(cur[max(cur)])
        elif op == "maximum": out.append(max(cur.values()))
        else: out.append(min(cur.values()))
    return out
def gen_sp(q, T, Pm):
    ops, args = ["update"], [[ri(1, T), ri(1, Pm)]]
    for _ in range(q - 1):
        if R.random() < .5: ops.append("update"); args.append([ri(1, T), ri(1, Pm)])
        else: ops.append(R.choice(["current", "maximum", "minimum"])); args.append([])
    return [ops, args]
check(stockPrice, sp_b, lambda: gen_sp(ri(1, 25), 6, 10))
P(2034, "stockPrice", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""A stream of stock price records arrives out of order, and a later record for a timestamp corrects any earlier one for the same timestamp. Process the operations in `ops`, with arguments in `args` at the same index:

- `"update"` with `[timestamp, price]`: the price at `timestamp` is now `price`. No output.
- `"current"` with `[]`: output the price at the latest timestamp seen so far.
- `"maximum"` with `[]`: output the highest current price over all timestamps.
- `"minimum"` with `[]`: output the lowest current price over all timestamps.

Return the outputs in order. The first operation is always an update.

Constraints: 1 ≤ ops.length ≤ 700, 1 ≤ timestamp, price ≤ 10⁹.""", stockPrice,
 [[["update", "update", "current", "maximum", "update", "maximum", "update", "minimum"], [[1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]],
  [["update", "current", "minimum"], [[7, 7], [], []]], [["update", "update", "update", "current", "maximum"], [[5, 1], [2, 9], [5, 4], [], []]]]
 + [gen_sp(ri(10, 60), 10, 50) for _ in range(4)] + [gen_sp(700, 10**9, 10**9), gen_sp(700, 100, 10**9)])

# ---------------- 2099 Find Subsequence of Length K With the Largest Sum ----------------
def maxSubsequence(nums, k):
    idx = sorted(range(len(nums)), key=lambda i: (-nums[i], i))[:k]
    return [nums[i] for i in sorted(idx)]
def msq_b(nums, k):
    best = max(combinations(range(len(nums)), k), key=lambda c: (sum(nums[i] for i in c), [-i for i in c]))
    return [nums[i] for i in best]
check(maxSubsequence, msq_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 8), -3, 3)))
P(2099, "maxSubsequence", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Choose `k` elements of `nums` with the largest possible sum and return them as a subsequence, in their original order.

To make the answer unique: when several choices of indices give the largest sum, use the one whose sorted list of indices is lexicographically smallest (in other words, among equal values prefer earlier positions).

Constraints: 1 ≤ nums.length ≤ 1000, -10⁵ ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ nums.length.""", maxSubsequence,
 [[[2, 1, 3, 3], 2], [[-1, -2, 3, 4], 3], [[3, 4, 3, 3], 2], [[5], 1], [[1, 2, 1], 2], [[0, 0, 0], 3]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(5, 50), -5, 5)) for _ in range(3)]
 + [[arr(1000, -10**5, 10**5), 500], [arr(1000, -3, 3), 700]])

# ---------------- 2102 Sequentially Ordinal Rank Tracker ----------------
class _Neg:
    __slots__ = ("s",)
    def __init__(self, s): self.s = s
    def __lt__(self, o): return self.s > o.s
def sorTracker(ops, args):
    best = []; rest = []; out = []   # best: the top i so far, worst on top; rest: the others, best on top
    for op, a in zip(ops, args):
        if op == "add":
            heapq.heappush(best, (int(a[1]), _Neg(a[0]), a[0]))
            sc, _, nm = heapq.heappop(best); heapq.heappush(rest, (-sc, nm))
        else:
            sc, nm = heapq.heappop(rest); out.append(nm); heapq.heappush(best, (-sc, _Neg(nm), nm))
    return out
def sor_b(ops, args):
    items = []; i = 0; out = []
    for op, a in zip(ops, args):
        if op == "add": items.append((-int(a[1]), a[0]))
        else: out.append(sorted(items)[i][1]); i += 1
    return out
def gen_sor(q, L, S):
    ops, args, names, adds, gets = [], [], set(), 0, 0
    for _ in range(q):
        if adds > gets and R.random() < .4: ops.append("get"); args.append([]); gets += 1
        else:
            nm = word(ri(1, L), AZ)
            while nm in names: nm = word(ri(1, L), AZ)
            names.add(nm); ops.append("add"); args.append([nm, str(ri(1, S))]); adds += 1
    return [ops, args]
check(sorTracker, sor_b, lambda: gen_sor(ri(1, 25), 3, 5))
P(2102, "sorTracker", [["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Track scenic locations, each with a unique name and an integer score. One location is better than another if its score is higher, or the scores are equal and its name is lexicographically smaller. Process the operations in `ops`, with arguments (as strings) in `args` at the same index:

- `"add"` with `[name, score]`: add a location. No output.
- `"get"` with `[]`: if this is the `i`-th call to `get` (counting from 1), output the name of the `i`-th best location among those added so far.

Return the outputs of `get`, in order. The `i`-th `get` only happens after at least `i` locations were added.

Constraints: 1 ≤ ops.length ≤ 1000, names are 1 to 10 lowercase letters, 1 ≤ score ≤ 10⁵.""", sorTracker,
 [[["add", "add", "get", "add", "get", "add", "get", "add", "get"], [["bradford", "2"], ["branford", "3"], [], ["alps", "2"], [], ["orland", "2"], [], ["orlando", "3"], []]],
  [["add", "get"], [["x", "1"], []]], [["add", "add", "add", "get", "get", "get"], [["b", "5"], ["a", "5"], ["c", "9"], [], [], []]]]
 + [gen_sor(ri(10, 60), 4, 10) for _ in range(4)] + [gen_sor(1000, 6, 10**5), gen_sor(1000, 3, 3)])

# ---------------- 2146 K Highest Ranked Items Within a Price Range ----------------
def highestRankedKItems(grid, pricing, start, k):
    m, n = len(grid), len(grid[0]); lo, hi = pricing; r0, c0 = start
    dist = {(r0, c0): 0}; q = deque([(r0, c0)]); found = []
    while q:
        r, c = q.popleft()
        if lo <= grid[r][c] <= hi: found.append((dist[r, c], grid[r][c], r, c))
        for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= nr < m and 0 <= nc < n and grid[nr][nc] and (nr, nc) not in dist:
                dist[nr, nc] = dist[r, c] + 1; q.append((nr, nc))
    found.sort(); return [[r, c] for _, _, r, c in found[:k]]
def hr_b(grid, pricing, start, k):
    m, n = len(grid), len(grid[0]); INF = 10**9
    d = [[INF] * n for _ in range(m)]; d[start[0]][start[1]] = 0; ch = True
    while ch:
        ch = False
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0: continue
                for nr, nc in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
                    if 0 <= nr < m and 0 <= nc < n and d[nr][nc] + 1 < d[r][c]: d[r][c] = d[nr][nc] + 1; ch = True
    its = [(d[r][c], grid[r][c], r, c) for r in range(m) for c in range(n) if d[r][c] < INF and pricing[0] <= grid[r][c] <= pricing[1]]
    return [[r, c] for _, _, r, c in sorted(its)[:k]]
def gen_hr(m, n, V, wall):
    g = [[0 if R.random() < wall else (1 if R.random() < .5 else ri(2, V)) for _ in range(n)] for _ in range(m)]
    r, c = ri(0, m - 1), ri(0, n - 1)
    if g[r][c] == 0: g[r][c] = 1
    lo = ri(1, V); return [g, [lo, ri(lo, V)], [r, c], ri(1, m * n)]
check(highestRankedKItems, hr_b, lambda: gen_hr(ri(1, 5), ri(1, 5), 6, .25))
P(2146, "highestRankedKItems", [["grid", "number[][]"], ["pricing", "number[]"], ["start", "number[]"], ["k", "number"]], "number[][]",
"""In a shop map `grid`, `0` is a wall, `1` is an empty walkable cell, and a value above 1 is a walkable cell holding an item with that price. Moving between edge-adjacent walkable cells takes one step. You stand at `start = [row, col]` (a walkable cell).

Consider the items you can reach whose price lies in `pricing = [low, high]` (inclusive), including one at `start`. Rank them by: shorter distance from `start`, then lower price, then smaller row, then smaller column. Return the positions `[row, col]` of the `k` best-ranked items, best first (all of them if fewer than `k`).

Constraints: 1 ≤ m, n ≤ 40, 0 ≤ grid[i][j] ≤ 10⁵, 1 ≤ low ≤ high ≤ 10⁵, 1 ≤ k ≤ m·n.""", highestRankedKItems,
 [[[[1, 2, 0, 1], [1, 3, 0, 1], [0, 2, 5, 1]], [2, 5], [0, 0], 3], [[[1, 2, 0, 1], [1, 3, 3, 1], [0, 2, 5, 1]], [2, 3], [2, 3], 2],
  [[[1, 1, 1], [0, 0, 1], [2, 3, 4]], [2, 3], [0, 0], 3], [[[7]], [7, 7], [0, 0], 1], [[[1, 0, 9]], [1, 100], [0, 0], 2]]
 + [gen_hr(ri(3, 10), ri(3, 10), 20, .2) for _ in range(3)] + [gen_hr(40, 40, 10**5, .15), gen_hr(40, 40, 30, .3)])

# ---------------- 2182 Construct String With Repeat Limit ----------------
def repeatLimitedString(s, repeatLimit):
    cnt = Counter(s); ch = sorted(cnt, reverse=True); out = []; i = 0
    while i < len(ch):
        c = ch[i]; t = min(cnt[c], repeatLimit); out.append(c * t); cnt[c] -= t
        if cnt[c] == 0: i += 1; continue
        j = i + 1
        while j < len(ch) and cnt[ch[j]] == 0: j += 1
        if j == len(ch): break
        out.append(ch[j]); cnt[ch[j]] -= 1
    return "".join(out)
def rl_b(s, lim):
    best = [""]
    def go(cur, cnt):
        if cur > best[0]: best[0] = cur
        for c in cnt:
            if cnt[c] and not cur.endswith(c * lim):
                cnt[c] -= 1; go(cur + c, cnt); cnt[c] += 1
    go("", Counter(s)); return best[0]
check(repeatLimitedString, rl_b, lambda: (lambda w: [w, ri(1, len(w))])(word(ri(1, 6), "abc")), 120)
P(2182, "repeatLimitedString", [["s", "string"], ["repeatLimit", "number"]], "string",
"""Build a string from the letters of `s`, using each letter at most as many times as it appears in `s` (you need not use them all), such that no letter appears more than `repeatLimit` times in a row.

Return the lexicographically largest such string. (A string that is a proper prefix of another is smaller.)

Constraints: 1 ≤ repeatLimit ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", repeatLimitedString,
 [["cczazcc", 3], ["aababab", 2], ["zzzz", 1], ["a", 1], ["bbbbbbac", 2], ["xyz", 3]]
 + [(lambda w: [w, ri(1, 4)])(word(ri(5, 40), "abcd")) for _ in range(3)]
 + [[word(10000, "yz"), 2], [word(10000, AZ), 1000]])

# ---------------- 2208 Minimum Operations to Halve Array Sum ----------------
def halveArray(nums):
    S = 64; h = [-(x << S) for x in nums]; heapq.heapify(h); need = sum(nums) << (S - 1); got = 0; ops = 0
    while got < need:
        x = -h[0]; got += x // 2; heapq.heapreplace(h, -(x // 2)); ops += 1
    return ops
def ha_b(nums):
    total = sum(nums); n = len(nums)
    for t in range(0, 4 * n + 2):
        for cs in product(range(t + 1), repeat=n):
            if sum(cs) == t and sum(Fraction(x) * (1 - Fraction(1, 2 ** c)) for x, c in zip(nums, cs)) * 2 >= total: return t
check(halveArray, ha_b, lambda: [arr(ri(1, 3), 1, 20)], 80)
P(2208, "halveArray", [["nums", "number[]"]], "number",
"""In one operation you pick an element of `nums` and replace it with exactly half of its value (the result may be fractional, and you may pick the same element again later).

Return the fewest operations needed to make the sum of `nums` at most half of its original sum.

Constraints: 1 ≤ nums.length ≤ 3010, 1 ≤ nums[i] ≤ 10⁷.""", halveArray,
 [[[5, 19, 8, 1]], [[3, 8, 20]], [[1]], [[6, 6, 6, 6]], [[1, 1, 100]]]
 + [[arr(ri(2, 40), 1, 100)] for _ in range(3)] + [[arr(2500, 1, 10**7)], [[10**7] * 10 + arr(3000, 1, 3)]])

# ---------------- 2231 Largest Number After Digit Swaps by Parity ----------------
def largestInteger(num):
    d = list(map(int, str(num))); ev = sorted((x for x in d if x % 2 == 0), reverse=True); od = sorted((x for x in d if x % 2), reverse=True)
    return int("".join(str(ev.pop(0) if x % 2 == 0 else od.pop(0)) for x in d))
def li_b(num):
    s = str(num); seen = {s}; q = [s]
    for t in q:
        for i in range(len(t)):
            for j in range(i + 1, len(t)):
                if int(t[i]) % 2 == int(t[j]) % 2:
                    u = list(t); u[i], u[j] = u[j], u[i]; u = "".join(u)
                    if u not in seen: seen.add(u); q.append(u)
    return max(map(int, seen))
check(largestInteger, li_b, lambda: [ri(1, 10**ri(1, 6))])
P(2231, "largestInteger", [["num", "number"]], "number",
"""You may swap any two digits of the positive integer `num` that have the same parity (both odd or both even), any number of times.

Return the largest number you can make.

Constraints: 1 ≤ num ≤ 10⁹.""", largestInteger,
 [[1234], [65875], [7], [1000000000], [24680], [13579], [247]] + [[ri(1, 10**9)] for _ in range(4)])

# ---------------- 2233 Maximum Product After K Increments ----------------
def maximumProduct(nums, k):
    h = nums[:]; heapq.heapify(h)
    for _ in range(k): heapq.heapreplace(h, h[0] + 1)
    r = 1
    for x in h: r = r * x % MOD
    return r
def mp_b(nums, k):
    best = 0
    for cs in product(range(k + 1), repeat=len(nums)):
        if sum(cs) == k: best = max(best, reduce(lambda a, b: a * b, (x + c for x, c in zip(nums, cs)), 1))
    return best % MOD
check(maximumProduct, mp_b, lambda: [arr(ri(1, 4), 0, 6), ri(1, 5)])
P(2233, "maximumProduct", [["nums", "number[]"], ["k", "number"]], "number",
"""Exactly `k` times, choose an element of `nums` and add 1 to it. Return the largest possible product of all elements afterwards, modulo 10⁹ + 7. (Maximize the true product, then take it modulo 10⁹ + 7.)

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ 10⁵.""", maximumProduct,
 [[[0, 4], 5], [[6, 3, 3, 2], 2], [[0, 0, 0], 2], [[7], 3], [[1000000, 1000000], 1]]
 + [[arr(ri(2, 30), 0, 10), ri(1, 30)] for _ in range(3)] + [[arr(3000, 0, 10**6), 10**5], [arr(2000, 0, 20), 10**5]])

# ---------------- 2254 Design Video Sharing Platform ----------------
def videoSharing(ops, args):
    vids = {}; free = []; nxt = 0; out = []
    for op, a in zip(ops, args):
        if op == "upload":
            if free: v = heapq.heappop(free)
            else: v = nxt; nxt += 1
            vids[v] = [a[0], 0, 0, 0]; out.append(str(v)); continue
        v = int(a[0])
        if op == "remove":
            if v in vids: del vids[v]; heapq.heappush(free, v)
        elif op == "watch":
            if v in vids:
                s, e = int(a[1]), int(a[2]); vd = vids[v]; vd[3] += 1; out.append(vd[0][s:min(e, len(vd[0]) - 1) + 1])
            else: out.append("-1")
        elif op == "like":
            if v in vids: vids[v][1] += 1
        elif op == "dislike":
            if v in vids: vids[v][2] += 1
        elif op == "getLikesAndDislikes":
            out.append(f"{vids[v][1]} {vids[v][2]}" if v in vids else "-1")
        else: out.append(str(vids[v][3]) if v in vids else "-1")
    return out
def vs_b(ops, args):
    vids = {}; out = []
    for op, a in zip(ops, args):
        if op == "upload":
            v = 0
            while v in vids: v += 1
            vids[v] = {"s": a[0], "l": 0, "d": 0, "w": 0}; out.append(str(v)); continue
        v = int(a[0]); x = vids.get(v)
        if op == "remove": vids.pop(v, None)
        elif op == "watch":
            if x is None: out.append("-1")
            else:
                x["w"] += 1; out.append("".join(x["s"][i] for i in range(int(a[1]), len(x["s"])) if i <= int(a[2])))
        elif op == "like" and x: x["l"] += 1
        elif op == "dislike" and x: x["d"] += 1
        elif op == "getLikesAndDislikes": out.append("-1" if x is None else str(x["l"]) + " " + str(x["d"]))
        elif op == "getViews": out.append("-1" if x is None else str(x["w"]))
    return out
def gen_vs(q, L, idmax):
    ops, args, lens = [], [], {}
    for _ in range(q):
        r = R.random()
        if r < .25 or not lens:
            s = word(ri(1, L), "0123456789"); ops.append("upload"); args.append([s])
            v = 0
            while v in lens: v += 1
            lens[v] = len(s)
        else:
            v = R.choice(list(lens)) if R.random() < .85 else ri(0, idmax)
            op = R.choice(["remove", "watch", "watch", "like", "like", "dislike", "getLikesAndDislikes", "getViews"])
            if op == "remove" and v in lens and R.random() < .5: del lens[v]
            elif op == "remove": op = "getViews"
            if op == "watch":
                n = lens.get(v, L); st = ri(0, n - 1); args.append([str(v), str(st), str(ri(st, st + L))])
            else: args.append([str(v)])
            ops.append(op)
    return [ops, args]
check(videoSharing, vs_b, lambda: gen_vs(ri(1, 30), 6, 6))
P(2254, "videoSharing", [["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Run a video sharing platform. A video is a string of digits (the character at index `i` is its content at minute `i`). Each video gets an integer ID, and has like, dislike and view counters starting at 0. Process the operations in `ops`, with arguments (as strings) in `args` at the same index:

- `"upload"` with `[video]`: store the video under the smallest non-negative ID not used by a current video (IDs of removed videos are reused). Output the ID.
- `"remove"` with `[videoId]`: delete that video if it exists. No output.
- `"watch"` with `[videoId, startMinute, endMinute]`: if the video exists, add 1 to its views and output its characters from index `startMinute` to `min(endMinute, length - 1)` inclusive; otherwise output `"-1"`.
- `"like"` / `"dislike"` with `[videoId]`: if the video exists, add 1 to its likes / dislikes. No output.
- `"getLikesAndDislikes"` with `[videoId]`: output `"<likes> <dislikes>"` (two numbers separated by one space), or `"-1"` if the video does not exist.
- `"getViews"` with `[videoId]`: output its views, or `"-1"` if it does not exist.

Return all outputs as strings, in order. Removing a video discards its counters.

Constraints: 1 ≤ ops.length ≤ 700, 1 ≤ video.length ≤ 30, 0 ≤ videoId ≤ 10⁵, 0 ≤ startMinute < video.length when the video exists, startMinute ≤ endMinute ≤ 10⁵.""", videoSharing,
 [[["upload", "upload", "remove", "remove", "upload", "watch", "watch", "like", "dislike", "dislike", "getLikesAndDislikes", "getViews"],
   [["123"], ["456"], ["4"], ["0"], ["789"], ["1", "0", "5"], ["1", "0", "1"], ["1"], ["1"], ["1"], ["1"], ["1"]]],
  [["remove", "watch", "like", "getLikesAndDislikes", "getViews"], [["0"], ["0", "0", "1"], ["0"], ["0"], ["0"]]],
  [["upload", "upload", "remove", "upload", "watch", "getViews"], [["11"], ["2222"], ["0"], ["3"], ["0", "0", "9"], ["0"]]]]
 + [gen_vs(ri(10, 60), 8, 8) for _ in range(4)] + [gen_vs(700, 30, 100000), gen_vs(700, 10, 30)])

# ---------------- 2335 Minimum Amount of Time to Fill Cups ----------------
def fillCups(amount): return max(max(amount), (sum(amount) + 1) // 2)
@lru_cache(None)
def fc_b(a, b, c):
    if a == b == c == 0: return 0
    x = sorted((a, b, c)); best = 10**9
    for i in range(3):
        if x[i]:
            y = x[:]; y[i] -= 1; best = min(best, 1 + fc_b(*y))
            for j in range(i + 1, 3):
                if x[j]: z = x[:]; z[i] -= 1; z[j] -= 1; best = min(best, 1 + fc_b(*z))
    return best
check(fillCups, lambda a: fc_b(*a), lambda: [arr(3, 0, 10)])
P(2335, "fillCups", [["amount", "number[]"]], "number",
"""A water dispenser fills cold, warm and hot cups. Each second it can fill either two cups of different types, or one cup of any type. `amount[0]`, `amount[1]` and `amount[2]` are how many cold, warm and hot cups you need.

Return the minimum number of seconds to fill all the cups.

Constraints: amount.length = 3, 0 ≤ amount[i] ≤ 100.""", fillCups,
 [[[1, 4, 2]], [[5, 4, 4]], [[5, 0, 0]], [[0, 0, 0]], [[100, 100, 100]], [[1, 1, 0]], [[2, 2, 3]]] + [[arr(3, 0, 100)] for _ in range(4)])

# ---------------- 2336 Smallest Number in Infinite Set ----------------
def smallestInfiniteSet(ops, vals):
    nxt = 1; h = []; inh = set(); out = []
    for op, v in zip(ops, vals):
        if op == "popSmallest":
            if h: x = heapq.heappop(h); inh.discard(x); out.append(x)
            else: out.append(nxt); nxt += 1
        elif v < nxt and v not in inh: inh.add(v); heapq.heappush(h, v)
    return out
def sis_b(ops, vals):
    gone = set(); out = []
    for op, v in zip(ops, vals):
        if op == "popSmallest":
            x = 1
            while x in gone: x += 1
            gone.add(x); out.append(x)
        else: gone.discard(v)
    return out
def gen_sis(q, V):
    ops = [R.choice(["popSmallest", "popSmallest", "addBack"]) for _ in range(q)]
    return [ops, [0 if o == "popSmallest" else ri(1, V) for o in ops]]
check(smallestInfiniteSet, sis_b, lambda: gen_sis(ri(1, 25), 8))
P(2336, "smallestInfiniteSet", [["ops", "string[]"], ["vals", "number[]"]], "number[]",
"""A set starts out holding every positive integer. Process the operations in `ops`, with arguments in `vals` at the same index:

- `"popSmallest"` (`vals[i]` is 0 and unused): remove the smallest number in the set and output it.
- `"addBack"`: put `vals[i]` back into the set if it is not already there. No output.

Return the outputs of `popSmallest`, in order.

Constraints: 1 ≤ ops.length ≤ 1000, 1 ≤ vals[i] ≤ 1000 for addBack.""", smallestInfiniteSet,
 [[["addBack", "popSmallest", "popSmallest", "popSmallest", "addBack", "popSmallest", "popSmallest", "popSmallest"], [2, 0, 0, 0, 1, 0, 0, 0]],
  [["popSmallest"], [0]], [["popSmallest", "popSmallest", "addBack", "addBack", "popSmallest", "popSmallest", "popSmallest"], [0, 0, 2, 1, 0, 0, 0]]]
 + [gen_sis(ri(10, 60), 15) for _ in range(4)] + [gen_sis(1000, 1000), gen_sis(1000, 100)])

# ---------------- 2342 Max Sum of a Pair With Equal Sum of Digits ----------------
def maximumSum(nums):
    best = {}; ans = -1
    for x in nums:
        d = sum(map(int, str(x)))
        if d in best: ans = max(ans, best[d] + x); best[d] = max(best[d], x)
        else: best[d] = x
    return ans
def mxs_b(nums):
    ds = lambda x: sum(map(int, str(x)))
    return max([nums[i] + nums[j] for i in range(len(nums)) for j in range(i + 1, len(nums)) if ds(nums[i]) == ds(nums[j])], default=-1)
check(maximumSum, mxs_b, lambda: [arr(ri(1, 8), 1, 60)])
P(2342, "maximumSum", [["nums", "number[]"]], "number",
"""Find two different indices `i` and `j` such that `nums[i]` and `nums[j]` have the same sum of decimal digits, maximizing `nums[i] + nums[j]`.

Return that maximum, or -1 if no such pair exists.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹.""", maximumSum,
 [[[18, 43, 36, 13, 7]], [[10, 12, 19, 14]], [[5]], [[9, 9]], [[1, 10, 100]]]
 + [[arr(ri(5, 50), 1, 500)] for _ in range(3)] + [[arr(2500, 1, 10**9)], [arr(3000, 1, 100)]])

# ---------------- 2343 Query Kth Smallest Trimmed Number ----------------
def smallestTrimmedNumbers(nums, queries):
    L = len(nums[0]); cache = {}; out = []
    for k, t in queries:
        if t not in cache: cache[t] = sorted(range(len(nums)), key=lambda i: (nums[i][L - t:], i))
        out.append(cache[t][k - 1])
    return out
def stn_b(nums, queries):
    return [sorted(range(len(nums)), key=lambda i: (int(nums[i][-t:]), i))[k - 1] for k, t in queries]
def gen_stn(n, L, q):
    nums = [word(L, "0123456789") for _ in range(n)]; return [nums, [[ri(1, n), ri(1, L)] for _ in range(q)]]
check(smallestTrimmedNumbers, stn_b, lambda: gen_stn(ri(1, 6), ri(1, 4), ri(1, 5)))
P(2343, "smallestTrimmedNumbers", [["nums", "string[]"], ["queries", "number[][]"]], "number[]",
"""All strings in `nums` have the same length and consist of digits (leading zeros allowed). For each query `[k, trim]`, trim every number to its rightmost `trim` digits, then find the `k`-th smallest trimmed number, where equal values are ordered by smaller index. The answer to the query is that number's index. Queries are independent.

Return the answers in query order.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ nums[i].length ≤ 100, 1 ≤ queries.length ≤ 100, 1 ≤ k ≤ nums.length, 1 ≤ trim ≤ nums[i].length.""", smallestTrimmedNumbers,
 [[["102", "473", "251", "814"], [[1, 1], [3, 3], [4, 2], [1, 2]]], [["24", "37", "96", "04"], [[2, 1], [2, 2]]], [["7"], [[1, 1]]], [["00", "00", "10"], [[2, 1], [3, 2]]]]
 + [gen_stn(ri(3, 20), ri(1, 6), ri(3, 20)) for _ in range(3)] + [gen_stn(100, 100, 100), gen_stn(100, 3, 100)])

# ---------------- 2344 Minimum Deletions to Make Array Divisible ----------------
def minOperations(nums, numsDivide):
    g = reduce(math.gcd, numsDivide); nums = sorted(nums)
    for i, x in enumerate(nums):
        if g % x == 0: return i
    return -1
def mo_b(nums, nd):
    for d in range(len(nums)):
        for rem in combinations(range(len(nums)), d):
            left = [nums[i] for i in range(len(nums)) if i not in rem]
            if left and all(y % min(left) == 0 for y in nd): return d
    return -1
check(minOperations, mo_b, lambda: [arr(ri(1, 6), 1, 12), [ri(1, 6) * R.choice([1, 2, 6, 12]) for _ in range(ri(1, 4))]])
P(2344, "minOperations", [["nums", "number[]"], ["numsDivide", "number[]"]], "number",
"""You may delete elements of `nums`. Return the fewest deletions so that the smallest remaining element of `nums` divides every element of `numsDivide`, or -1 if that is impossible.

Constraints: 1 ≤ nums.length, numsDivide.length ≤ 1500, 1 ≤ nums[i], numsDivide[i] ≤ 10⁹.""", minOperations,
 [[[2, 3, 2, 4, 3], [9, 6, 9, 3, 15]], [[4, 3, 6], [8, 2, 6, 10]], [[1], [7]], [[5, 5], [10, 15]], [[6, 4, 3], [12, 18, 24]]]
 + [[arr(ri(5, 30), 1, 20), [ri(1, 5) * 12 for _ in range(ri(1, 10))]] for _ in range(3)]
 + [[arr(1200, 2, 10**9), [ri(1, 10**4) * 720720 for _ in range(1000)]], [[ri(1, 10**5) * 7 + 1 for _ in range(1200)] + [7], [7 * ri(1, 10**5) for _ in range(1200)]]])

# ---------------- 2349 Design a Number Container System ----------------
def numberContainers(ops, args):
    at = {}; hs = defaultdict(list); out = []
    for op, a in zip(ops, args):
        if op == "change":
            i, n = a; at[i] = n; heapq.heappush(hs[n], i)
        else:
            h = hs[a[0]]
            while h and at[h[0]] != a[0]: heapq.heappop(h)
            out.append(h[0] if h else -1)
    return out
def nc_b(ops, args):
    at = {}; out = []
    for op, a in zip(ops, args):
        if op == "change": at[a[0]] = a[1]
        else: out.append(min([i for i, v in at.items() if v == a[0]], default=-1))
    return out
def gen_nc(q, I, V):
    ops, args = [], []
    for _ in range(q):
        if R.random() < .55: ops.append("change"); args.append([ri(1, I), ri(1, V)])
        else: ops.append("find"); args.append([ri(1, V)])
    return [ops, args]
check(numberContainers, nc_b, lambda: gen_nc(ri(1, 25), 6, 4))
P(2349, "numberContainers", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Containers are indexed by positive integers and start empty. Process the operations in `ops`, with arguments in `args` at the same index:

- `"change"` with `[index, number]`: put `number` in the container at `index`, replacing what was there. No output.
- `"find"` with `[number]`: output the smallest index whose container holds `number`, or -1 if none does.

Return the outputs of `find`, in order.

Constraints: 1 ≤ ops.length ≤ 1000, 1 ≤ index, number ≤ 10⁹.""", numberContainers,
 [[["find", "change", "change", "change", "change", "find", "change", "find"], [[10], [2, 10], [1, 10], [3, 10], [5, 10], [10], [1, 20], [10]]],
  [["change", "find", "find"], [[4, 4], [4], [3]]], [["change", "change", "find", "change", "find"], [[7, 1], [3, 1], [1], [3, 2], [1]]]]
 + [gen_nc(ri(10, 60), 10, 5) for _ in range(4)] + [gen_nc(800, 10**9, 10**9), gen_nc(1000, 200, 10)])

# ---------------- 2353 Design a Food Rating System ----------------
def foodRatings(foods, cuisines, ratings, ops, args):
    cu = dict(zip(foods, cuisines)); rt = dict(zip(foods, ratings)); hs = defaultdict(list); out = []
    for f in foods: heapq.heappush(hs[cu[f]], (-rt[f], f))
    for op, a in zip(ops, args):
        if op == "changeRating":
            f, r = a[0], int(a[1]); rt[f] = r; heapq.heappush(hs[cu[f]], (-r, f))
        else:
            h = hs[a[0]]
            while -h[0][0] != rt[h[0][1]]: heapq.heappop(h)
            out.append(h[0][1])
    return out
def fr_b(foods, cuisines, ratings, ops, args):
    rt = dict(zip(foods, ratings)); out = []
    for op, a in zip(ops, args):
        if op == "changeRating": rt[a[0]] = int(a[1])
        else: out.append(min((f for f, c in zip(foods, cuisines) if c == a[0]), key=lambda f: (-rt[f], f)))
    return out
def gen_fr(n, C, q, Rm, L):
    foods = set()
    while len(foods) < n: foods.add(word(ri(1, L), AZ))
    foods = R.sample(sorted(foods), n); cs = ["c" + str(i) for i in range(C)]
    cuisines = [R.choice(cs) for _ in range(n)]; used = sorted(set(cuisines))
    ops, args = [], []
    for _ in range(q):
        if R.random() < .5: ops.append("changeRating"); args.append([R.choice(foods), str(ri(1, Rm))])
        else: ops.append("highestRated"); args.append([R.choice(used)])
    return [foods, cuisines, arr(n, 1, Rm), ops, args]
check(foodRatings, fr_b, lambda: gen_fr(ri(1, 6), 3, ri(1, 20), 5, 3))
P(2353, "foodRatings", [["foods", "string[]"], ["cuisines", "string[]"], ["ratings", "number[]"], ["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Food `foods[i]` (all names distinct) belongs to cuisine `cuisines[i]` and starts with rating `ratings[i]`. Process the operations in `ops`, with arguments (as strings) in `args` at the same index:

- `"changeRating"` with `[food, newRating]`: set that food's rating. No output.
- `"highestRated"` with `[cuisine]`: output the name of the highest-rated food of that cuisine, breaking ties by the lexicographically smaller name.

Return the outputs of `highestRated`, in order. Every named food and cuisine exists.

Constraints: 1 ≤ foods.length ≤ 350, names are 1 to 10 lowercase letters or digits, 1 ≤ rating ≤ 10⁸, 1 ≤ ops.length ≤ 450.""", foodRatings,
 [[["kimchi", "miso", "sushi", "moussaka", "ramen", "bulgogi"], ["korean", "japanese", "japanese", "greek", "japanese", "korean"], [9, 12, 8, 15, 14, 7],
   ["highestRated", "highestRated", "changeRating", "highestRated", "changeRating", "highestRated"], [["korean"], ["japanese"], ["sushi", "16"], ["japanese"], ["ramen", "16"], ["japanese"]]],
  [["a"], ["x"], [1], ["highestRated", "changeRating", "highestRated"], [["x"], ["a", "5"], ["x"]]],
  [["pie", "cake"], ["sweet", "sweet"], [3, 3], ["highestRated", "changeRating", "highestRated"], [["sweet"], ["cake", "2"], ["sweet"]]]]
 + [gen_fr(ri(3, 15), 3, ri(10, 50), 10, 4) for _ in range(4)] + [gen_fr(350, 20, 400, 10**8, 6), gen_fr(120, 2, 450, 5, 5)])

# ---------------- 2357 Make Array Zero by Subtracting Equal Amounts ----------------
def minimumOperations(nums): return len(set(nums) - {0})
def mz_b(nums):
    a = nums[:]; ops = 0
    while any(a):
        x = min(v for v in a if v); a = [v - x if v else 0 for v in a]; ops += 1
    return ops
check(minimumOperations, mz_b, lambda: [arr(ri(1, 10), 0, 8)])
P(2357, "minimumOperations", [["nums", "number[]"]], "number",
"""In one operation, choose a positive integer `x` no larger than the smallest non-zero element of `nums`, and subtract `x` from every positive element. Return the fewest operations needed to make every element 0.

Constraints: 1 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 100.""", minimumOperations,
 [[[1, 5, 0, 3, 5]], [[0]], [[4, 4, 4]], [[1, 2, 3, 4, 5]], [[0, 0, 7]]] + [[arr(ri(1, 100), 0, 100)] for _ in range(4)] + [[arr(100, 0, 10)]])

# ---------------- 2386 Find the K-Sum of an Array ----------------
def kSum(nums, k):
    top = sum(x for x in nums if x > 0); a = sorted(abs(x) for x in nums)
    h = [(0, 0)]; cur = 0
    for _ in range(k):
        cur, i = heapq.heappop(h)
        if i < len(a):
            heapq.heappush(h, (cur + a[i], i + 1))
            if i: heapq.heappush(h, (cur + a[i] - a[i - 1], i + 1))
    return top - cur
def ks_b(nums, k):
    return sorted((sum(nums[i] for i in range(len(nums)) if m >> i & 1) for m in range(1 << len(nums))), reverse=True)[k - 1]
check(kSum, ks_b, lambda: (lambda a: [a, ri(1, 2 ** len(a))])(arr(ri(1, 8), -10, 10)))
P(2386, "kSum", [["nums", "number[]"], ["k", "number"]], "number",
"""A subsequence of `nums` is obtained by deleting any of its elements (possibly all of them, giving the empty subsequence with sum 0). Over all `2ⁿ` subsequences, chosen by index so equal sums are counted separately, list the sums from largest to smallest.

Return the `k`-th sum in that list.

Constraints: 1 ≤ n = nums.length ≤ 3000, -10⁹ ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ min(2000, 2ⁿ).""", kSum,
 [[[2, 4, -2], 5], [[1, -2, 3, 4, -10, 12], 16], [[-5], 1], [[-5], 2], [[0, 0], 4]]
 + [(lambda a: [a, ri(1, min(2000, 2 ** len(a)))])(arr(ri(3, 12), -20, 20)) for _ in range(3)]
 + [[arr(1800, -10**9, 10**9), 2000], [arr(3000, -3, 3), 2000]])

# ---------------- 2402 Meeting Rooms III ----------------
def mostBooked(n, meetings):
    free = list(range(n)); busy = []; cnt = [0] * n
    for s, e in sorted(meetings):
        while busy and busy[0][0] <= s: heapq.heappush(free, heapq.heappop(busy)[1])
        if free: r = heapq.heappop(free); heapq.heappush(busy, (e, r))
        else: t, r = heapq.heappop(busy); heapq.heappush(busy, (t + e - s, r))
        cnt[r] += 1
    return cnt.index(max(cnt))
def mb_b(n, meetings):
    endt = [0] * n; cnt = [0] * n
    for s, e in sorted(meetings):
        fr = [r for r in range(n) if endt[r] <= s]
        if fr: r = fr[0]; endt[r] = e
        else: r = min(range(n), key=lambda r: (endt[r], r)); endt[r] += e - s
        cnt[r] += 1
    return cnt.index(max(cnt))
def gen_mb(n, m, T, D):
    st = R.sample(range(0, T), m); return [n, [[s, s + ri(1, D)] for s in st]]
check(mostBooked, mb_b, lambda: gen_mb(ri(1, 4), ri(1, 10), 20, 8))
P(2402, "mostBooked", [["n", "number"], ["meetings", "number[][]"]], "number",
"""There are `n` rooms numbered `0` to `n - 1`. Each `meetings[i] = [start, end]` is a meeting over the half-open interval `[start, end)`; all start times are distinct.

Meetings are handled in order of their original start time. A meeting takes the lowest-numbered free room. If no room is free, it is delayed until a room frees up (if several free up at the same earliest time, the lowest-numbered one), keeping its original duration. Among waiting meetings, the one with the earlier original start goes first.

Return the room that held the most meetings, choosing the lowest number on a tie.

Constraints: 1 ≤ n ≤ 100, 1 ≤ meetings.length ≤ 1500, 0 ≤ start < end ≤ 5·10⁵, all starts distinct.""", mostBooked,
 [[2, [[0, 10], [1, 5], [2, 7], [3, 4]]], [3, [[1, 20], [2, 10], [3, 5], [4, 9], [6, 8]]], [1, [[5, 6]]], [3, [[0, 1], [1, 2], [2, 3]]]]
 + [gen_mb(ri(2, 6), ri(5, 40), 100, 30) for _ in range(3)] + [gen_mb(100, 1200, 4 * 10**5, 10**5), gen_mb(7, 1500, 3000, 50)])

# ---------------- 2456 Most Popular Video Creator ----------------
def mostPopularCreator(creators, ids, views):
    tot = defaultdict(int); best = {}
    for c, i, v in zip(creators, ids, views):
        tot[c] += v
        if c not in best or (-v, i) < (-best[c][0], best[c][1]): best[c] = (v, i)
    mx = max(tot.values()); return sorted([c, best[c][1]] for c in tot if tot[c] == mx)
def mpc_b(creators, ids, views):
    cs = set(creators); pop = {c: sum(v for x, v in zip(creators, views) if x == c) for c in cs}; mx = max(pop.values()); out = []
    for c in cs:
        if pop[c] == mx:
            vids = [(i, v) for x, i, v in zip(creators, ids, views) if x == c]; top = max(v for _, v in vids)
            out.append([c, min(i for i, v in vids if v == top)])
    return sorted(out)
def gen_mpc(n, C, I, V):
    cr = [word(ri(1, C), "ab") for _ in range(n)]; return [cr, [word(ri(1, I), "xyz") for _ in range(n)], arr(n, 0, V)]
check(mostPopularCreator, mpc_b, lambda: gen_mpc(ri(1, 8), 2, 2, 4))
P(2456, "mostPopularCreator", [["creators", "string[]"], ["ids", "string[]"], ["views", "number[]"]], "string[][]",
"""Video `i` was made by `creators[i]`, has ID `ids[i]` and `views[i]` views. IDs may repeat, even for the same creator; each index is a separate video. A creator's popularity is the total views of their videos.

For every creator with the highest popularity, report `[creator, id]`, where `id` is the ID of that creator's most-viewed video (ties broken by the lexicographically smallest ID). Return these pairs in any order.

Constraints: 1 ≤ n ≤ 1500, creators[i] and ids[i] are 1 to 5 lowercase letters, 0 ≤ views[i] ≤ 10⁵.""", mostPopularCreator,
 [[["alice", "bob", "alice", "chris"], ["one", "two", "three", "four"], [5, 10, 5, 4]], [["alice", "alice", "alice"], ["a", "b", "c"], [1, 0, 1]],
  [["x", "y"], ["v", "w"], [0, 0]], [["z"], ["q"], [7]]]
 + [gen_mpc(ri(5, 40), 2, 3, 10) for _ in range(3)] + [gen_mpc(1200, 3, 4, 10**5), gen_mpc(1500, 2, 2, 3)], cmp="sorted")

# ---------------- 2500 Delete Greatest Value in Each Row ----------------
def deleteGreatestValue(grid):
    rows = [sorted(r) for r in grid]; return sum(max(c) for c in zip(*rows))
def dg_b(grid):
    g = [r[:] for r in grid]; ans = 0
    while g[0]:
        ms = []
        for r in g: m = max(r); r.remove(m); ms.append(m)
        ans += max(ms)
    return ans
check(deleteGreatestValue, dg_b, lambda: [grid(ri(1, 4), ri(1, 5), 1, 9)])
P(2500, "deleteGreatestValue", [["grid", "number[][]"]], "number",
"""Repeat until `grid` is empty: delete a largest value from every row (any one if tied), then add the largest of the deleted values to your answer. Every row loses one element per round, so all rows empty together.

Return the final answer.

Constraints: 1 ≤ m, n ≤ 50, 1 ≤ grid[i][j] ≤ 100.""", deleteGreatestValue,
 [[[[1, 2, 4], [3, 3, 1]]], [[[10]]], [[[5, 1], [1, 5], [2, 2]]], [[[7, 7, 7]]]]
 + [[grid(ri(1, 10), ri(1, 10), 1, 100)] for _ in range(4)] + [[grid(50, 50, 1, 100)]])

# ---------------- 2512 Reward Top K Students ----------------
def topStudents(positive_feedback, negative_feedback, report, student_id, k):
    pos, neg = set(positive_feedback), set(negative_feedback); sc = []
    for r, s in zip(report, student_id):
        p = sum(3 if w in pos else -1 if w in neg else 0 for w in r.split()); sc.append((-p, s))
    return [s for _, s in sorted(sc)[:k]]
def ts_b(pf, nf, report, sid, k):
    pts = {s: 3 * sum(r.split().count(w) for w in set(pf)) - sum(r.split().count(w) for w in set(nf)) for r, s in zip(report, sid)}
    return sorted(sid, key=lambda s: (-pts[s], s))[:k]
def gen_ts(n, W, L):
    vocab = list({word(ri(1, 3), "abcd") for _ in range(W)}); R.shuffle(vocab)
    a = ri(0, len(vocab)); b = ri(a, len(vocab)); pf, nf = vocab[:a] or ["zz"], vocab[a:b] or ["yy"]
    rep = [" ".join(R.choice(vocab) for _ in range(ri(1, L))) for _ in range(n)]
    return [pf, nf, rep, R.sample(range(1, 10 * n + 1), n), ri(1, n)]
check(topStudents, ts_b, lambda: gen_ts(ri(1, 6), 6, 5))
P(2512, "topStudents", [["positive_feedback", "string[]"], ["negative_feedback", "string[]"], ["report", "string[]"], ["student_id", "number[]"], ["k", "number"]], "number[]",
"""Each `report[i]` is a feedback text about student `student_id[i]` (IDs are distinct): lowercase words separated by single spaces. Every student starts with 0 points; each word of the report that appears in `positive_feedback` adds 3 points, and each word that appears in `negative_feedback` subtracts 1. No word is in both lists.

Rank students by points, highest first, breaking ties by smaller ID. Return the IDs of the top `k` students in rank order.

Constraints: 1 ≤ n = report.length ≤ 300, 1 ≤ k ≤ n, each feedback list has 1 to 100 words, each report has at most 20 words.""", topStudents,
 [[["smart", "brilliant", "studious"], ["not"], ["this student is studious", "the student is smart"], [1, 2], 2],
  [["smart", "brilliant", "studious"], ["not"], ["this student is not studious", "the student is smart"], [1, 2], 2],
  [["good"], ["bad"], ["bad bad", "good bad", "fine"], [5, 3, 9], 1]]
 + [gen_ts(ri(5, 30), 10, 8) for _ in range(4)] + [gen_ts(300, 100, 12), gen_ts(250, 40, 10)])

dump(__file__)

from pk import *

# ---------------- 3976 Maximum Subarray Sum After One Multiply or Divide ----------------
def _tdiv(x, k): return x // k if x >= 0 else -((-x) // k)
def msub(nums, k):
    NEG = float("-inf"); best = NEG
    for f in (lambda x: x * k, lambda x: _tdiv(x, k)):
        a = b = c = NEG                 # before piece / inside piece / after piece (all non-empty, ending here)
        for x in nums:
            y = f(x)
            na = max(a, 0) + x
            nb = max(a, b, 0) + y
            nc = max(b, c) + x
            a, b, c = na, nb, nc
            best = max(best, b, c)
    return best
def msub_b(nums, k):
    n = len(nums); best = None
    for i in range(n):
        for j in range(i, n):
            for op in (0, 1):
                t = nums[:]
                for p in range(i, j + 1): t[p] = t[p] * k if op == 0 else _tdiv(t[p], k)
                for s in range(n):
                    for e in range(s, n):
                        v = sum(t[s:e + 1])
                        if best is None or v > best: best = v
    return best
check(msub, msub_b, lambda: [arr(ri(1, 7), -9, 9), ri(1, 4)], 300)
P(3976, "maxSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""You must apply exactly one operation to `nums`: pick one non-empty contiguous subarray and either multiply every element in it by `k`, or divide every element in it by `k`, rounding each result toward zero.

After the operation, take the non-empty subarray with the largest sum (it need not be the one you changed). Return the largest sum you can achieve.

Constraints: 1 ≤ nums.length ≤ 1500, -10⁵ ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 10⁵.""", msub,
 [[[1, -2, 3, 4, -5], 2], [[-5, -4, -3], 2], [[7], 1], [[-7], 3], [[5, -100, 5], 1], [[3, -1, 3], 100000],
  [arr(10, -10, 10), 3]] + [[arr(ri(300, 800), -10**5, 10**5), ri(1, 10**5)] for _ in range(3)] +
 [[arr(800, -10**5, 10), 7], [arr(1500, -10**5, 10**5), 1]])

# ---------------- 3977 Minimum Time with Maximum Remaining Power ----------------
def mtp(n, edges, power, cost, source, target):
    if source == target: return [0, power]
    adj = [[] for _ in range(n)]
    for u, v, t in edges: adj[u].append((v, t))
    INF = float("inf")
    dist = [dict() for _ in range(power + 1)]   # dist[c][v]: min time at v having spent exactly c
    dist[0][source] = 0
    bt, bc = INF, None
    for c in range(power + 1):
        layer = dist[c]
        if target in layer and layer[target] < bt: bt, bc = layer[target], c
        for u, d in layer.items():
            if u == target: continue
            nc = c + cost[u]
            if nc > power: continue
            nxt = dist[nc]
            for v, t in adj[u]:
                if d + t < nxt.get(v, INF): nxt[v] = d + t
    return [-1, -1] if bc is None else [bt, power - bc]
def mtp_b(n, edges, power, cost, source, target):
    best = []
    def go(u, tm, pw):
        if u == target: best.append((tm, pw)); return
        if pw < cost[u]: return
        for a, b, t in edges:
            if a == u: go(b, tm + t, pw - cost[u])
    if source == target: return [0, power]
    go(source, 0, power)
    if not best: return [-1, -1]
    t = min(x for x, _ in best)
    return [t, max(p for x, p in best if x == t)]
def gen_graph(n, m, tmax, pmax, cmax):
    es = []
    for _ in range(m):
        u = ri(0, n - 1); v = ri(0, n - 1)
        while v == u: v = ri(0, n - 1)
        es.append([u, v, ri(1, tmax)])
    return [n, es, ri(1, pmax), arr(n, 1, cmax), ri(0, n - 1), ri(0, n - 1)]
check(mtp, mtp_b, lambda: gen_graph(ri(2, 5), ri(0, 8), 5, 8, 3), 300)
P(3977, "minTimeMaxPower", [["n", "number"], ["edges", "number[][]"], ["power", "number"], ["cost", "number[]"], ["source", "number"], ["target", "number"]], "number[]",
"""A directed graph has `n` nodes `0..n-1`; `edges[i] = [u, v, t]` means a signal can travel from `u` to `v` in `t` time units. A signal starts at `source` at time 0 with `power` units of power. Sending the signal out of node `u` along any edge requires its remaining power to be at least `cost[u]`, and uses up `cost[u]` power.

Return `[T, P]`, where `T` is the minimum time for the signal to reach `target` and `P` is the largest remaining power among all ways of reaching `target` in exactly time `T`. If `target` cannot be reached, return `[-1, -1]`. If `source == target`, the answer is `[0, power]`.

Constraints: 1 ≤ n ≤ 300, 0 ≤ edges.length ≤ 600, u ≠ v, 1 ≤ t ≤ 10⁵, 1 ≤ power ≤ 400, 1 ≤ cost[i] ≤ 400.""", mtp,
 [[5, [[0, 1, 1], [1, 4, 1], [0, 2, 1], [2, 3, 1], [3, 4, 1]], 4, [2, 3, 1, 1, 1], 0, 4],
  [3, [[0, 1, 2], [1, 2, 2], [2, 0, 2]], 3, [1, 1, 1], 1, 1],
  [4, [[0, 1, 3], [2, 3, 4]], 3, [1, 1, 1, 1], 0, 3],
  [1, [], 5, [3], 0, 0],
  [2, [[0, 1, 7]], 2, [3, 1], 0, 1],
  [3, [[0, 1, 1], [0, 2, 5], [1, 2, 1], [0, 2, 2]], 10, [2, 4, 1], 0, 2],
  gen_graph(8, 15, 10, 12, 3)] +
 [gen_graph(ri(50, 150), ri(200, 450), 10**5, 400, 20) for _ in range(3)] +
 [gen_graph(300, 600, 10**5, 400, 3), gen_graph(150, 500, 100, 400, 30)])

dump(__file__)

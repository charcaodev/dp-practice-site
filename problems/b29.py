from pk import *
from functools import lru_cache

# ---------------- 3965 Finish Time of a Task Tree ----------------
def finish(n, edges, baseTime):
    ch = [[] for _ in range(n)]
    for p, c in edges: ch[p].append(c)
    order = [0]
    for u in order: order.extend(ch[u])
    f = [0] * n
    for u in reversed(order):
        if not ch[u]: f[u] = baseTime[u]; continue
        lo = hi = f[ch[u][0]]
        for v in ch[u]:
            x = f[v]
            if x < lo: lo = x
            if x > hi: hi = x
        f[u] = hi + (hi - lo) + baseTime[u]
    return f[0]
def finish_b(n, edges, baseTime):
    def go(u):
        cs = [go(c) for p, c in edges if p == u]
        if not cs: return baseTime[u]
        return max(cs) + (max(cs) - min(cs)) + baseTime[u]
    return go(0)
def rtask(n, lo, hi):
    e = [[ri(0, i - 1), i] for i in range(1, n)]
    perm = list(range(1, n)); R.shuffle(perm); lab = [0] + perm   # relabel nodes except root
    e = [[lab[p], lab[c]] for p, c in e]; R.shuffle(e)
    return [n, e, arr(n, lo, hi)]
def safe(gen):
    while True:
        a = gen()
        if finish(*json.loads(json.dumps(a))) < 2**53: return a
check(finish, finish_b, lambda: rtask(ri(1, 9), 1, 20), 300)
def chain(n, lo, hi): return [n, [[i, i + 1] for i in range(n - 1)], arr(n, lo, hi)]
def star(n, lo, hi): return [n, [[0, i] for i in range(1, n)], arr(n, lo, hi)]
P(3965, "finishTime", [["n", "number"], ["edges", "number[][]"], ["baseTime", "number[]"]], "number",
"""A tree of `n` tasks is rooted at task 0, and each `edges[i] = [parent, child]` makes `child` a subtask of `parent`. Task `i` needs `baseTime[i]` units of its own work.

A task with no subtasks finishes at time `baseTime[i]`. For any other task, let `earliest` and `latest` be the smallest and largest finish times among its direct subtasks. That task finishes at `latest + (latest − earliest) + baseTime[i]`.

Return the finish time of task 0.

Constraints: 1 ≤ n ≤ 500, `edges` has `n − 1` entries forming a tree rooted at 0, 1 ≤ baseTime[i] ≤ 10⁹; tests keep the answer below 2⁵³.""", finish,
 [[3, [[0, 1], [1, 2]], [9, 5, 3]], [3, [[0, 1], [0, 2]], [4, 7, 6]], [4, [[0, 1], [0, 2], [2, 3]], [5, 8, 2, 1]],
  [1, [], [7]], [2, [[0, 1]], [10**9, 10**9]], star(6, 1, 10)] +
 [safe(lambda: rtask(ri(10, 40), 1, 100)) for _ in range(3)] +
 [chain(500, 10**8, 10**9), star(400, 1, 10**4), safe(lambda: rtask(500, 1, 1000)), safe(lambda: rtask(300, 1, 10**6))])

# ---------------- 3966 Count Good Integers in a Range ----------------
def good(l, r, k):
    def cnt(N):                     # good integers in [0, N]
        if N < 0: return 0
        ds = list(map(int, str(N)))
        @lru_cache(None)
        def go(i, last, tight, started):
            if i == len(ds): return 1
            lim = ds[i] if tight else 9; t = 0
            for d in range(lim + 1):
                if started and abs(d - last) > k: continue
                t += go(i + 1, d, tight and d == lim, started or d > 0)
            return t
        return go(0, 0, True, False)
    return cnt(r) - cnt(l - 1)
def good_b(l, r, k):
    c = 0
    for x in range(l, r + 1):
        s = str(x); c += all(abs(int(a) - int(b)) <= k for a, b in zip(s, s[1:]))
    return c
check(good, good_b, lambda: (lambda a: [a, a + ri(0, 2000), ri(0, 9)])(ri(10, 10**6)), 200)
check(good, good_b, lambda: (lambda a: [a, a + ri(0, 300), ri(0, 9)])(ri(10, 10**15 - 400)), 30)
P(3966, "goodIntegers", [["l", "number"], ["r", "number"], ["k", "number"]], "number",
"""An integer is *good* if every two adjacent digits in its decimal representation differ by at most `k`.

Return how many good integers lie in `[l, r]`.

Constraints: 10 ≤ l ≤ r ≤ 10¹⁵, 0 ≤ k ≤ 9.""", good,
 [[10, 15, 1], [201, 204, 2], [10, 10**15, 0], [10, 10**15, 9], [10, 99, 3], [777, 777, 0]] +
 [(lambda a: [a, a + ri(0, 10**6), ri(0, 9)])(ri(10, 10**9)) for _ in range(3)] +
 [[ri(10, 10**6), ri(10**14, 10**15), k] for k in (1, 2, 5)])

dump(__file__)

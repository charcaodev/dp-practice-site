from pk import *
from itertools import permutations

# ---------------- 4016 Largest Area of Two Disjoint Equal Squares ----------------
def twosq(mat):
    m, n = len(mat), len(mat[0])
    K = min(m, n)
    lo_r = [m] * (K + 2); hi_r = [-1] * (K + 2); lo_c = [n] * (K + 2); hi_c = [-1] * (K + 2)
    prev = [0] * (n + 1)
    for i in range(m):
        cur = [0] * (n + 1); row = mat[i]
        for j in range(n):
            if row[j]:
                d = min(prev[j], prev[j + 1], cur[j]) + 1; cur[j + 1] = d
                if i < lo_r[d]: lo_r[d] = i
                if i > hi_r[d]: hi_r[d] = i
                if j < lo_c[d]: lo_c[d] = j
                if j > hi_c[d]: hi_c[d] = j
        prev = cur
    best = 0
    for k in range(K, 0, -1):       # suffix: positions whose largest square has side >= k
        lo_r[k] = min(lo_r[k], lo_r[k + 1]); hi_r[k] = max(hi_r[k], hi_r[k + 1])
        lo_c[k] = min(lo_c[k], lo_c[k + 1]); hi_c[k] = max(hi_c[k], hi_c[k + 1])
        if best == 0 and hi_r[k] >= 0 and (hi_r[k] - lo_r[k] >= k or hi_c[k] - lo_c[k] >= k): best = k * k
    return best
def twosq_b(mat):
    m, n = len(mat), len(mat[0])
    for k in range(min(m, n), 0, -1):
        sq = [(r, c) for r in range(m - k + 1) for c in range(n - k + 1)
              if all(mat[r + a][c + b] for a in range(k) for b in range(k))]
        for (r1, c1), (r2, c2) in combinations(sq, 2):
            if abs(r1 - r2) >= k or abs(c1 - c2) >= k: return k * k
    return 0
check(twosq, twosq_b, lambda: (lambda p: [grid(ri(1, 7), ri(1, 7), 0, 1) if p < .3 else
      [[1 if R.random() < p else 0 for _ in range(c)] for c in [ri(1, 7)] for _ in range(ri(1, 7))]])(R.random()), 400)
def dense(m, n, p): return [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
P(4016, "largestArea", [["mat", "number[][]"]], "number",
"""`mat` is a binary matrix. Pick two squares of the same side length `k`, each consisting only of cells equal to 1, that share no cell. Return the largest possible value of `k × k` (the area of one of the squares), or 0 if no two such squares exist.

Constraints: 1 ≤ m, n ≤ 100, mat[i][j] is 0 or 1.""", twosq,
 [[[[1, 1, 1, 0], [1, 1, 1, 1], [0, 0, 1, 1]]], [[[0, 1], [1, 0]]], [[[0, 0], [0, 1]]],
  [[[1]]], [[[1, 1]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]], [[[1, 1, 1, 1], [1, 1, 1, 1]]]] +
 [[dense(ri(5, 15), ri(5, 15), .85)] for _ in range(4)] +
 [[dense(100, 100, .97)], [[[1] * 60 for _ in range(30)]], [dense(40, 90, .99)]])

# ---------------- 4023 Elevator Minimum Total Waiting ----------------
def elev(n, start, requests):
    req = set(requests); pts = sorted(req | {start}); s = pts.index(start)
    tot = len(req); N = len(pts)
    w = [1 if p in req else 0 for p in pts]
    pre = [0]
    for x in w: pre.append(pre[-1] + x)
    INF = float("inf")
    # A[i][j]: at pts[i] having covered [i, j]; B[i][j]: at pts[j]
    A = {(s, s): 0}; B = {(s, s): 0}
    for length in range(1, N):
        nA = {}; nB = {}
        for i in range(max(0, s - length), s + 1):
            j = i + length
            if j >= N or j < s: continue
            rem_l = tot - (pre[j + 1] - pre[i + 1])     # unvisited before stepping to i
            rem_r = tot - (pre[j] - pre[i])             # unvisited before stepping to j
            best_a = INF; best_b = INF
            if (i + 1, j) in A:
                a, b = A[(i + 1, j)], B[(i + 1, j)]
                best_a = min(a + (pts[i + 1] - pts[i]) * rem_l, b + (pts[j] - pts[i]) * rem_l)
            if (i, j - 1) in A:
                a, b = A[(i, j - 1)], B[(i, j - 1)]
                best_b = min(a + (pts[j] - pts[i]) * rem_r, b + (pts[j] - pts[j - 1]) * rem_r)
            nA[(i, j)] = best_a; nB[(i, j)] = best_b
        A, B = nA, nB
    r = min(A[(0, N - 1)], B[(0, N - 1)])
    return r
def elev_b(n, start, requests):
    best = None
    for p in permutations(requests):
        t = 0; pos = start; seen = {}
        for f in p:
            if f in seen: continue
            lo, hi = min(pos, f), max(pos, f)
            for g in requests:
                if g not in seen and lo <= g <= hi: seen[g] = t + abs(g - pos)
            t += abs(f - pos); pos = f
        v = sum(seen.values())
        if best is None or v < best: best = v
    return best
def gen_e(k, n):
    return [n, ri(0, n - 1), R.sample(range(n), k)]
check(elev, elev_b, lambda: (lambda n: gen_e(ri(1, min(7, n)), n))(ri(1, 30)), 400)
P(4023, "minPenalty", [["n", "number"], ["start", "number"], ["requests", "number[]"]], "number",
"""A building has floors `0` to `n − 1`. An elevator stands at floor `start` at time 0, and in each second it can move one floor up or one floor down. Every floor in `requests` (all distinct) is waiting for the elevator from time 0; a request is served at the first moment the elevator is at that floor (at time 0 if it equals `start`).

The penalty is the sum of the serving times of all requests. Return the smallest possible penalty.

Constraints: 1 ≤ n ≤ 10⁹, 0 ≤ start < n, 1 ≤ requests.length ≤ 300, 0 ≤ requests[i] < n, all requests distinct.""", elev,
 [[6, 4, [1, 5]], [8, 3, [3, 7, 1]], [10, 5, [0, 2, 9]], [1, 0, [0]], [10**9, 0, [10**9 - 1]],
  [100, 50, [49, 51, 0, 99]], [10, 0, [9, 8, 7, 6, 5, 4, 3, 2, 1]]] +
 [gen_e(ri(5, 30), ri(40, 1000)) for _ in range(4)] +
 [gen_e(300, 10**9), gen_e(300, 1000), [10**9, 5 * 10**8, R.sample(range(10**9), 300)]])

dump(__file__)

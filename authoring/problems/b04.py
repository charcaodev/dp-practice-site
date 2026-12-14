from pk import *

def bin_grid(r, c, p):
    return [[1 if R.random() < p else 0 for _ in range(c)] for _ in range(r)]

def all_paths(m, n, ok):
    """all right/down paths from (0,0) to (m-1,n-1) through cells with ok(i,j); list of cell lists"""
    out = []
    def go(i, j, path):
        if not ok(i, j): return
        path.append((i, j))
        if i == m - 1 and j == n - 1: out.append(path[:])
        else:
            if i + 1 < m: go(i + 1, j, path)
            if j + 1 < n: go(i, j + 1, path)
        path.pop()
    go(0, 0, [])
    return out

# ---------------- 63 ----------------
def upo(g):
    m, n = len(g), len(g[0]); d = [0] * n; d[0] = 1
    for i in range(m):
        for j in range(n):
            if g[i][j]: d[j] = 0
            elif j: d[j] += d[j - 1]
    return d[-1]
def upo_b(g): return len(all_paths(len(g), len(g[0]), lambda i, j: g[i][j] == 0))
def obst(r, c, p):
    return [[1 if R.random() < p else 0 for _ in range(c)] for _ in range(r)]
check(upo, upo_b, lambda: [obst(ri(1, 5), ri(1, 5), .25)])
P(63, "uniquePathsWithObstacles", [["obstacleGrid", "number[][]"]], "number",
"""A robot starts in the top-left cell of a grid and must reach the bottom-right cell, moving only right or down. Cells holding 1 are blocked and cannot be entered; cells holding 0 are free. Return the number of different routes (0 if none exists, including when the start or end cell is blocked).

Constraints: 1 ≤ rows, cols ≤ 16, obstacleGrid[i][j] is 0 or 1.""", upo,
 [[[[0, 0, 0], [0, 1, 0], [0, 0, 0]]], [[[0, 1], [0, 0]]], [[[1]]], [[[0]]], [[[0, 0], [0, 1]]], [[[0] * 16 for _ in range(16)]]] +
 [[obst(r, c, p)] for r, c, p in [(1, 10, .0), (10, 1, .1), (8, 12, .15), (16, 16, .1), (16, 16, .2), (12, 16, .05)]])

# ---------------- 85 ----------------
def maxrect(mat):
    n = len(mat[0]); h = [0] * n; best = 0
    for row in mat:
        for j in range(n): h[j] = h[j] + 1 if row[j] else 0
        st = []
        for j in range(n + 1):
            cur = h[j] if j < n else 0
            while st and h[st[-1]] >= cur:
                hh = h[st.pop()]; w = j - (st[-1] + 1 if st else 0); best = max(best, hh * w)
            st.append(j)
    return best
def maxrect_b(mat):
    m, n = len(mat), len(mat[0]); best = 0
    for a in range(m):
        for b in range(a, m):
            for c in range(n):
                for d in range(c, n):
                    if all(mat[i][j] for i in range(a, b + 1) for j in range(c, d + 1)): best = max(best, (b - a + 1) * (d - c + 1))
    return best
check(maxrect, maxrect_b, lambda: [bin_grid(ri(1, 5), ri(1, 5), .7)])
P(85, "maximalRectangle", [["matrix", "number[][]"]], "number",
"""`matrix` is filled with 0s and 1s. Return the area of the largest axis-aligned rectangle made only of 1s (0 if there are no 1s).

Constraints: 1 ≤ rows, cols ≤ 100.""", maxrect,
 [[[[1, 0, 1, 0, 0], [1, 0, 1, 1, 1], [1, 1, 1, 1, 1], [1, 0, 0, 1, 0]]], [[[0]]], [[[1, 1], [1, 1]]], [[[1]]], [[[0, 0, 0]]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(1, 30, .8), (30, 1, .8), (10, 10, .7), (40, 50, .85), (100, 100, .9)]])

# ---------------- 174 ----------------
def dungeon(g):
    m, n = len(g), len(g[0]); INF = 10**18
    d = [[INF] * (n + 1) for _ in range(m + 1)]; d[m][n - 1] = d[m - 1][n] = 1
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            d[i][j] = max(1, min(d[i + 1][j], d[i][j + 1]) - g[i][j])
    return d[0][0]
def dungeon_b(g):
    best = 10**18
    for p in all_paths(len(g), len(g[0]), lambda i, j: True):
        s = 0; low = 0
        for i, j in p: s += g[i][j]; low = min(low, s)
        best = min(best, 1 - low)
    return best
check(dungeon, dungeon_b, lambda: [grid(ri(1, 4), ri(1, 4), -10, 6)])
P(174, "calculateMinimumHP", [["dungeon", "number[][]"]], "number",
"""A knight starts in the top-left room of a grid and must reach the bottom-right room, moving only right or down. Entering a room (including the first and last) adds `dungeon[i][j]` to his health, which may be negative. If his health ever drops to 0 or below, he dies. Return the smallest positive starting health that lets him reach the last room alive along some route.

Constraints: 1 ≤ rows, cols ≤ 200, −1000 ≤ dungeon[i][j] ≤ 1000.""", dungeon,
 [[[[-2, -3, 3], [-5, -10, 1], [10, 30, -5]]], [[[0]]], [[[5, -20], [-3, 4]]], [[[-7]]], [[[100]]]] +
 [[grid(r, c, -1000, 1000)] for r, c in [(1, 20, ), (20, 1), (8, 9), (30, 40), (80, 80)]])

# ---------------- 329 ----------------
D4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]
def lip(g):
    m, n = len(g), len(g[0])
    cells = sorted((g[i][j], i, j) for i in range(m) for j in range(n))
    d = [[1] * n for _ in range(m)]; best = 0
    for v, i, j in cells:
        for a, b in D4:
            x, y = i + a, j + b
            if 0 <= x < m and 0 <= y < n and g[x][y] < v: d[i][j] = max(d[i][j], d[x][y] + 1)
        best = max(best, d[i][j])
    return best
def lip_b(g):
    m, n = len(g), len(g[0])
    def go(i, j):
        r = 1
        for a, b in D4:
            x, y = i + a, j + b
            if 0 <= x < m and 0 <= y < n and g[x][y] > g[i][j]: r = max(r, 1 + go(x, y))
        return r
    return max(go(i, j) for i in range(m) for j in range(n))
check(lip, lip_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 9)])
P(329, "longestIncreasingPath", [["matrix", "number[][]"]], "number",
"""From any cell of `matrix` you may step to an up, down, left or right neighbour, but only if the neighbour holds a strictly larger value. Return the number of cells on the longest such path.

Constraints: 1 ≤ rows, cols ≤ 60, 0 ≤ matrix[i][j] ≤ 1000.""", lip,
 [[[[9, 9, 4], [6, 6, 8], [2, 1, 1]]], [[[3, 4, 5], [3, 2, 6], [2, 2, 1]]], [[[1]]], [[[7, 7], [7, 7]]], [[list(range(20))]]] +
 [[grid(r, c, 0, 1000)] for r, c in [(5, 5), (20, 1), (30, 30)]] + [[[[i * 60 + (j if i % 2 == 0 else 59 - j) for j in range(60)] for i in range(60)]], [grid(60, 60, 0, 99)]])

# ---------------- 361 ----------------
def bomb(g):
    m, n = len(g), len(g[0]); best = 0; row = 0; col = [0] * n
    for i in range(m):
        for j in range(n):
            if j == 0 or g[i][j - 1] == 'W':
                row = 0; k = j
                while k < n and g[i][k] != 'W': row += g[i][k] == 'E'; k += 1
            if i == 0 or g[i - 1][j] == 'W':
                col[j] = 0; k = i
                while k < m and g[k][j] != 'W': col[j] += g[k][j] == 'E'; k += 1
            if g[i][j] == '0': best = max(best, row + col[j])
    return best
def bomb_b(g):
    m, n = len(g), len(g[0]); best = 0
    for i in range(m):
        for j in range(n):
            if g[i][j] != '0': continue
            c = 0
            for a, b in D4:
                x, y = i + a, j + b
                while 0 <= x < m and 0 <= y < n and g[x][y] != 'W':
                    c += g[x][y] == 'E'; x += a; y += b
            best = max(best, c)
    return best
def wgrid(r, c): return ["".join(R.choice("00EEW") for _ in range(c)) for _ in range(r)]
check(bomb, bomb_b, lambda: [wgrid(ri(1, 5), ri(1, 5))])
P(361, "maxKilledEnemies", [["grid", "string[]"]], "number",
"""Each string of `grid` is a row; each character is `'W'` (wall), `'E'` (enemy) or `'0'` (empty). You may place one bomb on an empty cell. It destroys every enemy in the same row and the same column, but its blast stops at the first wall in each of the four directions. Return the most enemies one bomb can destroy (0 if there is no empty cell).

Constraints: 1 ≤ rows, cols ≤ 120.""", bomb,
 [[["0E00", "E0WE", "0E00"]], [["WWW", "000", "EEE"]], [["E"]], [["0"]], [["EW0E"]]] +
 [[wgrid(r, c)] for r, c in [(1, 30), (30, 1), (6, 7), (40, 40), (120, 120)]])

# ---------------- 542 ----------------
def upd(mat):
    m, n = len(mat), len(mat[0]); d = [[-1] * n for _ in range(m)]; q = deque()
    for i in range(m):
        for j in range(n):
            if mat[i][j] == 0: d[i][j] = 0; q.append((i, j))
    while q:
        i, j = q.popleft()
        for a, b in D4:
            x, y = i + a, j + b
            if 0 <= x < m and 0 <= y < n and d[x][y] < 0: d[x][y] = d[i][j] + 1; q.append((x, y))
    return d
def upd_b(mat):
    m, n = len(mat), len(mat[0]); z = [(i, j) for i in range(m) for j in range(n) if mat[i][j] == 0]
    return [[min(abs(i - a) + abs(j - b) for a, b in z) for j in range(n)] for i in range(m)]
def zgrid(r, c, p):
    g = bin_grid(r, c, p); g[ri(0, r - 1)][ri(0, c - 1)] = 0; return g
check(upd, upd_b, lambda: [zgrid(ri(1, 5), ri(1, 5), .7)])
P(542, "updateMatrix", [["mat", "number[][]"]], "number[][]",
"""`mat` is filled with 0s and 1s and contains at least one 0. For every cell, find the distance to the nearest cell holding 0, where one step moves to an up, down, left or right neighbour. Return a matrix of the same shape holding these distances.

Constraints: 1 ≤ rows, cols ≤ 60.""", upd,
 [[[[0, 0, 0], [0, 1, 0], [0, 0, 0]]], [[[0, 0, 0], [0, 1, 0], [1, 1, 1]]], [[[0]]], [[[1, 1, 1, 1, 0]]]] +
 [[zgrid(r, c, p)] for r, c, p in [(20, 1, .6), (5, 6, .5), (15, 20, .8), (40, 40, .9), (50, 50, .97), (50, 50, 1.0)]])

# ---------------- 562 ----------------
D8 = [(0, 1), (1, 0), (1, 1), (1, -1)]
def lline(mat):
    m, n = len(mat), len(mat[0]); best = 0
    prev = [[0] * 4 for _ in range(n + 2)]
    for i in range(m):
        cur = [[0] * 4 for _ in range(n + 2)]
        for j in range(n):
            if mat[i][j]:
                c = cur[j + 1]
                c[0] = cur[j][0] + 1; c[1] = prev[j + 1][1] + 1; c[2] = prev[j][2] + 1; c[3] = prev[j + 2][3] + 1
                best = max(best, max(c))
        prev = cur
    return best
def lline_b(mat):
    m, n = len(mat), len(mat[0]); best = 0
    for i in range(m):
        for j in range(n):
            for a, b in D8:
                k = 0; x, y = i, j
                while 0 <= x < m and 0 <= y < n and mat[x][y]: k += 1; x += a; y += b
                best = max(best, k)
    return best
check(lline, lline_b, lambda: [bin_grid(ri(1, 5), ri(1, 5), .6)])
P(562, "longestLine", [["mat", "number[][]"]], "number",
"""`mat` is filled with 0s and 1s. Return the length of the longest straight run of consecutive 1s, where a run may go horizontally, vertically, diagonally or anti-diagonally.

Constraints: 1 ≤ rows, cols ≤ 100.""", lline,
 [[[[0, 1, 1, 0], [0, 1, 1, 0], [0, 0, 0, 1]]], [[[1, 1, 1, 1], [0, 1, 1, 0], [0, 0, 0, 1]]], [[[0]]], [[[1]]], [[[0, 0, 1], [0, 1, 0], [1, 0, 0]]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(1, 40, .8), (40, 1, .8), (8, 8, .6), (50, 50, .7), (100, 100, .75)]])

# ---------------- 576 ----------------
def paths_out(m, n, mx, r, c):
    d = [[0] * n for _ in range(m)]; d[r][c] = 1; tot = 0
    for _ in range(mx):
        e = [[0] * n for _ in range(m)]
        for i in range(m):
            for j in range(n):
                v = d[i][j]
                if not v: continue
                for a, b in D4:
                    x, y = i + a, j + b
                    if 0 <= x < m and 0 <= y < n: e[x][y] = (e[x][y] + v) % MOD
                    else: tot += v
        d = e
    return tot % MOD
def paths_out_b(m, n, mx, r, c):
    if r < 0 or r >= m or c < 0 or c >= n: return 1
    if mx == 0: return 0
    return sum(paths_out_b(m, n, mx - 1, r + a, c + b) for a, b in D4)
def g576():
    m, n = ri(1, 4), ri(1, 4); return [m, n, ri(0, 6), ri(0, m - 1), ri(0, n - 1)]
check(paths_out, paths_out_b, g576)
P(576, "findPaths", [["m", "number"], ["n", "number"], ["maxMove", "number"], ["startRow", "number"], ["startColumn", "number"]], "number",
"""A ball sits in cell (`startRow`, `startColumn`) of an `m × n` grid. In one move it goes to one of the four neighbouring cells, possibly crossing the border and leaving the grid, after which it stops. Count the move sequences of at most `maxMove` moves that end with the ball leaving the grid. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ m, n ≤ 50, 0 ≤ maxMove ≤ 50, 0 ≤ startRow < m, 0 ≤ startColumn < n.""", paths_out,
 [[2, 2, 2, 0, 0], [1, 3, 3, 0, 1], [3, 3, 0, 1, 1], [1, 1, 1, 0, 0], [5, 5, 1, 2, 2], [8, 7, 16, 1, 5], [50, 50, 50, 25, 25], [10, 40, 50, 3, 0], [50, 50, 50, 0, 49]])

# ---------------- 741 ----------------
def cherry(g):
    n = len(g); NEG = -10**9
    d = [[NEG] * n for _ in range(n)]; d[0][0] = g[0][0]
    for t in range(1, 2 * n - 1):
        e = [[NEG] * n for _ in range(n)]
        for r1 in range(max(0, t - n + 1), min(n - 1, t) + 1):
            c1 = t - r1
            if g[r1][c1] < 0: continue
            for r2 in range(r1, min(n - 1, t) + 1):
                c2 = t - r2
                if g[r2][c2] < 0: continue
                b = max(d[r1][r2], d[r1 - 1][r2] if r1 else NEG, d[r1][r2 - 1] if r2 else NEG, d[r1 - 1][r2 - 1] if r1 and r2 else NEG)
                if b <= NEG // 2: continue
                e[r1][r2] = b + g[r1][c1] + (g[r2][c2] if r2 != r1 else 0)
        d = e
    return max(0, d[n - 1][n - 1])
def cherry_b(g):
    n = len(g); ps = all_paths(n, n, lambda i, j: g[i][j] >= 0)
    best = 0
    for p in ps:
        for q in ps:
            best = max(best, sum(g[i][j] for i, j in set(p) | set(q)))
    return best
def cgrid(n, p):
    g = [[R.choice([0, 1, 1, -1]) if R.random() < p else R.choice([0, 1]) for _ in range(n)] for _ in range(n)]
    g[0][0] = R.choice([0, 1]); g[-1][-1] = R.choice([0, 1]); return g
check(cherry, cherry_b, lambda: [cgrid(ri(1, 4), .5)])
P(741, "cherryPickup", [["grid", "number[][]"]], "number",
"""`grid` is `n × n`. A cell holds 1 (a cherry), 0 (empty) or −1 (a thorn you cannot enter). Walk from the top-left cell to the bottom-right cell moving only right or down, then walk back to the top-left moving only left or up. Every cherry on a visited cell is collected once (the cell becomes empty). Return the most cherries you can collect, or 0 if no valid round trip exists.

Constraints: 1 ≤ n ≤ 35, grid[i][j] ∈ {−1, 0, 1}, grid[0][0] ≠ −1, grid[n−1][n−1] ≠ −1.""", cherry,
 [[[[0, 1, -1], [1, 0, -1], [1, 1, 1]]], [[[1, 1, -1], [1, -1, 1], [-1, 1, 1]]], [[[1]]], [[[0]]], [[[1, 1], [1, 1]]]] +
 [[cgrid(n, p)] for n, p in [(5, .3), (8, .4), (15, .3), (25, .2), (35, .15)]])

# ---------------- 750 ----------------
def corner(g):
    masks = [int("".join(map(str, row)), 2) for row in g]; t = 0
    for i in range(len(g)):
        for j in range(i + 1, len(g)):
            c = bin(masks[i] & masks[j]).count("1"); t += c * (c - 1) // 2
    return t
def corner_b(g):
    m, n = len(g), len(g[0]); t = 0
    for a in range(m):
        for b in range(a + 1, m):
            for c in range(n):
                for d in range(c + 1, n):
                    t += g[a][c] and g[a][d] and g[b][c] and g[b][d]
    return t
check(corner, corner_b, lambda: [bin_grid(ri(1, 5), ri(1, 5), .6)])
P(750, "countCornerRectangles", [["grid", "number[][]"]], "number",
"""`grid` is filled with 0s and 1s. Count the axis-aligned rectangles whose four corner cells all hold 1. The corners must be four distinct cells (two different rows and two different columns); only the corners matter.

Constraints: 1 ≤ rows, cols ≤ 120.""", corner,
 [[[[1, 0, 0, 1, 0], [0, 0, 1, 0, 1], [0, 0, 0, 1, 0], [1, 0, 1, 0, 1]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]], [[[1, 1, 1, 1]]], [[[1]]], [[[1, 0], [0, 1]]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(30, 1, .9), (6, 7, .5), (40, 40, .5), (120, 120, .6)]])

# ---------------- 764 ----------------
def plus(n, mines):
    bad = set(map(tuple, mines)); g = [[0 if (i, j) in bad else 1 for j in range(n)] for i in range(n)]
    d = [[n] * n for _ in range(n)]
    for i in range(n):
        for rng in (range(n), range(n - 1, -1, -1)):
            k = 0
            for j in rng: k = k + 1 if g[i][j] else 0; d[i][j] = min(d[i][j], k)
            k = 0
            for j in rng: k = k + 1 if g[j][i] else 0; d[j][i] = min(d[j][i], k)
    return max(max(r) for r in d)
def plus_b(n, mines):
    bad = set(map(tuple, mines)); best = 0
    for i in range(n):
        for j in range(n):
            k = 0
            while all(0 <= x < n and 0 <= y < n and (x, y) not in bad for x, y in [(i + k, j), (i - k, j), (i, j + k), (i, j - k)]): k += 1
            best = max(best, k)
    return best
def mk764(n, cnt):
    cells = R.sample([(i, j) for i in range(n) for j in range(n)], min(cnt, n * n)); return [n, [list(c) for c in cells]]
check(plus, plus_b, lambda: mk764(ri(1, 6), ri(0, 10)))
P(764, "orderOfLargestPlusSign", [["n", "number"], ["mines", "number[][]"]], "number",
"""Start with an `n × n` grid of 1s, then set to 0 every cell `[x, y]` listed in `mines` (all listed cells are distinct). A plus sign of order `k` is a centre cell of 1 together with `k − 1` consecutive 1s going up, down, left and right from it (so order 1 is a single 1). Return the largest order of a plus sign in the grid, or 0 if the grid has no 1.

Constraints: 1 ≤ n ≤ 150, 0 ≤ mines.length ≤ min(n², 600), 0 ≤ x, y < n.""", plus,
 [[5, [[4, 2]]], [1, [[0, 0]]], [3, []], [1, []], [2, [[0, 0], [1, 1]]], [4, [[i, j] for i in range(4) for j in range(4)]]] +
 [mk764(n, c) for n, c in [(10, 15), (30, 100), (80, 300), (150, 600), (150, 50)]])

# ---------------- 799 ----------------
def champ(poured, qr, qg):
    row = [float(poured)]
    for _ in range(qr):
        nxt = [0.0] * (len(row) + 1)
        for i, v in enumerate(row):
            ex = max(0.0, v - 1) / 2; nxt[i] += ex; nxt[i + 1] += ex
        row = nxt
    return round(min(1.0, row[qg]), 9)
assert champ(1, 1, 1) == 0 and champ(2, 1, 1) == 0.5 and champ(4, 2, 1) == 0.5 and champ(4, 2, 0) == 0.25 and champ(100000009, 33, 17) == 1.0
assert champ(6, 3, 0) == 0 and champ(5, 2, 0) == 0.5 and champ(5, 2, 1) == 1.0
P(799, "champagneTower", [["poured", "number"], ["query_row", "number"], ["query_glass", "number"]], "number",
"""Glasses are stacked in a pyramid: row `r` (0-indexed) has `r + 1` glasses, and each glass holds exactly one cup. `poured` cups are poured into the single top glass. Whenever a glass holds more than one cup, the surplus is split equally between the two glasses directly beneath it (glass `j` of row `r` overflows into glasses `j` and `j + 1` of row `r + 1`). Return how full glass `query_glass` of row `query_row` is, as a number between 0 and 1. Answers within 10⁻⁵ are accepted.

Constraints: 0 ≤ poured ≤ 10⁹, 0 ≤ query_glass ≤ query_row < 100.""", champ,
 [[1, 1, 1], [2, 1, 1], [100000009, 33, 17], [0, 0, 0], [1, 0, 0], [4, 2, 1], [25, 6, 1], [1000, 50, 25], [1000000000, 99, 0], [7, 3, 3], [300, 20, 10]], cmp="float")

# ---------------- 931 ----------------
def mfp(g):
    n = len(g); d = g[0][:]
    for i in range(1, n):
        d = [g[i][j] + min(d[max(0, j - 1):j + 2]) for j in range(n)]
    return min(d)
def mfp_b(g):
    n = len(g)
    def go(i, j): return g[i][j] + (0 if i == n - 1 else min(go(i + 1, k) for k in (j - 1, j, j + 1) if 0 <= k < n))
    return min(go(0, j) for j in range(n))
check(mfp, mfp_b, lambda: (lambda n: [grid(n, n, -20, 20)])(ri(1, 5)))
P(931, "minFallingPathSum", [["matrix", "number[][]"]], "number",
"""`matrix` is `n × n`. A falling path picks one cell in the first row and then, in each next row, a cell whose column differs from the previous column by at most 1. Return the smallest possible sum of a falling path.

Constraints: 1 ≤ n ≤ 70, −100 ≤ matrix[i][j] ≤ 100.""", mfp,
 [[[[2, 1, 3], [6, 5, 4], [7, 8, 9]]], [[[-19, 57], [-40, -5]]], [[[7]]], [[[1, 1], [1, 1]]]] +
 [[grid(n, n, -100, 100)] for n in (3, 6, 20, 45, 70)])

# ---------------- 1139 ----------------
def border(g):
    m, n = len(g), len(g[0])
    L = [[0] * (n + 1) for _ in range(m + 1)]; U = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m):
        for j in range(n):
            if g[i][j]: L[i + 1][j + 1] = L[i + 1][j] + 1; U[i + 1][j + 1] = U[i][j + 1] + 1
    best = 0
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            k = min(L[i][j], U[i][j])
            while k > best:
                if U[i][j - k + 1] >= k and L[i - k + 1][j] >= k: best = k; break
                k -= 1
    return best * best
def border_b(g):
    m, n = len(g), len(g[0]); best = 0
    for i in range(m):
        for j in range(n):
            for k in range(1, min(m - i, n - j) + 1):
                cells = [(i, j + t) for t in range(k)] + [(i + k - 1, j + t) for t in range(k)] + [(i + t, j) for t in range(k)] + [(i + t, j + k - 1) for t in range(k)]
                if all(g[x][y] for x, y in cells): best = max(best, k * k)
    return best
check(border, border_b, lambda: [bin_grid(ri(1, 6), ri(1, 6), .75)])
P(1139, "largest1BorderedSquare", [["grid", "number[][]"]], "number",
"""`grid` is filled with 0s and 1s. Find the largest square sub-grid whose border cells (its outermost ring) all hold 1; the inside may hold anything. Return the number of cells in that square, or 0 if the grid has no 1.

Constraints: 1 ≤ rows, cols ≤ 100.""", border,
 [[[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[[1, 1, 0, 0]]], [[[0]]], [[[1]]], [[[1, 1], [1, 0]]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(1, 20, .9), (7, 8, .8), (30, 30, .9), (60, 70, .93), (100, 100, .97)]])

# ---------------- 1162 ----------------
def far_land(g):
    n = len(g); q = deque((i, j) for i in range(n) for j in range(n) if g[i][j])
    if len(q) in (0, n * n): return -1
    d = [[0 if g[i][j] else -1 for j in range(n)] for i in range(n)]; best = 0
    while q:
        i, j = q.popleft()
        for a, b in D4:
            x, y = i + a, j + b
            if 0 <= x < n and 0 <= y < n and d[x][y] < 0: d[x][y] = d[i][j] + 1; best = d[x][y]; q.append((x, y))
    return best
def far_land_b(g):
    n = len(g); L = [(i, j) for i in range(n) for j in range(n) if g[i][j]]
    W = [(i, j) for i in range(n) for j in range(n) if not g[i][j]]
    if not L or not W: return -1
    return max(min(abs(i - a) + abs(j - b) for a, b in L) for i, j in W)
check(far_land, far_land_b, lambda: (lambda n: [bin_grid(n, n, R.choice([.05, .2, .5, .9]))])(ri(1, 6)))
P(1162, "maxDistance", [["grid", "number[][]"]], "number",
"""`grid` is an `n × n` map where 1 is land and 0 is water. For each water cell, take its Manhattan distance (|r1 − r2| + |c1 − c2|) to the nearest land cell. Return the largest of these values, or −1 if the grid has no land or no water.

Constraints: 1 ≤ n ≤ 100.""", far_land,
 [[[[1, 0, 1], [0, 0, 0], [1, 0, 1]]], [[[1, 0, 0], [0, 0, 0], [0, 0, 0]]], [[[1, 1], [1, 1]]], [[[0]]], [[[0, 0], [0, 0]]]] +
 [[bin_grid(n, n, p)] for n, p in [(5, .2), (20, .05), (50, .01), (100, .002), (60, .3)]])

# ---------------- 1277 ----------------
def csq(g):
    m, n = len(g), len(g[0]); d = [[0] * (n + 1) for _ in range(m + 1)]; t = 0
    for i in range(m):
        for j in range(n):
            if g[i][j]: d[i + 1][j + 1] = 1 + min(d[i][j], d[i][j + 1], d[i + 1][j]); t += d[i + 1][j + 1]
    return t
def csq_b(g):
    m, n = len(g), len(g[0]); t = 0
    for i in range(m):
        for j in range(n):
            for k in range(1, min(m - i, n - j) + 1):
                t += all(g[x][y] for x in range(i, i + k) for y in range(j, j + k))
    return t
check(csq, csq_b, lambda: [bin_grid(ri(1, 5), ri(1, 5), .75)])
P(1277, "countSquares", [["matrix", "number[][]"]], "number",
"""`matrix` is filled with 0s and 1s. Count the square sub-grids (of every size) that contain only 1s.

Constraints: 1 ≤ rows, cols ≤ 120.""", csq,
 [[[[0, 1, 1, 1], [1, 1, 1, 1], [0, 1, 1, 1]]], [[[1, 0, 1], [1, 1, 0], [1, 1, 0]]], [[[0]]], [[[1]]], [[[1] * 10 for _ in range(10)]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(1, 30, .7), (8, 9, .7), (50, 40, .85), (120, 120, .9)]])

# ---------------- 1289 ----------------
def mfp2(g):
    n = len(g); d = g[0][:]
    for i in range(1, n):
        s = sorted(range(n), key=lambda j: d[j])
        a, b = s[0], (s[1] if n > 1 else s[0])
        d = [g[i][j] + (d[b] if j == a else d[a]) for j in range(n)]
    return min(d)
def mfp2_b(g):
    n = len(g)
    def go(i, p): return 0 if i == n else min(g[i][j] + go(i + 1, j) for j in range(n) if j != p)
    return go(0, -1)
check(mfp2, mfp2_b, lambda: (lambda n: [grid(n, n, -20, 20)])(ri(1, 5)))
P(1289, "minFallingPathSum", [["grid", "number[][]"]], "number",
"""`grid` is `n × n`. Pick exactly one cell in every row so that the cells picked in any two consecutive rows are in different columns. Return the smallest possible sum of the picked cells.

Constraints: 1 ≤ n ≤ 70, −99 ≤ grid[i][j] ≤ 99.""", mfp2,
 [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[7]]], [[[1, 2], [1, 2]]], [[[5, 5], [5, 5]]]] +
 [[grid(n, n, -99, 99)] for n in (3, 5, 20, 45, 70)])

# ---------------- 1301 ----------------
def pmax(board):
    n = len(board); NEG = -1
    s = [[NEG] * (n + 1) for _ in range(n + 1)]; c = [[0] * (n + 1) for _ in range(n + 1)]
    s[n - 1][n - 1] = 0; c[n - 1][n - 1] = 1
    for i in range(n - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            if (i, j) == (n - 1, n - 1) or board[i][j] == 'X': continue
            b = max(s[i + 1][j], s[i][j + 1], s[i + 1][j + 1])
            if b < 0: continue
            cnt = sum(c[x][y] for x, y in ((i + 1, j), (i, j + 1), (i + 1, j + 1)) if s[x][y] == b) % MOD
            s[i][j] = b + (int(board[i][j]) if board[i][j].isdigit() else 0); c[i][j] = cnt
    return [0, 0] if s[0][0] < 0 else [s[0][0], c[0][0]]
def pmax_b(board):
    n = len(board); res = []
    def go(i, j, acc):
        if i < 0 or j < 0 or board[i][j] == 'X': return
        if board[i][j].isdigit(): acc += int(board[i][j])
        if i == 0 and j == 0: res.append(acc); return
        go(i - 1, j, acc); go(i, j - 1, acc); go(i - 1, j - 1, acc)
    go(n - 1, n - 1, 0)
    if not res: return [0, 0]
    m = max(res); return [m, res.count(m)]
def mkboard(n, px):
    b = [[R.choice("X" if R.random() < px else "123456789") for _ in range(n)] for _ in range(n)]
    b[0][0] = "E"; b[-1][-1] = "S"; return ["".join(r) for r in b]
check(pmax, pmax_b, lambda: [mkboard(ri(2, 5), .25)])
P(1301, "pathsWithMaxScore", [["board", "string[]"]], "number[]",
"""`board` is an `n × n` square given as `n` strings. The bottom-right cell is `'S'` (start), the top-left cell is `'E'` (end), and every other cell is a digit `'1'`–`'9'` or `'X'` (blocked). From a cell you may move up, left, or diagonally up-left, never into a blocked cell. Moving from `'S'` to `'E'`, you collect the digits of the cells you pass through. Return `[best, ways]`: the largest total you can collect and the number of routes achieving it, the latter modulo 10⁹ + 7. If `'E'` cannot be reached, return `[0, 0]`.

Constraints: 2 ≤ n ≤ 100.""", pmax,
 [[["E23", "2X2", "12S"]], [["E12", "1X1", "21S"]], [["E11", "XXX", "11S"]], [["EX", "XS"]], [["E1", "1S"]]] +
 [[mkboard(n, p)] for n, p in [(5, .2), (12, .1), (30, .15), (60, .05), (100, .02), (100, 0)]])

# ---------------- 1444 ----------------
def pizza_ways(pizza, k):
    m, n = len(pizza), len(pizza[0])
    S = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m - 1, -1, -1):
        for j in range(n - 1, -1, -1):
            S[i][j] = (pizza[i][j] == 'A') + S[i + 1][j] + S[i][j + 1] - S[i + 1][j + 1]
    @lru_cache(None)
    def f(i, j, c):
        if S[i][j] == 0: return 0
        if c == 1: return 1
        t = 0
        for x in range(i + 1, m):
            if S[i][j] - S[x][j] > 0: t += f(x, j, c - 1)
        for y in range(j + 1, n):
            if S[i][j] - S[i][y] > 0: t += f(i, y, c - 1)
        return t % MOD
    r = f(0, 0, k); f.cache_clear(); return r
def pizza_b(pizza, k):
    def has(i0, j0, i1, j1): return any(pizza[i][j] == 'A' for i in range(i0, i1) for j in range(j0, j1))
    m, n = len(pizza), len(pizza[0])
    def go(i, j, c):
        if c == 1: return 1 if has(i, j, m, n) else 0
        t = 0
        for x in range(i + 1, m):
            if has(i, j, x, n): t += go(x, j, c - 1)
        for y in range(j + 1, n):
            if has(i, j, m, y): t += go(i, y, c - 1)
        return t
    return go(0, 0, k)
def mkpz(r, c, p): return ["".join("A" if R.random() < p else "." for _ in range(c)) for _ in range(r)]
check(pizza_ways, pizza_b, lambda: [mkpz(ri(1, 4), ri(1, 4), .5), ri(1, 4)])
P(1444, "ways", [["pizza", "string[]"], ["k", "number"]], "number",
"""A rectangular pizza is given as strings, one per row; `'A'` marks a cell with an apple and `'.'` an empty cell. You must cut it into `k` pieces with `k − 1` cuts. Each cut is a straight horizontal or vertical line between rows or columns of the remaining pizza: a horizontal cut hands out the part above it, a vertical cut hands out the part left of it, and you keep cutting the rest. The last remaining part is the final piece. Every piece must contain at least one apple. Return the number of ways to cut, modulo 10⁹ + 7 (two ways differ if some cut differs in direction or position).

Constraints: 1 ≤ rows, cols ≤ 20, 1 ≤ k ≤ 10.""", pizza_ways,
 [[["A..", "AAA", "..."], 3], [["A..", "AA.", "..."], 3], [["A..", "A..", "..."], 1], [["."], 1], [["A"], 2], [["AAAA"], 4]] +
 [[mkpz(r, c, p), k] for r, c, p, k in [(4, 5, .4, 3), (10, 10, .3, 5), (20, 20, .5, 10), (20, 20, .1, 8), (15, 20, .7, 10)]])

# ---------------- 1463 ----------------
def cp2(g):
    m, n = len(g), len(g[0]); NEG = -10**9
    d = [[NEG] * n for _ in range(n)]; d[0][n - 1] = g[0][0] + (g[0][n - 1] if n > 1 else 0)
    for i in range(1, m):
        e = [[NEG] * n for _ in range(n)]
        for a in range(n):
            for b in range(n):
                v = d[a][b]
                if v < 0: continue
                for x in (a - 1, a, a + 1):
                    if not 0 <= x < n: continue
                    for y in (b - 1, b, b + 1):
                        if 0 <= y < n:
                            w = v + g[i][x] + (g[i][y] if x != y else 0)
                            if w > e[x][y]: e[x][y] = w
        d = e
    return max(max(r) for r in d)
def cp2_b(g):
    m, n = len(g), len(g[0])
    def go(i, a, b):
        here = g[i][a] + (g[i][b] if a != b else 0)
        if i == m - 1: return here
        return here + max(go(i + 1, x, y) for x in (a - 1, a, a + 1) for y in (b - 1, b, b + 1) if 0 <= x < n and 0 <= y < n)
    return go(0, 0, n - 1)
check(cp2, cp2_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 9)])
P(1463, "cherryPickup", [["grid", "number[][]"]], "number",
"""`grid[i][j]` is the number of cherries in cell (i, j). Two robots start in the top row, one in the leftmost cell and one in the rightmost cell. At every step both robots move down one row, each to the column directly below or one column to the left or right (staying inside the grid), until they reach the bottom row. A robot collects all cherries in each cell it visits; if both robots are on the same cell, its cherries are counted once. Return the most cherries the two robots can collect together.

Constraints: 1 ≤ rows, cols ≤ 30, 0 ≤ grid[i][j] ≤ 100.""", cp2,
 [[[[3, 1, 1], [2, 5, 1], [1, 5, 5], [2, 1, 1]]], [[[1, 0, 0, 0, 0, 0, 1], [2, 0, 0, 0, 0, 3, 0], [2, 0, 9, 0, 0, 0, 0], [0, 3, 0, 5, 4, 0, 0], [1, 0, 2, 3, 0, 0, 6]]], [[[7]]], [[[4, 2]]], [[[5], [6], [7]]]] +
 [[grid(r, c, 0, 100)] for r, c in [(5, 5), (12, 9), (30, 30), (30, 20)]])

# ---------------- 1504 ----------------
def numsub(g):
    m, n = len(g), len(g[0]); h = [0] * n; t = 0
    for row in g:
        for j in range(n): h[j] = h[j] + 1 if row[j] else 0
        cnt = [0] * n; st = []
        for j in range(n):
            while st and h[st[-1]] >= h[j]: st.pop()
            if st: p = st[-1]; cnt[j] = cnt[p] + h[j] * (j - p)
            else: cnt[j] = h[j] * (j + 1)
            st.append(j); t += cnt[j]
    return t
def numsub_b(g):
    m, n = len(g), len(g[0]); t = 0
    for a in range(m):
        for b in range(a, m):
            for c in range(n):
                for d in range(c, n):
                    t += all(g[i][j] for i in range(a, b + 1) for j in range(c, d + 1))
    return t
check(numsub, numsub_b, lambda: [bin_grid(ri(1, 5), ri(1, 5), .7)])
P(1504, "numSubmat", [["mat", "number[][]"]], "number",
"""`mat` is filled with 0s and 1s. Count the axis-aligned rectangular sub-grids (of every size and position) that contain only 1s.

Constraints: 1 ≤ rows, cols ≤ 120.""", numsub,
 [[[[1, 0, 1], [1, 1, 0], [1, 1, 0]]], [[[0, 1, 1, 0], [0, 1, 1, 1], [1, 1, 1, 0]]], [[[0]]], [[[1]]], [[[1, 1, 1, 1, 1]]]] +
 [[bin_grid(r, c, p)] for r, c, p in [(20, 1, .8), (7, 8, .7), (50, 50, .85), (120, 120, .9)]])

# ---------------- 1594 ----------------
def mpp(g):
    m, n = len(g), len(g[0]); hi = [[0] * n for _ in range(m)]; lo = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            v = g[i][j]
            if i == 0 and j == 0: hi[i][j] = lo[i][j] = v; continue
            c = []
            if i: c += [hi[i - 1][j] * v, lo[i - 1][j] * v]
            if j: c += [hi[i][j - 1] * v, lo[i][j - 1] * v]
            hi[i][j], lo[i][j] = max(c), min(c)
    return -1 if hi[-1][-1] < 0 else hi[-1][-1] % MOD
def mpp_b(g):
    best = None
    for p in all_paths(len(g), len(g[0]), lambda i, j: True):
        pr = 1
        for i, j in p: pr *= g[i][j]
        best = pr if best is None else max(best, pr)
    return -1 if best < 0 else best % MOD
check(mpp, mpp_b, lambda: [grid(ri(1, 4), ri(1, 4), -4, 4)])
P(1594, "maxProductPath", [["grid", "number[][]"]], "number",
"""Walk from the top-left to the bottom-right cell of `grid`, moving only right or down. The product of a path is the product of all values on it (both ends included). Find the largest non-negative product over all paths and return it modulo 10⁹ + 7 (take the remainder only after choosing the maximum). If every path has a negative product, return −1.

Constraints: 1 ≤ rows, cols ≤ 15, −4 ≤ grid[i][j] ≤ 4.""", mpp,
 [[[[-1, -2, -3], [-2, -3, -3], [-3, -3, -2]]], [[[1, -2, 1], [1, -2, 1], [3, -4, 1]]], [[[1, 3], [0, -4]]], [[[-2]]], [[[0]]], [[[4] * 15 for _ in range(15)]]] +
 [[grid(r, c, lo, 4)] for r, c, lo in [(1, 10, -4), (6, 6, -4), (10, 12, -1), (15, 15, -4), (15, 15, -3)]])

# ---------------- 1937 ----------------
def mpts(pts):
    n = len(pts[0]); d = pts[0][:]
    for row in pts[1:]:
        L = [0] * n; best = -10**18
        for j in range(n): best = max(best - 1, d[j]); L[j] = best
        Rr = [0] * n; best = -10**18
        for j in range(n - 1, -1, -1): best = max(best - 1, d[j]); Rr[j] = best
        d = [row[j] + max(L[j], Rr[j]) for j in range(n)]
    return max(d)
def mpts_b(pts):
    m, n = len(pts), len(pts[0])
    def go(i, p): return 0 if i == m else max(pts[i][j] - (abs(j - p) if p >= 0 else 0) + go(i + 1, j) for j in range(n))
    return go(0, -1)
check(mpts, mpts_b, lambda: [grid(ri(1, 4), ri(1, 4), 0, 9)])
P(1937, "maxPoints", [["points", "number[][]"]], "number",
"""Pick exactly one cell in every row of the `m × n` matrix `points`. You gain `points[r][c]` for each picked cell, but for every pair of consecutive rows you lose `|c1 − c2|`, the distance between the columns picked in those two rows. Return the largest net total.

Constraints: 1 ≤ m, n, m · n ≤ 6000, 0 ≤ points[r][c] ≤ 10⁵.""", mpts,
 [[[[1, 2, 3], [1, 5, 1], [3, 1, 1]]], [[[1, 5], [2, 3], [4, 2]]], [[[7]]], [[[0, 0, 0, 100]]], [[[3], [4], [5]]]] +
 [[grid(r, c, 0, 100000)] for r, c in [(6, 6), (1, 50), (50, 1)]] + [[grid(r, c, 0, 30)] for r, c in [(20, 30), (60, 100), (3, 2000)]])

dump(__file__)

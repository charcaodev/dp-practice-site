from pk import *

D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def nb(r, c, m, n):
    for dr, dc in D4:
        a, b = r + dr, c + dc
        if 0 <= a < m and 0 <= b < n: yield a, b
def comps(g, ok):
    """BFS components of cells where ok(value) holds."""
    m, n = len(g), len(g[0]); seen = [[False] * n for _ in range(m)]; out = []
    for i in range(m):
        for j in range(n):
            if seen[i][j] or not ok(g[i][j]): continue
            seen[i][j] = True; q = [(i, j)]; k = 0
            while k < len(q):
                r, c = q[k]; k += 1
                for a, b in nb(r, c, m, n):
                    if not seen[a][b] and ok(g[a][b]): seen[a][b] = True; q.append((a, b))
            out.append(q)
    return out
class DSU:
    def __init__(s, n): s.p = list(range(n))
    def f(s, x):
        while s.p[x] != x: s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def u(s, a, b):
        a, b = s.f(a), s.f(b)
        if a == b: return False
        s.p[a] = b; return True
def dsu_groups(g, same):
    """union-find components over all cells; same(a, b) says neighbours join."""
    m, n = len(g), len(g[0]); d = DSU(m * n)
    for r in range(m):
        for c in range(n):
            if r + 1 < m and same(g[r][c], g[r + 1][c]): d.u(r * n + c, (r + 1) * n + c)
            if c + 1 < n and same(g[r][c], g[r][c + 1]): d.u(r * n + c, r * n + c + 1)
    gr = defaultdict(list)
    for r in range(m):
        for c in range(n): gr[d.f(r * n + c)].append((r, c))
    return list(gr.values())
def sgrid(r, c, p=0.5): return [["1" if R.random() < p else "0" for _ in range(c)] for _ in range(r)]
def bgrid(r, c, p=0.5): return [[1 if R.random() < p else 0 for _ in range(c)] for _ in range(r)]
def rsz(lo, hi): return ri(lo, hi), ri(lo, hi)

# ---------------- 200 Number of Islands ----------------
def islands(grid): return len(comps(grid, lambda v: v == "1"))
def islands_b(grid):
    return sum(1 for g in dsu_groups(grid, lambda a, b: a == b == "1") if grid[g[0][0]][g[0][1]] == "1")
check(islands, islands_b, lambda: [sgrid(*rsz(1, 6), R.random())])
P(200, "numIslands", [["grid", "string[][]"]], "number",
"""`grid` is a map where `"1"` is land and `"0"` is water. An island is a maximal group of land cells connected horizontally or vertically (not diagonally). Everything outside the grid is water.

Return the number of islands.

Constraints: 1 ≤ m, n ≤ 40, each `grid[i][j]` is `"0"` or `"1"`.""", islands,
 [[[["1", "1", "0"], ["0", "1", "0"], ["1", "0", "1"]]], [[["0"]]], [[["1", "0", "1", "0", "1"]]],
  [[["1"] * 4 for _ in range(3)]], [[["1", "0"], ["0", "1"]]]] +
 [[sgrid(*rsz(3, 12), R.random())] for _ in range(4)] + [[sgrid(40, 40, 0.45)], [sgrid(40, 40, 0.6)]])

# ---------------- 417 Pacific Atlantic Water Flow ----------------
def pacatl(heights):
    m, n = len(heights), len(heights[0])
    def reach(starts):
        seen = set(starts); q = list(starts)
        while q:
            r, c = q.pop()
            for a, b in nb(r, c, m, n):
                if (a, b) not in seen and heights[a][b] >= heights[r][c]: seen.add((a, b)); q.append((a, b))
        return seen
    P_ = reach([(0, j) for j in range(n)] + [(i, 0) for i in range(m)])
    A_ = reach([(m - 1, j) for j in range(n)] + [(i, n - 1) for i in range(m)])
    return sorted([list(x) for x in P_ & A_])
def pacatl_b(heights):
    m, n = len(heights), len(heights[0]); out = []
    for i in range(m):
        for j in range(n):
            seen = {(i, j)}; st = [(i, j)]; pa = at = False
            while st:
                r, c = st.pop()
                if r == 0 or c == 0: pa = True
                if r == m - 1 or c == n - 1: at = True
                for a, b in nb(r, c, m, n):
                    if (a, b) not in seen and heights[a][b] <= heights[r][c]: seen.add((a, b)); st.append((a, b))
            if pa and at: out.append([i, j])
    return sorted(out)
check(pacatl, pacatl_b, lambda: [grid(*rsz(1, 6), 0, ri(1, 5))])
P(417, "pacificAtlantic", [["heights", "number[][]"]], "number[][]",
"""`heights` is an `m × n` grid of land heights. The Pacific Ocean touches the top and left edges of the grid, and the Atlantic Ocean touches the bottom and right edges. Rain water can flow from a cell to a horizontally or vertically adjacent cell whose height is less than or equal to its own, and from any edge cell into the ocean bordering that edge.

Return the coordinates `[r, c]` of every cell from which water can reach both oceans, in any order.

Constraints: 1 ≤ m, n ≤ 40, 0 ≤ heights[i][j] ≤ 10⁵.""", pacatl,
 [[[[1, 2, 3], [8, 9, 4], [7, 6, 5]]], [[[3]]], [[[2, 1], [1, 2]]],
  [[[5, 5, 5], [5, 5, 5]]], [[[1, 2, 3, 4, 5]]], [[[0], [9], [0]]]] +
 [[grid(*rsz(3, 12), 0, ri(2, 20))] for _ in range(3)] +
 [[[[i + j for j in range(40)] for i in range(40)]], [grid(40, 40, 0, 6)], [grid(30, 30, 0, 10**5)]], cmp="sorted")

# ---------------- 463 Island Perimeter ----------------
def blob(m, n, k):
    """one connected land blob of about k cells with lakes filled in"""
    g = [[0] * n for _ in range(m)]; r, c = ri(0, m - 1), ri(0, n - 1); g[r][c] = 1; cells = [(r, c)]
    for _ in range(k - 1):
        r, c = R.choice(cells); a, b = R.choice(list(nb(r, c, m, n)) or [(r, c)])
        if not g[a][b]: g[a][b] = 1; cells.append((a, b))
    outside = set(); st = [(i, j) for i in range(m) for j in range(n) if (i in (0, m - 1) or j in (0, n - 1)) and not g[i][j]]
    outside.update(st)
    while st:
        r, c = st.pop()
        for a, b in nb(r, c, m, n):
            if not g[a][b] and (a, b) not in outside: outside.add((a, b)); st.append((a, b))
    for i in range(m):
        for j in range(n):
            if not g[i][j] and (i, j) not in outside: g[i][j] = 1
    return g
def perim(grid):
    m, n = len(grid), len(grid[0]); land = adj = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j]:
                land += 1
                if i + 1 < m and grid[i + 1][j]: adj += 1
                if j + 1 < n and grid[i][j + 1]: adj += 1
    return 4 * land - 2 * adj
def perim_b(grid):
    m, n = len(grid), len(grid[0]); t = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j]:
                for dr, dc in D4:
                    a, b = i + dr, j + dc
                    if not (0 <= a < m and 0 <= b < n) or not grid[a][b]: t += 1
    return t
check(perim, perim_b, lambda: (lambda m, n: [blob(m, n, ri(1, m * n))])(*rsz(1, 6)))
P(463, "islandPerimeter", [["grid", "number[][]"]], "number",
"""`grid` is a map where `1` is land and `0` is water. It contains exactly one island: the land cells form a single group connected horizontally or vertically, and the island has no lakes (every water cell is connected to the water around the grid). Each cell is a square of side 1.

Return the perimeter of the island.

Constraints: 1 ≤ m, n ≤ 50, there is exactly one island and no lakes.""", perim,
 [[[[0, 1, 0], [1, 1, 1], [0, 1, 0]]], [[[1]]], [[[1, 1], [1, 0]]],
  [[[1, 1, 1, 1]]], [[[1, 1], [1, 1]]], [[[0, 0], [0, 1]]]] +
 [(lambda m, n: [blob(m, n, ri(1, m * n))])(*rsz(3, 12)) for _ in range(3)] + [[blob(50, 50, 1500)], [blob(50, 50, 400)]])

# ---------------- 694 Number of Distinct Islands ----------------
def distinct(grid):
    m, n = len(grid), len(grid[0]); seen = set(); shapes = set()
    for i in range(m):
        for j in range(n):
            if grid[i][j] and (i, j) not in seen:
                sig = []; seen.add((i, j)); st = [(i, j, "o")]
                # iterative DFS signature with explicit backtrack markers
                def dfs(r, c):
                    for k, (dr, dc) in enumerate(D4):
                        a, b = r + dr, c + dc
                        if 0 <= a < m and 0 <= b < n and grid[a][b] and (a, b) not in seen:
                            seen.add((a, b)); sig.append(k); dfs(a, b); sig.append(9)
                dfs(i, j); shapes.add(tuple(sig))
    return len(shapes)
def distinct_b(grid):
    out = set()
    for comp in dsu_groups(grid, lambda a, b: a == b == 1):
        if not grid[comp[0][0]][comp[0][1]]: continue
        r0 = min(r for r, _ in comp); c0 = min(c for _, c in comp)
        out.add(frozenset((r - r0, c - c0) for r, c in comp))
    return len(out)
check(distinct, distinct_b, lambda: [bgrid(*rsz(1, 7), R.random())], 300)
P(694, "numDistinctIslands", [["grid", "number[][]"]], "number",
"""`grid` is a map where `1` is land and `0` is water. An island is a maximal group of land cells connected horizontally or vertically. Two islands have the same shape if one can be moved onto the other by translation only (no rotation or reflection).

Return the number of different island shapes.

Constraints: 1 ≤ m, n ≤ 50, each `grid[i][j]` is 0 or 1.""", distinct,
 [[[[1, 1, 0, 1, 1], [1, 0, 0, 1, 0], [0, 0, 0, 0, 0], [0, 1, 1, 0, 1]]], [[[0, 0], [0, 0]]],
  [[[1, 0, 0, 1], [1, 0, 1, 1], [0, 0, 0, 0], [0, 1, 1, 0]]], [[[1]]], [[[1, 0, 1, 0, 1]]], [[[1, 1], [1, 1]]]] +
 [[bgrid(*rsz(4, 12), R.random())] for _ in range(3)] + [[bgrid(50, 50, 0.35)], [bgrid(50, 50, 0.55)]])

# ---------------- 695 Max Area of Island ----------------
def maxarea(grid): return max([len(c) for c in comps(grid, lambda v: v == 1)], default=0)
def maxarea_b(grid):
    return max([len(g) for g in dsu_groups(grid, lambda a, b: a == b == 1) if grid[g[0][0]][g[0][1]]], default=0)
check(maxarea, maxarea_b, lambda: [bgrid(*rsz(1, 7), R.random())])
P(695, "maxAreaOfIsland", [["grid", "number[][]"]], "number",
"""`grid` is a map where `1` is land and `0` is water. An island is a maximal group of land cells connected horizontally or vertically, and its area is its number of cells.

Return the largest island area, or 0 if there is no land.

Constraints: 1 ≤ m, n ≤ 50, each `grid[i][j]` is 0 or 1.""", maxarea,
 [[[[1, 1, 0], [0, 1, 0], [1, 0, 1]]], [[[0, 0, 0]]], [[[1, 0, 1], [1, 0, 1], [1, 1, 1]]],
  [[[1]]], [[[1, 1], [1, 1]]], [[[1, 0], [0, 1]]]] +
 [[bgrid(*rsz(4, 12), R.random())] for _ in range(3)] + [[bgrid(50, 50, 0.5)], [bgrid(50, 50, 0.62)]])

# ---------------- 733 Flood Fill ----------------
def flood(image, sr, sc, color):
    old = image[sr][sc]
    if old == color: return image
    m, n = len(image), len(image[0]); image[sr][sc] = color; st = [(sr, sc)]
    while st:
        r, c = st.pop()
        for a, b in nb(r, c, m, n):
            if image[a][b] == old: image[a][b] = color; st.append((a, b))
    return image
def flood_b(image, sr, sc, color):
    for g in dsu_groups(image, lambda a, b: a == b):
        if (sr, sc) in g:
            for r, c in g: image[r][c] = color
    return image
def fgen(m, n, k):
    return [grid(m, n, 0, k), ri(0, m - 1), ri(0, n - 1), ri(0, k + 1)]
check(flood, flood_b, lambda: fgen(*rsz(1, 6), ri(0, 3)))
P(733, "floodFill", [["image", "number[][]"], ["sr", "number"], ["sc", "number"], ["color", "number"]], "number[][]",
"""`image` is a grid of pixel values. Starting at pixel `(sr, sc)`, repaint with `color` every pixel that has the same original value as `(sr, sc)` and is connected to it through a chain of horizontally or vertically adjacent pixels that all have that value (including `(sr, sc)` itself).

Return the image after repainting.

Constraints: 1 ≤ m, n ≤ 40, 0 ≤ image[i][j], color < 2¹⁶, 0 ≤ sr < m, 0 ≤ sc < n.""", flood,
 [[[[1, 1, 1], [1, 1, 0], [1, 0, 1]], 1, 1, 2], [[[0, 0], [0, 0]], 0, 0, 0], [[[3, 3, 5], [5, 3, 5]], 1, 2, 7],
  [[[9]], 0, 0, 4], [[[1, 2, 1, 2, 1]], 0, 2, 2], [[[0, 1], [1, 0]], 1, 0, 65535]] +
 [fgen(*rsz(3, 10), ri(1, 3)) for _ in range(3)] + [fgen(40, 40, 1), fgen(40, 40, 2)])

# ---------------- 827 Making A Large Island ----------------
def largest(grid):
    n = len(grid); m = len(grid[0]); lab = [[-1] * m for _ in range(n)]; size = []
    for k, comp in enumerate(comps(grid, lambda v: v == 1)):
        for r, c in comp: lab[r][c] = k
        size.append(len(comp))
    best = max(size, default=0)
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 0:
                ids = {lab[a][b] for a, b in nb(i, j, n, m) if lab[a][b] >= 0}
                best = max(best, 1 + sum(size[k] for k in ids))
    return best
def largest_b(grid):
    best = maxarea(grid)
    for i in range(len(grid)):
        for j in range(len(grid[0])):
            if grid[i][j] == 0:
                grid[i][j] = 1; best = max(best, maxarea_b(grid)); grid[i][j] = 0
    return best
check(largest, largest_b, lambda: [(lambda k: bgrid(k, k, R.random()))(ri(1, 5))])
P(827, "largestIsland", [["grid", "number[][]"]], "number",
"""`grid` is an `n × n` map where `1` is land and `0` is water. You may change at most one `0` into a `1`. An island is a maximal group of land cells connected horizontally or vertically.

Return the size of the largest island possible after the change.

Constraints: 1 ≤ n ≤ 50, each `grid[i][j]` is 0 or 1.""", largest,
 [[[[1, 0], [0, 1]]], [[[1, 1], [1, 1]]], [[[0, 0, 0], [0, 0, 0], [0, 0, 0]]],
  [[[0]]], [[[1]]], [[[1, 1, 0], [0, 0, 1], [1, 1, 1]]]] +
 [(lambda k: [bgrid(k, k, R.random())])(ri(4, 12)) for _ in range(3)] + [[bgrid(50, 50, 0.5)], [bgrid(50, 50, 0.3)]])

# ---------------- 1020 Number of Enclaves ----------------
def enclaves(grid):
    m, n = len(grid), len(grid[0])
    return sum(len(c) for c in comps(grid, lambda v: v == 1)
               if not any(r in (0, m - 1) or c_ in (0, n - 1) for r, c_ in c))
def enclaves_b(grid):
    m, n = len(grid), len(grid[0]); t = 0
    for i in range(m):
        for j in range(n):
            if not grid[i][j]: continue
            seen = {(i, j)}; st = [(i, j)]; esc = False
            while st:
                r, c = st.pop()
                if r in (0, m - 1) or c in (0, n - 1): esc = True; break
                for a, b in nb(r, c, m, n):
                    if grid[a][b] and (a, b) not in seen: seen.add((a, b)); st.append((a, b))
            t += not esc
    return t
check(enclaves, enclaves_b, lambda: [bgrid(*rsz(1, 7), R.random())])
P(1020, "numEnclaves", [["grid", "number[][]"]], "number",
"""`grid` is a map where `1` is land and `0` is water. From a land cell you may walk to a horizontally or vertically adjacent land cell, or step off the grid if the cell is on its boundary.

Return the number of land cells from which it is impossible to step off the grid.

Constraints: 1 ≤ m, n ≤ 50, each `grid[i][j]` is 0 or 1.""", enclaves,
 [[[[0, 0, 0, 0], [1, 0, 1, 0], [0, 1, 1, 0], [0, 0, 0, 0]]], [[[0, 1, 0], [0, 1, 0], [0, 0, 0]]],
  [[[1, 1, 1], [1, 1, 1], [1, 1, 1]]], [[[1]]], [[[0, 0, 0], [0, 1, 0], [0, 0, 0]]], [[[1, 0, 1, 0, 1]]]] +
 [[bgrid(*rsz(4, 12), R.random())] for _ in range(3)] + [[bgrid(50, 50, 0.5)], [bgrid(50, 50, 0.6)]])

# ---------------- 1034 Coloring A Border ----------------
def border(grid, row, col, color):
    m, n = len(grid), len(grid[0]); old = grid[row][col]
    comp = None
    for c in comps(grid, lambda v: v == old):
        if (row, col) in set(c): comp = c; break
    cs = set(comp)
    edge = [(r, c) for r, c in comp if r in (0, m - 1) or c in (0, n - 1) or any((a, b) not in cs for a, b in nb(r, c, m, n))]
    for r, c in edge: grid[r][c] = color
    return grid
def border_b(grid, row, col, color):
    m, n = len(grid), len(grid[0]); g = [r[:] for r in grid]
    for comp in dsu_groups(grid, lambda a, b: a == b):
        if (row, col) not in comp: continue
        cs = set(comp)
        for r, c in comp:
            if sum((r + dr, c + dc) in cs for dr, dc in D4) < 4: g[r][c] = color
    return g
def bgen(m, n, k): return [grid(m, n, 1, k), ri(0, m - 1), ri(0, n - 1), ri(1, k + 1)]
check(border, border_b, lambda: bgen(*rsz(1, 6), ri(1, 3)))
P(1034, "colorBorder", [["grid", "number[][]"], ["row", "number"], ["col", "number"], ["color", "number"]], "number[][]",
"""`grid` is a grid of colours. The *component* of cell `(row, col)` is the set of cells with the same colour as it that are connected to it through horizontally or vertically adjacent cells of that colour. A cell of the component is on its *border* if it lies on the edge of the grid or has a horizontally or vertically adjacent cell outside the component.

Paint every border cell of the component of `(row, col)` with `color` (decide which cells are border cells before painting any) and return the grid.

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ grid[i][j], color ≤ 1000, 0 ≤ row < m, 0 ≤ col < n.""", border,
 [[[[1, 1, 1], [1, 1, 1], [1, 1, 1]], 1, 1, 2], [[[1, 2], [2, 2]], 0, 0, 3], [[[2, 2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 1]], 0, 1, 5],
  [[[7]], 0, 0, 7], [[[1, 1, 1, 1, 1]], 0, 2, 4], [[[1, 2, 1], [2, 1, 2]], 1, 1, 1000]] +
 [bgen(*rsz(3, 10), ri(1, 3)) for _ in range(3)] + [bgen(40, 40, 1), bgen(40, 40, 2)])

# ---------------- 1254 Number of Closed Islands ----------------
def closed(grid):
    m, n = len(grid), len(grid[0])
    return sum(1 for c in comps(grid, lambda v: v == 0)
               if not any(r in (0, m - 1) or c_ in (0, n - 1) for r, c_ in c))
def closed_b(grid):
    m, n = len(grid), len(grid[0]); t = 0
    for g in dsu_groups(grid, lambda a, b: a == b == 0):
        if grid[g[0][0]][g[0][1]] == 0 and all(0 < r < m - 1 and 0 < c < n - 1 for r, c in g): t += 1
    return t
check(closed, closed_b, lambda: [bgrid(*rsz(1, 7), R.random())])
P(1254, "closedIsland", [["grid", "number[][]"]], "number",
"""`grid` is a map where `0` is land and `1` is water (note the reversed meaning). An island is a maximal group of land cells connected horizontally or vertically. An island is *closed* if none of its cells lies on the boundary of the grid, so it is surrounded by water on all four sides.

Return the number of closed islands.

Constraints: 1 ≤ m, n ≤ 50, each `grid[i][j]` is 0 or 1.""", closed,
 [[[[1, 1, 1, 1], [1, 0, 0, 1], [1, 1, 1, 1]]], [[[0, 1, 0], [1, 0, 1], [0, 1, 0]]],
  [[[1, 1, 1, 1, 1], [1, 0, 1, 0, 0], [1, 1, 1, 1, 1]]], [[[0]]], [[[1, 1, 1], [1, 0, 1], [1, 1, 1]]], [[[1, 1, 1, 1, 1], [1, 0, 1, 0, 1], [1, 1, 1, 1, 1]]]] +
 [[bgrid(*rsz(4, 12), R.random())] for _ in range(3)] + [[bgrid(50, 50, 0.5)], [bgrid(50, 50, 0.65)]])

# ---------------- 1559 Detect Cycles in 2D Grid ----------------
def cyc(grid):
    m, n = len(grid), len(grid[0]); seen = [[False] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            if seen[i][j]: continue
            seen[i][j] = True; st = [(i, j, -1, -1)]
            while st:
                r, c, pr, pc = st.pop()
                for a, b in nb(r, c, m, n):
                    if grid[a][b] != grid[r][c] or (a, b) == (pr, pc): continue
                    if seen[a][b]: return True
                    seen[a][b] = True; st.append((a, b, r, c))
    return False
def cyc_b(grid):
    m, n = len(grid), len(grid[0])
    for comp in dsu_groups(grid, lambda a, b: a == b):
        cs = set(comp); e = sum(((r + 1, c) in cs) + ((r, c + 1) in cs) for r, c in comp)
        if e >= len(comp): return True
    return False
def cgen(m, n, k): return [[R.choice("abcdefghijklmnopqrstuvwxyz"[:k]) for _ in range(n)] for _ in range(m)]
check(cyc, cyc_b, lambda: [cgen(*rsz(1, 6), ri(1, 4))], 400)
P(1559, "containsCycle", [["grid", "string[][]"]], "boolean",
"""`grid` is a grid of lowercase letters. A *cycle* is a path of length 4 or more that starts and ends at the same cell, moves each step to a horizontally or vertically adjacent cell holding the same letter, and never moves straight back to the cell it just came from.

Return `true` if the grid contains a cycle.

Constraints: 1 ≤ m, n ≤ 40, `grid[i][j]` is a single lowercase English letter.""", cyc,
 [[[["a", "a", "b"], ["a", "a", "b"]]], [[["a", "b", "b"], ["b", "b", "a"], ["a", "b", "a"]]],
  [[["c", "c", "c", "c"], ["c", "d", "e", "c"], ["c", "c", "c", "c"]]], [[["a"]]], [[["a", "a", "a", "a"]]], [[["a", "b"], ["b", "a"]]]] +
 [[cgen(*rsz(3, 10), ri(2, 4))] for _ in range(4)] +
 [[[[R.choice("ab") if (i + j) % 2 else "z" for j in range(40)] for i in range(40)]], [cgen(40, 40, 3)]])

# ---------------- 1905 Count Sub Islands ----------------
def subisl(grid1, grid2):
    return sum(1 for c in comps(grid2, lambda v: v == 1) if all(grid1[r][cc] for r, cc in c))
def subisl_b(grid1, grid2):
    t = 0
    for g in dsu_groups(grid2, lambda a, b: a == b == 1):
        if grid2[g[0][0]][g[0][1]] and all(grid1[r][c] for r, c in g): t += 1
    return t
def sgen(m, n): return [bgrid(m, n, R.uniform(.4, .9)), bgrid(m, n, R.random())]
check(subisl, subisl_b, lambda: sgen(*rsz(1, 6)))
P(1905, "countSubIslands", [["grid1", "number[][]"], ["grid2", "number[][]"]], "number",
"""`grid1` and `grid2` are two maps of the same size where `1` is land and `0` is water. An island is a maximal group of land cells connected horizontally or vertically. An island of `grid2` is a *sub-island* if every one of its cells is also land in `grid1`.

Return the number of sub-islands in `grid2`.

Constraints: 1 ≤ m, n ≤ 40, each cell is 0 or 1.""", subisl,
 [[[[1, 1, 0], [1, 0, 1]], [[1, 1, 0], [0, 0, 1]]], [[[1, 0, 1], [1, 1, 1]], [[1, 1, 1], [0, 0, 1]]],
  [[[0, 0], [0, 0]], [[1, 0], [0, 1]]], [[[1]], [[1]]], [[[1]], [[0]]], [[[1, 1, 1, 1]], [[1, 0, 1, 1]]]] +
 [sgen(*rsz(4, 12)) for _ in range(3)] + [sgen(40, 40), sgen(40, 40)])

# ---------------- 2658 Maximum Number of Fish in a Grid ----------------
def fish(grid): return max([sum(grid[r][c] for r, c in comp) for comp in comps(grid, lambda v: v > 0)], default=0)
def fish_b(grid):
    return max([sum(grid[r][c] for r, c in g) for g in dsu_groups(grid, lambda a, b: a > 0 and b > 0)], default=0)
def fgen2(m, n, p): return [[ri(1, 10) if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
check(fish, fish_b, lambda: [fgen2(*rsz(1, 6), R.random())])
P(2658, "findMaxFish", [["grid", "number[][]"]], "number",
"""In `grid`, a cell with value `0` is land and a cell with value `x > 0` is water holding `x` fish. A fisher starts on any water cell of their choice, may move any number of times to a horizontally or vertically adjacent water cell, and catches all fish in every cell they visit.

Return the largest number of fish that can be caught, or 0 if there is no water.

Constraints: 1 ≤ m, n ≤ 10, 0 ≤ grid[i][j] ≤ 10.""", fish,
 [[[[0, 2, 1, 0], [4, 0, 0, 3], [1, 0, 0, 4], [0, 3, 2, 0]]], [[[0, 0], [0, 0]]], [[[5, 0, 1], [0, 0, 1], [9, 0, 1]]],
  [[[10]]], [[[10] * 10 for _ in range(10)]], [[[1, 0, 1, 0, 1, 0, 1]]]] +
 [[fgen2(*rsz(3, 10), R.random())] for _ in range(4)] + [[fgen2(10, 10, 0.55)], [fgen2(10, 10, 0.7)]])

# ---------------- 399 Evaluate Division ----------------
def calc(equations, values, queries):
    g = defaultdict(list)
    for (a, b), v in zip(equations, values): g[a].append((b, v)); g[b].append((a, 1 / v))
    out = []
    for x, y in queries:
        if x not in g or y not in g: out.append(-1.0); continue
        val = {x: 1.0}; q = deque([x])
        while q:
            u = q.popleft()
            for w, v in g[u]:
                if w not in val: val[w] = val[u] * v; q.append(w)
        out.append(round(val[y], 9) if y in val else -1.0)
    return out
def calc_b(equations, values, queries):
    vs = sorted({s for e in equations for s in e}); ix = {s: i for i, s in enumerate(vs)}; k = len(vs)
    M = [[None] * k for _ in range(k)]
    for i in range(k): M[i][i] = 1.0
    for (a, b), v in zip(equations, values): M[ix[a]][ix[b]] = v; M[ix[b]][ix[a]] = 1 / v
    for m in range(k):
        for i in range(k):
            for j in range(k):
                if M[i][j] is None and M[i][m] is not None and M[m][j] is not None: M[i][j] = M[i][m] * M[m][j]
    return [M[ix[x]][ix[y]] if x in ix and y in ix and M[ix[x]][ix[y]] is not None else -1.0 for x, y in queries]
NAMES = ["a", "b", "c", "x", "y", "z", "ab", "bc", "cd", "foo", "bar", "qq", "m", "n", "pp", "kz"]
def egen(nv, ne, nq, names=None):
    names = names or R.sample(NAMES, nv); eqs, vals = [], []
    for i in range(1, nv):
        if len(eqs) < ne:
            j = ri(0, i - 1); eqs.append([names[i], names[j]] if R.random() < .5 else [names[j], names[i]])
            vals.append(round(R.uniform(0.5, 20), 2))
    pool = names + ["zz", "q"]
    qs = [[R.choice(pool), R.choice(pool)] for _ in range(nq)]
    return [eqs, vals, qs]
for _ in range(300):
    a = egen(ri(2, 8), ri(1, 7), ri(1, 6))
    x, y = calc(*a), calc_b(*a)
    assert all(abs(p - q) <= 1e-6 * max(1, abs(q)) for p, q in zip(x, y)), (a, x, y)
assert calc([["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["c", "a"], ["a", "a"], ["x", "x"], ["a", "x"]]) == [6.0, round(1 / 6, 9), 1.0, -1.0, -1.0]
LONG = ["v" + str(i) for i in range(150)]
P(399, "calcEquation", [["equations", "string[][]"], ["values", "number[]"], ["queries", "string[][]"]], "number[]",
"""Each `equations[i] = [A, B]` together with `values[i]` states that the variable `A` divided by the variable `B` equals `values[i]`. The equations never contradict each other and no value is zero.

For each query `[C, D]`, return the value of `C / D` implied by the equations, or `-1.0` if it cannot be determined (including when `C` or `D` never appears in any equation). A variable that appears in the equations divided by itself gives `1.0`. Answers are compared with a small tolerance.

Constraints: 1 ≤ equations.length ≤ 150, 0.5 ≤ values[i] ≤ 20, 1 ≤ queries.length ≤ 150, variable names are 1 to 4 lowercase letters or digits.""", calc,
 [[[["a", "b"], ["b", "c"]], [2.0, 3.0], [["a", "c"], ["c", "a"], ["a", "a"], ["x", "x"], ["a", "x"]]],
  [[["x", "y"], ["m", "n"]], [4.0, 0.5], [["y", "x"], ["x", "m"], ["n", "m"]]],
  [[["p", "q"]], [2.5], [["p", "q"], ["q", "p"], ["q", "q"]]],
  [[["a", "b"], ["c", "d"]], [1.5, 8.0], [["a", "d"], ["d", "c"], ["b", "a"]]]] +
 [egen(ri(4, 10), ri(3, 9), ri(5, 10)) for _ in range(4)] +
 [egen(150, 149, 150, LONG), egen(120, 100, 150, LONG[:120])], cmp="float")

dump(__file__)

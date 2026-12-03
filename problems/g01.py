from pk import *
from collections import deque

D4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def rconn(n, extra):
    """random connected undirected simple graph on 0..n-1 as edge list"""
    es = set()
    for i in range(1, n): es.add((ri(0, i - 1), i))
    tries = 0
    while len(es) < n - 1 + extra and tries < 50 * (extra + 1):
        tries += 1
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a == b: continue
        a, b = min(a, b), max(a, b)
        es.add((a, b))
    perm = list(range(n)); R.shuffle(perm)
    out = [[perm[a], perm[b]] for a, b in es]
    R.shuffle(out)
    return out

# ---------------- 127 Word Ladder ----------------
def ladder(beginWord, endWord, wordList):
    words = set(wordList)
    if endWord not in words: return 0
    L = len(beginWord); buckets = defaultdict(list)
    for w in words | {beginWord}:
        for i in range(L): buckets[w[:i] + "*" + w[i + 1:]].append(w)
    dist = {beginWord: 1}; q = deque([beginWord])
    while q:
        w = q.popleft()
        if w == endWord: return dist[w]
        for i in range(L):
            k = w[:i] + "*" + w[i + 1:]
            for v in buckets[k]:
                if v not in dist: dist[v] = dist[w] + 1; q.append(v)
            buckets[k] = []
    return 0
def ladder_b(beginWord, endWord, wordList):
    nodes = [beginWord] + list(dict.fromkeys(wordList))
    adj = lambda a, b: sum(x != y for x, y in zip(a, b)) == 1
    dist = {beginWord: 1}; q = deque([beginWord])
    while q:
        w = q.popleft()
        for v in nodes:
            if v not in dist and adj(w, v) and v in wordList: dist[v] = dist[w] + 1; q.append(v)
    return dist.get(endWord, 0) if endWord in wordList else 0
def ladder_gen(L, m, abc):
    pool = set(); m = min(m, len(abc) ** L - 1)
    while len(pool) < m + 1: pool.add(word(L, abc))
    pool = list(pool); R.shuffle(pool)
    b = pool[0]; wl = pool[1:]
    e = R.choice(wl) if R.random() < .85 else word(L, abc)
    if e == b: e = wl[0]
    return [b, e, wl]
check(ladder, ladder_b, lambda: ladder_gen(ri(1, 3), ri(1, 12), "abc"), 300)
P(127, "ladderLength", [["beginWord", "string"], ["endWord", "string"], ["wordList", "string[]"]], "number",
"""A transformation sequence from `beginWord` to `endWord` is a list of words starting with `beginWord` and ending with `endWord` in which each consecutive pair differs in exactly one position, and every word after the first belongs to `wordList`. (`beginWord` itself does not need to be in `wordList`.)

Return the number of words in the shortest such sequence, or `0` if none exists.

Constraints: 1 ≤ beginWord.length ≤ 6, endWord and every word in wordList have the same length as beginWord, 1 ≤ wordList.length ≤ 1500, all words consist of lowercase English letters, beginWord ≠ endWord, the words in wordList are distinct.""", ladder,
 [["cat", "dog", ["cot", "cog", "dog", "dot", "bat"]], ["cat", "dog", ["cot", "cog", "bat"]], ["ab", "cd", ["ad", "cd", "bd"]],
  ["a", "c", ["a", "b", "c"]], ["hit", "hot", ["hot"]], ["abc", "xyz", ["xyz"]]] +
 [ladder_gen(4, 150, "abcde") for _ in range(3)] + [ladder_gen(3, 20, "abc"), ladder_gen(5, 1500, "abcdef"), ladder_gen(6, 1200, "abc")])

# ---------------- 286 Walls and Gates ----------------
INF = 2147483647
def walls(rooms):
    m, n = len(rooms), len(rooms[0])
    q = deque((i, j) for i in range(m) for j in range(n) if rooms[i][j] == 0)
    while q:
        i, j = q.popleft()
        for di, dj in D4:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and rooms[a][b] == INF:
                rooms[a][b] = rooms[i][j] + 1; q.append((a, b))
    return rooms
def walls_b(rooms):
    m, n = len(rooms), len(rooms[0]); out = [r[:] for r in rooms]
    for i in range(m):
        for j in range(n):
            if rooms[i][j] != INF: continue
            seen = {(i, j)}; q = deque([(i, j, 0)])
            while q:
                a, b, d = q.popleft()
                if rooms[a][b] == 0: out[i][j] = d; break
                for da, db in D4:
                    x, y = a + da, b + db
                    if 0 <= x < m and 0 <= y < n and rooms[x][y] != -1 and (x, y) not in seen:
                        seen.add((x, y)); q.append((x, y, d + 1))
    return out
def walls_gen(m, n, pw=.25, pg=.06):
    return [[[R.choices([-1, 0, INF], [pw, pg, 1 - pw - pg])[0] for _ in range(n)] for _ in range(m)]]
check(walls, walls_b, lambda: walls_gen(ri(1, 6), ri(1, 6)), 300)
P(286, "wallsAndGates", [["rooms", "number[][]"]], "number[][]",
"""You are given an `m x n` grid `rooms` where each cell is `-1` (a wall), `0` (a gate), or `2147483647` (an empty room).

Replace the value of every empty room with the number of steps to its nearest gate, moving up, down, left or right and never through walls. Rooms that cannot reach any gate keep the value `2147483647`. Return the resulting grid (you may modify `rooms` in place and return it).

Constraints: 1 ≤ m, n ≤ 30, rooms[i][j] is -1, 0 or 2147483647.""", walls,
 [[[[INF, 0, INF], [-1, INF, -1], [INF, INF, INF]]], [[[0]]], [[[INF, -1, INF]]],
  [[[INF, INF], [INF, INF]]], [[[0, 0], [0, 0]]], [[[-1, INF, 0, INF, INF, -1, INF]]]] +
 [walls_gen(ri(3, 10), ri(3, 10)) for _ in range(3)] + [walls_gen(30, 30, .2, .01), walls_gen(30, 30, .35, .03)])

# ---------------- 752 Open the Lock ----------------
def nbrs4(s):
    for i in range(4):
        d = int(s[i])
        for e in (1, 9):
            yield s[:i] + str((d + e) % 10) + s[i + 1:]
def openlock(deadends, target):
    dead = set(deadends)
    if "0000" in dead: return -1
    if target == "0000": return 0
    a, b = {"0000"}, {target}; seen = {"0000", target}; steps = 0
    while a and b:
        if len(a) > len(b): a, b = b, a
        steps += 1; nxt = set()
        for s in a:
            for t in nbrs4(s):
                if t in b: return steps
                if t not in dead and t not in seen: seen.add(t); nxt.add(t)
        a = nxt
    return -1
def openlock_b(deadends, target):
    dead = set(deadends)
    if "0000" in dead: return -1
    dist = {"0000": 0}; q = deque(["0000"])
    while q:
        s = q.popleft()
        for t in nbrs4(s):
            if t not in dead and t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return dist.get(target, -1)
def code(): return "".join(str(ri(0, 9)) for _ in range(4))
def lock_gen(k):
    t = code(); d = list({code() for _ in range(k)} - {t})
    return [d, t]
def lock_near(k):
    # wall off a neighbourhood of the target, sometimes fully
    t = code(); d = set(nbrs4(t))
    if R.random() < .5: d.discard(R.choice(sorted(d)))
    d |= {code() for _ in range(k)}; d.discard(t)
    return [sorted(d), t]
check(openlock, openlock_b, lambda: lock_gen(ri(0, 30)), 60)
check(openlock, openlock_b, lambda: lock_near(ri(0, 10)), 60)
P(752, "openLock", [["deadends", "string[]"], ["target", "string"]], "number",
"""A lock has four wheels, each showing a digit `0`-`9`. One move turns a single wheel one step up or down; wheels wrap around (`9` goes to `0` and `0` goes to `9`). The lock starts at `"0000"`.

If the lock ever shows a code listed in `deadends`, it jams and can no longer be turned. Return the minimum number of moves to make the lock show `target`, or `-1` if that is impossible.

Constraints: 0 ≤ deadends.length ≤ 500, deadends[i].length == target.length == 4, all codes consist of digits, target is not in deadends.""", openlock,
 [[["0100", "0900"], "0200"], [["0001"], "0002"], [["0000"], "8888"], [["0001", "0009", "0010", "0090", "0100", "0900", "1000", "9000"], "5555"],
  [[], "0000"], [[], "5555"], [["1000"], "2000"], lock_near(0), lock_near(5)] +
 [lock_gen(ri(10, 100)) for _ in range(2)] + [lock_gen(500), lock_near(480)])

# ---------------- 934 Shortest Bridge ----------------
def comps(g):
    n = len(g); lab = [[-1] * n for _ in range(n)]; cs = []
    for i in range(n):
        for j in range(n):
            if g[i][j] == 1 and lab[i][j] < 0:
                cur = [(i, j)]; lab[i][j] = len(cs); k = 0
                while k < len(cur):
                    a, b = cur[k]; k += 1
                    for da, db in D4:
                        x, y = a + da, b + db
                        if 0 <= x < n and 0 <= y < n and g[x][y] == 1 and lab[x][y] < 0:
                            lab[x][y] = len(cs); cur.append((x, y))
                cs.append(cur)
    return cs
def bridge(grid):
    n = len(grid); first = comps(grid)[0]
    seen = set(first); q = deque((a, b, 0) for a, b in first)
    while q:
        a, b, d = q.popleft()
        for da, db in D4:
            x, y = a + da, b + db
            if 0 <= x < n and 0 <= y < n and (x, y) not in seen:
                if grid[x][y] == 1: return d
                seen.add((x, y)); q.append((x, y, d + 1))
def bridge_b(grid):
    A, B = comps(grid)
    return min(abs(a - c) + abs(b - d) for a, b in A for c, d in B) - 1
def bridge_gen(n, p):
    while True:
        g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(n)]
        cs = comps(g)
        if len(cs) < 2: continue
        keep = R.sample(range(len(cs)), 2); out = [[0] * n for _ in range(n)]
        for k in keep:
            for a, b in cs[k]: out[a][b] = 1
        return [out]
check(bridge, bridge_b, lambda: bridge_gen(ri(2, 7), R.choice([.2, .4, .55])), 300)
P(934, "shortestBridge", [["grid", "number[][]"]], "number",
"""You are given an `n x n` binary grid in which `1` is land and `0` is water. An island is a maximal group of land cells connected up, down, left or right; the grid contains exactly two islands.

You may turn water cells into land. Return the minimum number of cells you must turn to land so that the two islands become one island.

Constraints: 2 ≤ n ≤ 60, grid[i][j] is 0 or 1, there are exactly two islands.""", bridge,
 [[[[1, 1, 0], [0, 0, 0], [0, 1, 1]]], [[[1, 0, 0], [0, 0, 0], [0, 0, 1]]], [[[1, 1, 1, 1], [1, 0, 0, 0], [1, 0, 1, 0], [1, 0, 0, 0]]],
  [[[1, 0, 1], [0, 0, 0], [0, 0, 0]]], [[[1] + [0] * 9] + [[0] * 10 for _ in range(8)] + [[0] * 9 + [1]]]] +
 [bridge_gen(ri(4, 12), R.choice([.3, .5])) for _ in range(3)] + [bridge_gen(40, .1), bridge_gen(60, .45), bridge_gen(60, .03)])

# ---------------- 994 Rotting Oranges ----------------
def rot(grid):
    m, n = len(grid), len(grid[0]); g = [r[:] for r in grid]
    q = deque((i, j, 0) for i in range(m) for j in range(n) if g[i][j] == 2)
    fresh = sum(r.count(1) for r in g); t = 0
    while q:
        i, j, t0 = q.popleft(); t = max(t, t0)
        for di, dj in D4:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and g[a][b] == 1:
                g[a][b] = 2; fresh -= 1; q.append((a, b, t0 + 1))
    return -1 if fresh else t
def rot_b(grid):
    g = [r[:] for r in grid]; m, n = len(g), len(g[0]); t = 0
    while True:
        new = [(a, b) for a in range(m) for b in range(n) if g[a][b] == 1 and
               any(0 <= a + x < m and 0 <= b + y < n and g[a + x][b + y] == 2 for x, y in D4)]
        if not new: break
        for a, b in new: g[a][b] = 2
        t += 1
    return -1 if any(1 in r for r in g) else t
def rot_gen(m, n, w=(.2, .7, .1)): return [[[R.choices([0, 1, 2], w)[0] for _ in range(n)] for _ in range(m)]]
check(rot, rot_b, lambda: rot_gen(ri(1, 6), ri(1, 6)), 400)
P(994, "orangesRotting", [["grid", "number[][]"]], "number",
"""Each cell of an `m x n` grid is `0` (empty), `1` (a fresh orange) or `2` (a rotten orange). Every minute, each fresh orange that is up, down, left or right of a rotten orange becomes rotten.

Return the number of minutes that pass until no fresh orange remains, or `-1` if some fresh orange never rots.

Constraints: 1 ≤ m, n ≤ 40, grid[i][j] is 0, 1 or 2.""", rot,
 [[[[2, 1, 0], [0, 1, 1], [0, 0, 2]]], [[[1, 1, 1], [1, 1, 1], [1, 1, 2]]], [[[2, 1, 0], [0, 1, 1], [1, 0, 2]]], [[[0, 0, 2]]],
  [[[0]]], [[[1]]], [[[2, 2], [2, 2]]], [[[1, 1, 1, 2, 1]]]] +
 [rot_gen(ri(3, 8), ri(3, 8)) for _ in range(3)] + [rot_gen(40, 40, (.05, .949, .001)), rot_gen(40, 40, (.15, .8, .05))])

# ---------------- 1091 Shortest Path in Binary Matrix ----------------
D8 = [(a, b) for a in (-1, 0, 1) for b in (-1, 0, 1) if a or b]
def spbm(grid):
    n = len(grid)
    if grid[0][0] or grid[n - 1][n - 1]: return -1
    dist = [[0] * n for _ in range(n)]; dist[0][0] = 1; q = deque([(0, 0)])
    while q:
        i, j = q.popleft()
        if (i, j) == (n - 1, n - 1): return dist[i][j]
        for di, dj in D8:
            a, b = i + di, j + dj
            if 0 <= a < n and 0 <= b < n and not grid[a][b] and not dist[a][b]:
                dist[a][b] = dist[i][j] + 1; q.append((a, b))
    return -1
def spbm_b(grid):
    n = len(grid); BIG = 10**9
    if grid[0][0] or grid[n - 1][n - 1]: return -1
    d = [[BIG] * n for _ in range(n)]; d[0][0] = 1; ch = True
    while ch:
        ch = False
        for i in range(n):
            for j in range(n):
                if grid[i][j]: continue
                for di, dj in D8:
                    a, b = i + di, j + dj
                    if 0 <= a < n and 0 <= b < n and d[a][b] + 1 < d[i][j]: d[i][j] = d[a][b] + 1; ch = True
    return -1 if d[n - 1][n - 1] >= BIG else d[n - 1][n - 1]
def spbm_gen(n, p):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(n)]
    if R.random() < .9: g[0][0] = g[n - 1][n - 1] = 0
    return [g]
check(spbm, spbm_b, lambda: spbm_gen(ri(1, 7), R.choice([.2, .4, .5])), 400)
P(1091, "shortestPathBinaryMatrix", [["grid", "number[][]"]], "number",
"""In an `n x n` binary grid, cells with `0` are open and cells with `1` are blocked. From a cell you may move to any of its 8 neighbours (sharing an edge or a corner) that is open.

Return the number of cells on the shortest path from the top-left cell to the bottom-right cell, counting both ends, or `-1` if no such path exists (including when either end is blocked).

Constraints: 1 ≤ n ≤ 60, grid[i][j] is 0 or 1.""", spbm,
 [[[[0, 0], [1, 0]]], [[[0, 1, 1], [1, 0, 1], [1, 1, 0]]], [[[0, 1], [1, 1]]], [[[1, 0, 0], [1, 1, 0], [1, 1, 0]]],
  [[[0]]], [[[1]]], [[[0, 0, 0], [0, 0, 0], [0, 0, 1]]]] +
 [spbm_gen(ri(4, 10), .35) for _ in range(3)] + [spbm_gen(60, .3), spbm_gen(60, .45), spbm_gen(60, 0)])

# ---------------- 1129 Shortest Path with Alternating Colors ----------------
def altpaths(n, redEdges, blueEdges):
    adj = [[[], []] for _ in range(n)]
    for u, v in redEdges: adj[u][0].append(v)
    for u, v in blueEdges: adj[u][1].append(v)
    dist = [[-1, -1] for _ in range(n)]; dist[0] = [0, 0]
    q = deque([(0, 0), (0, 1)])            # (node, colour of the last edge used)
    while q:
        u, c = q.popleft()
        for v in adj[u][1 - c]:
            if dist[v][1 - c] < 0: dist[v][1 - c] = dist[u][c] + 1; q.append((v, 1 - c))
    return [min([x for x in d if x >= 0], default=-1) for d in dist]
def altpaths_b(n, redEdges, blueEdges):
    E = [redEdges, blueEdges]; ans = [-1] * n; ans[0] = 0
    cur = {(0, 0), (0, 1)}
    for L in range(1, 2 * n + 2):
        nxt = set()
        for u, c in cur:
            for a, b in E[1 - c]:
                if a == u: nxt.add((b, 1 - c))
        for v, _ in nxt:
            if ans[v] < 0: ans[v] = L
        cur = nxt
    return ans
def alt_gen(n, mr, mb):
    def es(m): return [list(e) for e in {(ri(0, n - 1), ri(0, n - 1)) for _ in range(m)}]
    return [n, es(mr), es(mb)]
check(altpaths, altpaths_b, lambda: alt_gen(ri(1, 7), ri(0, 10), ri(0, 10)), 400)
P(1129, "shortestAlternatingPaths", [["n", "number"], ["redEdges", "number[][]"], ["blueEdges", "number[][]"]], "number[]",
"""A directed graph has nodes `0` to `n - 1`. Each edge is red or blue: `redEdges[i] = [u, v]` is a red edge from `u` to `v`, and `blueEdges[j] = [u, v]` is a blue edge from `u` to `v`. There may be self-loops and parallel edges of different colours.

A path is alternating if the colours of consecutive edges along it always differ. Return an array `answer` of length `n` where `answer[x]` is the number of edges on the shortest alternating path from node `0` to node `x`, or `-1` if there is none. (`answer[0]` is `0`.)

Constraints: 1 ≤ n ≤ 500, 0 ≤ redEdges.length, blueEdges.length ≤ 1000, 0 ≤ u, v < n, no edge appears twice in the same colour.""", altpaths,
 [[4, [[0, 1], [2, 3]], [[1, 2]]], [3, [[0, 1], [1, 2]], []], [3, [[0, 1]], [[1, 2]]], [4, [[0, 1], [2, 3]], [[1, 2], [1, 3]]],
  [1, [], []], [2, [[0, 0]], [[0, 0], [0, 1]]], [5, [[0, 1], [1, 2], [2, 3], [3, 4]], [[0, 1], [1, 2], [2, 3], [3, 4]]]] +
 [alt_gen(ri(5, 15), ri(5, 25), ri(5, 25)) for _ in range(3)] + [alt_gen(500, 1000, 1000), alt_gen(500, 400, 400)])

# ---------------- 1293 Shortest Path in a Grid with Obstacles Elimination ----------------
def elim(grid, k):
    m, n = len(grid), len(grid[0])
    if k >= m + n - 2: return m + n - 2
    best = [[-1] * n for _ in range(m)]; best[0][0] = k
    q = deque([(0, 0, k)]); steps = 0
    while q:
        for _ in range(len(q)):
            i, j, r = q.popleft()
            if (i, j) == (m - 1, n - 1): return steps
            for di, dj in D4:
                a, b = i + di, j + dj
                if 0 <= a < m and 0 <= b < n:
                    rr = r - grid[a][b]
                    if rr > best[a][b]: best[a][b] = rr; q.append((a, b, rr))
        steps += 1
    return -1
def elim_b(grid, k):
    m, n = len(grid), len(grid[0]); obs = [(i, j) for i in range(m) for j in range(n) if grid[i][j]]
    res = -1
    for c in range(min(k, len(obs)) + 1):
        for rem in combinations(obs, c):
            rs = set(rem); dist = {(0, 0): 0}; q = deque([(0, 0)])
            while q:
                i, j = q.popleft()
                for di, dj in D4:
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and (a, b) not in dist and (grid[a][b] == 0 or (a, b) in rs):
                        dist[(a, b)] = dist[(i, j)] + 1; q.append((a, b))
            if (m - 1, n - 1) in dist and (res < 0 or dist[(m - 1, n - 1)] < res): res = dist[(m - 1, n - 1)]
    return res
def elim_gen(m, n, p, k):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
    g[0][0] = g[m - 1][n - 1] = 0
    return [g, k]
check(elim, elim_b, lambda: elim_gen(ri(1, 4), ri(1, 4), R.choice([.3, .5, .7]), ri(0, 3)), 300)
P(1293, "shortestPath", [["grid", "number[][]"], ["k", "number"]], "number",
"""In an `m x n` grid, `0` is an empty cell and `1` is an obstacle. In one step you move up, down, left or right. You may walk through at most `k` obstacles in total (each obstacle cell you step onto counts once toward `k`, and removing it lets you use it freely afterwards).

Return the minimum number of steps from the top-left cell to the bottom-right cell, or `-1` if it is impossible.

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ k ≤ m · n, grid[i][j] is 0 or 1, grid[0][0] == grid[m - 1][n - 1] == 0.""", elim,
 [[[[0, 1, 0], [0, 1, 0], [0, 1, 0]], 1], [[[0, 1, 1], [1, 1, 0], [1, 1, 0]], 1], [[[0, 1, 1], [1, 1, 0], [1, 1, 0]], 2], [[[0, 1, 1], [1, 1, 1], [1, 1, 0]], 3],
  [[[0]], 1], [[[0, 1, 0, 1, 0]], 1], [[[0, 1, 0, 1, 0]], 2]] +
 [elim_gen(ri(4, 10), ri(4, 10), .4, ri(1, 4)) for _ in range(3)] +
 [elim_gen(40, 40, .5, 12), elim_gen(40, 40, .35, 25), elim_gen(40, 40, .6, 100)])

# ---------------- 1311 Get Watched Videos by Your Friends ----------------
def wvf(watchedVideos, friends, id, level):
    n = len(friends); dist = [-1] * n; dist[id] = 0; q = deque([id])
    while q:
        u = q.popleft()
        for v in friends[u]:
            if dist[v] < 0: dist[v] = dist[u] + 1; q.append(v)
    c = Counter(v for i in range(n) if dist[i] == level for v in watchedVideos[i])
    return sorted(c, key=lambda v: (c[v], v))
def wvf_b(watchedVideos, friends, id, level):
    n = len(friends); BIG = 10**9
    d = [[0 if i == j else BIG for j in range(n)] for i in range(n)]
    for i in range(n):
        for j in friends[i]: d[i][j] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if d[i][k] + d[k][j] < d[i][j]: d[i][j] = d[i][k] + d[k][j]
    c = {}
    for i in range(n):
        if d[id][i] == level:
            for v in watchedVideos[i]: c[v] = c.get(v, 0) + 1
    items = list(c.items())
    for a in range(len(items)):
        for b in range(len(items) - 1):
            x, y = items[b], items[b + 1]
            if (x[1], x[0]) > (y[1], y[0]): items[b], items[b + 1] = y, x
    return [v for v, _ in items]
def wvf_gen(n, extra, vids):
    adj = [[] for _ in range(n)]
    for a, b in rconn(n, extra) if R.random() < .8 else [[a, b] for a, b in {(min(x, y), max(x, y)) for x, y in [(ri(0, n - 1), ri(0, n - 1)) for _ in range(n)] if x != y}]:
        adj[a].append(b); adj[b].append(a)
    wv = [list({R.choice(vids) for _ in range(ri(0, 4))}) for _ in range(n)]
    return [wv, adj, ri(0, n - 1), ri(1, max(1, min(n - 1, 4)))]
V = ["a", "b", "c", "d", "e", "ab", "ba", "zz"]
check(wvf, wvf_b, lambda: wvf_gen(ri(2, 8), ri(0, 6), V), 300)
V2 = [word(ri(1, 4), "abcdefgh") for _ in range(40)]
P(1311, "watchedVideosByFriends", [["watchedVideos", "string[][]"], ["friends", "number[][]"], ["id", "number"], ["level", "number"]], "string[]",
"""There are `n` people numbered `0` to `n - 1`. `watchedVideos[i]` is the list of videos person `i` watched, and `friends[i]` lists the friends of person `i` (friendship is mutual).

Level-1 videos of a person are those watched by their friends; in general, level-`k` videos are those watched by the people whose shortest friendship distance from that person is exactly `k`.

Given your `id` and a `level`, collect all videos of that level for you, counting how many of those people watched each one. Return the videos ordered by increasing count; videos with equal counts are ordered alphabetically.

Constraints: 2 ≤ n ≤ 100, 0 ≤ watchedVideos[i].length ≤ 4, 1 ≤ watchedVideos[i][j].length ≤ 4, videos consist of lowercase letters and each person's list has no repeats, friendships are symmetric with no self-friendship, 0 ≤ id < n, 1 ≤ level < n.""", wvf,
 [[[["a"], ["b", "c"], ["c"], ["d", "c"]], [[1], [0, 2, 3], [1], [1]], 0, 2],
  [[["a"], ["b", "c"], ["c"], ["d", "c"]], [[1], [0, 2, 3], [1], [1]], 0, 1],
  [[["b", "a"], ["b"], ["a"], ["c"]], [[1], [0, 2], [1, 3], [2]], 1, 1],
  [[["a"], ["b"]], [[], []], 0, 1], [[["a"], []], [[1], [0]], 0, 1]] +
 [wvf_gen(ri(5, 15), ri(0, 10), V2) for _ in range(3)] + [wvf_gen(100, 30, V2), wvf_gen(100, 5, V2)])

# ---------------- 1765 Map of Highest Peak ----------------
def peak(isWater):
    m, n = len(isWater), len(isWater[0]); h = [[-1] * n for _ in range(m)]
    q = deque()
    for i in range(m):
        for j in range(n):
            if isWater[i][j]: h[i][j] = 0; q.append((i, j))
    while q:
        i, j = q.popleft()
        for di, dj in D4:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and h[a][b] < 0: h[a][b] = h[i][j] + 1; q.append((a, b))
    return h
def peak_b(isWater):
    m, n = len(isWater), len(isWater[0]); ws = [(i, j) for i in range(m) for j in range(n) if isWater[i][j]]
    return [[min(abs(i - a) + abs(j - b) for a, b in ws) for j in range(n)] for i in range(m)]
def peak_gen(m, n, p):
    g = [[1 if R.random() < p else 0 for _ in range(n)] for _ in range(m)]
    g[ri(0, m - 1)][ri(0, n - 1)] = 1
    return [g]
check(peak, peak_b, lambda: peak_gen(ri(1, 7), ri(1, 7), R.choice([.05, .2, .5])), 300)
P(1765, "highestPeak", [["isWater", "number[][]"]], "number[][]",
"""You are given an `m x n` grid `isWater` where `1` marks a water cell and `0` a land cell. Assign a non-negative integer height to every cell so that:

- every water cell has height `0`;
- any two cells sharing an edge differ in height by at most `1`.

Among all valid assignments, choose one that makes the largest height as big as possible; in fact every cell can simultaneously reach its own maximum, which makes the answer unique. Return that grid of heights.

Constraints: 1 ≤ m, n ≤ 40, isWater[i][j] is 0 or 1, at least one cell is water.""", peak,
 [[[[1, 0, 0]]], [[[0, 0, 0], [0, 1, 0], [0, 0, 0]]], [[[0, 0, 1], [1, 0, 0], [0, 0, 0]]], [[[1]]],
  [[[1, 1], [1, 1]]], [[[1, 0, 0, 0, 0, 0]]]] +
 [peak_gen(ri(3, 8), ri(3, 8), .15) for _ in range(3)] + [peak_gen(40, 40, .002), peak_gen(40, 30, .05)])

# ---------------- 1926 Nearest Exit from Entrance in Maze ----------------
def exitm(maze, entrance):
    m, n = len(maze), len(maze[0]); sr, sc = entrance
    seen = [[False] * n for _ in range(m)]; seen[sr][sc] = True
    q = deque([(sr, sc, 0)])
    while q:
        i, j, d = q.popleft()
        if (i in (0, m - 1) or j in (0, n - 1)) and (i, j) != (sr, sc): return d
        for di, dj in D4:
            a, b = i + di, j + dj
            if 0 <= a < m and 0 <= b < n and not seen[a][b] and maze[a][b] == ".":
                seen[a][b] = True; q.append((a, b, d + 1))
    return -1
def exitm_b(maze, entrance):
    m, n = len(maze), len(maze[0]); BIG = 10**9
    d = [[BIG] * n for _ in range(m)]; d[entrance[0]][entrance[1]] = 0; ch = True
    while ch:
        ch = False
        for i in range(m):
            for j in range(n):
                if maze[i][j] != ".": continue
                for di, dj in D4:
                    a, b = i + di, j + dj
                    if 0 <= a < m and 0 <= b < n and d[a][b] + 1 < d[i][j]: d[i][j] = d[a][b] + 1; ch = True
    best = min([d[i][j] for i in range(m) for j in range(n) if (i in (0, m - 1) or j in (0, n - 1))
                and [i, j] != entrance and maze[i][j] == "."], default=BIG)
    return -1 if best >= BIG else best
def maze_gen(m, n, p):
    g = [["+" if R.random() < p else "." for _ in range(n)] for _ in range(m)]
    a, b = ri(0, m - 1), ri(0, n - 1); g[a][b] = "."
    return [g, [a, b]]
check(exitm, exitm_b, lambda: maze_gen(ri(1, 7), ri(1, 7), R.choice([.2, .4, .6])), 400)
P(1926, "nearestExit", [["maze", "string[][]"], ["entrance", "number[]"]], "number",
"""You are given an `m x n` maze where each cell is `"."` (open) or `"+"` (wall), and an open cell `entrance = [row, col]` where you start. Each step moves you up, down, left or right into an open cell.

An exit is an open cell on the border of the maze, other than the entrance itself. Return the minimum number of steps to reach any exit, or `-1` if no exit can be reached.

Constraints: 1 ≤ m, n ≤ 50, maze[i][j] is "." or "+", the entrance cell is open.""", exitm,
 [[[["+", "+", "+", "+"], ["+", ".", ".", "+"], ["+", ".", "+", "+"], ["+", ".", "+", "+"]], [1, 2]], [[["+", ".", "+"], ["+", ".", "+"]], [0, 1]],
  [[[".", ".", "."]], [0, 1]], [[["."]], [0, 0]], [[[".", "."]], [0, 1]],
  [[["+", "+", "+"], ["+", ".", "+"], ["+", "+", "+"]], [1, 1]]] +
 [maze_gen(ri(4, 10), ri(4, 10), .35) for _ in range(3)] + [maze_gen(50, 50, .3), maze_gen(50, 50, .45)])

# ---------------- 2039 The Time When the Network Becomes Idle ----------------
def idle(edges, patience):
    n = len(patience); adj = [[] for _ in range(n)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    d = [-1] * n; d[0] = 0; q = deque([0])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if d[v] < 0: d[v] = d[u] + 1; q.append(v)
    best = 0
    for i in range(1, n):
        rt = 2 * d[i]; last = (rt - 1) // patience[i] * patience[i]
        best = max(best, last + rt)
    return best + 1
def idle_b(edges, patience):
    n = len(patience); BIG = 10**9
    d = [[0 if i == j else BIG for j in range(n)] for i in range(n)]
    for u, v in edges: d[u][v] = d[v][u] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n): d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    end = 0
    for i in range(1, n):
        rt = 2 * d[0][i]; t = 0
        while t + patience[i] < rt: t += patience[i]
        end = max(end, t + rt)
    return end + 1
def idle_gen(n, extra, pmax):
    return [rconn(n, extra), [0] + arr(n - 1, 1, pmax)]
check(idle, idle_b, lambda: idle_gen(ri(2, 8), ri(0, 6), R.choice([3, 10])), 300)
P(2039, "networkBecomesIdle", [["edges", "number[][]"], ["patience", "number[]"]], "number",
"""A network has `n` servers numbered `0` to `n - 1`, joined by undirected cables `edges[i] = [u, v]`; every cable carries a message in exactly one second, and the network is connected. Server `0` is the master; the others are data servers.

At second `0`, each data server sends a message to the master. Every message travels along a shortest path, the master answers it instantly, and the answer travels back along a shortest path. Data server `i` resends its message every `patience[i]` seconds while it has not received an answer: it sends at seconds `0, patience[i], 2·patience[i], …` as long as that second is strictly before its first answer arrives. Each resent message is also answered and returned the same way.

Return the earliest second at which no message or answer is travelling in the network.

Constraints: 2 ≤ n ≤ 1000, n - 1 ≤ edges.length ≤ 1500, no self-loops or repeated cables, the network is connected, patience[0] == 0, 1 ≤ patience[i] ≤ 10⁵ for i ≥ 1.""", idle,
 [[[[0, 1], [0, 2]], [0, 3, 1]], [[[0, 1], [1, 2], [2, 3]], [0, 5, 5, 2]], [[[0, 1], [1, 2], [2, 3]], [0, 1, 4, 3]],
  [[[1, 0]], [0, 1]], [[[0, 1]], [0, 100000]]] +
 [idle_gen(ri(5, 20), ri(0, 10), 10) for _ in range(3)] + [idle_gen(900, 0, 5), idle_gen(700, 300, 100000), idle_gen(400, 100, 3)])

# ---------------- 2045 Second Minimum Time to Reach Destination ----------------
def travel(L, time, change):
    t = 0
    for _ in range(L):
        if (t // change) % 2: t = (t // change + 1) * change
        t += time
    return t
def second(n, edges, time, change):
    adj = [[] for _ in range(n + 1)]
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    d1 = [-1] * (n + 1); d2 = [-1] * (n + 1); d1[1] = 0; q = deque([(1, 0)])
    while q:
        u, d = q.popleft()
        for v in adj[u]:
            nd = d + 1
            if d1[v] < 0: d1[v] = nd; q.append((v, nd))
            elif d2[v] < 0 and nd > d1[v]: d2[v] = nd; q.append((v, nd))
    return travel(d2[n], time, change)
def second_b(n, edges, time, change):
    cur = {1}; found = []
    for L in range(1, 4 * n + 4):
        nxt = set()
        for u, v in edges:
            if u in cur: nxt.add(v)
            if v in cur: nxt.add(u)
        cur = nxt
        if n in cur: found.append(L)
        if len(found) == 2: return travel(found[1], time, change)
def second_gen(n, extra, tmax, cmax):
    return [n, [[a + 1, b + 1] for a, b in rconn(n, extra)], ri(1, tmax), ri(1, cmax)]
check(second, second_b, lambda: second_gen(ri(2, 8), ri(0, 6), 10, 10), 300)
P(2045, "secondMinimum", [["n", "number"], ["edges", "number[][]"], ["time", "number"], ["change", "number"]], "number",
"""A city has `n` intersections numbered `1` to `n`, joined by undirected roads `edges[i] = [u, v]`; the graph is connected with no self-loops or repeated roads. Driving any road takes `time` minutes.

Every intersection has a traffic signal; all signals start green at minute `0` and switch between green and red together every `change` minutes. You may arrive at an intersection at any moment, but you may leave it only while its signal is green, and you must leave immediately if it is green (no waiting at a green light). A signal that turns green at exactly the minute you are there counts as green.

You may revisit intersections and roads. Among all the distinct total times at which you can travel from intersection `1` to intersection `n`, return the second smallest one (strictly larger than the minimum).

Constraints: 2 ≤ n ≤ 1000, n - 1 ≤ edges.length ≤ 2000, 1 ≤ time, change ≤ 1000.""", second,
 [[3, [[1, 2], [2, 3]], 2, 3], [2, [[1, 2]], 4, 3], [3, [[1, 2], [2, 3], [1, 3]], 2, 3],
  [2, [[1, 2]], 5, 1000], [4, [[1, 2], [2, 3], [3, 4], [4, 1]], 1, 1]] +
 [second_gen(ri(5, 20), ri(0, 15), 20, 20) for _ in range(3)] + [second_gen(800, 0, 1000, 1000), second_gen(600, 500, 7, 3)])

# ---------------- 785 Is Graph Bipartite? ----------------
def bip(graph):
    n = len(graph); col = [-1] * n
    for s in range(n):
        if col[s] >= 0: continue
        col[s] = 0; q = deque([s])
        while q:
            u = q.popleft()
            for v in graph[u]:
                if col[v] < 0: col[v] = col[u] ^ 1; q.append(v)
                elif col[v] == col[u]: return False
    return True
def bip_b(graph):
    n = len(graph)
    return any(all((m >> u & 1) != (m >> v & 1) for u in range(n) for v in graph[u]) for m in range(1 << n))
def bip_gen(n, m, bipart):
    side = [ri(0, 1) for _ in range(n)]; es = set()
    for _ in range(m):
        a, b = ri(0, n - 1), ri(0, n - 1)
        if a == b or (bipart and side[a] == side[b]): continue
        es.add((min(a, b), max(a, b)))
    adj = [[] for _ in range(n)]
    for a, b in es: adj[a].append(b); adj[b].append(a)
    return [adj]
check(bip, bip_b, lambda: bip_gen(ri(1, 9), ri(0, 14), R.random() < .5), 400)
P(785, "isBipartite", [["graph", "number[][]"]], "boolean",
"""An undirected graph has nodes `0` to `n - 1` and is given as an adjacency list: `graph[u]` lists the neighbours of `u`. There are no self-loops or repeated edges, `v` is in `graph[u]` exactly when `u` is in `graph[v]`, and the graph may be disconnected.

Return `true` if the nodes can be split into two groups so that every edge joins nodes from different groups, and `false` otherwise.

Constraints: 1 ≤ n ≤ 300, 0 ≤ graph[u].length < n.""", bip,
 [[[[1], [0, 2], [1]]], [[[1, 2], [0, 2], [0, 1]]], [[[1], [0], [3], [2]]],
  [[[]]], [[[1, 2, 3, 4], [0, 2], [0, 1], [0], [0]]], [[[1, 4], [0, 2], [1, 3], [2, 4], [3, 0]]]] +
 [bip_gen(ri(5, 20), ri(5, 30), R.random() < .5) for _ in range(3)] + [bip_gen(300, 1200, True), bip_gen(300, 1200, False), bip_gen(300, 150, False)])

dump(__file__)

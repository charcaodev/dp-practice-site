from pk import *

# ================= GAME =================

# ---- 294 Flip Game II ----
def flipwin(s):
    @lru_cache(None)
    def win(t):
        for i in range(len(t) - 1):
            if t[i] == t[i + 1] == "+" and not win(t[:i] + "--" + t[i + 2:]): return True
        return False
    # split into independent runs of '+' and use Grundy values (fast reference)
    runs = [len(r) for r in s.split("-") if r]
    g = [0] * (max(runs, default=0) + 1)
    for n in range(2, len(g)):
        seen = {g[i] ^ g[n - i - 2] for i in range(n - 1)}
        m = 0
        while m in seen: m += 1
        g[n] = m
    x = 0
    for r in runs: x ^= g[r]
    return x != 0
def flipbrute(s):
    @lru_cache(None)
    def win(t):
        for i in range(len(t) - 1):
            if t[i] == t[i + 1] == "+" and not win(t[:i] + "--" + t[i + 2:]): return True
        return False
    return win(s)
check(flipwin, flipbrute, lambda: [word(ri(1, 12), "++-")])
P(294, "canWin", [["currentState", "string"]], "boolean",
"""A string contains only `'+'` and `'-'`. Two players alternate turns; on a turn a player picks two adjacent `'+'` characters and turns them both into `'-'`. A player who has no such pair on their turn loses. Return whether the player who moves first can force a win.

Constraints: 1 ≤ currentState.length ≤ 60.""", flipwin,
 [["++++"], ["+"], ["+++++"], ["--"], ["++"], ["+++-+++"], ["++++++++"], ["-+-+-+"]] + [[word(ri(20, 60), "+++-")] for _ in range(6)])

# ---- 464 Can I Win ----
def caniwin(m, t):
    if t <= 0: return True
    if m * (m + 1) // 2 < t: return False
    @lru_cache(None)
    def win(mask, need):
        for i in range(m, 0, -1):
            if not mask >> i & 1:
                if i >= need or not win(mask | 1 << i, need - i): return True
        return False
    return win(0, t)
def caniwinbrute(m, t):
    if t <= 0: return True
    if m * (m + 1) // 2 < t: return False
    def w(used, total):
        return any(total + i >= t or not w(used | {i}, total + i) for i in range(1, m + 1) if i not in used)
    return w(frozenset(), 0)
check(caniwin, caniwinbrute, lambda: [ri(1, 7), ri(0, 30)])
P(464, "canIWin", [["maxChoosableInteger", "number"], ["desiredTotal", "number"]], "boolean",
"""Two players share a running total that starts at 0. They alternate turns, and on each turn a player picks a number from 1 to `maxChoosableInteger` that nobody has picked before and adds it to the total. The player whose pick makes the total reach or exceed `desiredTotal` wins. If every number gets used without reaching it, nobody wins. If `desiredTotal` is 0 the first player wins at once.

Return whether the first player can force a win, assuming both play optimally.

Constraints: 1 ≤ maxChoosableInteger ≤ 16, 0 ≤ desiredTotal ≤ 200.""", caniwin,
 [[10, 11], [10, 0], [10, 1], [4, 6], [5, 50], [16, 136], [16, 100], [12, 40], [15, 77], [14, 60], [16, 130], [1, 1]])

# ---- 877 Stone Game ----
def sg1(p):
    n = len(p); d = p[:]
    for L in range(2, n + 1):
        d = [max(p[i] - d[i + 1], p[i + L - 1] - d[i]) for i in range(n - L + 1)]
    return d[0] > 0
def sg1brute(p):
    @lru_cache(None)
    def f(i, j): return 0 if i > j else max(p[i] - f(i + 1, j), p[j] - f(i, j - 1))
    return f(0, len(p) - 1) > 0
def oddsum(n, hi):
    a = arr(n, 1, hi)
    if sum(a) % 2 == 0: a[0] += 1 if a[0] < hi else -1
    return a
check(sg1, sg1brute, lambda: [oddsum(2 * ri(1, 5), 9)])
P(877, "stoneGame", [["piles", "number[]"]], "boolean",
"""An even number of piles of stones stand in a row; pile `i` holds `piles[i]` stones and the total number of stones is odd. Alice and Bob alternate turns, Alice first. On a turn a player takes the whole pile at either the left or the right end of the row. When no piles remain, whoever holds more stones wins. Return whether Alice wins when both play optimally.

Constraints: 2 ≤ piles.length ≤ 300, piles.length is even, 1 ≤ piles[i] ≤ 500, sum(piles) is odd.""", sg1,
 [[[5, 3, 4, 5]], [[3, 7, 2, 3]], [[1, 2]], [[2, 1]]] + [[oddsum(2 * ri(1, 20), 500)] for _ in range(5)] + [[oddsum(300, 500)]])

# ---- 913 Cat and Mouse ----
def catmouse(graph):
    n = len(graph)
    # state (m, c, t) t=0 mouse to move, 1 cat to move; result 1 mouse, 2 cat
    res = {}; deg = {}
    for m in range(n):
        for c in range(n):
            deg[m, c, 0] = len(graph[m])
            deg[m, c, 1] = len(graph[c]) - (0 in graph[c])
    q = deque()
    for c in range(1, n):
        for t in (0, 1):
            res[0, c, t] = 1; q.append((0, c, t))
            res[c, c, t] = 2; q.append((c, c, t))
    while q:
        m, c, t = q.popleft(); r = res[m, c, t]
        if t == 1:  # previous was mouse to move
            for pm in graph[m]:
                s = (pm, c, 0)
                if s in res: continue
                if r == 1: res[s] = 1; q.append(s)
                else:
                    deg[s] -= 1
                    if deg[s] == 0: res[s] = 2; q.append(s)
        else:
            for pc in graph[c]:
                if pc == 0: continue
                s = (m, pc, 1)
                if s in res: continue
                if r == 2: res[s] = 2; q.append(s)
                else:
                    deg[s] -= 1
                    if deg[s] == 0: res[s] = 1; q.append(s)
    return res.get((1, 2, 0), 0)
def catmousebrute(graph):
    # finite-horizon value iteration; horizon well beyond the number of states
    n = len(graph); H = 4 * n * n + 4
    val = {(m, c, t): 0 for m in range(n) for c in range(n) for t in (0, 1)}
    def term(m, c):
        if m == 0: return 1
        if m == c: return 2
        return None
    for _ in range(H):
        nv = {}
        for (m, c, t) in val:
            x = term(m, c)
            if x is not None: nv[m, c, t] = x; continue
            if t == 0:
                outs = [val[pm, c, 1] for pm in graph[m]]
                nv[m, c, t] = 1 if 1 in outs else (0 if 0 in outs else 2)
            else:
                outs = [val[m, pc, 0] for pc in graph[c] if pc != 0]
                nv[m, c, t] = 2 if 2 in outs else (0 if 0 in outs else 1)
        val = nv
    return val[1, 2, 0]
def rgraph(n, p):
    while True:
        adj = [set() for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                if R.random() < p: adj[i].add(j); adj[j].add(i)
        if all(adj[i] for i in range(n)) and adj[2] - {0}:
            return [sorted(a) for a in adj]
check(catmouse, catmousebrute, lambda: [rgraph(ri(3, 7), R.choice([0.3, 0.5]))], n=150)
P(913, "catMouseGame", [["graph", "number[][]"]], "number",
"""An undirected graph has nodes `0..n-1`; `graph[i]` lists the neighbours of node `i`. A mouse starts on node 1 and a cat on node 2; node 0 is a hole. They alternate moves, the mouse first, and each move goes along one edge to a neighbouring node (staying put is not allowed). The cat may never step onto node 0.

The cat wins as soon as it is on the same node as the mouse. The mouse wins as soon as it reaches node 0. If a position (both locations and whose turn it is) ever repeats, the game is a draw.

With both playing optimally, return 1 if the mouse wins, 2 if the cat wins, or 0 for a draw.

Constraints: 3 ≤ graph.length ≤ 50, the graph has no self-loops or repeated edges, every node has at least one neighbour, and node 2 has a neighbour other than node 0.""", catmouse,
 [[[[2, 5], [3], [0, 4, 5], [1, 4, 5], [2, 3], [0, 2, 3]]], [[[1, 3], [0], [3], [0, 2]]], [[[2], [2], [0, 1]]]] +
 [[rgraph(ri(5, 12), 0.3)] for _ in range(4)] + [[rgraph(50, 0.06)], [rgraph(50, 0.1)], [rgraph(40, 0.08)]])

# ---- 1025 Divisor Game ----
def divgame(n):
    w = [False] * (n + 1)
    for k in range(2, n + 1):
        w[k] = any(k % x == 0 and not w[k - x] for x in range(1, k))
    return w[n]
assert all(divgame(n) == (n % 2 == 0) for n in range(1, 60))
P(1025, "divisorGame", [["n", "number"]], "boolean",
"""A board shows the number `n`. Alice and Bob alternate turns, Alice first. On a turn the player chooses some `x` with `0 < x < current` that divides the current number exactly, and replaces the current number with `current − x`. A player who cannot move loses. Return whether Alice wins when both play optimally.

Constraints: 1 ≤ n ≤ 1000.""", lambda n: n % 2 == 0,
 [[2], [3], [1], [4], [7], [100], [999], [1000], [512]])

# ---- 1406 Stone Game III ----
def sg3(v):
    n = len(v); d = [0] * (n + 4)
    for i in range(n - 1, -1, -1):
        s = 0; b = -10**18
        for k in range(3):
            if i + k < n: s += v[i + k]; b = max(b, s - d[i + k + 1])
        d[i] = b
    return "Alice" if d[0] > 0 else "Bob" if d[0] < 0 else "Tie"
def sg3brute(v):
    @lru_cache(None)
    def f(i):
        if i >= len(v): return 0
        return max(sum(v[i:i + k]) - f(i + k) for k in (1, 2, 3) if i + k <= len(v))
    x = f(0); return "Alice" if x > 0 else "Bob" if x < 0 else "Tie"
check(sg3, sg3brute, lambda: [arr(ri(1, 10), -5, 5)])
P(1406, "stoneGameIII", [["stoneValue", "number[]"]], "string",
"""Stones stand in a row and stone `i` is worth `stoneValue[i]` points (possibly negative). Alice and Bob alternate turns, Alice first. On a turn a player takes the first 1, 2 or 3 remaining stones from the left and adds their values to their score. The game ends when no stones remain. Both start at 0 and play to maximise their own final score minus the opponent's.

Return `"Alice"` if Alice ends with more points, `"Bob"` if Bob does, or `"Tie"` if they are equal.

Constraints: 1 ≤ stoneValue.length ≤ 6000, −1000 ≤ stoneValue[i] ≤ 1000.""", sg3,
 [[[1, 2, 3, 7]], [[1, 2, 3, -9]], [[1, 2, 3, 6]], [[-1, -2, -3]], [[0]], [[-5]]] + [[arr(ri(1, 30), -10, 10)] for _ in range(4)] + [[arr(6000, -1000, 1000)]])

# ---- 1510 Stone Game IV ----
_W4 = []
def sg4(n):
    while len(_W4) <= n:
        k = len(_W4); j = 1; w = False
        while j * j <= k:
            if not _W4[k - j * j]: w = True; break
            j += 1
        _W4.append(w)
    return _W4[n]
def sg4brute(n):
    @lru_cache(None)
    def f(k): return any(not f(k - j * j) for j in range(1, math.isqrt(k) + 1))
    return f(n)
check(sg4, sg4brute, lambda: [ri(1, 200)])
P(1510, "winnerSquareGame", [["n", "number"]], "boolean",
"""A pile holds `n` stones. Alice and Bob alternate turns, Alice first. On a turn a player removes a positive perfect-square number of stones (1, 4, 9, ...), no more than remain. A player who cannot move loses. Return whether Alice wins when both play optimally.

Constraints: 1 ≤ n ≤ 3·10⁴.""", sg4,
 [[1], [2], [4], [7], [17], [5], [3], [100], [12345], [29999], [30000]])

# ---- 1563 Stone Game V ----
def sg5(v):
    n = len(v); pre = list(accumulate(v, initial=0))
    d = [[0] * n for _ in range(n)]
    for L in range(2, n + 1):
        for i in range(n - L + 1):
            j = i + L - 1; b = 0
            for k in range(i, j):
                l = pre[k + 1] - pre[i]; r = pre[j + 1] - pre[k + 1]
                if l < r: c = l + d[i][k]
                elif l > r: c = r + d[k + 1][j]
                else: c = l + max(d[i][k], d[k + 1][j])
                if c > b: b = c
            d[i][j] = b
    return d[0][n - 1]
def sg5brute(v):
    def f(a):
        if len(a) == 1: return 0
        b = 0
        for k in range(1, len(a)):
            L, Rr = a[:k], a[k:]; l, r = sum(L), sum(Rr)
            opts = []
            if l <= r: opts.append(l + f(L))
            if r <= l: opts.append(r + f(Rr))
            b = max(b, max(opts))
        return b
    return f(v)
check(sg5, sg5brute, lambda: [arr(ri(1, 7), 1, 6)])
P(1563, "stoneGameV", [["stoneValue", "number[]"]], "number",
"""Stones stand in a row and stone `i` has value `stoneValue[i]`. Each round, Alice cuts the current row into two non-empty contiguous parts. Bob computes the sum of each part and throws away the part with the larger sum; Alice adds the sum of the part that remains to her score. If the two sums are equal, Alice chooses which part is thrown away. The game continues with the remaining part and ends when a single stone is left. Alice starts with 0 points.

Return the largest score Alice can reach.

Constraints: 1 ≤ stoneValue.length ≤ 120, 1 ≤ stoneValue[i] ≤ 10⁶.""", sg5,
 [[[6, 2, 3, 4, 5, 5]], [[7, 7, 7, 7, 7, 7, 7]], [[4]], [[1, 1]], [[1, 2]]] + [[arr(ri(2, 20), 1, 10)] for _ in range(3)] + [[arr(120, 1, 10**6)], [arr(100, 1, 3)]])

# ---- 1690 Stone Game VII ----
def sg7(s):
    n = len(s); pre = list(accumulate(s, initial=0)); d = [0] * n
    for L in range(2, n + 1):
        d = [max(pre[i + L] - pre[i + 1] - d[i + 1], pre[i + L - 1] - pre[i] - d[i]) for i in range(n - L + 1)]
    return d[0]
def sg7brute(s):
    @lru_cache(None)
    def f(i, j):
        if i >= j: return 0
        return max(sum(s[i + 1:j + 1]) - f(i + 1, j), sum(s[i:j]) - f(i, j - 1))
    return f(0, len(s) - 1)
check(sg7, sg7brute, lambda: [arr(ri(2, 9), 1, 10)])
P(1690, "stoneGameVII", [["stones", "number[]"]], "number",
"""Stones stand in a row; stone `i` has value `stones[i]`. Alice and Bob alternate turns, Alice first. On a turn a player removes either the leftmost or the rightmost stone and scores the sum of the values of the stones that are still in the row afterwards. The game ends when no stones remain.

Alice plays to make (Alice's score − Bob's score) as large as possible, and Bob plays to make it as small as possible. Return that difference under optimal play.

Constraints: 2 ≤ stones.length ≤ 400, 1 ≤ stones[i] ≤ 1000.""", sg7,
 [[[5, 3, 1, 4, 2]], [[7, 90, 5, 1, 100, 10, 10, 2]], [[1, 1]], [[3, 9]], [[5, 5, 5, 5, 5]]] + [[arr(ri(2, 40), 1, 1000)] for _ in range(4)] + [[arr(400, 1, 1000)]])

# ---- 1728 Cat and Mouse II ----
def catmouse2(g, cj, mj):
    rows, cols = len(g), len(g[0]); cells = [(i, j) for i in range(rows) for j in range(cols) if g[i][j] != "#"]
    idx = {p: k for k, p in enumerate(cells)}; N = len(cells)
    def moves(k, jump):
        i, j = cells[k]; out = [k]
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for s in range(1, jump + 1):
                p = (i + di * s, j + dj * s)
                if p not in idx: break
                out.append(idx[p])
        return out
    mmv = [moves(k, mj) for k in range(N)]; cmv = [moves(k, cj) for k in range(N)]
    find = lambda ch: next(idx[(i, j)] for i in range(rows) for j in range(cols) if g[i][j] == ch)
    M, C, F = find("M"), find("C"), find("F")
    res = {}; deg = {}; q = deque()
    for m in range(N):
        for c in range(N):
            deg[m, c, 0] = len(mmv[m]); deg[m, c, 1] = len(cmv[c])
            for t in (0, 1):
                if m == c or c == F: res[m, c, t] = 2; q.append((m, c, t))
                elif m == F: res[m, c, t] = 1; q.append((m, c, t))
    while q:
        m, c, t = q.popleft(); r = res[m, c, t]
        if t == 1:
            for pm in mmv[m]:  # moves are symmetric
                s = (pm, c, 0)
                if s in res: continue
                if r == 1: res[s] = 1; q.append(s)
                else:
                    deg[s] -= 1
                    if deg[s] == 0: res[s] = 2; q.append(s)
        else:
            for pc in cmv[c]:
                s = (m, pc, 1)
                if s in res: continue
                if r == 2: res[s] = 2; q.append(s)
                else:
                    deg[s] -= 1
                    if deg[s] == 0: res[s] = 1; q.append(s)
    return res.get((M, C, 0), 2) == 1
def catmouse2brute(g, cj, mj):
    rows, cols = len(g), len(g[0])
    def moves(p, jump):
        i, j = p; out = [p]
        for di, dj in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for s in range(1, jump + 1):
                a, b = i + di * s, j + dj * s
                if not (0 <= a < rows and 0 <= b < cols) or g[a][b] == "#": break
                out.append((a, b))
        return out
    cells = [(i, j) for i in range(rows) for j in range(cols) if g[i][j] != "#"]
    pos = {g[i][j]: (i, j) for i, j in cells}
    F = pos["F"]
    # win[m,c,t] = mouse can force a win within h half-moves; iterate h up to #states
    win = set()
    for _ in range(2 * len(cells) ** 2 + 2):
        nw = set()
        for m in cells:
            for c in cells:
                if m == c or c == F: continue
                if m == F: nw.add((m, c, 0)); nw.add((m, c, 1)); continue
                if any((pm, c, 1) in win for pm in moves(m, mj)): nw.add((m, c, 0))
                if all((m, pc, 0) in win for pc in moves(c, cj)): nw.add((m, c, 1))
        if nw == win: break
        win = nw
    return (pos["M"], pos["C"], 0) in win
def rgrid2(r, c):
    cells = [[R.choice("....#") for _ in range(c)] for _ in range(r)]
    ps = R.sample([(i, j) for i in range(r) for j in range(c)], 3)
    for ch, (i, j) in zip("CMF", ps): cells[i][j] = ch
    return ["".join(row) for row in cells]
check(catmouse2, catmouse2brute, lambda: [rgrid2(ri(1, 4), ri(3, 4)), ri(1, 3), ri(1, 3)], n=150)
P(1728, "canMouseWin", [["grid", "string[]"], ["catJump", "number"], ["mouseJump", "number"]], "boolean",
"""A grid contains walls `'#'`, floor `'.'`, and exactly one each of `'C'` (the cat), `'M'` (the mouse) and `'F'` (the food); those three cells are floor too. The mouse and cat alternate turns, the mouse first. On its turn an animal either stays where it is or moves in one of the four directions by 1 up to its jump limit (`mouseJump` for the mouse, `catJump` for the cat) cells, without leaving the grid or passing through or landing on a wall. The animals may jump over each other.

The game ends as soon as one of these happens: the cat lands on the mouse's cell (cat wins), the cat reaches the food first (cat wins), or the mouse reaches the food first (mouse wins). If the mouse cannot force reaching the food, the cat wins (a game that never ends counts as a cat win).

Return whether the mouse wins when both play optimally.

Constraints: 1 ≤ rows, cols ≤ 8, 1 ≤ catJump, mouseJump ≤ 8.""", catmouse2,
 [[["####F", "#C...", "M...."], 1, 2], [["M.C...F"], 1, 4], [["M.C...F"], 1, 3], [["C...#", "...#F", "....#", "M...."], 2, 5], [[".M...", "..#..", "#..#.", "C#.#.", "...#F"], 3, 1]] +
 [[rgrid2(ri(3, 8), ri(3, 8)), ri(1, 4), ri(1, 4)] for _ in range(5)] + [[rgrid2(8, 8), 2, 3], [rgrid2(8, 8), 1, 1]])

# ---- 1872 Stone Game VIII ----
def sg8(s):
    pre = list(accumulate(s)); n = len(s); best = pre[-1]
    for i in range(n - 2, 0, -1): best = max(best, pre[i] - best)
    return best
def sg8brute(s):
    @lru_cache(None)
    def f(a):
        if len(a) == 1: return 0
        return max(sum(a[:x]) - f((sum(a[:x]),) + a[x:]) for x in range(2, len(a) + 1))
    return f(tuple(s))
check(sg8, sg8brute, lambda: [arr(ri(2, 7), -6, 6)])
P(1872, "stoneGameVIII", [["stones", "number[]"]], "number",
"""Stones stand in a row with values `stones[i]` (possibly negative). Alice and Bob alternate turns, Alice first, while more than one stone remains. On a turn a player picks some `x > 1`, removes the leftmost `x` stones, scores their total value, and puts one new stone with that total value at the left end of the row.

Alice plays to make (Alice's score − Bob's score) as large as possible, and Bob plays to make it as small as possible. Return that difference under optimal play.

Constraints: 2 ≤ stones.length ≤ 10⁵, −10⁴ ≤ stones[i] ≤ 10⁴.""", sg8,
 [[[-1, 2, -3, 4, -5]], [[7, -6, 5, 10, 5, -2, -6]], [[-10, -12]], [[3, 3]], [[0, 0, 0]]] + [[arr(ri(2, 30), -20, 20)] for _ in range(4)] + [[arr(4000, -10000, 10000)]])

# ---- 1900 Earliest and Latest Rounds ----
def rounds(n, a, b):
    @lru_cache(None)
    def f(n, a, b):  # positions 1-indexed, a < b
        if a + b == n + 1: return (1, 1)
        pairs = [(i, n + 1 - i) for i in range(1, n // 2 + 1)]
        free = [p for p in pairs if a not in p and b not in p]
        lo, hi = 99, 0
        for mask in range(1 << len(free)):
            win = {p[mask >> k & 1] for k, p in enumerate(free)}
            win.add(a); win.add(b)
            if n % 2: win.add((n + 1) // 2)
            na = sum(1 for w in win if w <= a); nb = sum(1 for w in win if w <= b)
            x, y = f((n + 1) // 2, na, nb); lo = min(lo, x + 1); hi = max(hi, y + 1)
        return (lo, hi)
    return list(f(n, a, b))
def roundsbrute(n, a, b):
    lo, hi = 99, 0
    def go(line, r):
        nonlocal lo, hi
        m = len(line); fights = []
        for i in range(m // 2):
            x, y = line[i], line[m - 1 - i]
            if {x, y} == {a, b}: lo = min(lo, r); hi = max(hi, r); return
            fights.append((x, y))
        for choice in product(*[[x] if x in (a, b) else [y] if y in (a, b) else [x, y] for x, y in fights]):
            nl = set(choice)
            if m % 2: nl.add(line[m // 2])
            go(sorted(nl), r + 1)
    go(list(range(1, n + 1)), 1)
    return [lo, hi]
def rpair(n):
    a, b = sorted(R.sample(range(1, n + 1), 2)); return [n, a, b]
check(rounds, roundsbrute, lambda: rpair(ri(2, 10)))
P(1900, "earliestAndLatest", [["n", "number"], ["firstPlayer", "number"], ["secondPlayer", "number"]], "number[]",
"""`n` players stand in a line, numbered `1..n` by position. In each round, the i-th player from the front plays the i-th player from the back; if the line has odd length, the middle player advances without playing. Winners then line up again in increasing order of their original numbers, and the next round begins.

Players `firstPlayer` and `secondPlayer` beat everyone except each other. In any other match you may decide who wins. Return `[earliest, latest]`: the earliest and the latest round number (rounds count from 1) in which the two of them can meet.

Constraints: 2 ≤ n ≤ 28, 1 ≤ firstPlayer < secondPlayer ≤ n.""", rounds,
 [[11, 2, 4], [5, 1, 5], [6, 2, 3], [2, 1, 2], [3, 1, 2], [28, 1, 28], [28, 1, 2], [28, 13, 15], [27, 5, 20]] + [rpair(ri(10, 28)) for _ in range(4)])

# ---- 1908 Game of Nim ----
def nim(p): return reduce(lambda x, y: x ^ y, p) != 0
def nimbrute(p):
    @lru_cache(None)
    def w(t): return any(not w(tuple(sorted(t[:i] + (t[i] - k,) + t[i + 1:]))) for i in range(len(t)) for k in range(1, t[i] + 1))
    return w(tuple(sorted(p)))
check(nim, nimbrute, lambda: [arr(ri(1, 4), 1, 5)])
P(1908, "nimGame", [["piles", "number[]"]], "boolean",
"""There are several piles; pile `i` holds `piles[i]` stones. Alice and Bob alternate turns, Alice first. On a turn a player chooses one non-empty pile and removes any positive number of stones from it. A player who cannot move (all piles empty) loses. Return whether Alice wins when both play optimally.

Constraints: 1 ≤ piles.length ≤ 7, 1 ≤ piles[i] ≤ 7.""", nim,
 [[[1]], [[1, 1]], [[1, 2, 3]], [[3, 4, 5]], [[7, 7, 7, 7]], [[7]], [[2, 2, 5, 6, 1]]] + [[arr(ri(1, 7), 1, 7)] for _ in range(5)])

# ---- 2005 Fibonacci tree removal game ----
def fibgame(n):
    g = [None, 0]  # Grundy value of order(k); order(0) is empty
    for k in range(2, n + 1):
        x = 0
        if k - 2 >= 1: x ^= g[k - 2] + 1
        x ^= g[k - 1] + 1
        g.append(x)
    return g[n] != 0
def fibbrute(n):
    # build the tree explicitly; node list with children
    kids = []
    def mk(k):
        if k <= 0: return None
        v = len(kids); kids.append([])
        l = mk(k - 2); r = mk(k - 1)
        kids[v] = [c for c in (l, r) if c is not None]
        return v
    mk(n); N = len(kids)
    sub = [0] * N
    for v in range(N - 1, -1, -1):
        sub[v] = 1 << v
        for c in kids[v]: sub[v] |= sub[c]
    @lru_cache(None)
    def win(alive):
        for v in range(1, N):
            if alive >> v & 1 and not win(alive & ~sub[v]): return True
        return False  # only the root left to take, or every move loses
    return win((1 << N) - 1)
assert all(fibgame(n) == fibbrute(n) for n in range(1, 8))
assert all(fibgame(n) == (n % 6 != 1) for n in range(1, 101))
P(2005, "findGameWinner", [["n", "number"]], "boolean",
"""A Fibonacci tree of order `k` is defined as: order 0 is the empty tree, order 1 is a single node, and order `k ≥ 2` is a root whose left subtree is a Fibonacci tree of order `k − 2` and whose right subtree is one of order `k − 1`.

Alice and Bob play on the Fibonacci tree of order `n`, alternating turns with Alice first. On a turn a player picks any remaining node and deletes it together with its whole subtree. The player who is forced to delete the root loses. Return whether Alice wins when both play optimally.

Constraints: 1 ≤ n ≤ 100.""", fibgame,
 [[3], [1], [2], [7], [6], [13], [50], [97], [100], [8]])

# ================= TREE =================

# ---- 95 Unique BSTs II (as preorders) ----
def bsts(n):
    @lru_cache(None)
    def gen(lo, hi):
        if lo > hi: return [[]]
        out = []
        for r in range(lo, hi + 1):
            for L in gen(lo, r - 1):
                for Rr in gen(r + 1, hi): out.append([r] + L + Rr)
        return out
    return gen(1, n)
def bstsbrute(n):
    def ins(t, v):
        if t is None: return [v, None, None]
        return [t[0], ins(t[1], v), t[2]] if v < t[0] else [t[0], t[1], ins(t[2], v)]
    def pre(t): return [] if t is None else [t[0]] + pre(t[1]) + pre(t[2])
    s = set()
    for p in permutations(range(1, n + 1)):
        t = None
        for v in p: t = ins(t, v)
        s.add(tuple(pre(t)))
    return sorted(map(list, s))
check(lambda n: sorted(bsts(n)), bstsbrute, lambda: [ri(1, 6)], n=20)
P(95, "generateTrees", [["n", "number"]], "number[][]",
"""Consider every structurally different binary search tree whose nodes hold exactly the values `1..n`. Describe each tree by its preorder traversal (root, then left subtree, then right subtree); this list identifies the tree uniquely. Return the preorder lists of all such trees, in any order.

Constraints: 1 ≤ n ≤ 7.""", bsts, [[3], [1], [2], [4], [5], [6], [7], [7]], cmp="sorted")

# ---- 823 Binary Trees With Factors ----
def factrees(a):
    a = sorted(a); d = {}; s = set(a)
    for x in a:
        c = 1
        for y in a:
            if y * y > x: break
            if x % y == 0 and x // y in s:
                c += d[y] * d[x // y] * (1 if y * y == x else 2)
        d[x] = c % MOD
    return sum(d.values()) % MOD
def factbrute(a):
    s = set(a)
    @lru_cache(None)
    def f(x): return 1 + sum(f(y) * f(x // y) for y in a if x % y == 0 and x // y in s)
    return sum(f(x) for x in a) % MOD
def distinct(n, lo, hi): return R.sample(range(lo, hi + 1), n)
check(factrees, factbrute, lambda: [distinct(ri(1, 10), 2, 40)])
P(823, "numFactoredBinaryTrees", [["arr", "number[]"]], "number",
"""You are given distinct integers `arr`, each greater than 1. Build binary trees whose node values come from `arr` (each value may be used any number of times), where every node that is not a leaf has exactly two children and its value equals the product of its two children's values. Return the number of such trees, modulo 10⁹ + 7. Two trees count as different if they differ in shape or in any node value (swapping the two children of a node gives a different tree when the children differ).

Constraints: 1 ≤ arr.length ≤ 500, 2 ≤ arr[i] ≤ 10⁹, all values distinct.""", factrees,
 [[[2, 4]], [[2, 4, 5, 10]], [[7]], [[2, 4, 8, 16, 32, 64, 128, 256, 512, 1024]], [[2, 3, 6, 9, 18, 27, 54]]] +
 [[distinct(ri(5, 60), 2, 200)] for _ in range(3)] + [[[2 ** i * 3 ** j for i in range(1, 30) for j in range(19) if 2 ** i * 3 ** j <= 10**9]], [distinct(500, 2, 10**9)]])

# ================= COUNTING =================

def pascal(n):
    rows = [[1]]
    for _ in range(n - 1): p = rows[-1]; rows.append([1] + [p[i] + p[i + 1] for i in range(len(p) - 1)] + [1])
    return rows
assert all(pascal(n)[-1] == [math.comb(n - 1, k) for k in range(n)] for n in range(1, 20))
P(118, "generate", [["numRows", "number"]], "number[][]",
"""Pascal's triangle starts with a row containing a single 1. Each next row is one longer, begins and ends with 1, and every inner entry is the sum of the two entries just above it. Return the first `numRows` rows.

Constraints: 1 ≤ numRows ≤ 30.""", pascal, [[5], [1], [2], [3], [10], [17], [29], [30]])

def prow(k):
    row = [1]
    for _ in range(k): row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return row
assert all(prow(k) == [math.comb(k, i) for i in range(k + 1)] for k in range(34))
P(119, "getRow", [["rowIndex", "number"]], "number[]",
"""Return row `rowIndex` (counting from 0) of Pascal's triangle, where row 0 is `[1]` and each later row begins and ends with 1 and has every inner entry equal to the sum of the two entries above it.

Constraints: 0 ≤ rowIndex ≤ 33.""", prow, [[3], [0], [1], [2], [6], [20], [32], [33]])

def derange(n):
    a, b = 1, 0  # D(0), D(1)
    for k in range(2, n + 1): a, b = b, (k - 1) * (a + b) % MOD
    return b if n >= 1 else a
assert [derange(n) for n in range(1, 8)] == [sum(all(p[i] != i for i in range(n)) for p in permutations(range(n))) for n in range(1, 8)]
P(634, "findDerangement", [["n", "number"]], "number",
"""A derangement of the numbers `1..n` is an ordering in which no number stands in its own position (number `i` is never at position `i`). Return how many derangements of `1..n` exist, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 2·10⁵.""", derange, [[3], [2], [1], [4], [10], [13], [1000], [200000], [123456]])

def domino(n):
    d = [1, 1, 2]
    for i in range(3, n + 1): d.append((2 * d[-1] + d[-3]) % MOD)
    return d[n]
def dominobrute(n):
    # profile DP over columns, explicit placement of all shapes
    shapes = [[(0, 0), (0, 1)], [(0, 0), (1, 0)],
              [(0, 0), (1, 0), (0, 1)], [(0, 0), (1, 0), (1, 1)], [(0, 0), (0, 1), (1, 1)], [(1, 0), (0, 1), (1, 1)]]
    @lru_cache(None)
    def f(filled):
        cells = [(r, c) for c in range(n) for r in range(2) if (r, c) not in filled]
        if not cells: return 1
        r0, c0 = cells[0]; tot = 0
        for sh in shapes:
            for (dr, dc) in sh:
                pl = [(r0 + a - dr, c0 + b - dc) for a, b in sh]
                if all(0 <= r < 2 and 0 <= c < n and (r, c) not in filled for r, c in pl) and min(pl, key=lambda p: (p[1], p[0])) == (r0, c0):
                    tot += f(filled | frozenset(pl))
        return tot
    return f(frozenset())
check(domino, dominobrute, lambda: [ri(1, 7)], n=20)
P(790, "numTilings", [["n", "number"]], "number",
"""You have unlimited 2×1 dominoes and L-shaped trominoes (three cells forming an L), and may rotate them. Return the number of ways to tile a board of 2 rows and `n` columns completely, modulo 10⁹ + 7. Two tilings differ if some pair of edge-adjacent cells is covered by one piece in one tiling and not in the other.

Constraints: 1 ≤ n ≤ 1000.""", domino, [[3], [1], [2], [4], [5], [30], [500], [999], [1000]])

def disc(s):
    n = len(s); d = [1]  # d[j]: sequences of first i+1 values ending with relative rank j
    for i, ch in enumerate(s):
        pre = list(accumulate(d, initial=0)); m = i + 2
        if ch == "I": d = [pre[j] % MOD for j in range(m)]
        else: d = [(pre[i + 1] - pre[j]) % MOD for j in range(m)]
    return sum(d) % MOD
def discbrute(s):
    n = len(s)
    return sum(all((p[i] < p[i + 1]) == (s[i] == "I") for i in range(n)) for p in permutations(range(n + 1)))
check(disc, discbrute, lambda: [word(ri(1, 7), "DI")])
P(903, "numPermsDISequence", [["s", "string"]], "number",
"""`s` is a string of length `n` made of `'D'` (decrease) and `'I'` (increase). Count the orderings `p` of the numbers `0..n` such that for every `i`, `p[i] > p[i + 1]` when `s[i]` is `'D'` and `p[i] < p[i + 1]` when `s[i]` is `'I'`. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 200.""", disc,
 [["DID"], ["D"], ["II"], ["DDDD"], ["IDID"]] + [[word(ri(5, 40), "DI")] for _ in range(3)] + [[word(200, "DI")], ["DI" * 100]])

def playlists(n, goal, k):
    d = [[0] * (n + 1) for _ in range(goal + 1)]; d[0][0] = 1
    for i in range(1, goal + 1):
        for j in range(1, min(i, n) + 1):
            d[i][j] = (d[i - 1][j - 1] * (n - j + 1) + d[i - 1][j] * max(j - k, 0)) % MOD
    return d[goal][n]
def playbrute(n, goal, k):
    c = 0
    for p in product(range(n), repeat=goal):
        if len(set(p)) < n: continue
        if all(p[i] not in p[max(0, i - k):i] for i in range(goal)): c += 1
    return c % MOD
def pgen():
    n = ri(1, 4); goal = ri(n, 6); return [n, goal, ri(0, n - 1)]
check(playlists, playbrute, pgen, n=80)
P(920, "numMusicPlaylists", [["n", "number"], ["goal", "number"], ["k", "number"]], "number",
"""You have `n` different songs and want a playlist of exactly `goal` songs (repeats allowed). Every one of the `n` songs must appear at least once, and a song may be played again only after at least `k` other songs have been played since its previous appearance. Return the number of possible playlists, modulo 10⁹ + 7.

Constraints: 0 ≤ k < n ≤ goal ≤ 100.""", playlists,
 [[3, 3, 1], [2, 3, 0], [2, 3, 1], [1, 1, 0], [1, 5, 0], [4, 10, 3], [50, 100, 10], [100, 100, 99], [37, 100, 0], [100, 100, 0]])

def dice(n, k, t):
    d = [1] + [0] * t
    for _ in range(n):
        pre = list(accumulate(d, initial=0))
        d = [(pre[s] - pre[max(0, s - k)]) % MOD for s in range(t + 1)]
    return d[t]
def dicebrute(n, k, t): return sum(sum(p) == t for p in product(range(1, k + 1), repeat=n))
check(dice, dicebrute, lambda: [ri(1, 4), ri(1, 6), ri(1, 25)])
P(1155, "numRollsToTarget", [["n", "number"], ["k", "number"], ["target", "number"]], "number",
"""You roll `n` dice, each with faces numbered `1..k`. Return the number of ordered outcomes (which face each die shows) whose faces sum to exactly `target`, modulo 10⁹ + 7.

Constraints: 1 ≤ n, k ≤ 30, 1 ≤ target ≤ 1000.""", dice,
 [[1, 6, 3], [2, 6, 7], [30, 30, 500], [1, 2, 3], [2, 5, 10], [3, 3, 10], [30, 30, 1000], [30, 30, 30], [10, 7, 40], [25, 12, 150]])

dump(__file__)

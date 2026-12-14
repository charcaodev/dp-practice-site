from pk import *

D4 = [(1, 0), (-1, 0), (0, 1), (0, -1)]

# ---------------- 37 Sudoku Solver ----------------
def sudoku(board):
    rows = [0] * 9; cols = [0] * 9; boxes = [0] * 9; empty = []
    for r in range(9):
        for c in range(9):
            ch = board[r][c]
            if ch == ".": empty.append((r, c))
            else:
                b = 1 << int(ch); rows[r] |= b; cols[c] |= b; boxes[r // 3 * 3 + c // 3] |= b
    FULL = 0b1111111110
    def go():
        if not empty: return True
        best = -1; bestc = 10; bm = 0
        for i, (r, c) in enumerate(empty):
            m = FULL & ~(rows[r] | cols[c] | boxes[r // 3 * 3 + c // 3])
            k = bin(m).count("1")
            if k < bestc: best, bestc, bm = i, k, m
            if k <= 1: break
        if bestc == 0: return False
        r, c = empty[best]; empty[best] = empty[-1]; empty.pop(); x = r // 3 * 3 + c // 3
        for d in range(1, 10):
            b = 1 << d
            if bm & b:
                rows[r] |= b; cols[c] |= b; boxes[x] |= b; board[r][c] = str(d)
                if go(): return True
                rows[r] ^= b; cols[c] ^= b; boxes[x] ^= b
        board[r][c] = "."; empty.append((r, c)); empty[best], empty[-1] = empty[-1], empty[best]
        return False
    go()
    return board

def sud_count(g, limit=2):
    """independent plain backtracking (first empty cell, set checks): number of solutions up to limit"""
    g = [row[:] for row in g]
    def ok(r, c, d):
        if any(g[r][j] == d for j in range(9)) or any(g[i][c] == d for i in range(9)): return False
        br, bc = r // 3 * 3, c // 3 * 3
        return all(g[br + i][bc + j] != d for i in range(3) for j in range(3))
    cnt = 0
    def go(p):
        nonlocal cnt
        while p < 81 and g[p // 9][p % 9] != ".": p += 1
        if p == 81: cnt += 1; return
        r, c = divmod(p, 9)
        for d in "123456789":
            if ok(r, c, d):
                g[r][c] = d; go(p + 1); g[r][c] = "."
                if cnt >= limit: return
    go(0)
    return cnt

def sud_valid(puz, sol):
    D = set("123456789")
    assert all(set(row) == D for row in sol)
    assert all({sol[r][c] for r in range(9)} == D for c in range(9))
    assert all({sol[br + i][bc + j] for i in range(3) for j in range(3)} == D for br in (0, 3, 6) for bc in (0, 3, 6))
    assert all(puz[r][c] in (".", sol[r][c]) for r in range(9) for c in range(9))

def sud_make(target_clues):
    """random solved grid, then remove cells while the solution stays unique"""
    g = [["."] * 9 for _ in range(9)]
    # fill the three diagonal boxes randomly, then complete
    for b in range(3):
        ds = list("123456789"); R.shuffle(ds)
        for i in range(9): g[b * 3 + i // 3][b * 3 + i % 3] = ds[i]
    full = sudoku([r[:] for r in g])
    puz = [r[:] for r in full]
    cells = [(r, c) for r in range(9) for c in range(9)]; R.shuffle(cells)
    clues = 81
    for r, c in cells:
        if clues <= target_clues: break
        keep = puz[r][c]; puz[r][c] = "."
        if sud_count_fast(puz) == 1: clues -= 1
        else: puz[r][c] = keep
    return puz

def sud_count_fast(g):
    """MRV counting (used only for puzzle generation)"""
    g = [r[:] for r in g]; cnt = 0
    def cand(r, c):
        used = set(g[r]) | {g[i][c] for i in range(9)} | {g[r // 3 * 3 + i][c // 3 * 3 + j] for i in range(3) for j in range(3)}
        return [d for d in "123456789" if d not in used]
    def go():
        nonlocal cnt
        best = None
        for r in range(9):
            for c in range(9):
                if g[r][c] == ".":
                    cs = cand(r, c)
                    if best is None or len(cs) < len(best[2]): best = (r, c, cs)
        if best is None: cnt += 1; return
        r, c, cs = best
        for d in cs:
            g[r][c] = d; go(); g[r][c] = "."
            if cnt >= 2: return
    go()
    return cnt

SUD_CLASSIC = ["53..7....", "6..195...", ".98....6.", "8...6...3", "4..8..1..", "...419..5", "....8..79", "........."]
sud_cases = []
for tc in [40, 34, 60, 30, 28, 26, 24, 23, 22, 22]:
    p = sud_make(tc); sud_cases.append([p])
for (p,) in sud_cases:
    s = sudoku([r[:] for r in p]); sud_valid(p, s)
    assert sud_count(p) == 1
# a puzzle with only one empty cell, and one with a single empty row
base = sudoku([r[:] for r in sud_cases[0][0]])
p1 = [r[:] for r in base]; p1[4][4] = "."
p2 = [r[:] for r in base]; p2[7] = ["."] * 9
for p in (p1, p2):
    s = sudoku([r[:] for r in p]); sud_valid(p, s); assert sud_count(p) == 1
sud_cases = sud_cases[:3] + [[p1], [p2]] + sud_cases[3:]

P(37, "solveSudoku", [["board", "string[][]"]], "string[][]",
"""A 9 × 9 Sudoku board is given as rows of single characters: a digit `"1"`–`"9"` for a filled cell, or `"."` for an empty one.

Fill every empty cell so that each row, each column and each of the nine 3 × 3 boxes (the board split into thirds both ways) contains every digit 1–9 exactly once. Filled cells must keep their digits. Return the completed board.

Every test puzzle has exactly one solution.

Constraints: `board` is 9 × 9; each cell is `"1"`–`"9"` or `"."`; the givens never conflict; between 24 and 80 cells are filled.""", sudoku, sud_cases)

# ---------------- 51 / 52 N-Queens ----------------
def nqueens(n):
    res, cols = [], []
    def go(r, used, d1, d2):
        if r == n:
            res.append(["." * c + "Q" + "." * (n - c - 1) for c in cols]); return
        for c in range(n):
            if not (used >> c) & 1 and not (d1 >> (r + c)) & 1 and not (d2 >> (r - c + n)) & 1:
                cols.append(c); go(r + 1, used | 1 << c, d1 | 1 << (r + c), d2 | 1 << (r - c + n)); cols.pop()
    go(0, 0, 0, 0)
    return res
def nqueens_b(n):
    out = []
    for p in permutations(range(n)):
        if len({i + p[i] for i in range(n)}) == n and len({i - p[i] for i in range(n)}) == n:
            out.append(["." * c + "Q" + "." * (n - c - 1) for c in p])
    return out
for n in range(1, 8):
    assert sorted(nqueens(n)) == sorted(nqueens_b(n))
assert len(nqueens(8)) == 92 and nqueens(4) == [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]

P(51, "solveNQueens", [["n", "number"]], "string[][]",
"""Place `n` queens on an `n × n` chessboard so that no two attack each other: no two share a row, a column or a diagonal (in either direction).

Return every such placement. Each placement is a list of `n` strings, one per row from top to bottom, where `"Q"` marks a queen and `"."` an empty square. The placements may be listed in any order.

Constraints: 1 ≤ n ≤ 8.""", nqueens, [[4], [1], [5], [2], [3], [6], [7], [8]], cmp="sorted")

def total_queens(n):
    full = (1 << n) - 1
    def go(cols, d1, d2):
        if cols == full: return 1
        cnt = 0; free = full & ~(cols | d1 | d2)
        while free:
            b = free & -free; free ^= b
            cnt += go(cols | b, ((d1 | b) << 1) & full, (d2 | b) >> 1)
        return cnt
    return go(0, 0, 0)
check(total_queens, lambda n: len(nqueens_b(n)), lambda: [ri(1, 8)], 30)
assert [total_queens(n) for n in range(1, 10)] == [1, 0, 0, 2, 10, 4, 40, 92, 352]

P(52, "totalNQueens", [["n", "number"]], "number",
"""Count the ways to place `n` queens on an `n × n` chessboard so that no two share a row, a column or a diagonal (in either direction).

Constraints: 1 ≤ n ≤ 9.""", total_queens, [[4], [1], [8], [2], [3], [5], [6], [7], [9]])

# ---------------- 1240 Tiling a Rectangle with the Fewest Squares ----------------
def tiling(n, m):
    if n > m: n, m = m, n
    # n rows tall skyline over m columns? use heights per column (width m, height n)
    W, H = m, n
    @lru_cache(None)
    def guill(a, b):
        if a == b: return 1
        if a > b: a, b = b, a
        r = 10 ** 9
        for i in range(1, a // 2 + 1): r = min(r, guill(i, b) + guill(a - i, b))
        for j in range(1, b // 2 + 1): r = min(r, guill(a, j) + guill(a, b - j))
        return r
    best = guill(H, W)
    h = [0] * W
    def go(cnt):
        nonlocal best
        if cnt >= best: return
        mn = min(h)
        if mn == H: best = cnt; return
        i = h.index(mn); j = i
        while j < W and h[j] == mn: j += 1
        for s in range(min(j - i, H - mn), 0, -1):
            if cnt + 1 >= best: return
            for k in range(i, i + s): h[k] += s
            go(cnt + 1)
            for k in range(i, i + s): h[k] -= s
    go(0)
    return best

def tiling_b(n, m):
    """exact DP over fill states: always cover the first empty cell (row-major) with some square"""
    full = (1 << (n * m)) - 1
    @lru_cache(None)
    def f(mask):
        if mask == full: return 0
        p = 0
        while (mask >> p) & 1: p += 1
        r, c = divmod(p, m); best = 10 ** 9; s = 1
        while r + s <= n and c + s <= m:
            sq = 0; ok = True
            for i in range(r, r + s):
                for j in range(c, c + s):
                    if (mask >> (i * m + j)) & 1: ok = False
                    sq |= 1 << (i * m + j)
            if not ok: break
            best = min(best, 1 + f(mask | sq)); s += 1
        return best
    return f(0)
check(tiling, tiling_b, lambda: [ri(1, 6), ri(1, 6)], 60)
assert tiling(2, 3) == 3 and tiling(5, 8) == 5 and tiling(11, 13) == 6 and tiling(13, 11) == 6
assert tiling(7, 7) == 1 and tiling(1, 13) == 13

P(1240, "tilingRectangle", [["n", "number"], ["m", "number"]], "number",
"""A rectangle is `n` units tall and `m` units wide. Cover it completely with squares whose sides are whole numbers, with no overlaps and nothing sticking out. Squares may have different sizes.

Return the smallest number of squares needed.

Constraints: 1 ≤ n, m ≤ 13.""", tiling,
 [[2, 3], [5, 8], [11, 13], [1, 1], [1, 13], [13, 13], [6, 7], [13, 12], [10, 9], [12, 11], [7, 13]])

# ---------------- 2664 The Knight's Tour (lexicographically smallest) ----------------
KM = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]   # sorted by (dr, dc)
def knight(m, n, r, c):
    board = [[-1] * n for _ in range(m)]; N = m * n
    def go(r, c, k):
        board[r][c] = k
        if k == N - 1: return True
        for dr, dc in KM:
            a, b = r + dr, c + dc
            if 0 <= a < m and 0 <= b < n and board[a][b] < 0 and go(a, b, k + 1): return True
        board[r][c] = -1
        return False
    return board if go(r, c, 0) else []
def knight_b(m, n, r, c):
    """enumerate every tour (unordered moves), keep the smallest cell sequence"""
    tours = []; path = [(r, c)]; seen = {(r, c)}
    def go():
        if len(path) == m * n: tours.append(list(path)); return
        x, y = path[-1]
        for dr, dc in reversed(KM):
            a, b = x + dr, y + dc
            if 0 <= a < m and 0 <= b < n and (a, b) not in seen:
                seen.add((a, b)); path.append((a, b)); go(); path.pop(); seen.discard((a, b))
    go()
    if not tours: return []
    t = min(tours); board = [[0] * n for _ in range(m)]
    for k, (a, b) in enumerate(t): board[a][b] = k
    return board
def knight_gen():
    while True:
        m, n = ri(1, 4), ri(1, 4)
        if m * n > 12: continue
        a = [m, n, ri(0, m - 1), ri(0, n - 1)]
        if knight_b(*a): return a
check(knight, knight_b, knight_gen, 60)
assert knight(1, 1, 0, 0) == [[0]]
kn_cases = [[3, 4, 0, 0], [1, 1, 0, 0], [5, 5, 0, 0], [3, 4, 1, 1], [4, 3, 3, 2], [5, 5, 2, 2], [5, 5, 4, 4],
            [5, 5, 0, 2], [5, 5, 1, 3], [4, 5, 0, 0], [5, 4, 2, 1], [3, 5, 0, 0], [5, 3, 1, 2]]
kn_cases = [a for a in kn_cases if knight(*a)]

P(2664, "tourOfKnight", [["m", "number"], ["n", "number"], ["r", "number"], ["c", "number"]], "number[][]",
"""A knight stands on cell `(r, c)` of an `m × n` board. In one move it jumps two cells in one direction (up, down, left or right) and one cell in a perpendicular direction, staying on the board. A tour is a sequence of moves that visits every cell exactly once, starting at `(r, c)`.

Many tours may exist. Write each tour as its list of visited cells `[(r, c), (r₁, c₁), (r₂, c₂), …]` and pick the lexicographically smallest list, comparing cells by row first and then by column.

Return an `m × n` board where each cell holds the step at which that tour visits it: `0` for the starting cell, `1` for the next, and so on up to `m·n − 1`. Every test has at least one tour.

Constraints: 1 ≤ m, n ≤ 5; 0 ≤ r < m; 0 ≤ c < n.""", knight, kn_cases)


# ---------------- 2056 Number of Valid Move Combinations On Chessboard ----------------
ORTH = [(1, 0), (-1, 0), (0, 1), (0, -1)]; DIAG = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
DIRS = {"rook": ORTH, "bishop": DIAG, "queen": ORTH + DIAG}
def piece_moves(p, pos):
    r, c = pos; out = [(0, 0, 0)]
    for dr, dc in DIRS[p]:
        k = 1
        while 1 <= r + dr * k <= 8 and 1 <= c + dc * k <= 8: out.append((dr, dc, k)); k += 1
    return out
def at(pos, mv, t):
    dr, dc, k = mv; s = min(t, k)
    return (pos[0] + dr * s, pos[1] + dc * s)
def move_combos(pieces, positions):
    n = len(pieces); mv = [piece_moves(p, q) for p, q in zip(pieces, positions)]
    traj = [[tuple(at(positions[i], m, t) for t in range(1, 8)) for m in mv[i]] for i in range(n)]
    # comp[i][j][a] = bitmask of moves b of piece j that never collide with move a of piece i
    comp = [[None] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1, n):
            comp[i][j] = [sum(1 << b for b, tb in enumerate(traj[j]) if all(x != y for x, y in zip(ta, tb)))
                          for ta in traj[i]]
    def go(i, allowed):
        # allowed[j] for j >= i: bitmask of still-possible moves of piece j
        if i == n - 1: return bin(allowed[i]).count("1")
        tot = 0; m = allowed[i]
        while m:
            b = m & -m; m ^= b; a = b.bit_length() - 1
            nxt = list(allowed)
            for j in range(i + 1, n): nxt[j] &= comp[i][j][a]
            if all(nxt[j] for j in range(i + 1, n)): tot += go(i + 1, nxt)
        return tot
    return go(0, [(1 << len(x)) - 1 for x in mv])
def move_combos_b(pieces, positions):
    n = len(pieces); cnt = 0
    for combo in product(*[piece_moves(p, q) for p, q in zip(pieces, positions)]):
        ok = True
        for t in range(1, 8):
            cells = [at(positions[i], combo[i], t) for i in range(n)]
            if len(set(cells)) < n: ok = False; break
        cnt += ok
    return cnt
def mc_gen(nmax=4, kinds=("rook", "bishop", "queen")):
    n = ri(1, nmax); ps = []
    for _ in range(n):
        k = R.choice(kinds)
        while k == "queen" and "queen" in ps: k = R.choice(kinds)
        ps.append(k)
    cells = R.sample([(r, c) for r in range(1, 9) for c in range(1, 9)], n)
    return [ps, [list(x) for x in cells]]
check(move_combos, move_combos_b, lambda: mc_gen(2), 100)
check(move_combos, move_combos_b, lambda: mc_gen(3, ("rook", "bishop")), 15)
assert move_combos(["rook"], [[1, 1]]) == 15 and move_combos(["queen"], [[1, 1]]) == 22 and move_combos(["bishop"], [[4, 3]]) == 12
assert move_combos(["rook", "rook"], [[1, 1], [8, 8]]) == 223

def mc_clustered(ps):
    r0, c0 = ri(1, 6), ri(1, 6)
    cells = R.sample([(r, c) for r in range(r0, r0 + 3) for c in range(c0, c0 + 3)], len(ps))
    return [ps, [list(x) for x in cells]]
mc_cases = [[["rook"], [[1, 1]]], [["queen"], [[1, 1]]], [["rook", "bishop"], [[1, 1], [2, 2]]],
            [["bishop"], [[4, 3]]], [["rook", "rook"], [[1, 1], [1, 2]]], [["queen", "bishop"], [[5, 5], [5, 6]]],
            [["rook", "rook", "bishop"], [[2, 2], [2, 5], [6, 3]]]] + \
           [mc_clustered(["queen", "rook", "rook", "bishop"]), mc_clustered(["rook", "rook", "rook", "rook"]),
            mc_clustered(["bishop", "bishop", "queen", "rook"]), [["queen", "rook", "rook", "rook"], [[4, 4], [4, 5], [5, 4], [5, 5]]],
            mc_gen(4), mc_gen(4)]

P(2056, "countCombinations", [["pieces", "string[]"], ["positions", "number[][]"]], "number",
"""An 8 × 8 chessboard holds a few pieces. `pieces[i]` is `"rook"`, `"queen"` or `"bishop"`, and `positions[i] = [r, c]` is its square (rows and columns numbered 1 to 8). No two pieces start on the same square.

Every piece picks a destination: either its own square (it stays put), or a square reachable along one of its directions — horizontal and vertical lines for a rook, diagonals for a bishop, both for a queen — any distance away but on the board. Then all pieces start moving at the same moment. Each second, every piece that has not yet arrived moves one square along its line toward its destination; a piece that has arrived stays there.

A choice of destinations for all pieces is a *move combination*. It is invalid if at some second two pieces stand on the same square; otherwise it is valid. Two pieces that stand next to each other and move toward each other simply swap squares in that second, which is allowed. Pieces never block each other in any other way.

Return the number of valid move combinations.

Constraints: 1 ≤ pieces.length ≤ 4; at most one piece is a queen; 1 ≤ r, c ≤ 8; all positions are distinct.""", move_combos, mc_cases)

# ---------------- 425 Word Squares ----------------
def word_squares(words):
    L = len(words[0]); pref = defaultdict(list)
    for w in words:
        for k in range(L + 1): pref[w[:k]].append(w)
    res, sq = [], []
    def go():
        k = len(sq)
        if k == L: res.append(list(sq)); return
        for w in pref.get("".join(s[k] for s in sq), []):
            sq.append(w); go(); sq.pop()
    go()
    return res
def word_squares_b(words):
    L = len(words[0])
    return [list(p) for p in product(words, repeat=L) if all(p[i][j] == p[j][i] for i in range(L) for j in range(L))]
def ws_gen(n, L, abc):
    n = min(n, len(abc) ** L); s = set()
    while len(s) < n: s.add(word(L, abc))
    s = list(s); R.shuffle(s); return [s]
check(word_squares, word_squares_b, lambda: ws_gen(ri(1, 8), ri(1, 4), "abc"), 150)
assert sorted(word_squares(["ball", "area", "lead", "lady"])) == [["ball", "area", "lead", "lady"]]

P(425, "wordSquares", [["words", "string[]"]], "string[][]",
"""A *word square* is a list of `k` words, each of length `k`, such that for every `i` the `i`-th word read left to right equals the `i`-th column read top to bottom (the letters taken at position `i` of every word, in order). In other words, the grid of letters is symmetric across its main diagonal.

You are given distinct words that all have the same length `k`. Return every word square of size `k` that can be built from them, writing each square as its list of rows from top to bottom. A word may appear in a square more than once. The squares may be listed in any order.

Constraints: 1 ≤ words.length ≤ 500; 1 ≤ k ≤ 4; all words are distinct and consist of lowercase English letters.""", word_squares,
 [[["ball", "area", "lead", "lady"]], [["abat", "baba", "atan", "atal"]], [["ab", "ba", "cd"]],
  [["a"]], [["z", "q", "m"]], [["abc", "xyz"]], [["aaa"]]] +
 [ws_gen(12, 3, "abc"), ws_gen(20, 2, "abcdefg"), ws_gen(300, 4, "abcdefghijklmnopqrstuvwxyz"), ws_gen(500, 4, "abcdefghijklmnopqrstuvwxyz")], cmp="sorted")

# ---------------- 756 Pyramid Transition Matrix ----------------
def pyramid(bottom, allowed):
    top = defaultdict(list)
    for a in allowed: top[a[:2]].append(a[2])
    @lru_cache(None)
    def can(row):
        if len(row) == 1: return True
        def build(i, cur):
            if i == len(row) - 1: return can("".join(cur))
            for ch in top.get(row[i:i + 2], []):
                cur.append(ch)
                if build(i + 1, cur): return True
                cur.pop()
            return False
        return build(0, [])
    return can(bottom)
def pyramid_b(bottom, allowed):
    al = set(allowed); level = {bottom}
    while level and len(next(iter(level))) > 1:
        nxt = set()
        for row in level:
            for cand in product("ABCDEF", repeat=len(row) - 1):
                if all(row[i] + row[i + 1] + cand[i] in al for i in range(len(row) - 1)): nxt.add("".join(cand))
        level = nxt
    return bool(level)
def py_gen(L, k, abc="ABCDEF"):
    trip = ["".join(t) for t in product(abc, repeat=3)]
    return [word(L, abc), R.sample(trip, min(k, len(trip)))]
check(pyramid, pyramid_b, lambda: py_gen(ri(2, 5), ri(0, 40), "ABCD"), 200)
check(pyramid, pyramid_b, lambda: py_gen(ri(2, 4), ri(0, 120)), 40)
assert pyramid("BCD", ["BCC", "CDE", "CEA", "FFF"]) is True
assert pyramid("AAAA", ["AAB", "AAC", "BCD", "BBE", "DEF"]) is False

py_cases = [["BCD", ["BCC", "CDE", "CEA", "FFF"]], ["AAAA", ["AAB", "AAC", "BCD", "BBE", "DEF"]], ["AB", ["ABC", "BAD"]],
            ["AB", []], ["FF", ["FFA"]], ["ABCDEF", ["".join(t) for t in product("ABCDEF", repeat=3)]]]
for _ in range(6):
    while True:
        c = py_gen(6, ri(60, 160))
        if len(py_cases) < 9 or pyramid(*c) != pyramid(*py_cases[-1]): break
    py_cases.append(c)
# a case where every row of length 2..6 can be built except that some pair has no block above it
dead = [t for t in ("".join(x) for x in product("ABCDEF", repeat=3)) if t[2] != "F" and t[:2] != "FA"]
py_cases.append(["ABCDEF", dead])
py_cases.append(["BCDEAA", [t for t in ("".join(x) for x in product("ABCDE", repeat=3)) if not (t[0] == t[1] == "A")] ])

P(756, "pyramidTransition", [["bottom", "string"], ["allowed", "string[]"]], "boolean",
"""You are stacking lettered blocks into a pyramid. Each row has one block fewer than the row below it, and each block rests on two adjacent blocks of the row beneath (its left and right supporters).

A block with letter `z` may sit on a left supporter `x` and a right supporter `y` only if the three-letter pattern `xyz` appears in `allowed`.

The bottom row is fixed and given as the string `bottom`. Return `true` if you can build all the way up to a single block on top, using only allowed patterns, and `false` otherwise.

Constraints: 2 ≤ bottom.length ≤ 6; 0 ≤ allowed.length ≤ 216; every `allowed[i]` has length 3; all patterns are distinct; all letters are from `"A"`–`"F"`.""", pyramid, py_cases)

# ---------------- 79 Word Search ----------------
def exist(board, word):
    m, n = len(board), len(board[0])
    have = Counter(ch for row in board for ch in row); need = Counter(word)
    if any(have[c] < k for c, k in need.items()): return False
    if have[word[0]] > have[word[-1]]: word = word[::-1]
    g = [list(r) for r in board]
    def go(r, c, i):
        if g[r][c] != word[i]: return False
        if i == len(word) - 1: return True
        g[r][c] = "#"
        for dr, dc in D4:
            a, b = r + dr, c + dc
            if 0 <= a < m and 0 <= b < n and go(a, b, i + 1): g[r][c] = word[i]; return True
        g[r][c] = word[i]
        return False
    return any(go(r, c, 0) for r in range(m) for c in range(n))
def exist_b(board, word):
    m, n = len(board), len(board[0]); cells = [(r, c) for r in range(m) for c in range(n)]
    if len(word) > len(cells): return False
    for p in permutations(cells, len(word)):
        if all(board[r][c] == ch for (r, c), ch in zip(p, word)) and \
           all(abs(p[i][0] - p[i + 1][0]) + abs(p[i][1] - p[i + 1][1]) == 1 for i in range(len(p) - 1)):
            return True
    return False
def cgrid(m, n, abc): return [[R.choice(abc) for _ in range(n)] for _ in range(m)]
def path_word(board, L):
    m, n = len(board), len(board[0])
    r, c = ri(0, m - 1), ri(0, n - 1); seen = {(r, c)}; w = board[r][c]
    while len(w) < L:
        opts = [(r + dr, c + dc) for dr, dc in D4 if 0 <= r + dr < m and 0 <= c + dc < n and (r + dr, c + dc) not in seen]
        if not opts: break
        r, c = R.choice(opts); seen.add((r, c)); w += board[r][c]
    return w
def ex_gen():
    m, n = ri(1, 3), ri(1, 3); b = cgrid(m, n, "ab")
    return [b, path_word(b, ri(1, 5)) if R.random() < .5 else word(ri(1, 5), "ab")]
check(exist, exist_b, ex_gen, 300)
ex_board = [["C", "A", "T", "S"], ["R", "O", "D", "E"], ["Q", "U", "I", "T"]]
assert exist(ex_board, "CATS") and exist(ex_board, "SETID") and not exist(ex_board, "CAC")
ex_cases = [[ex_board, "CATS"], [ex_board, "SETIDO"], [ex_board, "CAC"], [[["a"]], "a"], [[["a"]], "b"], [[["a", "b"]], "aba"],
            [[["A"] * 6 for _ in range(6)], "A" * 14 + "B"], [[["A"] * 6 for _ in range(6)], "A" * 15],
            [[["A"] * 5 + ["B"]] + [["A"] * 6 for _ in range(5)], "B" + "A" * 14]]
for _ in range(4):
    b = cgrid(6, 6, "abAB"); ex_cases.append([b, path_word(b, ri(8, 15))])
for _ in range(2):
    b = cgrid(6, 6, "aA"); ex_cases.append([b, word(15, "aA")])

P(79, "exist", [["board", "string[][]"], ["word", "string"]], "boolean",
"""A grid of letters is given as `board`. Decide whether `word` can be spelled by a path through the grid: start at any cell, and move each time to a cell that shares a side with the current one (up, down, left or right). The letters along the path, in order, must spell `word`, and no cell may be used twice.

Return `true` if such a path exists, `false` otherwise.

Constraints: 1 ≤ m, n ≤ 6 (the board is m × n); 1 ≤ word.length ≤ 15; the board and the word use only upper- and lowercase English letters.""", exist, ex_cases)

# ---------------- 212 Word Search II ----------------
def find_words(board, words):
    trie = {}
    for w in words:
        t = trie
        for ch in w: t = t.setdefault(ch, {})
        t["$"] = w
    m, n = len(board), len(board[0]); g = [list(r) for r in board]; res = []
    def go(r, c, par):
        ch = g[r][c]; node = par.get(ch)
        if node is None: return
        if "$" in node: res.append(node.pop("$"))
        g[r][c] = "#"
        for dr, dc in D4:
            a, b = r + dr, c + dc
            if 0 <= a < m and 0 <= b < n and g[a][b] in node: go(a, b, node)
        g[r][c] = ch
        if not node: par.pop(ch)
    for r in range(m):
        for c in range(n): go(r, c, trie)
    return res
def find_words_b(board, words):
    return sorted(w for w in words if exist_b(board, w))
def fw_gen():
    m, n = ri(1, 3), ri(1, 3); b = [["".join(x) for x in r] for r in cgrid(m, n, "abc")]
    ws = list({path_word(b, ri(1, 4)) if R.random() < .5 else word(ri(1, 4), "abc") for _ in range(ri(1, 6))})
    return [b, ws]
check(lambda b, w: sorted(find_words(b, w)), find_words_b, fw_gen, 200)
fw_board = [["s", "t", "a", "r"], ["e", "o", "n", "e"], ["a", "t", "i", "d"]]
def fw_big(m, n, abc, k, L):
    b = cgrid(m, n, abc); ws = set()
    while len(ws) < k: ws.add(path_word(b, ri(1, L)) if R.random() < .5 else word(ri(1, L), abc))
    ws = list(ws); R.shuffle(ws); return [b, ws]
fw_cases = [[fw_board, ["star", "tone", "eat", "rend", "stone", "toe"]], [[["a", "b"], ["c", "d"]], ["abdc", "abcd", "ac", "e"]],
            [[["q"]], ["q", "qq"]], [[["a", "a"]], ["aaa", "aa", "a"]], [[["x", "y", "z"]], ["w"]]] + \
           [fw_big(4, 4, "abcd", 40, 6), fw_big(6, 6, "abcdef", 120, 8), fw_big(10, 10, "abcdefghijklmnopqrstuvwxyz", 300, 10),
            fw_big(10, 10, "ab", 300, 10), [[["a"] * 10 for _ in range(10)], ["a" * k for k in range(1, 11)] + ["a" * 9 + "b"]]]

P(212, "findWords", [["board", "string[][]"], ["words", "string[]"]], "string[]",
"""A grid of lowercase letters is given as `board`, together with a list of distinct `words`. A word is *on the board* if it can be spelled by a path that starts at any cell and moves each time to a cell sharing a side with the current one, using no cell twice.

Return every word from `words` that is on the board, in any order.

Constraints: 1 ≤ m, n ≤ 10 (the board is m × n); 1 ≤ words.length ≤ 300; 1 ≤ words[i].length ≤ 10; all words are distinct; only lowercase English letters.""", find_words, fw_cases, cmp="sorted")

# ---------------- 980 Unique Paths III ----------------
def paths3(grid):
    m, n = len(grid), len(grid[0]); free = 0
    for r in range(m):
        for c in range(n):
            if grid[r][c] != -1: free += 1
            if grid[r][c] == 1: sr, sc = r, c
    g = [row[:] for row in grid]
    def go(r, c, left):
        if g[r][c] == 2: return 1 if left == 1 else 0
        save = g[r][c]; g[r][c] = -1; tot = 0
        for dr, dc in D4:
            a, b = r + dr, c + dc
            if 0 <= a < m and 0 <= b < n and g[a][b] != -1: tot += go(a, b, left - 1)
        g[r][c] = save
        return tot
    return go(sr, sc, free)
def paths3_b(grid):
    """count Hamiltonian start->end paths by DP over visited-sets"""
    m, n = len(grid), len(grid[0])
    cells = [(r, c) for r in range(m) for c in range(n) if grid[r][c] != -1]; idx = {p: i for i, p in enumerate(cells)}
    k = len(cells); s = next(idx[p] for p in cells if grid[p[0]][p[1]] == 1); e = next(idx[p] for p in cells if grid[p[0]][p[1]] == 2)
    nb = [[idx[(r + dr, c + dc)] for dr, dc in D4 if (r + dr, c + dc) in idx] for r, c in cells]
    dp = defaultdict(int); dp[(1 << s, s)] = 1
    for mask in range(1 << k):
        for v in range(k):
            x = dp.get((mask, v))
            if not x or v == e: continue
            for u in nb[v]:
                if not (mask >> u) & 1: dp[(mask | 1 << u, u)] += x
    return dp.get(((1 << k) - 1, e), 0)
def p3_gen(m, n, obs):
    g = [[-1 if R.random() < obs else 0 for _ in range(n)] for _ in range(m)]
    cells = R.sample([(r, c) for r in range(m) for c in range(n)], 2)
    g[cells[0][0]][cells[0][1]] = 1; g[cells[1][0]][cells[1][1]] = 2
    return [g]
check(paths3, paths3_b, lambda: p3_gen(ri(2, 4), ri(1, 3), .2), 200)
assert paths3([[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]) == 2 and paths3([[0, 1], [2, 0]]) == 0
p3_cases = [[[[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 2, -1]]], [[[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 2]]], [[[0, 1], [2, 0]]],
            [[[1, 2]]], [[[1, -1, 2]]], [[[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 2]]]]
def p3_big(m, n):
    g = [[0] * n for _ in range(m)]; g[0][0] = 1; g[m - 1][n - 1] = 2; return [g]
p3_cases += [p3_big(4, 5), p3_big(5, 4), [[[1, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 0, 0, 2]]],
             [[[0, 0, 0, 0, 0], [0, 0, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 0, 2]]], p3_gen(4, 5, .1), p3_gen(5, 4, .15)]

P(980, "uniquePathsIII", [["grid", "number[][]"]], "number",
"""In an `m × n` grid each cell holds one of four values: `1` for the start (exactly one such cell), `2` for the end (exactly one), `0` for an empty cell you may walk on, and `-1` for an obstacle you may not enter.

Count the walks that go from the start to the end, moving one step at a time up, down, left or right, and that visit every non-obstacle cell (start and end included) exactly once.

Constraints: 1 ≤ m, n ≤ 20 and m · n ≤ 20; the grid contains exactly one `1` and exactly one `2`.""", paths3, p3_cases)

# ---------------- 1219 Path with Maximum Gold ----------------
def max_gold(grid):
    m, n = len(grid), len(grid[0]); g = [r[:] for r in grid]; best = 0
    def go(r, c):
        v = g[r][c]; g[r][c] = 0; mx = 0
        for dr, dc in D4:
            a, b = r + dr, c + dc
            if 0 <= a < m and 0 <= b < n and g[a][b]: mx = max(mx, go(a, b))
        g[r][c] = v
        return v + mx
    for r in range(m):
        for c in range(n):
            if g[r][c]: best = max(best, go(r, c))
    return best
def max_gold_b(grid):
    m, n = len(grid), len(grid[0])
    cells = [(r, c) for r in range(m) for c in range(n) if grid[r][c]]; idx = {p: i for i, p in enumerate(cells)}
    k = len(cells); val = [grid[r][c] for r, c in cells]
    nb = [[idx[(r + dr, c + dc)] for dr, dc in D4 if (r + dr, c + dc) in idx] for r, c in cells]
    dp = {}; best = 0
    for v in range(k): dp[(1 << v, v)] = val[v]
    for mask in range(1, 1 << k):
        for v in range(k):
            x = dp.get((mask, v))
            if x is None: continue
            best = max(best, x)
            for u in nb[v]:
                if not (mask >> u) & 1:
                    key = (mask | 1 << u, u)
                    if dp.get(key, -1) < x + val[u]: dp[key] = x + val[u]
    return best
def mg_gen(m, n, dens, cap=25):
    g = [[ri(1, 100) if R.random() < dens else 0 for _ in range(n)] for _ in range(m)]
    gold = [(r, c) for r in range(m) for c in range(n) if g[r][c]]; R.shuffle(gold)
    for r, c in gold[cap:]: g[r][c] = 0
    return [g]
check(max_gold, max_gold_b, lambda: mg_gen(ri(1, 4), ri(1, 4), .7, 12), 200)
assert max_gold([[0, 6, 0], [5, 8, 7], [0, 9, 0]]) == 24
mg_cases = [[[[0, 6, 0], [5, 8, 7], [0, 9, 0]]], [[[1, 0, 7], [2, 0, 6], [3, 4, 5], [0, 3, 0], [9, 0, 20]]], [[[0, 0], [0, 0]]],
            [[[5]]], [[[0]]], [[[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]]]]
blk = [[0] * 15 for _ in range(15)]
for r in range(4):
    for c in range(5): blk[r + 5][c + 4] = ri(1, 100)
for r, c in [(9, 4), (10, 4), (11, 4), (11, 5), (0, 0)]: blk[r][c] = 100
mg_cases += [[blk], mg_gen(15, 15, .5), mg_gen(15, 15, .25), mg_gen(6, 6, .8), mg_gen(15, 15, 1.0)]

P(1219, "getMaximumGold", [["grid", "number[][]"]], "number",
"""Each cell of an `m × n` grid holds some gold (`grid[i][j]` units; `0` means the cell is empty).

You may start at any cell that has gold. When you stand on a cell you collect all of its gold. From there you may step up, down, left or right to a neighbouring cell, but never onto a cell with no gold and never onto a cell you already visited. You can stop whenever you like.

Return the largest total amount of gold you can collect.

Constraints: 1 ≤ m, n ≤ 15; 0 ≤ grid[i][j] ≤ 100; at most 25 cells contain gold.""", max_gold, mg_cases)

# ---------------- 126 Word Ladder II ----------------
def ladders(beginWord, endWord, wordList):
    words = set(wordList)
    if endWord not in words: return []
    words.discard(beginWord); L = len(beginWord)
    parents = defaultdict(list); layer = {beginWord}; found = False
    while layer and not found:
        words -= layer; nxt = defaultdict(list)
        for w in layer:
            for i in range(L):
                for ch in "abcdefghijklmnopqrstuvwxyz":
                    v = w[:i] + ch + w[i + 1:]
                    if v in words: nxt[v].append(w)
        for v, ps in nxt.items(): parents[v].extend(ps)
        found = endWord in nxt; layer = set(nxt)
    if not found: return []
    res = []
    def back(w, path):
        if w == beginWord: res.append(path[::-1]); return
        for p in parents[w]: back(p, path + [p])
    back(endWord, [endWord])
    return res
def ladders_b(beginWord, endWord, wordList):
    if endWord not in wordList: return []
    adj = lambda a, b: sum(x != y for x, y in zip(a, b)) == 1
    level = [[beginWord]]; wl = list(dict.fromkeys(wordList))
    while level:
        done = [p for p in level if p[-1] == endWord]
        if done: return sorted(done)
        level = [p + [v] for p in level for v in wl if v not in p and adj(p[-1], v)]
        if len(level) > 200000: raise Exception("too big")
    return []
def wl_gen(L, k, abc):
    pool = set(); k = min(k, len(abc) ** L - 1)
    while len(pool) < k + 1: pool.add(word(L, abc))
    pool = list(pool); R.shuffle(pool); b = pool[0]; wl = pool[1:]
    e = R.choice(wl) if R.random() < .85 else word(L, abc)
    if e == b: e = wl[0]
    return [b, e, wl]
check(lambda *a: sorted(ladders(*a)), ladders_b, lambda: wl_gen(ri(1, 3), ri(1, 10), "abc"), 300)
assert sorted(ladders("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"])) == [["hit", "hot", "dot", "dog", "cog"], ["hit", "hot", "lot", "log", "cog"]]
wl_cases = [["hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"]], ["hit", "cog", ["hot", "dot", "dog", "lot", "log"]],
            ["red", "tax", ["ted", "tex", "red", "tax", "tad", "den", "rex", "pee"]], ["a", "c", ["a", "b", "c"]],
            ["ab", "cd", ["ad", "cb", "cd"]], ["aaaaa", "bbbbb", ["aaaab", "aaabb", "aabbb", "abbbb", "bbbbb", "baaaa", "bbaaa", "bbbaa", "bbbba"]]]
while len(wl_cases) < 12:
    c = wl_gen(R.choice([3, 4, 5]), ri(200, 1000), R.choice(["abcd", "abcde", "abcdefg"]))
    out = ladders(*c)
    if out and len(json.dumps(out)) < 4000 and len(out[0]) >= 4: wl_cases.append(c)
while len(wl_cases) < 13:
    c = wl_gen(5, 2000, "abcdefghij")
    out = ladders(*c)
    if out and len(json.dumps(out)) < 3000 and len(out[0]) >= 5: wl_cases.append(c)

P(126, "findLadders", [["beginWord", "string"], ["endWord", "string"], ["wordList", "string[]"]], "string[][]",
"""A transformation sequence from `beginWord` to `endWord` is a list of words that starts with `beginWord`, ends with `endWord`, in which each consecutive pair of words differs in exactly one position, and every word after the first belongs to `wordList`. (`beginWord` itself does not need to be in `wordList`.)

Return all transformation sequences of the smallest possible length, each written as its list of words from `beginWord` to `endWord`. Return an empty list if there is none. The sequences may be listed in any order.

Constraints: 1 ≤ beginWord.length ≤ 5; `endWord` and every word in `wordList` have the same length as `beginWord`; beginWord ≠ endWord; 1 ≤ wordList.length ≤ 2000; the words in `wordList` are distinct; only lowercase English letters.""", ladders, wl_cases, cmp="sorted")

dump(__file__)

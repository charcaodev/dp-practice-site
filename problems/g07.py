from pk import *

def rdag(n, m, relabel=True):
    """random DAG edges [u, v] on 0..n-1 (distinct pairs)"""
    es = set()
    if n >= 2:
        for _ in range(m):
            a, b = sorted(R.sample(range(n), 2)); es.add((a, b))
    es = sorted(es); R.shuffle(es)
    if relabel:
        p = list(range(n)); R.shuffle(p)
        return [[p[a], p[b]] for a, b in es]
    return [[a, b] for a, b in es]

def rdig(n, m):
    """random directed graph edges (may have cycles), no self loops, distinct"""
    es = set()
    if n >= 2:
        for _ in range(m):
            a, b = R.sample(range(n), 2); es.add((a, b))
    es = sorted(es); R.shuffle(es)
    return [list(e) for e in es]

def reach(n, edges):
    """reach[u][v]: path of >= 1 edge from u to v (Floyd-Warshall style closure)"""
    r = [[False] * n for _ in range(n)]
    for a, b in edges: r[a][b] = True
    for k in range(n):
        for i in range(n):
            if r[i][k]:
                rk = r[k]; ri_ = r[i]
                for j in range(n):
                    if rk[j]: ri_[j] = True
    return r

# ---------------- 631 Design Excel Sum Formula ----------------
def _cells(tok):
    if ":" in tok:
        a, b = tok.split(":")
        r1, c1, r2, c2 = int(a[1:]), a[0], int(b[1:]), b[0]
        return [(r, chr(c)) for r in range(r1, r2 + 1) for c in range(ord(c1), ord(c2) + 1)]
    return [(int(tok[1:]), tok[0])]

def excel(ops, args):
    val = {}; form = {}; out = []
    def get(cell, memo):
        if cell in memo: return memo[cell]
        if cell in form: v = sum(k * get(c, memo) for c, k in form[cell].items())
        else: v = val.get(cell, 0)
        memo[cell] = v; return v
    for op, a in zip(ops, args):
        if op == "Excel": val.clear(); form.clear(); out.append(0)
        elif op == "set":
            cell = (int(a[0]), a[1]); form.pop(cell, None); val[cell] = int(a[2]); out.append(0)
        elif op == "get": out.append(get((int(a[0]), a[1]), {}))
        else:
            cell = (int(a[0]), a[1]); cnt = Counter()
            for t in a[2:]:
                for c in _cells(t): cnt[c] += 1
            form[cell] = cnt; out.append(get(cell, {}))
    return out

def excel_b(ops, args):
    # brute: store the raw reference list; evaluate with plain recursion (no memo)
    val = {}; form = {}; out = []
    def get(cell):
        if cell in form: return sum(get(c) for t in form[cell] for c in _cells(t))
        return val.get(cell, 0)
    for op, a in zip(ops, args):
        if op == "Excel": val.clear(); form.clear(); out.append(0)
        elif op == "set":
            cell = (int(a[0]), a[1]); form.pop(cell, None); val[cell] = int(a[2]); out.append(0)
        elif op == "get": out.append(get((int(a[0]), a[1])))
        else:
            cell = (int(a[0]), a[1]); form[cell] = list(a[2:]); out.append(get(cell))
    return out

def gen_excel(h, w, q, nums=5):
    W = ord(w) - ord("A") + 1
    ops = ["Excel"]; args = [[str(h), w]]
    deps = {}   # cell -> set of cells it references directly
    def depends(x, target, seen):   # does x (transitively) reference target?
        if x == target: return True
        if x in seen: return False
        seen.add(x)
        return any(depends(y, target, seen) for y in deps.get(x, ()))
    def rcell(): return (ri(1, h), chr(65 + ri(0, W - 1)))
    for _ in range(q - 1):
        t = R.random()
        if t < 0.35:
            c = rcell(); deps.pop(c, None)
            ops.append("set"); args.append([str(c[0]), c[1], str(ri(-100, 100))])
        elif t < 0.65:
            c = rcell(); ops.append("get"); args.append([str(c[0]), c[1]])
        else:
            for _try in range(20):
                c = rcell(); toks = []; refs = set()
                for _ in range(ri(1, nums)):
                    if R.random() < 0.5:
                        a = rcell(); toks.append(f"{a[1]}{a[0]}"); refs.add(a)
                    else:
                        r1, r2 = sorted([ri(1, h), ri(1, h)]); c1, c2 = sorted([ri(0, W - 1), ri(0, W - 1)])
                        if (r2 - r1 + 1) * (c2 - c1 + 1) > 12: r2 = r1; c2 = min(c2, c1 + 3)
                        toks.append(f"{chr(65 + c1)}{r1}:{chr(65 + c2)}{r2}")
                        refs.update(_cells(toks[-1]))
                if not any(depends(x, c, set()) for x in refs):
                    deps[c] = refs; ops.append("sum"); args.append([str(c[0]), c[1]] + toks); break
            else:
                c = rcell(); ops.append("get"); args.append([str(c[0]), c[1]])
    return [ops, args]

check(excel, excel_b, lambda: gen_excel(ri(1, 4), chr(65 + ri(0, 3)), ri(2, 25)), 300)
P(631, "excelOps", [["ops", "string[]"], ["args", "string[][]"]], "number[]",
"""Simulate a small spreadsheet. Rows are numbered from 1 and columns are letters from `"A"`. Every cell starts with value 0. A cell either holds a plain integer or a *sum formula*; a formula's value is always recomputed from the current values of the cells it refers to.

`ops[i]` is an operation and `args[i]` holds its arguments as strings:

- `"Excel"` with `[height, width]`: create an empty sheet with `height` rows and columns `"A"` through `width`. It is always the first operation. Output 0.
- `"set"` with `[row, col, val]`: store the integer `val` in the cell, removing any formula there. Output 0.
- `"get"` with `[row, col]`: output the cell's current value.
- `"sum"` with `[row, col, ref1, ref2, ...]`: turn the cell into a formula equal to the sum of the references, and output its current value. A reference is a single cell such as `"B3"` or a rectangle such as `"A1:C2"` (top-left and bottom-right corners, inclusive). A cell listed more than once (directly or through overlapping rectangles) is counted that many times.

Return the list of outputs. Formulas never form a cycle.

Constraints: 1 ≤ height ≤ 26, `"A"` ≤ width ≤ `"Z"`, 1 ≤ ops.length ≤ 100, −100 ≤ val ≤ 100, each sum has 1 to 5 references and all references lie inside the sheet.""", excel,
 [[["Excel", "set", "sum", "get", "set", "get"], [["3", "C"], ["1", "A", "2"], ["3", "C", "A1", "A1:B2"], ["3", "C"], ["2", "B", "5"], ["3", "C"]]],
  [["Excel", "set", "sum", "sum", "set", "get", "set", "get"], [["2", "B"], ["1", "A", "4"], ["1", "B", "A1", "A1"], ["2", "B", "A1:B1"], ["1", "A", "1"], ["2", "B"], ["1", "B", "10"], ["2", "B"]]],
  [["Excel", "set", "get"], [["1", "A"], ["1", "A", "-7"], ["1", "A"]]],
  [["Excel", "get"], [["26", "Z"], ["26", "Z"]]]] +
 [gen_excel(ri(1, 6), chr(65 + ri(0, 5)), ri(10, 40)) for _ in range(4)] +
 [gen_excel(26, "Z", 100, 5), gen_excel(10, "J", 100, 5)])

# ---------------- 802 Find Eventual Safe States ----------------
def safe(graph):
    n = len(graph); color = [0] * n   # 0 new, 1 visiting, 2 safe, 3 unsafe
    for s in range(n):
        if color[s]: continue
        stack = [(s, 0)]; color[s] = 1
        while stack:
            u, i = stack[-1]
            if i < len(graph[u]):
                stack[-1] = (u, i + 1); v = graph[u][i]
                if color[v] == 0: color[v] = 1; stack.append((v, 0))
                elif color[v] in (1, 3):
                    for w, _ in stack: color[w] = 3
                    stack = []
            else:
                color[u] = 2; stack.pop()
        # nodes left marked 1 after an unsafe abort are already set to 3
    return [i for i in range(n) if color[i] == 2]
def safe_b(graph):
    n = len(graph); r = reach(n, [[u, v] for u in range(n) for v in graph[u]])
    cyc = [r[v][v] for v in range(n)]
    return [u for u in range(n) if not cyc[u] and not any(r[u][v] and cyc[v] for v in range(n))]
def gen_adj(n, m, dag=False):
    es = rdag(n, m) if dag else rdig(n, m)
    if not dag and n and R.random() < 0.3:
        x = ri(0, n - 1); es.append([x, x])
    g = [[] for _ in range(n)]
    for a, b in es:
        if b not in g[a]: g[a].append(b)
    return [sorted(x) for x in g]
check(safe, safe_b, lambda: [gen_adj(ri(1, 8), ri(0, 12), R.random() < 0.3)], 400)
P(802, "eventualSafeNodes", [["graph", "number[][]"]], "number[]",
"""A directed graph has nodes `0` to `n − 1`; `graph[i]` lists, in increasing order, the nodes that `i` has an edge to (it may include `i` itself). A node with no outgoing edges is *terminal*. A node is *safe* if every walk that starts at it eventually reaches a terminal node, that is, no walk from it can go on forever.

Return all safe nodes in increasing order.

Constraints: 1 ≤ n ≤ 1000, total number of edges ≤ 2500.""", safe,
 [[[[1, 2], [2, 3], [5], [0], [5], [], []]], [[[1], [2], [0], []]], [[[]]], [[[0]]], [[[1], [], [1, 0]]]] +
 [[gen_adj(ri(5, 15), ri(5, 25))] for _ in range(3)] +
 [[gen_adj(1000, 1100)], [gen_adj(800, 2400, True)]])

# ---------------- 851 Loud and Rich ----------------
def loud(richer, quiet):
    n = len(quiet); g = [[] for _ in range(n)]; indeg = [0] * n
    for a, b in richer: g[a].append(b); indeg[b] += 1
    ans = list(range(n)); q = deque(i for i in range(n) if indeg[i] == 0)
    while q:
        u = q.popleft()
        for v in g[u]:
            if quiet[ans[u]] < quiet[ans[v]]: ans[v] = ans[u]
            indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return ans
def loud_b(richer, quiet):
    n = len(quiet); r = reach(n, richer)
    return [min([x] + [y for y in range(n) if r[y][x]], key=lambda y: quiet[y]) for x in range(n)]
def gen_loud(n, m):
    q = list(range(n)); R.shuffle(q); return [rdag(n, m), q]
check(loud, loud_b, lambda: gen_loud(ri(1, 8), ri(0, 12)), 400)
P(851, "loudAndRich", [["richer", "number[][]"], ["quiet", "number[]"]], "number[]",
"""There are `n` people labeled `0` to `n − 1`. Each pair `[a, b]` in `richer` says person `a` has strictly more money than person `b`; these facts are consistent (no cycles), and money comparisons are transitive. `quiet[i]` is the quietness of person `i`; all values are distinct, and lower means quieter.

For each person `x`, consider every person known to have at least as much money as `x` (that is, `x` itself and everyone who is richer through a chain of facts). Return `answer` where `answer[x]` is the quietest such person.

Constraints: 1 ≤ n ≤ 500, 0 ≤ richer.length ≤ 2000, `quiet` is a permutation of `0..n − 1`, all pairs in `richer` are distinct.""", loud,
 [[[[1, 0], [2, 1], [3, 1]], [3, 2, 0, 1]], [[], [0]], [[[0, 1], [1, 2]], [2, 1, 0]],
  [[], [2, 0, 1]], [[[0, 1], [0, 2], [0, 3]], [0, 3, 2, 1]]] +
 [gen_loud(ri(5, 15), ri(3, 30)) for _ in range(3)] + [gen_loud(500, 2000), gen_loud(500, 400)])

# ---------------- 1136 Parallel Courses ----------------
def semesters(n, relations):
    g = [[] for _ in range(n + 1)]; indeg = [0] * (n + 1)
    for a, b in relations: g[a].append(b); indeg[b] += 1
    cur = [i for i in range(1, n + 1) if indeg[i] == 0]; done = 0; sem = 0
    while cur:
        sem += 1; done += len(cur); nxt = []
        for u in cur:
            for v in g[u]:
                indeg[v] -= 1
                if indeg[v] == 0: nxt.append(v)
        cur = nxt
    return sem if done == n else -1
def semesters_b(n, relations):
    r = reach(n + 1, relations)
    if any(r[i][i] for i in range(n + 1)): return -1
    @lru_cache(None)
    def depth(v): return 1 + max([depth(a) for a, b in relations if b == v], default=0)
    return max(depth(v) for v in range(1, n + 1))
def gen_pc(n, m, cyc=False):
    es = rdig(n, m) if cyc else rdag(n, m)
    return [n, [[a + 1, b + 1] for a, b in es]]
check(semesters, semesters_b, lambda: gen_pc(ri(1, 8), ri(0, 10), R.random() < 0.4), 400)
P(1136, "minimumSemesters", [["n", "number"], ["relations", "number[][]"]], "number",
"""There are `n` courses labeled `1` to `n`. Each pair `[prev, next]` in `relations` means course `prev` must be finished in an earlier semester than course `next`. In one semester you may take any number of courses whose prerequisites were all finished in earlier semesters.

Return the minimum number of semesters needed to finish all courses, or `-1` if it is impossible.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ relations.length ≤ 1000, all pairs are distinct and `prev ≠ next`.""", semesters,
 [[3, [[1, 3], [2, 3]]], [3, [[1, 2], [2, 3], [3, 1]]], [4, [[1, 2], [2, 3], [1, 4]]], [1, []], [5, []],
  [2, [[1, 2], [2, 1]]]] +
 [gen_pc(ri(5, 12), ri(3, 15), c) for c in (False, True, False)] +
 [[1000, [[i, i + 1] for i in range(1, 800)]], gen_pc(800, 1000), gen_pc(800, 900, True)])

# ---------------- 1203 Sort Items by Groups Respecting Dependencies ----------------
def sortItems(n, m, group, beforeItems):
    grp = [group[i] if group[i] != -1 else m + i for i in range(n)]
    members = defaultdict(list)
    for i in range(n): members[grp[i]].append(i)
    gin = defaultdict(int); gout = defaultdict(list)   # group-level edges (with multiplicity)
    iin = [0] * n; iout = [[] for _ in range(n)]      # intra-group edges
    for i in range(n):
        for b in beforeItems[i]:
            if grp[b] == grp[i]: iout[b].append(i); iin[i] += 1
            else: gout[grp[b]].append(grp[i]); gin[grp[i]] += 1
    gheap = {g: [i for i in members[g] if iin[i] == 0] for g in members}
    for h in gheap.values(): heapq.heapify(h)
    avail = [(gheap[g][0] if gheap[g] else -1, g) for g in members if gin[g] == 0]
    heapq.heapify(avail); res = []
    while avail:
        _, g = heapq.heappop(avail); h = gheap[g]; cnt = 0
        while h:
            u = heapq.heappop(h); res.append(u); cnt += 1
            for v in iout[u]:
                iin[v] -= 1
                if iin[v] == 0: heapq.heappush(h, v)
        if cnt != len(members[g]): return []
        for g2 in gout[g]:
            gin[g2] -= 1
            if gin[g2] == 0: heapq.heappush(avail, (gheap[g2][0] if gheap[g2] else -1, g2))
    return res if len(res) == n else []
def sortItems_b(n, m, group, beforeItems):
    for p in permutations(range(n)):
        pos = {x: i for i, x in enumerate(p)}
        if any(pos[b] > pos[i] for i in range(n) for b in beforeItems[i]): continue
        ok = True
        for g in set(x for x in group if x != -1):
            ps = sorted(pos[i] for i in range(n) if group[i] == g)
            if ps[-1] - ps[0] != len(ps) - 1: ok = False; break
        if ok: return list(p)
    return []
def gen_si(n, m, cyc_p=0.2, dens=1.0):
    group = [ri(-1, m - 1) for _ in range(n)]
    es = rdig(n, int(n * dens)) if R.random() < cyc_p else rdag(n, int(n * dens))
    bi = [[] for _ in range(n)]
    for a, b in es: bi[b].append(a)
    return [n, m, group, [sorted(x) for x in bi]]
def gen_si_ok(n, m, dens=1.0):
    # build a valid arrangement first (grouped items in contiguous blocks), then add forward edges only
    group = [ri(-1, m - 1) for _ in range(n)]
    blocks = defaultdict(list)
    for i in range(n): blocks[group[i] if group[i] != -1 else ("solo", i)].append(i)
    bl = list(blocks.values()); R.shuffle(bl); order = []
    for b in bl: R.shuffle(b); order += b
    bi = [set() for _ in range(n)]
    for _ in range(int(n * dens)):
        if n >= 2:
            x, y = sorted(R.sample(range(n), 2)); bi[order[y]].add(order[x])
    return [n, m, group, [sorted(x) for x in bi]]
check(sortItems, sortItems_b, lambda: gen_si(ri(1, 7), ri(1, 3), 0.2, R.random()), 400)
check(sortItems, sortItems_b, lambda: gen_si_ok(ri(1, 7), ri(1, 3), R.random() * 1.5), 400)
P(1203, "sortItems", [["n", "number"], ["m", "number"], ["group", "number[]"], ["beforeItems", "number[][]"]], "number[]",
"""There are `n` items labeled `0` to `n − 1` and `m` groups labeled `0` to `m − 1`. `group[i]` is the group of item `i`, or `-1` if it belongs to no group (groups may be empty). `beforeItems[i]` lists items that must appear before item `i`.

Arrange all items in a list such that every item in `beforeItems[i]` comes before item `i`, and all items of the same group are next to each other (ungrouped items have no such requirement).

Many lists may work, so return the **lexicographically smallest** valid list (compare the lists element by element). Return an empty list if no valid list exists.

Constraints: 1 ≤ m ≤ n ≤ 300, −1 ≤ group[i] < m, 0 ≤ beforeItems[i].length ≤ n − 1, entries of `beforeItems[i]` are distinct and never equal `i`.""", sortItems,
 [[6, 2, [1, -1, 0, 1, 0, -1], [[], [5], [], [0], [3], []]],
  [5, 2, [0, 0, 1, -1, 1], [[], [3], [], [], []]],
  [4, 1, [0, -1, 0, -1], [[], [], [1], [2]]],
  [3, 1, [0, -1, 0], [[], [0], [1]]], [1, 1, [-1], [[]]], [3, 3, [-1, -1, -1], [[1], [2], []]],
  [2, 1, [0, 0], [[1], [0]]]] +
 [gen_si_ok(ri(6, 15), ri(1, 4), 0.8) for _ in range(3)] + [gen_si(10, 3, 1.0, 0.5)] +
 [gen_si_ok(300, 10, 1.0), gen_si_ok(300, 40, 1.5), gen_si(300, 20, 0.0, 0.3)])

# ---------------- 1462 Course Schedule IV ----------------
def checkIfPrerequisite(numCourses, prerequisites, queries):
    n = numCourses; g = [[] for _ in range(n)]; indeg = [0] * n
    for a, b in prerequisites: g[a].append(b); indeg[b] += 1
    anc = [0] * n; q = deque(i for i in range(n) if indeg[i] == 0)
    while q:
        u = q.popleft()
        for v in g[u]:
            anc[v] |= anc[u] | (1 << u); indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return [bool(anc[v] >> u & 1) for u, v in queries]
def cip_b(numCourses, prerequisites, queries):
    r = reach(numCourses, prerequisites); return [r[u][v] for u, v in queries]
def gen_cip(n, m, q):
    return [n, rdag(n, m), [R.sample(range(n), 2) for _ in range(q)] if n > 1 else []]
check(checkIfPrerequisite, cip_b, lambda: gen_cip(ri(2, 8), ri(0, 12), ri(1, 6)), 400)
P(1462, "checkIfPrerequisite", [["numCourses", "number"], ["prerequisites", "number[][]"], ["queries", "number[][]"]], "boolean[]",
"""There are `numCourses` courses labeled `0` to `numCourses − 1`. Each pair `[a, b]` in `prerequisites` means course `a` must be taken before course `b`. Prerequisites are transitive: if `a` comes before `b` and `b` before `c`, then `a` is a prerequisite of `c`. There are no cycles.

For each query `[u, v]`, answer whether `u` is a (direct or indirect) prerequisite of `v`. Return the answers as a list.

Constraints: 2 ≤ numCourses ≤ 100, 0 ≤ prerequisites.length ≤ 1000, pairs are distinct, 1 ≤ queries.length ≤ 1000, `u ≠ v` in every query.""", checkIfPrerequisite,
 [[2, [[1, 0]], [[0, 1], [1, 0]]], [3, [], [[1, 0], [0, 2]]], [3, [[0, 1], [1, 2]], [[0, 2], [2, 0], [1, 2]]],
  [5, [[0, 1], [0, 2], [3, 4]], [[0, 4], [3, 4], [1, 2], [0, 2]]]] +
 [gen_cip(ri(5, 15), ri(3, 30), 10) for _ in range(3)] + [gen_cip(100, 1000, 1000), gen_cip(100, 200, 600)])

# ---------------- 1591 Strange Printer II ----------------
def isPrintable(targetGrid):
    g = targetGrid; m, n = len(g), len(g[0]); box = {}
    for i in range(m):
        for j in range(n):
            c = g[i][j]
            if c not in box: box[c] = [i, i, j, j]
            else:
                b = box[c]; b[0] = min(b[0], i); b[1] = max(b[1], i); b[2] = min(b[2], j); b[3] = max(b[3], j)
    adj = {c: set() for c in box}
    for c, (r1, r2, c1, c2) in box.items():
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1):
                if g[i][j] != c: adj[c].add(g[i][j])
    indeg = {c: 0 for c in box}
    for c in adj:
        for d in adj[c]: indeg[d] += 1
    q = [c for c in box if indeg[c] == 0]; seen = 0
    while q:
        c = q.pop(); seen += 1
        for d in adj[c]:
            indeg[d] -= 1
            if indeg[d] == 0: q.append(d)
    return seen == len(box)
def isPrintable_b(targetGrid):
    # peel: repeatedly remove a color whose bounding box holds only itself or already-removed cells
    g = [row[:] for row in targetGrid]; m, n = len(g), len(g[0])
    left = set(x for row in g for x in row)
    while left:
        for c in sorted(left):
            cells = [(i, j) for i in range(m) for j in range(n) if g[i][j] == c]
            r1 = min(i for i, _ in cells); r2 = max(i for i, _ in cells)
            c1 = min(j for _, j in cells); c2 = max(j for _, j in cells)
            if all(g[i][j] in (c, 0) for i in range(r1, r2 + 1) for j in range(c1, c2 + 1)):
                for i, j in cells: g[i][j] = 0
                left.discard(c); break
        else: return False
    return True
def gen_print(m, n, k, noise=0):
    g = [[1] * n for _ in range(m)]
    cols = R.sample(range(2, 61), min(k, 59))
    for c in cols:
        r1, r2 = sorted([ri(0, m - 1), ri(0, m - 1)]); c1, c2 = sorted([ri(0, n - 1), ri(0, n - 1)])
        for i in range(r1, r2 + 1):
            for j in range(c1, c2 + 1): g[i][j] = c
    for _ in range(noise):
        g[ri(0, m - 1)][ri(0, n - 1)] = R.choice(cols + [1])
    return [g]
check(isPrintable, isPrintable_b, lambda: gen_print(ri(1, 5), ri(1, 5), ri(0, 5), ri(0, 2)), 400)
P(1591, "isPrintable", [["targetGrid", "number[][]"]], "boolean",
"""A special printer works on an `m × n` grid. Each turn it picks a color and paints a solid axis-aligned rectangle with it, covering whatever was there. Each color can be used for at most one turn.

`targetGrid[i][j]` is the color wanted at cell `(i, j)`. Return whether the printer can produce exactly this grid, starting from a blank grid.

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ targetGrid[i][j] ≤ 60.""", isPrintable,
 [[[[1, 1, 1], [1, 2, 1], [1, 1, 1]]], [[[1, 2, 1], [2, 1, 2], [1, 2, 1]]], [[[1, 1, 3, 3], [1, 2, 2, 3], [1, 2, 2, 3]]],
  [[[7]]], [[[1, 2], [2, 1]]], [[[1, 1, 1], [3, 1, 3]]]] +
 [gen_print(ri(3, 8), ri(3, 8), ri(2, 8), z) for z in (0, 1, 0, 2)] +
 [gen_print(40, 40, 59, 0), gen_print(40, 40, 59, 1)])

# ---------------- 2115 Find All Possible Recipes from Given Supplies ----------------
def findAllRecipes(recipes, ingredients, supplies):
    have = set(supplies); idx = {r: i for i, r in enumerate(recipes)}
    need = [0] * len(recipes); users = defaultdict(list)
    for i, ing in enumerate(ingredients):
        for x in ing:
            if x not in have: need[i] += 1; users[x].append(i)
    q = deque(i for i in range(len(recipes)) if need[i] == 0); out = []
    while q:
        i = q.popleft(); out.append(recipes[i])
        for j in users[recipes[i]]:
            need[j] -= 1
            if need[j] == 0: q.append(j)
    return out
def far_b(recipes, ingredients, supplies):
    have = set(supplies); ch = True
    while ch:
        ch = False
        for r, ing in zip(recipes, ingredients):
            if r not in have and all(x in have for x in ing): have.add(r); ch = True
    return sorted(r for r in recipes if r in have)
def gen_far(nr, ns, maxing, L=4):
    names = set()
    while len(names) < nr + ns + 3: names.add(word(ri(2, L), "abcdefghij"))
    names = list(names); R.shuffle(names)
    recipes = names[:nr]; supplies = names[nr:nr + ns]; pool = names  # pool includes unknown items
    ingredients = [R.sample([x for x in pool if x != r], ri(1, maxing)) for r in recipes]
    return [recipes, ingredients, supplies]
check(lambda *a: sorted(findAllRecipes(*a)), far_b, lambda: gen_far(ri(1, 5), ri(1, 6), 3), 400)
P(2115, "findAllRecipes", [["recipes", "string[]"], ["ingredients", "string[][]"], ["supplies", "string[]"]], "string[]",
"""You know `n` recipes. Recipe `recipes[i]` can be made once you have every item in `ingredients[i]`. An ingredient may itself be another recipe. You start with an unlimited amount of every item in `supplies`.

Return all recipes you can make, in any order.

Constraints: 1 ≤ n ≤ 100, 1 ≤ ingredients[i].length ≤ 6, 1 ≤ supplies.length ≤ 100, names are lowercase letters of length 1 to 10, all recipe and supply names are distinct, and a recipe's ingredient list has no duplicates and does not contain the recipe itself.""", findAllRecipes,
 [[["bread"], [["yeast", "flour"]], ["yeast", "flour", "corn"]],
  [["bread", "sandwich"], [["yeast", "flour"], ["bread", "meat"]], ["yeast", "flour", "meat"]],
  [["a", "b"], [["b"], ["a"]], ["c"]],
  [["tea"], [["water", "leaf"]], ["water"]],
  [["x", "y", "z"], [["s"], ["x", "s"], ["y", "x"]], ["s"]]] +
 [gen_far(ri(3, 8), ri(3, 8), 3) for _ in range(3)] + [gen_far(100, 100, 3, 6), gen_far(100, 60, 6, 6)],
 cmp="sorted")

# ---------------- 2192 All Ancestors of a Node in a Directed Acyclic Graph ----------------
def getAncestors(n, edges):
    g = [[] for _ in range(n)]; indeg = [0] * n
    for a, b in edges: g[a].append(b); indeg[b] += 1
    anc = [0] * n; q = deque(i for i in range(n) if indeg[i] == 0)
    while q:
        u = q.popleft()
        for v in g[u]:
            anc[v] |= anc[u] | (1 << u); indeg[v] -= 1
            if indeg[v] == 0: q.append(v)
    return [[j for j in range(n) if anc[i] >> j & 1] for i in range(n)]
def ga_b(n, edges):
    r = reach(n, edges); return [[j for j in range(n) if r[j][i]] for i in range(n)]
check(getAncestors, ga_b, lambda: (lambda n: [n, rdag(n, ri(0, 12))])(ri(1, 8)), 400)
P(2192, "getAncestors", [["n", "number"], ["edges", "number[][]"]], "number[][]",
"""A directed acyclic graph has nodes `0` to `n − 1`; each `[from, to]` in `edges` is a directed edge. Node `u` is an ancestor of node `v` if there is a path of one or more edges from `u` to `v`.

Return a list whose `i`-th entry is the list of all ancestors of node `i` in increasing order.

Constraints: 1 ≤ n ≤ 100, 0 ≤ edges.length ≤ 1000, edges are distinct and `from ≠ to`.""", getAncestors,
 [[5, [[0, 1], [1, 2], [0, 3], [3, 4]]], [3, []], [4, [[3, 0], [2, 0], [1, 2]]], [1, []]] +
 [(lambda n: [n, rdag(n, ri(n, 2 * n))])(ri(5, 15)) for _ in range(3)] +
 [[100, rdag(100, 150)], [80, rdag(80, 1000)], [100, [[i, i + 1] for i in range(40)]]])

# ---------------- 2371 Minimize Maximum Value in a Grid ----------------
def minScore(grid):
    m, n = len(grid), len(grid[0]); rmax = [0] * m; cmax = [0] * n
    res = [[0] * n for _ in range(m)]
    for v, i, j in sorted((grid[i][j], i, j) for i in range(m) for j in range(n)):
        x = max(rmax[i], cmax[j]) + 1; res[i][j] = x; rmax[i] = x; cmax[j] = x
    return res
def minScore_b(grid):
    m, n = len(grid), len(grid[0])
    @lru_cache(None)
    def f(i, j):   # longest increasing chain ending at (i, j) through same row/column steps
        best = 0
        for k in range(n):
            if grid[i][k] < grid[i][j]: best = max(best, f(i, k))
        for k in range(m):
            if grid[k][j] < grid[i][j]: best = max(best, f(k, j))
        return best + 1
    return [[f(i, j) for j in range(n)] for i in range(m)]
def gen_ms(m, n, hi=10**9):
    vals = R.sample(range(1, hi + 1), m * n); return [[vals[i * n:(i + 1) * n] for i in range(m)]]
check(minScore, minScore_b, lambda: gen_ms(ri(1, 5), ri(1, 5), 30), 400)
P(2371, "minScore", [["grid", "number[][]"]], "number[][]",
"""You are given an `m × n` grid of distinct positive integers. Replace every number with a positive integer so that, within every row and within every column, the relative order of any two numbers stays the same (if `grid[i][j] < grid[i][k]` then the new values keep `<`, and the same within columns). Numbers in different rows and different columns are unrestricted, and may become equal.

Among all such replacements there is one in which every cell holds the smallest value it can possibly take; it also has the smallest possible maximum. Return that grid.

Constraints: 1 ≤ m, n ≤ 30, 1 ≤ grid[i][j] ≤ 10⁹, all values are distinct.""", minScore,
 [[[[3, 1], [2, 5]]], [[[10]]], [[[2, 4, 5], [7, 3, 9]]], [[[1, 2, 3, 4]]], [[[4], [3], [2], [1]]]] +
 [gen_ms(ri(2, 6), ri(2, 6)) for _ in range(3)] + [gen_ms(30, 30), gen_ms(5, 100, 10**6)])

# ---------------- 2392 Build a Matrix With Conditions ----------------
def _lex_topo(k, conds):
    g = [[] for _ in range(k + 1)]; indeg = [0] * (k + 1)
    for a, b in conds: g[a].append(b); indeg[b] += 1
    h = [i for i in range(1, k + 1) if indeg[i] == 0]; heapq.heapify(h); out = []
    while h:
        u = heapq.heappop(h); out.append(u)
        for v in g[u]:
            indeg[v] -= 1
            if indeg[v] == 0: heapq.heappush(h, v)
    return out if len(out) == k else None
def buildMatrix(k, rowConditions, colConditions):
    ro = _lex_topo(k, rowConditions); co = _lex_topo(k, colConditions)
    if ro is None or co is None: return []
    cpos = {x: i for i, x in enumerate(co)}; res = [[0] * k for _ in range(k)]
    for i, x in enumerate(ro): res[i][cpos[x]] = x
    return res
def buildMatrix_b(k, rowConditions, colConditions):
    def first(conds):
        for p in permutations(range(1, k + 1)):
            pos = {x: i for i, x in enumerate(p)}
            if all(pos[a] < pos[b] for a, b in conds): return p
        return None
    ro = first(rowConditions); co = first(colConditions)
    if ro is None or co is None: return []
    return [[x if co.index(x) == j else 0 for j in range(k)] for x in ro]
def gen_bm(k, m1, m2, cyc=False):
    def conds(m, c):
        es = rdig(k, m) if c else rdag(k, m)
        out = [[a + 1, b + 1] for a, b in es]
        if out and R.random() < 0.3: out.append(R.choice(out))   # duplicate condition
        return out
    return [k, conds(m1, cyc and R.random() < 0.5), conds(m2, cyc)]
check(buildMatrix, buildMatrix_b, lambda: gen_bm(ri(2, 6), ri(0, 6), ri(0, 6), R.random() < 0.3), 300)
P(2392, "buildMatrix", [["k", "number"], ["rowConditions", "number[][]"], ["colConditions", "number[][]"]], "number[][]",
"""Build a `k × k` matrix that contains each number from `1` to `k` exactly once, with every other cell equal to 0. Each `[above, below]` in `rowConditions` requires `above` to be in a strictly higher row (smaller row index) than `below`. Each `[left, right]` in `colConditions` requires `left` to be in a strictly smaller column index than `right`.

Since each number gets its own row and its own column, the matrix is determined by the top-to-bottom order of the numbers' rows and the left-to-right order of their columns. Many matrices may work, so use the **lexicographically smallest** valid row order and the lexicographically smallest valid column order (each order is a sequence of the numbers 1 to `k`, compared element by element). Return that matrix, or an empty list if no valid matrix exists.

Constraints: 2 ≤ k ≤ 40, 1 ≤ rowConditions.length, colConditions.length ≤ 200, every pair holds two different numbers between 1 and `k`; pairs may repeat.""", buildMatrix,
 [[3, [[1, 2], [3, 2]], [[2, 1], [3, 2]]], [3, [[1, 2], [2, 3], [3, 1]], [[2, 1]]], [2, [[2, 1]], [[1, 2]]],
  [4, [[1, 2]], [[1, 2], [1, 2]]], [2, [[1, 2]], [[1, 2], [2, 1]]]] +
 [gen_bm(ri(4, 8), ri(1, 10), ri(1, 10)) for _ in range(3)] + [gen_bm(8, 10, 10, True)] +
 [gen_bm(40, 150, 200), gen_bm(40, 30, 40)])

# ---------------- 133 Clone Graph ----------------
class _GNode:
    def __init__(self, val): self.val = val; self.neighbors = []
def cloneGraph(adjList):
    if not adjList: return []
    nodes = [_GNode(i + 1) for i in range(len(adjList))]
    for i, nb in enumerate(adjList): nodes[i].neighbors = [nodes[j - 1] for j in nb]
    start = nodes[0]; copy = {start: _GNode(start.val)}; q = deque([start])
    while q:
        u = q.popleft()
        for v in u.neighbors:
            if v not in copy: copy[v] = _GNode(v.val); q.append(v)
            copy[u].neighbors.append(copy[v])
    out = [None] * len(copy)
    for c in copy.values(): out[c.val - 1] = [x.val for x in c.neighbors]
    return out
def cloneGraph_b(adjList): return [list(x) for x in adjList]
def gen_cg(n, extra):
    if n == 0: return [[]]
    es = set((ri(0, i - 1), i) for i in range(1, n) for _ in [0])
    for _ in range(extra):
        if n >= 2:
            a, b = sorted(R.sample(range(n), 2)); es.add((a, b))
    p = list(range(n)); R.shuffle(p); adj = [[] for _ in range(n)]
    for a, b in es: adj[p[a]].append(p[b] + 1); adj[p[b]].append(p[a] + 1)
    for x in adj: R.shuffle(x)
    return [adj]
check(cloneGraph, cloneGraph_b, lambda: gen_cg(ri(0, 8), ri(0, 6)), 300)
P(133, "cloneGraph", [["adjList", "number[][]"]], "number[][]",
"""An undirected connected graph has nodes with values `1` to `n`. It is given as an adjacency list: `adjList[i]` lists the values of the neighbors of the node with value `i + 1`, in a fixed order. (In the original problem you receive node objects; here the graph is plain data.)

Make a deep copy of the graph, starting from the node with value 1, and return the copy's adjacency list in the same format: entry `i` lists the neighbors of node `i + 1` in the same order as the original. An empty list means the graph has no nodes.

Constraints: 0 ≤ n ≤ 100, no self-loops or repeated edges, the graph is connected.""", cloneGraph,
 [[[[2, 4], [1, 3], [2, 4], [1, 3]]], [[[]]], [[]], [[[2], [1]]]] +
 [gen_cg(ri(5, 12), ri(0, 8)) for _ in range(3)] + [gen_cg(100, 200), gen_cg(100, 0)])

# ---------------- 797 All Paths From Source to Target ----------------
def allPathsSourceTarget(graph):
    n = len(graph); res = []; path = [0]
    def dfs(u):
        if u == n - 1: res.append(path[:]); return
        for v in graph[u]: path.append(v); dfs(v); path.pop()
    dfs(0); return res
def apst_b(graph):
    n = len(graph); res = []; q = deque([[0]])
    while q:
        p = q.popleft()
        if p[-1] == n - 1: res.append(p); continue
        for v in graph[p[-1]]: q.append(p + [v])
    return sorted(res)
def gen_ap(n, m, relabel=False):
    es = rdag(n, m, False)
    if relabel:
        p = [0] + R.sample(range(1, n - 1), n - 2) + [n - 1]   # keep 0 first-ish, n-1 last label
        es = [[p[a], p[b]] for a, b in es]
    g = [[] for _ in range(n)]
    for a, b in es: g[a].append(b)
    return [[sorted(x) for x in g]]
check(lambda g: sorted(allPathsSourceTarget(g)), apst_b, lambda: gen_ap(ri(2, 7), ri(1, 12), R.random() < 0.5), 300)
P(797, "allPathsSourceTarget", [["graph", "number[][]"]], "number[][]",
"""A directed acyclic graph has nodes `0` to `n − 1`; `graph[i]` lists the nodes that node `i` has an edge to. Return every path from node `0` to node `n − 1`, each as the list of its nodes in order. The paths may be returned in any order.

Constraints: 2 ≤ n ≤ 13, the graph has no cycles and no repeated edges, and there are at most 300 such paths.""", allPathsSourceTarget,
 [[[[1, 2], [3], [3], []]], [[[1], []]], [[[2], [2], []]], [[[], [0]]], [[[1, 2, 3], [2, 3], [3], []]]] +
 [gen_ap(ri(5, 8), ri(6, 12), r) for r in (False, True, False)] +
 [gen_ap(12, 30), gen_ap(13, 26, True), gen_ap(13, 40)], cmp="sorted")

dump(__file__)

from pk import *

TN = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

# ---------- helpers ----------
def gtree(n, valf, maxd=None):
    """random binary tree with n nodes (fewer if maxd blocks growth), values from valf(), height <= maxd"""
    root = TreeNode(valf()); opn = [(root, 1)]; cnt = 1
    while cnt < n and opn:
        k = ri(0, len(opn) - 1); nd, d = opn[k]
        if maxd is not None and d >= maxd:
            opn[k] = opn[-1]; opn.pop(); continue
        sides = [s for s in ("left", "right") if getattr(nd, s) is None]
        s = R.choice(sides); c = TreeNode(valf()); setattr(nd, s, c); cnt += 1
        opn.append((c, d + 1))
        if len(sides) == 1: opn[k] = opn[-1]; opn.pop()
    return tlist(root)

def chain(vals):
    """a path-shaped tree going randomly left or right"""
    root = cur = TreeNode(vals[0])
    for v in vals[1:]:
        c = TreeNode(v)
        if R.random() < .5: cur.left = c
        else: cur.right = c
        cur = c
    return tlist(root)

def parse(a):
    """level-order list -> vals, parent index, side (1 left, 2 right) per node; independent of troot"""
    if not a or a[0] is None: return [], [], []
    vals, par, side = [a[0]], [-1], [0]; q = [0]; qi = 0; i = 1
    while i < len(a) and qi < len(q):
        p = q[qi]; qi += 1
        for s in (1, 2):
            if i < len(a) and a[i] is not None:
                vals.append(a[i]); par.append(p); side.append(s); q.append(len(vals) - 1)
            i += 1
    return vals, par, side

def leaves(par):
    has = [False] * len(par)
    for p in par:
        if p >= 0: has[p] = True
    return [i for i in range(len(par)) if not has[i]]

def bpaths(a):
    vals, par, _ = parse(a); out = []
    for lf in leaves(par):
        p = []; x = lf
        while x >= 0: p.append(vals[x]); x = par[x]
        out.append(p[::-1])
    return out

def anc(par, i):
    x = par[i]
    while x >= 0: yield x; x = par[x]

def rv(lo, hi): return lambda: ri(lo, hi)

# ---------- 112 ----------
def has_ps(a, t):
    def f(n, s):
        if not n: return False
        s -= n.val
        if not n.left and not n.right: return s == 0
        return f(n.left, s) or f(n.right, s)
    return f(troot(a), t)
def has_ps_b(a, t): return any(sum(p) == t for p in bpaths(a))
def g112(n, lo, hi):
    a = gtree(n, rv(lo, hi)); ps = bpaths(a)
    t = sum(R.choice(ps)) if R.random() < .5 else ri(-1000, 1000)
    return [a, max(-1000, min(1000, t))]
check(has_ps, has_ps_b, lambda: g112(ri(1, 12), -5, 5))
check(has_ps, has_ps_b, lambda: [[], ri(-3, 3)], 5)
P(112, "hasPathSum", [["root", "TreeNode"], ["targetSum", "number"]], "boolean",
"""A root-to-leaf path starts at the root and ends at a leaf (a node with no children). Return whether some root-to-leaf path has node values adding up to exactly `targetSum`. An empty tree has no paths.

""" + TN + """

Constraints: 0 ≤ nodes ≤ 2500, −1000 ≤ val ≤ 1000, −1000 ≤ targetSum ≤ 1000.""", has_ps,
 [[[1, 2, 3, 4, None, None, 5], 7], [[1, 2, 3], 5], [[], 0], [[-4], -4], [[1, 2], 1]]
 + [g112(ri(1, 200), -20, 20) for _ in range(5)] + [g112(2500, -1000, 1000), [chain(arr(1000, -1, 1)), 3]])

# ---------- 113 ----------
def ps2(a, t):
    out = []; cur = []
    def f(n, s):
        if not n: return
        cur.append(n.val); s -= n.val
        if not n.left and not n.right:
            if s == 0: out.append(cur[:])
        else: f(n.left, s); f(n.right, s)
        cur.pop()
    f(troot(a), t); return out
def ps2_b(a, t): return sorted(p for p in bpaths(a) if sum(p) == t)
check(lambda a, t: sorted(ps2(a, t)), ps2_b, lambda: g112(ri(1, 12), -2, 2))
P(113, "pathSum", [["root", "TreeNode"], ["targetSum", "number"]], "number[][]",
"""Return every root-to-leaf path whose node values add up to `targetSum`. Each path is the list of values from the root down to the leaf (a node with no children). The paths may be returned in any order.

""" + TN + """

Constraints: 0 ≤ nodes ≤ 2000, −1000 ≤ val ≤ 1000, −1000 ≤ targetSum ≤ 1000.""", ps2,
 [[[1, 2, 3, 4, None, 2, 5], 7], [[0, 1, -1, -1, 1], 0], [[], 5], [[3], 4], [[2, 2, 2, 2, 2, 2, 2], 6]]
 + [g112(ri(1, 200), -3, 3) for _ in range(5)] + [g112(1500, -2, 2), g112(2000, -1000, 1000)], cmp="sorted")

# ---------- 129 ----------
def sumnum(a):
    def f(n, x):
        if not n: return 0
        x = x * 10 + n.val
        if not n.left and not n.right: return x
        return f(n.left, x) + f(n.right, x)
    return f(troot(a), 0)
def sumnum_b(a): return sum(int("".join(map(str, p))) for p in bpaths(a))
check(sumnum, sumnum_b, lambda: [gtree(ri(1, 15), rv(0, 9), 10)])
P(129, "sumNumbers", [["root", "TreeNode"]], "number",
"""Every node holds a single digit 0–9. Reading the digits along a root-to-leaf path, from the root down, gives a number (for example 4 → 0 → 7 gives 407). Return the sum of the numbers given by all root-to-leaf paths. A leaf is a node with no children.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ val ≤ 9, the tree has at most 10 levels, so the answer is below 10¹³ (well under 2⁵³).""", sumnum,
 [[[2, 5, 8]], [[4, 0, 7, None, 5]], [[0]], [[9, 9, 9, 9, 9, 9, 9]], [[1, 0, None, 0, None, 0]]]
 + [[gtree(ri(1, 100), rv(0, 9), 10)] for _ in range(4)] + [[gtree(1000, rv(0, 9), 10)], [chain(arr(10, 1, 9))]])

# ---------- 257 ----------
def btp(a):
    out = []
    def f(n, s):
        s = s + "->" + str(n.val) if s else str(n.val)
        if not n.left and not n.right: out.append(s); return
        if n.left: f(n.left, s)
        if n.right: f(n.right, s)
    f(troot(a), ""); return out
def btp_b(a): return sorted("->".join(map(str, p)) for p in bpaths(a))
check(lambda a: sorted(btp(a)), btp_b, lambda: [gtree(ri(1, 15), rv(-9, 9))])
P(257, "binaryTreePaths", [["root", "TreeNode"]], "string[]",
"""Return every root-to-leaf path as a string: the node values from the root down to the leaf joined by `"->"` (for example `"1->3->-2"`). A leaf is a node with no children. The paths may be returned in any order.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 100, −100 ≤ val ≤ 100.""", btp,
 [[[3, 8, 1, None, 6]], [[7]], [[5, -1, None, 2, 8]], [[1, 1, 1, 1, 1, 1, 1]]]
 + [[gtree(ri(1, 100), rv(-100, 100))] for _ in range(5)] + [[chain(arr(100, -100, 100))]], cmp="sorted")

# ---------- 298 ----------
def lcs(a):
    best = 0
    def f(n, prev, ln):
        nonlocal best
        if not n: return
        ln = ln + 1 if n.val == prev + 1 else 1
        best = max(best, ln); f(n.left, n.val, ln); f(n.right, n.val, ln)
    f(troot(a), 10**9, 0); return best
def lcs_b(a):
    vals, par, _ = parse(a); best = 0
    for i in range(len(vals)):
        c = 1; x = i
        while par[x] >= 0 and vals[par[x]] == vals[x] - 1: c += 1; x = par[x]
        best = max(best, c)
    return best
check(lcs, lcs_b, lambda: [gtree(ri(1, 15), rv(0, 4))])
P(298, "longestConsecutive", [["root", "TreeNode"]], "number",
"""Find the longest downward path (from a node to one of its descendants, always moving from parent to child) along which each value is exactly 1 more than the value before it. The path may start at any node. Return its number of nodes.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 1200, −3·10⁴ ≤ val ≤ 3·10⁴.""", lcs,
 [[[4, None, 6, 5, 7, None, None, None, 8]], [[5, None, 6, 5, None, 4]], [[8]], [[3, 2, 2]], [[1, 2, 2, 3, None, None, 3, None, 4]]]
 + [[gtree(ri(1, 300), rv(0, 5))] for _ in range(4)] + [[chain(list(range(-500, 500)))], [gtree(1200, rv(-30000, 30000))], [gtree(1200, rv(0, 8))]])

# ---------- 404 ----------
def sll(a):
    def f(n, isl):
        if not n: return 0
        if not n.left and not n.right: return n.val if isl else 0
        return f(n.left, True) + f(n.right, False)
    return f(troot(a), False)
def sll_b(a):
    vals, par, side = parse(a); lv = set(leaves(par))
    return sum(vals[i] for i in lv if side[i] == 1)
check(sll, sll_b, lambda: [gtree(ri(1, 15), rv(-9, 9))])
P(404, "sumOfLeftLeaves", [["root", "TreeNode"]], "number",
"""A left leaf is a node with no children that is the left child of its parent. Return the sum of the values of all left leaves (0 if there are none; the root alone is not a left leaf).

""" + TN + """

Constraints: 1 ≤ nodes ≤ 1000, −1000 ≤ val ≤ 1000.""", sll,
 [[[8, 6, 12, None, None, 10, 5]], [[1]], [[1, 2, 3, 4, 5, 6]], [[5, None, 4, 3]], [[0, -2, 7, None, 6]]]
 + [[gtree(ri(1, 300), rv(-1000, 1000))] for _ in range(4)] + [[gtree(1000, rv(-1000, 1000))], [chain(arr(1000, -1000, 1000))]])

# ---------- 666 ----------
def ps4(nums):
    m = {(x // 100, x // 10 % 10): x % 10 for x in nums}; tot = 0
    for (d, p), v in m.items():
        if (d + 1, 2 * p - 1) not in m and (d + 1, 2 * p) not in m:
            s = 0; dd, pp = d, p
            while dd >= 1: s += m[(dd, pp)]; dd -= 1; pp = (pp + 1) // 2
            tot += s
    return tot
def ps4_b(nums):
    m = {(x // 100, x // 10 % 10): x % 10 for x in nums}
    def node(d, p):
        if (d, p) not in m: return None
        t = TreeNode(m[(d, p)]); t.left = node(d + 1, 2 * p - 1); t.right = node(d + 1, 2 * p); return t
    return sum(sum(p) for p in bpaths(tlist(node(1, 1))))
def g666(full=False):
    keep = {(1, 1)}
    for d in range(2, 5):
        for p in range(1, 2 ** (d - 1) + 1):
            if (d - 1, (p + 1) // 2) in keep and (full or R.random() < .65): keep.add((d, p))
    return [sorted(d * 100 + p * 10 + ri(0, 9) for d, p in keep)]
check(ps4, ps4_b, g666)
P(666, "pathSum", [["nums", "number[]"]], "number",
"""A binary tree with at most 4 levels is encoded as a list of three-digit numbers, one per node. For a number with digits `d p v`: `d` (1–4) is the node's level, with the root on level 1; `p` (1–8) is its position within the level, counting from 1 at the left as if the level were full (so the children of position `p` are positions `2p − 1` and `2p` on the next level); and `v` (0–9) is its value.

`nums` lists the nodes in increasing order and always describes a valid connected tree. Return the sum, over all root-to-leaf paths, of the values on the path. A leaf is a node with no children.

Constraints: 1 ≤ nums.length ≤ 15, `nums` is strictly increasing and encodes a valid tree.""", ps4,
 [[[114, 213, 226]], [[119, 228]], [[117]], [[111, 212, 223, 314, 328]]] + [g666() for _ in range(6)] + [g666(True), g666(True)])

# ---------- 988 ----------
def sfl(a):
    best = None; cur = []
    def f(n):
        nonlocal best
        if not n: return
        cur.append(chr(97 + n.val))
        if not n.left and not n.right:
            s = "".join(reversed(cur))
            if best is None or s < best: best = s
        f(n.left); f(n.right); cur.pop()
    f(troot(a)); return best
def sfl_b(a): return min("".join(chr(97 + v) for v in reversed(p)) for p in bpaths(a))
check(sfl, sfl_b, lambda: [gtree(ri(1, 15), rv(0, 2))])
P(988, "smallestFromLeaf", [["root", "TreeNode"]], "string",
"""Each node holds a value from 0 to 25, standing for a letter: 0 is `'a'`, 1 is `'b'`, …, 25 is `'z'`. For every leaf (a node with no children), read the letters on the way from that leaf up to the root to form a string. Return the lexicographically smallest of these strings. As usual, a string that is a proper prefix of another is the smaller one.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 1800, 0 ≤ val ≤ 25.""", sfl,
 [[[2, 1, 3, 0, None, None, 0]], [[24, 1, 2, 1, 3, 0, 2]], [[7]], [[0, 1, 1, 2, None, None, 2]], [[1, 0, None, 0]]]
 + [[gtree(ri(1, 300), rv(0, 3))] for _ in range(4)] + [[gtree(1800, rv(0, 25))], [gtree(1500, rv(0, 1))], [chain(arr(1000, 0, 2))]])

# ---------- 1022 ----------
def srl(a):
    def f(n, x):
        if not n: return 0
        x = x * 2 + n.val
        if not n.left and not n.right: return x
        return f(n.left, x) + f(n.right, x)
    return f(troot(a), 0)
def srl_b(a): return sum(int("".join(map(str, p)), 2) for p in bpaths(a))
check(srl, srl_b, lambda: [gtree(ri(1, 15), rv(0, 1))])
P(1022, "sumRootToLeaf", [["root", "TreeNode"]], "number",
"""Every node holds 0 or 1. The values along a root-to-leaf path, read from the root down, are the binary digits of a number, most significant digit first (for example 1 → 0 → 1 gives 5). Return the sum of these numbers over all root-to-leaf paths. A leaf is a node with no children. The answer fits in a 32-bit signed integer.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 1000, val is 0 or 1.""", srl,
 [[[1, 0, 1, None, 1]], [[1, 1, 0, 0, 1, 1, 0]], [[0]], [[1]], [[0, 0, None, 0]]]
 + [[gtree(ri(1, 300), rv(0, 1), 20)] for _ in range(4)] + [[gtree(1000, rv(0, 1), 20)], [chain(arr(25, 0, 1))]])

# ---------- 1026 ----------
def mad(a):
    def f(n, lo, hi):
        if not n: return hi - lo
        lo, hi = min(lo, n.val), max(hi, n.val)
        return max(f(n.left, lo, hi), f(n.right, lo, hi))
    r = troot(a); return f(r, r.val, r.val)
def mad_b(a):
    vals, par, _ = parse(a)
    return max([abs(vals[i] - vals[j]) for i in range(len(vals)) for j in anc(par, i)])
check(mad, mad_b, lambda: [gtree(ri(2, 15), rv(0, 20))])
P(1026, "maxAncestorDiff", [["root", "TreeNode"]], "number",
"""Node `a` is an ancestor of node `b` if `a` lies on the path from the root to `b` and `a ≠ b` (so a parent, a grandparent, and so on). Over all pairs where `a` is an ancestor of `b`, return the largest value of `|a.val − b.val|`.

""" + TN + """

Constraints: 2 ≤ nodes ≤ 1800, 0 ≤ val ≤ 10⁵.""", mad,
 [[[6, 3, 9, 1, 4, None, 12]], [[2, None, 5, None, 0]], [[4, 4]], [[1, 7, 3, 10, None, None, 0]]]
 + [[gtree(ri(2, 300), rv(0, 100000))] for _ in range(4)] + [[gtree(1800, rv(0, 100000))], [chain(arr(1000, 0, 100000))]])

# ---------- 1315 ----------
def segp(a):
    def f(n, p, g):
        if not n: return 0
        return (n.val if g % 2 == 0 else 0) + f(n.left, n.val, p) + f(n.right, n.val, p)
    return f(troot(a), 1, 1)
def segp_b(a):
    vals, par, _ = parse(a)
    return sum(vals[i] for i in range(len(vals)) if par[i] >= 0 and par[par[i]] >= 0 and vals[par[par[i]]] % 2 == 0)
check(segp, segp_b, lambda: [gtree(ri(1, 15), rv(1, 9))])
P(1315, "sumEvenGrandparent", [["root", "TreeNode"]], "number",
"""A node's grandparent is the parent of its parent, if one exists. Return the sum of the values of all nodes whose grandparent has an even value (0 if there are none).

""" + TN + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 100.""", segp,
 [[[4, 1, 3, 5, 6, None, 7]], [[3, 2, 5, 7, 1]], [[2]], [[2, 2, 2, 2, 2, 2, 2]], [[6, None, 1, None, 8, 3]]]
 + [[gtree(ri(1, 300), rv(1, 100))] for _ in range(4)] + [[gtree(3000, rv(1, 100))], [chain(arr(1000, 1, 100))]])

# ---------- 1367 ----------
def isp(head, a):
    m = len(head)
    def match(n, i):
        if i == m: return True
        if not n or n.val != head[i]: return False
        return match(n.left, i + 1) or match(n.right, i + 1)
    def go(n):
        if not n: return False
        return match(n, 0) or go(n.left) or go(n.right)
    return go(troot(a))
def isp_b(head, a):
    vals, par, _ = parse(a); m = len(head)
    for i in range(len(vals)):
        p = []; x = i
        while x >= 0 and len(p) < m: p.append(vals[x]); x = par[x]
        if p[::-1] == head: return True
    return False
def g1367(n, m, hi):
    a = gtree(n, rv(1, hi)); head = arr(m, 1, hi)
    if R.random() < .5:
        vals, par, _ = parse(a); i = ri(0, len(vals) - 1); p = []; x = i
        while x >= 0 and len(p) < m: p.append(vals[x]); x = par[x]
        head = p[::-1]
    return [head, a]
check(isp, isp_b, lambda: g1367(ri(1, 15), ri(1, 4), 2))
P(1367, "isSubPath", [["head", "number[]"], ["root", "TreeNode"]], "boolean",
"""A linked list is given as the array `head` of its values in order. Return whether the binary tree contains a downward path (starting at any node and moving from parent to child each step) whose values, in order, equal the whole list.

""" + TN + """

Constraints: 1 ≤ head.length ≤ 100, 1 ≤ nodes ≤ 1500, 1 ≤ values ≤ 100.""", isp,
 [[[2, 4], [1, 2, 3, 5, 4]], [[1, 3, 2], [1, 1, 3, None, None, 2]], [[7], [5, 6]], [[1, 1], [1]], [[2, 2, 2], [2, 2, None, 2]]]
 + [g1367(ri(1, 200), ri(1, 5), 3) for _ in range(5)]
 + [[[1] * 50 + [2], gtree(1500, lambda: 1 if R.random() < .97 else 2)], [[1] * 100, gtree(1500, lambda: 1 if R.random() < .99 else 3)], g1367(1500, 30, 2)])

# ---------- 1376 ----------
def nom(n, head, manager, inform):
    ch = [[] for _ in range(n)]
    for i, m in enumerate(manager):
        if m >= 0: ch[m].append(i)
    best = 0; st = [(head, 0)]
    while st:
        u, t = st.pop(); best = max(best, t)
        for v in ch[u]: st.append((v, t + inform[u]))
    return best
def nom_b(n, head, manager, inform):
    best = 0
    for i in range(n):
        t = 0; x = manager[i]
        while x >= 0: t += inform[x]; x = manager[x]
        best = max(best, t)
    return best
def g1376(n, deep=False):
    par = [-1] + [(i - 1 if deep else ri(0, i - 1)) for i in range(1, n)]
    perm = list(range(n)); R.shuffle(perm)
    manager = [0] * n
    for i in range(n): manager[perm[i]] = -1 if par[i] < 0 else perm[par[i]]
    has = set(m for m in manager if m >= 0)
    inform = [ri(1, 1000) if i in has else 0 for i in range(n)]
    return [n, perm[0], manager, inform]
check(nom, nom_b, lambda: g1376(ri(1, 12)))
P(1376, "numOfMinutes", [["n", "number"], ["headID", "number"], ["manager", "number[]"], ["informTime", "number[]"]], "number",
"""A company has `n` employees numbered 0 to `n − 1`. `manager[i]` is the direct manager of employee `i`; the head of the company, `headID`, has `manager[headID] = -1`. Every employee reports, directly or indirectly, to the head.

The head has urgent news. An employee who knows it needs `informTime[i]` minutes to tell all of their direct subordinates at once; those subordinates then pass it on in the same way. Return the number of minutes until every employee knows the news. (`informTime[i]` is 0 exactly when employee `i` has no subordinates.)

Constraints: 1 ≤ n ≤ 2500, 0 ≤ headID < n, the reporting structure forms a tree, 0 ≤ informTime[i] ≤ 1000.""", nom,
 [[6, 2, [2, 2, -1, 2, 2, 2], [0, 0, 1, 0, 0, 0]], [4, 0, [-1, 0, 1, 1], [5, 7, 0, 0]], [1, 0, [-1], [0]], [5, 4, [3, 0, 1, 4, -1], [8, 2, 0, 9, 4]]]
 + [g1376(ri(2, 300)) for _ in range(4)] + [g1376(2500), g1376(1000, True)])

# ---------- 1430 ----------
def ivs(a, seq):
    m = len(seq)
    def f(n, i):
        if not n or i >= m or n.val != seq[i]: return False
        if not n.left and not n.right: return i == m - 1
        return f(n.left, i + 1) or f(n.right, i + 1)
    return f(troot(a), 0)
def ivs_b(a, seq): return any(p == seq for p in bpaths(a))
def g1430(n, hi, deepchain=False):
    a = chain(arr(n, 0, hi)) if deepchain else gtree(n, rv(0, hi)); ps = bpaths(a)
    s = R.choice(ps)[:]; r = R.random()
    if r < .4: pass
    elif r < .6 and len(s) > 1: s.pop()
    elif r < .8: s[ri(0, len(s) - 1)] = ri(0, hi)
    else: s = arr(ri(1, len(s) + 1), 0, hi)
    return [a, s]
check(ivs, ivs_b, lambda: g1430(ri(1, 12), 1))
P(1430, "isValidSequence", [["root", "TreeNode"], ["arr", "number[]"]], "boolean",
"""Return whether `arr` is exactly the sequence of values along some root-to-leaf path: it must start at the root, move from parent to child at each step, and end at a leaf (a node with no children).

""" + TN + """

Constraints: 1 ≤ arr.length ≤ 600, 1 ≤ nodes ≤ 2000, 0 ≤ val, arr[i] ≤ 9.""", ivs,
 [[[1, 2, 3, 4, None, 2, 5], [1, 3, 5]], [[1, 2, 3, 4, None, 2, 5], [1, 2]], [[1, 2, 3, 4, None, 2, 5], [1, 3, 2, 7]], [[5], [5]], [[5], [5, 5]]]
 + [g1430(ri(1, 300), 2) for _ in range(5)] + [g1430(2000, 1), g1430(800, 1, True), g1430(600, 0, True)])

# ---------- 1448 ----------
def gn(a):
    def f(n, mx):
        if not n: return 0
        g = n.val >= mx; mx = max(mx, n.val)
        return g + f(n.left, mx) + f(n.right, mx)
    return f(troot(a), -10**9)
def gn_b(a):
    vals, par, _ = parse(a)
    return sum(1 for i in range(len(vals)) if all(vals[j] <= vals[i] for j in anc(par, i)))
check(gn, gn_b, lambda: [gtree(ri(1, 15), rv(-3, 3))])
P(1448, "goodNodes", [["root", "TreeNode"]], "number",
"""Call a node good if no node on the path from the root down to it (including the root) has a value greater than its own. The root is always good. Return the number of good nodes.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 2000, −10⁴ ≤ val ≤ 10⁴.""", gn,
 [[[2, 1, 5, 2, None, 3, 6]], [[2, 2, None, 1, 3]], [[-7]], [[5, 5, 5, 5]], [[1, 2, 3, 0, 4]]]
 + [[gtree(ri(1, 300), rv(-10, 10))] for _ in range(4)] + [[gtree(2000, rv(-10000, 10000))], [chain(arr(1000, -10, 10))]])

# ---------- 1457 ----------
def ppp(a):
    def f(n, mask):
        if not n: return 0
        mask ^= 1 << n.val
        if not n.left and not n.right: return int(mask & (mask - 1) == 0)
        return f(n.left, mask) + f(n.right, mask)
    return f(troot(a), 0)
def ppp_b(a): return sum(1 for p in bpaths(a) if sum(c % 2 for c in Counter(p).values()) <= 1)
check(ppp, ppp_b, lambda: [gtree(ri(1, 15), rv(1, 3))])
P(1457, "pseudoPalindromicPaths", [["root", "TreeNode"]], "number",
"""Node values are digits from 1 to 9. A root-to-leaf path is pseudo-palindromic if its values can be rearranged into a palindrome (a sequence that reads the same forwards and backwards). Return how many root-to-leaf paths are pseudo-palindromic. A leaf is a node with no children.

""" + TN + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 9.""", ppp,
 [[[3, 2, 1, 2, 1, None, 1]], [[1, 2, 3, 4, 5]], [[9]], [[1, 1, 1, 1, 1, 1, 1]], [[4, 4, None, 7, 4]]]
 + [[gtree(ri(1, 300), rv(1, 3))] for _ in range(4)] + [[gtree(3000, rv(1, 9))], [chain(arr(1000, 1, 2))]])

dump(__file__)

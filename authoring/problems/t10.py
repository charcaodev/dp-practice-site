from pk import *
from fractions import Fraction

TXT = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs and expected trees are shown in level order."

def n2t(t): return None if t is None else TreeNode(t[0], n2t(t[1]), n2t(t[2]))
def ntl(t): return tlist(n2t(t))
def dtree(n, lo, hi):
    """random level-order tree with distinct values"""
    a = rtree(n, 0, 0); k = sum(v is not None for v in a)
    vals = iter(R.sample(range(lo, hi + 1), k))
    return [None if v is None else next(vals) for v in a]
def height(t): return 0 if t is None else 1 + max(height(t[1]), height(t[2]))

# ---------------- 1028 ----------------
def recover(traversal):
    s = traversal; i = 0; stack = []; root = None
    while i < len(s):
        d = 0
        while s[i] == '-': d += 1; i += 1
        j = i
        while j < len(s) and s[j].isdigit(): j += 1
        nd = TreeNode(int(s[i:j])); i = j
        while len(stack) > d: stack.pop()
        if stack:
            p = stack[-1]
            if p.left is None: p.left = nd
            else: p.right = nd
        else: root = nd
        stack.append(nd)
    return tlist(root)
def recover_b(traversal):
    toks = re.findall(r"(-*)(\d+)", traversal); toks = [(len(a), int(b)) for a, b in toks]; pos = [0]
    def go(d):
        if pos[0] < len(toks) and toks[pos[0]][0] == d:
            v = toks[pos[0]][1]; pos[0] += 1
            l = go(d + 1); r = go(d + 1) if l is not None else None
            return [v, l, r]
        return None
    return ntl(go(0))
def leftify(t):
    if t is None: return None
    l, r = leftify(t[1]), leftify(t[2])
    if l is None: l, r = r, None
    return [t[0], l, r]
def ser(t, d=0):
    return "" if t is None else "-" * d + str(t[0]) + ser(t[1], d + 1) + ser(t[2], d + 1)
def gen1028(n, hi):
    t = leftify(build(rtree(n, 1, hi))); return ser(t), ntl(t)
for _ in range(300):
    s, want = gen1028(ri(1, 12), 20)
    assert recover(s) == want == recover_b(s)
c1028 = [["1-2--3--4-5--6--7"], ["10-7--3---8-9"], ["5"], ["1-2-3"], ["1-2--3---4"], ["1000000000-1"]]
c1028 += [[gen1028(ri(2, 60), 1000)[0]] for _ in range(4)] + [[gen1028(1000, 10**9)[0]]]
P(1028, "recoverFromPreorder", [["traversal", "string"]], "TreeNode",
"""A binary tree was written out by a preorder walk: for each node, the walk wrote as many dashes as the node's depth (the root has depth 0), then the node's value, then visited the left subtree and then the right subtree. Whenever a node has exactly one child, that child is its left child.

Given the written string `traversal`, rebuild the tree and return its root.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 1000, 1 ≤ val ≤ 10⁹.""", recover, c1028)

# ---------------- 1597 ----------------
PREC = {'+': 1, '-': 1, '*': 2, '/': 2}
def expTree(s):
    ops, vals = [], []
    def red():
        o = ops.pop(); b = vals.pop(); a = vals.pop(); vals.append(TreeNode(o, a, b))
    for ch in s:
        if ch.isdigit(): vals.append(TreeNode(ch))
        elif ch == '(': ops.append(ch)
        elif ch == ')':
            while ops[-1] != '(': red()
            ops.pop()
        else:
            while ops and ops[-1] != '(' and PREC[ops[-1]] >= PREC[ch]: red()
            ops.append(ch)
    while ops: red()
    return tlist(vals[0])
def expTree_b(s):
    pos = [0]
    def peek(): return s[pos[0]] if pos[0] < len(s) else ''
    def atom():
        c = peek(); pos[0] += 1
        if c == '(':
            e = expr(); pos[0] += 1; return e
        return [c, None, None]
    def term():
        t = atom()
        while peek() in ('*', '/') and peek(): o = peek(); pos[0] += 1; t = [o, t, atom()]
        return t
    def expr():
        t = term()
        while peek() in ('+', '-') and peek(): o = peek(); pos[0] += 1; t = [o, t, term()]
        return t
    t = expr(); assert pos[0] == len(s)
    return ntl(t)
def gexpr(budget):
    r = R.random()
    if budget <= 1 or r < .3: return str(ri(0, 9))
    if r < .45: return "(" + gexpr(budget - 2) + ")"
    k = ri(1, budget - 1)
    return gexpr(k) + R.choice("+-*/") + gexpr(budget - k)
def evtree(a):
    t = troot(a)
    def ev(n):
        if n.left is None: return Fraction(int(n.val))
        x, y = ev(n.left), ev(n.right)
        if n.val == '+': return x + y
        if n.val == '-': return x - y
        if n.val == '*': return x * y
        return x / y if y else None
    try: return ev(t)
    except TypeError: return None
def inord(a):
    out = []
    def go(n):
        if n: go(n.left); out.append(n.val); go(n.right)
    go(troot(a)); return "".join(out)
check(expTree, expTree_b, lambda: [gexpr(ri(1, 12))], 400)
for _ in range(200):
    s = gexpr(ri(1, 10)); a = expTree(s)
    assert inord(a) == s.replace("(", "").replace(")", "")
    try: v = eval(s.replace("/", "*Fraction(1)/"))
    except ZeroDivisionError: continue
    assert evtree(a) == v, s
assert expTree("1-2-3") == ['-', '-', '3', '1', '2']
assert expTree("2*(3+4)") == ['*', '2', '+', None, None, '3', '4']
def gexpr_len(L):
    while True:
        s = gexpr(L)
        if L * 0.6 <= len(s) <= 100: return s
c1597 = [["3*4-2*5"], ["2-3/(5*2)+1"], ["1+2+3"], ["7"], ["(((8)))"], ["1-(2-3)"], ["9/3/3"]]
c1597 += [[gexpr_len(ri(10, 40))] for _ in range(4)] + [[gexpr_len(60)] for _ in range(2)]
P(1597, "expTree", [["s", "string"]], "TreeNode",
"""A binary expression tree has a one-digit operand (`"0"` to `"9"`) in every leaf and an operator (`"+"`, `"-"`, `"*"` or `"/"`) in every internal node; each internal node has exactly two children. Node values are one-character strings.

The string `s` is a valid infix expression made of one-digit numbers, the four operators and parentheses. Build the tree that standard parsing of `s` produces and return its root:
- parentheses are evaluated first;
- `*` and `/` bind tighter than `+` and `-`;
- operators of equal precedence group from left to right, so `"1-2-3"` means `(1-2)-3`.

Parentheses do not appear in the tree, so an in-order walk of your tree spells `s` with its parentheses removed.

""" + TXT + """

Constraints: 1 ≤ s.length ≤ 50, `s` is a valid expression.""", expTree, c1597)

inf = float("inf")
# ---------------- 1932 ----------------
def canMerge(trees):
    roots = {}; leaves = set()
    for a in trees:
        t = troot(a); roots[t.val] = t
        for c in (t.left, t.right):
            if c: leaves.add(c.val)
    cand = [v for v in roots if v not in leaves]
    if len(cand) != 1: return []
    root = roots.pop(cand[0])
    st = [(root, -inf, inf)]
    while st:
        nd, lo, hi = st.pop()
        if not lo < nd.val < hi: return []
        if nd.left is None and nd.right is None and nd.val in roots:
            t = roots.pop(nd.val); nd.left, nd.right = t.left, t.right
        if nd.left: st.append((nd.left, lo, nd.val))
        if nd.right: st.append((nd.right, nd.val, hi))
    return [] if roots else tlist(root)
def canMerge_b(trees):
    def tup(t): return None if t is None else (t[0], tup(t[1]), tup(t[2]))
    start = tuple(sorted((tup(build(a)) for a in trees), key=repr))
    def leafpaths(t, path=()):
        if t is None: return []
        if t[1] is None and t[2] is None: return [(path, t[0])]
        return leafpaths(t[1], path + (1,)) + leafpaths(t[2], path + (2,))
    def repl(t, path, sub):
        if not path: return sub
        l = list(t); l[path[0]] = repl(t[path[0]], path[1:], sub); return tuple(l)
    def valid(t, lo=-inf, hi=inf):
        return t is None or (lo < t[0] < hi and valid(t[1], lo, t[0]) and valid(t[2], t[0], hi))
    res = set(); seen = set()
    def dfs(st):
        if st in seen: return
        seen.add(st)
        if len(st) == 1:
            if valid(st[0]): res.add(st[0])
            return
        for i in range(len(st)):
            for path, v in leafpaths(st[i]):
                if not path: continue
                for j in range(len(st)):
                    if j != i and st[j][0] == v:
                        nt = repl(st[i], path, st[j])
                        rest = [st[k] for k in range(len(st)) if k not in (i, j)] + [nt]
                        dfs(tuple(sorted(rest, key=repr)))
    dfs(start)
    assert len(res) <= 1
    if not res: return []
    def un(t): return None if t is None else [t[0], un(t[1]), un(t[2])]
    return ntl(un(res.pop()))
def small_bst(v, vals):
    l = [x for x in vals if x < v]; r = [x for x in vals if x > v]
    lc = R.choice(l) if l and R.random() < .6 else None
    rc = R.choice(r) if r and R.random() < .6 else None
    a = [v, lc, rc]
    while a and a[-1] is None: a.pop()
    return a
def g1932_small():
    n = ri(1, 4); vals = list(range(1, 8)); rs = R.sample(vals, n)
    return [[small_bst(v, vals) for v in rs]]
def pieces(a):
    t = troot(a); out = []
    def go(n):
        if n is None: return
        if n.left or n.right or n is t:
            p = [n.val, n.left.val if n.left else None, n.right.val if n.right else None]
            while p[-1] is None: p.pop()
            out.append(p)
        go(n.left); go(n.right)
    go(t); R.shuffle(out); return out
check(canMerge, canMerge_b, g1932_small, 400)
for _ in range(200):
    a = rbst(ri(1, 9), 1, 15); ps = pieces(a)
    if len(ps) <= 5: assert canMerge(ps) == a == canMerge_b(ps)
    else: assert canMerge(ps) == a
def broken(n):
    ps = pieces(rbst(n, 1, 50000)); i = ri(0, len(ps) - 1)
    if len(ps[i]) == 3 and ps[i][1] is not None: ps[i][1], ps[i][2] = ps[i][2], ps[i][1]
    else: ps.append([ps[i][0] + 0])  # duplicate root value: impossible
    return ps
c1932 = [[[[2, 1], [3, 2, 5], [5, 4]]], [[[5, 3, 8], [3, 2, 6]]], [[[5, 4], [3]]], [[[7]]], [[[2, 1, 3], [3, 2]]],
         [[[4, 2, 6], [2, 1, 3], [6, 5, 7]]], [pieces(rbst(40, 1, 100))], [broken(40)]]
c1932 += [g1932_small() for _ in range(3)]
c1932 += [[pieces(rbst(800, 1, 50000))], [broken(800)]]
P(1932, "canMerge", [["trees", "number[][]"]], "TreeNode",
"""You are given `n` small binary search trees, each with at most 3 nodes, given as level-order lists (with `null` for a missing child). No two trees have the same root value.

One merge step: pick two different trees `A` and `B` such that some leaf of `A` has the same value as the root of `B`; replace that leaf with the whole tree `B`, and remove `B` from the list.

Return the root of the single tree left after `n − 1` merge steps, if some sequence of merges leaves one tree that is a valid binary search tree (every node's value is strictly greater than all values in its left subtree and strictly smaller than all values in its right subtree). If that is impossible, return `null` (shown as `[]`). When such a tree exists it is unique.

Your function receives `trees` as a list of level-order lists; return a `TreeNode` (or `null`). Expected trees are shown in level order.

Constraints: 1 ≤ n ≤ 540, each tree has 1 to 3 nodes and is a valid BST, roots have distinct values, 1 ≤ values ≤ 5·10⁴.""", canMerge, c1932)

# ---------------- 2196 ----------------
def createBinaryTree(descriptions):
    nodes = {}; kids = set()
    def get(v):
        if v not in nodes: nodes[v] = TreeNode(v)
        return nodes[v]
    for p, c, l in descriptions:
        if l: get(p).left = get(c)
        else: get(p).right = get(c)
        kids.add(c)
    root = next(v for v in nodes if v not in kids)
    return tlist(nodes[root])
def describe(a):
    out = []
    def go(t):
        if t is None: return
        if t[1]: out.append([t[0], t[1][0], 1])
        if t[2]: out.append([t[0], t[2][0], 0])
        go(t[1]); go(t[2])
    go(build(a)); R.shuffle(out); return out
def dtree2(n, lo, hi):
    while True:
        a = dtree(n, lo, hi)
        if sum(v is not None for v in a) >= 2: return a
for _ in range(300):
    a = dtree2(ri(2, 15), 1, 30); assert createBinaryTree(describe(a)) == a
c2196 = [[[[20, 15, 1], [20, 17, 0], [50, 20, 1], [50, 80, 0], [80, 19, 1]]], [[[1, 2, 1], [2, 3, 0], [3, 4, 1]]], [[[7, 9, 0]]]]
c2196 += [[describe(dtree2(ri(2, 50), 1, 100))] for _ in range(4)] + [[describe(dtree2(1500, 1, 10**5))]]
P(2196, "createBinaryTree", [["descriptions", "number[][]"]], "TreeNode",
"""A binary tree with distinct values is described by a list of edges: each entry `[parent, child, isLeft]` says that the node with value `child` is the left child of the node with value `parent` when `isLeft` is 1, and its right child when `isLeft` is 0. Every edge of the tree appears exactly once, in any order.

Build the tree and return its root.

Return a `TreeNode`; expected trees are shown in level order.

Constraints: 1 ≤ descriptions.length ≤ 1500, 1 ≤ values ≤ 10⁵, the descriptions form one valid binary tree.""", createBinaryTree, c2196)

# ---------------- 114 ----------------
def flatten(root):
    order = []; st = [troot(root)]
    while st:
        n = st.pop()
        if n: order.append(n.val); st.append(n.right); st.append(n.left)
    out = []
    for v in order: out += [v, None]
    return out[:-1]
def flatten_b(root):
    t = troot(root)
    def f(n):  # returns tail
        if n is None: return None
        lt, rt = f(n.left), f(n.right)
        if n.left:
            lt.right = n.right; n.right = n.left; n.left = None
        return rt or lt or n
    f(t); return tlist(t)
check(flatten, flatten_b, lambda: [rtree(ri(1, 15), -5, 5) if ri(0, 9) else []])
c114 = [[[1, 2, 5, 3, 4, None, 6]], [[]], [[0]], [[1, None, 2, 3]], [[3, 2, None, 1]]]
c114 += [[rtree(ri(2, 100), -100, 100)] for _ in range(3)] + [[rtree(1000, -100, 100)]]
P(114, "flatten", [["root", "TreeNode"]], "TreeNode",
"""Rearrange a binary tree into a chain: every node's left child becomes `null`, and following right children from the root visits the nodes in the order a preorder walk (node, left subtree, right subtree) of the original tree would. Reuse the existing nodes (in place) and return the root.

""" + TXT + """

Constraints: 0 ≤ nodes ≤ 1000, −100 ≤ val ≤ 100.""", flatten, c114)

# ---------------- 156 ----------------
def upsideDown(root):
    cur = troot(root); prev = None; pr = None
    while cur:
        nxt = cur.left; cur.left = pr; pr = cur.right; cur.right = prev; prev = cur; cur = nxt
    return tlist(prev)
def upsideDown_b(root):
    def f(n):
        if n is None or n.left is None: return n
        nr = f(n.left); n.left.left = n.right; n.left.right = n; n.left = n.right = None; return nr
    return tlist(f(troot(root)))
def g156(k, hi):
    if k == 0: return []
    sp = [TreeNode(ri(1, hi)) for _ in range(k)]
    for i in range(k - 1):
        sp[i].left = sp[i + 1]
        if R.random() < .6: sp[i].right = TreeNode(ri(1, hi))
    return tlist(sp[0])
check(upsideDown, upsideDown_b, lambda: [g156(ri(0, 8), 9)])
c156 = [[[1, 2, 3, 4, 5]], [[]], [[1]], [[1, 2]], [[1, 2, 3]], [[1, 2, None, 3, 4]]]
c156 += [[g156(ri(3, 40), 100)] for _ in range(3)] + [[g156(500, 1000)]]
P(156, "upsideDownBinaryTree", [["root", "TreeNode"]], "TreeNode",
"""In the given binary tree every right child is a leaf that has a left sibling (so the tree is a chain of left children, some of which have a leaf as right sibling). Turn it upside down and return the new root:
- the bottom of the left chain becomes the new root;
- for each node `x` on the left chain with parent `p`: `p`'s old right child becomes `x`'s new left child, and `p` becomes `x`'s new right child;
- the old root ends up as a leaf.

Apply this to every level at once and return the new root.

""" + TXT + """

Constraints: 0 ≤ nodes ≤ 800, 1 ≤ val ≤ 1000, every right child is a leaf with a left sibling.""", upsideDown, c156)

# ---------------- 226 ----------------
def invertTree(root):
    t = troot(root); q = deque([t])
    while q:
        n = q.popleft()
        if n: n.left, n.right = n.right, n.left; q.append(n.left); q.append(n.right)
    return tlist(t)
def invert_b(root):
    def m(t): return None if t is None else [t[0], m(t[2]), m(t[1])]
    return ntl(m(build(root)))
check(invertTree, invert_b, lambda: [rtree(ri(1, 15), 0, 9) if ri(0, 9) else []])
c226 = [[[4, 2, 7, 1, 3, 6, 9]], [[2, 1, 3]], [[]], [[1, 2]], [[5]]] + [[rtree(ri(2, 100), -100, 100)] for _ in range(3)] + [[rtree(1000, -100, 100)]]
P(226, "invertTree", [["root", "TreeNode"]], "TreeNode",
"""Mirror a binary tree: at every node swap its left and right children. Return the root.

""" + TXT + """

Constraints: 0 ≤ nodes ≤ 1000, −100 ≤ val ≤ 100.""", invertTree, c226)

# ---------------- 617 ----------------
def mergeTrees(root1, root2):
    def m(a, b):
        if not a: return b
        if not b: return a
        a.val += b.val; a.left = m(a.left, b.left); a.right = m(a.right, b.right); return a
    return tlist(m(troot(root1), troot(root2)))
def merge_b(root1, root2):
    def m(a, b):
        if a is None and b is None: return None
        return [(a[0] if a else 0) + (b[0] if b else 0), m(a and a[1], b and b[1]), m(a and a[2], b and b[2])]
    return ntl(m(build(root1), build(root2)))
check(mergeTrees, merge_b, lambda: [rtree(ri(1, 10), -9, 9) if ri(0, 5) else [], rtree(ri(1, 10), -9, 9) if ri(0, 5) else []])
c617 = [[[1, 3, 2, 5], [2, 1, 3, None, 4, None, 7]], [[1], [1, 2]], [[], [4, None, 6]], [[], []], [[3, 1], []]]
c617 += [[rtree(ri(1, 100), -1000, 1000), rtree(ri(1, 100), -1000, 1000)] for _ in range(3)] + [[rtree(1000, -10**4, 10**4), rtree(1000, -10**4, 10**4)]]
P(617, "mergeTrees", [["root1", "TreeNode"], ["root2", "TreeNode"]], "TreeNode",
"""Lay two binary trees on top of each other, starting at the roots. Where both trees have a node in the same position, the merged tree has one node whose value is the sum of the two; where only one tree has a node, the merged tree uses that node. Return the root of the merged tree.

""" + TXT + """

Constraints: 0 ≤ nodes in each tree ≤ 1000, −10⁴ ≤ val ≤ 10⁴.""", mergeTrees, c617)

# ---------------- 623 ----------------
def addOneRow(root, val, depth):
    t = troot(root)
    if depth == 1: return tlist(TreeNode(val, t))
    level = [t]
    for _ in range(depth - 2): level = [c for n in level for c in (n.left, n.right) if c]
    for n in level:
        n.left = TreeNode(val, n.left); n.right = TreeNode(val, None, n.right)
    return tlist(t)
def addrow_b(root, val, depth):
    def f(t, d):
        if t is None: return None
        if d == depth - 1: return [t[0], [val, f(t[1], d + 1), None], [val, None, f(t[2], d + 1)]]
        return [t[0], f(t[1], d + 1), f(t[2], d + 1)]
    t = build(root)
    return ntl([val, t, None] if depth == 1 else f(t, 1))
def g623(n, hi, vv):
    a = rtree(n, -hi, hi); return [a, ri(-vv, vv), ri(1, height(build(a)) + 1)]
check(addOneRow, addrow_b, lambda: g623(ri(1, 12), 9, 9))
c623 = [[[4, 2, 6, 3, 1, 5], 1, 2], [[4, 2, None, 3, 1], 1, 3], [[7], 0, 1], [[1, 2, 3], 5, 3], [[1, 2, 3, 4], 9, 1]]
c623 += [g623(ri(5, 100), 100, 10**5) for _ in range(3)] + [g623(1000, 100, 10**5)]
P(623, "addOneRow", [["root", "TreeNode"], ["val", "number"], ["depth", "number"]], "TreeNode",
"""Insert a new row of nodes with value `val` at depth `depth` of a binary tree (the root has depth 1), and return the root.

- If `depth` is 1, make a new root with value `val` whose left child is the old root.
- Otherwise, for each node `x` at depth `depth − 1`, give it two new children with value `val`: the new left child takes `x`'s old left subtree as its left subtree, and the new right child takes `x`'s old right subtree as its right subtree.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 1000, −100 ≤ node val ≤ 100, −10⁵ ≤ val ≤ 10⁵, 1 ≤ depth ≤ (height of the tree) + 1.""", addOneRow, c623)

# ---------------- 814 ----------------
def pruneTree(root):
    def f(n):
        if not n: return None
        n.left = f(n.left); n.right = f(n.right)
        return n if (n.val == 1 or n.left or n.right) else None
    return tlist(f(troot(root)))
def prune_b(root):
    def has(t): return t is not None and (t[0] == 1 or has(t[1]) or has(t[2]))
    def f(t): return [t[0], f(t[1]), f(t[2])] if has(t) else None
    return ntl(f(build(root)))
check(pruneTree, prune_b, lambda: [rtree(ri(1, 15), 0, 1)])
c814 = [[[1, None, 0, 0, 1]], [[1, 0, 1, 0, 0, 0, 1]], [[0, 0, 0]], [[1]], [[0]], [[0, None, 1]]]
def g814(n, p): return [x if x is None else (1 if R.random() < p else 0) for x in rtree(n, 0, 0)]
c814 += [[g814(ri(10, 150), .1)] for _ in range(3)] + [[g814(1000, .02)]]
P(814, "pruneTree", [["root", "TreeNode"]], "TreeNode",
"""Every node of the binary tree holds 0 or 1. Remove every subtree that contains no 1 (a subtree is a node together with all its descendants), and return the root of what remains, or `null` (shown as `[]`) if nothing remains.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 1000, val is 0 or 1.""", pruneTree, c814)

# ---------------- 1080 ----------------
def sufficientSubset(root, limit):
    def f(n, s):
        s += n.val
        if not n.left and not n.right: return None if s < limit else n
        if n.left: n.left = f(n.left, s)
        if n.right: n.right = f(n.right, s)
        return n if (n.left or n.right) else None
    t = troot(root); return tlist(f(t, 0))
def suff_b(root, limit):
    def down(t):
        if t[1] is None and t[2] is None: return t[0]
        return t[0] + max(down(c) for c in (t[1], t[2]) if c)
    def f(t, pre):
        if t is None or pre + down(t) < limit: return None
        return [t[0], f(t[1], pre + t[0]), f(t[2], pre + t[0])]
    return ntl(f(build(root), 0))
def g1080(n, hi):
    a = rtree(n, -hi, hi); return [a, ri(-2 * hi, 3 * hi)]
check(sufficientSubset, suff_b, lambda: g1080(ri(1, 14), 5), 400)
c1080 = [[[1, 2, 3, 4, -99, -99, 7, 8, 9, -99, -99, 12, 13, -99, 14], 1], [[5, 4, 8, 11, None, 17, 4, 7, 1, None, None, 5, 3], 22], [[1, 2, -3, -5, None, 4], -1], [[5], 6], [[5], 5]]
c1080 += [g1080(ri(10, 200), 100) for _ in range(4)] + [[rtree(1500, -10**5, 10**5), ri(-10**5, 10**5)]]
P(1080, "sufficientSubset", [["root", "TreeNode"], ["limit", "number"]], "TreeNode",
"""A node of a binary tree is insufficient if every root-to-leaf path that passes through it has a sum of values strictly less than `limit`. Delete all insufficient nodes at the same time (each together with its subtree) and return the root of the resulting tree, or `null` (shown as `[]`) if the root itself is deleted. A leaf is a node with no children in the original tree.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 1500, −10⁵ ≤ val ≤ 10⁵, −10⁵ ≤ limit ≤ 10⁵.""", sufficientSubset, c1080)

# ---------------- 1110 ----------------
def delNodes(root, to_delete):
    dl = set(to_delete); res = []
    def f(n, isroot):
        if not n: return None
        gone = n.val in dl
        if isroot and not gone: res.append(n)
        n.left = f(n.left, gone); n.right = f(n.right, gone)
        return None if gone else n
    f(troot(root), True)
    return [tlist(r) for r in res]
def del_b(root, to_delete):
    dl = set(to_delete); t = build(root); out = []
    def keep(x): return None if x is None or x[0] in dl else [x[0], keep(x[1]), keep(x[2])]
    def walk(x, parent_gone):
        if x is None: return
        if x[0] not in dl and parent_gone: out.append(ntl(keep(x)))
        walk(x[1], x[0] in dl); walk(x[2], x[0] in dl)
    walk(t, True); return sorted(out, key=json.dumps)
def g1110(n):
    a = dtree(n, 1, n + 5); vs = [v for v in a if v is not None]
    return [a, R.sample(vs, ri(1, len(vs)))]
check(lambda *x: sorted(delNodes(*x), key=json.dumps), del_b, lambda: g1110(ri(1, 14)))
c1110 = [[[1, 2, 3, 4, 5, 6, 7], [3, 5]], [[1, 2, 4, None, 3], [3]], [[1], [1]], [[1, 2, 3], [1]], [[1, 2, None, 3], [2, 1]]]
c1110 += [g1110(ri(10, 100)) for _ in range(3)] + [[a, R.sample([v for v in a if v is not None], 60)] for a in [dtree(1000, 1, 1000)]]
P(1110, "delNodes", [["root", "TreeNode"], ["to_delete", "number[]"]], "number[][]",
"""All values in the binary tree are distinct. Delete every node whose value is in `to_delete`. The nodes that remain split into a forest of separate trees.

Return the forest as a list of trees, each written as its LeetCode level-order list (with `null` for gaps and no trailing `null`s). The trees may be listed in any order.

Trees are given to your function as `TreeNode` objects with `val`, `left` and `right`; test inputs are shown in level order. Your answer is a plain list of lists, not `TreeNode` objects.

Constraints: 1 ≤ nodes ≤ 1000, 1 ≤ val ≤ 1000, values are distinct, 1 ≤ to_delete.length ≤ nodes, to_delete holds distinct values from the tree.""", delNodes, c1110, cmp="sorted")

# ---------------- 1325 ----------------
def removeLeafNodes(root, target):
    def f(n):
        if not n: return None
        n.left = f(n.left); n.right = f(n.right)
        return None if (not n.left and not n.right and n.val == target) else n
    return tlist(f(troot(root)))
def rml_b(root, target):
    t = build(root)
    def step(x):
        if x is None: return None, False
        if x[1] is None and x[2] is None and x[0] == target: return None, True
        l, a = step(x[1]); r, b = step(x[2]); return [x[0], l, r], a or b
    ch = True
    while ch and t is not None: t, ch = step(t)
    return ntl(t)
check(removeLeafNodes, rml_b, lambda: [rtree(ri(1, 15), 1, 3), ri(1, 3)], 400)
c1325 = [[[1, 2, 3, 2, None, 2, 4], 2], [[1, 3, 3, 3, 2], 3], [[1, 1, 1], 1], [[2], 3], [[1, 2, None, 2, None, 2], 2]]
c1325 += [[rtree(ri(10, 200), 1, 3), ri(1, 3)] for _ in range(3)] + [[rtree(1000, 1, 2), 1]]
P(1325, "removeLeafNodes", [["root", "TreeNode"], ["target", "number"]], "TreeNode",
"""Delete every leaf whose value is `target`. Deleting leaves can turn their parents into leaves; if such a new leaf also has value `target`, delete it too, and keep going until no leaf has value `target`. Return the root, or `null` (shown as `[]`) if the whole tree is deleted.

""" + TXT + """

Constraints: 1 ≤ nodes ≤ 1000, 1 ≤ val, target ≤ 4.""", removeLeafNodes, c1325)

# ---------------- 1516 ----------------
def moveSubTree(children, p, q):
    ch = [list(c) for c in children]; n = len(ch); par = [-1] * n
    for i in range(n):
        for c in ch[i]: par[c] = i
    if par[p] == q: return ch
    x = q
    while x != -1 and x != p: x = par[x]
    if x == -1:
        ch[par[p]].remove(p); ch[q].append(p)
    else:
        ch[par[q]].remove(q)
        if par[p] != -1:
            k = ch[par[p]].index(p); ch[par[p]][k] = q
        ch[q].append(p)
    return ch
def move_b(children, p, q):
    class N:
        def __init__(s, i): s.i = i; s.kids = []; s.up = None
    ns = [N(i) for i in range(len(children))]
    for i, c in enumerate(children):
        for j in c: ns[i].kids.append(ns[j]); ns[j].up = ns[i]
    P_, Q = ns[p], ns[q]
    def sub(x):
        st = [x]; s = set()
        while st:
            y = st.pop(); s.add(y.i); st += y.kids
        return s
    if P_.up is not Q:
        if q in sub(P_):
            Q.up.kids = [k for k in Q.up.kids if k is not Q]
            if P_.up: P_.up.kids = [Q if k is P_ else k for k in P_.up.kids]
            Q.up = P_.up; Q.kids.append(P_); P_.up = Q
        else:
            P_.up.kids = [k for k in P_.up.kids if k is not P_]; Q.kids.append(P_); P_.up = Q
    return [[k.i for k in x.kids] for x in ns]
def gnary(n):
    ch = [[] for _ in range(n)]
    for i in range(1, n): ch[ri(max(0, i - 6) if R.random() < .5 else 0, i - 1)].append(i)
    p, q = R.sample(range(n), 2)
    return [ch, p, q]
check(moveSubTree, move_b, lambda: gnary(ri(2, 9)), 600)
assert moveSubTree([[1, 2], [3], [], []], 0, 3) == [[1, 2], [], [], [0]]
assert moveSubTree([[1, 2], [3], [], []], 3, 2) == [[1, 2], [], [3], []]
assert moveSubTree([[1, 2], [3], [], []], 1, 0) == [[1, 2], [3], [], []]
assert moveSubTree([[1, 2], [3, 4], [], [], []], 1, 3) == [[3, 2], [4], [], [1], []]
c1516 = [[[[1, 2], [3, 4], [5], [], [], []], 1, 2], [[[1, 2], [3, 4], [], [], []], 1, 3], [[[1, 2], [3], [], []], 3, 0],
         [[[1, 2], [3], [], []], 1, 0], [[[1], [2], []], 0, 2], [[[1], []], 1, 0]]
c1516 += [gnary(ri(10, 100)) for _ in range(3)] + [gnary(1000)]
P(1516, "moveSubTree", [["children", "number[][]"], ["p", "number"], ["q", "number"]], "number[][]",
"""An N-ary tree has nodes numbered `0` to `n − 1`; `children[i]` lists node `i`'s children in order, and node 0 is the root. You are given two different nodes `p` and `q`. Move the subtree of `p` (`p` with all its descendants) so that `p` becomes the last child of `q`:

- If `p` is already a child of `q`, change nothing.
- If `q` is not inside `p`'s subtree, detach `p` from its parent and append it to the end of `q`'s children.
- If `q` is inside `p`'s subtree, the tree would become disconnected, so instead: detach `q` from its parent (`q` keeps its own children); put `q` in the exact place `p` had in its parent's child list (if `p` was the root, `q` becomes the new root); then append `p` to the end of `q`'s children.

Return the resulting tree as a list where entry `i` is node `i`'s children in order (the root is the node that is nobody's child).

Constraints: 2 ≤ n ≤ 1000, `children` describes a valid tree rooted at 0, 0 ≤ p, q < n, p ≠ q.""", moveSubTree, c1516)

# ---------------- 1660 ----------------
def correctBinaryTree(root):
    t = troot(root); level = [(t, None, 0)]
    while level:
        seen = set()
        for n, par, side in reversed(level):
            if n.right and n.right.val in seen:
                if side == 0: par.left = None
                else: par.right = None
                return tlist(t)
            seen.add(n.val)
        level = [(c, n, s) for n, _, _ in level for c, s in ((n.left, 0), (n.right, 1)) if c]
    return tlist(t)
def correct_b(root):
    t = build(root); depth = {}
    def walk(x, d):
        if x: depth.setdefault(x[0], []).append(d); walk(x[1], d + 1); walk(x[2], d + 1)
    walk(t, 0)
    def f(x, d):
        if x is None: return None
        if x[2] is not None and d in depth[x[2][0]] and x[2][1] is None and x[2][2] is None: return None
        return [x[0], f(x[1], d + 1), f(x[2], d + 1)]
    return ntl(f(t, 0))
def g1660(n, lo, hi):
    while True:
        t = troot(dtree(n, lo, hi)); levels = []; lv = [t]
        while lv: levels.append(lv); lv = [c for x in lv for c in (x.left, x.right) if c]
        opts = [(i, j, L) for L in levels for i in range(len(L)) for j in range(i + 1, len(L)) if L[i].right is None]
        if opts:
            i, j, L = R.choice(opts); L[i].right = TreeNode(L[j].val); return [tlist(t)]
check(correctBinaryTree, correct_b, lambda: g1660(ri(3, 15), 1, 30), 400)
c1660 = [[[1, 2, 3, None, 3]], [[8, 3, 1, 7, None, 9, 4, 2, 9]], [[5, 1, 2, None, 2]]]
c1660 += [g1660(ri(5, 100), -10**9, 10**9) for _ in range(4)] + [g1660(1000, -10**9, 10**9)]
P(1660, "correctBinaryTree", [["root", "TreeNode"]], "TreeNode",
"""A binary tree has exactly one defective node `X`. In the intended tree `X` has no right child, but by mistake its right pointer leads to another node `Y` that is on the same depth as `X` and to the right of `X`. Here the mistaken pointer is shown as a right child of `X` that is a leaf carrying `Y`'s value; apart from that leaf, all values in the tree are distinct.

Fix the tree by removing `X` together with everything below it (its left subtree and the mistaken right child), and return the root.

""" + TXT + """

Constraints: 4 ≤ nodes ≤ 1001, −10⁹ ≤ val ≤ 10⁹, the input has exactly one defective node as described.""", correctBinaryTree, c1660)

# ---------------- 1666 ----------------
def flipBinaryTree(root, leaf):
    t = troot(root); par = {t: None}; st = [t]; lf = None
    while st:
        n = st.pop()
        if n.val == leaf: lf = n
        for c in (n.left, n.right):
            if c: par[c] = n; st.append(c)
    cur, newpar = lf, None
    while True:
        old = par[cur]
        if cur.left is newpar and newpar is not None: cur.left = None
        if cur.right is newpar and newpar is not None: cur.right = None
        if cur is t: break
        if cur.left: cur.right = cur.left
        cur.left = old; newpar = cur; cur = old
    return tlist(lf)
def flip_b(root, leaf):
    t = build(root)
    def path(x):
        if x is None: return None
        if x[0] == leaf: return [x]
        for c in (x[1], x[2]):
            p = path(c)
            if p: return p + [x]
        return None
    ps = path(t); k = len(ps) - 1
    def new(i):
        x = ps[i]
        if i == k:
            return [x[0], None if x[1] is ps[i - 1] else x[1], None if x[2] is ps[i - 1] else x[2]]
        other = None
        if i > 0: other = x[2] if x[1] is ps[i - 1] else x[1]
        return [x[0], new(i + 1), other]
    return ntl(new(0) if k > 0 else t)
def g1666(n, hi):
    a = dtree(n, 0, hi); t = build(a); leaves = []
    def go(x):
        if x:
            if x[1] is None and x[2] is None: leaves.append(x[0])
            go(x[1]); go(x[2])
    go(t); return [a, R.choice(leaves)]
check(flipBinaryTree, flip_b, lambda: g1666(ri(2, 15), 30), 400)
assert flipBinaryTree([1, 2, 3], 2) == [2, 1, None, None, 3]
assert flipBinaryTree([1, 2, None, 3, 4], 4) == [4, 2, None, 1, 3]
c1666 = [[[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 7], [[1, 2, 3], 2], [[1, 2, None, 3, 4], 4], [[3, 5, 1, 6, 2, 0, 8, None, None, 7, 4], 0], [[1, None, 2, None, 3], 3]]
c1666 += [g1666(ri(10, 100), 10**9) for _ in range(3)] + [g1666(1000, 10**9)]
P(1666, "flipBinaryTree", [["root", "TreeNode"], ["leaf", "number"]], "TreeNode",
"""Re-root a binary tree at the leaf whose value is `leaf` (all values are distinct). Walk from that leaf up to the root, and for every node `cur` on the way except the root:

1. if `cur` has a left child, that child becomes `cur`'s right child;
2. `cur`'s old parent becomes `cur`'s left child.

Each parent stops pointing to the child it had on this path (so before step 1, the pointer from `cur` to the node below it on the path is cleared, and the old root only loses the pointer to its path child). Return the new root, which is the leaf.

""" + TXT + """

Constraints: 2 ≤ nodes ≤ 1000, 0 ≤ val ≤ 10⁹, values are distinct, `leaf` is the value of a leaf.""", flipBinaryTree, c1666)

# ---------------- 100 ----------------
def isSameTree(p, q):
    def f(a, b):
        if not a or not b: return a is b
        return a.val == b.val and f(a.left, b.left) and f(a.right, b.right)
    return f(troot(p), troot(q))
def same_b(p, q): return tlist(troot(p)) == tlist(troot(q))
def g100(n, hi):
    a = rtree(n, -hi, hi) if n else []; b = list(a); r = R.random()
    if b and r < .3: i = R.choice([i for i, v in enumerate(b) if v is not None]); b[i] += 1
    elif b and r < .45: b = [b[0], None] + b[1:]
    elif r < .55: b = rtree(n, -hi, hi) if n else []
    while b and b[-1] is None: b.pop()
    return [a, b]
check(isSameTree, same_b, lambda: g100(ri(0, 8), 2))
c100 = [[[1, 2, 3], [1, 2, 3]], [[1, 2], [1, None, 2]], [[1, 2, 1], [1, 1, 2]], [[], []], [[0], []]]
c100 += [g100(ri(10, 100), 10**4) for _ in range(5)] + [[a, list(a)] for a in [rtree(1000, -10**4, 10**4)]]
P(100, "isSameTree", [["p", "TreeNode"], ["q", "TreeNode"]], "boolean",
"""Return whether two binary trees are identical: the same shape, with equal values in matching positions.

Trees are given to your function as `TreeNode` objects with `val`, `left` and `right`. Test inputs are shown in level order.

Constraints: 0 ≤ nodes in each tree ≤ 1000, −10⁴ ≤ val ≤ 10⁴.""", isSameTree, c100)

# ---------------- 101 ----------------
def isSymmetric(root):
    q = deque([(troot(root),) * 2])
    while q:
        a, b = q.popleft()
        if not a and not b: continue
        if not a or not b or a.val != b.val: return False
        q.append((a.left, b.right)); q.append((a.right, b.left))
    return True
def sym_b(root):
    def m(t): return None if t is None else [t[0], m(t[2]), m(t[1])]
    t = build(root); return m(t) == t
def mirror_tree(h, hi, p=.85):
    def half(d):
        if d == 0 or R.random() > p: return None
        return [ri(1, hi), half(d - 1), half(d - 1)]
    def m(t): return None if t is None else [t[0], m(t[2]), m(t[1])]
    l = half(h); return ntl([ri(1, hi), l, m(l)])
def g101():
    a = mirror_tree(ri(1, 4), 3)
    if R.random() < .4 and len(a) > 1:
        i = R.choice([i for i, v in enumerate(a) if v is not None]); a[i] = a[i] % 3 + 1
    return [a]
check(isSymmetric, sym_b, g101)
c101 = [[[1, 2, 2, 3, 4, 4, 3]], [[1, 2, 2, None, 3, None, 3]], [[1]], [[1, 2]], [[1, 2, 2, 2, None, 2]]]
big = mirror_tree(9, 100, .93); bad = list(big); bad[len(bad) // 2 + 1] = bad[len(bad) // 2 + 1] if bad[len(bad) // 2 + 1] is None else bad[len(bad) // 2 + 1] + 1000
c101 += [[mirror_tree(ri(3, 6), 100)] for _ in range(2)] + [[rtree(ri(10, 50), 1, 2)] for _ in range(2)] + [[big], [bad]]
P(101, "isSymmetric", [["root", "TreeNode"]], "boolean",
"""Return whether a binary tree is a mirror image of itself around its center (its left subtree is the mirror of its right subtree).

Trees are given to your function as `TreeNode` objects with `val`, `left` and `right`. Test inputs are shown in level order.

Constraints: 1 ≤ nodes ≤ 800, 1 ≤ val ≤ 1100.""", isSymmetric, c101)

dump(__file__)

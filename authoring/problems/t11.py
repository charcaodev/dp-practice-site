from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

def dtree(n, lo=1, hi=None):
    """random level-order tree with n distinct values"""
    if n == 0: return []
    a = rtree(n, 0, 0); k = sum(v is not None for v in a)
    vals = iter(R.sample(range(lo, (hi if hi is not None else lo + 3 * k + 10) + 1), k))
    return [None if v is None else next(vals) for v in a]

def nodes_of(root):
    out, st = [], [root] if root else []
    while st:
        n = st.pop(); out.append(n)
        if n.right: st.append(n.right)
        if n.left: st.append(n.left)
    return out

def chain(n, side, lo=0, hi=9):
    root = cur = TreeNode(ri(lo, hi))
    for _ in range(n - 1):
        nd = TreeNode(ri(lo, hi))
        if side == "L" or (side == "Z" and R.random() < .5): cur.left = nd
        else: cur.right = nd
        cur = nd
    return tlist(root)

# ---------------- 572 Subtree of Another Tree ----------------
def is_subtree(a, b):
    def same(x, y):
        if not x or not y: return x is y
        return x.val == y.val and same(x.left, y.left) and same(x.right, y.right)
    r, s = troot(a), troot(b)
    return any(same(n, s) for n in nodes_of(r))
def is_subtree_b(a, b):
    def key(n): return None if n is None else (n.val, key(n.left), key(n.right))
    kb = key(troot(b))
    return any(key(n) == kb for n in nodes_of(troot(a)))
def gen572():
    a = rtree(ri(1, 9), 0, 2)
    if R.random() < .5:
        b = tlist(R.choice(nodes_of(troot(a))))
    else:
        b = rtree(ri(1, 4), 0, 2)
    return [a, b]
check(is_subtree, is_subtree_b, gen572, 400)
def big572(hit):
    a = rtree(1500, 0, 1)
    if hit: b = tlist(R.choice([n for n in nodes_of(troot(a)) if len(tlist(n)) > 20] or nodes_of(troot(a))))
    else: b = rtree(60, 0, 1)
    return [a, b]
P(572, "isSubtree", [["root", "TreeNode"], ["subRoot", "TreeNode"]], "boolean",
f"""Return whether `root` contains a node whose subtree is identical to `subRoot`: the same shape and the same value at every position. A node's subtree is the node together with all of its descendants, so it must match all the way down to the leaves.

{TREE_NOTE}

Constraints: 1 ≤ nodes in root ≤ 2000, 1 ≤ nodes in subRoot ≤ 1000, −10⁴ ≤ val ≤ 10⁴.""", is_subtree,
 [[[3, 4, 5, 1, 2], [4, 1, 2]], [[3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2]], [[1, 1], [1]],
  [[1], [1]], [[1], [2]], [[1, 2, 3], [1, 2]], [[2, 2, 2, 2, None, 2], [2, 2]],
  [[-10000, 10000], [10000]]] + [gen572() for _ in range(4)] + [big572(True), big572(False)])

# ---------------- 652 Find Duplicate Subtrees ----------------
def dup_sub(a):
    ids, cnt, out = {}, Counter(), []
    def f(n):
        if not n: return 0
        k = (n.val, f(n.left), f(n.right))
        if k not in ids: ids[k] = len(ids) + 1
        i = ids[k]; cnt[i] += 1
        if cnt[i] == 2: out.append(tlist(n))
        return i
    f(troot(a))
    return sorted(out, key=json.dumps)
def dup_sub_b(a):
    seen = Counter(json.dumps(tlist(n)) for n in nodes_of(troot(a)))
    return sorted([json.loads(k) for k, c in seen.items() if c >= 2], key=json.dumps)
check(dup_sub, dup_sub_b, lambda: [rtree(ri(1, 12), 0, 2)], 400)
P(652, "findDuplicateSubtrees", [["root", "TreeNode"]], "number[][]",
f"""Two subtrees are duplicates if they have exactly the same shape and the same value at every position. Find every kind of subtree that occurs at least twice in the tree (a subtree is a node with all of its descendants).

Return one entry per kind, in any order. Write each entry as that subtree in level order, the same format used for the test inputs: values level by level, `null` for a missing child, with trailing `null`s removed. For example the subtree with root 2 and only a left child 4 is `[2, 4]`, and with only a right child 4 it is `[2, null, 4]`.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 2000, −200 ≤ val ≤ 200.""", dup_sub,
 [[[1, 2, 3, 4, None, 2, 4, None, None, 4]], [[2, 1, 1]], [[2, 2, 2, 3, None, 3, None]],
  [[5]], [[0, 0, 0, 0, 0, 0, 0]], [[1, 2, 3]], [[1, 1, None, 1, None, 1]]]
 + [[rtree(ri(5, 60), 0, 2)] for _ in range(4)] + [[rtree(2000, 0, 1)], [rtree(2000, -200, 200)]], cmp="sorted")

# ---------------- 872 Leaf-Similar Trees ----------------
def leaf_sim(a, b):
    def leaves(r):
        out, st = [], [r] if r else []
        while st:
            n = st.pop()
            if not n.left and not n.right: out.append(n.val)
            if n.right: st.append(n.right)
            if n.left: st.append(n.left)
        return out
    return leaves(troot(a)) == leaves(troot(b))
def leaf_sim_b(a, b):
    def lv(t):
        if t is None: return []
        if t[1] is None and t[2] is None: return [t[0]]
        return lv(t[1]) + lv(t[2])
    return lv(build(a)) == lv(build(b))
def gen872():
    a = rtree(ri(1, 8), 0, 2)
    if R.random() < .5:
        lv = []
        def g(t):
            if t is None: return
            if t[1] is None and t[2] is None: lv.append(t[0]); return
            g(t[1]); g(t[2])
        g(build(a))
        # build a different tree with the same leaves: a right spine with leaves hanging left
        root = cur = TreeNode(ri(0, 2))
        for i, v in enumerate(lv):
            if i == len(lv) - 1: cur.right = TreeNode(v)
            else:
                cur.left = TreeNode(v); cur.right = TreeNode(ri(0, 2)); cur = cur.right
        b = tlist(root)
        if len(lv) == 1: b = [ri(0, 2), lv[0]]
    else: b = rtree(ri(1, 8), 0, 2)
    return [a, b]
check(leaf_sim, leaf_sim_b, gen872, 400)
P(872, "leafSimilar", [["root1", "TreeNode"], ["root2", "TreeNode"]], "boolean",
f"""Reading the leaves of a binary tree from left to right gives its leaf sequence (a leaf is a node with no children). Return whether the two trees have the same leaf sequence.

{TREE_NOTE}

Constraints: 1 ≤ nodes in each tree ≤ 200, 0 ≤ val ≤ 200.""", leaf_sim,
 [[[3, 5, 1, 6, 2, 9, 8, None, None, 7, 4], [3, 5, 1, 6, 7, 4, 2, None, None, None, None, None, None, 9, 8]],
  [[1, 2, 3], [1, 3, 2]], [[4, 7, 9], [1, 7, None, 2, 9]],
  [[1], [1]], [[1], [2]], [[1, 2], [2, 2]], [[1, 2, 3], [5, 2, 3]]] + [gen872() for _ in range(5)] + [[rtree(200, 0, 200), rtree(200, 0, 200)]])

# ---------------- 951 Flip Equivalent Binary Trees ----------------
def flip_eq(a, b):
    def f(x, y):
        if not x or not y: return x is y
        if x.val != y.val: return False
        return (f(x.left, y.left) and f(x.right, y.right)) or (f(x.left, y.right) and f(x.right, y.left))
    return f(troot(a), troot(b))
def flip_eq_b(a, b):
    def canon(t):
        if t is None: return "#"
        c = sorted([canon(t[1]), canon(t[2])])
        return f"({t[0]},{c[0]},{c[1]})"
    return canon(build(a)) == canon(build(b))
def flipped(a, p=.5):
    r = troot(a)
    for n in nodes_of(r):
        if R.random() < p: n.left, n.right = n.right, n.left
    return tlist(r)
def gen951():
    a = dtree(ri(0, 9), 0, 12)
    b = flipped(a)
    if R.random() < .4 and b:
        if R.random() < .5:
            i = R.choice([i for i, v in enumerate(b) if v is not None]); b[i] = R.choice([x for x in range(0, 13) if x not in b])
        else: b = dtree(len([v for v in a if v is not None]), 0, 12)
    return [a, b]
check(flip_eq, flip_eq_b, gen951, 400)
a951 = dtree(100, 0, 99)
P(951, "flipEquiv", [["root1", "TreeNode"], ["root2", "TreeNode"]], "boolean",
f"""A flip picks a node and swaps its left and right subtrees. Two trees are flip equivalent if some sequence of flips (possibly none) turns the first into the second. Return whether `root1` and `root2` are flip equivalent.

Within each tree all values are distinct. Either tree may be empty.

{TREE_NOTE}

Constraints: 0 ≤ nodes in each tree ≤ 100, 0 ≤ val ≤ 99.""", flip_eq,
 [[[1, 2, 3, 4, 5, 6, None, None, None, 7, 8], [1, 3, 2, None, 6, 4, 5, None, None, None, None, 8, 7]],
  [[1, 2, 3], [1, 2, 4]], [[], []],
  [[], [1]], [[1], [1]], [[1, 2], [1, None, 2]], [[1, 2, 3, 4], [1, 3, 2, None, None, None, 4]]]
 + [gen951() for _ in range(4)] + [[a951, flipped(a951)], [a951, dtree(100, 0, 99)]])

# ---------------- 971 Flip Binary Tree To Match Preorder Traversal ----------------
def flip_voy(a, voyage):
    res, i = [], 0
    st = [troot(a)]
    while st:
        n = st.pop()
        if not n: continue
        if n.val != voyage[i]: return [-1]
        i += 1
        if n.left and n.right and n.left.val != voyage[i]:
            res.append(n.val); st += [n.left, n.right]
        else: st += [n.right, n.left]
    return sorted(res)
def flip_voy_b(a, voyage):
    r = troot(a); ns = [n for n in nodes_of(r) if n.left or n.right]
    def pre(n, F):
        if not n: return []
        l, rr = (n.right, n.left) if n.val in F else (n.left, n.right)
        return [n.val] + pre(l, F) + pre(rr, F)
    for k in range(len(ns) + 1):
        sols = [sorted(n.val for n in c) for c in combinations(ns, k) if pre(r, {n.val for n in c}) == voyage]
        if sols:
            # minimal answer: flips only at nodes with two children
            sols = [s for s in sols if all(x.left and x.right for x in ns if x.val in s)]
            assert len(sols) == 1
            return sols[0]
    return [-1]
def gen971():
    a = dtree(ri(1, 8), 1, 8)
    def pre(n):
        return [] if not n else [n.val] + pre(n.left) + pre(n.right)
    v = pre(troot(flipped(a)))
    if R.random() < .3: R.shuffle(v)
    return [a, v]
check(flip_voy, flip_voy_b, gen971, 400)
def big971(bad):
    a = dtree(100, 1, 100)
    def pre(n): return [] if not n else [n.val] + pre(n.left) + pre(n.right)
    v = pre(troot(flipped(a)))
    if bad: i, j = R.sample(range(1, 100), 2); v[i], v[j] = v[j], v[i]
    return [a, v]
P(971, "flipMatchVoyage", [["root", "TreeNode"], ["voyage", "number[]"]], "number[]",
f"""A tree has `n` nodes with the distinct values 1 to `n`, and `voyage` is a permutation of those values. Flipping a node swaps its left and right children. You want the preorder traversal of the tree (node, then left subtree, then right subtree) to equal `voyage`, using as few flips as possible.

Return the values of the flipped nodes in any order (an empty list if no flips are needed), or `[-1]` if no set of flips works. With the fewest flips, the set of flipped nodes is unique.

{TREE_NOTE}

Constraints: 1 ≤ n ≤ 100, voyage.length = n, values 1..n are distinct.""", flip_voy,
 [[[1, 2], [2, 1]], [[1, 2, 3], [1, 3, 2]], [[1, 2, 3], [1, 2, 3]],
  [[1], [1]], [[1, None, 2], [1, 2]], [[1, 2, 3, 4, 5], [1, 3, 2, 5, 4]], [[1, 2, 3, 4, 5], [1, 2, 3, 4, 5][::-1]]]
 + [gen971() for _ in range(4)] + [big971(False), big971(True)], cmp="sorted")

# ---------------- 1612 Check If Two Expression Trees are Equivalent ----------------
def expr_eq(a, b):
    def leaves(r): return Counter(n.val for n in nodes_of(r) if n.val != "+")
    return leaves(troot(a)) == leaves(troot(b))
def expr_eq_b(a, b):
    def ev(t, env):
        if t[0] == "+": return ev(t[1], env) + ev(t[2], env)
        return env[t[0]]
    for _ in range(6):
        env = {c: R.randint(-10**9, 10**9) for c in "abcdefghijklmnopqrstuvwxyz"}
        if ev(build(a), env) != ev(build(b), env): return False
    return True
def rexpr(k, abc="abc"):
    """random full expression tree with k leaves"""
    leaves = [TreeNode(R.choice(abc)) for _ in range(k)]
    while len(leaves) > 1:
        i = ri(0, len(leaves) - 2)
        leaves[i:i + 2] = [TreeNode("+", leaves[i], leaves[i + 1])]
    return leaves[0]
def same_leaves(a):
    vs = [x for x in a if x is not None and x != "+"]; R.shuffle(vs)
    leaves = [TreeNode(v) for v in vs]
    while len(leaves) > 1:
        i = ri(0, len(leaves) - 2)
        leaves[i:i + 2] = [TreeNode("+", leaves[i], leaves[i + 1])]
    return tlist(leaves[0])
def gen1612():
    a = tlist(rexpr(ri(1, 6)))
    b = same_leaves(a) if R.random() < .5 else tlist(rexpr(ri(1, 6)))
    return [a, b]
check(expr_eq, expr_eq_b, gen1612, 400)
def theight(a):
    def h(t): return 0 if t is None else 1 + max(h(t[1]), h(t[2]))
    return h(build(a))
def near1612(a):
    a = a[:]; i = max(i for i, v in enumerate(a) if v not in (None, "+"))
    a[i] = "b" if a[i] != "b" else "c"; return a
b1612 = tlist(rexpr(250, "abcdefghijklmnopqrstuvwxyz"))
c1612 = [tlist(rexpr(150, "abcdefghijklmnopqrstuvwxyz")) for _ in range(2)]
assert theight(b1612) <= 1000 and theight(same_leaves(b1612)) <= 1000 and all(theight(c) <= 1000 for c in c1612)
P(1612, "checkEquivalence", [["root1", "TreeNode"], ["root2", "TreeNode"]], "boolean",
f"""An expression tree is a binary tree in which every node has either zero or two children. Each internal node holds the string `"+"`; each leaf holds a variable, a single lowercase letter. The tree's value is the sum it describes: a leaf's value is its variable, and a `"+"` node adds the values of its two children.

Return whether the two expression trees are equivalent, meaning they give the same result for every possible assignment of numbers to the variables.

Trees are given as `TreeNode` objects whose `val` is a string. Test inputs are shown in level order.

Constraints: 1 ≤ nodes in each tree ≤ 499, the node count is odd, every tree is a valid expression tree.""", expr_eq,
 [[["x"], ["x"]], [["+", "a", "+", None, None, "b", "c"], ["+", "+", "a", "b", "c"]], [["+", "a", "b"], ["+", "a", "a"]],
  [["a"], ["b"]], [["+", "a", "a"], ["+", "+", "a", "a", "a"]], [["+", "+", "b", "a", "b"], ["+", "b", "+", None, None, "b", "a"]]]
 + [gen1612() for _ in range(4)] + [[b1612, same_leaves(b1612)], [b1612, near1612(same_leaves(b1612))]]
 + [c1612])

# ---------------- 297 Serialize and Deserialize Binary Tree ----------------
def pre_str(a):
    out = []
    def f(n):
        if not n: out.append("#"); return
        out.append(str(n.val)); f(n.left); f(n.right)
    f(troot(a)); return ",".join(out)
def deser297(data):
    toks = data.split(","); root = None
    if toks[0] == "#": return tlist(None)
    root = TreeNode(int(toks[0])); st = [[root, 0]]  # 0: next goes left, 1: right
    for t in toks[1:]:
        nd = None if t == "#" else TreeNode(int(t))
        while st and st[-1][1] == 2: st.pop()
        top = st[-1]
        if top[1] == 0: top[0].left = nd
        else: top[0].right = nd
        top[1] += 1
        if nd: st.append([nd, 0])
    return tlist(root)
for _ in range(400):
    a = rtree(ri(1, 12), -5, 5) if R.random() < .95 else []
    assert deser297(pre_str(a)) == a
assert deser297("1,2,#,#,3,4,#,#,5,#,#") == [1, 2, 3, None, None, 4, 5]
assert deser297("#") == []
P(297, "deserialize", [["data", "string"]], "TreeNode",
"""LeetCode's version asks you to design your own encoding of a binary tree and both directions of it. Here the encoding is fixed and you write only the decoder.

The encoding is a preorder walk: write the node's value, then encode its left subtree, then its right subtree, and write `#` for every missing child (an empty tree is just `#`). Tokens are joined by commas, with no spaces. For example the tree with root 1, left child 2 and right child 3, where 3 has children 4 and 5, is `"1,2,#,#,3,4,#,#,5,#,#"`.

Rebuild the tree from `data` and return its root (`null` for the empty tree). Return a `TreeNode` built from `TreeNode(val, left, right)`.

Constraints: 0 ≤ nodes ≤ 2000, −1000 ≤ val ≤ 1000, `data` is a valid encoding.""", deser297,
 [["1,2,#,#,3,4,#,#,5,#,#"], ["#"], ["-7,#,8,9,#,#,#"], ["0,#,#"], ["1,1,1,#,#,#,1,#,#"]]
 + [[pre_str(rtree(ri(1, 40), -1000, 1000))] for _ in range(4)] + [[pre_str(rtree(1800, -1000, 1000))], [pre_str(chain(500, "Z", -1000, 1000))]])

# ---------------- 449 Serialize and Deserialize BST ----------------
def deser449(data):
    if not data: return []
    vals = list(map(int, data.split(","))); i = [0]
    def f(lo, hi):
        if i[0] == len(vals) or not lo < vals[i[0]] < hi: return None
        n = TreeNode(vals[i[0]]); i[0] += 1
        n.left = f(lo, n.val); n.right = f(n.val, hi); return n
    return tlist(f(-inf, inf))
inf = float("inf")
def bst_pre(a):
    out = []
    def f(n):
        if n: out.append(str(n.val)); f(n.left); f(n.right)
    f(troot(a)); return ",".join(out)
def deser449_b(data):
    root = None
    def ins(t, v):
        if t is None: return TreeNode(v)
        if v < t.val: t.left = ins(t.left, v)
        else: t.right = ins(t.right, v)
        return t
    for v in (map(int, data.split(",")) if data else []): root = ins(root, v)
    return tlist(root)
check(deser449, deser449_b, lambda: [bst_pre(rbst(ri(0, 12), 0, 20))], 400)
for _ in range(100):
    a = rbst(ri(1, 30), 0, 100); assert deser449(bst_pre(a)) == a
def sorted_bst(n):
    root = cur = TreeNode(0)
    for v in range(1, n): cur.right = TreeNode(v); cur = cur.right
    return tlist(root)
P(449, "deserialize", [["data", "string"]], "TreeNode",
"""LeetCode's version asks you to design a compact encoding of a binary search tree and both directions of it. Here the encoding is fixed and you write only the decoder.

A binary search tree with distinct values is encoded as its preorder traversal (node, then left subtree, then right subtree), values joined by commas with no spaces, and no markers for missing children. The empty tree is the empty string. This is enough to identify the tree, because the BST ordering decides where each value goes.

Rebuild the tree from `data` and return its root (`null` for the empty tree), as a `TreeNode` built from `TreeNode(val, left, right)`. Aim for linear time.

Constraints: 0 ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁴, values are distinct, `data` is the preorder of a valid BST.""", deser449,
 [["2,1,3"], [""], ["8,5,1,7,10,12"], ["4"], ["1,2,3,4,5"], ["5,4,3,2,1"]]
 + [[bst_pre(rbst(ri(5, 60), 0, 10000))] for _ in range(4)] + [[bst_pre(rbst(1500, 0, 10000))], [bst_pre(sorted_bst(500))]])

# ---------------- 428 Serialize and Deserialize N-ary Tree ----------------
def nary_level(vals, ch):
    """N-ary tree (vals, children lists, root 0) -> LeetCode N-ary level order"""
    if not vals: return []
    out, q = [vals[0], None], deque([0])
    while q:
        u = q.popleft()
        for c in ch[u]: out.append(vals[c]); q.append(c)
        out.append(None)
    while out and out[-1] is None: out.pop()
    return out
def nary_str(vals, ch):
    def f(u):
        s = str(vals[u])
        return s + ("[" + " ".join(f(c) for c in ch[u]) + "]" if ch[u] else "")
    return f(0) if vals else ""
def rnary(n, lo=0, hi=99, deep=False):
    vals = arr(n, lo, hi); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[(i - 1 if deep and R.random() < .9 else ri(max(0, i - 6) if deep else 0, i - 1))].append(i)
    return vals, ch
def deser428(data):
    if not data: return []
    vals, ch, st, num, last = [], [], [], "", None
    def flush():
        nonlocal num, last
        if num:
            vals.append(int(num)); ch.append([]); i = len(vals) - 1
            if st: ch[st[-1]].append(i)
            last = i; num = ""
    for c in data:
        if c == "[": flush(); st.append(last)
        elif c == "]": flush(); st.pop()
        elif c == " ": flush()
        else: num += c
    flush()
    return nary_level(vals, ch)
def deser428_b(data):
    if not data: return []
    toks = re.findall(r"-?\d+|\[|\]", data); i = 0
    def node():  # returns (val, [children])
        nonlocal i
        v = int(toks[i]); i += 1; kids = []
        if i < len(toks) and toks[i] == "[":
            i += 1
            while toks[i] != "]": kids.append(node())
            i += 1
        return (v, kids)
    root = node(); out, q = [root[0], None], deque([root])
    while q:
        v, kids = q.popleft()
        out += [k[0] for k in kids] + [None]; q.extend(kids)
    while out[-1] is None: out.pop()
    return out
def gen428():
    v, c = rnary(ri(0, 10), 0, 20); return [nary_str(v, c)]
check(deser428, deser428_b, gen428, 400)
for _ in range(100):
    v, c = rnary(ri(1, 15)); assert deser428(nary_str(v, c)) == nary_level(v, c)
assert deser428("1[3[5 6] 2 4]") == [1, None, 3, 2, 4, None, 5, 6]
P(428, "deserialize", [["data", "string"]], "number[]",
"""LeetCode's version asks you to design your own encoding of an N-ary tree (each node may have any number of ordered children) and both directions of it. Here the encoding is fixed and you write only the decoder.

A node is written as its value; if it has children, the value is followed by `[`, the encodings of its children in order separated by single spaces, and `]`. The empty tree is the empty string. For example `"1[3[5 6] 2 4]"` is a root 1 with children 3, 2 and 4, where 3 has children 5 and 6.

Decode `data` and return the tree in N-ary level order: the root's value, then `null`, then for each node in breadth-first order its children's values followed by a `null` separator, with trailing `null`s removed. The example above becomes `[1, null, 3, 2, 4, null, 5, 6]`; the empty tree becomes `[]`.

Constraints: 0 ≤ nodes ≤ 1500, 0 ≤ val ≤ 10⁴, the depth is at most 1000, `data` is a valid encoding.""", deser428,
 [["1[3[5 6] 2 4]"], [""], ["7[8[9[10]]]"], ["42"], ["0[0 0 0 0]"]]
 + [[nary_str(*rnary(ri(5, 60), 0, 10000))] for _ in range(4)] + [[nary_str(*rnary(1500, 0, 10000))], [nary_str(*rnary(600, 0, 10000, True))]])

# ---------------- 431 Encode N-ary Tree to Binary Tree ----------------
def enc431(level):
    if not level: return []
    root = TreeNode(level[0]); q = deque([root]); i = 2
    while q and i <= len(level):
        u = q.popleft(); prev = None
        while i < len(level) and level[i] is not None:
            nd = TreeNode(level[i]); q.append(nd)
            if prev: prev.right = nd
            else: u.left = nd
            prev = nd; i += 1
        i += 1
    return tlist(root)
def enc431_b(vals, ch):
    def f(u, sibs):  # u = index into sibs list
        if u >= len(sibs): return None
        x = sibs[u]
        return TreeNode(vals[x], f(0, ch[x]), f(u + 1, sibs))
    return tlist(f(0, [0])) if vals else []
for _ in range(400):
    v, c = rnary(ri(0, 12), 0, 20)
    assert enc431(nary_level(v, c)) == enc431_b(v, c)
assert enc431([1, None, 3, 2, 4, None, 5, 6]) == [1, 3, None, 5, 2, None, 6, None, 4]
def big431(n, deep=False):
    v, c = rnary(n, 0, 10000, deep); return [nary_level(v, c)]
P(431, "encode", [["root", "number[]"]], "TreeNode",
"""LeetCode's version asks you to invent a way to encode an N-ary tree (each node has any number of ordered children) as a binary tree and to decode it back. Here the encoding is fixed and you write only the encoder.

Use the left-child, right-sibling rule: in the binary tree, a node's left child is its first child in the N-ary tree, and its right child is its next sibling (the child that follows it in its parent's list). The root has no siblings, so its right child is empty.

The N-ary tree `root` is given in N-ary level order: the root's value, then `null`, then for each node in breadth-first order its children's values followed by a `null` separator, with trailing `null`s removed (`[]` is the empty tree). For example `[1, null, 3, 2, 4, null, 5, 6]` is a root 1 with children 3, 2, 4, where 3 has children 5 and 6. Return the root of the binary tree (`null` for the empty tree), as a `TreeNode` built from `TreeNode(val, left, right)`.

Constraints: 0 ≤ nodes ≤ 1000, 0 ≤ val ≤ 10⁴, the encoded binary tree has height at most 1000.""", enc431,
 [[[1, None, 3, 2, 4, None, 5, 6]], [[]], [[1, None, 2, None, 3]], [[9]], [[1, None, 2, 3, 4, 5]]]
 + [big431(ri(5, 60)) for _ in range(4)] + [big431(400), big431(900, True)])

# ---------------- 331 Verify Preorder Serialization ----------------
def valid_ser(s):
    slots = 1
    for t in s.split(","):
        if slots == 0: return False
        slots += -1 if t == "#" else 1
    return slots == 0
def valid_ser_b(s):
    toks = s.split(","); i = 0
    def f():
        nonlocal i
        if i >= len(toks): return False
        t = toks[i]; i += 1
        return True if t == "#" else f() and f()
    return f() and i == len(toks)
def gen331():
    if R.random() < .5:
        s = pre_str(rtree(ri(1, 8), 0, 20) if R.random() < .9 else [])
        t = s.split(",")
        if R.random() < .5 and len(t) > 1:
            op = ri(0, 2)
            if op == 0: t.pop(ri(0, len(t) - 1))
            elif op == 1: t.insert(ri(0, len(t)), R.choice(["#", "5"]))
            else: R.shuffle(t)
        return [",".join(t)]
    return [",".join(R.choice(["#", "#", str(ri(0, 99))]) for _ in range(ri(1, 9)))]
check(valid_ser, valid_ser_b, gen331, 600)
big = pre_str(rtree(2000, 0, 100))
P(331, "isValidSerialization", [["preorder", "string"]], "boolean",
"""A binary tree can be written as a preorder walk: write the node's value, then the left subtree, then the right subtree, and write `#` for every missing child. Tokens are separated by commas. For example `"9,3,4,#,#,1,#,#,2,#,6,#,#"` describes a valid tree, and `"#"` is the empty tree.

Given a comma-separated string of tokens, each either `#` or a non-negative integer, return whether it is the preorder encoding of some binary tree. Do not build the tree.

Constraints: 1 ≤ preorder.length ≤ 2·10⁴, tokens are `#` or integers from 0 to 100.""", valid_ser,
 [["9,3,4,#,#,1,#,#,2,#,6,#,#"], ["1,#"], ["9,#,#,1"],
  ["#"], ["#,#"], ["1,#,#"], ["1,#,#,#"], ["7,2,#,2,#,#,#"]] + [gen331() for _ in range(5)] + [[big], [big[:-2]], [big + ",#"]])

# ---------------- 606 Construct String from Binary Tree ----------------
def tree2str(a):
    def f(n):
        if not n: return ""
        s = str(n.val)
        if n.left or n.right: s += "(" + f(n.left) + ")"
        if n.right: s += "(" + f(n.right) + ")"
        return s
    return f(troot(a))
def tree2str_b(a):
    def full(t): return "" if t is None else f"{t[0]}({full(t[1])})({full(t[2])})"
    s = full(build(a))
    while "()()" in s or ")()" in s:
        s = s.replace("()()", "").replace(")()", ")")
    return s
check(tree2str, tree2str_b, lambda: [rtree(ri(1, 10), -3, 9)], 400)
P(606, "tree2str", [["root", "TreeNode"]], "string",
f"""Write a binary tree as a string in preorder: a node is its value, followed by its left subtree in parentheses, followed by its right subtree in parentheses.

Leave out empty parentheses that are not needed: if a node has no children, write nothing after its value; if it has a left child but no right child, omit the right pair. If it has a right child but no left child, keep the empty `()` for the left, so the string still identifies the tree.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 2000, −1000 ≤ val ≤ 1000.""", tree2str,
 [[[1, 2, 3, 4]], [[1, 2, 3, None, 4]], [[5]], [[1, None, 2]], [[-1, -2]], [[0, 0, 0, 0, 0, 0, 0]]]
 + [[rtree(ri(5, 60), -1000, 1000)] for _ in range(4)] + [[rtree(1500, -1000, 1000)], [chain(500, "Z", -1000, 1000)]])

# ---------------- 2764 Is Array a Preorder of Some Binary Tree ----------------
def is_pre(nodes):
    st = []
    for i, p in nodes:
        while st and st[-1] != p: st.pop()
        if not st and p != -1: return False
        if st and p == -1: return False
        st.append(i)
    return True
def is_pre_b(nodes):
    ch = defaultdict(list); root = None
    for i, p in nodes:
        if p == -1: root = i
        else: ch[p].append(i)
    def orders(u):
        res = []
        ks = ch[u]
        for perm in set(permutations(ks)):
            parts = [[]]
            for k in perm: parts = [x + y for x in parts for y in orders(k)]
            res += [[u] + x for x in parts]
        return res
    target = [i for i, _ in nodes]
    return target in orders(root)
def rbin_nodes(n):
    ids = R.sample(range(n), n); par = {ids[0]: -1}; kids = Counter(); pool = [ids[0]]
    for x in ids[1:]:
        p = R.choice([y for y in pool if kids[y] < 2]); par[x] = p; kids[p] += 1; pool.append(x)
    ch = defaultdict(list)
    for x in ids[1:]: ch[par[x]].append(x)
    out = []
    st = [ids[0]]
    while st:
        u = st.pop(); out.append([u, par[u]])
        k = ch[u][:]; R.shuffle(k); st += k
    return out
def gen2764():
    nd = rbin_nodes(ri(1, 8))
    if R.random() < .5:
        if R.random() < .7: rest = nd[1:]; R.shuffle(rest); nd = nd[:1] + rest
        else: R.shuffle(nd)
    return [nd]
check(is_pre, is_pre_b, gen2764, 500)
def big2764(bad):
    nd = rbin_nodes(1500)
    if bad: i = ri(1, 1498); nd[i], nd[i + 1] = nd[i + 1], nd[i]
    return [nd]
P(2764, "isPreorder", [["nodes", "number[][]"]], "boolean",
"""A binary tree has `n` nodes with ids 0 to `n` − 1. Each `nodes[i] = [id, parentId]` gives a node and its parent, with `parentId = -1` for the root; every node appears exactly once, and every node has at most two children.

Read the ids in the order they appear in `nodes`. Return whether that order is a preorder traversal of the tree: visit a node, then fully traverse one child's subtree, then the other's. Since the input does not say which child is left and which is right, either child may be visited first.

Constraints: 1 ≤ n ≤ 1500, the pairs describe a valid binary tree.""", is_pre,
 [[[[0, -1], [1, 0], [2, 0], [3, 2], [4, 2]]], [[[0, -1], [1, 0], [2, 0], [3, 1], [4, 1]]], [[[5, -1]]],
  [[[1, 0], [0, -1]]], [[[2, -1], [0, 2], [1, 2]]], [[[0, -1], [1, 0], [2, 1], [3, 0]]], [[[0, -1], [3, 0], [1, 0], [2, 3]]]]
 + [gen2764() for _ in range(5)] + [big2764(False), big2764(True)])

# ---------------- 222 Count Complete Tree Nodes ----------------
def count_nodes(a):
    def h(n, side):
        d = 0
        while n: d += 1; n = n.left if side == 0 else n.right
        return d
    def f(n):
        if not n: return 0
        l, r = h(n, 0), h(n, 1)
        if l == r: return (1 << l) - 1
        return 1 + f(n.left) + f(n.right)
    return f(troot(a))
check(count_nodes, lambda a: len(a), lambda: [arr(ri(0, 40), 0, 9)], 300)
P(222, "countNodes", [["root", "TreeNode"]], "number",
f"""The tree is complete: every level is full except possibly the last, and the last level's nodes are packed as far left as possible. Return how many nodes it has.

Counting every node takes linear time; try to do better by using the shape (the expected approach is about O(log² n)).

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 5000, 0 ≤ val ≤ 9.""", count_nodes,
 [[[1, 2, 3, 4, 5, 6]], [[]], [[1]], [[1, 2]], [[1, 2, 3]], [[1, 2, 3, 4, 5, 6, 7, 8]]]
 + [[arr(ri(10, 300), 0, 9)] for _ in range(4)] + [[arr(4095, 0, 9)], [arr(5000, 0, 9)], [arr(4096, 0, 9)]])

# ---------------- 662 Maximum Width of Binary Tree ----------------
def max_width(a):
    r = troot(a); best = 0; lvl = [(r, 0)] if r else []
    while lvl:
        best = max(best, lvl[-1][1] - lvl[0][1] + 1); base = lvl[0][1]; nxt = []
        for n, i in lvl:
            i -= base
            if n.left: nxt.append((n.left, 2 * i))
            if n.right: nxt.append((n.right, 2 * i + 1))
        lvl = nxt
    return best
def max_width_b(a):
    pos = defaultdict(list)
    def f(t, d, i):
        if t is None: return
        pos[d].append(i); f(t[1], d + 1, 2 * i); f(t[2], d + 1, 2 * i + 1)
    f(build(a), 0, 1)
    return max(max(v) - min(v) + 1 for v in pos.values())
check(max_width, max_width_b, lambda: [rtree(ri(1, 15), 0, 9)], 400)
def wide(n):
    """root with a long left-going and right-going arm, then a few random nodes"""
    root = TreeNode(1); l = r = root
    for _ in range(n):
        l.left = TreeNode(ri(-100, 100)); l = l.left
        r.right = TreeNode(ri(-100, 100)); r = r.right
    return tlist(root)
def zig(n):
    """two arms that stay near the middle: width stays small though depth is large"""
    root = TreeNode(0); root.left = TreeNode(1); root.right = TreeNode(2); l, r = root.left, root.right
    for _ in range(n):
        l.right = TreeNode(ri(-100, 100)); l = l.right
        r.left = TreeNode(ri(-100, 100)); r = r.left
    return tlist(root)
c662 = [rtree(ri(10, 200), -100, 100) for _ in range(30)]
c662 = [c for c in c662 if max_width(c) < 2**31][:4]
big662 = [c for c in (rtree(3000, -100, 100) for _ in range(20)) if max_width(c) < 2**31][:1]
assert max_width(wide(30)) == 2**30 and max_width(zig(500)) == 2
P(662, "widthOfBinaryTree", [["root", "TreeNode"]], "number",
f"""Picture each level of the tree as the matching level of a complete binary tree, with empty slots where nodes are missing. The width of a level is the number of slots from its leftmost node to its rightmost node, inclusive, counting the empty slots in between. Return the largest width over all levels.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 3000, −100 ≤ val ≤ 100, the answer is below 2³¹.""", max_width,
 [[[1, 3, 2, 5, 3, None, 9]], [[1, 3, 2, 5, None, None, 9, 6, None, 7]], [[1, 3, None, 5, 3]],
  [[1]], [[1, 2]], [wide(30)], [zig(500)]] + [[c] for c in c662] + [[c] for c in big662])

dump(__file__)

from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

# ---------- shared generators / brute helpers ----------
def chain(n, lo, hi, side=None):
    """a path-shaped tree of n nodes (height n-1); side 'L', 'R' or random turns"""
    root = TreeNode(ri(lo, hi)); cur = root
    for _ in range(n - 1):
        nd = TreeNode(ri(lo, hi)); s = side or R.choice("LR")
        if s == "L": cur.left = nd
        else: cur.right = nd
        cur = nd
    return tlist(root)

def perfect(levels, lo, hi):
    return arr(2 ** levels - 1, lo, hi) if levels else []

def tgen(nmax, lo, hi):
    """small random tree, sometimes empty"""
    n = ri(0, nmax)
    return rtree(n, lo, hi) if n else []

def levels_dfs(a):
    """brute: group values by depth with a recursive left-first DFS"""
    out = []
    def f(nd, d):
        if not nd: return
        if d == len(out): out.append([])
        out[d].append(nd[0]); f(nd[1], d + 1); f(nd[2], d + 1)
    f(build(a), 0)
    return out

def bfs_levels(a):
    root = troot(a); res = []
    q = deque([root] if root else [])
    while q:
        lvl = []
        for _ in range(len(q)):
            n = q.popleft(); lvl.append(n.val)
            if n.left: q.append(n.left)
            if n.right: q.append(n.right)
        res.append(lvl)
    return res

def rforest_tree(n):
    """random rooted tree on nodes 0..n-1 with root 0, labels shuffled; returns parent list"""
    if n == 0: return []
    par = [-1] + [ri(0, i - 1) for i in range(1, n)]
    lab = [0] + R.sample(range(1, n), n - 1)
    p2 = [-1] * n
    for i in range(1, n): p2[lab[i]] = lab[par[i]]
    return p2

def path_parent(n):
    lab = [0] + R.sample(range(1, n), n - 1)
    p = [-1] * n
    for i in range(1, n): p[lab[i]] = lab[i - 1]
    return p

def children_of(par):
    ch = [[] for _ in par]
    for i, p in enumerate(par):
        if p >= 0: ch[p].append(i)
    for c in ch: R.shuffle(c)
    return ch

def nary(n, lo, hi, path=False):
    if n == 0: return [[], []]
    par = path_parent(n) if path else rforest_tree(n)
    return [arr(n, lo, hi), children_of(par)]

# ---------------- 94 / 144 / 145 ----------------
def inorder(a):
    res, st, cur = [], [], troot(a)
    while cur or st:
        while cur: st.append(cur); cur = cur.left
        cur = st.pop(); res.append(cur.val); cur = cur.right
    return res
def inorder_b(a):
    out = []
    def f(nd):
        if nd: f(nd[1]); out.append(nd[0]); f(nd[2])
    f(build(a)); return out

def preorder(a):
    root = troot(a); res, st = [], [root] if root else []
    while st:
        n = st.pop(); res.append(n.val)
        if n.right: st.append(n.right)
        if n.left: st.append(n.left)
    return res
def preorder_b(a):
    out = []
    def f(nd):
        if nd: out.append(nd[0]); f(nd[1]); f(nd[2])
    f(build(a)); return out

def postorder(a):
    root = troot(a); res, st = [], [root] if root else []
    while st:
        n = st.pop(); res.append(n.val)
        if n.left: st.append(n.left)
        if n.right: st.append(n.right)
    return res[::-1]
def postorder_b(a):
    out = []
    def f(nd):
        if nd: f(nd[1]); f(nd[2]); out.append(nd[0])
    f(build(a)); return out

for r, b in [(inorder, inorder_b), (preorder, preorder_b), (postorder, postorder_b)]:
    check(r, b, lambda: [tgen(15, 0, 9)])
assert inorder([1, None, 2, 3]) == [1, 3, 2]
assert preorder([1, None, 2, 3]) == [1, 2, 3]
assert postorder([1, None, 2, 3]) == [3, 2, 1]

def trav_cases(first):
    return first + [[[]], [[5]], [chain(8, -100, 100, "L")], [chain(8, -100, 100, "R")]] + \
        [[rtree(ri(2, 60), -100, 100)] for _ in range(4)] + [[chain(1000, 0, 99)], [rtree(1500, 0, 99)]]

P(94, "inorderTraversal", [["root", "TreeNode"]], "number[]",
f"""Return the values of a binary tree in inorder: for every node, first everything in its left subtree, then the node itself, then everything in its right subtree.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −100 ≤ val ≤ 100.""", inorder,
 trav_cases([[[1, None, 2, 3]], [[4, 2, 6, 1, 3, 5, 7]], [[8, 3, None, 1, 5]]]))

P(144, "preorderTraversal", [["root", "TreeNode"]], "number[]",
f"""Return the values of a binary tree in preorder: for every node, first the node itself, then everything in its left subtree, then everything in its right subtree.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −100 ≤ val ≤ 100.""", preorder,
 trav_cases([[[1, None, 2, 3]], [[4, 2, 6, 1, 3, 5, 7]], [[8, 3, None, 1, 5]]]))

P(145, "postorderTraversal", [["root", "TreeNode"]], "number[]",
f"""Return the values of a binary tree in postorder: for every node, first everything in its left subtree, then everything in its right subtree, and the node itself last.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −100 ≤ val ≤ 100.""", postorder,
 trav_cases([[[1, None, 2, 3]], [[4, 2, 6, 1, 3, 5, 7]], [[8, 3, None, 1, 5]]]))

# ---------------- 582 Kill Process ----------------
def kill_proc(pid, ppid, kill):
    ch = defaultdict(list)
    for p, q in zip(pid, ppid): ch[q].append(p)
    res, st = [], [kill]
    while st:
        x = st.pop(); res.append(x); st.extend(ch[x])
    return res
def kill_b(pid, ppid, kill):
    par = dict(zip(pid, ppid)); out = []
    for p in pid:
        x = p
        while x != 0 and x != kill: x = par[x]
        if x == kill: out.append(p)
    return out

def kgen(n, path=False):
    par = path_parent(n) if path else rforest_tree(n)
    ids = R.sample(range(1, 5 * 10**4 + 1), n)
    rows = [(ids[i], 0 if par[i] < 0 else ids[par[i]]) for i in range(n)]
    R.shuffle(rows)
    return [[r[0] for r in rows], [r[1] for r in rows], ids[0] if R.random() < .5 else R.choice(ids)]
check(lambda *a: sorted(kill_proc(*a)), lambda *a: sorted(kill_b(*a)), lambda: kgen(ri(1, 12)))
assert sorted(kill_proc([1, 3, 10, 5], [3, 0, 5, 3], 5)) == [5, 10]

P(582, "killProcess", [["pid", "number[]"], ["ppid", "number[]"], ["kill", "number"]], "number[]",
"""Processes form a rooted tree. Process `pid[i]` was started by process `ppid[i]`; exactly one process has `ppid[i] = 0`, meaning it is the root and has no parent. All `pid` values are distinct.

When a process is killed, every process it started is killed too, and so on down the tree. Return the ids of all processes that end up killed when you kill process `kill`, in any order.

Constraints: 1 ≤ n = pid.length = ppid.length ≤ 1500, 1 ≤ pid[i] ≤ 5·10⁴, `kill` is one of the `pid` values, the input forms a single tree.""", kill_proc,
 [[[1, 3, 10, 5], [3, 0, 5, 3], 5], [[1, 3, 10, 5], [3, 0, 5, 3], 3], [[7], [0], 7], [[2, 1], [0, 2], 1]] +
 [kgen(ri(2, 40)) for _ in range(4)] + [kgen(1500), kgen(600, path=True)], cmp="sorted")

# ---------------- 589 / 590 N-ary ----------------
def npre(vals, children):
    if not vals: return []
    res, st = [], [0]
    while st:
        x = st.pop(); res.append(vals[x]); st.extend(reversed(children[x]))
    return res
def npre_b(vals, children):
    out = []
    def f(x):
        out.append(vals[x])
        for c in children[x]: f(c)
    if vals: f(0)
    return out
def npost(vals, children):
    if not vals: return []
    res, st = [], [0]
    while st:
        x = st.pop(); res.append(vals[x]); st.extend(children[x])
    return res[::-1]
def npost_b(vals, children):
    out = []
    def f(x):
        for c in children[x]: f(c)
        out.append(vals[x])
    if vals: f(0)
    return out
check(npre, npre_b, lambda: nary(ri(0, 15), 0, 20))
check(npost, npost_b, lambda: nary(ri(0, 15), 0, 20))
assert npre([1, 3, 2, 4, 5, 6], [[1, 2, 3], [4, 5], [], [], [], []]) == [1, 3, 5, 6, 2, 4]
assert npost([1, 3, 2, 4, 5, 6], [[1, 2, 3], [4, 5], [], [], [], []]) == [5, 6, 3, 2, 4, 1]

NARY_NOTE = """The tree has `n` nodes numbered `0` to `n − 1`, with node `0` as the root (`n = 0` means an empty tree). Node `i` holds the value `vals[i]`, and `children[i]` lists its children from first to last."""
nary_cases = [[[1, 3, 2, 4, 5, 6], [[1, 2, 3], [4, 5], [], [], [], []]],
              [[10, 20, 30, 40, 50], [[3, 1], [], [], [4, 2], []]],
              [[], []], [[7], [[]]]] + [nary(ri(2, 50), 0, 100) for _ in range(4)] + \
             [nary(1200, 0, 10**4), nary(800, 0, 999, path=True)]

P(589, "preorder", [["vals", "number[]"], ["children", "number[][]"]], "number[]",
f"""Return the values of an N-ary tree in preorder: visit a node, then the subtree of each of its children in order.

{NARY_NOTE}

Constraints: 0 ≤ n ≤ 1200, tree height ≤ 1000, 0 ≤ vals[i] ≤ 10⁴.""", npre, nary_cases)

P(590, "postorder", [["vals", "number[]"], ["children", "number[][]"]], "number[]",
f"""Return the values of an N-ary tree in postorder: for each node, first the subtrees of its children in order, then the node itself.

{NARY_NOTE}

Constraints: 0 ≤ n ≤ 1200, tree height ≤ 1000, 0 ≤ vals[i] ≤ 10⁴.""", npost, nary_cases)

# ---------------- 690 Employee Importance ----------------
def importance(employees, id):
    info = {e[0]: e for e in employees}; tot, st = 0, [id]
    while st:
        e = info[st.pop()]; tot += e[1]; st.extend(e[2:])
    return tot
def importance_b(employees, id):
    boss = {}
    for e in employees:
        for s in e[2:]: boss[s] = e[0]
    tot = 0
    for e in employees:
        x = e[0]
        while x != id and x in boss: x = boss[x]
        if x == id: tot += e[1]
    return tot

def egen(n, path=False, forest=False):
    if forest:   # several separate hierarchies
        k = ri(1, max(1, n // 3)); par = []
        sizes = [1] * k
        for _ in range(n - k): sizes[ri(0, k - 1)] += 1
        for s in sizes:
            off = len(par); par += [-1 if p < 0 else p + off for p in rforest_tree(s)]
    else:
        par = path_parent(n) if path else rforest_tree(n)
    ids = R.sample(range(1, 2001), n); ch = children_of(par)
    rows = [[ids[i], ri(-100, 100)] + [ids[c] for c in ch[i]] for i in range(n)]
    R.shuffle(rows)
    return [rows, ids[0] if R.random() < .5 else R.choice(ids)]
check(importance, importance_b, lambda: egen(ri(1, 12), forest=R.random() < .5))
assert importance([[1, 5, 2, 3], [2, 3], [3, 3]], 1) == 11

P(690, "getImportance", [["employees", "number[][]"], ["id", "number"]], "number",
"""Each row `employees[i] = [eid, imp, s1, s2, ...]` describes one employee: their unique id `eid`, their importance `imp`, and the ids of their direct subordinates (possibly none). Every employee has at most one direct manager, and there are no cycles.

Return the total importance of employee `id` plus all of their direct and indirect subordinates.

Constraints: 1 ≤ employees.length ≤ 1500, 1 ≤ eid ≤ 2000 (distinct), −100 ≤ imp ≤ 100, `id` is one of the employee ids.""", importance,
 [[[[1, 5, 2, 3], [2, 3], [3, 3]], 1], [[[1, 2, 5], [5, -3]], 5], [[[4, 1, 9], [9, 6, 7], [7, -2], [8, 10]], 4], [[[3, 0]], 3]] +
 [egen(ri(2, 30)) for _ in range(2)] + [egen(ri(5, 30), forest=True) for _ in range(2)] +
 [egen(1500), egen(700, path=True)])

# ---------------- 965 Univalued ----------------
def unival(a):
    root = troot(a); st = [root]
    while st:
        n = st.pop()
        if n.val != root.val: return False
        st += [c for c in (n.left, n.right) if c]
    return True
def unival_b(a): return len({v for v in a if v is not None}) == 1
def ugen(n):
    t = rtree(n, 4, 4)
    if R.random() < .5:
        idx = [i for i, v in enumerate(t) if v is not None]; t[R.choice(idx)] = ri(0, 9)
    return t
check(unival, unival_b, lambda: [ugen(ri(1, 12))])

P(965, "isUnivalTree", [["root", "TreeNode"]], "boolean",
f"""Return `true` if every node of the binary tree holds the same value, and `false` otherwise.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1500, tree height ≤ 1000, 0 ≤ val ≤ 100.""", unival,
 [[[2, 2, 2, None, 2]], [[2, 2, 2, 5, 2]], [[0]], [[1, 1]], [[1, None, 3]]] + [[ugen(ri(2, 60))] for _ in range(4)] +
 [[rtree(1500, 7, 7)], [chain(1000, 3, 3)], [tlist(TreeNode(3, troot(chain(999, 3, 3)), TreeNode(4)))]])

# ---------------- 1469 Lonely nodes ----------------
def lonely(a):
    root = troot(a); res, st = [], [root]
    while st:
        n = st.pop()
        if n.left and not n.right: res.append(n.left.val)
        if n.right and not n.left: res.append(n.right.val)
        st += [c for c in (n.left, n.right) if c]
    return res
def lonely_b(a):
    out = []
    def f(nd, only):
        if not nd: return
        if only: out.append(nd[0])
        f(nd[1], nd[2] is None); f(nd[2], nd[1] is None)
    f(build(a), False); return sorted(out)
check(lambda a: sorted(lonely(a)), lonely_b, lambda: [rtree(ri(1, 15), 1, 20)])
assert sorted(lonely([1, 2, 3, None, 4])) == [4]

P(1469, "getLonelyNodes", [["root", "TreeNode"]], "number[]",
f"""In a binary tree, a node is *lonely* if it is the only child of its parent (its parent has no other child). The root has no parent, so it is never lonely.

Return the values of all lonely nodes, in any order. If there are none, return an empty list.

{TREE_NOTE}

Constraints: 1 ≤ nodes ≤ 1500, tree height ≤ 1000, 1 ≤ val ≤ 10⁶.""", lonely,
 [[[1, 2, 3, None, 4]], [[7, 1, 4, 6, None, 5, 3, None, None, None, None, None, 2]], [[5, 6, 7, 8, 9, 10, 11]], [[9]], [[3, None, 8]]] +
 [[rtree(ri(2, 60), 1, 10**6)] for _ in range(4)] + [[rtree(1500, 1, 999)], [chain(1000, 1, 999)]], cmp="sorted")

# ---------------- 1506 Find Root of N-Ary Tree ----------------
def find_root(nodes):
    return sum(r[0] for r in nodes) - sum(sum(r[1:]) for r in nodes)
def find_root_b(nodes):
    kids = {c for r in nodes for c in r[1:]}
    return [r[0] for r in nodes if r[0] not in kids][0]
def rgen(n, path=False):
    par = path_parent(n) if path else rforest_tree(n)
    vals = R.sample(range(1, 10**5 + 1), n); ch = children_of(par)
    rows = [[vals[i]] + [vals[c] for c in ch[i]] for i in range(n)]
    R.shuffle(rows); return [rows]
check(find_root, find_root_b, lambda: rgen(ri(1, 12)))

P(1506, "findRoot", [["nodes", "number[][]"]], "number",
"""All nodes of an N-ary tree with distinct values are given to you in an arbitrary order. Each row `nodes[i] = [v, c1, c2, ...]` is one node: its value `v` followed by the values of its children (possibly none).

Return the value of the root.

Follow-up: can you do it with O(1) extra memory beyond the input?

Constraints: 1 ≤ nodes.length ≤ 2000, 1 ≤ v ≤ 10⁵ (distinct), the rows describe a single tree.""", find_root,
 [[[[5, 2], [3, 5, 4], [2], [4]]], [[[8]]], [[[1, 9, 2], [2], [9, 6], [6]]]] + [rgen(ri(2, 40)) for _ in range(4)] +
 [rgen(2000), rgen(500, path=True)])

# ---------------- 2236 Root Equals Sum of Children ----------------
def root_sum(a): return a[0] == a[1] + a[2]
assert root_sum([10, 4, 6]) and not root_sum([5, 3, 1]) and root_sum([0, -7, 7])

P(2236, "checkTree", [["root", "TreeNode"]], "boolean",
f"""The binary tree has exactly three nodes: a root, its left child and its right child. Return `true` if the root's value equals the sum of its two children's values, and `false` otherwise.

{TREE_NOTE}

Constraints: exactly 3 nodes, −100 ≤ val ≤ 100.""", root_sum,
 [[[10, 4, 6]], [[5, 3, 1]], [[0, -7, 7]], [[-100, -50, -50]], [[100, 100, 1]], [[0, 0, 0]], [[1, 0, 0]], [[-3, 2, -5]]] +
 [[[ri(-100, 100), ri(-100, 100), ri(-100, 100)]] for _ in range(2)])

# ---------------- 102 / 103 / 107 / 199 level order ----------------
def zigzag(a):
    return [l if i % 2 == 0 else l[::-1] for i, l in enumerate(bfs_levels(a))]
def zigzag_b(a):
    return [l if i % 2 == 0 else l[::-1] for i, l in enumerate(levels_dfs(a))]
def bottom_up(a): return bfs_levels(a)[::-1]
def bottom_up_b(a): return levels_dfs(a)[::-1]
def right_view(a):
    root = troot(a); res = []; q = deque([root] if root else [])
    while q:
        res.append(q[-1].val)
        for _ in range(len(q)):
            n = q.popleft()
            if n.left: q.append(n.left)
            if n.right: q.append(n.right)
    return res
def right_view_b(a): return [l[-1] for l in levels_dfs(a)]

check(bfs_levels, levels_dfs, lambda: [tgen(20, 0, 9)])
check(zigzag, zigzag_b, lambda: [tgen(20, 0, 9)])
check(bottom_up, bottom_up_b, lambda: [tgen(20, 0, 9)])
check(right_view, right_view_b, lambda: [tgen(20, 0, 9)])
assert zigzag([3, 9, 20, None, None, 15, 7]) == [[3], [20, 9], [15, 7]]
assert right_view([1, 2, 3, 4]) == [1, 3, 4]

def lvl_cases(first, lo=-1000, hi=1000):
    return first + [[[]], [[5]], [chain(7, lo, hi)]] + [[rtree(ri(2, 60), lo, hi)] for _ in range(4)] + \
        [[rtree(1500, 0, 99)], [chain(1000, 0, 99)]]

P(102, "levelOrder", [["root", "TreeNode"]], "number[][]",
f"""Return the values of a binary tree level by level: one list per depth, starting with the root's level, and within each level from left to right.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −1000 ≤ val ≤ 1000.""", bfs_levels,
 lvl_cases([[[3, 9, 20, None, None, 15, 7]], [[1, 2, 3, 4, None, None, 5]], [[1, None, 2, None, 3]]]))

P(103, "zigzagLevelOrder", [["root", "TreeNode"]], "number[][]",
f"""Return the values of a binary tree level by level, alternating direction: the root's level is read left to right, the next level right to left, the next left to right, and so on.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −1000 ≤ val ≤ 1000.""", zigzag,
 lvl_cases([[[3, 9, 20, None, None, 15, 7]], [[1, 2, 3, 4, 5, 6, 7, 8, 9]], [[1, None, 2, None, 3]]]))

P(107, "levelOrderBottom", [["root", "TreeNode"]], "number[][]",
f"""Return the values of a binary tree grouped by level, from the deepest level up to the root's level. Within each level, list values from left to right.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −1000 ≤ val ≤ 1000.""", bottom_up,
 lvl_cases([[[3, 9, 20, None, None, 15, 7]], [[1, 2, 3, 4, None, None, 5]], [[1, None, 2, None, 3]]]))

P(199, "rightSideView", [["root", "TreeNode"]], "number[]",
f"""Imagine standing to the right of a binary tree and looking at it. On each level you see only the rightmost node. Return the values you see, from the top level to the bottom.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −1000 ≤ val ≤ 1000.""", right_view,
 lvl_cases([[[1, 2, 3, None, 5, None, 4]], [[1, 2, 3, 4]], [[1, None, 3]]]))

# ---------------- 116 / 117 next pointers ----------------
def connect(a):
    """link next pointers level by level using O(1) extra space, then read them back"""
    root = troot(a)
    def setnext(n):
        stack = [n]
        while stack:
            x = stack.pop(); x.next = None
            stack += [c for c in (x.left, x.right) if c]
    if root: setnext(root)
    head = root
    while head:
        dummy = TreeNode(0); dummy.next = None; tail = dummy; cur = head
        while cur:
            for c in (cur.left, cur.right):
                if c: tail.next = c; tail = c
            cur = cur.next
        head = dummy.next
    res, head = [], root
    while head:
        lvl, cur, nxt = [], head, None
        while cur:
            lvl.append(cur.val)
            if nxt is None: nxt = cur.left or cur.right
            cur = cur.next
        res.append(lvl); head = nxt
    return res
check(connect, levels_dfs, lambda: [tgen(20, 0, 9)])
check(connect, levels_dfs, lambda: [perfect(ri(0, 4), 0, 9)])
assert connect([1, 2, 3, 4, 5, 6, 7]) == [[1], [2, 3], [4, 5, 6, 7]]
assert connect([1, 2, 3, 4, None, None, 7]) == [[1], [2, 3], [4, 7]]

NEXT_TEXT = """Every node also has a pointer `next`. Set each node's `next` to the node immediately to its right on the same level, or to nothing if it is the rightmost node of its level.

Here your function receives the tree as `TreeNode` objects (with `val`, `left` and `right`) and must return the result of following the `next` links: for each level from the top, start at that level's leftmost node and list the values met while following `next` until it runs out. Test inputs are shown in level order.

Try to use only O(1) extra memory beyond the output (the recursion stack does not count)."""

P(116, "connect", [["root", "TreeNode"]], "number[][]",
f"""You are given a *perfect* binary tree: every internal node has two children and all leaves are on the same level.

{NEXT_TEXT}

Constraints: 0 ≤ nodes ≤ 2¹¹ − 1, the tree is perfect, −1000 ≤ val ≤ 1000.""", connect,
 [[[1, 2, 3, 4, 5, 6, 7]], [[]], [[4, 9, -2]], [[0]]] + [[perfect(k, -1000, 1000)] for k in (4, 5, 6)] +
 [[perfect(10, 0, 99)], [perfect(11, 0, 99)]])

P(117, "connect", [["root", "TreeNode"]], "number[][]",
f"""You are given a binary tree of any shape.

{NEXT_TEXT}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −100 ≤ val ≤ 100.""", connect,
 [[[1, 2, 3, 4, 5, None, 7]], [[1, 2, 3, 4, None, None, 7, 8, None, None, 9]], [[]], [[5]], [chain(6, -100, 100)]] +
 [[rtree(ri(2, 60), -100, 100)] for _ in range(4)] + [[rtree(1500, 0, 99)], [chain(1000, 0, 99)]])

# ---------------- 314 Vertical order ----------------
def vertical(a):
    root = troot(a)
    if not root: return []
    cols = defaultdict(list); q = deque([(root, 0)])
    while q:
        n, c = q.popleft(); cols[c].append(n.val)
        if n.left: q.append((n.left, c - 1))
        if n.right: q.append((n.right, c + 1))
    return [cols[c] for c in sorted(cols)]
def vertical_b(a):
    items = []
    def f(nd, col, path):
        if not nd: return
        items.append((col, len(path), path, nd[0]))
        f(nd[1], col - 1, path + "0"); f(nd[2], col + 1, path + "1")
    f(build(a), 0, "")
    items.sort(); out = []; last = None
    for col, _, _, v in items:
        if col != last: out.append([]); last = col
        out[-1].append(v)
    return out
check(vertical, vertical_b, lambda: [tgen(25, 0, 9)])
assert vertical([3, 9, 20, None, None, 15, 7]) == [[9], [3, 15], [20], [7]]
assert vertical([1, 2, 3, 4, 5, 6, 7]) == [[4], [2], [1, 5, 6], [3], [7]]

P(314, "verticalOrder", [["root", "TreeNode"]], "number[][]",
f"""Place the root of a binary tree in column 0; a left child is one column to the left of its parent (column − 1) and a right child one column to the right (column + 1).

Return the values grouped by column, from the leftmost column to the rightmost. Within a column, list values from top to bottom; when two nodes are on the same row and in the same column, list the one further left in the tree (the one that comes first in level order) first.

{TREE_NOTE}

Constraints: 0 ≤ nodes ≤ 1500, tree height ≤ 1000, −100 ≤ val ≤ 100.""", vertical,
 [[[3, 9, 20, None, None, 15, 7]], [[1, 2, 3, 4, 5, 6, 7]], [[1, 2, 3, 4, 10, 9, 11, None, 5, None, None, None, None, None, None, None, 6]], [[]], [[8]]] +
 [[rtree(ri(2, 60), -100, 100)] for _ in range(4)] + [[rtree(1500, 0, 99)], [chain(1000, 0, 99)]])

dump(__file__)

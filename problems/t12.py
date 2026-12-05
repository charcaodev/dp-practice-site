from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

def tree_height(a):
    def h(nd): return 0 if nd is None else 1 + max(h(nd[1]), h(nd[2]))
    return h(build(a))

def rparent(n):
    """random rooted tree on 0..n-1 as a parent array (parent[0] = -1), labels shuffled except root"""
    p = [-1] * n; perm = [0] + R.sample(range(1, n), n - 1)
    for i in range(1, n):
        p[perm[i]] = perm[ri(max(0, i - 6) if R.random() < .5 else 0, i - 1)]
    return p

def kids_of(parent):
    ch = [[] for _ in parent]
    for v, p in enumerate(parent):
        if p >= 0: ch[p].append(v)
    return ch

# ---------------- 1104 Path In Zigzag Labelled Binary Tree ----------------
def zigzag(label):
    out = []
    while label:
        out.append(label)
        l = label.bit_length()
        label = ((1 << (l - 1)) + (1 << l) - 1 - label) // 2
    return out[::-1]

def zigzag_b(label):
    levels = []; d = 0
    while not levels or levels[-1][-1] < label and levels[-1][0] < label:
        row = list(range(1 << d, 1 << (d + 1)))
        if d % 2: row.reverse()
        levels.append(row); d += 1
    d = len(levels) - 1; i = levels[d].index(label); out = []
    while d >= 0:
        out.append(levels[d][i]); i //= 2; d -= 1
    return out[::-1]

check(zigzag, zigzag_b, lambda: [ri(1, 3000)], 300)
assert zigzag(14) == [1, 3, 4, 14] and zigzag(12) == [1, 3, 5, 12] and zigzag(21) == [1, 3, 5, 13, 21]
P(1104, "pathInZigZagTree", [["label", "number"]], "number[]",
"""An infinite complete binary tree is labelled level by level with consecutive integers starting at 1 at the root. Odd-numbered levels (the root's level is level 1) are labelled left to right; even-numbered levels are labelled right to left. So level 2 reads `3, 2` from left to right, level 3 reads `4, 5, 6, 7`, level 4 reads `15, 14, ..., 8`, and so on.

Given the `label` of a node, return the labels on the path from the root down to that node, in order.

Constraints: 1 ≤ label ≤ 10⁶.""", zigzag,
 [[12], [21], [1], [2], [3], [7], [14], [8], [10**6], [999999], [524288], [ri(1, 10**6)], [ri(1, 10**6)]])

# ---------------- 1261 Find Elements in a Contaminated Binary Tree ----------------
def find_el(root, targets):
    shape = build(root); out = []
    for t in targets:
        nd = shape; bits = bin(t + 1)[3:]
        for b in bits:
            if nd is None: break
            nd = nd[2] if b == "1" else nd[1]
        out.append(nd is not None)
    return out

def find_el_b(root, targets):
    vals = set()
    def go(nd, v):
        if nd is None: return
        vals.add(v); go(nd[1], 2 * v + 1); go(nd[2], 2 * v + 2)
    go(build(root), 0)
    return [t in vals for t in targets]

def gen_find(n, q, hi):
    while True:
        t = rtree(n, -1, -1)
        if tree_height(t) <= 20: break
    present = []
    def go(nd, v):
        if nd is None: return
        present.append(v); go(nd[1], 2 * v + 1); go(nd[2], 2 * v + 2)
    go(build(t), 0)
    tg = [R.choice(present) if R.random() < .5 else ri(0, hi) for _ in range(q)]
    return [t, [min(x, 10**6) for x in tg]]

check(find_el, find_el_b, lambda: gen_find(ri(1, 15), ri(1, 8), 40), 300)
P(1261, "findElements", [["root", "TreeNode"], ["targets", "number[]"]], "boolean[]",
"""A binary tree originally followed this rule: the root holds 0, and a node holding `x` has its left child (if any) holding `2·x + 1` and its right child (if any) holding `2·x + 2`. The tree has been contaminated: every value is now -1, but the shape is unchanged.

Recover the original values, then answer queries: for each `targets[i]`, report whether some node of the recovered tree holds that value. Return the answers in order.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 2000, every node value is -1, the tree has at most 14 levels, 1 ≤ targets.length ≤ 1000, 0 ≤ targets[i] ≤ 10⁶.""", find_el,
 [[[-1, None, -1], [1, 2]], [[-1, -1, -1, -1, -1], [1, 3, 5]], [[-1, None, -1, -1, None, -1], [2, 3, 4, 5]],
  [[-1], [0, 1, 10**6]]] +
 [gen_find(ri(5, 60), 20, 200) for _ in range(4)] + [gen_find(2000, 1000, 10**6), gen_find(800, 600, 3000)])

# ---------------- 2445 Number of Nodes With Value One ----------------
def nodes_one(n, queries):
    f = [0] * (n + 1)
    for q in queries: f[q] ^= 1
    st = [0] * (n + 1); cnt = 0
    for v in range(1, n + 1):
        st[v] = f[v] ^ st[v // 2]; cnt += st[v]
    return cnt

def nodes_one_b(n, queries):
    val = [0] * (n + 1)
    for q in queries:
        stack = [q]
        while stack:
            v = stack.pop(); val[v] ^= 1
            for c in (2 * v, 2 * v + 1):
                if c <= n: stack.append(c)
    return sum(val)

check(nodes_one, nodes_one_b, lambda: (lambda n: [n, arr(ri(1, 10), 1, n)])(ri(1, 40)), 300)
P(2445, "numberOfNodes", [["n", "number"], ["queries", "number[]"]], "number",
"""A tree has `n` nodes labelled `1` to `n`. Node 1 is the root, and the parent of every other node `v` is node `⌊v / 2⌋`. Every node starts with value 0.

For each `queries[i]`, flip the value (0 ↔ 1) of every node in the subtree rooted at node `queries[i]`, including that node. Return how many nodes have value 1 after all queries.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ queries.length ≤ 2000, 1 ≤ queries[i] ≤ n.""", nodes_one,
 [[6, [2, 1, 6]], [3, [2, 3, 3]], [1, [1]], [7, [1, 1]], [10, [1]]] +
 [(lambda n: [n, arr(ri(1, 20), 1, n)])(ri(1, 50)) for _ in range(3)] +
 [[10**5, arr(2000, 1, 10**5)], [10**5, arr(2000, 1, 300)]])

# ---------------- 2509 Cycle Length Queries in a Tree ----------------
def cycle_len(n, queries):
    out = []
    for a, b in queries:
        d = 1
        while a != b:
            if a > b: a //= 2
            else: b //= 2
            d += 1
        out.append(d)
    return out

def cycle_len_b(n, queries):
    out = []
    for a, b in queries:
        anc = {}; x = a; k = 0
        while x: anc[x] = k; x //= 2; k += 1
        y = b; k = 0
        while y not in anc: y //= 2; k += 1
        out.append(anc[y] + k + 1)
    return out

def gen_cyc(n, q):
    N = (1 << n) - 1; out = []
    for _ in range(q):
        a, b = R.sample(range(1, N + 1), 2) if R.random() < .7 else (lambda x: (x, x // 2 if x > 1 else 2 * x))(ri(1, N // 2 if N > 1 else 1))
        out.append([a, b])
    return [n, out]

check(cycle_len, cycle_len_b, lambda: gen_cyc(ri(2, 6), ri(1, 10)), 300)
P(2509, "cycleLengthQueries", [["n", "number"], ["queries", "number[][]"]], "number[]",
"""A complete binary tree has `2ⁿ − 1` nodes labelled `1` to `2ⁿ − 1`. Node 1 is the root, and node `v` (when `v < 2ⁿ⁻¹`) has left child `2·v` and right child `2·v + 1`.

Each query `[a, b]` is answered independently: add an extra edge between `a` and `b`, which creates exactly one cycle; record the number of edges on that cycle; then remove the extra edge. Return the recorded lengths.

Constraints: 2 ≤ n ≤ 30, 1 ≤ queries.length ≤ 600, 1 ≤ a, b ≤ 2ⁿ − 1, a ≠ b.""", cycle_len,
 [[3, [[6, 4], [7, 3], [2, 5]]], [2, [[1, 2]]], [4, [[8, 15], [9, 8]]]] +
 [gen_cyc(ri(2, 10), 30) for _ in range(4)] + [gen_cyc(30, 600), gen_cyc(20, 600)])

# ---------------- 1519 Same Label Subtree Count ----------------
def count_sub(n, edges, labels):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    order = []; par = [-1] * n; seen = [False] * n; seen[0] = True; st = [0]
    while st:
        u = st.pop(); order.append(u)
        for v in g[u]:
            if not seen[v]: seen[v] = True; par[v] = u; st.append(v)
    cnt = [[0] * 26 for _ in range(n)]; ans = [0] * n
    for u in reversed(order):
        c = ord(labels[u]) - 97; cnt[u][c] += 1; ans[u] = cnt[u][c]
        p = par[u]
        if p >= 0:
            cp = cnt[p]; cu = cnt[u]
            for i in range(26): cp[i] += cu[i]
    return ans

def count_sub_b(n, edges, labels):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    dist = [-1] * n; dist[0] = 0; q = deque([0])
    while q:
        u = q.popleft()
        for v in g[u]:
            if dist[v] < 0: dist[v] = dist[u] + 1; q.append(v)
    def under(i):   # nodes whose path to the root passes through i
        res = []
        for v in range(n):
            x = v
            while True:
                if x == i: res.append(v); break
                if x == 0: break
                x = next(y for y in g[x] if dist[y] == dist[x] - 1)
        return res
    return [sum(labels[v] == labels[i] for v in under(i)) for i in range(n)]

def gen_lab(n, abc):
    p = rparent(n); e = [[p[v], v] if R.random() < .5 else [v, p[v]] for v in range(1, n)]
    R.shuffle(e); return [n, e, word(n, abc)]

check(count_sub, count_sub_b, lambda: gen_lab(ri(1, 12), "abc"), 300)
P(1519, "countSubTrees", [["n", "number"], ["edges", "number[][]"], ["labels", "string"]], "number[]",
"""A tree has `n` nodes labelled `0` to `n - 1` and is rooted at node 0. `edges[i] = [a, b]` is an undirected edge, and node `i` carries the lowercase letter `labels[i]`.

For every node `i`, count the nodes in the subtree rooted at `i` (including `i` itself) whose letter equals `labels[i]`. Return these counts as an array indexed by node.

Constraints: 1 ≤ n ≤ 1500, edges.length = n − 1, the edges form a tree, labels has length n and consists of lowercase English letters.""", count_sub,
 [[6, [[0, 1], [0, 2], [1, 3], [3, 4], [2, 5]], "abacab"], [4, [[0, 1], [1, 2], [0, 3]], "bbbb"],
  [5, [[0, 1], [0, 2], [1, 3], [0, 4]], "aabab"], [1, [], "z"]] +
 [gen_lab(ri(2, 40), "abc") for _ in range(4)] + [gen_lab(1500, "abcdefghijklmnopqrstuvwxyz"), gen_lab(600, "ab")])

# ---------------- 2458 Height After Subtree Removal Queries ----------------
def tq(root, queries):
    t = build(root); order = []; tin = {}; tout = {}; dep = []
    def go(nd, d):
        if nd is None: return
        tin[nd[0]] = len(order); order.append(nd[0]); dep.append(d)
        go(nd[1], d + 1); go(nd[2], d + 1); tout[nd[0]] = len(order) - 1
    go(t, 0)
    m = len(order); pre = [0] * (m + 1); suf = [0] * (m + 1)
    for i in range(m): pre[i + 1] = max(pre[i], dep[i])
    for i in range(m - 1, -1, -1): suf[i] = max(suf[i + 1], dep[i])
    return [max(pre[tin[q]], suf[tout[q] + 1]) for q in queries]

def tq_b(root, queries):
    out = []
    for q in queries:
        def h(nd):
            if nd is None or nd[0] == q: return -1
            return 1 + max(h(nd[1]), h(nd[2]))
        out.append(h(build(root)))
    return out

def lab_tree(n):
    t = rtree(n, 0, 0); k = sum(v is not None for v in t); p = R.sample(range(1, k + 1), k); it = iter(p)
    return [None if v is None else next(it) for v in t]

def gen_tq(n, q):
    t = lab_tree(n); vals = [v for v in t if v is not None]
    if len(vals) < 2: t = [1, 2]; vals = [1, 2]
    rest = [v for v in vals if v != t[0]]
    return [t, [R.choice(rest) for _ in range(q)]]

def chain(n):
    out = [1]
    for v in range(2, n + 1): out += ([v, None] if R.random() < .5 else [None, v])
    while out[-1] is None: out.pop()
    return out

check(tq, tq_b, lambda: gen_tq(ri(2, 15), ri(1, 6)), 300)
P(2458, "treeQueries", [["root", "TreeNode"], ["queries", "number[]"]], "number[]",
"""A binary tree has `n` nodes whose values are exactly `1` to `n`, each used once. Each query `queries[i]` names a node value other than the root's. For that query, remove the whole subtree rooted at that node and record the height of what remains, then put the tree back as it was (queries are independent).

The height of a tree is the number of edges on the longest path from the root down to any node. Return the recorded heights.

""" + TREE_NOTE + """

Constraints: 2 ≤ n ≤ 2500, tree height ≤ 800, 1 ≤ queries.length ≤ 1500, each queries[i] is a value in the tree other than the root's.""", tq,
 [[[4, 2, 6, 1, None, 3, 5, None, None, 7], [6, 3, 1]], [[1, 2, 3, 4, 5, 6, 7], [2, 7, 4]], [[1, 2], [2]]] +
 [gen_tq(ri(3, 40), 10) for _ in range(4)] + [gen_tq(2500, 1500)] +
 [(lambda c: [c, R.sample(range(2, 801), 300)])(chain(800))])

# ---------------- 3327 Check if DFS Strings Are Palindromes ----------------
def dfs_pal(parent, s):
    n = len(parent); ch = kids_of(parent)   # children already ascending
    post = []; start = [0] * n; st = [(0, 0)]
    while st:
        u, i = st.pop()
        if i == 0: start[u] = len(post)
        if i < len(ch[u]): st.append((u, i + 1)); st.append((ch[u][i], 0))
        else: post.append(u)
    T = "".join(s[u] for u in post); pos = {u: i for i, u in enumerate(post)}
    t = "^#" + "#".join(T) + "#$"; P_ = [0] * len(t); c = r = 0
    for i in range(1, len(t) - 1):
        if i < r: P_[i] = min(r - i, P_[2 * c - i])
        while t[i + P_[i] + 1] == t[i - P_[i] - 1]: P_[i] += 1
        if i + P_[i] > r: c, r = i, i + P_[i]
    out = []
    for u in range(n):
        a, b = start[u], pos[u]          # substring T[a..b]
        center = a + b + 2               # index in t of the middle
        out.append(P_[center] >= b - a + 1)
    return out

def dfs_pal_b(parent, s):
    ch = kids_of(parent); out = []
    for i in range(len(parent)):
        buf = []
        def dfs(x):
            for y in ch[x]: dfs(y)
            buf.append(s[x])
        dfs(i); w = "".join(buf); out.append(w == w[::-1])
    return out

def gen_pal(n, abc):
    return [rparent(n), word(n, abc)]

check(dfs_pal, dfs_pal_b, lambda: gen_pal(ri(1, 12), R.choice(["a", "ab", "abc"])), 400)
P(3327, "findAnswer", [["parent", "number[]"], ["s", "string"]], "boolean[]",
"""A tree has `n` nodes numbered `0` to `n - 1` and is rooted at node 0; `parent[i]` is the parent of node `i` and `parent[0] = -1`. Node `i` carries the letter `s[i]`.

Define a procedure `dfs(x)` that appends to a shared string `str`: first, for each child `y` of `x` in increasing order of number, call `dfs(y)`; then append `s[x]`.

For every node `i`, start from an empty `str`, call `dfs(i)`, and record whether the resulting `str` is a palindrome. Return the recorded answers as a boolean array indexed by node.

Constraints: 1 ≤ n ≤ 2000, parent[0] = -1, parent describes a valid tree rooted at 0, s has length n and consists of lowercase English letters.""", dfs_pal,
 [[[-1, 0, 0, 1, 1, 2], "aababa"], [[-1, 0, 0, 0, 0], "aabcb"], [[-1], "q"], [[-1, 0, 1, 2], "abba"]] +
 [gen_pal(ri(2, 40), R.choice(["ab", "abc"])) for _ in range(4)] + [gen_pal(2000, "a"), gen_pal(1500, "ab")])

# ---------------- 3590 Kth Smallest Path XOR Sum ----------------
def kxor(par, vals, queries):
    n = len(par); ch = kids_of(par); px = [0] * n; order = [0]
    for u in order:
        for v in ch[u]: px[v] = px[u] ^ vals[v]; order.append(v)
    px[0] = vals[0]
    for u in order[1:]: px[u] = px[par[u]] ^ vals[u]
    byn = defaultdict(list)
    for i, (u, k) in enumerate(queries): byn[u].append((i, k))
    bag = [None] * n; ans = [-1] * len(queries)
    for u in reversed(order):
        big = [px[u]]; bs = {px[u]}
        for v in ch[u]:
            ls, ss = bag[v]
            if len(ls) > len(big): big, ls, bs, ss = ls, big, ss, bs
            for x in ls:
                if x not in bs: bs.add(x); bisect.insort(big, x)
            bag[v] = None
        bag[u] = (big, bs)
        for i, k in byn.get(u, ()):
            ans[i] = big[k - 1] if k <= len(big) else -1
    return ans

def kxor_b(par, vals, queries):
    n = len(par); ch = kids_of(par); out = []
    def pxor(v):
        x = 0
        while v != -1: x ^= vals[v]; v = par[v]
        return x
    for u, k in queries:
        st = [u]; s = set()
        while st:
            v = st.pop(); s.add(pxor(v)); st.extend(ch[v])
        s = sorted(s); out.append(s[k - 1] if k <= len(s) else -1)
    return out

def gen_kx(n, q, hi):
    return [rparent(n), arr(n, 0, hi), [[ri(0, n - 1), ri(1, min(n, 6) if R.random() < .7 else n)] for _ in range(q)]]

check(kxor, kxor_b, lambda: gen_kx(ri(1, 12), ri(1, 6), R.choice([3, 15])), 400)
P(3590, "kthSmallest", [["par", "number[]"], ["vals", "number[]"], ["queries", "number[][]"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n - 1` and is rooted at node 0; `par[i]` is the parent of node `i` and `par[0] = -1`. Node `i` holds the value `vals[i]`.

The *path XOR sum* of a node `u` is the bitwise XOR of the values of all nodes on the path from the root to `u`, both ends included.

Each query `[u, k]` asks: among all nodes in the subtree rooted at `u` (including `u`), collect their path XOR sums, remove duplicates, and sort ascending; what is the `k`-th value (1-indexed)? If there are fewer than `k` distinct values, the answer is -1. Return the answers in order.

Constraints: 1 ≤ n ≤ 1500, par[0] = -1, par describes a valid tree rooted at 0, 0 ≤ vals[i] ≤ 10⁵, 1 ≤ queries.length ≤ 600, 0 ≤ u < n, 1 ≤ k ≤ n.""", kxor,
 [[[-1, 0, 0], [1, 1, 1], [[0, 1], [0, 2], [0, 3]]], [[-1, 0, 1], [5, 2, 7], [[0, 1], [1, 2], [1, 3], [2, 1]]], [[-1], [4], [[0, 1], [0, 2]]]] +
 [gen_kx(ri(2, 40), 10, R.choice([7, 100])) for _ in range(4)] + [gen_kx(1500, 600, 10**5), gen_kx(800, 400, 63)])

# ---------------- 341 Flatten Nested List Iterator ----------------
def flat(s):
    out = []; i = 0; n = len(s)
    while i < n:
        c = s[i]
        if c == "-" or c.isdigit():
            j = i + 1
            while j < n and s[j].isdigit(): j += 1
            out.append(int(s[i:j])); i = j
        else: i += 1
    return out

def flat_b(s):
    def go(x): return [x] if isinstance(x, int) else [y for z in x for y in go(z)]
    return go(json.loads(s))

def rnest(budget, depth=0):
    items = []
    for _ in range(ri(0, 4)):
        if budget[0] <= 0: break
        if R.random() < .35 and depth < 8: items.append(rnest(budget, depth + 1))
        else: items.append(ri(-10**6, 10**6) if R.random() < .3 else ri(-9, 9)); budget[0] -= 1
    return items

def gen_flat(m):
    x = []
    b = [m]
    while b[0] > 0: x.extend(rnest(b) if R.random() < .5 else [ri(-99, 99)]); b[0] -= 1 if R.random() < .1 else 0
    return [json.dumps(x, separators=(",", ":"))]

check(flat, flat_b, lambda: gen_flat(ri(0, 10)), 300)
P(341, "flattenNested", [["nestedList", "string"]], "number[]",
"""A nested list is a list whose elements are either integers or nested lists. The original task is to build an iterator with `next()` and `hasNext()` that yields every integer of a nested list from left to right, at any depth.

Here the nested list is given as a string in bracket notation without spaces, such as `"[1,[2,[3]],[],4]"`. Return the integers in the order the iterator would produce them (that is, the order they appear in the string).

Constraints: 2 ≤ nestedList.length ≤ 1.5·10⁴, the string is a valid nested list, −10⁶ ≤ each integer ≤ 10⁶, nesting depth ≤ 50.""", flat,
 [["[3,[1,2],[[5]],8]"], ["[[-2,[0]],9]"], ["[[],[[]]]"], ["[-5]"], ["[]"]] +
 [gen_flat(ri(3, 30)) for _ in range(4)] + [gen_flat(2500), ["[" * 50 + "7" + "]" * 50]])

# ---------------- 703 Kth Largest Element in a Stream ----------------
def kth(k, nums, adds):
    h = sorted(nums)[-k:] if nums else []; heapq.heapify(h); out = []
    for v in adds:
        if len(h) < k: heapq.heappush(h, v)
        elif v > h[0]: heapq.heapreplace(h, v)
        out.append(h[0])
    return out

def kth_b(k, nums, adds):
    a = list(nums); out = []
    for v in adds: a.append(v); out.append(sorted(a, reverse=True)[k - 1])
    return out

def gen_kth(n, q, lo, hi):
    k = ri(1, n + 1); nums = arr(n, lo, hi)
    if k > n + 1: k = n + 1
    return [k, nums, arr(q, lo, hi)]

check(kth, kth_b, lambda: gen_kth(ri(0, 8), ri(1, 8), -5, 5), 400)
P(703, "kthLargest", [["k", "number"], ["nums", "number[]"], ["adds", "number[]"]], "number[]",
"""Design a tracker for the `k`-th largest score in a growing stream. It starts with the scores in `nums`; then the values in `adds` arrive one at a time. After each arrival, record the `k`-th largest value among all scores so far (counting duplicates separately, so it is the `k`-th element of the sorted-descending list). Return the recorded values.

It is guaranteed that at least `k` scores exist whenever a value is recorded.

Constraints: 1 ≤ k ≤ 300, 0 ≤ nums.length ≤ 1500, k ≤ nums.length + 1, −10⁴ ≤ nums[i], adds[i] ≤ 10⁴, 1 ≤ adds.length ≤ 1500.""", kth,
 [[2, [6, 1, 9], [4, 10, 2, 7]], [1, [], [-3, 2, -1]], [2, [7, 7, 7], [1, 7, 8]]] +
 [gen_kth(ri(1, 20), 15, -20, 20) for _ in range(4)] +
 [[300, arr(1500, -10**4, 10**4), arr(1500, -10**4, 10**4)], [1, arr(500, -10**4, 10**4), arr(1000, -10**4, 10**4)]])

# ---------------- 919 Complete Binary Tree Inserter ----------------
def cbt(root, vals):
    r = troot(root); q = deque([r]); cand = deque()
    while q:
        nd = q.popleft()
        if not nd.left or not nd.right: cand.append(nd)
        for c in (nd.left, nd.right):
            if c: q.append(c)
    out = []
    for v in vals:
        p = cand[0]; nd = TreeNode(v)
        if not p.left: p.left = nd
        else: p.right = nd; cand.popleft()
        cand.append(nd); out.append(p.val)
    return out

def cbt_b(root, vals):
    a = list(root); out = []
    for v in vals: a.append(v); out.append(a[(len(a) - 2) // 2])
    return out

check(cbt, cbt_b, lambda: [arr(ri(1, 15), 0, 9), arr(ri(1, 10), 0, 9)], 300)
P(919, "cbtInsert", [["root", "TreeNode"], ["vals", "number[]"]], "number[]",
"""A complete binary tree has every level full except possibly the last, whose nodes are packed as far left as possible.

You are given a complete binary tree `root` and a list of values to insert one after another. Each insertion adds a new node holding the value so that the tree stays complete (the new node takes the leftmost free position on the last level, or starts a new level). For each insertion, record the value of the new node's parent. Return the recorded values.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 1000, the input tree is complete, 0 ≤ node values, vals[i] ≤ 5000, 1 ≤ vals.length ≤ 1500.""", cbt,
 [[[10, 20], [30, 40]], [[1, 2, 3, 4, 5], [6, 7, 8]], [[5], [6, 7, 8]]] +
 [[arr(ri(1, 30), 0, 5000), arr(ri(1, 20), 0, 5000)] for _ in range(4)] +
 [[arr(1000, 0, 5000), arr(1500, 0, 5000)], [[0], arr(1500, 0, 5000)]])

# ---------------- 1586 Binary Search Tree Iterator II ----------------
def bst2(root, ops):
    r = troot(root); st = []; cache = []; pos = -1; out = []
    def push(nd):
        while nd: st.append(nd); nd = nd.left
    push(r)
    for op in ops:
        if op == "hasNext": out.append(1 if pos + 1 < len(cache) or st else 0)
        elif op == "hasPrev": out.append(1 if pos > 0 else 0)
        elif op == "next":
            pos += 1
            if pos == len(cache):
                nd = st.pop(); push(nd.right); cache.append(nd.val)
            out.append(cache[pos])
        else:
            pos -= 1; out.append(cache[pos])
    return out

def bst2_b(root, ops):
    vals = []
    def go(nd):
        if nd: go(nd[1]); vals.append(nd[0]); go(nd[2])
    go(build(root)); p = -1; out = []
    for op in ops:
        if op == "hasNext": out.append(int(p < len(vals) - 1))
        elif op == "hasPrev": out.append(int(p > 0))
        elif op == "next": p += 1; out.append(vals[p])
        else: p -= 1; out.append(vals[p])
    return out

def gen_bst2(n, q, hi):
    t = rbst(n, 0, hi); p = -1; ops = []
    for _ in range(q):
        ch = ["hasNext", "hasPrev"]
        if p < n - 1: ch += ["next"] * 3
        if p > 0: ch += ["prev"] * 2
        o = R.choice(ch); ops.append(o)
        p += 1 if o == "next" else -1 if o == "prev" else 0
    return [t, ops]

check(bst2, bst2_b, lambda: gen_bst2(ri(1, 10), ri(1, 15), 30), 300)
P(1586, "bstIterator", [["root", "TreeNode"], ["ops", "string[]"]], "number[]",
"""Simulate a two-way iterator over the in-order (ascending) sequence of a binary search tree. The iterator's pointer starts just before the smallest element. Each operation in `ops` is one of:

- `"hasNext"`: output 1 if there is an element after the pointer, else 0.
- `"next"`: move the pointer one element forward and output the element it now points to.
- `"hasPrev"`: output 1 if there is an element before the one the pointer is on, else 0.
- `"prev"`: move the pointer one element back and output the element it now points to.

Every `next` and `prev` is valid when called. Return the outputs.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 1000, 0 ≤ node values ≤ 10⁶, values are distinct and form a valid BST, 1 ≤ ops.length ≤ 1100.""", bst2,
 [[[8, 4, 12, 2, 6], ["hasPrev", "next", "next", "next", "prev", "hasPrev", "prev", "next", "next", "next", "next", "hasNext", "prev"]],
  [[2, 1], ["hasPrev", "next", "hasPrev", "next", "hasPrev", "hasNext", "prev"]], [[5], ["hasNext", "next", "hasNext", "hasPrev"]]] +
 [gen_bst2(ri(2, 30), 30, 100) for _ in range(4)] + [gen_bst2(1000, 1100, 10**6), gen_bst2(300, 700, 1000)])

# ---------------- 1600 Throne Inheritance ----------------
def throne(ops, args):
    ch = defaultdict(list); dead = set(); king = None; out = []
    for op, a in zip(ops, args):
        if op == "ThroneInheritance": king = a[0]
        elif op == "birth": ch[a[0]].append(a[1])
        elif op == "death": dead.add(a[0])
        else:
            res = []; st = [king]
            while st:
                u = st.pop()
                if u not in dead: res.append(u)
                st.extend(reversed(ch[u]))
            out.append(res)
    return out

def throne_b(ops, args):
    par = {}; kids = defaultdict(list); dead = set(); king = None; out = []
    for op, a in zip(ops, args):
        if op == "ThroneInheritance": king = a[0]
        elif op == "birth": par[a[1]] = a[0]; kids[a[0]].append(a[1])
        elif op == "death": dead.add(a[0])
        else:
            order = [king]; inset = {king}
            def succ(x):
                for c in kids[x]:
                    if c not in inset: return c
                return None if x == king else succ(par[x])
            x = king
            while True:
                x = succ(x)
                if x is None: break
                order.append(x); inset.add(x)
            out.append([p for p in order if p not in dead])
    return out

def gen_throne(q, gets=0.15):
    names = set(); cnt = [0]
    def nm():
        while True:
            s = word(ri(1, 5), "abcdefghijklmnopqrstuvwxyz")
            if s not in names: names.add(s); return s
    king = nm(); alive = [king]; ops = ["ThroneInheritance"]; args = [[king]]
    for _ in range(q - 1):
        t = R.random()
        if t < gets or not alive: ops.append("getInheritanceOrder"); args.append([])
        elif t < 0.8 or len(alive) == 1:
            p = R.choice(alive[-8:] if R.random() < .5 else alive); c = nm(); alive.append(c)
            ops.append("birth"); args.append([p, c])
        else:
            d = alive.pop(ri(0, len(alive) - 1)); ops.append("death"); args.append([d])
    ops.append("getInheritanceOrder"); args.append([])
    return [ops, args]

check(throne, throne_b, lambda: gen_throne(ri(2, 20), .2), 300)
P(1600, "throneInheritance", [["ops", "string[]"], ["args", "string[][]"]], "string[][]",
"""Simulate a royal family's line of succession. `ops[i]` is an operation and `args[i]` its arguments:

- `"ThroneInheritance"` with `[kingName]`: the family starts with just the king. Always the first operation.
- `"birth"` with `[parentName, childName]`: `childName` is born as the youngest child of `parentName`, who is alive.
- `"death"` with `[name]`: that person dies (they keep their place in the family tree).
- `"getInheritanceOrder"` with `[]`: produce the current order of inheritance.

The order of inheritance lists the king first; after any person comes, recursively, the full line of their oldest child, then the full line of their next oldest child, and so on (a preorder walk of the family tree with children in birth order). Dead people are left out of the produced list, but their descendants keep their places.

Return the lists produced by the `getInheritanceOrder` operations, in order.

Constraints: 1 ≤ ops.length ≤ 1000, names are distinct strings of 1 to 5 lowercase letters, every name in `death` has been born (or is the king) and is alive, at most 10 calls to getInheritanceOrder.""", throne,
 [[["ThroneInheritance", "birth", "birth", "birth", "birth", "getInheritanceOrder", "death", "getInheritanceOrder"],
   [["king"], ["king", "ann"], ["king", "bob"], ["ann", "cat"], ["bob", "dan"], [], ["ann"], []]],
  [["ThroneInheritance", "death", "birth", "getInheritanceOrder"], [["rex"], ["rex"], ["rex", "amy"], []]],
  [["ThroneInheritance", "getInheritanceOrder"], [["solo"], []]]] +
 [gen_throne(ri(5, 30), .15) for _ in range(4)] + [gen_throne(900, 0.0), gen_throne(350, 0.004)])

# ---------------- 1628 Expression Tree ----------------
def tdiv(a, b):
    q = abs(a) // abs(b)
    return q if (a >= 0) == (b > 0) else -q

def exptree(postfix):
    st = []
    for t in postfix:
        if t in "+-*/":
            b = st.pop(); a = st.pop()
            st.append(a + b if t == "+" else a - b if t == "-" else a * b if t == "*" else tdiv(a, b))
        else: st.append(int(t))
    return st[0]

def exptree_b(postfix):
    # build a tree recursively from the end of the postfix list, then evaluate
    it = [len(postfix) - 1]
    def parse():
        t = postfix[it[0]]; it[0] -= 1
        if t in "+-*/":
            r = parse(); l = parse(); return (t, l, r)
        return int(t)
    def ev(x):
        if isinstance(x, int): return x
        a, b = ev(x[1]), ev(x[2])
        if x[0] == "/": return int(a / b) if abs(a) < 2**50 else tdiv(a, b)
        return {"+": a + b, "-": a - b, "*": a * b}[x[0]]
    return ev(parse())

def gen_exp(nops, hi):
    while True:
        def mk(k):
            if k == 0: return [str(ri(1, hi))], None
            a = ri(0, k - 1); L, _ = mk(a); Rr, _ = mk(k - 1 - a)
            return L + Rr + [R.choice("+-*/" if R.random() < .7 else "+-")], None
        toks, _ = mk(nops); st = []; ok = True
        for t in toks:
            if t in "+-*/":
                b = st.pop(); a = st.pop()
                if t == "/" and b == 0: ok = False; break
                v = a + b if t == "+" else a - b if t == "-" else a * b if t == "*" else tdiv(a, b)
                if abs(v) > 10**9: ok = False; break
                st.append(v)
            else: st.append(int(t))
        if ok: return [toks]

check(exptree, exptree_b, lambda: gen_exp(ri(0, 8), 9), 400)
assert exptree(["3", "4", "+", "2", "*", "7", "/"]) == 2 and exptree(["1", "8", "-", "3", "/"]) == -2
P(1628, "expTree", [["postfix", "string[]"]], "number",
"""An arithmetic expression is given in postfix order: `postfix` lists operands (positive integers) and the operators `+`, `-`, `*`, `/`, where each operator applies to the two values produced just before it (the earlier one is the left operand). The original task asks you to build the binary expression tree (operands at leaves, operators at internal nodes) and give it an `evaluate` method.

Build the tree and return the value of the expression. Division truncates toward zero (for example, −7 / 3 = −2).

Constraints: 1 ≤ postfix.length < 100, postfix.length is odd, postfix is a valid expression, 1 ≤ each operand ≤ 10⁵, no division by zero, and every intermediate result has absolute value at most 10⁹.""", exptree,
 [[["6", "2", "-", "5", "*"]], [["9", "2", "3", "*", "+", "4", "/"]], [["1", "8", "-", "3", "/"]], [["42"]]] +
 [gen_exp(ri(2, 10), 20) for _ in range(4)] + [gen_exp(49, 100000), gen_exp(49, 9)])

# ---------------- 1993 Operations on Tree ----------------
def locking(parent, ops, args):
    n = len(parent); ch = kids_of(parent); lk = [0] * n; out = []
    for op, (num, user) in zip(ops, args):
        if op == "lock":
            ok = lk[num] == 0
            if ok: lk[num] = user
        elif op == "unlock":
            ok = lk[num] == user
            if ok: lk[num] = 0
        else:
            ok = lk[num] == 0; p = parent[num]
            while ok and p != -1:
                if lk[p]: ok = False
                p = parent[p]
            if ok:
                found = []; st = list(ch[num])
                while st:
                    v = st.pop()
                    if lk[v]: found.append(v)
                    st.extend(ch[v])
                ok = bool(found)
                for v in found: lk[v] = 0
                if ok: lk[num] = user
        out.append(ok)
    return out

def locking_b(parent, ops, args):
    n = len(parent); lk = {}; out = []
    def anc(a, v):   # a is a proper ancestor of v
        v = parent[v]
        while v != -1:
            if v == a: return True
            v = parent[v]
        return False
    for op, (num, user) in zip(ops, args):
        if op == "lock":
            ok = num not in lk
            if ok: lk[num] = user
        elif op == "unlock":
            ok = lk.get(num) == user
            if ok: del lk[num]
        else:
            desc = [v for v in lk if anc(num, v)]
            ok = num not in lk and not any(anc(v, num) for v in lk) and bool(desc)
            if ok:
                for v in desc: del lk[v]
                lk[num] = user
        out.append(ok)
    return out

def gen_lock(n, q, users):
    p = rparent(n); ops = []; args = []
    for _ in range(q):
        ops.append(R.choice(["lock", "lock", "unlock", "upgrade"])); args.append([ri(0, n - 1), ri(1, users)])
    return [p, ops, args]

check(locking, locking_b, lambda: gen_lock(ri(1, 10), ri(1, 20), 3), 400)
P(1993, "lockingTree", [["parent", "number[]"], ["ops", "string[]"], ["args", "number[][]"]], "boolean[]",
"""A tree has `n` nodes numbered `0` to `n - 1` and is rooted at node 0; `parent[i]` is the parent of node `i` and `parent[0] = -1`. Every node starts unlocked. Process the operations `ops[i]` with arguments `args[i] = [num, user]` in order, and output for each whether it succeeded:

- `"lock"`: succeeds if node `num` is unlocked; it then becomes locked by `user`.
- `"unlock"`: succeeds if node `num` is currently locked by this same `user`; it then becomes unlocked.
- `"upgrade"`: succeeds only if node `num` is unlocked, at least one of its descendants is locked (by any user), and none of its ancestors is locked. It then locks `num` by `user` and unlocks all of its descendants.

A failed operation changes nothing. Return the list of results.

Constraints: 2 ≤ n ≤ 1500, parent[0] = -1, parent describes a valid tree rooted at 0, 0 ≤ num < n, 1 ≤ user ≤ 10⁴, 1 ≤ ops.length ≤ 550.""", locking,
 [[[-1, 0, 0, 1, 2], ["lock", "lock", "upgrade", "unlock", "upgrade", "lock"], [[3, 1], [4, 2], [1, 5], [1, 5], [0, 6], [0, 1]]],
  [[-1, 0, 1], ["lock", "upgrade", "upgrade", "unlock", "lock"], [[2, 1], [2, 3], [0, 4], [0, 1], [2, 7]]],
  [[-1, 0], ["upgrade", "lock", "lock", "unlock"], [[0, 1], [1, 9], [1, 9], [1, 8]]]] +
 [gen_lock(ri(2, 20), 25, 3) for _ in range(4)] + [gen_lock(1500, 550, 10**4), gen_lock(300, 500, 3)])

dump(__file__)

from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

# ---------- general rooted-tree helpers ----------
def rpar(n, deep=False):
    """random parent array, root 0 (parent[0] = -1), labels 1..n-1 shuffled; height <= 1000"""
    raw = [-1] + [(ri(max(0, i - 2), i - 1) if deep else ri(0, i - 1)) for i in range(1, n)]
    perm = [0] + R.sample(range(1, n), n - 1)
    par = [-1] * n
    for i in range(1, n): par[perm[i]] = perm[raw[i]]
    d = [0] * n
    for i in range(1, n): d[i] = d[raw[i]] + 1
    assert max(d) <= 1000
    return par

def p2e(par, w=None):
    es = []
    for i in range(1, len(par)):
        e = [i, par[i]] if R.random() < .5 else [par[i], i]
        if w: e.append(ri(*w))
        es.append(e)
    R.shuffle(es)
    return es

def root_tree(n, edges):
    """returns (parent, order(preorder), weight to parent) for a tree rooted at 0"""
    adj = [[] for _ in range(n)]
    for e in edges:
        w = e[2] if len(e) > 2 else 0
        adj[e[0]].append((e[1], w)); adj[e[1]].append((e[0], w))
    par = [-1] * n; pw = [0] * n; order = []; st = [0]; seen = [False] * n; seen[0] = True
    while st:
        u = st.pop(); order.append(u)
        for v, w in adj[u]:
            if not seen[v]: seen[v] = True; par[v] = u; pw[v] = w; st.append(v)
    return par, order, pw, adj

def ancestors(par, i):
    out = []; i = par[i]
    while i != -1: out.append(i); i = par[i]
    return out

# ---------------- 1766 Tree of Coprimes ----------------
COP = {v: [w for w in range(1, 51) if math.gcd(v, w) == 1] for v in range(1, 51)}
def coprimes(nums, edges):
    n = len(nums); _, _, _, adj = root_tree(n, edges)
    stacks = [[] for _ in range(51)]; ans = [-1] * n
    st = [(0, -1, 0, False)]
    while st:
        u, p, d, out = st.pop()
        if out: stacks[nums[u]].pop(); continue
        best = -1; bd = -1
        for w in COP[nums[u]]:
            if stacks[w] and stacks[w][-1][0] > bd: bd, best = stacks[w][-1]
        ans[u] = best
        stacks[nums[u]].append((d, u)); st.append((u, p, d, True))
        for v, _ in adj[u]:
            if v != p: st.append((v, u, d + 1, False))
    return ans
def coprimes_b(nums, edges):
    par = root_tree(len(nums), edges)[0]
    return [next((a for a in ancestors(par, i) if math.gcd(nums[i], nums[a]) == 1), -1) for i in range(len(nums))]
def g1766(n, hi=50, deep=False):
    return [arr(n, 1, hi), p2e(rpar(n, deep))]
check(coprimes, coprimes_b, lambda: g1766(ri(1, 12), R.choice([6, 12, 50])))
P(1766, "getCoprimes", [["nums", "number[]"], ["edges", "number[][]"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n − 1` and is rooted at node 0. Node `i` holds the value `nums[i]`, and `edges` lists the `n − 1` undirected edges `[u, v]`.

For each node `i`, find its closest proper ancestor `a` (a node strictly above it on the path to the root) such that `gcd(nums[i], nums[a]) = 1`. Return an array whose `i`-th entry is that ancestor, or `-1` if no such ancestor exists.

Constraints: 1 ≤ n ≤ 1200, 1 ≤ nums[i] ≤ 50, edges form a tree.""", coprimes,
 [[[2, 3, 3, 2], [[0, 1], [1, 2], [1, 3]]], [[5, 6, 10, 2, 3, 6, 15], [[0, 1], [0, 2], [1, 3], [1, 4], [2, 5], [2, 6]]], [[7], []],
  [[4, 6, 8, 10], [[0, 1], [1, 2], [2, 3]]], [[1, 1, 1], [[0, 1], [0, 2]]]]
 + [g1766(ri(5, 200), R.choice([10, 50])) for _ in range(4)] + [g1766(1200), g1766(700, 50, True)])

# ---------------- 3331 Find Subtree Sizes After Changes ----------------
def subsizes(parent, s):
    n = len(parent); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[parent[i]].append(i)
    newp = parent[:]; last = {}; st = [(0, False, None)]; order = []
    while st:
        u, out, old = st.pop()
        if out:
            if old is None: del last[s[u]]
            else: last[s[u]] = old
            continue
        order.append(u)
        if u and s[u] in last: newp[u] = last[s[u]]
        st.append((u, True, last.get(s[u]))); last[s[u]] = u
        for v in ch[u]: st.append((v, False, None))
    # new parent is always an ancestor in the old tree, so reverse preorder works
    sz = [1] * n
    for u in reversed(order):
        if u: sz[newp[u]] += sz[u]
    return sz
def subsizes_b(parent, s):
    n = len(parent); newp = parent[:]
    for x in range(1, n):
        y = next((a for a in ancestors(parent, x) if s[a] == s[x]), None)
        if y is not None: newp[x] = y
    sz = [0] * n
    for x in range(n):
        y = x
        while y != -1: sz[y] += 1; y = newp[y]
    return sz
def g3331(n, abc="ab", deep=False): return [rpar(n, deep), word(n, abc)]
check(subsizes, subsizes_b, lambda: g3331(ri(1, 12), R.choice(["ab", "abc", "a"])))
P(3331, "findSubtreeSizes", [["parent", "number[]"], ["s", "string"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n − 1`, rooted at node 0; `parent[i]` is the parent of node `i` and `parent[0] = −1`. Node `i` carries the letter `s[i]`.

Change the tree as follows, doing it for all nodes `x` from 1 to `n − 1` at the same time, based on the original tree: let `y` be the closest proper ancestor of `x` with `s[y] = s[x]`. If such a `y` exists, remove the edge between `x` and its parent and make `y` the new parent of `x`. Otherwise leave `x` where it is.

Return an array whose `i`-th entry is the number of nodes in the subtree of node `i` in the changed tree (counting `i` itself).

Constraints: 1 ≤ n ≤ 3000, parent describes a valid tree rooted at 0, s consists of lowercase English letters.""", subsizes,
 [[[-1, 0, 0, 1, 1, 1], "abaabc"], [[-1, 0, 4, 0, 1], "abbba"], [[-1], "z"],
  [[-1, 0, 1, 2, 3], "aaaaa"], [[-1, 0, 1, 2], "abcd"]]
 + [g3331(ri(5, 200), R.choice(["ab", "abc", "abcde"])) for _ in range(4)] + [g3331(3000, "abcdefghij"), g3331(1000, "abc", True)])

# ---------------- 3425 / 3486 Longest Special Path (I, II) ----------------
def special(edges, nums, allow):
    """allow = number of values that may appear twice (0 or 1)"""
    n = len(nums); _, _, _, adj = root_tree(n, edges)
    dist = []; last = {}; best = [0, 1]
    st = [(0, -1, 0, -1, -1, False, None)]   # node, parent, dist, a, b (top-2 pair lefts), exit flag, old last
    while st:
        u, p, d, a, b, out, old = st.pop()
        if out:
            dist.pop()
            if old is None: del last[nums[u]]
            else: last[nums[u]] = old
            continue
        dep = len(dist); dist.append(d)
        pl = last.get(nums[u])
        if pl is not None:
            if pl > a: a, b = pl, a
            elif pl > b: b = pl
        start = (b if allow else a) + 1
        j = min(dep, bisect.bisect_right(dist, dist[start]) - 1)   # skip leading zero-length edges
        L, k = d - dist[j], dep - j + 1
        if L > best[0] or (L == best[0] and k < best[1]): best = [L, k]
        st.append((u, p, d, a, b, True, pl)); last[nums[u]] = dep
        for v, w in adj[u]:
            if v != p: st.append((v, u, d + w, a, b, False, None))
    return best
def special_b(edges, nums, allow):
    n = len(nums); par, _, pw, _ = root_tree(n, edges); best = [0, 1]
    for x in range(n):
        cnt = Counter([nums[x]]); L = 0; k = 1; y = x
        while par[y] != -1:
            L += pw[y]; y = par[y]; cnt[nums[y]] += 1; k += 1
            if max(cnt.values()) > 2 or sum(1 for c in cnt.values() if c == 2) > allow: break
            if L > best[0] or (L == best[0] and k < best[1]): best = [L, k]
    return best
def sp1(edges, nums): return special(edges, nums, 0)
def sp2(edges, nums): return special(edges, nums, 1)
def g_sp(n, hv, wl=0, wh=1000, deep=False): return [p2e(rpar(n, deep), (wl, wh)), arr(n, 0, hv)]
for allow in (0, 1):
    check(lambda e, v: special(e, v, allow), lambda e, v: special_b(e, v, allow),
          lambda: g_sp(ri(1, 12), R.choice([2, 4, 8]), R.choice([0, 1]), R.choice([1, 5])), 400)
P(3425, "longestSpecialPath", [["edges", "number[][]"], ["nums", "number[]"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n − 1` and is rooted at node 0. Each entry `[u, v, length]` of `edges` is an undirected edge of the given length, and node `i` holds the value `nums[i]`.

A special path is a downward path, from a node to one of its descendants (or a single node), on which all node values are different. Its length is the sum of its edge lengths.

Return `[L, k]`, where `L` is the largest length of a special path and `k` is the fewest nodes among special paths of length `L`.

Constraints: 1 ≤ n ≤ 900, 1 ≤ length ≤ 1000, 0 ≤ nums[i] ≤ 5·10⁴, edges form a tree.""", sp1,
 [[[[0, 1, 2], [1, 2, 3], [1, 3, 5], [3, 4, 4]], [2, 1, 2, 1, 3]], [[[1, 0, 8]], [2, 2]], [[], [9]],
  [[[0, 1, 0], [1, 2, 0]], [1, 2, 3]], [[[0, 1, 4], [0, 2, 4]], [5, 6, 7]]]
 + [g_sp(ri(5, 200), R.choice([5, 30]), 1, R.choice([3, 1000])) for _ in range(4)] + [g_sp(900, 300, 1), g_sp(700, 50000, 1, 1000, True)])

P(3486, "longestSpecialPath", [["edges", "number[][]"], ["nums", "number[]"]], "number[]",
"""A tree has `n` nodes numbered `0` to `n − 1` and is rooted at node 0. Each entry `[u, v, length]` of `edges` is an undirected edge of the given length, and node `i` holds the value `nums[i]`.

A special path is a downward path, from a node to one of its descendants (or a single node), on which at most one value appears twice and every other value appears at most once. (No value may appear three times.) Its length is the sum of its edge lengths.

Return `[L, k]`, where `L` is the largest length of a special path and `k` is the fewest nodes among special paths of length `L`.

Constraints: 1 ≤ n ≤ 900, 1 ≤ length ≤ 1000, 0 ≤ nums[i] ≤ 5·10⁴, edges form a tree.""", sp2,
 [[[[0, 1, 1], [1, 2, 3], [1, 3, 1], [2, 4, 6], [4, 7, 2], [3, 5, 2], [3, 6, 5], [6, 8, 3]], [1, 1, 0, 3, 1, 2, 1, 1, 0]], [[[1, 0, 3], [0, 2, 4], [0, 3, 5]], [1, 1, 0, 2]], [[], [4]],
  [[[0, 1, 5], [1, 2, 5], [2, 3, 5]], [7, 7, 7, 7]], [[[0, 1, 2], [1, 2, 2], [2, 3, 2], [3, 4, 2]], [1, 2, 1, 2, 3]]]
 + [g_sp(ri(5, 200), R.choice([5, 30]), 1, R.choice([3, 1000])) for _ in range(4)] + [g_sp(900, 300, 1), g_sp(700, 400, 1, 1000, True)])

# ---------------- 3715 Sum of Perfect Square Ancestors ----------------
SPF = list(range(100001))
for i in range(2, 317):
    if SPF[i] == i:
        for j in range(i * i, 100001, i):
            if SPF[j] == j: SPF[j] = i
def kern(x):
    k = 1
    while x > 1:
        p = SPF[x]; c = 0
        while x % p == 0: x //= p; c ^= 1
        if c: k *= p
    return k
def sqanc(n, edges, nums):
    _, _, _, adj = root_tree(n, edges); ks = [kern(v) for v in nums]
    cnt = Counter(); tot = 0; st = [(0, -1, False)]
    while st:
        u, p, out = st.pop()
        if out: cnt[ks[u]] -= 1; continue
        tot += cnt[ks[u]]; cnt[ks[u]] += 1; st.append((u, p, True))
        for v, _ in adj[u]:
            if v != p: st.append((v, u, False))
    return tot
def sqanc_b(n, edges, nums):
    par = root_tree(n, edges)[0]; t = 0
    for i in range(n):
        for a in ancestors(par, i):
            q = nums[i] * nums[a]
            if math.isqrt(q) ** 2 == q: t += 1
    return t
def g3715(n, hi, deep=False): return [n, p2e(rpar(n, deep)), arr(n, 1, hi)]
check(sqanc, sqanc_b, lambda: g3715(ri(1, 12), R.choice([9, 30, 100])))
P(3715, "sumOfAncestors", [["n", "number"], ["edges", "number[][]"], ["nums", "number[]"]], "number",
"""A tree has `n` nodes numbered `0` to `n − 1` and is rooted at node 0; `edges` lists its `n − 1` undirected edges. Node `i` holds the value `nums[i]`.

For every node `i`, let `t(i)` be the number of proper ancestors `a` of `i` (nodes strictly above `i` on its path to the root) for which `nums[i] · nums[a]` is a perfect square. Return the sum of `t(i)` over all nodes.

Constraints: 1 ≤ n ≤ 1200, 1 ≤ nums[i] ≤ 10⁵, edges form a tree.""", sqanc,
 [[3, [[0, 1], [1, 2]], [2, 8, 2]], [4, [[0, 1], [0, 2], [1, 3]], [1, 4, 9, 2]], [1, [], [7]],
  [5, [[0, 1], [1, 2], [2, 3], [3, 4]], [3, 3, 3, 3, 3]], [3, [[0, 1], [0, 2]], [2, 3, 5]]]
 + [g3715(ri(5, 200), R.choice([20, 100])) for _ in range(4)] + [g3715(1200, 100000), g3715(700, 50, True)])

# ---------------- binary tree generators ----------------
def tshape(n, kind):
    """trees of given shape with random values: 'left'/'right' skewed chain, 'zig'"""
    root = TreeNode(ri(0, 9)); cur = root
    for i in range(n - 1):
        nd = TreeNode(ri(0, 9)); side = kind if kind != "zig" else ("left" if i % 2 else "right")
        if side == "left": cur.left = nd
        else: cur.right = nd
        cur = nd
    return tlist(root)
def tdepth(a):
    def f(nd): return 0 if not nd else 1 + max(f(nd[1]), f(nd[2]))
    return f(build(a))
def btree(n, lo, hi):
    while True:
        t = rtree(n, lo, hi) if n else []
        if tdepth(t) <= 1000: return t

# ---------------- 104 Maximum Depth ----------------
def maxdepth(root):
    return tdepth(root)
def maxdepth_b(root):
    r = troot(root); d = 0; q = [r] if r else []
    while q: d += 1; q = [c for x in q for c in (x.left, x.right) if c]
    return d
check(maxdepth, maxdepth_b, lambda: [btree(ri(0, 15), 0, 9)])
P(104, "maxDepth", [["root", "TreeNode"]], "number",
"""Return the maximum depth of a binary tree: the number of nodes on the longest path from the root down to a leaf. An empty tree has depth 0.

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 3000, −100 ≤ val ≤ 100, height ≤ 1000.""", maxdepth,
 [[[3, 9, 20, None, None, 15, 7]], [[1, None, 2]], [[]], [[5]], [tshape(1000, "left")], [tshape(500, "zig")]]
 + [[btree(ri(1, 300), -100, 100)] for _ in range(4)] + [[btree(3000, -100, 100)]])

# ---------------- 110 Balanced Binary Tree ----------------
def balanced(root):
    def f(nd):
        if not nd: return 0
        l, r = f(nd[1]), f(nd[2])
        if l < 0 or r < 0 or abs(l - r) > 1: return -1
        return 1 + max(l, r)
    return f(build(root)) >= 0
def balanced_b(root):
    def ok(nd): return not nd or (abs(tdepth_n(nd[1]) - tdepth_n(nd[2])) <= 1 and ok(nd[1]) and ok(nd[2]))
    def tdepth_n(nd): return 0 if not nd else 1 + max(tdepth_n(nd[1]), tdepth_n(nd[2]))
    return ok(build(root))
def balgen(n, lo=-100, hi=100):
    """random height-balanced tree (AVL-like shape) with n nodes"""
    def mk(n):
        if n == 0: return None
        l = (n - 1) // 2 + (R.random() < .5 and (n - 1) % 2)
        return TreeNode(ri(lo, hi), mk(l), mk(n - 1 - l))
    return tlist(mk(n))
check(balanced, balanced_b, lambda: [R.choice([btree(ri(0, 12), 0, 9), balgen(ri(0, 15), 0, 9)])], 400)
P(110, "isBalanced", [["root", "TreeNode"]], "boolean",
"""A binary tree is height-balanced if, at every node, the heights of the left and right subtrees differ by at most 1. Return whether the given tree is height-balanced. The empty tree is balanced.

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 3000, −10⁴ ≤ val ≤ 10⁴, height ≤ 1000.""", balanced,
 [[[3, 9, 20, None, None, 15, 7]], [[1, 2, 2, 3, 3, None, None, 4, 4]], [[]], [[1]], [[1, 2]], [[1, 2, None, 3]],
  [[1, 2, 2, 3, None, None, 3, 4, None, None, 4]], [balgen(3000, -10000, 10000)], [balgen(800)]]
 + [[btree(ri(1, 30), -100, 100)] for _ in range(3)] + [[tshape(800, "zig")]])

# ---------------- 111 Minimum Depth ----------------
def mindepth(root):
    def f(nd):
        if not nd: return 0
        if not nd[1] or not nd[2]: return 1 + f(nd[1] or nd[2])
        return 1 + min(f(nd[1]), f(nd[2]))
    return f(build(root))
def mindepth_b(root):
    r = troot(root)
    if not r: return 0
    q = deque([(r, 1)])
    while q:
        x, d = q.popleft()
        if not x.left and not x.right: return d
        for c in (x.left, x.right):
            if c: q.append((c, d + 1))
check(mindepth, mindepth_b, lambda: [btree(ri(0, 15), 0, 9)])
P(111, "minDepth", [["root", "TreeNode"]], "number",
"""Return the minimum depth of a binary tree: the number of nodes on the shortest path from the root down to a leaf (a node with no children). An empty tree has depth 0.

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 2000, −1000 ≤ val ≤ 1000, height ≤ 1000.""", mindepth,
 [[[3, 9, 20, None, None, 15, 7]], [[2, None, 3, None, 4, None, 5, None, 6]], [[]], [[1]], [[1, 2]], [tshape(1000, "right")]]
 + [[btree(ri(1, 300), -1000, 1000)] for _ in range(4)] + [[btree(2000, -1000, 1000)], [balgen(2000, -1000, 1000)]])

# ---------------- 250 Count Univalue Subtrees ----------------
def univ(root):
    c = [0]
    def f(nd):
        if not nd: return True
        l, r = f(nd[1]), f(nd[2])
        if l and r and (not nd[1] or nd[1][0] == nd[0]) and (not nd[2] or nd[2][0] == nd[0]): c[0] += 1; return True
        return False
    f(build(root)); return c[0]
def univ_b(root):
    def vals(nd): return [] if not nd else [nd[0]] + vals(nd[1]) + vals(nd[2])
    def walk(nd): return [] if not nd else [nd] + walk(nd[1]) + walk(nd[2])
    return sum(1 for nd in walk(build(root)) if len(set(vals(nd))) == 1)
check(univ, univ_b, lambda: [btree(ri(0, 15), 0, R.choice([1, 2]))])
P(250, "countUnivalSubtrees", [["root", "TreeNode"]], "number",
"""A univalue subtree is a subtree (a node together with all of its descendants) in which every node has the same value. Return how many univalue subtrees the binary tree has. The empty tree has none.

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 3000, −1000 ≤ val ≤ 1000, height ≤ 1000.""", univ,
 [[[5, 1, 5, 5, 5, None, 5]], [[5, 5, 5, 5, 5, None, 5]], [[]], [[1]], [[1, 1, 2]], [[2, 2, 2, 2, 2, 2, 2]]]
 + [[btree(ri(1, 300), 0, R.choice([1, 2]))] for _ in range(4)] + [[btree(3000, 0, 1)], [btree(2000, -1000, 1000)]])

# ---------------- 366 Find Leaves ----------------
def findleaves(root):
    out = []
    def f(nd):
        if not nd: return 0
        h = max(f(nd[1]), f(nd[2]))
        if h == len(out): out.append([])
        out[h].append(nd[0]); return h + 1
    f(build(root)); return out
def findleaves_b(root):
    t = build(root); out = []
    def strip(nd, acc):
        if not nd: return None
        if not nd[1] and not nd[2]: acc.append(nd[0]); return None
        nd[1] = strip(nd[1], acc); nd[2] = strip(nd[2], acc); return nd
    while t:
        acc = []; t = strip(t, acc); out.append(acc)
    return out
check(findleaves, findleaves_b, lambda: [btree(ri(1, 15), 0, 9)])
P(366, "findLeaves", [["root", "TreeNode"]], "number[][]",
"""Repeatedly remove all current leaves of a binary tree until the tree is empty. A node becomes a leaf once both of its children have been removed.

Return the values removed in each round, one list per round in order. Within a round, list the leaves from left to right.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 2500, −100 ≤ val ≤ 100, height ≤ 1000.""", findleaves,
 [[[1, 2, 3, 4, 5]], [[1]], [[1, None, 2, 3]], [[1, 2, 3, 4, None, 5, 6, None, 7]], [tshape(300, "zig")]]
 + [[btree(ri(2, 300), -100, 100)] for _ in range(4)] + [[btree(2500, -100, 100)], [balgen(1000)]])

# ---------------- 508 Most Frequent Subtree Sum ----------------
def freqsum(root):
    c = Counter()
    def f(nd):
        if not nd: return 0
        s = nd[0] + f(nd[1]) + f(nd[2]); c[s] += 1; return s
    f(build(root)); m = max(c.values())
    return sorted(k for k, v in c.items() if v == m)
def freqsum_b(root):
    def tot(nd): return 0 if not nd else nd[0] + tot(nd[1]) + tot(nd[2])
    def walk(nd): return [] if not nd else [nd] + walk(nd[1]) + walk(nd[2])
    sums = [tot(nd) for nd in walk(build(root))]; c = Counter(sums); m = max(c.values())
    return sorted(set(s for s in sums if c[s] == m))
check(freqsum, freqsum_b, lambda: [btree(ri(1, 15), -3, 3)])
P(508, "findFrequentTreeSum", [["root", "TreeNode"]], "number[]",
"""The subtree sum of a node is the sum of the values of the node and all of its descendants. Return every subtree sum that occurs the most times among all nodes of the binary tree, in any order.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, −10⁵ ≤ val ≤ 10⁵, height ≤ 1000.""", freqsum,
 [[[5, 2, -3]], [[5, 2, -5]], [[4]], [[0, 0, 0]], [[1, -1, 1, 1, -1]]]
 + [[btree(ri(2, 300), -3, 3)] for _ in range(4)] + [[btree(3000, -100000, 100000)], [btree(3000, -5, 5)]], cmp="sorted")

# ---------------- 559 Maximum Depth of N-ary Tree ----------------
def nmax(children):
    d = 0; q = [0]
    while q: d += 1; q = [c for x in q for c in children[x]]
    return d
def nmax_b(children):
    def f(u): return 1 + max((f(c) for c in children[u]), default=0)
    return f(0)
def g559(n, deep=False):
    par = rpar(n, deep); ch = [[] for _ in range(n)]
    for i in range(1, n): ch[par[i]].append(i)
    for c in ch: R.shuffle(c)
    return [ch]
check(nmax, nmax_b, lambda: g559(ri(1, 15)))
P(559, "maxDepth", [["children", "number[][]"]], "number",
"""An N-ary tree has nodes numbered `0` to `n − 1` with root 0; `children[i]` lists the children of node `i`. Return the maximum depth of the tree: the number of nodes on the longest path from the root down to a leaf.

Constraints: 1 ≤ n ≤ 3000, children describes a valid tree rooted at 0, height ≤ 1000.""", nmax,
 [[[[1, 2, 3], [4, 5], [], [], [], []]], [[[]]], [[[1], [2], [3], []]], [[[3, 2, 1], [], [], []]]]
 + [g559(ri(2, 300)) for _ in range(4)] + [g559(3000), g559(1000, True)])

# ---------------- 563 Binary Tree Tilt ----------------
def tilt(root):
    t = [0]
    def f(nd):
        if not nd: return 0
        l, r = f(nd[1]), f(nd[2]); t[0] += abs(l - r); return nd[0] + l + r
    f(build(root)); return t[0]
def tilt_b(root):
    def tot(nd): return 0 if not nd else nd[0] + tot(nd[1]) + tot(nd[2])
    def walk(nd): return [] if not nd else [nd] + walk(nd[1]) + walk(nd[2])
    return sum(abs(tot(nd[1]) - tot(nd[2])) for nd in walk(build(root)))
check(tilt, tilt_b, lambda: [btree(ri(0, 15), -9, 9)])
P(563, "findTilt", [["root", "TreeNode"]], "number",
"""The tilt of a node is the absolute difference between the sum of all values in its left subtree and the sum of all values in its right subtree (an empty subtree sums to 0). Return the sum of the tilts of all nodes in the binary tree (0 for an empty tree).

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 3000, −1000 ≤ val ≤ 1000, height ≤ 1000.""", tilt,
 [[[1, 2, 3]], [[4, 2, 9, 3, 5, None, 7]], [[]], [[7]], [[21, 7, 14, 1, 1, 2, 2, 3, 3]], [tshape(1000, "left")]]
 + [[btree(ri(1, 300), -1000, 1000)] for _ in range(4)] + [[btree(3000, -1000, 1000)]])

# ---------------- 671 Second Minimum Node ----------------
def secmin(root):
    t = build(root); m = t[0]; best = [None]
    def f(nd):
        if not nd: return
        if nd[0] > m:
            if best[0] is None or nd[0] < best[0]: best[0] = nd[0]
            return
        f(nd[1]); f(nd[2])
    f(t); return -1 if best[0] is None else best[0]
def secmin_b(root):
    vs = sorted(set(v for v in root if v is not None))
    return vs[1] if len(vs) > 1 else -1
def g671(n, lo, hi):
    """special tree: every node has 0 or 2 children, value = min of children; n internal splits"""
    root = TreeNode(); leaves = [root]
    for _ in range(n):
        x = leaves.pop(ri(0, len(leaves) - 1)); x.left, x.right = TreeNode(), TreeNode(); leaves += [x.left, x.right]
    for x in leaves: x.val = ri(lo, hi)
    def fix(x):
        if x.left: x.val = min(fix(x.left), fix(x.right))
        return x.val
    fix(root); return [tlist(root)]
check(secmin, secmin_b, lambda: g671(ri(0, 10), 1, R.choice([1, 2, 5])))
P(671, "findSecondMinimumValue", [["root", "TreeNode"]], "number",
"""In this binary tree every node has either zero or two children, and every node with two children holds the smaller of its two children's values. All values are positive.

Return the second smallest distinct value in the whole tree, or `-1` if all values are the same.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 1001, 1 ≤ val ≤ 2³¹ − 1, height ≤ 1000.""", secmin,
 [[[2, 2, 5, None, None, 5, 7]], [[2, 2, 2]], [[1]],
  [[5, 5, 2147483647]], g671(500, 1, 1)]
 + [g671(ri(2, 100), 1, R.choice([3, 1000])) for _ in range(4)] + [g671(500, 1, 2**31 - 1)])

# ---------------- 1120 Maximum Average Subtree ----------------
def maxavg(root):
    best = [0.0]
    def f(nd):
        if not nd: return 0, 0
        a, b = f(nd[1]); c, d = f(nd[2]); s, k = a + c + nd[0], b + d + 1
        best[0] = max(best[0], s / k); return s, k
    f(build(root)); return round(best[0], 9)
def maxavg_b(root):
    def vals(nd): return [] if not nd else [nd[0]] + vals(nd[1]) + vals(nd[2])
    def walk(nd): return [] if not nd else [nd] + walk(nd[1]) + walk(nd[2])
    return round(max(sum(vals(nd)) / len(vals(nd)) for nd in walk(build(root))), 9)
check(maxavg, maxavg_b, lambda: [btree(ri(1, 15), 0, 9)])
P(1120, "maximumAverageSubtree", [["root", "TreeNode"]], "number",
"""For each node of a binary tree, take its subtree (the node and all of its descendants) and compute the average of the values in it. Return the largest such average. Answers within 10⁻⁵ of the true value are accepted.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, 0 ≤ val ≤ 10⁵, height ≤ 1000.""", maxavg,
 [[[5, 6, 1]], [[0, None, 1]], [[4]], [[0, 0, 0]], [[3, 7, 9, 1, 2]]]
 + [[btree(ri(2, 300), 0, 100000)] for _ in range(4)] + [[btree(3000, 0, 100000)], [tshape(1000, "zig")]], cmp="float")

# ---------------- 1273 Delete Tree Nodes ----------------
def deltree(nodes, parent, value):
    ch = [[] for _ in range(nodes)]
    for i in range(1, nodes): ch[parent[i]].append(i)
    order = []; st = [0]
    while st: u = st.pop(); order.append(u); st += ch[u]
    s = value[:]; cnt = [1] * nodes
    for u in reversed(order):
        if s[u] == 0: cnt[u] = 0
        if u: s[parent[u]] += s[u]; cnt[parent[u]] += cnt[u]
    return cnt[0]
def deltree_b(nodes, parent, value):
    def sub(u): return [u] + [x for v in range(nodes) if parent[v] == u for x in sub(v)]
    gone = set()
    for u in range(nodes):
        S = sub(u)
        if sum(value[x] for x in S) == 0: gone.update(S)
    return nodes - len(gone)
def g1273(n, hi, deep=False):
    par = rpar(n, deep); return [n, par, arr(n, -hi, hi)]
check(deltree, deltree_b, lambda: g1273(ri(1, 12), R.choice([1, 2, 3])))
P(1273, "deleteTreeNodes", [["nodes", "number"], ["parent", "number[]"], ["value", "number[]"]], "number",
"""A tree has `nodes` nodes numbered `0` to `nodes − 1`, rooted at node 0; `parent[i]` is the parent of node `i` and `parent[0] = −1`. Node `i` holds the value `value[i]`.

Remove every subtree whose values sum to zero (a subtree is a node with all of its descendants). Return how many nodes remain.

Constraints: 1 ≤ nodes ≤ 1500, −10⁵ ≤ value[i] ≤ 10⁵, parent describes a valid tree rooted at 0.""", deltree,
 [[7, [-1, 0, 0, 1, 2, 2, 2], [1, -2, 4, 0, -2, -1, -1]], [7, [-1, 0, 0, 1, 2, 2, 2], [1, -2, 4, 0, -2, -1, -2]], [1, [-1], [0]],
  [1, [-1], [5]], [3, [-1, 0, 1], [3, -1, -2]]]
 + [g1273(ri(5, 200), R.choice([1, 2, 3])) for _ in range(4)] + [g1273(1500, 2), g1273(800, 1, True), g1273(1000, 100000)])

# ---------------- 1973 Count Nodes Equal to Sum of Descendants ----------------
def eqdesc(root):
    c = [0]
    def f(nd):
        if not nd: return 0
        d = f(nd[1]) + f(nd[2])
        if d == nd[0]: c[0] += 1
        return d + nd[0]
    f(build(root)); return c[0]
def eqdesc_b(root):
    def tot(nd): return 0 if not nd else nd[0] + tot(nd[1]) + tot(nd[2])
    def walk(nd): return [] if not nd else [nd] + walk(nd[1]) + walk(nd[2])
    return sum(1 for nd in walk(build(root)) if tot(nd[1]) + tot(nd[2]) == nd[0])
def g1973(n):
    """tree where many nodes equal the sum of their descendants"""
    t = btree(n, 0, 3)
    root = troot(t)
    def fix(x):
        if not x: return 0
        d = fix(x.left) + fix(x.right)
        if R.random() < .5: x.val = min(d, 100000)
        return d + x.val
    fix(root); return [tlist(root)]
check(eqdesc, eqdesc_b, lambda: R.choice([g1973(ri(1, 15)), [btree(ri(1, 15), 0, 3)]]))
P(1973, "equalToDescendants", [["root", "TreeNode"]], "number",
"""Return how many nodes of the binary tree have a value equal to the sum of the values of all their descendants (every node below them). A node with no descendants has descendant sum 0.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, 0 ≤ val ≤ 10⁵, height ≤ 1000.""", eqdesc,
 [[[10, 3, 4, 2, 1]], [[2, 3, None, 2, None]], [[0]], [[5]], [[0, 0, 0, 0]]]
 + [g1973(ri(2, 300)) for _ in range(4)] + [g1973(3000), [btree(3000, 0, 100000)]])

dump(__file__)

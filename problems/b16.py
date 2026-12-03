from pk import *

TREE_NOTE = "Trees are given to your function as `TreeNode` objects with `val`, `left` and `right` (missing children are `null`). Test inputs are shown in level order."

def rparents(n, chain=False):
    """random rooted tree on 0..n-1 with root 0, as a parent array (parent[0] = -1), labels shuffled"""
    lab = list(range(1, n)); R.shuffle(lab); lab = [0] + lab
    par = [-1] * n
    for i in range(1, n):
        p = i - 1 if chain else ri(max(0, i - 4) if R.random() < .5 else 0, i - 1)
        par[lab[i]] = lab[p]
    return par

def children(par):
    ch = [[] for _ in par]
    for v, p in enumerate(par):
        if p >= 0: ch[p].append(v)
    return ch

def preorder(ch, root=0):
    order, st = [], [root]
    while st:
        v = st.pop(); order.append(v); st.extend(ch[v])
    return order

def popdepth(x):
    d = 0
    while x != 1: x = bin(x).count("1"); d += 1
    return d

# ---------------- 3352 ----------------
FACT = [1] * 1001
for i in range(1, 1001): FACT[i] = FACT[i - 1] * i % MOD
IFACT = [pow(f, MOD - 2, MOD) for f in FACT]
def comb(n, r): return 0 if r < 0 or r > n else FACT[n] * IFACT[r] % MOD * IFACT[n - r] % MOD

def kred(s, k):
    L = len(s); res = 0
    good = [c for c in range(1, L + 1) if popdepth(c) <= k - 1]
    ones = 0
    for i, ch in enumerate(s):
        if ch == "1":
            rem = L - i - 1
            for c in good: res += comb(rem, c - ones)
            ones += 1
    return res % MOD
def kred_b(s, k):
    n = int(s, 2)
    def ok(x):
        t = 0
        while x != 1: x = bin(x).count("1"); t += 1
        return t <= k
    return sum(1 for x in range(1, n) if ok(x)) % MOD
check(kred, kred_b, lambda: [bin(ri(1, 3000))[2:], ri(1, 5)])
P(3352, "countKReducibleNumbers", [["s", "string"], ["k", "number"]], "number",
"""One operation replaces a positive integer `x` with the number of 1 bits in its binary form. Call `x` *k-reducible* if at most `k` operations turn it into 1 (the number 1 itself needs none).

You are given `n` as a binary string `s`. Return how many positive integers smaller than `n` are k-reducible, modulo 10⁹ + 7.

Constraints: 1 ≤ s.length ≤ 800, `s` has no leading zeros, 1 ≤ k ≤ 5.""", kred,
 [["111", 1], ["1000", 2], ["1", 3], ["10", 1], ["1101", 1], ["11111111", 5]]
 + [["1" + word(ri(1, 60), "01"), ri(1, 5)] for _ in range(4)]
 + [["1" + word(799, "01"), k] for k in (1, 2, 3, 5)])

# ---------------- 3490 ----------------
@lru_cache(None)
def _beau(m, s, p):
    """zero-free suffixes of length m with prefix sum s and product p making product % sum == 0"""
    if m == 0: return 1 if p % s == 0 else 0
    return sum(_beau(m - 1, s + d, p * d) for d in range(1, 10))
def _beau_le(N):
    """count beautiful numbers in [1, N]"""
    if N <= 0: return 0
    ds = list(map(int, str(N))); L = len(ds)
    zf = 0  # zero-free numbers <= N
    good = 0  # zero-free beautiful numbers <= N
    for ln in range(1, L):
        zf += 9 ** ln; good += _beau(ln, 0, 1)
    s, p = 0, 1
    for i, d in enumerate(ds):
        rem = L - i - 1
        for e in range(1, d):
            zf += 9 ** rem; good += _beau(rem, s + e, p * e)
        if d == 0: break
        s += d; p *= d
    else:
        zf += 1; good += 1 if p % s == 0 else 0
    return (N - zf) + good
def beau(l, r): return _beau_le(r) - _beau_le(l - 1)
def beau_b(l, r):
    c = 0
    for x in range(l, r + 1):
        ds = list(map(int, str(x)))
        if math.prod(ds) % sum(ds) == 0: c += 1
    return c
check(beau, beau_b, lambda: (lambda a, b: [min(a, b), max(a, b)])(ri(1, 3000), ri(1, 3000)))
P(3490, "beautifulNumbers", [["l", "number"], ["r", "number"]], "number",
"""A positive integer is *beautiful* if the product of its decimal digits is divisible by the sum of its decimal digits. Return how many integers in the range [`l`, `r`] are beautiful.

Constraints: 1 ≤ l ≤ r < 10⁹.""", beau,
 [[10, 20], [1, 15], [5, 5], [1, 1], [11, 11], [100, 999], [1, 999999999], [123456789, 987654321]]
 + [(lambda a, b: [min(a, b), max(a, b)])(ri(1, 10**9 - 1), ri(1, 10**9 - 1)) for _ in range(4)])

# ---------------- 3519 ----------------
def _nd_le(X, b):
    """non-decreasing base-b digit strings (same width, leading zeros allowed) representing 0..X"""
    ds = []
    while X: ds.append(X % b); X //= b
    ds = ds[::-1] or [0]
    @lru_cache(None)
    def f(m, last):
        if m == 0: return 1
        return sum(f(m - 1, d) for d in range(last, b)) % MOD
    res, last = 0, 0
    for i, d in enumerate(ds):
        rem = len(ds) - i - 1
        for e in range(last, d): res += f(rem, e)
        if d < last: break
        last = d
    else:
        res += 1
    return res % MOD
def ndec(l, r, b): return (_nd_le(int(r), b) - _nd_le(int(l) - 1, b)) % MOD
def ndec_b(l, r, b):
    c = 0
    for x in range(int(l), int(r) + 1):
        ds = []
        while x: ds.append(x % b); x //= b
        if all(ds[i] >= ds[i + 1] for i in range(len(ds) - 1)): c += 1
    return c % MOD
check(ndec, ndec_b, lambda: (lambda a, c: [str(min(a, c)), str(max(a, c)), ri(2, 10)])(ri(1, 2000), ri(1, 2000)))
def bigs(n): return str(ri(1, 9)) + word(n - 1, "0123456789")
P(3519, "countNumbers", [["l", "string"], ["r", "string"], ["b", "number"]], "number",
"""`l` and `r` are positive integers written in decimal as strings. Count the integers `x` with `l` ≤ `x` ≤ `r` whose digits, written in base `b`, never decrease from left to right. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ l ≤ r < 10¹⁰⁰ (as decimal strings without leading zeros), 2 ≤ b ≤ 10.""", ndec,
 [["23", "28", 8], ["2", "7", 2], ["1", "100", 10], ["1", "1", 2], ["9", "9", 10], ["10", "10", 10]]
 + [(lambda a, c: [str(min(a, c)), str(max(a, c)), ri(2, 10)])(ri(1, 10**18), ri(1, 10**18)) for _ in range(3)]
 + [(lambda a, c, b: [str(min(a, c)), str(max(a, c)), b])(int(bigs(ri(1, 100))), int(bigs(100)), b) for b in (2, 3, 7, 10)])

# ---------------- 3621 ----------------
def _pc_le(n, c):
    """how many x in [0, n] have exactly c one-bits"""
    s = bin(n + 1)[2:]; L = len(s); res = 0; ones = 0
    for i, ch in enumerate(s):
        if ch == "1":
            r = L - i - 1
            if 0 <= c - ones <= r: res += math.comb(r, c - ones)
            ones += 1
    return res
def pdepth(n, k):
    if k == 0: return 1
    res = sum(_pc_le(n, c) for c in range(1, 64) if popdepth(c) == k - 1)
    if k == 1: res -= 1
    return res
def pdepth_b(n, k): return sum(1 for x in range(1, n + 1) if popdepth(x) == k)
check(pdepth, pdepth_b, lambda: [ri(1, 2000), ri(0, 5)])
P(3621, "popcountDepth", [["n", "number"], ["k", "number"]], "number",
"""Repeatedly replacing a positive integer `x` by the number of 1 bits in its binary form always reaches 1. The *popcount-depth* of `x` is how many replacements that takes (the depth of 1 is 0). Return how many integers from 1 to `n` have popcount-depth exactly `k`.

Constraints: 1 ≤ n ≤ 10¹⁵, 0 ≤ k ≤ 5.""", pdepth,
 [[4, 1], [7, 2], [1, 0], [1, 1], [1000, 0], [10**15, 1], [10**15, 2], [10**15, 3], [10**15, 4], [10**15, 5]]
 + [[ri(1, 10**15), ri(1, 4)] for _ in range(4)])

# ---------------- 3704 ----------------
def nzpairs(n):
    ds = list(map(int, str(n)))[::-1]
    dp = {(0, 1, 1): 1}
    for i, nd in enumerate(ds):
        ndp = defaultdict(int)
        for (c, aa, ba), v in dp.items():
            ao = [(d, 1) for d in range(1, 10)] + ([(0, 0)] if i > 0 else []) if aa else [(0, 0)]
            bo = [(d, 1) for d in range(1, 10)] + ([(0, 0)] if i > 0 else []) if ba else [(0, 0)]
            for da, na in ao:
                for db, nb in bo:
                    t = da + db + c
                    if t % 10 == nd: ndp[(t // 10, na, nb)] += v
        dp = ndp
    return sum(v for (c, _, _), v in dp.items() if c == 0)
def nzpairs_b(n): return sum(1 for a in range(1, n) if "0" not in str(a) and "0" not in str(n - a))
check(nzpairs, nzpairs_b, lambda: [ri(2, 3000)])
P(3704, "countNoZeroPairs", [["n", "number"]], "number",
"""A *no-zero* integer is a positive integer whose decimal form has no digit 0. Return how many ordered pairs (`a`, `b`) of no-zero integers satisfy `a + b = n`. The pairs (1, 2) and (2, 1) are different.

Constraints: 2 ≤ n ≤ 10¹⁵.""", nzpairs,
 [[2], [3], [11], [10], [100], [1000000], [999999999999999], [10**15]] + [[ri(2, 10**15)] for _ in range(4)])

# ---------------- 3747 ----------------
def nozero_le(n):
    ds = list(map(int, str(n))); L = len(ds)
    res = sum(9 ** ln for ln in range(1, L))
    for i, d in enumerate(ds):
        res += max(0, d - 1) * 9 ** (L - i - 1)
        if d == 0: break
    else:
        res += 1
    return res
def nozero_b(n): return len({int(str(x).replace("0", "")) for x in range(1, n + 1)})
check(nozero_le, nozero_b, lambda: [ri(1, 5000)])
P(3747, "countDistinct", [["n", "number"]], "number",
"""For every integer `x` from 1 to `n`, delete all the 0 digits from its decimal form and read what remains as a number (so 1020 becomes 12). Return how many different numbers you get.

Constraints: 1 ≤ n ≤ 10¹⁵.""", nozero_le,
 [[10], [3], [100], [1], [9], [101], [10**15], [999999999999999]] + [[ri(1, 10**15)] for _ in range(4)])

# ---------------- 3751 / 3753 ----------------
def _wave_le(N):
    """total waviness of 0..N"""
    if N < 0: return 0
    ds = list(map(int, str(N)))
    dp = {(-1, -1, 1): (1, 0)}  # (prev2, prev1, tight) -> (count, sum); prev = -1 means not started / none
    for nd in ds:
        ndp = defaultdict(lambda: [0, 0])
        for (p2, p1, t), (c, w) in dp.items():
            for d in range(0, (nd if t else 9) + 1):
                nt = 1 if t and d == nd else 0
                if p1 == -1 and d == 0: key = (-1, -1, nt); add = 0
                else:
                    add = c if p2 != -1 and ((p1 > p2 and p1 > d) or (p1 < p2 and p1 < d)) else 0
                    key = (p1, d, nt)
                e = ndp[key]; e[0] += c; e[1] += w + add
        dp = ndp
    return sum(w for c, w in dp.values())
def wave(num1, num2): return _wave_le(num2) - _wave_le(num1 - 1)
def wave_b(num1, num2):
    tot = 0
    for x in range(num1, num2 + 1):
        s = str(x)
        for i in range(1, len(s) - 1):
            if (s[i] > s[i - 1] and s[i] > s[i + 1]) or (s[i] < s[i - 1] and s[i] < s[i + 1]): tot += 1
    return tot
check(wave, wave_b, lambda: (lambda a, b: [min(a, b), max(a, b)])(ri(1, 5000), ri(1, 5000)))
WAVE_TEXT = """In the decimal form of a number, a digit other than the first and last is a *peak* if it is strictly larger than both of its neighbours, and a *valley* if it is strictly smaller than both. The *waviness* of a number is how many of its digits are peaks or valleys (numbers with fewer than 3 digits have waviness 0). Return the sum of the waviness of every integer from `num1` to `num2`, inclusive.

"""
P(3751, "totalWaviness", [["num1", "number"], ["num2", "number"]], "number",
WAVE_TEXT + "Constraints: 1 ≤ num1 ≤ num2 ≤ 10⁵.", wave,
 [[120, 130], [198, 202], [4848, 4848], [1, 99], [7, 7], [1, 100000], [100, 999]]
 + [(lambda a, b: [min(a, b), max(a, b)])(ri(1, 10**5), ri(1, 10**5)) for _ in range(4)])
P(3753, "totalWaviness", [["num1", "number"], ["num2", "number"]], "number",
WAVE_TEXT + "Constraints: 1 ≤ num1 ≤ num2 ≤ 10¹⁵.", wave,
 [[120, 130], [198, 202], [4848, 4848], [1, 99], [1, 10**15], [10**15, 10**15], [999999999999999, 10**15]]
 + [(lambda a, b: [min(a, b), max(a, b)])(ri(1, 10**15), ri(1, 10**15)) for _ in range(4)])

# ---------------- 3791 ----------------
def _bal_le(N):
    """integers in [0, N] whose padded alternating digit sum is 0"""
    if N < 0: return 0
    ds = list(map(int, str(N)))
    dp = {(0, 1): 1}
    for i, nd in enumerate(ds):
        sg = 1 if i % 2 == 0 else -1; ndp = defaultdict(int)
        for (df, t), c in dp.items():
            for d in range(0, (nd if t else 9) + 1):
                ndp[(df + sg * d, 1 if t and d == nd else 0)] += c
        dp = ndp
    return sum(c for (df, t), c in dp.items() if df == 0)
def bal(low, high): return _bal_le(high) - _bal_le(low - 1)
def bal_b(low, high):
    c = 0
    for x in range(low, high + 1):
        s = str(x)
        if sum(int(ch) for ch in s[0::2]) == sum(int(ch) for ch in s[1::2]): c += 1
    return c
check(bal, bal_b, lambda: (lambda a, b: [min(a, b), max(a, b)])(ri(1, 5000), ri(1, 5000)))
P(3791, "countBalanced", [["low", "number"], ["high", "number"]], "number",
"""Number the digits of a positive integer from left to right starting at 1. The integer is *balanced* if the sum of its digits in odd positions equals the sum of its digits in even positions (for example 1232: 1 + 3 = 2 + 2). Return how many integers in [`low`, `high`] are balanced.

Constraints: 1 ≤ low ≤ high ≤ 10¹⁵.""", bal,
 [[1, 100], [120, 129], [1, 9], [11, 11], [1232, 1232], [1, 10**15], [10**15 - 1000, 10**15]]
 + [(lambda a, b: [min(a, b), max(a, b)])(ri(1, 10**15), ri(1, 10**15)) for _ in range(4)])

# ================= Trees =================
def bst_info(a, want):
    """want='size' -> largest BST subtree size; 'sum' -> max BST subtree sum (>= 0)"""
    best = [0]
    def f(nd):
        if not nd: return (True, math.inf, -math.inf, 0, 0)
        l, r = f(nd[1]), f(nd[2])
        if l[0] and r[0] and l[2] < nd[0] < r[1]:
            sz, sm = l[3] + r[3] + 1, l[4] + r[4] + nd[0]
            best[0] = max(best[0], sz if want == "size" else sm)
            return (True, min(l[1], nd[0]), max(r[2], nd[0]), sz, sm)
        return (False, 0, 0, 0, 0)
    f(build(a)); return best[0]
def bst_brute(a, want):
    best = 0
    def inorder(nd, out):
        if nd: inorder(nd[1], out); out.append(nd[0]); inorder(nd[2], out)
        return out
    def walk(nd):
        nonlocal best
        if not nd: return
        v = inorder(nd, [])
        if all(v[i] < v[i + 1] for i in range(len(v) - 1)): best = max(best, len(v) if want == "size" else sum(v))
        walk(nd[1]); walk(nd[2])
    walk(build(a)); return best

def rbst(n, lo, hi, noise):
    """level-order tree that is a BST with some values perturbed"""
    vals = sorted(R.sample(range(lo, hi + 1), n))
    def mk(l, r):
        if l > r: return None
        m = ri(l, r); return [vals[m], mk(l, m - 1), mk(m + 1, r)]
    root = mk(0, n - 1)
    out, q = [], deque([root])
    while q:
        nd = q.popleft()
        if nd is None: out.append(None); continue
        v = nd[0] if R.random() > noise else ri(lo, hi)
        out.append(v); q.append(nd[1]); q.append(nd[2])
    while out and out[-1] is None: out.pop()
    return out

def lbst(root): return bst_info(root, "size")
check(lbst, lambda a: bst_brute(a, "size"), lambda: [rbst(ri(1, 10), 0, 20, .2)] if R.random() < .5 else [rtree(ri(1, 10), 0, 6)])
P(333, "largestBSTSubtree", [["root", "TreeNode"]], "number",
"""A subtree here means a node together with all of its descendants. A subtree is a binary search tree if, for every node in it, all values in its left subtree are strictly smaller and all values in its right subtree are strictly larger than the node's value. Return the number of nodes in the largest subtree of `root` that is a binary search tree (0 for an empty tree).

""" + TREE_NOTE + """

Constraints: 0 ≤ nodes ≤ 3000, −10⁴ ≤ val ≤ 10⁴.""", lbst,
 [[[10, 5, 15, 1, 8, None, 7]], [[4, 2, 7, 2, 3, 5, None, 2, None, None, None, None, None, 1]], [[]], [[5]], [[2, 2, 2]], [[2, 1, 3]]]
 + [[rbst(ri(5, 300), -10000, 10000, .03)] for _ in range(4)] + [[rtree(ri(1, 300), -5, 5)]] + [[rbst(2500, -10000, 10000, .001)]])

# ---------------- 834 ----------------
def edges_of(par): return [[p, v] if R.random() < .5 else [v, p] for v, p in enumerate(par) if p >= 0]
def sumdist(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    par = [-1] * n; order = [0]; seen = [False] * n; seen[0] = True
    for v in order:
        for u in g[v]:
            if not seen[u]: seen[u] = True; par[u] = v; order.append(u)
    sz = [1] * n; down = [0] * n
    for v in reversed(order):
        if par[v] >= 0: sz[par[v]] += sz[v]; down[par[v]] += down[v] + sz[v]
    ans = [0] * n; ans[0] = down[0]
    for v in order[1:]: ans[v] = ans[par[v]] - sz[v] + (n - sz[v])
    return ans
def sumdist_b(n, edges):
    g = [[] for _ in range(n)]
    for a, b in edges: g[a].append(b); g[b].append(a)
    out = []
    for s in range(n):
        d = [-1] * n; d[s] = 0; q = deque([s])
        while q:
            v = q.popleft()
            for u in g[v]:
                if d[u] < 0: d[u] = d[v] + 1; q.append(u)
        out.append(sum(d))
    return out
def g834(n, chain=False): return [n, edges_of(rparents(n, chain))]
check(sumdist, sumdist_b, lambda: g834(ri(1, 12), R.random() < .2))
P(834, "sumOfDistancesInTree", [["n", "number"], ["edges", "number[][]"]], "number[]",
"""An undirected tree has nodes `0..n-1`, and each `edges[i] = [a, b]` joins `a` and `b`. Return an array `answer` where `answer[i]` is the sum of the distances (numbers of edges) from node `i` to every other node.

Constraints: 1 ≤ n ≤ 1000, edges.length = n − 1, the edges form a tree.""", sumdist,
 [[6, [[0, 1], [0, 2], [2, 3], [2, 4], [2, 5]]], [1, []], [2, [[1, 0]]], [4, [[0, 1], [1, 2], [2, 3]]]]
 + [g834(ri(3, 150)) for _ in range(4)] + [g834(300, True), g834(1000)])

# ---------------- 968 ----------------
def cams(a):
    cnt = [0]
    def f(nd):
        if not nd: return 1
        l, r = f(nd[1]), f(nd[2])
        if l == 0 or r == 0: cnt[0] += 1; return 2
        if l == 2 or r == 2: return 1
        return 0
    if f(build(a)) == 0: cnt[0] += 1
    return cnt[0]
def flat(a):
    """nested tree -> (node count, adjacency list)"""
    adj = []
    def go(nd):
        i = len(adj); adj.append([])
        for ch in (nd[1], nd[2]):
            if ch:
                j = go(ch); adj[i].append(j); adj[j].append(i)
        return i
    go(build(a)); return adj
def cams_b(a):
    adj = flat(a); n = len(adj)
    for k in range(n + 1):
        for S in combinations(range(n), k):
            s = set(S)
            if all(v in s or any(u in s for u in adj[v]) for v in range(n)): return k
check(cams, cams_b, lambda: [rtree(ri(1, 11), 0, 0)])
P(968, "minCameraCover", [["root", "TreeNode"]], "number",
"""You may place cameras on nodes of a binary tree. A camera watches its own node, its parent and its children. Return the fewest cameras needed so that every node is watched.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, every val is 0.""", cams,
 [[[0, 0, None, 0, 0]], [[0, 0, None, 0, None, 0, None, None, 0]], [[0]], [[0, 0]], [[0, 0, 0]]]
 + [[rtree(ri(2, 300), 0, 0)] for _ in range(5)] + [[rtree(3000, 0, 0)]])

# ---------------- 1372 ----------------
def zigzag(a):
    best = [0]
    def f(nd):  # (longest going left first, longest going right first)
        if not nd: return (-1, -1)
        l, r = f(nd[1]), f(nd[2])
        res = (l[1] + 1, r[0] + 1); best[0] = max(best[0], *res); return res
    f(build(a)); return best[0]
def zigzag_b(a):
    best = 0
    def walk(nd):
        nonlocal best
        if not nd: return
        for d in (1, 2):
            cur, dd, ln = nd, d, 0
            while cur[dd]: cur = cur[dd]; dd = 3 - dd; ln += 1
            best = max(best, ln)
        walk(nd[1]); walk(nd[2])
    walk(build(a)); return best
check(zigzag, zigzag_b, lambda: [rtree(ri(1, 25), 1, 1)])
def zz_chain(n):
    """level-order of one long zigzag path"""
    out = [1]; d = 0
    for _ in range(n - 1):
        out += [1, None] if d == 0 else [None, 1]; d ^= 1
    while out[-1] is None: out.pop()
    return out
P(1372, "longestZigZag", [["root", "TreeNode"]], "number",
"""A zigzag path in a binary tree starts at any node, takes a first step to the left or right child, and then keeps alternating direction (left, right, left, … or right, left, right, …) for as long as you like. Its length is the number of steps taken. Return the length of the longest zigzag path (a single node gives 0).

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, 1 ≤ val ≤ 100.""", zigzag,
 [[[1, None, 1, 1, 1, None, None, 1, 1, None, 1, None, None, None, 1]], [[1, 1, 1, None, 1, None, None, 1, 1, None, 1]], [[1]], [[1, 1]], [zz_chain(7)]]
 + [[rtree(ri(2, 300), 1, 100)] for _ in range(4)] + [[rtree(3000, 1, 100)], [zz_chain(1500)]])

# ---------------- 1373 ----------------
def mxbst(a): return bst_info(a, "sum")
check(mxbst, lambda a: bst_brute(a, "sum"), lambda: [rbst(ri(1, 10), -20, 20, .2)] if R.random() < .5 else [rtree(ri(1, 10), -6, 6)])
P(1373, "maxSumBST", [["root", "TreeNode"]], "number",
"""A subtree here means a node together with all of its descendants. A subtree is a binary search tree if, for every node in it, all values in its left subtree are strictly smaller and all values in its right subtree are strictly larger than the node's value. Return the largest sum of values over all subtrees that are binary search trees. If every such sum is negative, return 0 (choosing nothing).

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 3000, −4·10⁴ ≤ val ≤ 4·10⁴.""", mxbst,
 [[[1, 4, 3, 2, 4, 2, 5, None, None, None, None, None, None, 4, 6]], [[4, 3, None, 1, 2]], [[-4, -2, -5]], [[2, 1, 3]], [[5, 4, 8, 3, None, 6, 3]]]
 + [[rbst(ri(5, 300), -40000, 40000, .03)] for _ in range(4)] + [[rtree(ri(1, 300), -5, 5)]] + [[rbst(2200, -40000, 40000, .001)]])

# ---------------- 1483 ----------------
def kanc(n, parent, queries):
    up = [parent[:]]
    for _ in range(16):
        p = up[-1]; up.append([-1 if p[v] < 0 else p[p[v]] for v in range(n)])
    out = []
    for v, k in queries:
        j = 0
        while k and v >= 0:
            if k & 1: v = up[j][v]
            k >>= 1; j += 1
        out.append(v)
    return out
def kanc_b(n, parent, queries):
    out = []
    for v, k in queries:
        for _ in range(k):
            v = parent[v]
            if v < 0: break
        out.append(v)
    return out
def g1483(n, q, chain=False):
    return [n, rparents(n, chain), [[ri(0, n - 1), ri(1, n)] for _ in range(q)]]
check(kanc, kanc_b, lambda: g1483(ri(1, 15), ri(1, 10), R.random() < .3))
P(1483, "treeAncestor", [["n", "number"], ["parent", "number[]"], ["queries", "number[][]"]], "number[]",
"""A rooted tree has nodes `0..n-1` with root 0; `parent[i]` is the parent of node `i` and `parent[0] = -1`. Each query `[node, k]` asks for the k-th ancestor of `node`: its parent is the 1st ancestor, the parent's parent the 2nd, and so on. Return the answers in order, using −1 when the ancestor does not exist.

Constraints: 1 ≤ k ≤ n ≤ 1000, 1 ≤ queries.length ≤ 600, the parents form a valid tree rooted at 0.""", kanc,
 [[7, [-1, 0, 0, 1, 1, 2, 2], [[3, 1], [5, 2], [6, 3]]], [1, [-1], [[0, 1]]], [5, [-1, 0, 1, 2, 3], [[4, 4], [4, 2], [3, 5]]]]
 + [g1483(ri(2, 100), ri(1, 50)) for _ in range(4)] + [g1483(1000, 600, True), g1483(1000, 600)])

# ---------------- 1916 ----------------
def rooms(prev):
    n = len(prev); ch = children(prev); order = preorder(ch)
    sz = [1] * n
    for v in reversed(order):
        if prev[v] >= 0: sz[prev[v]] += sz[v]
    res = FACT[n]
    for s in sz: res = res * pow(s, MOD - 2, MOD) % MOD
    return res
def rooms_b(prev):
    n = len(prev); c = 0
    for p in permutations(range(n)):
        pos = {v: i for i, v in enumerate(p)}
        if all(prev[v] < 0 or pos[prev[v]] < pos[v] for v in range(n)): c += 1
    return c % MOD
check(rooms, rooms_b, lambda: [rparents(ri(1, 7))], n=100)
P(1916, "waysToBuildRooms", [["prevRoom", "number[]"]], "number",
"""Rooms `0..n-1` must be built one at a time. Room 0 already exists (`prevRoom[0] = -1`); every other room `i` can only be built after room `prevRoom[i]`, and these links form a tree rooted at room 0. Return how many different orders exist for building rooms 1 to n−1, modulo 10⁹ + 7.

Constraints: 1 ≤ n ≤ 1000 (n = prevRoom.length), the links form a tree rooted at 0.""", rooms,
 [[[-1, 0, 1]], [[-1, 0, 0, 1, 2]], [[-1]], [[-1, 0, 0, 0]]]
 + [[rparents(ri(2, 200))] for _ in range(4)] + [[rparents(1000)], [rparents(1000, True)]])

# ---------------- 2003 ----------------
def smissing(parents, nums):
    n = len(parents); ans = [1] * n; ch = children(parents)
    if 1 not in nums: return ans
    v = nums.index(1); seen = set(); vis = [False] * n; m = 1; prev = -1
    while v >= 0:
        st = [v]
        while st:
            u = st.pop()
            if vis[u]: continue
            vis[u] = True; seen.add(nums[u]); st.extend(ch[u])
        while m in seen: m += 1
        ans[v] = m; v = parents[v]
    return ans
def smissing_b(parents, nums):
    ch = children(parents); out = []
    for v in range(len(parents)):
        s = {nums[u] for u in preorder(ch, v)}; m = 1
        while m in s: m += 1
        out.append(m)
    return out
def g2003(n, chain=False):
    return [rparents(n, chain), R.sample(range(1, n + 3 if R.random() < .7 else 2 * n + 2), n)]
check(smissing, smissing_b, lambda: g2003(ri(1, 12), R.random() < .3))
P(2003, "smallestMissingValueSubtree", [["parents", "number[]"], ["nums", "number[]"]], "number[]",
"""A rooted tree has nodes `0..n-1` with root 0; `parents[i]` is the parent of node `i` and `parents[0] = -1`. Node `i` carries the value `nums[i]`, and all values are distinct. For every node, find the smallest positive integer that does not appear among the values in that node's subtree (the node and all its descendants). Return these answers as an array.

Constraints: 1 ≤ n ≤ 1500, 1 ≤ nums[i] ≤ 10⁵, values distinct, the parents form a valid tree rooted at 0.""", smissing,
 [[[-1, 0, 0, 2], [1, 2, 3, 4]], [[-1, 0, 1, 0, 3, 3], [5, 4, 6, 2, 1, 3]], [[-1], [2]], [[-1], [1]]]
 + [g2003(ri(2, 200)) for _ in range(4)] + [[rparents(1500), R.sample(range(1, 1501), 1500)], g2003(1500, True)])

# ---------------- 2313 ----------------
def rbool(n):
    """random boolean expression tree with about n nodes, as level order"""
    def mk(sz):
        if sz <= 1: return [ri(0, 1), None, None]
        op = R.choice([2, 3, 4, 5]) if sz >= 3 else 5
        if op == 5:
            c = mk(sz - 1); return [5, c, None] if R.random() < .5 else [5, None, c]
        k = ri(1, sz - 2); return [op, mk(k), mk(sz - 1 - k)]
    root = mk(n); out, q = [], deque([root])
    while q:
        nd = q.popleft()
        if nd is None: out.append(None); continue
        out.append(nd[0]); q.append(nd[1]); q.append(nd[2])
    while out[-1] is None: out.pop()
    return out
def minflips(a, result):
    def f(nd):  # (cost to make false, cost to make true)
        v = nd[0]
        if v < 2: return (v, 1 - v)
        if v == 5:
            c = f(nd[1] or nd[2]); return (c[1], c[0])
        (lf, lt), (rf, rt) = f(nd[1]), f(nd[2])
        if v == 2: return (lf + rf, min(lt + rt, lt + rf, lf + rt))
        if v == 3: return (min(lf + rf, lf + rt, lt + rf), lt + rt)
        return (min(lf + rf, lt + rt), min(lt + rf, lf + rt))
    return f(build(a))[1 if result else 0]
def minflips_b(a, result):
    root = build(a); leaves = []
    def coll(nd):
        if nd[0] < 2: leaves.append(nd)
        for c in nd[1:]:
            if c: coll(c)
    coll(root)
    def ev(nd):
        v = nd[0]
        if v < 2: return v
        if v == 5: return 1 - ev(nd[1] or nd[2])
        x, y = ev(nd[1]), ev(nd[2])
        return x | y if v == 2 else x & y if v == 3 else x ^ y
    best = math.inf
    for mask in range(1 << len(leaves)):
        for i, lf in enumerate(leaves):
            if mask >> i & 1: lf[0] ^= 1
        if ev(root) == int(result): best = min(best, bin(mask).count("1"))
        for i, lf in enumerate(leaves):
            if mask >> i & 1: lf[0] ^= 1
    return best
check(minflips, minflips_b, lambda: [rbool(ri(1, 16)), R.random() < .5])
P(2313, "minimumFlips", [["root", "TreeNode"], ["result", "boolean"]], "number",
"""A binary tree describes a boolean expression. A leaf has value 0 (false) or 1 (true). Every other node is an operator: 2 means OR, 3 means AND, 4 means XOR (each with exactly two children) and 5 means NOT (with exactly one child, which may be on either side). A node evaluates to its leaf value or to its operator applied to its children's results.

One flip changes a leaf from 0 to 1 or from 1 to 0. Return the fewest flips that make the root evaluate to `result`. It is always possible.

""" + TREE_NOTE + """

Constraints: 1 ≤ nodes ≤ 2000.""", minflips,
 [[[3, 5, 4, 2, None, 1, 1, 1, 0], True], [[0], False], [[0], True], [[5, 1], True], [[4, 1, 1], True]]
 + [[rbool(ri(3, 300)), R.random() < .5] for _ in range(4)] + [[rbool(2000), True], [rbool(2000), False]])

# ---------------- 2378 ----------------
def mscore(edges):
    n = len(edges); par = [e[0] for e in edges]; ch = children(par); order = preorder(ch)
    A = [0] * n; B = [0] * n
    for v in reversed(order):
        b = sum(A[c] for c in ch[v]); B[v] = b; best = b
        for c in ch[v]: best = max(best, b - A[c] + B[c] + edges[c][1])
        A[v] = best
    return A[0]
def mscore_b(edges):
    n = len(edges); best = 0; es = list(range(1, n))
    for k in range(1, n):
        for S in combinations(es, k):
            used = [edges[i][0] for i in S] + list(S)
            if len(set(used)) == len(used): best = max(best, sum(edges[i][1] for i in S))
    return best
def g2378(n, lo=-10**6, hi=10**6, chain=False):
    par = rparents(n, chain); return [[[-1, -1]] + [[par[i], ri(lo, hi)] for i in range(1, n)]]
check(mscore, mscore_b, lambda: g2378(ri(1, 11), -10, 10, R.random() < .2))
P(2378, "maxScore", [["edges", "number[][]"]], "number",
"""A rooted tree has nodes `0..n-1` with root 0. For `i` ≥ 1, `edges[i] = [par, weight]` says node `i` hangs from its parent `par` by an edge of weight `weight`; `edges[0] = [-1, -1]`. Choose any set of edges such that no two chosen edges share a node (choosing none is allowed). Return the largest possible sum of chosen weights.

Constraints: 1 ≤ n ≤ 1000, −10⁶ ≤ weight ≤ 10⁶, the edges form a valid tree rooted at 0.""", mscore,
 [[[[-1, -1], [0, 5], [0, 10], [2, 6], [2, 4]]], [[[-1, -1], [0, 5], [0, -6], [0, 7]]], [[[-1, -1]]], [[[-1, -1], [0, -3]]]]
 + [g2378(ri(2, 150)) for _ in range(4)] + [g2378(1000), g2378(800, chain=True), g2378(500, -10, 10)])

dump(__file__)

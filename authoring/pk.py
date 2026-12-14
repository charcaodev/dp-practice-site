"""Shared toolkit for practice problems. Every problem file does:
    from pk import *
    P(...); P(...)
    dump(__file__)
and is run as:  PYTHONPATH=authoring python authoring/problems/bNN.py   (from the repository root)
"""
from pathlib import Path
import json, random, math, re, bisect, heapq, sys, time, os
from functools import lru_cache, reduce
from itertools import permutations, combinations, product, accumulate
from collections import Counter, defaultdict, deque
sys.setrecursionlimit(20000)

R = random.Random(2026)
MOD = 10**9 + 7
OUT = {}
TYPES = {"number", "number[]", "number[][]", "string", "string[]", "string[][]", "boolean", "boolean[]", "TreeNode", "ListNode"}
CMPS = {"eq", "sorted", "float"}
ID_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
BUDGET = 1.0   # seconds: reference solution over all tests (CPython)
MAX_BYTES = 40000

def _ints_ok(x):
    if isinstance(x, bool) or x is None: return True
    if isinstance(x, int): return abs(x) < 2**53
    if isinstance(x, float): return math.isfinite(x)
    if isinstance(x, str): return True
    if isinstance(x, list): return all(_ints_ok(i) for i in x)
    return False

def _soft(ok, msg):
    if ok: return
    if os.environ.get("PK_WARN"): print("WARN", msg)
    else: raise AssertionError(msg)

def P(pid, fn, params, ret, text, ref, cases, cmp="eq", ex=3, link=None):
    """pid: LeetCode number (int). fn: function name. params: [[name, type], ...].
    ret: return type. text: original statement (paragraphs split by blank lines, `code` in backticks),
    must end with a Constraints line. ref: reference solution. cases: list of argument lists."""
    assert isinstance(pid, int) and pid not in OUT, f"bad/duplicate id {pid}"
    assert ID_RE.match(fn), f"{pid}: bad fn name"
    assert params and all(len(p) == 2 and ID_RE.match(p[0]) and p[1] in TYPES for p in params), f"{pid}: bad params"
    assert ret in TYPES, f"{pid}: bad ret"
    assert cmp in CMPS, f"{pid}: bad cmp"
    assert "Constraints" in text, f"{pid}: statement needs a Constraints line"
    assert len(cases) >= 6, f"{pid}: need at least 6 test cases"
    tests = []; t0 = time.perf_counter()
    for args in cases:
        assert isinstance(args, (list, tuple)) and len(args) == len(params), f"{pid}: case arity"
        a = json.loads(json.dumps(list(args)))
        exp = ref(*json.loads(json.dumps(a)))
        if isinstance(exp, tuple): exp = list(exp)
        exp = json.loads(json.dumps(exp))
        if ret == "ListNode":
            assert isinstance(exp, list), f"{pid}: a ListNode answer must be a list of values (use llist)"
        if ret == "TreeNode":
            assert exp is None or (isinstance(exp, list) and (not exp or exp[-1] is not None)), \
                f"{pid}: a TreeNode answer must be a level-order list with no trailing None (use tlist)"
        assert _ints_ok(a) and _ints_ok(exp), f"{pid}: values must be JSON with |ints| < 2^53"
        tests.append([a, exp])
    dt = time.perf_counter() - t0
    _soft(dt < BUDGET, f"{pid}: reference took {dt:.2f}s over all tests; shrink inputs (budget {BUDGET}s)")
    ex = min(ex, len(tests))
    entry = dict(fn=fn, params=[list(p) for p in params], ret=ret, text=text.strip(), cmp=cmp, ex=ex, tests=tests)
    if link is not None:
        assert len(link) == 2 and params[link[0]][1] == "ListNode" and params[link[1]][1] == "number", f"{pid}: link = [ListNode param index, pos param index]"
        entry["link"] = list(link)
    size = len(json.dumps(entry, separators=(",", ":")))
    _soft(size < MAX_BYTES, f"{pid}: {size} bytes of tests; keep under {MAX_BYTES}")
    OUT[pid] = entry

def check(ref, brute, gen, n=200):
    """Cross-check ref against a brute force on n small random inputs from gen() -> args list."""
    for _ in range(n):
        a = gen()
        x, y = ref(*json.loads(json.dumps(a))), brute(*json.loads(json.dumps(a)))
        assert x == y, f"mismatch on {a}: ref={x} brute={y}"

def dump(path):
    name = os.path.splitext(os.path.basename(path))[0]
    os.makedirs("out", exist_ok=True)
    json.dump(OUT, (Path(__file__).resolve().parent / "out" / f"{name}.json").open("w", encoding="utf-8"), separators=(",", ":"))
    print(f"{name}: {len(OUT)} problems, {sum(len(v['tests']) for v in OUT.values())} tests")

# ---------- input helpers ----------
ri = R.randint
def arr(n, lo, hi): return [ri(lo, hi) for _ in range(n)]
def word(n, abc="abc"): return "".join(R.choice(abc) for _ in range(n))
def grid(r, c, lo, hi): return [arr(c, lo, hi) for _ in range(r)]

# ---------- trees (level order with None, LeetCode style) ----------
def build(a):
    """level-order list -> nested [val, left, right] (None for missing)"""
    if not a or a[0] is None: return None
    nodes = [None if v is None else [v, None, None] for v in a]
    kids = iter(nodes[1:])
    for nd in nodes:
        if nd is None: continue
        nd[1] = next(kids, None); nd[2] = next(kids, None)
    return nodes[0]
def rtree(n, lo, hi):
    """random level-order tree with n values"""
    vals = arr(n, lo, hi); out = [vals[0]]; i = 1; slots = 2
    while i < n:
        if R.random() < .8: out.append(vals[i]); i += 1; slots += 1
        else: out.append(None); slots -= 1
        if slots == 0: break
    while out and out[-1] is None: out.pop()
    return out

# ---------- TreeNode objects (for references that return a tree) ----------
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val; self.left = left; self.right = right
def troot(a):
    """level-order list -> TreeNode root (same rules as the in-page judge)"""
    if not a or a[0] is None: return None
    r = TreeNode(a[0]); q = deque([r]); i = 1
    while q and i < len(a):
        n = q.popleft()
        if i < len(a) and a[i] is not None: n.left = TreeNode(a[i]); q.append(n.left)
        i += 1
        if i < len(a) and a[i] is not None: n.right = TreeNode(a[i]); q.append(n.right)
        i += 1
    return r
def tlist(root):
    """TreeNode root -> LeetCode level-order list (None for gaps, trailing Nones removed). Return this when ret is TreeNode."""
    out, q = [], deque([root])
    while q:
        n = q.popleft()
        if n is None: out.append(None); continue
        out.append(n.val); q.append(n.left); q.append(n.right)
    while out and out[-1] is None: out.pop()
    return out
# ---------- ListNode objects (for linked-list problems) ----------
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val; self.next = next
def lnode(a, pos=-1):
    """list of values -> head ListNode (same rules as the in-page judge); pos >= 0 links the tail back to node pos"""
    h = None; nodes = []
    for v in reversed(a): h = ListNode(v, h); nodes.append(h)
    nodes.reverse()
    if pos >= 0 and nodes: nodes[-1].next = nodes[pos]
    return h
def llist(h):
    """head ListNode -> list of values. Return this when ret is ListNode."""
    out = []
    while h is not None: out.append(h.val); h = h.next
    return out
def rbst(n, lo, hi):
    """random BST (level-order list) from n distinct values in [lo, hi], inserted in random order"""
    vals = R.sample(range(lo, hi + 1), n); root = None
    def ins(t, v):
        if t is None: return TreeNode(v)
        if v < t.val: t.left = ins(t.left, v)
        else: t.right = ins(t.right, v)
        return t
    for v in vals: root = ins(root, v)
    return tlist(root)

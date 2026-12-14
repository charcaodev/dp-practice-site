from pk import *
from fractions import Fraction

def paren(n, p=.5): return "".join("(" if R.random() < p else ")" for _ in range(n))
def vps(n):
    """random valid parentheses string of length 2n"""
    s, o, c = [], 0, 0
    while c < n:
        if o < n and (o == c or R.random() < .5): s.append("("); o += 1
        else: s.append(")"); c += 1
    return "".join(s)

# ---------------- 921 Minimum Add to Make Parentheses Valid ----------------
def minAddToMakeValid(s):
    bal = add = 0
    for ch in s:
        if ch == "(": bal += 1
        elif bal: bal -= 1
        else: add += 1
    return add + bal
def mav_b(s):
    while "()" in s: s = s.replace("()", "")
    return len(s)
check(minAddToMakeValid, mav_b, lambda: [paren(ri(1, 12))])
P(921, "minAddToMakeValid", [["s", "string"]], "number",
"""A string of `'('` and `')'` is valid if it is empty, a concatenation of two valid strings, or a valid string wrapped in one pair of parentheses. You may insert a parenthesis at any position, as many times as you like. Return the fewest insertions that make `s` valid.

Constraints: 1 ≤ s.length ≤ 1000, s contains only '(' and ')'.""", minAddToMakeValid,
 [["())"], ["((("], ["()))(("], ["()"], [")"], ["(" * 500 + ")" * 500], [")" * 1000]]
 + [[paren(ri(1, 40))] for _ in range(4)] + [[paren(1000)], [paren(1000, .6)]])

# ---------------- 936 Stamping The Sequence ----------------
def movesToStamp(stamp, target):
    m, n = len(stamp), len(target); t = list(target)
    done = [False] * (n - m + 1); stars = 0; changed = True
    while changed:
        changed = False
        for i in range(n - m + 1):
            if done[i]: continue
            ok = True; letter = False
            for j in range(m):
                c = t[i + j]
                if c == "?": continue
                if c != stamp[j]: ok = False; break
                letter = True
            if ok and letter:
                done[i] = True; changed = True
                for j in range(m):
                    if t[i + j] != "?": t[i + j] = "?"; stars += 1
    return stars == n
def mts_b(stamp, target):
    m, n = len(stamp), len(target); start = "?" * n; seen = {start}; q = [start]
    while q:
        s = q.pop()
        if s == target: return True
        for i in range(n - m + 1):
            u = s[:i] + stamp + s[i + m:]
            if u not in seen: seen.add(u); q.append(u)
    return False
def stampCase(m, n, abc="abc", real=True):
    st = word(m, abc)
    if not real: return [st, word(n, abc)]
    t = ["?"] * n
    for _ in range(ri(1, 2 * n)):
        i = ri(0, n - m); t[i:i + m] = list(st)
    if "?" in t:
        for i in range(0, n - m + 1, m): t[i:i + m] = list(st)
        t[n - m:] = list(st)
    return [st, "".join(t)]
check(movesToStamp, mts_b, lambda: (lambda m: stampCase(m, ri(m, 7), "ab", R.random() < .5))(ri(1, 3)))
P(936, "movesToStamp", [["stamp", "string"], ["target", "string"]], "boolean",
"""You start with a string of `target.length` blank characters `'?'`. In one move you place `stamp` fully inside the string at some offset, which overwrites those characters with the letters of `stamp`. You may make any number of moves.

Return `true` if the string can be made exactly equal to `target`, otherwise `false`.

Constraints: 1 ≤ stamp.length ≤ target.length ≤ 300, both contain only lowercase letters.""", movesToStamp,
 [["abc", "ababc"], ["abca", "aabcaca"], ["ab", "ba"], ["a", "aaaa"], ["xyz", "xyz"], ["ab", "aab"], ["abc", "acb"]]
 + [stampCase(ri(1, 4), ri(5, 30), "ab", R.random() < .7) for _ in range(5)]
 + [stampCase(5, 300, "abc"), stampCase(3, 300, "ab"), ["ab" * 3 + "c", "ab" * 147 + "c"]])

# ---------------- 946 Validate Stack Sequences ----------------
def validateStackSequences(pushed, popped):
    st = []; j = 0
    for x in pushed:
        st.append(x)
        while st and st[-1] == popped[j]: st.pop(); j += 1
    return j == len(popped)
def vss_b(pushed, popped):
    @lru_cache(None)
    def go(i, j, st):
        if j == len(popped): return True
        if st and st[-1] == popped[j] and go(i, j + 1, st[:-1]): return True
        return i < len(pushed) and go(i + 1, j, st + (pushed[i],))
    return go(0, 0, ())
def vssCase(n, real):
    a = R.sample(range(0, 1000), n)
    if not real: return [a, R.sample(a, n)]
    st, out, i = [], [], 0
    while len(out) < n:
        if i < n and (not st or R.random() < .5): st.append(a[i]); i += 1
        else: out.append(st.pop())
    return [a, out]
check(validateStackSequences, vss_b, lambda: vssCase(ri(1, 7), R.random() < .5))
P(946, "validateStackSequences", [["pushed", "number[]"], ["popped", "number[]"]], "boolean",
"""Start with an empty stack. The values of `pushed` must be pushed in that order, and pops may happen at any time in between. Both arrays hold the same distinct values. Return `true` if some interleaving of pushes and pops makes the popped values come out exactly in the order of `popped`.

Constraints: 1 ≤ pushed.length ≤ 1000, popped is a permutation of pushed, 0 ≤ values < 1000, all distinct.""", validateStackSequences,
 [[[1, 2, 3, 4], [2, 4, 3, 1]], [[1, 2, 3, 4], [4, 1, 3, 2]], [[5], [5]], [[1, 2, 3], [1, 2, 3]], [[1, 2, 3], [3, 1, 2]]]
 + [vssCase(ri(2, 30), R.random() < .5) for _ in range(5)] + [vssCase(1000, True), vssCase(1000, False)])

# ---------------- 1003 Check If Word Is Valid After Substitutions ----------------
def isValid(s):
    st = []
    for ch in s:
        st.append(ch)
        if len(st) >= 3 and st[-3:] == ["a", "b", "c"]: del st[-3:]
    return not st
def iv_b(s):
    while "abc" in s: s = s.replace("abc", "")
    return s == ""
def abcGood(k):
    s = ""
    for _ in range(k):
        i = ri(0, len(s)); s = s[:i] + "abc" + s[i:]
    return s
def abcCase(k):
    s = abcGood(k)
    if R.random() < .5:
        i = ri(0, len(s) - 1); s = s[:i] + R.choice("abc") + s[i + 1:]
    return [s]
check(isValid, iv_b, lambda: abcCase(ri(1, 5)))
P(1003, "isValid", [["s", "string"]], "boolean",
"""Begin with an empty string `t`. One step inserts the three-letter string `"abc"` into `t` at any position (front, end, or between two characters). Return `true` if `s` can be produced by some number of steps.

Constraints: 1 ≤ s.length ≤ 6000, s contains only 'a', 'b' and 'c'.""", isValid,
 [["aabcbc"], ["abcabcababcc"], ["abccba"], ["c"], ["abc"], ["aabbcc"], ["ab"]]
 + [abcCase(ri(2, 20)) for _ in range(5)] + [[abcGood(2000)], abcCase(2000)])

# ---------------- 1006 Clumsy Factorial ----------------
def clumsy(n):
    st = [n]; k = 0
    for x in range(n - 1, 0, -1):
        op = k % 4
        if op == 0: st[-1] *= x
        elif op == 1: st[-1] = st[-1] // x if st[-1] >= 0 else -((-st[-1]) // x)
        elif op == 2: st.append(x)
        else: st.append(-x)
        k += 1
    return sum(st)
def clumsy_b(n):
    e = str(n)
    for i, x in enumerate(range(n - 1, 0, -1)): e += "*//+-"[[0, 1, 3, 4][i % 4]:[1, 3, 4, 5][i % 4]] + str(x)
    return eval(e)
for n in range(1, 60): assert clumsy(n) == clumsy_b(n), n
assert clumsy(4) == 7 and clumsy(10) == 12
P(1006, "clumsy", [["n", "number"]], "number",
"""Write the integers `n, n-1, ..., 1` in a row and put operators between neighbours, cycling through multiply `*`, divide `/`, add `+`, subtract `-` in that order (starting with `*`). Evaluate the expression with the usual precedence: `*` and `/` before `+` and `-`, left to right within the same level, and division rounding down (all operands of each division are positive). For example `n = 5` gives `5 * 4 / 3 + 2 - 1 = 7`. Return the value.

Constraints: 1 ≤ n ≤ 10⁴.""", clumsy,
 [[4], [10], [1], [2], [3], [5], [6], [7], [8], [100], [9999], [10000]])

# ---------------- 1019 Next Greater Node In Linked List ----------------
def nextLargerNodes(head):
    a = head; res = [0] * len(a); st = []
    for i, x in enumerate(a):
        while st and a[st[-1]] < x: res[st.pop()] = x
        st.append(i)
    return res
def nln_b(a): return [next((y for y in a[i + 1:] if y > x), 0) for i, x in enumerate(a)]
check(nextLargerNodes, nln_b, lambda: [arr(ri(1, 10), 1, 6)])
P(1019, "nextLargerNodes", [["head", "ListNode"]], "number[]",
"""You get the head of a linked list with `n` nodes. For each node, find the value of the first node after it whose value is strictly larger. Return these values as an array in list order, using 0 for nodes that have no such node.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ node value ≤ 10⁵.""", nextLargerNodes,
 [[[2, 1, 5]], [[2, 7, 4, 3, 5]], [[9]], [[3, 3, 3]], [[1, 2, 3, 4, 5]]]
 + [[arr(ri(5, 40), 1, 10)] for _ in range(4)]
 + [[list(range(600, 0, -1)) + [601]], [arr(2000, 1, 10**5)]])

# ---------------- 1021 Remove Outermost Parentheses ----------------
def removeOuterParentheses(s):
    out = []; d = 0
    for ch in s:
        if ch == "(":
            if d: out.append(ch)
            d += 1
        else:
            d -= 1
            if d: out.append(ch)
    return "".join(out)
def rop_b(s):
    out, start, d = "", 0, 0
    for i, ch in enumerate(s):
        d += 1 if ch == "(" else -1
        if d == 0: out += s[start + 1:i]; start = i + 1
    return out
def vpsMany(k, m): return "".join(vps(ri(1, m)) for _ in range(k))
check(removeOuterParentheses, rop_b, lambda: [vpsMany(ri(1, 4), 4)])
P(1021, "removeOuterParentheses", [["s", "string"]], "string",
"""`s` is a non-empty valid parentheses string. Split it into its primitive parts: the shortest non-empty valid pieces whose concatenation is `s` (none of them can be split further into two non-empty valid strings). Remove the outermost pair of parentheses from each part and return the concatenation of what remains.

Constraints: 1 ≤ s.length ≤ 10⁴, s is a valid parentheses string.""", removeOuterParentheses,
 [["(()())(())"], ["()()"], ["((()))(())()"], ["()"], ["(())"]]
 + [[vpsMany(ri(1, 6), 6)] for _ in range(4)] + [[vpsMany(100, 40)], ["(" * 5000 + ")" * 5000]])

# ---------------- 1047 Remove All Adjacent Duplicates In String ----------------
def removeDuplicates(s):
    st = []
    for ch in s:
        if st and st[-1] == ch: st.pop()
        else: st.append(ch)
    return "".join(st)
def rd_b(s):
    while True:
        for i in range(len(s) - 1):
            if s[i] == s[i + 1]: s = s[:i] + s[i + 2:]; break
        else: return s
check(removeDuplicates, rd_b, lambda: [word(ri(1, 14), "ab")])
P(1047, "removeDuplicates", [["s", "string"]], "string",
"""While `s` contains two equal letters next to each other, delete that pair. Return the final string (it does not depend on the order of deletions).

Constraints: 1 ≤ s.length ≤ 10⁴, s contains only lowercase letters.""", removeDuplicates,
 [["abbaca"], ["azxxzy"], ["aa"], ["a"], ["abcdef"]]
 + [[word(ri(5, 50), "ab")] for _ in range(4)] + [["ab" * 2500 + "ba" * 2500], [word(10000, "abc")]])

# ---------------- 1063 Number of Valid Subarrays ----------------
def validSubarrays(nums):
    n = len(nums); st = []; tot = 0
    for i in range(n - 1, -1, -1):
        while st and nums[st[-1]] >= nums[i]: st.pop()
        tot += (st[-1] if st else n) - i
        st.append(i)
    return tot
def vs_b(nums):
    n = len(nums)
    return sum(all(nums[i] <= nums[k] for k in range(i, j + 1)) for i in range(n) for j in range(i, n))
check(validSubarrays, vs_b, lambda: [arr(ri(1, 10), 0, 5)])
P(1063, "validSubarrays", [["nums", "number[]"]], "number",
"""Count the non-empty contiguous subarrays whose first (leftmost) element is less than or equal to every other element of that subarray.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁵.""", validSubarrays,
 [[[1, 4, 2, 5, 3]], [[3, 2, 1]], [[2, 2, 2]], [[7]], [[1, 2, 3, 4]]]
 + [[arr(ri(5, 50), 0, 10)] for _ in range(4)] + [[list(range(2000))], [arr(3000, 0, 10**5)]])

# ---------------- 1081 Smallest Subsequence of Distinct Characters ----------------
def smallestSubsequence(s):
    last = {c: i for i, c in enumerate(s)}; st = []; inst = set()
    for i, c in enumerate(s):
        if c in inst: continue
        while st and st[-1] > c and last[st[-1]] > i: inst.discard(st.pop())
        st.append(c); inst.add(c)
    return "".join(st)
def ss_b(s):
    k = len(set(s)); best = None
    for idx in combinations(range(len(s)), k):
        t = "".join(s[i] for i in idx)
        if len(set(t)) == k and (best is None or t < best): best = t
    return best
check(smallestSubsequence, ss_b, lambda: [word(ri(1, 10), "abcd")])
P(1081, "smallestSubsequence", [["s", "string"]], "string",
"""Among all subsequences of `s` that contain every distinct letter of `s` exactly once, return the lexicographically smallest.

Constraints: 1 ≤ s.length ≤ 10⁴, s contains only lowercase letters.""", smallestSubsequence,
 [["bcabc"], ["cbacdcbc"], ["a"], ["aaaa"], ["zyxw"]]
 + [[word(ri(5, 40), "abcde")] for _ in range(4)] + [[word(10000, "abcdefghijklmnopqrstuvwxyz")], [word(10000, "zyxwvu")]])

# ---------------- 1106 Parsing A Boolean Expression ----------------
def parseBoolExpr(expression):
    st = []
    for ch in expression:
        if ch == ",": continue
        if ch != ")": st.append(ch); continue
        vals = []
        while st[-1] != "(": vals.append(st.pop() == "t")
        st.pop(); op = st.pop()
        r = (not vals[0]) if op == "!" else all(vals) if op == "&" else any(vals)
        st.append("t" if r else "f")
    return st[-1] == "t"
def pbe_b(e):
    e = e.replace("t", "True").replace("f", "False").replace("!", "N").replace("&", "A").replace("|", "O")
    return bool(eval(e, {"N": lambda x: not x, "A": lambda *a: all(a), "O": lambda *a: any(a), "True": True, "False": False}))
def bexpr(size):
    if size <= 1 or R.random() < .15: return R.choice("tf")
    op = R.choice("!&|")
    if op == "!": return "!(" + bexpr(size - 1) + ")"
    k = ri(1, min(4, size)); parts = []
    for _ in range(k): parts.append(bexpr((size - 1) // k))
    return op + "(" + ",".join(parts) + ")"
def bigExpr(target):
    e = bexpr(1)
    while len(e) < target: e = R.choice("&|") + "(" + e + "," + bexpr(30) + ")" if R.random() < .8 else "!(" + e + ")"
    return e
check(parseBoolExpr, pbe_b, lambda: [bexpr(ri(1, 12))])
P(1106, "parseBoolExpr", [["expression", "string"]], "boolean",
"""Evaluate a boolean expression written with this grammar:

- `t` is true and `f` is false.
- `!(e)` is the logical NOT of `e`.
- `&(e1,e2,...,ek)` is the AND of one or more sub-expressions.
- `|(e1,e2,...,ek)` is the OR of one or more sub-expressions.

There are no spaces. Return the value of `expression`.

Constraints: 1 ≤ expression.length ≤ 2·10⁴, expression is valid and uses only the characters `t f ! & | ( ) ,`.""", parseBoolExpr,
 [["&(|(f),t)"], ["|(f,!(t),&(t,f))"], ["!(&(f,t))"], ["t"], ["f"], ["&(t,t,t,f)"]]
 + [[bexpr(ri(5, 40))] for _ in range(4)] + [[bigExpr(10000)], [bigExpr(20000)]])

# ---------------- 1172 Dinner Plate Stacks ----------------
def dinnerPlates(ops, args):
    cap = args[0][0]; stacks = []; avail = []; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "push":
            while avail and (avail[0] >= len(stacks) or len(stacks[avail[0]]) >= cap): heapq.heappop(avail)
            if avail: stacks[avail[0]].append(a[0])
            else: stacks.append([a[0]]); heapq.heappush(avail, len(stacks) - 1)
            continue
        if op == "pop":
            while stacks and not stacks[-1]: stacks.pop()
            i = len(stacks) - 1
        else: i = a[0]
        if i < 0 or i >= len(stacks) or not stacks[i]: out.append(-1); continue
        out.append(stacks[i].pop()); heapq.heappush(avail, i)
    return out
def dp_b(ops, args):
    cap = args[0][0]; st = []; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "push":
            for s in st:
                if len(s) < cap: s.append(a[0]); break
            else: st.append([a[0]])
        elif op == "pop":
            for s in reversed(st):
                if s: out.append(s.pop()); break
            else: out.append(-1)
        else:
            i = a[0]
            out.append(st[i].pop() if i < len(st) and st[i] else -1)
    return out
def dpCase(m, cap, imax):
    ops = ["DinnerPlates"]; args = [[cap]]
    for _ in range(m):
        r = R.random()
        if r < .5: ops.append("push"); args.append([ri(1, 2 * 10**4)])
        elif r < .7: ops.append("pop"); args.append([])
        else: ops.append("popAtStack"); args.append([ri(0, imax)])
    return [ops, args]
check(dinnerPlates, dp_b, lambda: dpCase(ri(1, 30), ri(1, 3), 6), 400)
P(1172, "dinnerPlates", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate an infinite row of stacks numbered from 0, each holding at most `capacity` values. `ops[i]` is an operation and `args[i]` its arguments:

- `"DinnerPlates"` with `[capacity]`: always the first operation; all stacks start empty.
- `"push"` with `[val]`: put `val` on the leftmost stack that is not full.
- `"pop"` with `[]`: remove and output the top of the rightmost non-empty stack, or output -1 if every stack is empty.
- `"popAtStack"` with `[index]`: remove and output the top of stack `index`, or output -1 if that stack is empty.

Return the outputs of all `pop` and `popAtStack` operations, in order.

Constraints: 1 ≤ capacity ≤ 2·10⁴, 1 ≤ val ≤ 2·10⁴, 0 ≤ index ≤ 10⁵, 2 ≤ ops.length ≤ 800.""", dinnerPlates,
 [[["DinnerPlates", "push", "push", "push", "push", "push", "popAtStack", "push", "push", "popAtStack", "popAtStack", "pop", "pop", "pop", "pop", "pop"],
   [[2], [1], [2], [3], [4], [5], [0], [20], [21], [0], [2], [], [], [], [], []]],
  [["DinnerPlates", "pop", "push", "popAtStack", "pop"], [[1], [], [7], [5], []]],
  [["DinnerPlates", "push", "push", "push", "popAtStack", "push", "pop"], [[3], [1], [2], [3], [0], [9], []]]]
 + [dpCase(ri(10, 60), ri(1, 4), 10) for _ in range(4)]
 + [dpCase(799, 2, 300), dpCase(799, 50, 30), dpCase(500, 1, 300)])

# ---------------- 1190 Reverse Substrings Between Each Pair of Parentheses ----------------
def reverseParentheses(s):
    st = [[]]
    for ch in s:
        if ch == "(": st.append([])
        elif ch == ")": t = st.pop(); st[-1].extend(reversed(t))
        else: st[-1].append(ch)
    return "".join(st[0])
def rp_b(s):
    while "(" in s:
        m = re.search(r"\(([a-z]*)\)", s); s = s[:m.start()] + m.group(1)[::-1] + s[m.end():]
    return s
def rpCase(n):
    v = vps(n // 2); out = []
    for ch in v:
        out.append(ch)
        if R.random() < .6: out.append(word(ri(1, 3), "abcdefg"))
    return ["".join(out)]
check(reverseParentheses, rp_b, lambda: rpCase(ri(0, 10)))
P(1190, "reverseParentheses", [["s", "string"]], "string",
"""`s` has lowercase letters and balanced parentheses. Reverse the text inside every matching pair of parentheses, working from the innermost pairs outward, and return the result with all parentheses removed.

Constraints: 1 ≤ s.length ≤ 2000, s contains lowercase letters and balanced parentheses.""", reverseParentheses,
 [["(abcd)"], ["(u(love)i)"], ["(ed(et(oc))el)"], ["a"], ["a()b"], ["((ab)c)"]]
 + [rpCase(ri(4, 40)) for _ in range(4)] + [rpCase(800), ["(" * 300 + word(400, "xyz") + ")" * 300]])

# ---------------- 1209 Remove All Adjacent Duplicates in String II ----------------
def removeDuplicatesK(s, k):
    st = []
    for ch in s:
        if st and st[-1][0] == ch:
            st[-1][1] += 1
            if st[-1][1] == k: st.pop()
        else: st.append([ch, 1])
    return "".join(c * n for c, n in st)
def rdk_b(s, k):
    while True:
        for i in range(len(s) - k + 1):
            if len(set(s[i:i + k])) == 1: s = s[:i] + s[i + k:]; break
        else: return s
check(removeDuplicatesK, rdk_b, lambda: [word(ri(1, 16), "ab"), ri(2, 4)])
P(1209, "removeDuplicates", [["s", "string"], ["k", "number"]], "string",
"""While `s` contains `k` equal letters in a row, delete such a block of `k` letters (the remaining parts join up). Return the final string (it does not depend on the order of deletions).

Constraints: 1 ≤ s.length ≤ 10⁴, 2 ≤ k ≤ 10⁴, s contains only lowercase letters.""", removeDuplicatesK,
 [["abcd", 2], ["deeedbbcccbdaa", 3], ["pbbcggttciiippooaais", 2], ["aaa", 3], ["aaaa", 3]]
 + [[word(ri(5, 60), "ab"), ri(2, 4)] for _ in range(4)]
 + [["a" * 4000 + "b" * 3999, 3], [word(8000, "ab"), 2], ["abc" * 1000 + "cba" * 1000, 2]])

# ---------------- 1249 Minimum Remove to Make Valid Parentheses ----------------
def minRemoveToMakeValid(s):
    st = []; bad = set()
    for i, ch in enumerate(s):
        if ch == "(": st.append(i)
        elif ch == ")":
            if st: st.pop()
            else: bad.add(i)
    bad.update(st)
    return "".join(ch for i, ch in enumerate(s) if i not in bad)
def okp(t):
    d = 0
    for ch in t:
        d += (ch == "(") - (ch == ")")
        if d < 0: return False
    return d == 0
for _ in range(200):
    s = word(ri(1, 10), "()a"); r = minRemoveToMakeValid(s)
    best = min(len(s) - len(t) for k in range(len(s) + 1) for idx in combinations(range(len(s)), k)
               for t in ["".join(s[i] for i in idx)] if okp(t))
    assert okp(r) and len(s) - len(r) == best, s
P(1249, "minRemoveToMakeValid", [["s", "string"]], "string",
"""`s` has lowercase letters and parentheses. Remove the fewest parentheses so that the parentheses of the result are balanced (every `')'` closes an earlier `'('` and none is left open).

To make the answer unique, match parentheses in the usual way: scanning left to right, each `')'` is matched with the nearest earlier `'('` that is still unmatched. Remove exactly the parentheses that end up unmatched, and return the resulting string.

Constraints: 1 ≤ s.length ≤ 10⁴, s contains '(', ')' and lowercase letters.""", minRemoveToMakeValid,
 [["ab(c)d)e"], ["x)(y((z)"], ["))(("], ["abc"], ["()"], [")a("]]
 + [[word(ri(5, 40), "()ab")] for _ in range(4)] + [[word(10000, "()()(a")], [word(10000, "())b")]])

# ---------------- 1381 Design a Stack With Increment Operation ----------------
def customStack(ops, args):
    cap = args[0][0]; st = []; inc = []; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "push":
            if len(st) < cap: st.append(a[0]); inc.append(0)
        elif op == "pop":
            if not st: out.append(-1); continue
            d = inc.pop()
            if inc: inc[-1] += d
            out.append(st.pop() + d)
        else:
            k = min(a[0], len(st))
            if k: inc[k - 1] += a[1]
    return out
def cs_b(ops, args):
    cap = args[0][0]; st = []; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "push":
            if len(st) < cap: st.append(a[0])
        elif op == "pop": out.append(st.pop() if st else -1)
        else:
            for i in range(min(a[0], len(st))): st[i] += a[1]
    return out
def csCase(m, cap, kmax):
    ops = ["CustomStack"]; args = [[cap]]
    for _ in range(m):
        r = R.random()
        if r < .45: ops.append("push"); args.append([ri(1, 1000)])
        elif r < .7: ops.append("pop"); args.append([])
        else: ops.append("increment"); args.append([ri(1, kmax), ri(0, 100)])
    return [ops, args]
check(customStack, cs_b, lambda: csCase(ri(1, 30), ri(1, 6), 8))
P(1381, "customStack", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate a stack with a size limit and a bulk increment. `ops[i]` is an operation and `args[i]` its arguments:

- `"CustomStack"` with `[maxSize]`: always the first operation; creates an empty stack that holds at most `maxSize` elements.
- `"push"` with `[x]`: push `x` on top, unless the stack already has `maxSize` elements, in which case nothing happens.
- `"pop"` with `[]`: remove and output the top element, or output -1 if the stack is empty.
- `"increment"` with `[k, val]`: add `val` to each of the bottom `k` elements (to all elements if there are fewer than `k`).

Return the outputs of the `pop` operations, in order.

Constraints: 1 ≤ maxSize ≤ 1000, 1 ≤ x ≤ 1000, 1 ≤ k ≤ 1000, 0 ≤ val ≤ 100, 2 ≤ ops.length ≤ 1000.""", customStack,
 [[["CustomStack", "push", "push", "pop", "push", "push", "push", "increment", "increment", "pop", "pop", "pop", "pop"],
   [[3], [1], [2], [], [2], [3], [4], [5, 100], [2, 100], [], [], [], []]],
  [["CustomStack", "pop", "push", "increment", "pop"], [[1], [], [5], [3, 7], []]],
  [["CustomStack", "push", "push", "push", "increment", "pop", "pop", "pop"], [[2], [4], [6], [8], [1, 10], [], [], []]]]
 + [csCase(ri(10, 80), ri(1, 10), 12) for _ in range(4)]
 + [csCase(999, 1000, 1000), csCase(999, 200, 1000)])

# ---------------- 1441 Build an Array With Stack Operations ----------------
def buildArray(target, n):
    out = []; want = set(target)
    for x in range(1, target[-1] + 1):
        out.append("Push")
        if x not in want: out.append("Pop")
    return out
def ba_b(target, n):
    out = []; st = []; j = 0; x = 1
    while st != target:
        out.append("Push"); st.append(x)
        if st[-1] != target[j]: st.pop(); out.append("Pop")
        else: j += 1
        x += 1
    return out
def baCase(n): return [sorted(R.sample(range(1, n + 1), ri(1, n))), n]
check(buildArray, ba_b, lambda: baCase(ri(1, 10)))
P(1441, "buildArray", [["target", "number[]"], ["n", "number"]], "string[]",
"""You read the numbers `1, 2, ..., n` one at a time, in that order, and keep a stack that starts empty. For each number you read you must `"Push"` it; you may then `"Pop"` the top of the stack. Stop as soon as the stack, from bottom to top, equals `target` (a strictly increasing array).

Using the fewest operations, which means popping a number right after pushing it exactly when it is not in `target`, return the list of operations performed.

Constraints: 1 ≤ target.length ≤ n ≤ 100, 1 ≤ target[i] ≤ n, target is strictly increasing.""", buildArray,
 [[[1, 3], 3], [[1, 2, 3], 3], [[2, 4], 6], [[1], 1], [[5], 5], [[1, 2], 10]]
 + [baCase(ri(2, 30)) for _ in range(4)] + [[[100], 100], baCase(100)])

# ---------------- 1472 Design Browser History ----------------
def browserHistory(ops, args):
    hist = [args[0][0]]; cur = 0; end = 0; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "visit":
            cur += 1
            if cur < len(hist): hist[cur] = a[0]
            else: hist.append(a[0])
            end = cur
        elif op == "back": cur = max(0, cur - int(a[0])); out.append(hist[cur])
        else: cur = min(end, cur + int(a[0])); out.append(hist[cur])
    return out
def bh_b(ops, args):
    back = [args[0][0]]; fwd = []; out = []
    for op, a in zip(ops[1:], args[1:]):
        if op == "visit": back.append(a[0]); fwd = []
        elif op == "back":
            for _ in range(int(a[0])):
                if len(back) > 1: fwd.append(back.pop())
            out.append(back[-1])
        else:
            for _ in range(int(a[0])):
                if fwd: back.append(fwd.pop())
            out.append(back[-1])
    return out
def url(): return word(ri(1, 4), "abcdefghij") + ".com"
def bhCase(m, smax):
    ops = ["BrowserHistory"]; args = [[url()]]
    for _ in range(m):
        r = R.random()
        if r < .4: ops.append("visit"); args.append([url()])
        else: ops.append(R.choice(["back", "forward"])); args.append([str(ri(1, smax))])
    return [ops, args]
check(browserHistory, bh_b, lambda: bhCase(ri(1, 25), 4))
P(1472, "browserHistory", [["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Simulate the history of a single browser tab. `ops[i]` is an operation and `args[i]` its arguments, all given as strings:

- `"BrowserHistory"` with `[homepage]`: always the first operation; the tab opens `homepage`.
- `"visit"` with `[url]`: open `url` from the current page. This discards all forward history.
- `"back"` with `[steps]`: move back up to `steps` pages (stop at the oldest page) and output the current page's URL.
- `"forward"` with `[steps]`: move forward up to `steps` pages (stop at the newest page) and output the current page's URL.

`steps` is a positive integer written in decimal. Return the outputs of the `back` and `forward` operations, in order.

Constraints: 1 ≤ url length ≤ 20, URLs use lowercase letters and '.', 1 ≤ steps ≤ 100, 2 ≤ ops.length ≤ 800.""", browserHistory,
 [[["BrowserHistory", "visit", "visit", "visit", "back", "back", "forward", "visit", "forward", "back", "back"],
   [["home.com"], ["a.com"], ["b.com"], ["c.com"], ["1"], ["1"], ["1"], ["d.com"], ["2"], ["2"], ["7"]]],
  [["BrowserHistory", "back", "forward"], [["x.com"], ["3"], ["3"]]],
  [["BrowserHistory", "visit", "back", "visit", "forward", "back"], [["p.com"], ["q.com"], ["1"], ["r.com"], ["1"], ["1"]]]]
 + [bhCase(ri(10, 60), 5) for _ in range(4)] + [bhCase(700, 3), bhCase(700, 100)])

# ---------------- 1475 Final Prices With a Special Discount ----------------
def finalPrices(prices):
    res = prices[:]; st = []
    for i, p in enumerate(prices):
        while st and prices[st[-1]] >= p: j = st.pop(); res[j] -= p
        st.append(i)
    return res
def fp_b(prices): return [p - next((q for q in prices[i + 1:] if q <= p), 0) for i, p in enumerate(prices)]
check(finalPrices, fp_b, lambda: [arr(ri(1, 10), 1, 8)])
P(1475, "finalPrices", [["prices", "number[]"]], "number[]",
"""`prices[i]` is the price of item `i`. Buying item `i` earns a discount equal to `prices[j]`, where `j` is the smallest index with `j > i` and `prices[j] ≤ prices[i]`; if there is no such `j`, there is no discount. Return the price paid for each item.

Constraints: 1 ≤ prices.length ≤ 2000, 1 ≤ prices[i] ≤ 1000.""", finalPrices,
 [[[8, 4, 6, 2, 3]], [[1, 2, 3, 4, 5]], [[10, 1, 1, 6]], [[7]], [[5, 5, 5]]]
 + [[arr(ri(5, 40), 1, 20)] for _ in range(4)] + [[list(range(1, 501)) + list(range(500, 0, -1))], [arr(2000, 1, 1000)]])

# ---------------- 1541 Minimum Insertions to Balance a Parentheses String ----------------
def minInsertions(s):
    ins = need = 0
    for ch in s:
        if ch == "(":
            if need % 2: ins += 1; need -= 1
            need += 2
        else:
            need -= 1
            if need < 0: ins += 1; need = 1
    return ins + need
def mi_b(s):
    n = len(s); cap = 2 * n + 4
    dist = {(0, 0, 0): 0}; dq = deque([(0, 0, 0)])
    while dq:
        st = dq.popleft(); i, o, h = st; d = dist[st]
        if i == n and o == 0 and h == 0: return d
        def go(ch, ni, c):
            if ch == "(":
                if h or o >= cap: return
                ns = (ni, o + 1, 0)
            else:
                if h: ns = (ni, o - 1, 0)
                elif o: ns = (ni, o, 1)
                else: return
            if ns not in dist or dist[ns] > d + c:
                dist[ns] = d + c
                (dq.appendleft if c == 0 else dq.append)(ns)
        if i < n: go(s[i], i + 1, 0)
        go("(", i, 1); go(")", i, 1)
check(minInsertions, mi_b, lambda: [paren(ri(1, 9), .4)])
P(1541, "minInsertions", [["s", "string"]], "number",
"""In this problem every `'('` must be closed by two consecutive characters `'))'`. A string is balanced if it can be built from: the empty string; the concatenation of two balanced strings; or `'('` + a balanced string + `'))'`. So `"())"` and `"())(())))"` are balanced but `"()"` and `")()"` are not.

You may insert `'('` or `')'` anywhere. Return the fewest insertions that make `s` balanced.

Constraints: 1 ≤ s.length ≤ 10⁴, s contains only '(' and ')'.""", minInsertions,
 [["(()))"], ["())"], ["))())("], ["("], [")"], ["))"], ["()()"]]
 + [[paren(ri(5, 40), .4)] for _ in range(4)] + [[paren(10000, .35)], ["(" * 5000 + ")" * 5000]])

# ---------------- 1544 Make The String Great ----------------
def makeGood(s):
    st = []
    for ch in s:
        if st and st[-1] != ch and st[-1].lower() == ch.lower(): st.pop()
        else: st.append(ch)
    return "".join(st)
def mg_b(s):
    while True:
        for i in range(len(s) - 1):
            if s[i] != s[i + 1] and s[i].lower() == s[i + 1].lower(): s = s[:i] + s[i + 2:]; break
        else: return s
check(makeGood, mg_b, lambda: [word(ri(1, 14), "aAbB")])
P(1544, "makeGood", [["s", "string"]], "string",
"""`s` has upper- and lowercase English letters. While two neighbouring characters are the same letter in different cases (like `"aA"` or `"Bb"`), delete both. Return the final string (it does not depend on the order of deletions); it may be empty.

Constraints: 1 ≤ s.length ≤ 2000, s contains only English letters.""", makeGood,
 [["leEeetcode"], ["abBAcC"], ["s"], ["aa"], ["Aa"]]
 + [[word(ri(5, 40), "aAbBc")] for _ in range(4)] + [[word(2000, "aAbB")], ["abc" * 333 + "CBA" * 333]])

# ---------------- 1598 Crawler Log Folder ----------------
def minOperations(logs):
    d = 0
    for x in logs:
        if x == "../": d = max(0, d - 1)
        elif x != "./": d += 1
    return d
def crawl(m):
    return [R.choice(["../", "./", word(ri(1, 3), "abc12") + "/", word(ri(1, 3), "xyz") + "/"]) for _ in range(m)]
P(1598, "minOperations", [["logs", "string[]"]], "number",
"""A file system starts in the main folder. `logs` lists folder-change operations in order:

- `"../"`: go to the parent folder (stay put if already in the main folder).
- `"./"`: stay in the same folder.
- `"x/"`: go into the child folder named `x` (it always exists).

After all operations, return the fewest operations needed to get back to the main folder.

Constraints: 1 ≤ logs.length ≤ 1000, folder names have 1 to 8 lowercase letters or digits.""", minOperations,
 [[["d1/", "d2/", "../", "d21/", "./"]], [["d1/", "d2/", "./", "d3/", "../", "d31/"]], [["a/", "../", "../", "../"]], [["./"]], [["x/"]]]
 + [[crawl(ri(5, 30))] for _ in range(4)] + [[crawl(1000)], [["a/"] * 600 + ["../"] * 300]])

# ---------------- 1614 Maximum Nesting Depth of the Parentheses ----------------
def maxDepth(s):
    d = best = 0
    for ch in s:
        if ch == "(": d += 1; best = max(best, d)
        elif ch == ")": d -= 1
    return best
def md_b(s):
    t = "".join(c for c in s if c in "()"); k = 0
    while t: t = t.replace("()", ""); k += 1
    return k
def mdCase(n):
    v = vps(n); out = []
    for ch in v:
        if R.random() < .4: out.append(R.choice("0123456789+-*/"))
        out.append(ch)
    return ["".join(out)]
check(maxDepth, md_b, lambda: mdCase(ri(0, 8)))
P(1614, "maxDepth", [["s", "string"]], "number",
"""`s` is an expression with digits, the operators `+ - * /` and balanced parentheses. Return the largest number of parentheses pairs that enclose a single position of `s` at the same time (its nesting depth).

Constraints: 1 ≤ s.length ≤ 10⁴, the parentheses in s are balanced.""", maxDepth,
 [["(1+(2*3)+((8)/4))+1"], ["(1)+((2))+(((3)))"], ["7"], ["()()"], ["1+(2)"]]
 + [mdCase(ri(3, 30)) for _ in range(4)] + [mdCase(3000), ["(" * 5000 + ")" * 5000]])

# ---------------- 1673 Find the Most Competitive Subsequence ----------------
def mostCompetitive(nums, k):
    st = []; n = len(nums)
    for i, x in enumerate(nums):
        while st and st[-1] > x and len(st) - 1 + n - i >= k: st.pop()
        if len(st) < k: st.append(x)
    return st
def mc_b(nums, k): return list(min(combinations(nums, k)))
check(mostCompetitive, mc_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 9), 0, 6)))
P(1673, "mostCompetitive", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Return the lexicographically smallest subsequence of `nums` with exactly `k` elements. Two sequences of the same length compare at their first differing position: the one with the smaller value there is smaller.

Constraints: 1 ≤ k ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁴.""", mostCompetitive,
 [[[3, 5, 2, 6], 2], [[2, 4, 3, 3, 5, 4, 9, 6], 4], [[7], 1], [[1, 2, 3], 3], [[5, 4, 3, 2, 1], 2]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(5, 40), 0, 9)) for _ in range(4)]
 + [[arr(3000, 0, 10**4), 500], [list(range(1500, 0, -1)), 700]])

# ---------------- 1700 Number of Students Unable to Eat Lunch ----------------
def countStudents(students, sandwiches):
    c = [students.count(0), students.count(1)]
    for i, s in enumerate(sandwiches):
        if c[s] == 0: return len(sandwiches) - i
        c[s] -= 1
    return 0
def cs2_b(students, sandwiches):
    q = deque(students); st = list(sandwiches); miss = 0
    while q and miss < len(q):
        if q[0] == st[0]: q.popleft(); st.pop(0); miss = 0
        else: q.append(q.popleft()); miss += 1
    return len(q)
def lunchCase(n): a = arr(n, 0, 1); return [a, R.sample(a, n) if R.random() < .3 else arr(n, 0, 1)]
check(countStudents, cs2_b, lambda: lunchCase(ri(1, 10)))
P(1700, "countStudents", [["students", "number[]"], ["sandwiches", "number[]"]], "number",
"""Students stand in a queue (`students[0]` is at the front) and sandwiches form a stack (`sandwiches[0]` is on top). Each student and each sandwich is of type 0 or 1, and the counts are equal. Repeatedly: if the front student likes the top sandwich (same type), they take it and leave; otherwise they go to the back of the queue. This stops when no student in the queue wants the top sandwich. Return how many students are left without food.

Constraints: 1 ≤ students.length = sandwiches.length ≤ 100, each value is 0 or 1.""", countStudents,
 [[[1, 1, 0, 0], [0, 1, 0, 1]], [[1, 1, 1, 0, 0, 1], [1, 0, 0, 0, 1, 1]], [[0], [1]], [[1], [1]], [[0, 0, 0], [0, 0, 0]]]
 + [lunchCase(ri(3, 30)) for _ in range(4)] + [lunchCase(100), [[0] * 50 + [1] * 50, [1] * 50 + [0] * 50]])

# ---------------- 1717 Maximum Score From Removing Substrings ----------------
def maximumGain(s, x, y):
    def strip(s, a, b, v):
        st = []; sc = 0
        for ch in s:
            if st and st[-1] == a and ch == b: st.pop(); sc += v
            else: st.append(ch)
        return "".join(st), sc
    if x >= y: s, p = strip(s, "a", "b", x); _, q = strip(s, "b", "a", y)
    else: s, p = strip(s, "b", "a", y); _, q = strip(s, "a", "b", x)
    return p + q
def mg2_b(s, x, y):
    @lru_cache(None)
    def go(t):
        best = 0
        for i in range(len(t) - 1):
            if t[i:i + 2] == "ab": best = max(best, x + go(t[:i] + t[i + 2:]))
            elif t[i:i + 2] == "ba": best = max(best, y + go(t[:i] + t[i + 2:]))
        return best
    return go(s)
check(maximumGain, mg2_b, lambda: [word(ri(1, 11), "abx"), ri(1, 9), ri(1, 9)])
P(1717, "maximumGain", [["s", "string"], ["x", "number"], ["y", "number"]], "number",
"""You may repeatedly delete a substring `"ab"` from `s`, earning `x` points, or a substring `"ba"`, earning `y` points. After a deletion the two sides join up. Return the maximum total score.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, 1 ≤ x, y ≤ 10⁴, s contains only lowercase letters.""", maximumGain,
 [["cdbcbbaaabab", 4, 5], ["aabbaaxybbaabb", 5, 4], ["xyz", 3, 3], ["ab", 1, 1], ["aba", 2, 7]]
 + [[word(ri(5, 40), "abc"), ri(1, 20), ri(1, 20)] for _ in range(4)]
 + [[word(15000, "aab"), 10000, 9999], [word(10000, "abbz"), 3, 10000]])

# ---------------- 1762 Buildings With an Ocean View ----------------
def findBuildings(heights):
    out = []; mx = -1
    for i in range(len(heights) - 1, -1, -1):
        if heights[i] > mx: out.append(i); mx = heights[i]
    return out[::-1]
def fb_b(h): return [i for i in range(len(h)) if all(h[j] < h[i] for j in range(i + 1, len(h)))]
check(findBuildings, fb_b, lambda: [arr(ri(1, 10), 1, 6)])
P(1762, "findBuildings", [["heights", "number[]"]], "number[]",
"""Buildings stand in a row; `heights[i]` is the height of building `i`, and the ocean lies to the right of the last building. A building has an ocean view if every building to its right is strictly shorter. Return the indices of the buildings with an ocean view, in increasing order.

Constraints: 1 ≤ heights.length ≤ 2500, 1 ≤ heights[i] ≤ 10⁹.""", findBuildings,
 [[[4, 2, 3, 1]], [[4, 3, 2, 1]], [[1, 3, 2, 4]], [[2, 2, 2]], [[5]]]
 + [[arr(ri(5, 40), 1, 10)] for _ in range(4)] + [[list(range(1200, 0, -1))], [arr(2500, 1, 10**6)]])

# ---------------- 1776 Car Fleet II ----------------
def getCollisionTimes(cars):
    n = len(cars); res = [None] * n; st = []
    for i in range(n - 1, -1, -1):
        p, s = cars[i]
        while st:
            j = st[-1]; pj, sj = cars[j]
            if s <= sj: st.pop(); continue
            if res[j] is not None and Fraction(pj - p, s - sj) > res[j]: st.pop(); continue
            break
        if st: j = st[-1]; res[i] = Fraction(cars[j][0] - p, s - cars[j][1])
        st.append(i)
    return [-1.0 if r is None else round(float(r), 9) for r in res]
def gct_b(cars):
    n = len(cars); res = [-1.0] * n
    fl = [[i, i, Fraction(p), s] for i, (p, s) in enumerate(cars)]   # first, last, intercept, speed
    while True:
        best = None
        for k in range(len(fl) - 1):
            A, B = fl[k], fl[k + 1]
            if A[3] > B[3]:
                t = (B[2] - A[2]) / (A[3] - B[3])
                if best is None or t < best[0]: best = (t, k)
        if best is None: return res
        t, k = best; A, B = fl[k], fl[k + 1]
        res[A[1]] = round(float(t), 9)
        fl[k:k + 2] = [[A[0], B[1], B[2], B[3]]]
def carCase(n, P_, S):
    ps = sorted(R.sample(range(1, P_ + 1), n)); return [[[p, ri(1, S)] for p in ps]]
check(getCollisionTimes, gct_b, lambda: carCase(ri(1, 8), 30, 6))
P(1776, "getCollisionTimes", [["cars", "number[][]"]], "number[]",
"""Cars drive in the same direction along a one-lane road. `cars[i] = [position_i, speed_i]`, sorted by strictly increasing position. Cars are points. When a car catches up with the car directly ahead, they merge into one fleet that moves at the speed of the slower car (the one in front), and they occupy the same position from then on.

For each car `i`, return the time at which it collides with the next car ahead of it (car `i + 1`, or the fleet that car is in), or -1 if it never does. Answers within 10⁻⁵ of the true value are accepted.

Constraints: 1 ≤ cars.length ≤ 500, 1 ≤ position_i ≤ 10⁶, 1 ≤ speed_i ≤ 10⁶, positions strictly increasing.""", getCollisionTimes,
 [[[[1, 2], [2, 1], [4, 3], [7, 2]]], [[[3, 4], [5, 4], [6, 3], [9, 1]]], [[[5, 7]]], [[[1, 1], [2, 2], [3, 3]]], [[[1, 3], [2, 2], [3, 1]]]]
 + [carCase(ri(5, 30), 100, 10) for _ in range(4)] + [carCase(500, 10**6, 10**6), carCase(400, 10**4, 50)], cmp="float")

# ---------------- 1910 Remove All Occurrences of a Substring ----------------
def removeOccurrences(s, part):
    st = []; m = len(part)
    for ch in s:
        st.append(ch)
        if len(st) >= m and "".join(st[-m:]) == part: del st[-m:]
    return "".join(st)
def ro_b(s, part):
    while part in s: s = s.replace(part, "", 1)
    return s
check(removeOccurrences, ro_b, lambda: [word(ri(1, 14), "ab"), word(ri(1, 3), "ab")])
P(1910, "removeOccurrences", [["s", "string"], ["part", "string"]], "string",
"""While `s` contains `part` as a substring, delete the leftmost occurrence of `part` from `s`. Return the final string.

Constraints: 1 ≤ s.length ≤ 3000, 1 ≤ part.length ≤ 100, both contain only lowercase letters.""", removeOccurrences,
 [["daabcbaabcbc", "abc"], ["axxxxyyyyb", "xy"], ["aaa", "aaaa"], ["abab", "ab"], ["aab", "ab"]]
 + [[word(ri(5, 60), "ab"), word(ri(1, 3), "ab")] for _ in range(4)]
 + [["a" * 1500 + "b" * 1500, "ab"], [word(3000, "ab"), "aba"], ["x" * 1000 + "y" * 1000 + "z" * 1000, "xyz"]])

# ---------------- 1944 Number of Visible People in a Queue ----------------
def canSeePersonsCount(heights):
    n = len(heights); res = [0] * n; st = []
    for i in range(n - 1, -1, -1):
        c = 0
        while st and st[-1] < heights[i]: st.pop(); c += 1
        res[i] = c + (1 if st else 0)
        st.append(heights[i])
    return res
def cspc_b(h):
    n = len(h)
    return [sum(1 for j in range(i + 1, n) if min(h[i], h[j]) > max(h[i + 1:j], default=0)) for i in range(n)]
check(canSeePersonsCount, cspc_b, lambda: [R.sample(range(1, 20), ri(1, 10))])
P(1944, "canSeePersonsCount", [["heights", "number[]"]], "number[]",
"""People stand in a queue from left to right with distinct heights `heights[i]`. Person `i` can see person `j` (with `i < j`) if everyone strictly between them is shorter than both of them. For each person, return how many people to their right they can see.

Constraints: 1 ≤ heights.length ≤ 2000, 1 ≤ heights[i] ≤ 10⁵, all heights distinct.""", canSeePersonsCount,
 [[[10, 6, 8, 5, 11, 9]], [[5, 1, 2, 3, 10]], [[4]], [[1, 2, 3]], [[3, 2, 1]]]
 + [[R.sample(range(1, 100), ri(5, 40))] for _ in range(4)]
 + [[list(range(1, 1501))], [R.sample(range(1, 10**5 + 1), 2000)]])

# ---------------- 1950 Maximum of Minimum Values in All Subarrays ----------------
def findMaximums(nums):
    n = len(nums); L = [-1] * n; Rt = [n] * n; st = []
    for i in range(n):
        while st and nums[st[-1]] >= nums[i]: Rt[st.pop()] = i
        L[i] = st[-1] if st else -1
        st.append(i)
    ans = [0] * n
    for i in range(n):
        w = Rt[i] - L[i] - 1; ans[w - 1] = max(ans[w - 1], nums[i])
    for i in range(n - 2, -1, -1): ans[i] = max(ans[i], ans[i + 1])
    return ans
def fm_b(nums):
    n = len(nums); return [max(min(nums[s:s + w]) for s in range(n - w + 1)) for w in range(1, n + 1)]
check(findMaximums, fm_b, lambda: [arr(ri(1, 10), 0, 6)])
P(1950, "findMaximums", [["nums", "number[]"]], "number[]",
"""For each length `w` from 1 to `n`, consider all contiguous subarrays of `nums` of length `w`, take the minimum of each, and record the largest of those minimums. Return the array `ans` of length `n` where `ans[w - 1]` is that value.

Constraints: 1 ≤ n = nums.length ≤ 1500, 0 ≤ nums[i] ≤ 10⁹.""", findMaximums,
 [[[0, 1, 2, 4]], [[10, 20, 50, 10]], [[7]], [[3, 3, 3]], [[5, 1, 5]]]
 + [[arr(ri(5, 40), 0, 10)] for _ in range(4)] + [[arr(1500, 0, 10**5)], [list(range(500)) + list(range(500, 0, -1))]])

# ---------------- 1996 The Number of Weak Characters in the Game ----------------
def numberOfWeakCharacters(properties):
    p = sorted(properties, key=lambda x: (-x[0], x[1])); mx = 0; c = 0
    for a, d in p:
        if d < mx: c += 1
        mx = max(mx, d)
    return c
def nwc_b(p): return sum(any(b[0] > a[0] and b[1] > a[1] for b in p) for a in p)
check(numberOfWeakCharacters, nwc_b, lambda: [[[ri(1, 5), ri(1, 5)] for _ in range(ri(2, 10))]])
P(1996, "numberOfWeakCharacters", [["properties", "number[][]"]], "number",
"""Each character in a game has `properties[i] = [attack_i, defense_i]`. A character is weak if some other character has both a strictly greater attack and a strictly greater defense. Return the number of weak characters.

Constraints: 2 ≤ properties.length ≤ 1500, 1 ≤ attack_i, defense_i ≤ 10⁵.""", numberOfWeakCharacters,
 [[[[5, 5], [6, 3], [3, 6]]], [[[2, 2], [3, 3]]], [[[1, 5], [10, 4], [4, 3]]], [[[1, 1], [1, 2], [1, 3]]], [[[3, 3], [3, 3]]]]
 + [[[[ri(1, 10), ri(1, 10)] for _ in range(ri(5, 30))]] for _ in range(4)]
 + [[[[ri(1, 10**5), ri(1, 10**5)] for _ in range(1500)]], [[[i, 1001 - i] for i in range(1, 1001)]]])

# ---------------- 2030 Smallest K-Length Subsequence With Occurrences of a Letter ----------------
def smallestSubsequence2030(s, k, letter, repetition):
    n = len(s); rem = s.count(letter); st = []; cnt = 0
    for i, c in enumerate(s):
        while st and st[-1] > c and len(st) - 1 + n - i >= k and (st[-1] != letter or cnt - 1 + rem >= repetition):
            if st[-1] == letter: cnt -= 1
            st.pop()
        if len(st) < k:
            if c == letter: st.append(c); cnt += 1
            elif k - len(st) > repetition - cnt: st.append(c)
        if c == letter: rem -= 1
    return "".join(st)
def ssl_b(s, k, letter, repetition):
    return min("".join(t) for t in combinations(s, k) if t.count(letter) >= repetition)
def sslCase(n, abc):
    s = word(n, abc); letter = R.choice(abc)
    while letter not in s: s = word(n, abc)
    k = ri(1, n); rep = ri(1, min(k, s.count(letter)))
    return [s, k, letter, rep]
check(smallestSubsequence2030, ssl_b, lambda: sslCase(ri(1, 9), "abc"), 400)
P(2030, "smallestSubsequence", [["s", "string"], ["k", "number"], ["letter", "string"], ["repetition", "number"]], "string",
"""Return the lexicographically smallest subsequence of `s` that has length `k` and contains the character `letter` at least `repetition` times. Such a subsequence is guaranteed to exist: `letter` appears in `s` at least `repetition` times.

Constraints: 1 ≤ repetition ≤ k ≤ s.length ≤ 1.2·10⁴, s contains only lowercase letters, letter is a single lowercase letter.""", smallestSubsequence2030,
 [["leet", 3, "e", 1], ["leetcode", 4, "e", 2], ["bb", 2, "b", 2], ["cba", 1, "c", 1], ["zazb", 2, "z", 1]]
 + [sslCase(ri(5, 40), "abcd") for _ in range(4)]
 + [(lambda s: [s, 4000, "m", min(300, s.count("m"))])(word(12000, "abcdefghijklmnopqrstuvwxyz")), (lambda s: [s, 4000, "z", s.count("z") // 2])(word(8000, "yz"))])

# ---------------- 2104 Sum of Subarray Ranges ----------------
def subArrayRanges(nums):
    n = len(nums)
    def contrib(cmp):
        tot = 0; st = []
        for i in range(n + 1):
            while st and (i == n or cmp(nums[st[-1]], nums[i])):
                j = st.pop(); left = st[-1] if st else -1
                tot += nums[j] * (j - left) * (i - j)
            st.append(i)
        return tot
    return contrib(lambda a, b: a <= b) - contrib(lambda a, b: a >= b)
def sar_b(nums):
    n = len(nums); return sum(max(nums[i:j + 1]) - min(nums[i:j + 1]) for i in range(n) for j in range(i, n))
check(subArrayRanges, sar_b, lambda: [arr(ri(1, 9), -5, 5)])
P(2104, "subArrayRanges", [["nums", "number[]"]], "number",
"""The range of a subarray is its largest element minus its smallest element. Return the sum of the ranges of all non-empty contiguous subarrays of `nums`.

Constraints: 1 ≤ nums.length ≤ 1000, -10⁹ ≤ nums[i] ≤ 10⁹.""", subArrayRanges,
 [[[1, 2, 3]], [[1, 3, 3]], [[4, -2, -3, 4, 1]], [[5]], [[2, 2, 2, 2]]]
 + [[arr(ri(5, 40), -20, 20)] for _ in range(4)] + [[arr(1000, -10**9, 10**9)], [list(range(500, 0, -1)) + list(range(500))], [[-10**9, 10**9] * 500]])

# ---------------- 2116 Check if a Parentheses String Can Be Valid ----------------
def canBeValid(s, locked):
    n = len(s)
    if n % 2: return False
    b = 0
    for ch, l in zip(s, locked):
        b += -1 if (l == "1" and ch == ")") else 1
        if b < 0: return False
    b = 0
    for ch, l in zip(reversed(s), reversed(locked)):
        b += -1 if (l == "1" and ch == "(") else 1
        if b < 0: return False
    return True
def cbv_b(s, locked):
    free = [i for i in range(len(s)) if locked[i] == "0"]
    for bits in product("()", repeat=len(free)):
        t = list(s)
        for i, c in zip(free, bits): t[i] = c
        if okp(t): return True
    return False
check(canBeValid, cbv_b, lambda: (lambda n: [paren(n), word(n, "01")])(ri(1, 10)), 400)
P(2116, "canBeValid", [["s", "string"], ["locked", "string"]], "boolean",
"""`s` is a string of `'('` and `')'`, and `locked` is a binary string of the same length. If `locked[i]` is `'1'`, `s[i]` cannot change; if it is `'0'`, you may set `s[i]` to either parenthesis. Return `true` if you can make `s` a valid (balanced) parentheses string.

Constraints: 1 ≤ s.length = locked.length ≤ 4000, s contains only '(' and ')', locked contains only '0' and '1'.""", canBeValid,
 [["))()))", "010100"], ["()()", "0000"], [")", "0"], ["((", "01"], ["()", "11"], [")(", "11"], [")(", "00"]]
 + [(lambda n: [paren(n), word(n, "01")])(ri(4, 40) // 2 * 2) for _ in range(5)]
 + [[vps(2000), word(4000, "0111")], [paren(4000), word(4000, "0001")], [(lambda v: v[:1600] + ")" + v[1601:])(vps(2000)), "1" * 4000]])

# ---------------- 2197 Replace Non-Coprime Numbers in Array ----------------
def replaceNonCoprimes(nums):
    st = []
    for x in nums:
        while st:
            g = math.gcd(st[-1], x)
            if g == 1: break
            x = st.pop() // g * x
        st.append(x)
    return st
def rnc_b(nums):
    a = nums[:]
    while True:
        for i in range(len(a) - 1):
            g = math.gcd(a[i], a[i + 1])
            if g > 1: a[i:i + 2] = [a[i] // g * a[i + 1]]; break
        else: return a
DIVS = [d for d in range(1, 10**5 + 1) if 720720 % d == 0]
def rncCase(n):
    return [[R.choice(DIVS) if R.random() < .4 else R.choice([1, 13, 17, 19, 23, 29, 31, 37, 97, 99991, 1]) for _ in range(n)]]
check(replaceNonCoprimes, rnc_b, lambda: rncCase(ri(1, 10)))
for c in [rncCase(n) for n in range(5, 60)] + [rncCase(3000)]:
    assert max(replaceNonCoprimes(c[0])) <= 10**8
P(2197, "replaceNonCoprimes", [["nums", "number[]"]], "number[]",
"""While the array has two adjacent numbers that are not coprime (their greatest common divisor is greater than 1), replace those two numbers with their least common multiple. Return the final array; it does not depend on which pair is merged first. Every value in the final array, and every intermediate value, is at most 10⁸.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁵.""", replaceNonCoprimes,
 [[[6, 4, 3, 2, 7, 6, 2]], [[2, 2, 1, 1, 3, 3, 3]], [[5, 7, 11]], [[1]], [[4, 6]], [[10, 3, 15]]]
 + [rncCase(ri(5, 40)) for _ in range(4)] + [rncCase(3000), [[2] * 2500 + [3] * 2500]])

dump(__file__)

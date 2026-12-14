from pk import *
from fractions import Fraction
import posixpath
AZ = "abcdefghijklmnopqrstuvwxyz"

# ======================= bracket matching =======================

def isValid(s):
    pair = {")": "(", "]": "[", "}": "{"}; st = []
    for ch in s:
        if ch in pair:
            if not st or st.pop() != pair[ch]: return False
        else: st.append(ch)
    return not st
def isValid_b(s):
    while True:
        t = s.replace("()", "").replace("[]", "").replace("{}", "")
        if t == s: return s == ""
        s = t
def balanced(n):
    out, st = [], []
    for _ in range(n):
        if st and (R.random() < .5):
            out.append({"(": ")", "[": "]", "{": "}"}[st.pop()])
        else:
            c = R.choice("([{"); st.append(c); out.append(c)
    while st: out.append({"(": ")", "[": "]", "{": "}"}[st.pop()])
    return "".join(out)
def vcase(n):
    s = balanced(n)
    if R.random() < .5 and s:
        s = list(s); i = ri(0, len(s) - 1); s[i] = R.choice("()[]{}"); s = "".join(s)
    return [s]
check(isValid, isValid_b, lambda: [word(ri(1, 8), "()[]{}")], 400)
check(isValid, isValid_b, lambda: vcase(ri(1, 6)), 400)
P(20, "isValid", [["s", "string"]], "boolean",
"""The string `s` contains only the characters `(`, `)`, `[`, `]`, `{` and `}`. Return true if every closing bracket closes the most recent still-open bracket of the same kind, and no bracket is left open at the end.

Constraints: 1 ≤ s.length ≤ 10⁴.""", isValid,
 [["{[]}()"], ["([)]"], ["(("], [")"], ["()[]{}"], ["(]"]] + [vcase(ri(1, 40)) for _ in range(5)]
 + [[balanced(4000)], [balanced(4000)[:-1] + "]"], vcase(5000)])

def simplifyPath(path):
    st = []
    for part in path.split("/"):
        if part in ("", "."): continue
        if part == "..":
            if st: st.pop()
        else: st.append(part)
    return "/" + "/".join(st)
def simplifyPath_b(path):
    r = posixpath.normpath("/" + path.lstrip("/"))
    return r
def spcase(m):
    parts = [R.choice(["a", "b", "x1", ".", "..", "...", "", "a.b", "_d"]) for _ in range(m)]
    return ["/" + "/".join(parts) + R.choice(["", "/"])]
check(simplifyPath, simplifyPath_b, lambda: spcase(ri(0, 8)), 400)
P(71, "simplifyPath", [["path", "string"]], "string",
"""`path` is an absolute Unix-style path (it starts with `/`). Return its canonical form:

- it starts with a single `/`, and names are separated by exactly one `/`;
- `.` means the current directory and is dropped; `..` goes up one level (at the root it stays at the root);
- several consecutive slashes count as one, and there is no trailing slash (unless the result is just `/`);
- any other name, including ones made only of dots such as `...`, is an ordinary directory name.

Constraints: 1 ≤ path.length ≤ 3000; path consists of letters, digits, `.`, `/` and `_`, and starts with `/`.""", simplifyPath,
 [["/home//docs/./../pics/"], ["/../"], ["/a/.../b/../../c//"], ["/"], ["/./././"], ["/a/b/c/../../../.."]]
 + [spcase(ri(1, 15)) for _ in range(4)] + [spcase(600)])

# ======================= monotonic stack =======================

def largestRectangleArea(heights):
    st = []; best = 0; h = heights + [0]
    for i, x in enumerate(h):
        start = i
        while st and st[-1][1] >= x:
            j, y = st.pop(); best = max(best, y * (i - j)); start = j
        st.append((start, x))
    return best
def lra_b(heights):
    n = len(heights); best = 0
    for i in range(n):
        m = heights[i]
        for j in range(i, n):
            m = min(m, heights[j]); best = max(best, m * (j - i + 1))
    return best
check(largestRectangleArea, lra_b, lambda: [arr(ri(1, 10), 0, 6)])
P(84, "largestRectangleArea", [["heights", "number[]"]], "number",
"""A histogram has bars of width 1 standing side by side; `heights[i]` is the height of bar `i`. Return the area of the largest axis-aligned rectangle that fits entirely inside the histogram.

Constraints: 1 ≤ heights.length ≤ 3000, 0 ≤ heights[i] ≤ 10⁴.""", largestRectangleArea,
 [[[3, 1, 4, 5, 2, 3]], [[2, 4]], [[0]], [[5, 5, 5, 5]], [[1, 2, 3, 4, 5, 6]]]
 + [[arr(ri(1, 50), 0, 20)] for _ in range(3)] + [[arr(3000, 0, 10**4)], [list(range(1, 2001))]])

def evalRPN(tokens):
    st = []
    for t in tokens:
        if t in "+-*/" and len(t) == 1:
            b = st.pop(); a = st.pop()
            if t == "+": st.append(a + b)
            elif t == "-": st.append(a - b)
            elif t == "*": st.append(a * b)
            else: st.append(abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1))
        else: st.append(int(t))
    return st[0]
def tdiv(a, b):
    return int(Fraction(a, b))
def rpncase(n):
    # returns (tokens, value) built from a random expression tree
    while True:
        def gen(k):
            if k == 1:
                v = ri(-30, 30); return [str(v)], v
            l = ri(1, k - 1); ta, va = gen(l); tb, vb = gen(k - l)
            op = R.choice("+-*/")
            if op == "/" and vb == 0: op = "+"
            if op == "*" and abs(va * vb) > 10**6: op = "-"
            v = va + vb if op == "+" else va - vb if op == "-" else va * vb if op == "*" else tdiv(va, vb)
            return ta + tb + [op], v
        t, v = gen(n)
        if abs(v) < 2**31: return t, v
for _ in range(300):
    t, v = rpncase(ri(1, 8)); assert evalRPN(t) == v
P(150, "evalRPN", [["tokens", "string[]"]], "number",
"""`tokens` is an arithmetic expression in reverse Polish (postfix) notation: each token is an integer or one of `+`, `-`, `*`, `/`, and an operator applies to the two values before it. Evaluate it. Division between integers truncates toward zero. The expression is always valid, never divides by zero, and every intermediate value fits in a 32-bit signed integer.

Constraints: 1 ≤ tokens.length ≤ 4001, each number is in [-30, 30].""", evalRPN,
 [[["4", "13", "5", "/", "+"]], [["7", "-2", "/", "3", "*"]], [["-9"]], [["2", "3", "-"]], [["5", "1", "2", "+", "4", "*", "+", "3", "-"]]]
 + [[rpncase(ri(2, 30))[0]] for _ in range(4)] + [[rpncase(2001)[0]]])

def nextGreaterElement(nums1, nums2):
    nxt, st = {}, []
    for x in nums2:
        while st and st[-1] < x: nxt[st.pop()] = x
        st.append(x)
    return [nxt.get(x, -1) for x in nums1]
def nge_b(nums1, nums2):
    out = []
    for x in nums1:
        i = nums2.index(x); out.append(next((y for y in nums2[i + 1:] if y > x), -1))
    return out
def ngecase(n, m, hi):
    b = R.sample(range(0, hi + 1), n); return [R.sample(b, m), b]
check(nextGreaterElement, nge_b, lambda: (lambda n: ngecase(n, ri(1, n), 15))(ri(1, 10)))
P(496, "nextGreaterElement", [["nums1", "number[]"], ["nums2", "number[]"]], "number[]",
"""`nums2` has distinct values, and `nums1` is made of some distinct values taken from `nums2`. For each `x` in `nums1`, find `x` in `nums2` and return the first value to its right that is greater than `x`, or -1 if there is none. Answer in the order of `nums1`.

Constraints: 1 ≤ nums1.length ≤ nums2.length ≤ 1200, 0 ≤ nums2[i] ≤ 10⁴, all values distinct.""", nextGreaterElement,
 [[[3, 1, 6], [1, 6, 3, 8, 2]], [[5, 2], [2, 5, 1]], [[7], [7]]]
 + [ngecase(n, ri(1, n), 100) for n in (ri(1, 30) for _ in range(4))] + [ngecase(1200, 1200, 10**4), [list(range(1200, 0, -1)), list(range(1, 1201))]])

def nextGreaterElements(nums):
    n = len(nums); res = [-1] * n; st = []
    for i in range(2 * n):
        x = nums[i % n]
        while st and nums[st[-1]] < x: res[st.pop()] = x
        if i < n: st.append(i)
    return res
def nges_b(nums):
    n = len(nums)
    return [next((nums[(i + d) % n] for d in range(1, n) if nums[(i + d) % n] > nums[i]), -1) for i in range(n)]
check(nextGreaterElements, nges_b, lambda: [arr(ri(1, 9), -3, 5)])
P(503, "nextGreaterElements", [["nums", "number[]"]], "number[]",
"""`nums` is circular: after the last element comes the first one again. For each index `i`, return the first value strictly greater than `nums[i]` met when walking forward from `i` (wrapping around at most once), or -1 if there is none.

Constraints: 1 ≤ nums.length ≤ 1200, -10⁹ ≤ nums[i] ≤ 10⁹.""", nextGreaterElements,
 [[[2, 7, 3, 1]], [[4, 4, 4]], [[5, 1, 2, 6, 3]], [[9]]]
 + [[arr(ri(1, 50), -10, 10)] for _ in range(4)] + [[arr(1200, -10**9, 10**9)], [list(range(1000, 0, -1))]])

def dailyTemperatures(temperatures):
    n = len(temperatures); res = [0] * n; st = []
    for i, t in enumerate(temperatures):
        while st and temperatures[st[-1]] < t:
            j = st.pop(); res[j] = i - j
        st.append(i)
    return res
def dt_b(t):
    n = len(t); return [next((j - i for j in range(i + 1, n) if t[j] > t[i]), 0) for i in range(n)]
check(dailyTemperatures, dt_b, lambda: [arr(ri(1, 10), 30, 36)])
P(739, "dailyTemperatures", [["temperatures", "number[]"]], "number[]",
"""`temperatures[i]` is the temperature on day `i`. For each day, return how many days you have to wait after it for a strictly warmer day, or 0 if no warmer day follows.

Constraints: 1 ≤ temperatures.length ≤ 2500, 30 ≤ temperatures[i] ≤ 100.""", dailyTemperatures,
 [[[70, 68, 72, 71, 69, 75]], [[30, 40, 50]], [[50, 50, 40]], [[100]]]
 + [[arr(ri(1, 60), 30, 100)] for _ in range(4)] + [[arr(2500, 30, 100)], [[100 - i % 70 for i in range(2500)]]])

def stockSpanner(prices):
    st, out = [], []
    for p in prices:
        w = 1
        while st and st[-1][0] <= p: w += st.pop()[1]
        st.append((p, w)); out.append(w)
    return out
def ss_b(prices):
    out = []
    for i, p in enumerate(prices):
        j = i
        while j >= 0 and prices[j] <= p: j -= 1
        out.append(i - j)
    return out
check(stockSpanner, ss_b, lambda: [arr(ri(1, 12), 1, 8)])
P(901, "stockSpanner", [["prices", "number[]"]], "number[]",
"""Daily stock prices arrive one at a time, in the order of `prices`. When a price arrives, report its span: the number of consecutive days, ending with today and going backwards, on which the price was less than or equal to today's price. Return the span reported for each day. Each report should take amortized O(1) time.

Constraints: 1 ≤ prices.length ≤ 2500, 1 ≤ prices[i] ≤ 10⁵.""", stockSpanner,
 [[[90, 70, 65, 72, 68, 80, 95]], [[5, 5, 5]], [[10, 9, 8]]]
 + [[arr(ri(1, 60), 1, 30)] for _ in range(4)] + [[arr(2500, 1, 10**5)], [list(range(1, 1501))]])

def maxChunksToSorted(arr_):
    st = []
    for x in arr_:
        m = x
        while st and st[-1] > x: m = max(m, st.pop())
        st.append(m)
    return len(st)
def mcs_b(a):
    s = sorted(a); return 1 + sum(sorted(a[:k]) == s[:k] for k in range(1, len(a)))
check(maxChunksToSorted, mcs_b, lambda: [arr(ri(1, 9), 0, 5)])
P(768, "maxChunksToSorted", [["arr", "number[]"]], "number",
"""Cut `arr` into contiguous chunks, sort each chunk on its own, and put the chunks back in their original order. Return the largest number of chunks for which the result is the whole array sorted in non-decreasing order. Values may repeat.

Constraints: 1 ≤ arr.length ≤ 2000, 0 ≤ arr[i] ≤ 10⁸.""", maxChunksToSorted,
 [[[2, 1, 3, 4, 4]], [[5, 4, 3, 2, 1]], [[1, 1, 0, 0, 1]], [[7]], [[3, 3, 3]]]
 + [[arr(ri(1, 40), 0, 6)] for _ in range(3)] + [[sorted(arr(2000, 0, 10**8))], [arr(2000, 0, 10**8)]])

def maxChunksToSorted769(arr_):
    m = c = 0
    for i, x in enumerate(arr_):
        m = max(m, x); c += m == i
    return c
check(maxChunksToSorted769, mcs_b, lambda: [R.sample(range(ri(1, 9)), k=0) or (lambda n: R.sample(range(n), n))(ri(1, 9))])
def perm(n):
    p = list(range(n)); R.shuffle(p); return p
def blocky(n):
    p, i = [], 0
    while i < n:
        k = min(n - i, ri(1, 4)); b = list(range(i, i + k)); R.shuffle(b); p += b; i += k
    return p
P(769, "maxChunksToSorted", [["arr", "number[]"]], "number",
"""`arr` is a permutation of `0, 1, ..., n - 1`. Cut it into contiguous chunks, sort each chunk on its own, and keep the chunks in their original order. Return the largest number of chunks for which the result is the whole array sorted.

Constraints: 1 ≤ n ≤ 10, arr is a permutation of 0..n-1.""", maxChunksToSorted769,
 [[[1, 0, 2, 4, 3]], [[3, 2, 1, 0]], [[0]], [[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]], [[9, 0, 1, 2, 3, 4, 5, 6, 7, 8]]]
 + [[perm(ri(1, 10))] for _ in range(3)] + [[blocky(10)], [blocky(10)]])

def carFleet(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True); fleets = 0; slow = -1.0
    for p, s in cars:
        t = Fraction(target - p, s)
        if t > slow: fleets += 1; slow = t
    return fleets
def cf_b(target, position, speed):
    # simulate in exact rational time: repeatedly merge cars that meet before target
    cars = sorted(zip(position, speed))
    groups = [[Fraction(p), s] for p, s in cars]
    while True:
        best = None
        for i in range(len(groups) - 1):
            (p1, s1), (p2, s2) = groups[i], groups[i + 1]
            if s1 > s2:
                t = (p2 - p1) / (s1 - s2)
                if p2 + s2 * t <= target and (best is None or t < best[0]): best = (t, i)
        if best is None: return len(groups)
        t, i = best
        for g in groups: g[0] += g[1] * t
        groups[i + 1][0] = groups[i][0] = max(groups[i][0], groups[i + 1][0])
        del groups[i]
        target_ = target
def cfcase(n, T, S):
    return [T, R.sample(range(0, T), n), arr(n, 1, S)]
check(carFleet, cf_b, lambda: cfcase(ri(1, 6), 15, 5))
P(853, "carFleet", [["target", "number"], ["position", "number[]"], ["speed", "number[]"]], "number",
"""Cars drive along a one-lane road toward mile `target`. Car `i` starts at mile `position[i]` with constant speed `speed[i]`. A car can never pass the car ahead of it: when it catches up, it slows down and the two drive on together at the slower speed. Cars moving together like this form a fleet; a single car is also a fleet. A car that catches up exactly at `target` joins that fleet. Return how many fleets reach the target.

Constraints: 1 ≤ n ≤ 1500, 1 ≤ target ≤ 10⁶, 0 ≤ position[i] < target with all positions distinct, 1 ≤ speed[i] ≤ 10⁶.""", carFleet,
 [[12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]], [10, [3], [3]], [100, [0, 2, 4], [4, 2, 1]], [10, [0, 4], [2, 1]]]
 + [cfcase(ri(1, 30), 100, 10) for _ in range(4)] + [cfcase(1500, 10**6, 10**6), cfcase(1000, 10**6, 5)])

def asteroidCollision(asteroids):
    st = []
    for a in asteroids:
        alive = True
        while alive and a < 0 and st and st[-1] > 0:
            if st[-1] < -a: st.pop()
            elif st[-1] == -a: st.pop(); alive = False
            else: alive = False
        if alive: st.append(a)
    return st
def ac_b(a):
    a = a[:]
    while True:
        for i in range(len(a) - 1):
            if a[i] > 0 > a[i + 1]:
                x, y = a[i], -a[i + 1]
                a[i:i + 2] = [a[i]] if x > y else [a[i + 1]] if y > x else []
                break
        else: return a
check(asteroidCollision, ac_b, lambda: [[R.choice([-1, 1]) * ri(1, 5) for _ in range(ri(2, 10))]])
def accase(n, hi): return [[R.choice([-1, 1]) * ri(1, hi) for _ in range(n)]]
P(735, "asteroidCollision", [["asteroids", "number[]"]], "number[]",
"""Asteroids move along a line, listed from left to right. The absolute value is the size; a positive value moves right and a negative value moves left, all at the same speed. When two asteroids meet, the smaller one explodes; if they are the same size, both explode. Asteroids moving in the same direction never meet. Return the asteroids that are left after all collisions, from left to right.

Constraints: 2 ≤ asteroids.length ≤ 3000, 1 ≤ |asteroids[i]| ≤ 1000.""", asteroidCollision,
 [[[4, 9, -6]], [[7, -7]], [[-3, -1, 2, 8, -10, 5]], [[3, 6, -4, -2]]]
 + [accase(ri(2, 40), 10) for _ in range(4)] + [accase(3000, 1000), [[1] * 1500 + [-1000] * 1500]])

# ======================= greedy stack =======================

def removeDuplicateLetters(s):
    last = {c: i for i, c in enumerate(s)}; st = []; seen = set()
    for i, c in enumerate(s):
        if c in seen: continue
        while st and st[-1] > c and last[st[-1]] > i: seen.discard(st.pop())
        st.append(c); seen.add(c)
    return "".join(st)
def rdl_b(s):
    k = len(set(s)); best = None
    for idx in combinations(range(len(s)), k):
        t = "".join(s[i] for i in idx)
        if len(set(t)) == k and (best is None or t < best): best = t
    return best
check(removeDuplicateLetters, rdl_b, lambda: [word(ri(1, 9), "abcd")])
P(316, "removeDuplicateLetters", [["s", "string"]], "string",
"""Delete characters from `s` so that every distinct letter of `s` appears exactly once, keeping the remaining characters in their original order. Among all possible results, return the lexicographically smallest.

Constraints: 1 ≤ s.length ≤ 10⁴, s consists of lowercase English letters.""", removeDuplicateLetters,
 [["dcbdab"], ["cbacdcbc"], ["aaaa"], ["zyx"], ["abacb"]]
 + [[word(ri(1, 30), "abcde")] for _ in range(3)] + [[word(10**4, AZ)], [word(10**4, "abc")]])

def removeKdigits(num, k):
    st = []
    for d in num:
        while k and st and st[-1] > d: st.pop(); k -= 1
        st.append(d)
    if k: st = st[:-k]
    return "".join(st).lstrip("0") or "0"
def rk_b(num, k):
    m = len(num) - k
    if m == 0: return "0"
    return min((str(int("".join(num[i] for i in idx))) for idx in combinations(range(len(num)), m)), key=lambda t: (len(t), t))
def rkcase(n, abc="0123456789"):
    s = R.choice("123456789") + word(n - 1, abc); return [s, ri(1, n)]
check(removeKdigits, rk_b, lambda: rkcase(ri(1, 8), "0129"))
P(402, "removeKdigits", [["num", "string"], ["k", "number"]], "string",
"""`num` is a non-negative integer written without leading zeros. Remove exactly `k` of its digits so that the number formed by the remaining digits (in their order) is as small as possible. Return it without leading zeros, or `"0"` if nothing remains or only zeros remain.

Constraints: 1 ≤ k ≤ num.length ≤ 10⁴, num consists of digits and has no leading zeros (except the number 0 itself).""", removeKdigits,
 [["4325219", 3], ["30200", 1], ["70", 2], ["0", 1], ["123456", 3], ["100000", 1]]
 + [rkcase(ri(1, 30)) for _ in range(3)] + [rkcase(10**4), [R.choice("123456789") + word(9999, "09"), 5000]])

def findPermutation(s):
    n = len(s) + 1; res = list(range(1, n + 1)); i = 0
    while i < len(s):
        if s[i] == "D":
            j = i
            while j < len(s) and s[j] == "D": j += 1
            res[i:j + 1] = res[i:j + 1][::-1]; i = j
        else: i += 1
    return res
def fp_b(s):
    n = len(s) + 1
    for p in permutations(range(1, n + 1)):
        if all((p[i] < p[i + 1]) == (c == "I") for i, c in enumerate(s)): return list(p)
check(findPermutation, fp_b, lambda: [word(ri(1, 6), "ID")])
P(484, "findPermutation", [["s", "string"]], "number[]",
"""`s` has length `n - 1` and consists of `'I'` and `'D'`. A permutation `p` of `1..n` matches `s` if for every `i`, `p[i] < p[i + 1]` when `s[i] = 'I'` and `p[i] > p[i + 1]` when `s[i] = 'D'`. Return the lexicographically smallest permutation that matches `s`.

Constraints: 1 ≤ s.length ≤ 2500.""", findPermutation,
 [["IDDI"], ["D"], ["II"], ["DDD"], ["IDID"]]
 + [[word(ri(1, 30), "ID")] for _ in range(3)] + [[word(2500, "IDD")], ["D" * 2500]])

# ======================= stack design =======================

def minStack(ops, args):
    st, out = [], []
    for op, a in zip(ops, args):
        if op == "push": st.append((a[0], min(a[0], st[-1][1]) if st else a[0]))
        elif op == "pop": st.pop()
        elif op == "top": out.append(st[-1][0])
        else: out.append(st[-1][1])
    return out
def ms_b(ops, args):
    st, out = [], []
    for op, a in zip(ops, args):
        if op == "push": st.append(a[0])
        elif op == "pop": st.pop()
        elif op == "top": out.append(st[-1])
        else: out.append(min(st))
    return out
def mscase(m, lo, hi):
    ops, args, n = [], [], 0
    for _ in range(m):
        if n == 0 or R.random() < .4: ops.append("push"); args.append([ri(lo, hi)]); n += 1
        else:
            op = R.choice(["pop", "top", "getMin", "getMin"]); ops.append(op); args.append([])
            if op == "pop": n -= 1
    return [ops, args]
check(minStack, ms_b, lambda: mscase(ri(1, 20), -5, 5))
P(155, "minStack", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Build a stack that also reports its minimum in O(1). Operations come in `ops`, with arguments in `args` at the same index:

- `"push"` with `[x]`: push `x`.
- `"pop"` with `[]`: remove the top element.
- `"top"` with `[]`: output the top element.
- `"getMin"` with `[]`: output the smallest element in the stack.

`pop`, `top` and `getMin` are only called on a non-empty stack. Return the outputs in order (`push` and `pop` output nothing).

Constraints: 1 ≤ ops.length ≤ 1500, -2³¹ ≤ x < 2³¹.""", minStack,
 [[["push", "push", "push", "getMin", "pop", "top", "getMin"], [[4], [-1], [2], [], [], [], []]],
  [["push", "top", "getMin"], [[7], [], []]], [["push", "push", "pop", "getMin"], [[3], [1], [], []]]]
 + [mscase(ri(5, 60), -20, 20) for _ in range(4)] + [mscase(1500, -2**31, 2**31 - 1)])

def maxStack(ops, args):
    import heapq as hq
    st, hp, dead, out, uid = [], [], set(), [], 0
    def clean():
        while st and st[-1][1] in dead: st.pop()
        while hp and -hp[0][1] in dead: hq.heappop(hp)
    for op, a in zip(ops, args):
        if op == "push":
            st.append((a[0], uid)); hq.heappush(hp, (-a[0], -uid)); uid += 1
        elif op == "pop":
            clean(); v, i = st.pop(); dead.add(i); out.append(v)
        elif op == "top":
            clean(); out.append(st[-1][0])
        elif op == "peekMax":
            clean(); out.append(-hp[0][0])
        else:
            clean(); v, i = hq.heappop(hp); dead.add(-i); out.append(-v)
        clean()
    return out
def mxs_b(ops, args):
    st, out = [], []
    for op, a in zip(ops, args):
        if op == "push": st.append(a[0])
        elif op == "pop": out.append(st.pop())
        elif op == "top": out.append(st[-1])
        elif op == "peekMax": out.append(max(st))
        else:
            m = max(st); i = len(st) - 1 - st[::-1].index(m); out.append(st.pop(i))
    return out
def mxcase(m, lo, hi):
    ops, args, n = [], [], 0
    for _ in range(m):
        if n == 0 or R.random() < .45: ops.append("push"); args.append([ri(lo, hi)]); n += 1
        else:
            op = R.choice(["pop", "top", "peekMax", "popMax"]); ops.append(op); args.append([])
            if op in ("pop", "popMax"): n -= 1
    return [ops, args]
check(maxStack, mxs_b, lambda: mxcase(ri(1, 25), 1, 5))
P(716, "maxStack", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Build a stack that can also find and remove its maximum. Operations come in `ops`, with arguments in `args` at the same index:

- `"push"` with `[x]`: push `x` (outputs nothing).
- `"pop"` with `[]`: remove the top element and output it.
- `"top"` with `[]`: output the top element.
- `"peekMax"` with `[]`: output the largest element in the stack.
- `"popMax"` with `[]`: remove the largest element and output it; if the maximum occurs several times, remove the occurrence closest to the top.

All operations except `push` are only called on a non-empty stack. Return the outputs in order. Aim for O(log n) per operation (O(1) for `top`).

Constraints: 1 ≤ ops.length ≤ 1000, -10⁷ ≤ x ≤ 10⁷.""", maxStack,
 [[["push", "push", "push", "top", "popMax", "top", "peekMax", "pop", "top"], [[5], [1], [5], [], [], [], [], [], []]],
  [["push", "push", "popMax", "pop"], [[2], [9], [], []]], [["push", "peekMax", "top"], [[-4], [], []]]]
 + [mxcase(ri(5, 60), -10, 10) for _ in range(4)] + [mxcase(1000, -10**7, 10**7), mxcase(800, 1, 5)])

def freqStack(ops, args):
    freq, groups, mx, out = Counter(), defaultdict(list), 0, []
    for op, a in zip(ops, args):
        if op == "push":
            x = a[0]; freq[x] += 1; f = freq[x]; groups[f].append(x); mx = max(mx, f)
        else:
            x = groups[mx].pop(); freq[x] -= 1; out.append(x)
            if not groups[mx]: mx -= 1
    return out
def fs_b(ops, args):
    st, out = [], []
    for op, a in zip(ops, args):
        if op == "push": st.append(a[0])
        else:
            c = Counter(st); m = max(c.values())
            i = max(j for j, v in enumerate(st) if c[v] == m); out.append(st.pop(i))
    return out
def fscase(m, hi):
    ops, args, n = [], [], 0
    for _ in range(m):
        if n == 0 or R.random() < .55: ops.append("push"); args.append([ri(0, hi)]); n += 1
        else: ops.append("pop"); args.append([]); n -= 1
    return [ops, args]
check(freqStack, fs_b, lambda: fscase(ri(1, 25), 4))
P(895, "freqStack", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Build a stack-like structure that pops its most frequent element. Operations come in `ops`, with arguments in `args` at the same index:

- `"push"` with `[x]`: push `x` (outputs nothing).
- `"pop"` with `[]`: among the values that occur most often in the structure right now, take the one whose latest copy was pushed most recently; remove that copy and output it.

`pop` is only called when the structure is non-empty. Return the outputs in order.

Constraints: 1 ≤ ops.length ≤ 1000, 0 ≤ x ≤ 10⁹.""", freqStack,
 [[["push", "push", "push", "push", "push", "pop", "pop", "pop", "pop"], [[4], [6], [4], [6], [8], [], [], [], []]],
  [["push", "push", "pop", "pop"], [[1], [2], [], []]], [["push", "push", "push", "pop"], [[3], [3], [5], []]]]
 + [fscase(ri(5, 60), 5) for _ in range(4)] + [fscase(1000, 10**9), fscase(800, 20)])

def qsops(m, top_name):
    ops, args, n = [], [], 0
    for _ in range(m):
        if n == 0 and R.random() < .15: ops.append("empty"); args.append([]); continue
        if n == 0 or R.random() < .45: ops.append("push"); args.append([ri(1, 9)]); n += 1
        else:
            op = R.choice(["pop", top_name, "empty"]); ops.append(op); args.append([])
            if op == "pop": n -= 1
    return [ops, args]
def myStack(ops, args):
    q, out = deque(), []
    for op, a in zip(ops, args):
        if op == "push":
            q.append(a[0])
            for _ in range(len(q) - 1): q.append(q.popleft())
        elif op == "pop": out.append(q.popleft())
        elif op == "top": out.append(q[0])
        else: out.append(1 if not q else 0)
    return out
def mst_b(ops, args):
    st, out = [], []
    for op, a in zip(ops, args):
        if op == "push": st.append(a[0])
        elif op == "pop": out.append(st.pop())
        elif op == "top": out.append(st[-1])
        else: out.append(int(not st))
    return out
check(myStack, mst_b, lambda: qsops(ri(1, 20), "top"))
P(225, "myStack", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a last-in-first-out stack using only queue operations (add to the back, remove from the front, look at the front, size). Operations come in `ops`, with arguments in `args` at the same index:

- `"push"` with `[x]`: push `x` (outputs nothing).
- `"pop"` with `[]`: remove the top element and output it.
- `"top"` with `[]`: output the top element.
- `"empty"` with `[]`: output 1 if the stack is empty, otherwise 0.

`pop` and `top` are only called on a non-empty stack. Return the outputs in order.

Constraints: 1 ≤ ops.length ≤ 300, 1 ≤ x ≤ 9.""", myStack,
 [[["push", "push", "push", "top", "pop", "top", "empty"], [[1], [2], [3], [], [], [], []]],
  [["empty", "push", "empty", "pop", "empty"], [[], [5], [], [], []]], [["push", "pop"], [[8], []]]]
 + [qsops(ri(5, 40), "top") for _ in range(4)] + [qsops(300, "top")])

def myQueue(ops, args):
    inn, outs, out = [], [], []
    def move():
        if not outs:
            while inn: outs.append(inn.pop())
    for op, a in zip(ops, args):
        if op == "push": inn.append(a[0])
        elif op == "pop": move(); out.append(outs.pop())
        elif op == "peek": move(); out.append(outs[-1])
        else: out.append(1 if not inn and not outs else 0)
    return out
def mq_b(ops, args):
    q, out = [], []
    for op, a in zip(ops, args):
        if op == "push": q.append(a[0])
        elif op == "pop": out.append(q.pop(0))
        elif op == "peek": out.append(q[0])
        else: out.append(int(not q))
    return out
check(myQueue, mq_b, lambda: qsops(ri(1, 20), "peek"))
P(232, "myQueue", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a first-in-first-out queue using only two stacks (push to top, pop from top, look at top, size). Operations come in `ops`, with arguments in `args` at the same index:

- `"push"` with `[x]`: add `x` to the back (outputs nothing).
- `"pop"` with `[]`: remove the front element and output it.
- `"peek"` with `[]`: output the front element.
- `"empty"` with `[]`: output 1 if the queue is empty, otherwise 0.

`pop` and `peek` are only called on a non-empty queue. Each operation should take amortized O(1) time. Return the outputs in order.

Constraints: 1 ≤ ops.length ≤ 300, 1 ≤ x ≤ 9.""", myQueue,
 [[["push", "push", "peek", "pop", "empty", "pop", "empty"], [[4], [7], [], [], [], [], []]],
  [["empty", "push", "push", "push", "pop", "peek"], [[], [1], [2], [3], [], []]], [["push", "peek"], [[6], []]]]
 + [qsops(ri(5, 40), "peek") for _ in range(4)] + [qsops(300, "peek")])

# ======================= simulation with a stack =======================

def calPoints(operations):
    st = []
    for o in operations:
        if o == "+": st.append(st[-1] + st[-2])
        elif o == "D": st.append(2 * st[-1])
        elif o == "C": st.pop()
        else: st.append(int(o))
    return sum(st)
def cp_b(operations):
    rec = []
    for o in operations:
        if o == "C": rec = rec[:-1]
        elif o == "D": rec = rec + [rec[-1] * 2]
        elif o == "+": rec = rec + [rec[-2] + rec[-1]]
        else: rec = rec + [int(o)]
    return sum(rec)
def cpcase(m):
    out, n = [], 0
    for _ in range(m):
        c = [("num", 3)] + ([("C", 1), ("D", 1)] if n >= 1 else []) + ([("+", 1)] if n >= 2 else [])
        k = R.choices([x for x, _ in c], [w for _, w in c])[0]
        if k == "num": out.append(str(ri(-30, 30))); n += 1
        else:
            out.append(k); n += -1 if k == "C" else 1
    return [out]
check(calPoints, cp_b, lambda: cpcase(ri(1, 15)))
P(682, "calPoints", [["operations", "string[]"]], "number",
"""Keep a record of scores, starting empty, and apply the operations in order:

- an integer `x`: record the score `x`;
- `"+"`: record the sum of the previous two scores;
- `"D"`: record double the previous score;
- `"C"`: remove the previous score from the record.

Each operation is valid when applied (enough scores exist). Return the sum of the scores left in the record.

Constraints: 1 ≤ operations.length ≤ 1000, -30 ≤ x ≤ 30, every intermediate value fits in a 32-bit signed integer.""", calPoints,
 [[["4", "-2", "D", "+", "C", "7"]], [["9", "C"]], [["1", "2", "+", "+", "+"]]]
 + [cpcase(ri(1, 30)) for _ in range(5)] + [cpcase(1000)])
for t in OUT[682]["tests"]: assert abs(t[1]) < 2**31

def exclusiveTime(n, logs):
    res = [0] * n; st = []; prev = 0
    for lg in logs:
        f, kind, t = lg.split(":"); f = int(f); t = int(t)
        if kind == "start":
            if st: res[st[-1]] += t - prev
            st.append(f); prev = t
        else:
            res[st.pop()] += t - prev + 1; prev = t + 1
    return res
def et_b(n, logs):
    ev = [(int(t), k, int(f)) for f, k, t in (lg.split(":") for lg in logs)]
    T = max(t for t, _, _ in ev); res = [0] * n
    for u in range(T + 1):
        st = []
        for t, k, f in ev:
            if k == "start" and t <= u: st.append(f)
            elif k == "end" and t < u: st.pop()
        if st: res[st[-1]] += 1
    return res
def etcase(n, calls, maxgap):
    logs, st, t, left = [], [], 0, calls
    while left or st:
        if left and (not st or R.random() < .5):
            f = ri(0, n - 1); logs.append(f"{f}:start:{t}"); st.append(f); left -= 1
        else:
            logs.append(f"{st.pop()}:end:{t}")
        t += ri(1, maxgap)
    return [n, logs]
check(exclusiveTime, et_b, lambda: etcase(ri(1, 3), ri(1, 5), 3))
P(636, "exclusiveTime", [["n", "number"], ["logs", "string[]"]], "number[]",
"""A single-threaded CPU runs functions with ids `0..n-1`. Calls nest like a call stack: the function on top of the stack runs, and a new call pauses the current one. `logs` lists the events in order, each as `"id:start:t"` (the call begins at the start of time unit `t`) or `"id:end:t"` (the call finishes at the end of time unit `t`). Every start has a matching end, and timestamps in `logs` strictly increase. A function can be called several times, also recursively. Return, for each id, the total number of time units during which that function was the one running.

Constraints: 1 ≤ n ≤ 100, 2 ≤ logs.length ≤ 1000, 0 ≤ t ≤ 10⁹.""", exclusiveTime,
 [[2, ["0:start:0", "1:start:3", "1:end:6", "0:end:8"]], [1, ["0:start:0", "0:start:2", "0:end:4", "0:end:5"]], [3, ["2:start:1", "2:end:1"]]]
 + [etcase(ri(1, 5), ri(1, 15), 5) for _ in range(4)] + [etcase(100, 500, 10**6), etcase(3, 500, 3)])

# ======================= parsing =======================

def scoreOfParentheses(s):
    depth = score = 0
    for i, c in enumerate(s):
        if c == "(": depth += 1
        else:
            depth -= 1
            if s[i - 1] == "(": score += 1 << depth
    return score
def sop_b(s):
    if not s: return 0
    d = 0
    for i, c in enumerate(s):
        d += 1 if c == "(" else -1
        if d == 0: break
    head = 1 if i == 1 else 2 * sop_b(s[1:i])
    return head + sop_b(s[i + 1:])
def paren(n, maxd=30):
    out, d = [], 0; opened = 0
    while opened < n or d:
        if opened < n and (d == 0 or (d < maxd and R.random() < .5)): out.append("("); d += 1; opened += 1
        else: out.append(")"); d -= 1
    return "".join(out)
check(scoreOfParentheses, sop_b, lambda: [paren(ri(1, 8))])
P(856, "scoreOfParentheses", [["s", "string"]], "number",
"""`s` is a non-empty balanced string of parentheses. Its score is defined by:

- `"()"` scores 1;
- a concatenation `AB` of two balanced strings scores `score(A) + score(B)`;
- `"(A)"` scores `2 · score(A)`.

Return the score of `s`.

Constraints: 2 ≤ s.length ≤ 3000, nesting depth ≤ 30.""", scoreOfParentheses,
 [["(()())"], ["()()"], ["((()))"], ["()"], ["(()(()))"]]
 + [[paren(ri(1, 20), 6)] for _ in range(3)] + [[paren(1500)], ["(" * 30 + ")" * 30]])

def decodeString(s):
    st, cur, num = [], "", 0
    for c in s:
        if c.isdigit(): num = num * 10 + int(c)
        elif c == "[": st.append((cur, num)); cur, num = "", 0
        elif c == "]":
            prev, k = st.pop(); cur = prev + cur * k
        else: cur += c
    return cur
def ds_b(s):
    pat = re.compile(r"(\d+)\[([a-z]*)\]")
    while "[" in s: s = pat.sub(lambda m: m.group(2) * int(m.group(1)), s)
    return s
def dsgen(budget, depth):
    parts = []
    while budget > 0:
        if depth < 3 and R.random() < .4:
            k = ri(1, 4 if depth else 12); inner = dsgen(ri(1, 4), depth + 1)
            parts.append(f"{k}[{inner}]")
        else: parts.append(word(ri(1, 3), "abcxyz"))
        budget -= 1
    return "".join(parts)
check(decodeString, ds_b, lambda: [dsgen(ri(1, 4), 0)])
P(394, "decodeString", [["s", "string"]], "string",
"""`s` is an encoded string. The pattern `k[text]` means `text` repeated `k` times, where `k` is a positive integer and `text` may itself contain encoded parts. Everything else is plain lowercase letters. Digits only appear as repeat counts, and the brackets are always well formed. Return the decoded string.

Constraints: 1 ≤ s.length ≤ 300, 1 ≤ k ≤ 300, the decoded string has length at most 10⁵.""", decodeString,
 [["2[ab]c"], ["3[x2[y]]"], ["ab2[cd]3[e]f"], ["z"], ["10[a]"]]
 + [[dsgen(ri(1, 5), 0)] for _ in range(3)] + [["300[" + "2[ab3[c]]" + "]"], ["3[a4[b5[c6[d]]]]x"]])

def lengthLongestPath(input):
    best = 0; lens = {0: 0}
    for line in input.split("\n"):
        name = line.lstrip("\t"); d = len(line) - len(name)
        if "." in name: best = max(best, lens[d] + len(name))
        else: lens[d + 1] = lens[d] + len(name) + 1
    return best
def llp_b(input):
    lines = input.split("\n"); paths = []; stack = []
    for line in lines:
        name = line.lstrip("\t"); d = len(line) - len(name)
        stack = stack[:d] + [name]
        if "." in name: paths.append("/".join(stack))
    return max(map(len, paths), default=0)
def fscase_tree(n):
    lines, d = [], 0
    for _ in range(n):
        d = ri(0, d)
        if R.random() < .45:
            lines.append("\t" * d + word(ri(1, 5), "abcd") + "." + word(ri(1, 3), "xyz"))
        else:
            lines.append("\t" * d + word(ri(1, 6), "abcd")); d += 1
    return ["\n".join(lines)]
check(lengthLongestPath, llp_b, lambda: fscase_tree(ri(1, 10)))
P(388, "lengthLongestPath", [["input", "string"]], "number",
"""A file system is described as text: each line is one entry, and the number of leading tab characters `\\t` is its depth. An entry at depth `d + 1` lies inside the closest directory above it at depth `d`. Names that contain a `.` are files; all other names are directories, and files contain nothing. Lines are separated by `\\n`. The absolute path of a file joins the names from the top level down to it with `/`. Return the length of the longest absolute path to a file, or 0 if there are no files.

Constraints: 1 ≤ input.length ≤ 10⁴; names consist of letters, digits and `.`, and are non-empty; the input is well formed.""", lengthLongestPath,
 [["root\n\tsrc\n\t\tmain.py\n\tREADME.md"], ["a\n\tb\n\t\tc"], ["notes.txt\nx\n\ty\n\t\tz.c"], ["f.a"], ["d\n\te\n\t\tff.gg\n\th.i"]]
 + [fscase_tree(ri(2, 30)) for _ in range(3)] + [fscase_tree(800)])

def depthSumInverse(nestedList):
    # parse into python lists, then use the unweighted-running-sum trick
    data = json.loads(nestedList)
    level, total, unweighted = data, 0, 0
    while level:
        nxt = []
        for x in level:
            if isinstance(x, int): unweighted += x
            else: nxt += x
        total += unweighted; level = nxt
    # levels after the last integer add extra copies; remove them
    def maxd(l, d):
        m = 0
        for x in l: m = max(m, d if isinstance(x, int) else maxd(x, d + 1))
        return m
    def alld(l, d):
        m = d
        for x in l:
            if not isinstance(x, int): m = max(m, alld(x, d + 1))
        return m
    total -= (alld(data, 1) - maxd(data, 1)) * unweighted
    return total
def dsi_b(nestedList):
    data = json.loads(nestedList); items = []
    def walk(l, d):
        for x in l:
            if isinstance(x, int): items.append((x, d))
            else: walk(x, d + 1)
    walk(data, 1); M = max((d for _, d in items), default=0)
    return sum(x * (M - d + 1) for x, d in items)
def nlgen(n, depth=0):
    out = []
    for _ in range(n):
        if depth < 4 and R.random() < .3: out.append(nlgen(ri(1, 3), depth + 1))
        else: out.append(ri(-20, 20))
    return out
def nlcase(n): return [json.dumps(nlgen(n), separators=(",", ":"))]
check(depthSumInverse, dsi_b, lambda: nlcase(ri(1, 6)))
P(364, "depthSumInverse", [["nestedList", "string"]], "number",
"""`nestedList` is a nested list of integers, written as text with no spaces, like `[3,[-1,[4]],2]`. Each element is an integer or another list. The outer list has depth 1, a list inside it depth 2, and so on; an integer's depth is the depth of the list that directly holds it. Let `maxDepth` be the largest depth of any integer. Each integer gets weight `maxDepth - depth + 1`, so the deepest integers have weight 1. Return the sum of every integer times its weight.

Constraints: 1 ≤ nestedList.length ≤ 6000, integers are in [-100, 100], nesting depth ≤ 50, every list is non-empty.""", depthSumInverse,
 [["[3,[-1,[4]],2]"], ["[[5,5],1,[5,5]]"], ["[7]"], ["[[[[1]]],2]"], ["[1,2,3]"]]
 + [nlcase(ri(1, 15)) for _ in range(3)] + [nlcase(800), ["[" * 50 + "1" + "]" * 50]])

def parseTernary(expression):
    st = []; i = len(expression) - 1
    while i >= 0:
        c = expression[i]
        if st and st[-1] == "?":
            st.pop(); a = st.pop(); st.pop(); b = st.pop()
            st.append(a if c == "T" else b)
        else: st.append(c)
        i -= 1
    return st[0]
def pt_b(e):
    def ev(i):  # returns (value, next index)
        c = e[i]
        if i + 1 < len(e) and e[i + 1] == "?":
            a, j = ev(i + 2); assert e[j] == ":"
            b, k = ev(j + 1)
            return (a if c == "T" else b), k
        return c, i + 1
    return ev(0)[0]
def tgen(n):
    if n == 0: return R.choice("TF0123456789")
    l = ri(0, n - 1)
    return R.choice("TF") + "?" + tgen(l) + ":" + tgen(n - 1 - l)
check(parseTernary, pt_b, lambda: [tgen(ri(0, 6))])
P(439, "parseTernary", [["expression", "string"]], "string",
"""Evaluate a nested ternary expression. `expression` is made of the characters `T`, `F`, the digits `0`-`9`, `?` and `:`. A conditional `c?x:y` evaluates to `x` when the condition `c` is `T` and to `y` when it is `F`. Conditions are always a single `T` or `F`, and every value is a single character. Conditionals group from right to left, so `T?F?1:2:3` means `T?(F?1:2):3`. The expression is always valid. Return the result as a one-character string (`"T"`, `"F"` or a digit).

Constraints: 1 ≤ expression.length ≤ 10⁴.""", parseTernary,
 [["T?4:9"], ["F?T?1:2:F?3:5"], ["T?F?8:7:6"], ["5"], ["F?1:T?2:3"]]
 + [[tgen(ri(1, 10))] for _ in range(3)] + [[tgen(2400)], ["F?1:" * 2400 + "7"]])

def countOfAtoms(formula):
    i, n = 0, len(formula)
    def num():
        nonlocal i
        j = i
        while i < n and formula[i].isdigit(): i += 1
        return int(formula[j:i]) if i > j else 1
    st = [Counter()]
    while i < n:
        c = formula[i]
        if c == "(": st.append(Counter()); i += 1
        elif c == ")":
            i += 1; k = num(); top = st.pop()
            for a, v in top.items(): st[-1][a] += v * k
        else:
            j = i; i += 1
            while i < n and formula[i].islower(): i += 1
            name = formula[j:i]; st[-1][name] += num()
    return "".join(a + (str(v) if v > 1 else "") for a, v in sorted(st[0].items()))
def coa_b(formula):
    toks = re.findall(r"([A-Z][a-z]*)(\d*)|(\()|(\))(\d*)", formula)
    def rec(p):
        c = Counter()
        while p < len(toks):
            name, cnt, lp, rp, rcnt = toks[p]
            if name: c[name] += int(cnt or 1); p += 1
            elif lp:
                sub, p = rec(p + 1)
                for a, v in sub.items(): c[a] += v
            else:
                k = int(rcnt or 1)
                return Counter({a: v * k for a, v in c.items()}), p + 1
        return c, p
    c, _ = rec(0)
    return "".join(a + (str(v) if v > 1 else "") for a, v in sorted(c.items()))
ELEM = ["H", "He", "O", "C", "Na", "Cl", "Mg", "N", "Fe", "S"]
def fgen(n, depth=0):
    out = []
    for _ in range(n):
        if depth < 3 and R.random() < .25:
            out.append("(" + fgen(ri(1, 3), depth + 1) + ")" + R.choice(["", "", "2", "3", "10"]))
        else: out.append(R.choice(ELEM) + R.choice(["", "", "1", "2", "4", "12"]))
    return "".join(out)
check(countOfAtoms, coa_b, lambda: [fgen(ri(1, 5))])
P(726, "countOfAtoms", [["formula", "string"]], "string",
"""A chemical formula is built from:

- an atom name: an uppercase letter followed by zero or more lowercase letters, optionally followed by a count (a positive integer written without leading zeros; a count of 1 is usually omitted but may appear);
- a group `(formula)` optionally followed by a count, which multiplies every atom inside;
- concatenations of these.

Return the total number of each atom as a string: atom names in sorted (ASCII) order, each followed by its total count if the count is greater than 1.

Constraints: 1 ≤ formula.length ≤ 1000, the formula is valid, every count fits in a 32-bit signed integer.""", countOfAtoms,
 [["Mg(OH)2"], ["K4(ON(SO3)2)2"], ["H2O"], ["He"], ["(H)1C12Cl"]]
 + [[fgen(ri(1, 8))] for _ in range(3)] + [[fgen(150)], ["((((((C2)2)2)2)2)2)2Na"]])

def decodeAtIndex(s, k):
    size = 0
    for c in s:
        size = size * int(c) if c.isdigit() else size + 1
    for c in reversed(s):
        k %= size
        if k == 0 and c.isalpha(): return c
        if c.isdigit(): size //= int(c)
        else: size -= 1
    return ""
def dai_b(s, k):
    t = ""
    for c in s: t = t * int(c) if c.isdigit() else t + c
    return t[k - 1]
def daicase(n, small):
    while True:
        s = R.choice("abc") + "".join(R.choice("abcd") if R.random() < .6 else str(ri(2, 9)) for _ in range(n - 1))
        size = 0
        for c in s: size = size * int(c) if c.isdigit() else size + 1
        if size < 2**62 and (not small or size <= 2000): return [s, ri(1, min(size, 10**9))]
check(decodeAtIndex, dai_b, lambda: daicase(ri(1, 10), True))
P(880, "decodeAtIndex", [["s", "string"], ["k", "number"]], "string",
"""`s` is an encoded string of lowercase letters and digits `2`-`9`, starting with a letter. Decode it by reading left to right and building a tape: a letter is appended to the tape, and a digit `d` replaces the tape with `d` copies of itself. Return the `k`-th letter (1-indexed) of the final tape, as a one-character string. The tape may be far too long to build.

Constraints: 2 ≤ s.length ≤ 100, 1 ≤ k ≤ 10⁹, k is at most the decoded length, which is less than 2⁶³.""", decodeAtIndex,
 [["ab2c3", 8], ["xy9", 17], ["q2", 2], ["abc", 3], ["a2b3c4", 40]]
 + [daicase(ri(2, 12), True) for _ in range(3)] + [daicase(100, False), ["z9999999999999999", 10**9]])

# ======================= calculators =======================

def calc_core(s, allow_mul):
    # recursive descent; division truncates toward zero
    s = s.replace(" ", ""); i = 0
    def tdiv_(a, b): return abs(a) // abs(b) * (1 if (a < 0) == (b < 0) else -1)
    def expr():
        nonlocal i
        v = term()
        while i < len(s) and s[i] in "+-":
            op = s[i]; i += 1; t = term(); v = v + t if op == "+" else v - t
        return v
    def term():
        nonlocal i
        v = factor()
        while allow_mul and i < len(s) and s[i] in "*/":
            op = s[i]; i += 1; f = factor(); v = v * f if op == "*" else tdiv_(v, f)
        return v
    def factor():
        nonlocal i
        if s[i] == "-": i += 1; return -factor()
        if s[i] == "(":
            i += 1; v = expr(); i += 1; return v
        j = i
        while i < len(s) and s[i].isdigit(): i += 1
        return int(s[j:i])
    return expr()
class TI:
    def __init__(s, v): s.v = v
    def __add__(s, o): return TI(s.v + o.v)
    def __sub__(s, o): return TI(s.v - o.v)
    def __mul__(s, o): return TI(s.v * o.v)
    def __truediv__(s, o): return TI(int(Fraction(s.v, o.v)))
    def __neg__(s): return TI(-s.v)
def calc_b(s):
    t = re.sub(r"(\d+)", r"TI(\1)", s.replace(" ", ""))
    return eval(t).v

def ok32(s):
    # every parenthesised sub-expression and the whole must evaluate without /0 and fit 32 bits
    try:
        v = calc_b(s)
    except ZeroDivisionError: return False
    if abs(v) >= 2**31: return False
    vals = []
    class W(TI):
        pass
    t = re.sub(r"(\d+)", r"TI(\1)", s)
    big = [False]
    orig = TI.__init__
    def init(self, v):
        if abs(v) >= 2**31: big[0] = True
        orig(self, v)
    TI.__init__ = init
    try: eval(t)
    finally: TI.__init__ = orig
    return not big[0]
def calculate224(s):
    st, res, sign, num = [], 0, 1, 0
    for c in s:
        if c.isdigit(): num = num * 10 + int(c)
        elif c in "+-":
            res += sign * num; num = 0; sign = 1 if c == "+" else -1
        elif c == "(":
            st.append((res, sign)); res, sign = 0, 1
        elif c == ")":
            res += sign * num; num = 0
            pr, ps = st.pop(); res = pr + ps * res
    return res + sign * num
def g224(n, depth=0):
    parts = []
    for k in range(n):
        if k: parts.append(R.choice([" + ", " - ", "+", "-"]))
        neg = "-" if k == 0 and R.random() < .25 else ""
        if depth < 4 and R.random() < .3: parts.append(neg + "(" + g224(ri(1, 3), depth + 1) + ")")
        else: parts.append(neg + str(ri(0, 200)))
    return R.choice(["", " "]) + "".join(parts)
check(calculate224, calc_b, lambda: [g224(ri(1, 5))], 400)
check(calculate224, lambda s: calc_core(s, False), lambda: [g224(ri(1, 5))], 400)
P(224, "calculate", [["s", "string"]], "number",
"""Evaluate the arithmetic expression `s` without using any built-in expression evaluator. It contains non-negative integers, `+`, `-`, parentheses and spaces. `-` may also be a unary minus at the very start of the expression or right after `(` (as in `-(3 + 4)` or `(-2)`); `+` is never unary, and two operators never appear next to each other. The expression is valid and every value fits in a 32-bit signed integer.

Constraints: 1 ≤ s.length ≤ 3·10⁴.""", calculate224,
 [["1 + 1"], [" 6-4 + 2 "], ["(1+(4+5+2)-3)-(6+8)"], ["-(3 + 4) + 10"], ["(-2)-(-(5))"], ["2147483647"]]
 + [[g224(ri(2, 12))] for _ in range(3)] + [[g224(3000)], ["(" * 600 + "1" + "+1)" * 600]])

def calculate227(s): return calc_core(s, True)
def g227ok(n, hi=100):
    # n terms joined by + or -, each term a chain of at most 3 factors (keeps values in 32 bits)
    sp = lambda o: R.choice([o, " " + o + " "])
    terms = []
    for _ in range(n):
        t = str(ri(0, hi))
        for _ in range(ri(0, 2)):
            op = R.choice("*/"); t += sp(op) + str(ri(1 if op == "/" else 0, hi))
        terms.append(t)
    out = terms[0]
    for t in terms[1:]: out += sp(R.choice("+-")) + t
    return [R.choice(["", " "]) + out]
def calc227_b(s):
    t = s.replace("/", "//").replace(" ", "")
    return eval(t)
check(calculate227, calc227_b, lambda: g227ok(ri(1, 7), 20), 400)
P(227, "calculate", [["s", "string"]], "number",
"""Evaluate the arithmetic expression `s` without using any built-in expression evaluator. It contains non-negative integers, the operators `+`, `-`, `*`, `/` and spaces, with no parentheses. `*` and `/` bind tighter than `+` and `-`; operators of equal precedence apply left to right. Integer division truncates toward zero. The expression is valid, never divides by zero, and every intermediate value fits in a 32-bit signed integer.

Constraints: 1 ≤ s.length ≤ 2·10⁴, every number in s is at most 100.""", calculate227,
 [["2+3*4"], [" 14/3 - 2 "], ["7 - 9 / 2 * 3"], ["0"], ["100*100*100/7"]]
 + [g227ok(ri(2, 12)) for _ in range(3)] + [g227ok(1500), g227ok(1500, 9)])

def calculate772(s): return calc_core(s, True)
def g772(n, depth=0):
    parts = []
    for k in range(n):
        if k: parts.append(R.choice("+-*/"))
        if depth < 4 and R.random() < .3: parts.append("(" + g772(ri(1, 3), depth + 1) + ")")
        else: parts.append(str(ri(0, 30)))
    return "".join(parts)
def g772ok(n):
    while True:
        s = g772(n)
        if ok32(s): return [s]
def g772small():
    while True:
        t = g772ok(ri(2, 6))[0]
        if abs(calc_b(t)) < 10**6: return t
check(calculate772, calc_b, lambda: g772ok(ri(1, 6)), 400)
P(772, "calculate", [["s", "string"]], "number",
"""Evaluate the arithmetic expression `s` without using any built-in expression evaluator. It contains non-negative integers, the operators `+`, `-`, `*`, `/` and parentheses, with no spaces and no unary operators. `*` and `/` bind tighter than `+` and `-`; operators of equal precedence apply left to right. Integer division truncates toward zero (for example `-7 / 2 = -3`). The expression is valid, never divides by zero, and every intermediate value fits in a 32-bit signed integer.

Constraints: 1 ≤ s.length ≤ 10⁴.""", calculate772,
 [["2*(5+5*2)/3+(6/2+8)"], ["6-4/2"], ["(2-9)/2*3"], ["42"], ["((7))"], ["0-(3-10)/(1+1)"]]
 + [g772ok(ri(3, 15)) for _ in range(3)] + [["+".join("(" + g772small() + ")" for _ in range(150))], ["(" * 1000 + "1" + "+1)" * 1000]])

# ======================= linked list =======================

def addTwoNumbers(l1, l2):
    a, b = l1[:], l2[:]; out = []; carry = 0
    while a or b or carry:
        t = carry + (a.pop() if a else 0) + (b.pop() if b else 0)
        out.append(t % 10); carry = t // 10
    return out[::-1]
def atn_b(l1, l2):
    return [int(c) for c in str(int("".join(map(str, l1))) + int("".join(map(str, l2))))]
def digits(n):
    return [0] if n == 1 and R.random() < .2 else [ri(1, 9)] + arr(n - 1, 0, 9)
check(addTwoNumbers, atn_b, lambda: [digits(ri(1, 6)), digits(ri(1, 6))])
P(445, "addTwoNumbers", [["l1", "ListNode"], ["l2", "ListNode"]], "ListNode",
"""Two non-negative integers are stored as linked lists of their decimal digits, most significant digit first, with no leading zeros (except the number 0 itself, stored as a single node `0`). Return their sum as a linked list in the same format. Try not to reverse the input lists.

Constraints: 1 ≤ length of each list ≤ 100, 0 ≤ node value ≤ 9.""", addTwoNumbers,
 [[[7, 2, 4, 3], [5, 6, 4]], [[0], [0]], [[9, 9, 9], [1]], [[5], [5]]]
 + [[digits(ri(1, 20)), digits(ri(1, 20))] for _ in range(4)] + [[digits(100), digits(100)], [[9] * 100, [1]]])

# ======================= tag validator =======================

def isValidTag(code):
    n = len(code); i = 0; st = []
    while i < n:
        if i > 0 and not st: return False
        if code.startswith("<![CDATA[", i):
            if not st: return False
            j = code.find("]]>", i + 9)
            if j < 0: return False
            i = j + 3
        elif code.startswith("</", i):
            j = code.find(">", i + 2)
            if j < 0: return False
            name = code[i + 2:j]
            if not st or st[-1] != name: return False
            st.pop(); i = j + 1
        elif code[i] == "<":
            j = code.find(">", i + 1)
            if j < 0: return False
            name = code[i + 1:j]
            if not (1 <= len(name) <= 9 and all("A" <= c <= "Z" for c in name)): return False
            st.append(name); i = j + 1
        else: i += 1
    return not st and n > 0
def itv_b(code):
    s = re.sub(r"<!\[CDATA\[.*?\]\]>", "c", code)
    prev = None
    while s != prev:
        prev = s; s = re.sub(r"<([A-Z]{1,9})>[^<]*</\1>", "t", s)
    return s == "t"
TAGN = ["A", "B", "DIV", "ABCDEFGHI", "ABCDEFGHIJ", "a", ""]
def tvgen(depth=0):
    nm = R.choice(TAGN if R.random() < .15 else TAGN[:4]); body = []
    for _ in range(ri(0, 3)):
        r = R.random()
        if depth < 3 and r < .35: body.append(tvgen(depth + 1))
        elif r < .5: body.append("<![CDATA[" + R.choice(["x<A>", "]]", "<", "ab", "</B>"]) + "]]>")
        else: body.append(R.choice(["x", "1 2", ">", "!", "<", "[", "]]>", "/", "ab"]) if R.random() < .2 else R.choice(["x", "1 2", "ab", ">", "!"]))
    close = nm if R.random() < .9 else R.choice(TAGN)
    return "<" + nm + ">" + "".join(body) + "</" + close + ">"
def tvcase():
    s = tvgen()
    r = R.random()
    if r < .1: s = s + R.choice(["x", "<A></A>", " "])
    elif r < .2 and len(s) > 2:
        i = ri(0, len(s) - 1); s = s[:i] + s[i + 1:]
    elif r < .25: s = "<![CDATA[x]]>" + s
    return [s]
check(isValidTag, itv_b, tvcase, 3000)
P(591, "isValid", [["code", "string"]], "boolean",
"""Decide whether `code` is a valid snippet under these rules:

1. The whole code must be one valid closed tag: `<NAME>content</NAME>`, with the same name at both ends.
2. A tag name is 1 to 9 uppercase letters `A`-`Z`. Anything else makes the tag invalid.
3. The content may contain valid closed tags, CDATA sections and any other characters, except: an unmatched `<`, an unmatched start or end tag, or a tag with an invalid name.
4. A `<` starts a tag: a start tag `<NAME>` runs to the next `>`, and an end tag `</NAME>` runs to the next `>`. If there is no such `>`, the code is invalid. An end tag must match the most recently opened tag that is still open.
5. A CDATA section starts with `<![CDATA[` and ends at the first following `]]>`. Its inside is plain text, never parsed. CDATA may only appear inside a tag.

Return true if the code is valid.

Constraints: 1 ≤ code.length ≤ 500, code consists of letters, digits, `<`, `>`, `/`, `!`, `[`, `]` and spaces.""", isValidTag,
 [["<DIV>see <![CDATA[<B>]]> ok</DIV>"], ["<A><B></A></B>"], ["<A>x < y</A>"], ["<ABCDEFGHIJ>x</ABCDEFGHIJ>"], ["<A></A><B></B>"],
  ["<![CDATA[x]]><A></A>"], ["<A>>></A>"], ["<A><![CDATA[</A>]]></A>"], ["<a></a>"], ["<A><B></B>"]]
 + [tvcase() for _ in range(6)] + [["<A>" + "<B>x<![CDATA[<]]></B>" * 20 + "</A>"]])

# ======================= Lisp =======================

LKW = {"let", "add", "mult"}
def evaluate(expression):
    toks = expression.replace("(", " ( ").replace(")", " ) ").split(); i = 0
    def ev(env):
        nonlocal i
        t = toks[i]
        if t != "(":
            i += 1
            return int(t) if t[0] == "-" or t[0].isdigit() else env[t]
        i += 1; op = toks[i]; i += 1
        if op in ("add", "mult"):
            a = ev(env); b = ev(env); i += 1
            return a + b if op == "add" else a * b
        env = dict(env)
        while True:
            if toks[i] == "(" or toks[i + 1] == ")":
                v = ev(env); i += 1; return v
            name = toks[i]; i += 1; env[name] = ev(env)
    return ev({})
VARS = ["x", "y", "a1", "bb"]
def lgen(env, d):
    r = R.random()
    if d >= 4 or r < .25:
        if env and R.random() < .6:
            v = R.choice(sorted(env)); return v, env[v]
        k = ri(-9, 9); return str(k), k
    if r < .55:
        op = R.choice(["add", "mult"]); a, va = lgen(env, d + 1); b, vb = lgen(env, d + 1)
        return f"({op} {a} {b})", va + vb if op == "add" else va * vb
    e = dict(env); parts = []
    for _ in range(ri(1, 3)):
        nm = R.choice(VARS); t, v = lgen(e, d + 1); e[nm] = v; parts += [nm, t]
    t, v = lgen(e, d + 1)
    return "(let " + " ".join(parts) + " " + t + ")", v
def lcase(d=0):
    while True:
        t, v = lgen({}, d)
        if t.startswith("(") and abs(v) < 2**31: return t, v
for _ in range(500):
    t, v = lcase(); assert evaluate(t) == v, (t, v)
assert evaluate("(let x 2 (mult x (let x 3 y 4 (add x y))))") == 14
assert evaluate("(let x 1 y 2 x (add x y) (add x y))") == 5
def bigl(k):
    t, v = "(add 1 2)", 3
    for j in range(k):
        t = f"(let v{j} {t} (add v{j} 1))"
    return t
P(736, "evaluate", [["expression", "string"]], "number",
"""Evaluate a small Lisp-like expression. An expression is one of:

- an integer (possibly negative), or a variable name (a lowercase letter followed by lowercase letters or digits; `let`, `add` and `mult` are never used as names);
- `(add e1 e2)`: the sum of the two expressions;
- `(mult e1 e2)`: their product;
- `(let v1 e1 v2 e2 ... vn en expr)`: assign each `vi` the value of `ei` in order (later assignments can use earlier ones and may reassign a name), then return the value of `expr`.

A variable's value is taken from the innermost `let` scope that assigned it; assignments inside a `let` are not visible outside it. Tokens are separated by single spaces. The expression is valid, and every value fits in a 32-bit signed integer.

Constraints: 1 ≤ expression.length ≤ 2000.""", evaluate,
 [["(let x 2 (mult x (let x 3 y 4 (add x y))))"], ["(add 1 (mult -2 3))"], ["(let a 5 a (add a a) (let b a (mult b 2)))"], ["(let x 1 y 2 x (add x y) (add x y))"]]
 + [[lcase()[0]] for _ in range(5)] + [[bigl(60)]])

# ======================= polynomial calculator =======================

def basicCalculatorIV(expression, evalvars, evalints):
    env = dict(zip(evalvars, evalints))
    toks = re.findall(r"\(|\)|[a-z]+|\d+|[+\-*]", expression); i = 0
    def add(p, q, sg=1):
        r = dict(p)
        for k, v in q.items(): r[k] = r.get(k, 0) + sg * v
        return {k: v for k, v in r.items() if v}
    def mul(p, q):
        r = {}
        for k1, v1 in p.items():
            for k2, v2 in q.items():
                k = tuple(sorted(k1 + k2)); r[k] = r.get(k, 0) + v1 * v2
        return {k: v for k, v in r.items() if v}
    def expr():
        nonlocal i
        v = term()
        while i < len(toks) and toks[i] in "+-":
            op = toks[i]; i += 1; v = add(v, term(), 1 if op == "+" else -1)
        return v
    def term():
        nonlocal i
        v = atom()
        while i < len(toks) and toks[i] == "*": i += 1; v = mul(v, atom())
        return v
    def atom():
        nonlocal i
        t = toks[i]; i += 1
        if t == "(":
            v = expr(); i += 1; return v
        if t.isdigit(): return {(): int(t)} if int(t) else {}
        if t in env: return {(): env[t]} if env[t] else {}
        return {(t,): 1}
    p = expr()
    return [str(c) + "".join("*" + x for x in k) for k, c in sorted(p.items(), key=lambda kv: (-len(kv[0]), kv[0]))]
def bc4_verify(expression, evalvars, evalints, out):
    env = dict(zip(evalvars, evalints))
    keys = [tuple(t.split("*")[1:]) for t in out]
    assert len(set(keys)) == len(keys) and all(not t.startswith("0") for t in out)
    assert keys == sorted(keys, key=lambda k: (-len(k), k))
    for _ in range(4):
        vals = {v: ri(-7, 7) for v in "abcdefghijklmnopqrstuvwxyz"}; vals.update(env)
        e1 = eval(re.sub(r"[a-z]+", lambda m: str(vals[m.group()]), expression))
        e2 = 0
        for t in out:
            parts = t.split("*"); c = int(parts[0])
            for v in parts[1:]: c *= vals[v]
            e2 += c
        assert e1 == e2, (expression, out)
def bc4gen(n, depth=0):
    parts = []
    for k in range(n):
        if k: parts.append(R.choice([" + ", " - ", " * ", " * "]))
        if depth < 3 and R.random() < .3: parts.append("(" + bc4gen(ri(2, 3), depth + 1) + ")")
        else: parts.append(R.choice(["abcexy"[ri(0, 5)], str(ri(0, 12))]))
    return "".join(parts)
def bc4case(n):
    while True:
        e = bc4gen(n); ev = R.sample(list("abcexy"), ri(0, 3)); vi = [ri(-9, 9) for _ in ev]
        out = basicCalculatorIV(e, ev, vi)
        if all(abs(int(t.split("*")[0])) < 2**31 for t in out) and len(out) <= 60 and len(e) <= 250: return [e, ev, vi]
for _ in range(400):
    c = bc4case(ri(1, 8)); bc4_verify(*c, basicCalculatorIV(*c))
assert basicCalculatorIV("(a + 2) * (a - 2)", [], []) == ["1*a*a", "-4"]
assert basicCalculatorIV("x - x + 0", [], []) == []
assert basicCalculatorIV("b * a + c * 3 - 7", ["c"], [2]) == ["1*a*b", "-1"]
P(770, "basicCalculatorIV", [["expression", "string"], ["evalvars", "string[]"], ["evalints", "number[]"]], "string[]",
"""Simplify an algebraic expression into a polynomial. `expression` contains non-negative integers, variable names (lowercase letters), `+`, `-`, `*` and parentheses, with no unary operators. Tokens are separated by single spaces, except that a parenthesis sits directly next to what it encloses, as in `(a + 2) * b`. `*` binds tighter than `+` and `-`. Before simplifying, each variable `evalvars[i]` is replaced by the integer `evalints[i]`; all other variables stay symbolic.

Return the simplified polynomial as a list of terms:

- each term is its coefficient followed by its variables, all joined by `*`, with the variables in sorted order and repeated as often as their power (e.g. `"-3*a*b*b"`); the coefficient is always written, even when it is 1 or -1; a constant term is just the number;
- terms with coefficient 0 are left out, and each set of variables appears at most once;
- terms are ordered by degree (number of variables, counted with repetition), highest first; terms of equal degree are ordered lexicographically by their list of variables; the constant term comes last.

Constraints: 1 ≤ expression.length ≤ 250, every variable name is a single lowercase letter, 0 ≤ evalvars.length ≤ 3, -9 ≤ evalints[i] ≤ 9, every coefficient fits in a 32-bit signed integer.""", basicCalculatorIV,
 [["(a + 2) * (a - 2)", [], []], ["b * a + c * 3 - 7", ["c"], [2]], ["x - x + 0", [], []], ["e * (e - x) * 3 + 10", ["x"], [1]], ["5", ["a"], [4]]]
 + [bc4case(ri(2, 8)) for _ in range(4)] + [bc4case(18), bc4case(18)])
for t in OUT[770]["tests"]: assert len(t[0][0]) <= 250

dump(__file__)

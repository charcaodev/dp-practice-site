from pk import *
from fractions import Fraction
AZ = "abcdefghijklmnopqrstuvwxyz"

def distinct(n, lo, hi): return R.sample(range(lo, hi + 1), n)

# ======================= stacks: simulate removals =======================

def removeStars(s):
    st = []
    for c in s:
        if c == "*": st.pop()
        else: st.append(c)
    return "".join(st)
def removeStars_b(s):
    while "*" in s:
        i = s.index("*"); s = s[:i - 1] + s[i + 1:]
    return s
def starCase(n, abc="abc"):
    out, k = [], 0
    for _ in range(n):
        if k and R.random() < .4: out.append("*"); k -= 1
        else: out.append(R.choice(abc)); k += 1
    return "".join(out)
check(removeStars, removeStars_b, lambda: [starCase(ri(1, 12))])
P(2390, "removeStars", [["s", "string"]], "string",
"""You get a string `s` of lowercase letters and stars `*`. Each star deletes itself together with the closest letter to its left that has not been deleted yet. Apply every star and return what remains. The input guarantees that every star has such a letter to delete, and the result is unique.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has lowercase letters and `*`, and every star can be applied.""", removeStars,
 [["star**tl*ing"], ["gone****"], ["ab*c"], ["z"], ["a*"], ["aaaa**a*"]]
 + [[starCase(ri(10, 200), AZ)] for _ in range(3)] + [[starCase(10000, AZ)]])

def clearDigits(s):
    st = []
    for c in s:
        if c.isdigit(): st.pop()
        else: st.append(c)
    return "".join(st)
def clearDigits_b(s):
    while any(c.isdigit() for c in s):
        i = next(i for i, c in enumerate(s) if c.isdigit()); s = s[:i - 1] + s[i + 1:]
    return s
def digCase(n, abc="abc"):
    return "".join(R.choice("0123456789") if c == "*" else c for c in starCase(n, abc))
check(clearDigits, clearDigits_b, lambda: [digCase(ri(1, 12))])
P(3174, "clearDigits", [["s", "string"]], "string",
"""A string `s` holds lowercase letters and digits. Repeat while `s` has a digit: take the first digit and delete it together with the closest non-digit character to its left. Return the final string. The input guarantees that every digit can be removed this way.

Constraints: 1 ≤ s.length ≤ 100, `s` has lowercase letters and digits, and every digit can be removed.""", clearDigits,
 [["xyz"], ["qr78"], ["ab1c2d"], ["x9"], ["q"], ["aaa111"]] + [[digCase(ri(10, 100), AZ)] for _ in range(4)])

def minLength(s):
    st = []
    for c in s:
        if st and st[-1] + c in ("AB", "CD"): st.pop()
        else: st.append(c)
    return len(st)
def minLength_b(s):
    @lru_cache(None)
    def go(t):
        best = len(t)
        for p in ("AB", "CD"):
            i = t.find(p)
            while i != -1:
                best = min(best, go(t[:i] + t[i + 2:])); i = t.find(p, i + 1)
        return best
    return go(s)
check(minLength, minLength_b, lambda: [word(ri(1, 12), "ABCDE")])
P(2696, "minLength", [["s", "string"]], "number",
"""You get a string `s` of uppercase letters. In one step you may delete any occurrence of the substring `"AB"` or `"CD"`; the remaining parts join together, which may create new occurrences. Return the smallest length `s` can reach.

Constraints: 1 ≤ s.length ≤ 100, `s` has uppercase English letters.""", minLength,
 [["XCABDY"], ["BADC"], ["CABDAB"], ["A"], ["ABAB"], ["CCAABBDD"]] + [[word(ri(10, 100), "ABCDX")] for _ in range(4)])

def resultingString(s):
    st = []
    for c in s:
        if st and abs(ord(st[-1]) - ord(c)) in (1, 25): st.pop()
        else: st.append(c)
    return "".join(st)
def resultingString_b(s):
    while True:
        for i in range(len(s) - 1):
            if abs(ord(s[i]) - ord(s[i + 1])) in (1, 25):
                s = s[:i] + s[i + 2:]; break
        else: return s
check(resultingString, resultingString_b, lambda: [word(ri(1, 14), "abcyz")])
P(3561, "resultingString", [["s", "string"]], "string",
"""Two lowercase letters are *consecutive* if they are next to each other in the alphabet, in either order; `'a'` and `'z'` also count as consecutive (the alphabet wraps around). Repeat while possible: find the leftmost pair of adjacent characters in `s` that are consecutive, and delete both; the remaining parts join. Return the final string.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has lowercase English letters.""", resultingString,
 [["abc"], ["adcb"], ["zadb"], ["a"], ["az"], ["bcab"]]
 + [[word(ri(10, 300), "abcdxyz")] for _ in range(3)] + [[word(10000, "abcyz")]])

def removeSubstring(s, k):
    st = []   # [char, run length]
    for c in s:
        if st and st[-1][0] == c: st[-1][1] += 1
        else: st.append([c, 1])
        if c == ")" and len(st) >= 2 and st[-1][1] == k and st[-2][0] == "(" and st[-2][1] >= k:
            st.pop(); st[-1][1] -= k
            if st[-1][1] == 0: st.pop()
    return "".join(c * m for c, m in st)
def removeSubstring_b(s, k):
    pat = "(" * k + ")" * k; seen = set(); ends = set()
    def go(t):
        if t in seen: return
        seen.add(t); found = False; i = t.find(pat)
        while i != -1:
            found = True; go(t[:i] + t[i + 2 * k:]); i = t.find(pat, i + 1)
        if not found: ends.add(t)
    go(s)
    assert len(ends) == 1, (s, k, ends)   # the final string does not depend on the order
    return ends.pop()
check(removeSubstring, removeSubstring_b, lambda: [word(ri(1, 14), "()"), ri(1, 3)], 400)
P(3703, "removeSubstring", [["s", "string"], ["k", "number"]], "string",
"""A string is *k-balanced* if it is exactly `k` copies of `'('` followed by exactly `k` copies of `')'` (for `k = 2`: `"(())"`). Given a string `s` of parentheses, repeatedly delete a substring of `s` that is k-balanced, joining the remaining parts, until none is left. Return the final string. (The order of deletions does not change the result.)

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has only `'('` and `')'`, 1 ≤ k ≤ s.length / 2.""", removeSubstring,
 [["(())", 1], ["(()(", 1], ["((()))()()()", 3], ["()", 1], ["))((", 1], ["((()))", 2]]
 + [[word(ri(10, 300), "()"), ri(1, 3)] for _ in range(3)]
 + [["((())" * 1500 + ")" * 1500, 2], [word(10000, "()"), 1]])

def minLengthAfterRemovals(s):
    return abs(s.count("a") - s.count("b"))
def mlar_b(s):
    @lru_cache(None)
    def go(t):
        best = len(t)
        for i in range(len(t)):
            d = 0
            for j in range(i, len(t)):
                d += 1 if t[j] == "a" else -1
                if d == 0: best = min(best, go(t[:i] + t[j + 1:]))
        return best
    return go(s)
check(minLengthAfterRemovals, mlar_b, lambda: [word(ri(1, 10), "ab")])
P(3746, "minLengthAfterRemovals", [["s", "string"]], "number",
"""A string `s` has only the letters `'a'` and `'b'`. A substring is *balanced* if it contains as many `'a'` as `'b'`. In one step you may delete any non-empty balanced substring; the remaining parts join. Return the smallest length `s` can reach.

Constraints: 1 ≤ s.length ≤ 10⁵, `s` has only `'a'` and `'b'`.""", minLengthAfterRemovals,
 [["aabbab"], ["aaaa"], ["aaabb"], ["b"], ["ab"], ["bbbbaa"]] + [[word(ri(10, 1000), "ab")] for _ in range(3)] + [[word(20000, "aab")]])

def calculateScore(s):
    st = defaultdict(list); ans = 0
    for i, c in enumerate(s):
        m = chr(219 - ord(c))
        if st[m]: ans += i - st[m].pop()
        else: st[c].append(i)
    return ans
def calculateScore_b(s):
    marked = [False] * len(s); ans = 0
    for i, c in enumerate(s):
        for j in range(i - 1, -1, -1):
            if not marked[j] and ord(s[j]) + ord(c) == 219:
                marked[i] = marked[j] = True; ans += i - j; break
    return ans
check(calculateScore, calculateScore_b, lambda: [word(ri(1, 14), "abyz")])
P(3412, "calculateScore", [["s", "string"]], "number",
"""The *mirror* of a lowercase letter is the letter at the same position from the other end of the alphabet: `'a'` ↔ `'z'`, `'b'` ↔ `'y'`, and so on. All indices start unmarked and the score starts at 0. Go through `s` from left to right. At index `i`, look for the closest unmarked index `j < i` with `s[j]` equal to the mirror of `s[i]`. If one exists, mark both `i` and `j` and add `i - j` to the score; otherwise do nothing. Return the final score.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has lowercase English letters.""", calculateScore,
 [["bcyxa"], ["abcdef"], ["zaaz"], ["a"], ["mn"], ["azazaz"]]
 + [[word(ri(10, 300), "abcxyz")] for _ in range(3)] + [[word(10000, "abmnyz")]])

def clearStars(s):
    heaps = [[] for _ in range(26)]; dead = [False] * len(s)
    for i, c in enumerate(s):
        if c == "*":
            dead[i] = True
            for h in heaps:
                if h: dead[h.pop()] = True; break
        else: heaps[ord(c) - 97].append(i)
    return "".join(c for i, c in enumerate(s) if not dead[i])
def clearStars_b(s):
    best = [None]
    def go(t):
        if "*" not in t:
            if best[0] is None or t < best[0]: best[0] = t
            return
        i = t.index("*"); left = t[:i]
        if not left: go(t[:i] + t[i + 1:]); return
        m = min(left)
        for j, c in enumerate(left):
            if c == m: go(t[:j] + t[j + 1:i] + t[i + 1:])
    go(s)
    return best[0]
check(clearStars, clearStars_b, lambda: [word(ri(1, 10), "ab*")])
P(3170, "clearStars", [["s", "string"]], "string",
"""A string `s` has lowercase letters and stars `*`. Repeat while `s` contains a star: delete the leftmost star, and also delete one copy of the smallest letter to its left, if there is any letter to its left. When several copies of that smallest letter exist, you choose which one to delete. Return the lexicographically smallest string you can end with (it contains no stars).

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has lowercase letters and `*`.""", clearStars,
 [["cbab*"], ["xyz"], ["*ba*ab*"], ["*"], ["z*"], ["baca*a*"]]
 + [[word(ri(10, 300), "abcd*")] for _ in range(3)] + [[word(10000, "abcxyz**")]])

def robotWithString(s):
    n = len(s); suf = ["{"] * (n + 1)
    for i in range(n - 1, -1, -1): suf[i] = min(s[i], suf[i + 1])
    t, out = [], []
    for i, c in enumerate(s):
        t.append(c)
        while t and t[-1] <= suf[i + 1]: out.append(t.pop())
    return "".join(out)
def robotWithString_b(s):
    @lru_cache(None)
    def go(i, t):
        if i == len(s) and not t: return ""
        opts = []
        if i < len(s): opts.append(go(i + 1, t + s[i]))
        if t: opts.append(t[-1] + go(i, t[:-1]))
        return min(opts)
    return go(0, "")
check(robotWithString, robotWithString_b, lambda: [word(ri(1, 9), "abcd")])
P(2434, "robotWithString", [["s", "string"]], "string",
"""A robot holds a string `t`, initially empty, and receives a string `s`. It repeats one of two moves until both `s` and `t` are empty:

- remove the first character of `s` and append it to the end of `t`;
- remove the last character of `t` and write it on paper.

Return the lexicographically smallest string the robot can end up writing.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has lowercase English letters.""", robotWithString,
 [["yxb"], ["cab"], ["cbbd"], ["a"], ["aaaa"], ["dcba"]]
 + [[word(ri(10, 300), "abcdz")] for _ in range(3)] + [[word(10000, AZ)]])


def countCollisions(directions):
    s = directions.lstrip("L").rstrip("R")
    return len(s) - s.count("S")
def countCollisions_b(d):
    n = len(d); pos = [2 * i for i in range(n)]; dirs = list(d); tot = 0
    for _ in range(2 * n + 2):
        for i in range(n):
            if dirs[i] == "R": pos[i] += 1
            elif dirs[i] == "L": pos[i] -= 1
        at = defaultdict(list)
        for i in range(n): at[pos[i]].append(i)
        for g in at.values():
            if len(g) < 2: continue
            mv = [i for i in g if dirs[i] != "S"]
            tot += 2 if len(mv) == len(g) == 2 else len(mv)
            for i in g: dirs[i] = "S"
    return tot
check(countCollisions, countCollisions_b, lambda: [word(ri(1, 10), "LRS")])
P(2211, "countCollisions", [["directions", "string"]], "number",
"""Cars `0..n-1` stand on an infinite line at distinct points, in that order from left to right, and all move at the same speed. `directions[i]` is `'L'` (moving left), `'R'` (moving right) or `'S'` (standing still). When two cars moving in opposite directions meet, the collision count grows by 2; when a moving car hits a standing car, it grows by 1. After a collision the cars involved stop and stay at that point. Return the total collision count.

Constraints: 1 ≤ directions.length ≤ 10⁵, each character is `'L'`, `'R'` or `'S'`.""", countCollisions,
 [["RRLSL"], ["LLRR"], ["SRLR"], ["S"], ["LLLSRRR"], ["RSL"]]
 + [[word(ri(10, 500), "LRS")] for _ in range(3)] + [[word(20000, "LRS")], ["L" * 50 + "R" * 5000 + "L" * 50]])

def survivedRobotsHealths(positions, healths, directions):
    h = healths[:]; st = []
    for i in sorted(range(len(positions)), key=lambda i: positions[i]):
        if directions[i] == "R": st.append(i); continue
        while st and h[i] > 0:
            j = st[-1]
            if h[j] < h[i]: h[j] = 0; st.pop(); h[i] -= 1
            elif h[j] > h[i]: h[j] -= 1; h[i] = 0
            else: h[j] = h[i] = 0; st.pop()
    return [x for x in h if x > 0]
def srh_b(positions, healths, directions):
    n = len(positions); p = [Fraction(x) for x in positions]; h = healths[:]; d = list(directions)
    while True:
        al = sorted((i for i in range(n) if h[i] > 0), key=lambda i: (p[i], d[i] == "L"))
        pairs = [(p[b] - p[a], a, b) for a, b in zip(al, al[1:]) if d[a] == "R" and d[b] == "L"]
        if not pairs: return [x for x in h if x > 0]
        g, a, b = min(pairs); t = g / 2
        for i in al: p[i] += t if d[i] == "R" else -t
        if h[a] < h[b]: h[a] = 0; h[b] -= 1
        elif h[a] > h[b]: h[b] = 0; h[a] -= 1
        else: h[a] = h[b] = 0
def robCase(n, hi=6, P_=30):
    return [distinct(n, 1, P_), arr(n, 1, hi), word(n, "LR")]
check(survivedRobotsHealths, srh_b, lambda: robCase(ri(1, 8)))
P(2751, "survivedRobotsHealths", [["positions", "number[]"], ["healths", "number[]"], ["directions", "string"]], "number[]",
"""Robot `i` starts at the distinct point `positions[i]` on a line with health `healths[i]` and moves in direction `directions[i]` (`'L'` or `'R'`); all robots move at the same speed at the same time. When two robots meet, the one with lower health is removed and the other's health drops by 1, then it keeps moving the same way. If their healths are equal, both are removed. Return the healths of the robots that are never removed, in the order of their input indices (not by position). Return an empty list if none survive.

Constraints: 1 ≤ n ≤ 5000, 1 ≤ positions[i] ≤ 10⁹ (all distinct), 1 ≤ healths[i] ≤ 10⁹, `directions` has only `'L'` and `'R'`.""", survivedRobotsHealths,
 [[[2, 8, 5], [3, 6, 4], "RLR"], [[1, 4, 6, 10], [7, 3, 9, 9], "RLRL"], [[3, 1], [8, 8], "LR"],
  [[7], [4], "L"], [[1, 9], [5, 5], "RL"], [[1, 2, 3], [1, 1, 5], "RRL"]]
 + [robCase(ri(10, 100), 20, 1000) for _ in range(3)]
 + [[distinct(800, 1, 10**9), arr(800, 1, 10**9), word(800, "LR")], [distinct(1200, 1, 10**5), arr(1200, 1, 50), "R" * 600 + "L" * 600]])

def removeNodes(head):
    st = []
    for v in head:
        while st and st[-1] < v: st.pop()
        st.append(v)
    return st
def removeNodes_b(head):
    return [v for i, v in enumerate(head) if all(w <= v for w in head[i + 1:])]
check(removeNodes, removeNodes_b, lambda: [arr(ri(1, 10), 1, 6)])
P(2487, "removeNodes", [["head", "ListNode"]], "ListNode",
"""Given the head of a linked list, delete every node that has some node with a strictly greater value anywhere after it. Return the head of the resulting list.

Constraints: 1 ≤ number of nodes ≤ 10⁵, 1 ≤ Node.val ≤ 10⁵.""", removeNodes,
 [[[4, 9, 2, 6, 5, 1]], [[2, 2, 2]], [[1, 2, 3]], [[7]], [[9, 7, 5, 3]], [[3, 9, 2, 9]]]
 + [[arr(ri(10, 300), 1, 50)] for _ in range(3)] + [[arr(3000, 1, 10**5)], [list(range(1, 2001))]])

def doubleIt(head):
    out, carry = [], 0
    for v in reversed(head):
        x = 2 * v + carry; out.append(x % 10); carry = x // 10
    if carry: out.append(carry)
    return out[::-1]
def doubleIt_b(head): return [int(c) for c in str(2 * int("".join(map(str, head))))]
check(doubleIt, doubleIt_b, lambda: [[ri(1, 9)] + arr(ri(0, 12), 0, 9)])
P(2816, "doubleIt", [["head", "ListNode"]], "ListNode",
"""A linked list stores a non-negative integer, one decimal digit per node, most significant digit first, with no leading zeros (except the number 0 itself). Return the head of a linked list that stores twice that number in the same format.

Constraints: 1 ≤ number of nodes ≤ 10⁴, 0 ≤ Node.val ≤ 9, the list has no leading zeros except for the number 0.""", doubleIt,
 [[[2, 6, 7]], [[9, 9, 9]], [[0]], [[5]], [[4, 9]], [[1, 0, 0, 0]]]
 + [[[ri(1, 9)] + arr(ri(5, 200), 0, 9)] for _ in range(3)] + [[[ri(1, 9)] + arr(4999, 0, 9)], [[9] * 2000]])

# ======================= greedy / misc =======================

def minDeletion(nums):
    keep = []
    for x in nums:
        if len(keep) % 2 == 0 or keep[-1] != x: keep.append(x)
    return len(nums) - len(keep) + len(keep) % 2
def minDeletion_b(nums):
    n = len(nums); best = n
    for m in range(1 << n):
        a = [nums[i] for i in range(n) if m >> i & 1]
        if len(a) % 2 == 0 and all(a[i] != a[i + 1] for i in range(0, len(a), 2)): best = min(best, n - len(a))
    return best
check(minDeletion, minDeletion_b, lambda: [arr(ri(1, 10), 0, 2)])
P(2216, "minDeletion", [["nums", "number[]"]], "number",
"""An array is *beautiful* if its length is even and `nums[i] != nums[i + 1]` for every even index `i`. The empty array is beautiful. You may delete elements from `nums`; the elements after a deleted one shift left, keeping their order. Return the minimum number of deletions that makes `nums` beautiful.

Constraints: 1 ≤ nums.length ≤ 10⁵, 0 ≤ nums[i] ≤ 10⁵.""", minDeletion,
 [[[3, 3, 4, 6, 8]], [[5, 5, 6, 6, 7, 7]], [[4]], [[7, 7, 7, 7]], [[1, 2, 1, 2]], [[2, 2, 3]]]
 + [[arr(ri(10, 500), 0, 3)] for _ in range(3)] + [[arr(12000, 0, 2)]])

def maximumPossibleSize(nums):
    mx, c = 0, 0
    for x in nums:
        if x >= mx: c += 1; mx = x
    return c
def mps_b(nums):
    best, seen, q = 0, set(), [tuple(nums)]
    while q:
        a = q.pop()
        if a in seen: continue
        seen.add(a)
        if all(a[i] <= a[i + 1] for i in range(len(a) - 1)): best = max(best, len(a))
        for i in range(len(a)):
            for j in range(i + 1, len(a)):
                q.append(a[:i] + (max(a[i:j + 1]),) + a[j + 1:])
    return best
check(maximumPossibleSize, mps_b, lambda: [arr(ri(1, 6), 1, 5)])
P(3523, "maximumPossibleSize", [["nums", "number[]"]], "number",
"""In one operation you pick a contiguous subarray of `nums` and replace the whole subarray by a single element equal to its maximum. You may do any number of operations (possibly none). Return the largest possible length of the array, provided it ends up non-decreasing.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 2·10⁵.""", maximumPossibleSize,
 [[[3, 6, 2, 7, 4, 7]], [[1, 2, 3]], [[5, 1, 1, 1]], [[9]], [[3, 3, 3]], [[2, 1, 2, 1, 2]]]
 + [[arr(ri(10, 500), 1, 50)] for _ in range(3)] + [[arr(4000, 1, 2 * 10**5)]])

def minOperations(nums):
    st, ans = [], 0
    for x in nums:
        while st and st[-1] > x: st.pop()
        if x == 0: continue
        if not st or st[-1] < x: st.append(x); ans += 1
    return ans
def minOperations_b(nums):
    start = tuple(nums); dist = {start: 0}; q = deque([start])
    while q:
        a = q.popleft()
        if not any(a): return dist[a]
        for i in range(len(a)):
            for j in range(i, len(a)):
                m = min(a[i:j + 1])
                b = tuple(0 if i <= t <= j and a[t] == m else a[t] for t in range(len(a)))
                if b not in dist: dist[b] = dist[a] + 1; q.append(b)
check(minOperations, minOperations_b, lambda: [arr(ri(1, 6), 0, 3)])
P(3542, "minOperations", [["nums", "number[]"]], "number",
"""`nums` holds non-negative integers. In one operation you pick a contiguous subarray, find the minimum value in it, and set every element of that subarray equal to that minimum to 0. Return the minimum number of operations needed to make every element 0.

Constraints: 1 ≤ nums.length ≤ 10⁵, 0 ≤ nums[i] ≤ 10⁵.""", minOperations,
 [[[0, 4, 0]], [[2, 1, 3, 1]], [[1, 2, 1, 2, 1, 2]], [[0]], [[5, 5, 5]], [[1, 0, 1]]]
 + [[arr(ri(10, 500), 0, 6)] for _ in range(3)] + [[arr(4000, 0, 10**5)], [list(range(1, 1501)) + list(range(1500, 0, -1))]])

def maxScore(nums):
    ans, mx = 0, 0
    for x in reversed(nums[1:]):
        mx = max(mx, x); ans += mx
    return ans
def maxScore_b(nums):
    n = len(nums); dp = [0] + [-1] * (n - 1)
    for j in range(1, n): dp[j] = max(dp[i] + (j - i) * nums[j] for i in range(j))
    return dp[-1]
check(maxScore, maxScore_b, lambda: [arr(ri(2, 9), 1, 10)])
P(3221, "maxScore", [["nums", "number[]"]], "number",
"""You stand at index 0 of `nums` and want to reach the last index. In one hop you go from index `i` to any index `j > i` and earn `(j - i) * nums[j]`. Return the maximum total score you can earn on the way to the last index.

Constraints: 2 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵.""", maxScore,
 [[[2, 6, 3]], [[3, 4, 1, 7, 6, 2, 5]], [[3, 1]], [[1, 1, 1, 1]], [[9, 1, 1, 2]], [[2, 7, 3, 7, 1]]]
 + [[arr(ri(10, 500), 1, 100)] for _ in range(3)] + [[arr(5000, 1, 10**5)]])

def findMaximumElegance(items, k):
    items = sorted(items, key=lambda x: -x[0]); seen = set(); dup = []; tot = 0
    for p, c in items[:k]:
        tot += p
        if c in seen: dup.append(p)
        else: seen.add(c)
    best = tot + len(seen) ** 2
    for p, c in items[k:]:
        if c in seen or not dup: continue
        tot += p - dup.pop(); seen.add(c)
        best = max(best, tot + len(seen) ** 2)
    return best
def fme_b(items, k):
    return max(sum(p for p, _ in cb) + len({c for _, c in cb}) ** 2 for cb in combinations(items, k))
def eleg(n, pv, cv): return [[ri(1, pv), ri(1, cv)] for _ in range(n)]
check(findMaximumElegance, fme_b, lambda: (lambda n: [eleg(n, 10, 4), ri(1, n)])(ri(1, 8)), 400)
P(2813, "findMaximumElegance", [["items", "number[][]"], ["k", "number"]], "number",
"""Each item is `[profit, category]`. Choose exactly `k` items. The *elegance* of a choice is the sum of its profits plus the square of the number of distinct categories among the chosen items. Return the maximum possible elegance.

Constraints: 1 ≤ items.length ≤ 2000, 1 ≤ k ≤ items.length, 1 ≤ profit ≤ 10⁹, 1 ≤ category ≤ items.length.""", findMaximumElegance,
 [[[[8, 1], [6, 1], [5, 2]], 2], [[[4, 2], [4, 2], [1, 3], [6, 1]], 3], [[[2, 5], [4, 5], [6, 5]], 3],
  [[[7, 1]], 1], [[[10, 1], [9, 1], [1, 2], [1, 3]], 3], [[[4, 1], [4, 2]], 1]]
 + [(lambda n: [eleg(n, 100, n), ri(1, n)])(ri(10, 100)) for _ in range(3)]
 + [[eleg(800, 10**9, 800), 400], [[[ri(1, 10**5), ri(1, 40)] for _ in range(1000)], 300]])

SPF = list(range(10**5 + 1))
for _i in range(2, 317):
    if SPF[_i] == _i:
        for _j in range(_i * _i, 10**5 + 1, _i):
            if SPF[_j] == _j: SPF[_j] = _i
def pscore(x):
    c = 0
    while x > 1:
        p = SPF[x]; c += 1
        while x % p == 0: x //= p
    return c
def maximumScore(nums, k):
    n = len(nums); ps = [pscore(x) for x in nums]
    L, Rr, st = [-1] * n, [n] * n, []
    for i in range(n):
        while st and ps[st[-1]] < ps[i]: Rr[st.pop()] = i
        L[i] = st[-1] if st else -1; st.append(i)
    ans = 1
    for i in sorted(range(n), key=lambda i: -nums[i]):
        t = min(k, (i - L[i]) * (Rr[i] - i))
        ans = ans * pow(nums[i], t, MOD) % MOD; k -= t
        if k == 0: break
    return ans
def maximumScore_b(nums, k):
    ps = [pscore(x) for x in nums]; got = []
    for l in range(len(nums)):
        for r in range(l, len(nums)):
            i = max(range(l, r + 1), key=lambda i: (ps[i], -i)); got.append(nums[i])
    got.sort(reverse=True)
    return reduce(lambda a, b: a * b % MOD, got[:k], 1)
check(maximumScore, maximumScore_b, lambda: (lambda n: [arr(n, 1, 60), ri(1, n * (n + 1) // 2)])(ri(1, 7)), 400)
P(2818, "maximumScore", [["nums", "number[]"], ["k", "number"]], "number",
"""The *prime score* of a positive integer is the number of distinct primes dividing it (the prime score of 1 is 0; of 12 = 2²·3 it is 2). Your score starts at 1. Up to `k` times, choose a non-empty contiguous subarray of `nums` that you have not chosen before; in it, take the element with the highest prime score (on a tie, the one with the smallest index) and multiply your score by it. Return the maximum score you can reach, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ min(nums.length · (nums.length + 1) / 2, 10⁹).""", maximumScore,
 [[[6, 7, 4, 10], 2], [[15, 8, 21, 9, 13], 4], [[1, 1, 1], 6], [[5], 1], [[30, 2, 4], 4], [[2, 3, 5, 7], 10]]
 + [(lambda n: [arr(n, 1, 1000), ri(1, n * (n + 1) // 2)])(ri(10, 200)) for _ in range(3)]
 + [[arr(3000, 1, 10**5), 10**9], [arr(2500, 1, 10**5), 123456]])

# ======================= monotonic stack: ranges =======================

def maximumLengthOfRanges(nums):
    n = len(nums); L, Rr, st = [-1] * n, [n] * n, []
    for i in range(n):
        while st and nums[st[-1]] < nums[i]: Rr[st.pop()] = i
        L[i] = st[-1] if st else -1; st.append(i)
    return [Rr[i] - L[i] - 1 for i in range(n)]
def mlr_b(nums):
    n = len(nums); out = []
    for i in range(n):
        l = i
        while l > 0 and nums[l - 1] < nums[i]: l -= 1
        r = i
        while r < n - 1 and nums[r + 1] < nums[i]: r += 1
        out.append(r - l + 1)
    return out
check(maximumLengthOfRanges, mlr_b, lambda: [distinct(ri(1, 10), 1, 20)])
P(2832, "maximumLengthOfRanges", [["nums", "number[]"]], "number[]",
"""`nums` holds distinct integers. For every index `i`, find the longest contiguous subarray that contains index `i` and whose maximum is `nums[i]`. Return an array `ans` where `ans[i]` is that length.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁵, all values distinct.""", maximumLengthOfRanges,
 [[[2, 7, 6, 3, 9]], [[1, 2, 3, 4, 5]], [[3]], [[5, 4, 3, 2, 1]], [[2, 9, 1, 8]], [[4, 1, 3, 2, 5]]]
 + [[distinct(ri(10, 300), 1, 1000)] for _ in range(3)] + [[distinct(3000, 1, 10**5)]])

def maxSubarrayLength(nums):
    n = len(nums); st = []
    for i in range(n):
        if not st or nums[i] > nums[st[-1]]: st.append(i)
    ans = 0
    for j in range(n - 1, -1, -1):
        while st and nums[st[-1]] > nums[j]: ans = max(ans, j - st.pop() + 1)
    return ans
def msl_b(nums):
    return max([j - i + 1 for i in range(len(nums)) for j in range(i, len(nums)) if nums[i] > nums[j]], default=0)
check(maxSubarrayLength, msl_b, lambda: [arr(ri(1, 10), -5, 5)])
P(2863, "maxSubarrayLength", [["nums", "number[]"]], "number",
"""A contiguous subarray is *semi-decreasing* if its first element is strictly greater than its last element. Return the length of the longest semi-decreasing subarray of `nums`, or 0 if there is none.

Constraints: 1 ≤ nums.length ≤ 10⁵, -10⁹ ≤ nums[i] ≤ 10⁹.""", maxSubarrayLength,
 [[[4, 8, 3, 9, 1, 5]], [[10, 20, 15, 30, 12]], [[1, 2, 3, 4]], [[5]], [[2, 2, 2]], [[3, 1, 4, 1, 5]]]
 + [[arr(ri(10, 500), -50, 50)] for _ in range(3)] + [[arr(1500, -10**9, 10**9)], [list(range(3000)) + [0]]])

def maximumSumOfHeights(maxHeights):
    n = len(maxHeights)
    def side(a):
        out, st, s = [0] * n, [], 0   # st: [height, count]
        for i, h in enumerate(a):
            c = 1
            while st and st[-1][0] >= h:
                ph, pc = st.pop(); s -= ph * pc; c += pc
            st.append([h, c]); s += h * c; out[i] = s
        return out
    lf, rt = side(maxHeights), side(maxHeights[::-1])[::-1]
    return max(lf[i] + rt[i] - maxHeights[i] for i in range(n))
def mosh_b(a):
    n = len(a); best = 0
    for p in range(n):
        s, h = a[p], a[p]
        for i in range(p - 1, -1, -1): h = min(h, a[i]); s += h
        h = a[p]
        for i in range(p + 1, n): h = min(h, a[i]); s += h
        best = max(best, s)
    return best
check(maximumSumOfHeights, mosh_b, lambda: [arr(ri(1, 10), 1, 8)])
TOW = """You will build `n` towers in a row; tower `i` must have an integer height in `[1, maxHeights[i]]`. The heights must form a *mountain*: there is a peak index `p` with heights non-decreasing up to `p` and non-increasing from `p` on. Return the largest possible sum of heights."""
P(2865, "maximumSumOfHeights", [["maxHeights", "number[]"]], "number", TOW + """

Constraints: 1 ≤ n ≤ 1000, 1 ≤ maxHeights[i] ≤ 10⁹.""", mosh_b,
 [[[4, 6, 2, 5, 1]], [[3, 8, 4, 4, 9, 2]], [[2, 9, 2, 9]], [[7]], [[2, 2, 2]], [[1, 5, 1, 5]]]
 + [[arr(ri(10, 200), 1, 10**9)] for _ in range(3)] + [[arr(1000, 1, 10**9)]])
P(2866, "maximumSumOfHeights", [["maxHeights", "number[]"]], "number", TOW + """ An O(n) solution is expected.

Constraints: 1 ≤ n ≤ 10⁵, 1 ≤ maxHeights[i] ≤ 10⁹.""", maximumSumOfHeights,
 [[[4, 6, 2, 5, 1]], [[3, 8, 4, 4, 9, 2]], [[2, 9, 2, 9]], [[7]], [[2, 2, 2]], [[1, 5, 1, 5]]]
 + [[arr(ri(10, 300), 1, 10**9)] for _ in range(3)] + [[arr(1500, 1, 10**9)], [arr(5000, 1, 50)]])

def validSubarraySize(nums, threshold):
    n = len(nums); L, Rr, st = [-1] * n, [n] * n, []
    for i in range(n):
        while st and nums[st[-1]] >= nums[i]: Rr[st.pop()] = i
        L[i] = st[-1] if st else -1; st.append(i)
    best = -1
    for i in range(n):
        w = Rr[i] - L[i] - 1
        if nums[i] * w > threshold: best = max(best, w)
    return best
def vss_b(nums, threshold):
    n = len(nums)
    for k in range(n, 0, -1):
        if any(min(nums[i:i + k]) * k > threshold for i in range(n - k + 1)): return k
    return -1
check(validSubarraySize, vss_b, lambda: [arr(ri(1, 10), 1, 10), ri(1, 40)])
P(2334, "validSubarraySize", [["nums", "number[]"], ["threshold", "number"]], "number",
"""Call a contiguous subarray of length `k` *valid* if every element in it is strictly greater than `threshold / k` (real division). Return the largest `k` for which a valid subarray of length `k` exists, or -1 if there is none.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i], threshold ≤ 10⁹.""", validSubarraySize,
 [[[2, 5, 6, 5, 2], 12], [[9, 7, 8, 7, 10], 9], [[1, 1, 1], 10], [[5], 4], [[5], 5], [[2, 2, 2, 2], 7]]
 + [[arr(ri(10, 500), 1, 100), ri(1, 3000)] for _ in range(3)]
 + [[arr(1500, 1, 10**9), ri(10**9 // 2, 10**9)], [arr(3000, 1, 1000), 10**9]])

def bowlSubarrays(nums):
    st, tot = [], 0
    for x in nums:
        while st and st[-1] < x: st.pop(); tot += 1
        if st: tot += 1
        st.append(x)
    return tot - (len(nums) - 1)
def bowl_b(nums):
    n = len(nums)
    return sum(1 for l in range(n) for r in range(l + 2, n) if min(nums[l], nums[r]) > max(nums[l + 1:r]))
check(bowlSubarrays, bowl_b, lambda: [distinct(ri(1, 10), 1, 20)])
P(3676, "bowlSubarrays", [["nums", "number[]"]], "number",
"""`nums` holds distinct integers. A contiguous subarray `nums[l..r]` is a *bowl* if it has length at least 3 and both ends are larger than everything strictly between them: `min(nums[l], nums[r]) > max(nums[l + 1..r - 1])`. Return the number of bowl subarrays.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ nums[i] ≤ 10⁹, all values distinct.""", bowlSubarrays,
 [[[2, 5, 3, 1, 4]], [[5, 1, 2, 3, 4]], [[1, 2, 3]], [[7]], [[3, 1, 2]], [[9, 1, 8, 2, 7, 3]]]
 + [[distinct(ri(10, 500), 1, 1000)] for _ in range(3)] + [[distinct(2000, 1, 10**9)], [distinct(2500, 1, 10**5)]])

def _pairs(a, b, k):
    # number of (x, y), 0 <= x < a, 0 <= y < b, x + y + 1 <= k
    m = min(a, k)
    if m <= 0: return 0
    t = min(m - 1, k - b); res = 0; start = 0
    if t >= 0: res += (t + 1) * b; start = t + 1
    if start <= m - 1: res += (m - start) * k - (start + m - 1) * (m - start) // 2
    return res
def minMaxSubarraySum(nums, k):
    n = len(nums); tot = 0
    for sgn in (1, -1):
        a = [sgn * x for x in nums]; L, Rr, st = [-1] * n, [n] * n, []
        for i in range(n):
            while st and a[st[-1]] < a[i]: Rr[st.pop()] = i
            L[i] = st[-1] if st else -1; st.append(i)
        tot += sum(nums[i] * _pairs(i - L[i], Rr[i] - i, k) for i in range(n))
    return tot
def mmss_b(nums, k):
    n = len(nums)
    return sum(max(nums[l:r + 1]) + min(nums[l:r + 1]) for l in range(n) for r in range(l, min(n, l + k)))
check(minMaxSubarraySum, mmss_b, lambda: (lambda n: [arr(n, -5, 5), ri(1, n)])(ri(1, 10)), 400)
P(3430, "minMaxSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""For every non-empty contiguous subarray of `nums` with at most `k` elements, add its maximum and its minimum to a running total. Return the total.

Constraints: 1 ≤ nums.length ≤ 10⁵, 1 ≤ k ≤ nums.length, -10⁶ ≤ nums[i] ≤ 10⁶.""", minMaxSubarraySum,
 [[[2, 4, 1], 2], [[2, -1, 3], 3], [[4, 4], 1], [[-7], 1], [[2, 2, 2], 3], [[3, 1, 2], 3]]
 + [(lambda n: [arr(n, -100, 100), ri(1, n)])(ri(10, 400)) for _ in range(3)]
 + [[arr(3000, -10**6, 10**6), 1500], [arr(5000, 0, 9), 4999]])

def seePeople(heights):
    m, n = len(heights), len(heights[0]); ans = [[0] * n for _ in range(m)]
    def run(cells):
        st = []
        for r, c in reversed(cells):
            h = heights[r][c]; cnt = 0
            while st and st[-1] < h: st.pop(); cnt += 1
            if st: cnt += 1
            while st and st[-1] == h: st.pop()
            st.append(h); ans[r][c] += cnt
    for r in range(m): run([(r, c) for c in range(n)])
    for c in range(n): run([(r, c) for r in range(m)])
    return ans
def seePeople_b(heights):
    m, n = len(heights), len(heights[0]); ans = [[0] * n for _ in range(m)]
    for r in range(m):
        for c in range(n):
            h = heights[r][c]
            for c2 in range(c + 1, n):
                if all(x < min(h, heights[r][c2]) for x in heights[r][c + 1:c2]): ans[r][c] += 1
            for r2 in range(r + 1, m):
                if all(heights[t][c] < min(h, heights[r2][c]) for t in range(r + 1, r2)): ans[r][c] += 1
    return ans
check(seePeople, seePeople_b, lambda: [grid(ri(1, 5), ri(1, 5), 1, 4)])
P(2282, "seePeople", [["heights", "number[][]"]], "number[][]",
"""`heights[r][c]` is the height of the person standing at cell `(r, c)` of a grid. The person at `(r1, c1)` can see the person at `(r2, c2)` when the second one is in the same row to the right (`r1 == r2`, `c1 < c2`) or in the same column below (`c1 == c2`, `r1 < r2`), and every person strictly between them is shorter than both of them. Return a grid `ans` of the same shape where `ans[r][c]` is how many people the person at `(r, c)` can see.

Constraints: 1 ≤ rows, cols ≤ 100, 1 ≤ heights[r][c] ≤ 10⁵.""", seePeople,
 [[[[3, 1, 4, 2, 5]]], [[[5, 1], [3, 1], [4, 1]]], [[[2, 2, 2], [2, 2, 2]]], [[[7]]], [[[1], [2], [3]]], [[[4, 2, 3, 1, 4]]]]
 + [[grid(ri(2, 15), ri(2, 15), 1, 6)] for _ in range(3)] + [[grid(60, 60, 1, 30)], [[[ri(1, 10**5) for _ in range(100)] for _ in range(10)]]])

def visibleMountains(peaks):
    iv = sorted(((x - y, x + y) for x, y in peaks), key=lambda t: (t[0], -t[1]))
    cnt, mx = 0, -10**18
    for i, (l, r) in enumerate(iv):
        if r > mx:
            mx = r
            if not (i + 1 < len(iv) and iv[i + 1] == (l, r)): cnt += 1
    return cnt
def vm_b(peaks):
    iv = [(x - y, x + y) for x, y in peaks]
    return sum(1 for i, (l, r) in enumerate(iv) if not any(j != i and a <= l and r <= b for j, (a, b) in enumerate(iv)))
check(visibleMountains, vm_b, lambda: [[[ri(1, 8), ri(1, 4)] for _ in range(ri(1, 8))]], 400)
P(2345, "visibleMountains", [["peaks", "number[][]"]], "number",
"""Each `peaks[i] = [x, y]` describes a mountain: a right isosceles triangle with its base on the x-axis and its right angle at the peak `(x, y)`, so its sides have slopes 1 and -1. A mountain is *visible* if its peak does not lie inside or on the border of another mountain. Two identical mountains hide each other. Return the number of visible mountains.

Constraints: 1 ≤ peaks.length ≤ 10⁵, 1 ≤ x, y ≤ 10⁵.""", visibleMountains,
 [[[[3, 2], [8, 2], [7, 4]]], [[[2, 2], [2, 2]]], [[[1, 1], [4, 1], [7, 1]]], [[[5, 5]]], [[[3, 3], [3, 1], [3, 5]]], [[[2, 4], [6, 4], [4, 1]]]]
 + [[[[ri(1, 50), ri(1, 20)] for _ in range(ri(10, 200))]] for _ in range(3)]
 + [[[[ri(1, 10**5), ri(1, 10**5)] for _ in range(1000)]], [[[ri(1, 3000), ri(1, 30)] for _ in range(1500)]]])

# ======================= design =======================

def textEditor(ops, texts, ks):
    L, Rt, out = [], [], []
    for op, t, k in zip(ops, texts, ks):
        if op == "TextEditor": L, Rt = [], []; out.append("")
        elif op == "addText": L.extend(t); out.append("")
        elif op == "deleteText":
            d = min(k, len(L)); del L[len(L) - d:]; out.append(str(d))
        elif op == "cursorLeft":
            for _ in range(min(k, len(L))): Rt.append(L.pop())
            out.append("".join(L[-10:]))
        else:
            for _ in range(min(k, len(Rt))): L.append(Rt.pop())
            out.append("".join(L[-10:]))
    return out
def textEditor_b(ops, texts, ks):
    s, cur, out = "", 0, []
    for op, t, k in zip(ops, texts, ks):
        if op == "TextEditor": s, cur = "", 0; out.append("")
        elif op == "addText": s = s[:cur] + t + s[cur:]; cur += len(t); out.append("")
        elif op == "deleteText":
            d = min(k, cur); s = s[:cur - d] + s[cur:]; cur -= d; out.append(str(d))
        else:
            cur = max(0, cur - k) if op == "cursorLeft" else min(len(s), cur + k)
            out.append(s[max(0, cur - 10):cur])
    return out
def teCase(m, kmax=8, tl=5):
    ops, texts, ks = ["TextEditor"], [""], [0]
    for _ in range(m - 1):
        op = R.choice(["addText", "addText", "deleteText", "cursorLeft", "cursorRight"]); ops.append(op)
        if op == "addText": texts.append(word(ri(1, tl), "abcdefgh")); ks.append(0)
        else: texts.append(""); ks.append(ri(1, kmax))
    return [ops, texts, ks]
check(textEditor, textEditor_b, lambda: teCase(ri(1, 15), 15, 6))
P(2296, "textEditor", [["ops", "string[]"], ["texts", "string[]"], ["ks", "number[]"]], "string[]",
"""Simulate a text editor with a cursor. The cursor always sits between two characters (or at either end) and never leaves the text. Operation `ops[i]` uses `texts[i]` or `ks[i]`:

- `"TextEditor"`: start with empty text (always the first operation). Output `""`.
- `"addText"`: insert `texts[i]` at the cursor; the cursor ends up right after the inserted text. Output `""`.
- `"deleteText"`: delete up to `ks[i]` characters to the left of the cursor. Output the number actually deleted, written as a decimal string (e.g. `"3"`).
- `"cursorLeft"` / `"cursorRight"`: move the cursor up to `ks[i]` positions left / right. Output the last `min(10, L)` characters to the left of the cursor, where `L` is how many characters are to its left.

Unused entries of `texts` are `""` and unused entries of `ks` are 0. Return the outputs of all operations in order.

Constraints: 1 ≤ ops.length ≤ 3000, 1 ≤ texts[i].length ≤ 40 for `addText`, `texts` has lowercase letters, 1 ≤ ks[i] ≤ 100 for the other operations.""", textEditor,
 [[["TextEditor", "addText", "deleteText", "addText", "cursorRight", "cursorLeft", "deleteText", "cursorLeft", "cursorRight"],
   ["", "notebook", "", "keeping", "", "", "", "", ""], [0, 0, 4, 0, 3, 8, 10, 2, 6]],
  [["TextEditor", "deleteText", "cursorLeft", "cursorRight"], ["", "", "", ""], [0, 5, 1, 1]],
  [["TextEditor", "addText", "cursorLeft", "addText", "cursorRight"], ["", "abcdefghijkl", "", "xy", ""], [0, 0, 6, 0, 100]]]
 + [teCase(ri(10, 60)) for _ in range(4)] + [teCase(500, 100, 40)])

dump(__file__)

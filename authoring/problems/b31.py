from pk import *
from itertools import product
from collections import deque

# ---------------- 3980 Minimum Operations to Transform Binary String ----------------
def binops(s1, s2):
    n = len(s1)
    base = sum(int(b) - int(a) for a, b in zip(s1, s2))
    pairs = 0; covered = -1                       # covered: last index covered by a chosen pair
    for i in range(n):
        if s1[i] == "1" and s2[i] == "0" and covered < i:
            if i + 1 < n: pairs += 1; covered = i + 1
            elif n >= 2: pairs += 1; covered = i
            else: return -1
    return base + 3 * pairs
def binops_b(s1, s2):
    n = len(s1); dist = {s1: 0}; q = deque([s1])
    while q:
        s = q.popleft()
        if s == s2: return dist[s]
        nxt = []
        for i in range(n):
            if s[i] == "0": nxt.append(s[:i] + "1" + s[i + 1:])
            if i + 1 < n and s[i] == s[i + 1] == "1": nxt.append(s[:i] + "00" + s[i + 2:])
        for t in nxt:
            if t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return -1
check(binops, binops_b, lambda: (lambda n: [word(n, "01"), word(n, "01")])(ri(1, 8)), 400)
P(3980, "minOperations", [["s1", "string"], ["s2", "string"]], "number",
"""`s1` and `s2` are binary strings of the same length. You may repeatedly apply either operation to `s1`:

- change a single `'0'` into `'1'`;
- choose two adjacent positions that are both `'1'` and change them both to `'0'`.

Return the minimum number of operations that make `s1` equal to `s2`, or −1 if this is impossible.

Constraints: 1 ≤ s1.length = s2.length ≤ 10⁴, both strings consist of '0' and '1'.""", binops,
 [["11", "00"], ["01", "10"], ["1", "0"], ["0", "1"], ["1", "1"], ["101", "010"], ["1111", "0000"], ["10", "00"]] +
 [(lambda n: [word(n, "01"), word(n, "01")])(ri(10, 60)) for _ in range(4)] +
 [(lambda n: [word(n, "01"), word(n, "01")])(10000), ["1" * 5000, "0" * 5000]])

# ---------------- 3981 Number of Ways to Form Target From Two Words ----------------
def ways2(word1, word2, target):
    n, m = len(word1), len(word2)
    dp = [[0] * (m + 1) for _ in range(n + 1)]; dp[0][0] = 1   # dp[i][j]: next word1 index >= i, word2 >= j
    for ch in target:
        nw = [[0] * (m + 1) for _ in range(n + 1)]
        # take from word1: nw[p+1][j] += sum_{i<=p} dp[i][j]
        for j in range(m + 1):
            s = 0
            for p in range(n):
                s += dp[p][j]
                if word1[p] == ch and s: nw[p + 1][j] += s
        for i in range(n + 1):
            row = dp[i]; out = nw[i]; s = 0
            for q in range(m):
                s += row[q]
                if word2[q] == ch and s: out[q + 1] += s
        dp = [[x % MOD for x in r] for r in nw]
    return sum(dp[i][j] for i in range(1, n + 1) for j in range(1, m + 1)) % MOD
def ways2_b(word1, word2, target):
    opts = [[(0, p) for p in range(len(word1)) if word1[p] == c] + [(1, q) for q in range(len(word2)) if word2[q] == c] for c in target]
    cnt = 0
    for ch in product(*opts):
        a = [p for w, p in ch if w == 0]; b = [p for w, p in ch if w == 1]
        if a and b and all(x < y for x, y in zip(a, a[1:])) and all(x < y for x, y in zip(b, b[1:])): cnt += 1
    return cnt % MOD
check(ways2, ways2_b, lambda: [word(ri(1, 5), "ab"), word(ri(1, 5), "ab"), word(ri(1, 5), "ab")], 300)
P(3981, "countWays", [["word1", "string"], ["word2", "string"], ["target", "string"]], "number",
"""Build `target` one character at a time. Each character of `target` must be taken from a position of `word1` or of `word2` holding that same character. The positions taken from `word1` must strictly increase in the order they are used, and so must the positions taken from `word2`. At least one character must come from each word.

Two ways are different if some position of `target` is taken from a different word or a different index. Return the number of ways modulo 10⁹ + 7.

Constraints: 1 ≤ word1.length, word2.length, target.length ≤ 40, all strings consist of lowercase English letters.""", ways2,
 [["abc", "bac", "abc"], ["cd", "cd", "ccd"], ["xy", "xy", "xyxy"], ["ab", "cde", "ace"], ["a", "a", "a"], ["a", "b", "ab"], ["ab", "ab", "abc"]] +
 [[word(ri(5, 15), "ab"), word(ri(5, 15), "ab"), word(ri(3, 10), "ab")] for _ in range(3)] +
 [["a" * 40, "a" * 40, "a" * 40], [word(40, "ab"), word(40, "ab"), word(40, "ab")], [word(40, "abc"), word(40, "abc"), word(25, "abc")]])

dump(__file__)

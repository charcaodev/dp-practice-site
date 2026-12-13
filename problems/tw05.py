from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

def nxt_perm(a):
    """in-place next permutation; returns False if a was the last one"""
    i = len(a) - 2
    while i >= 0 and a[i] >= a[i + 1]: i -= 1
    if i < 0: return False
    j = len(a) - 1
    while a[j] <= a[i]: j -= 1
    a[i], a[j] = a[j], a[i]
    a[i + 1:] = reversed(a[i + 1:])
    return True

# ---------------- 1616 Split Two Strings to Make Palindrome ----------------
def checkPalindromeFormation(a, b):
    def pal(s, i, j):
        t = s[i:j + 1]; return t == t[::-1]
    def go(x, y):
        i, j = 0, len(x) - 1
        while i < j and x[i] == y[j]: i += 1; j -= 1
        return pal(x, i, j) or pal(y, i, j)
    return go(a, b) or go(b, a)
def cpf_b(a, b):
    for i in range(len(a) + 1):
        for s in (a[:i] + b[i:], b[:i] + a[i:]):
            if s == s[::-1]: return True
    return False
def cpfCase(n, abc="ab"):
    if R.random() < .5: return [word(n, abc), word(n, abc)]
    h = word(n // 2, abc); p = h + (R.choice(abc) if n % 2 else "") + h[::-1]
    i = ri(0, n); a = p[:i] + word(n - i, abc); b = word(i, abc) + p[i:]
    return [a, b] if R.random() < .5 else [b, a]
check(checkPalindromeFormation, cpf_b, lambda: cpfCase(ri(1, 10)), 400)
P(1616, "checkPalindromeFormation", [["a", "string"], ["b", "string"]], "boolean",
"""You are given two strings `a` and `b` of the same length. Pick one index `i` and cut both strings there: `a = aPre + aSuf` and `b = bPre + bSuf`, where `aPre` and `bPre` both have length `i` (either part may be empty).

Return `true` if `aPre + bSuf` or `bPre + aSuf` is a palindrome for some choice of `i`, otherwise `false`.

Constraints: 1 ≤ a.length = b.length ≤ 5000, both strings consist of lowercase English letters.""", checkPalindromeFormation,
 [["xy", "zx"], ["abdef", "fecab"], ["ulacfd", "jizalu"], ["a", "b"], ["ab", "cd"], ["abba", "abba"]]
 + [cpfCase(ri(2, 40), "abc") for _ in range(4)] + [cpfCase(5000, "ab"), cpfCase(4999, "abc"), [word(4000, AZ), word(4000, AZ)]])

# ---------------- 1634 Add Two Polynomials Represented as Linked Lists ----------------
def addPoly(poly1, poly2):
    i = j = 0; out = []
    while i < len(poly1) or j < len(poly2):
        if j == len(poly2) or (i < len(poly1) and poly1[i][1] > poly2[j][1]): out.append(poly1[i]); i += 1
        elif i == len(poly1) or poly2[j][1] > poly1[i][1]: out.append(poly2[j]); j += 1
        else:
            c = poly1[i][0] + poly2[j][0]
            if c: out.append([c, poly1[i][1]])
            i += 1; j += 1
    return out
def addPoly_b(p1, p2):
    d = defaultdict(int)
    for c, e in p1 + p2: d[e] += c
    return [[d[e], e] for e in sorted(d, reverse=True) if d[e]]
def polyGen(n, emax, cmax):
    es = sorted(R.sample(range(emax + 1), min(n, emax + 1)), reverse=True)
    return [[R.choice([-1, 1]) * ri(1, cmax), e] for e in es]
check(addPoly, addPoly_b, lambda: [polyGen(ri(0, 5), 6, 3), polyGen(ri(0, 5), 6, 3)], 400)
P(1634, "addPoly", [["poly1", "number[][]"], ["poly2", "number[][]"]], "number[][]",
"""A polynomial is given as a list of terms `[coefficient, power]` (originally the nodes of a linked list). The powers are in strictly decreasing order and no coefficient is 0. The empty list is the zero polynomial.

Return the sum of the two polynomials in the same form: powers strictly decreasing, and every term whose coefficient becomes 0 left out.

Constraints: 0 ≤ poly1.length, poly2.length ≤ 400, -10⁹ ≤ coefficient ≤ 10⁹, coefficient ≠ 0, 0 ≤ power ≤ 10⁹.""", addPoly,
 [[[[1, 1]], [[1, 0]]], [[[2, 2], [4, 1], [3, 0]], [[3, 2], [-4, 1], [-1, 0]]], [[[1, 2]], [[-1, 2]]],
  [[], []], [[], [[5, 3], [-2, 0]]], [[[7, 0]], []]]
 + [[polyGen(ri(1, 30), 40, 5), polyGen(ri(1, 30), 40, 5)] for _ in range(3)]
 + [(lambda p: [p, [[-c if R.random() < .5 else ri(1, 10**9), e] for c, e in p]])(polyGen(300, 10**9, 10**9))]
 + [[polyGen(400, 1000, 100), polyGen(400, 1000, 100)]])

# ---------------- 1652 Defuse the Bomb ----------------
def decrypt(code, k):
    n = len(code)
    if k == 0: return [0] * n
    lo, hi = (1, k) if k > 0 else (n + k, n - 1)
    s = sum(code[j % n] for j in range(lo, hi + 1)); out = []
    for i in range(n):
        out.append(s)
        s -= code[(i + lo) % n]; s += code[(i + hi + 1) % n]
    return out
def decrypt_b(code, k):
    n = len(code)
    if k > 0: return [sum(code[(i + j) % n] for j in range(1, k + 1)) for i in range(n)]
    if k < 0: return [sum(code[(i - j) % n] for j in range(1, -k + 1)) for i in range(n)]
    return [0] * n
check(decrypt, decrypt_b, lambda: (lambda n: [arr(n, 1, 9), ri(-(n - 1), n - 1)])(ri(1, 9)), 400)
P(1652, "decrypt", [["code", "number[]"], ["k", "number"]], "number[]",
"""A circular array `code` (the element after the last is the first) is decrypted by replacing every element at the same time:

- if `k > 0`, element `i` becomes the sum of the `k` elements that follow it;
- if `k < 0`, element `i` becomes the sum of the `|k|` elements that come before it;
- if `k = 0`, every element becomes 0.

Return the decrypted array.

Constraints: 1 ≤ code.length ≤ 1000, 1 ≤ code[i] ≤ 100, -(code.length - 1) ≤ k ≤ code.length - 1.""", decrypt,
 [[[5, 7, 1, 4], 3], [[1, 2, 3, 4], 0], [[2, 4, 9, 3], -2], [[8], 0], [[1, 2], 1], [[1, 2], -1]]
 + [(lambda n: [arr(n, 1, 100), ri(-(n - 1), n - 1)])(ri(2, 60)) for _ in range(3)]
 + [[arr(1000, 1, 100), 500], [arr(1000, 1, 100), -999]])

# ---------------- 1679 Max Number of K-Sum Pairs ----------------
def maxOperations(nums, k):
    c = Counter(nums); t = 0
    for x in c:
        y = k - x
        if x < y: t += min(c[x], c.get(y, 0))
        elif x == y: t += c[x] // 2
    return t
def maxOps_b(nums, k):
    @lru_cache(None)
    def go(rest):
        if len(rest) < 2: return 0
        best = go(rest[1:])
        for j in range(1, len(rest)):
            if rest[0] + rest[j] == k: best = max(best, 1 + go(rest[1:j] + rest[j + 1:]))
        return best
    return go(tuple(nums))
check(maxOperations, maxOps_b, lambda: [arr(ri(1, 9), 1, 6), ri(2, 10)], 300)
P(1679, "maxOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you remove two elements of `nums` whose sum is exactly `k`. Return the largest number of operations you can perform.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", maxOperations,
 [[[1, 2, 3, 4], 5], [[3, 1, 3, 4, 3], 6], [[2, 2, 2, 2, 2], 4], [[5], 10], [[1, 1], 3], [[10**9, 1], 10**9]]
 + [[arr(ri(5, 50), 1, 10), ri(2, 20)] for _ in range(3)]
 + [[arr(3000, 1, 1000), 1001], [arr(1500, 1, 10**9), 10**9]])

# ---------------- 1695 Maximum Erasure Value ----------------
def maximumUniqueSubarray(nums):
    seen = set(); l = s = best = 0
    for x in nums:
        while x in seen: seen.remove(nums[l]); s -= nums[l]; l += 1
        seen.add(x); s += x; best = max(best, s)
    return best
def mus_b(nums):
    n = len(nums)
    return max(sum(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1) if len(set(nums[i:j])) == j - i)
check(maximumUniqueSubarray, mus_b, lambda: [arr(ri(1, 10), 1, 6)], 300)
P(1695, "maximumUniqueSubarray", [["nums", "number[]"]], "number",
"""Choose one contiguous subarray of `nums` whose elements are all distinct, and score the sum of its elements. Return the largest score you can get.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁴.""", maximumUniqueSubarray,
 [[[4, 2, 4, 5, 6]], [[5, 2, 1, 2, 5, 2, 1, 2, 5]], [[7]], [[3, 3, 3]], [[1, 2, 3, 4, 5]]]
 + [[arr(ri(5, 60), 1, 15)] for _ in range(3)]
 + [[arr(3000, 1, 10000)], [arr(3000, 1, 50)]])

# ---------------- 1721 Swapping Nodes in a Linked List ----------------
def swapNodes(head, k):
    a = head[:]; a[k - 1], a[-k] = a[-k], a[k - 1]
    return a
def swapNodes_b(head, k):
    h = lnode(head); n = len(head)
    p = h
    for _ in range(k - 1): p = p.next
    q = h
    for _ in range(n - k): q = q.next
    p.val, q.val = q.val, p.val
    return llist(h)
check(swapNodes, swapNodes_b, lambda: (lambda n: [arr(n, 0, 9), ri(1, n)])(ri(1, 9)))
P(1721, "swapNodes", [["head", "ListNode"], ["k", "number"]], "ListNode",
"""Given the head of a linked list and an integer `k` (counted from 1), swap the values of the `k`-th node from the start and the `k`-th node from the end. Return the head of the list.

Constraints: 1 ≤ k ≤ number of nodes ≤ 2000, 0 ≤ Node.val ≤ 100.""", swapNodes,
 [[[1, 2, 3, 4, 5], 2], [[7, 9, 6, 6, 7, 8, 3, 0, 9, 5], 5], [[1], 1], [[1, 2], 1], [[1, 2, 3], 2], [[4, 5, 6], 3]]
 + [(lambda n: [arr(n, 0, 100), ri(1, n)])(ri(2, 40)) for _ in range(3)] + [[arr(2000, 0, 100), 1], [arr(1500, 0, 100), 777]])

# ---------------- 1750 Minimum Length of String After Deleting Similar Ends ----------------
def minimumLength(s):
    i, j = 0, len(s) - 1
    while i < j and s[i] == s[j]:
        c = s[i]
        while i <= j and s[i] == c: i += 1
        while j >= i and s[j] == c: j -= 1
    return j - i + 1
def minLen_b(s):
    best = len(s); seen = {s}; q = [s]
    while q:
        t = q.pop(); best = min(best, len(t))
        n = len(t)
        for p in range(1, n):
            if len(set(t[:p])) > 1: break
            for q2 in range(1, n - p + 1):
                if len(set(t[n - q2:])) > 1: break
                if t[0] == t[-1]:
                    u = t[p:n - q2]
                    if u not in seen: seen.add(u); q.append(u)
    return best
check(minimumLength, minLen_b, lambda: [word(ri(1, 10), "abc")], 400)
P(1750, "minimumLength", [["s", "string"]], "number",
"""You are given a string `s` made of `'a'`, `'b'` and `'c'`. You may repeat this operation any number of times:

- pick a non-empty prefix whose characters are all equal, and a non-empty suffix whose characters are all equal;
- the prefix and the suffix must not overlap, and they must consist of the same character;
- delete both.

Return the smallest length `s` can be reduced to.

Constraints: 1 ≤ s.length ≤ 10⁵, s consists only of 'a', 'b' and 'c'.""", minimumLength,
 [["ca"], ["cabaabac"], ["aabccabba"], ["a"], ["aa"], ["aba"], ["abbbbba"]]
 + [[word(ri(5, 40), R.choice(["ab", "abc"]))] for _ in range(2)]
 + [(lambda h: [h + R.choice("abc") * ri(0, 3) + h[::-1]])(word(20, "abc"))]
 + [(lambda h: [h + "b" + h[::-1]])("".join(R.choice("abc") * ri(1, 5) for _ in range(5000)))],
 )

# ---------------- 1754 Largest Merge Of Two Strings ----------------
def largestMerge(word1, word2):
    i = j = 0; out = []
    while i < len(word1) or j < len(word2):
        if word1[i:] > word2[j:]: out.append(word1[i]); i += 1
        else: out.append(word2[j]); j += 1
    return "".join(out)
def lm_b(a, b):
    @lru_cache(None)
    def go(i, j):
        if i == len(a): return b[j:]
        if j == len(b): return a[i:]
        return max(a[i] + go(i + 1, j), b[j] + go(i, j + 1))
    return go(0, 0)
check(largestMerge, lm_b, lambda: [word(ri(1, 7), "ab"), word(ri(1, 7), "abc")], 400)
P(1754, "largestMerge", [["word1", "string"], ["word2", "string"]], "string",
"""Build a string `merge` starting from an empty string. While `word1` or `word2` is not empty, remove the first character of either one (your choice, as long as it is non-empty) and append it to `merge`. Return the lexicographically largest `merge` you can build.

Constraints: 1 ≤ word1.length, word2.length ≤ 1500, both consist of lowercase English letters.""", largestMerge,
 [["cabaa", "bcaaa"], ["abcabc", "abdcaba"], ["a", "a"], ["z", "abc"], ["ba", "bab"], ["aaaa", "aaab"]]
 + [[word(ri(3, 30), "ab"), word(ri(3, 30), "ab")] for _ in range(3)]
 + [[word(1500, "ab"), word(1500, "ab")], ["ab" * 750, "aba" * 500]])

# ---------------- 1763 Longest Nice Substring ----------------
def longestNiceSubstring(s):
    if len(s) < 2: return ""
    st = set(s)
    for i, c in enumerate(s):
        if c.swapcase() not in st:
            a = longestNiceSubstring(s[:i]); b = longestNiceSubstring(s[i + 1:])
            return a if len(a) >= len(b) else b
    return s
def lns_b(s):
    n = len(s)
    for L in range(n, 1, -1):
        for i in range(n - L + 1):
            t = s[i:i + L]
            if all(c.swapcase() in t for c in t): return t
    return ""
check(longestNiceSubstring, lns_b, lambda: [word(ri(1, 12), "aAbBc")], 400)
P(1763, "longestNiceSubstring", [["s", "string"]], "string",
"""A string is *nice* if every letter that appears in it appears both in lowercase and in uppercase. For example `"aAbB"` is nice, but `"aAb"` is not.

Return the longest substring of `s` that is nice. If several have the greatest length, return the one that starts earliest. If there is none, return the empty string.

Constraints: 1 ≤ s.length ≤ 100, s consists of uppercase and lowercase English letters.""", longestNiceSubstring,
 [["YazaAay"], ["Bb"], ["c"], ["abAB"], ["aAbBxcC"], ["dDzeE"]]
 + [[word(ri(10, 40), "aAbBcCd")] for _ in range(3)] + [[word(100, "aAbBcCdDeE")], [word(100, "aAbBcCDEfF")]])

# ---------------- 1764 Form Array by Concatenating Subarrays of Another Array ----------------
def canChoose(groups, nums):
    i = 0
    for g in groups:
        L = len(g)
        while i + L <= len(nums) and nums[i:i + L] != g: i += 1
        if i + L > len(nums): return False
        i += L
    return True
def cc_b(groups, nums):
    def go(gi, i):
        if gi == len(groups): return True
        g = groups[gi]
        return any(nums[j:j + len(g)] == g and go(gi + 1, j + len(g)) for j in range(i, len(nums) - len(g) + 1))
    return go(0, 0)
def ccCase(n, m, lo, hi):
    nums = arr(n, lo, hi); groups = []
    for _ in range(m):
        if R.random() < .7:
            i = ri(0, n - 1); groups.append(nums[i:i + ri(1, 3)])
        else: groups.append(arr(ri(1, 3), lo, hi))
    return [groups, nums]
check(canChoose, cc_b, lambda: ccCase(ri(1, 10), ri(1, 3), 1, 2), 400)
P(1764, "canChoose", [["groups", "number[][]"], ["nums", "number[]"]], "boolean",
"""You are given `groups` (a list of integer arrays) and an array `nums`. Decide whether you can pick `groups.length` disjoint subarrays of `nums` such that the `i`-th picked subarray is exactly equal to `groups[i]`, and the subarray for `groups[i]` lies entirely before the one for `groups[i + 1]`. Return `true` if you can.

Constraints: 1 ≤ groups.length ≤ 300, 1 ≤ groups[i].length, nums.length ≤ 1000, total length of all groups ≤ 1000, -10⁷ ≤ values ≤ 10⁷.""", canChoose,
 [[[[1, -1, -1], [3, -2, 0]], [1, -1, 0, 1, -1, -1, 3, -2, 0]], [[[10, -2], [1, 2, 3, 4]], [1, 2, 3, 4, 10, -2]],
  [[[1, 2, 3], [3, 4]], [7, 7, 1, 2, 3, 4, 7, 7]], [[[5]], [5]], [[[5], [5]], [5]], [[[1, 1]], [1, 2, 1]]]
 + [ccCase(ri(10, 50), ri(1, 6), 1, 3) for _ in range(3)]
 + [[[[1] * 499 + [2]] * 2, [1] * 1000], [[[1] * 9 + [2]] * 50 + [[1, 1]], ([1] * 9 + [2]) * 50 + [1, 1] + [1] * 480],
    [[[-10**7, 10**7]] * 300, [-10**7, 10**7] * 300 + [5] * 400]])

# ---------------- 1768 Merge Strings Alternately ----------------
def mergeAlternately(word1, word2):
    out = []
    for i in range(max(len(word1), len(word2))):
        if i < len(word1): out.append(word1[i])
        if i < len(word2): out.append(word2[i])
    return "".join(out)
P(1768, "mergeAlternately", [["word1", "string"], ["word2", "string"]], "string",
"""Merge two strings by taking characters alternately, starting with `word1`. When one string runs out, append the rest of the other one. Return the merged string.

Constraints: 1 ≤ word1.length, word2.length ≤ 100, both consist of lowercase English letters.""", mergeAlternately,
 [["abc", "pqr"], ["ab", "pqrs"], ["abcd", "pq"], ["a", "b"], ["x", "yyyy"], ["zzzz", "y"]]
 + [[word(ri(1, 100), AZ), word(ri(1, 100), AZ)] for _ in range(3)] + [[word(100, AZ), word(100, AZ)]])

# ---------------- 1793 Maximum Score of a Good Subarray ----------------
def maximumScore(nums, k):
    n = len(nums); i = j = k; m = nums[k]; best = m
    while i > 0 or j < n - 1:
        if i == 0 or (j < n - 1 and nums[j + 1] > nums[i - 1]): j += 1; m = min(m, nums[j])
        else: i -= 1; m = min(m, nums[i])
        best = max(best, m * (j - i + 1))
    return best
def ms_b(nums, k):
    n = len(nums)
    return max(min(nums[i:j + 1]) * (j - i + 1) for i in range(k + 1) for j in range(k, n))
check(maximumScore, ms_b, lambda: (lambda n: [arr(n, 1, 8), ri(0, n - 1)])(ri(1, 10)), 400)
P(1793, "maximumScore", [["nums", "number[]"], ["k", "number"]], "number",
"""The score of a subarray `nums[i..j]` is `min(nums[i..j]) * (j - i + 1)`. A subarray is *good* if `i ≤ k ≤ j`. Return the largest score of a good subarray.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 2·10⁴, 0 ≤ k < nums.length.""", maximumScore,
 [[[1, 4, 3, 7, 4, 5], 3], [[5, 5, 4, 5, 4, 1, 1, 1], 0], [[6], 0], [[1, 100], 0], [[2, 2, 2, 2], 2], [[9, 1, 9], 0]]
 + [(lambda n: [arr(n, 1, 30), ri(0, n - 1)])(ri(5, 60)) for _ in range(3)]
 + [[arr(3000, 1, 20000), 1499], [sorted(arr(2500, 1, 20000)), 0]])

# ---------------- 1813 Sentence Similarity III ----------------
def areSentencesSimilar(sentence1, sentence2):
    a, b = sentence1.split(), sentence2.split()
    if len(a) > len(b): a, b = b, a
    i = 0
    while i < len(a) and a[i] == b[i]: i += 1
    j = 0
    while j < len(a) - i and a[-1 - j] == b[-1 - j]: j += 1
    return i + j == len(a)
def ass_b(s1, s2):
    a, b = s1.split(), s2.split()
    if len(a) > len(b): a, b = b, a
    d = len(b) - len(a)
    return any(b[:i] + b[i + d:] == a for i in range(len(a) + 1))
WS = ["a", "b", "Ab", "of"]
def assCase(n1, n2):
    a = [R.choice(WS) for _ in range(n1)]
    if R.random() < .6:
        i = ri(0, n1); b = a[:i] + [R.choice(WS) for _ in range(n2)] + a[i:]
    else: b = [R.choice(WS) for _ in range(max(1, n2))]
    if R.random() < .5: a, b = b, a
    return [" ".join(a), " ".join(b)]
check(areSentencesSimilar, ass_b, lambda: assCase(ri(1, 5), ri(0, 4)), 400)
P(1813, "areSentencesSimilar", [["sentence1", "string"], ["sentence2", "string"]], "boolean",
"""A sentence is a list of words separated by single spaces, with no leading or trailing spaces; words consist of English letters. Two sentences are *similar* if one of them can be turned into the other by inserting one (possibly empty) sentence somewhere in it, between words or at either end, with spaces around it as needed. Words are compared exactly (case matters).

Return `true` if `sentence1` and `sentence2` are similar.

Constraints: 1 ≤ sentence1.length, sentence2.length ≤ 3000, each sentence has at least one word.""", areSentencesSimilar,
 [["My name is Haley", "My Haley"], ["of", "A lot of words"], ["Eating right now", "Eating"],
  ["Luky", "Lucccky"], ["a b", "a a b"], ["c h p Ny", "c BDQ r h p Ny"], ["A", "a"], ["xy x", "xy"]]
 + [assCase(ri(2, 12), ri(0, 6)) for _ in range(4)]
 + [assCase(500, 300), [" ".join(["ab"] * 1000), " ".join(["ab"] * 999 + ["Ab"])]])

# ---------------- 1826 Faulty Sensor ----------------
def badSensor(sensor1, sensor2):
    n = len(sensor1); i = 0
    while i < n and sensor1[i] == sensor2[i]: i += 1
    if i >= n - 1: return -1
    c1 = sensor1[i:n - 1] == sensor2[i + 1:]   # sensor1 could have dropped sensor2[i]
    c2 = sensor2[i:n - 1] == sensor1[i + 1:]
    if c1 == c2: return -1
    return 1 if c1 else 2
def bs_b(s1, s2):
    n = len(s1)
    def can(x, t):   # x faulty, t true
        return any(x == t[:d] + t[d + 1:] + [x[-1]] and x[-1] != t[d] for d in range(n))
    f1, f2 = can(s1, s2), can(s2, s1)
    return 1 if f1 and not f2 else 2 if f2 and not f1 else -1
def bsCase(n, hi):
    t = arr(n, 1, hi)
    mode = R.random()
    if mode < .15: return [t, t[:]]
    d = ri(0, n - 1); x = R.choice([v for v in range(1, hi + 2) if v != t[d]])
    f = t[:d] + t[d + 1:] + [x]
    return [f, t] if mode < .55 else [t, f]
check(badSensor, bs_b, lambda: bsCase(ri(1, 8), R.choice([1, 2, 3])), 600)
P(1826, "badSensor", [["sensor1", "number[]"], ["sensor2", "number[]"]], "number",
"""Two sensors record the same sequence of values; `sensor1[i]` and `sensor2[i]` are their `i`-th readings. At most one sensor is faulty. A faulty sensor drops exactly one reading: every later reading shifts one place to the left, and the last place is filled with some value that is guaranteed to differ from the dropped reading. The other sensor is exact.

Return the number of the faulty sensor (1 or 2). If neither is faulty, or if the data cannot tell which one is, return -1.

Constraints: 1 ≤ sensor1.length = sensor2.length ≤ 1000, 1 ≤ values ≤ 101, the input always comes from the process above.""", badSensor,
 [[[2, 3, 4, 5], [2, 1, 3, 4]], [[2, 2, 2, 2, 2], [2, 2, 2, 2, 5]], [[2, 3, 2, 2, 3, 2], [2, 3, 2, 3, 2, 7]],
  [[1], [2]], [[5, 6], [5, 6]], [[1, 2, 3], [1, 3, 4]], [[1, 2, 3], [1, 3, 3]]]
 + [bsCase(ri(3, 30), R.choice([2, 3, 100])) for _ in range(5)]
 + [bsCase(1000, 2), bsCase(1000, 100), (lambda t: [t, t[1:] + [2]])([1] * 999 + [3])])

# ---------------- 1839 Longest Substring Of All Vowels in Order ----------------
def longestBeautifulSubstring(word):
    best = 0; start = 0; kinds = 1
    for i in range(1, len(word) + 1):
        if i == len(word) or word[i] < word[i - 1]:
            if kinds == 5: best = max(best, i - start)
            start = i; kinds = 1
        elif word[i] > word[i - 1]: kinds += 1
    return best
def lbs_b(w):
    n = len(w); best = 0
    for i in range(n):
        for j in range(i + 1, n + 1):
            t = w[i:j]
            if len(set(t)) == 5 and list(t) == sorted(t): best = max(best, j - i)
    return best
VW = "aeiou"
def vowRuns(m):
    return "".join("".join(c * ri(1, 3) for c in VW[ri(0, 2):ri(3, 5)]) for _ in range(m))
check(longestBeautifulSubstring, lbs_b, lambda: [word(ri(1, 12), VW) if R.random() < .5 else vowRuns(ri(1, 3))], 400)
P(1839, "longestBeautifulSubstring", [["word", "string"]], "number",
"""A string of vowels is *beautiful* if all five vowels `'a'`, `'e'`, `'i'`, `'o'`, `'u'` appear in it and its characters are in alphabetical order (all `'a'`s first, then all `'e'`s, and so on). Return the length of the longest beautiful substring of `word`, or 0 if there is none.

Constraints: 1 ≤ word.length ≤ 5·10⁴, word consists only of the characters 'a', 'e', 'i', 'o', 'u'.""", longestBeautifulSubstring,
 [["aeiaaioaaaaeiiiiouuuooaauuaeiu"], ["aeeeiiiioooauuuaeiou"], ["a"], ["aeiou"], ["uoiea"], ["aeiouaeiou"]]
 + [[vowRuns(ri(3, 10))] for _ in range(3)] + [[word(60, VW)], [vowRuns(4000)]])

# ---------------- 1842 Next Palindrome Using Same Digits ----------------
def nextPalindrome(num):
    n = len(num); h = list(num[:n // 2])
    if not nxt_perm(h): return ""
    h = "".join(h)
    return h + num[n // 2:n - n // 2] + h[::-1]
def np_b(num):
    best = None
    for p in set(permutations(num)):
        s = "".join(p)
        if s[0] != "0" and s == s[::-1] and s > num and (best is None or s < best): best = s
    return best or ""
def palNum(n, digits="0123456789"):
    h = R.choice(digits.replace("0", "") or "1") + word(n // 2 - 1, digits) if n >= 2 else ""
    return h + (R.choice(digits) if n % 2 else "") + h[::-1]
check(nextPalindrome, np_b, lambda: [palNum(ri(1, 8), R.choice(["012", "0123456789", "12"]))], 300)
P(1842, "nextPalindrome", [["num", "string"]], "string",
"""`num` is a palindrome written in decimal (no leading zeros). Rearrange its digits to get the smallest palindrome that is strictly greater than `num`, and return it as a string. If no such palindrome exists, return the empty string.

Constraints: 1 ≤ num.length ≤ 5001, num is a palindrome without leading zeros.""", nextPalindrome,
 [["1221"], ["32123"], ["45544554"], ["7"], ["11"], ["4321234"], ["10001"]]
 + [[palNum(ri(5, 30))] for _ in range(3)] + [[palNum(5001, "0123456789")], [palNum(3000, "12")]])

# ---------------- 1850 Minimum Adjacent Swaps to Reach the Kth Smallest Number ----------------
def getMinSwaps(num, k):
    t = list(num)
    for _ in range(k): nxt_perm(t)
    s = list(num); cnt = 0
    for i in range(len(s)):
        j = i
        while s[j] != t[i]: j += 1
        while j > i: s[j], s[j - 1] = s[j - 1], s[j]; j -= 1; cnt += 1
    return cnt
def gms_b(num, k):
    perms = sorted(set("".join(p) for p in permutations(num)))
    tgt = perms[perms.index(num) + k]
    dist = {num: 0}; q = deque([num])
    while q:
        u = q.popleft()
        if u == tgt: return dist[u]
        for i in range(len(u) - 1):
            v = u[:i] + u[i + 1] + u[i] + u[i + 2:]
            if v not in dist: dist[v] = dist[u] + 1; q.append(v)
def gmsCase(n, digits, kmax):
    while True:
        s = word(n, digits)
        perms = sorted(set("".join(p) for p in permutations(s))) if n <= 7 else None
        if perms is None: return [s, ri(1, kmax)]
        left = len(perms) - 1 - perms.index(s)
        if left >= 1: return [s, ri(1, min(left, kmax))]
check(getMinSwaps, gms_b, lambda: gmsCase(ri(2, 6), R.choice(["012", "0123456789", "11223"]), 30), 150)
P(1850, "getMinSwaps", [["num", "string"], ["k", "number"]], "number",
"""`num` is a string of digits. Consider all rearrangements of its digits that are strictly greater than `num` (compared as numbers, which here is the same as comparing the strings), in increasing order. Let `target` be the `k`-th smallest of them; it is guaranteed to exist.

Return the minimum number of swaps of two adjacent digits needed to turn `num` into `target`.

Constraints: 2 ≤ num.length ≤ 400, num consists of digits, 1 ≤ k ≤ 1000.""", getMinSwaps,
 [["5489355142", 4], ["11112", 4], ["00123", 1], ["12", 1], ["987123", 3], ["0001", 1]]
 + [gmsCase(ri(8, 20), "0123456789", 1000) for _ in range(3)]
 + [["0123456789" * 40, 1000], [word(400, "0123456789"), 1000], [word(400, "0123456789"), 777]])

# ---------------- 1852 Distinct Numbers in Each Subarray ----------------
def distinctNumbers(nums, k):
    c = Counter(nums[:k]); out = [len(c)]
    for i in range(k, len(nums)):
        c[nums[i]] += 1; c[nums[i - k]] -= 1
        if c[nums[i - k]] == 0: del c[nums[i - k]]
        out.append(len(c))
    return out
def dn_b(nums, k): return [len(set(nums[i:i + k])) for i in range(len(nums) - k + 1)]
check(distinctNumbers, dn_b, lambda: (lambda n: [arr(n, 1, 5), ri(1, n)])(ri(1, 10)))
P(1852, "distinctNumbers", [["nums", "number[]"], ["k", "number"]], "number[]",
"""For every window of `k` consecutive elements of `nums`, count how many distinct values it contains. Return the counts for the windows starting at index 0, 1, ..., `nums.length - k`.

Constraints: 1 ≤ k ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵.""", distinctNumbers,
 [[[1, 2, 3, 2, 2, 1, 3], 3], [[1, 1, 1, 1, 2, 3, 4], 4], [[9], 1], [[4, 4, 4], 3], [[1, 2, 3], 1]]
 + [(lambda n: [arr(n, 1, 8), ri(1, n)])(ri(5, 40)) for _ in range(3)]
 + [[arr(2000, 1, 100000), 1000], [arr(2000, 1, 30), 40]])

# ---------------- 1855 Maximum Distance Between a Pair of Values ----------------
def maxDistance(nums1, nums2):
    i = best = 0
    for j in range(len(nums2)):
        while i < len(nums1) and nums1[i] > nums2[j]: i += 1
        if i < len(nums1) and i <= j: best = max(best, j - i)
    return best
def md_b(a, b):
    return max([j - i for i in range(len(a)) for j in range(i, len(b)) if a[i] <= b[j]] + [0])
dec = lambda n, hi: sorted(arr(n, 1, hi), reverse=True)
check(maxDistance, md_b, lambda: [dec(ri(1, 8), 10), dec(ri(1, 8), 10)], 400)
P(1855, "maxDistance", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""Both `nums1` and `nums2` are non-increasing. A pair of indices `(i, j)` is valid if `i ≤ j` and `nums1[i] ≤ nums2[j]`; its distance is `j - i`. Return the largest distance of a valid pair, or 0 if there is no valid pair.

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1800, 1 ≤ values ≤ 10⁵, both arrays are non-increasing.""", maxDistance,
 [[[55, 30, 5, 4, 2], [100, 20, 10, 10, 5]], [[2, 2, 2], [10, 10, 1]], [[30, 29, 19, 5], [25, 25, 25, 25, 25]],
  [[5], [4]], [[5, 4], [3]], [[1], [1, 1, 1]]]
 + [[dec(ri(5, 50), 50), dec(ri(5, 50), 50)] for _ in range(3)]
 + [[dec(1800, 10**5), dec(1800, 10**5)], [dec(1000, 100), dec(900, 100)]])

# ---------------- 1861 Rotating the Box ----------------
def rotateTheBox(box):
    m, n = len(box), len(box[0]); b = [row[:] for row in box]
    for row in b:
        empty = n - 1
        for c in range(n - 1, -1, -1):
            if row[c] == "*": empty = c - 1
            elif row[c] == "#": row[c] = "."; row[empty] = "#"; empty -= 1
    return [[b[m - 1 - r][c] for r in range(m)] for c in range(n)]
def rtb_b(box):
    m, n = len(box), len(box[0])
    g = [[box[m - 1 - r][c] for r in range(m)] for c in range(n)]   # rotated, n rows x m cols
    moved = True
    while moved:
        moved = False
        for r in range(n - 2, -1, -1):
            for c in range(m):
                if g[r][c] == "#" and g[r + 1][c] == ".": g[r][c], g[r + 1][c] = ".", "#"; moved = True
    return g
boxGen = lambda m, n: [[R.choice("##.*..") for _ in range(n)] for _ in range(m)]
check(rotateTheBox, rtb_b, lambda: [boxGen(ri(1, 5), ri(1, 5))], 300)
P(1861, "rotateTheBox", [["box", "string[][]"]], "string[][]",
"""`box` is an `m x n` side view of a box. Each cell is `"#"` (a stone), `"*"` (a fixed obstacle) or `"."` (empty). Rotate the box 90 degrees clockwise. Gravity then pulls every stone straight down (in the rotated picture) until it rests on an obstacle, another stone, or the bottom of the box. Obstacles do not move. Return the resulting `n x m` grid.

Constraints: 1 ≤ m, n ≤ 40, every cell is "#", "*" or ".".""", rotateTheBox,
 [[[["#", ".", "#"]]], [[["#", ".", "*", "."], ["#", "#", "*", "."]]], [[["#", "#", "*", ".", "*", "."], ["#", "#", "#", "*", ".", "."], ["#", "#", "#", ".", "#", "."]]],
  [[["."]]], [[["#"], ["*"]]]]
 + [[boxGen(ri(2, 10), ri(2, 10))] for _ in range(3)] + [[boxGen(40, 40)], [[["#"] * 20 + ["."] * 20 for _ in range(40)]]])

# ---------------- 1868 Product of Two Run-Length Encoded Arrays ----------------
def findRLEArray(encoded1, encoded2):
    i = j = 0; out = []
    a = [p[:] for p in encoded1]; b = [p[:] for p in encoded2]
    while i < len(a):
        f = min(a[i][1], b[j][1]); v = a[i][0] * b[j][0]
        if out and out[-1][0] == v: out[-1][1] += f
        else: out.append([v, f])
        a[i][1] -= f; b[j][1] -= f
        if a[i][1] == 0: i += 1
        if b[j][1] == 0: j += 1
    return out
def rle_b(e1, e2):
    x = [v for v, f in e1 for _ in range(f)]; y = [v for v, f in e2 for _ in range(f)]
    out = []
    for p in (u * w for u, w in zip(x, y)):
        if out and out[-1][0] == p: out[-1][1] += 1
        else: out.append([p, 1])
    return out
def rleGen(total, vhi, fhi):
    out = []
    while total:
        f = min(total, ri(1, fhi)); v = ri(1, vhi)
        if out and out[-1][0] == v: v = v % vhi + 1 if vhi > 1 else v
        if out and out[-1][0] == v: out[-1][1] += f
        else: out.append([v, f])
        total -= f
    return out
def rleCase(total, vhi, fhi): return [rleGen(total, vhi, fhi), rleGen(total, vhi, fhi)]
check(findRLEArray, rle_b, lambda: rleCase(ri(1, 12), R.choice([1, 2, 3, 4]), 4), 400)
P(1868, "findRLEArray", [["encoded1", "number[][]"], ["encoded2", "number[][]"]], "number[][]",
"""A run-length encoding lists `[val, freq]` pairs, meaning `freq` copies of `val` in a row. `encoded1` and `encoded2` encode two arrays of the same total length. Multiply the two arrays element by element and return the run-length encoding of the product with as few pairs as possible (adjacent pairs never share a value).

Constraints: 1 ≤ encoded1.length, encoded2.length ≤ 1000, 1 ≤ val ≤ 10⁴, 1 ≤ freq ≤ 10⁴, both encode the same total length, and each input already has no two adjacent pairs with the same value.""", findRLEArray,
 [[[[1, 3], [2, 3]], [[6, 3], [3, 3]]], [[[1, 3], [2, 1], [3, 2]], [[2, 3], [3, 3]]], [[[5, 1]], [[7, 1]]],
  [[[1, 2], [2, 2]], [[2, 2], [1, 2]]], [[[3, 10000]], [[1, 4000], [2, 6000]]]]
 + [rleCase(ri(10, 60), R.choice([2, 3, 6]), 5) for _ in range(3)]
 + [rleCase(1500, 10000, 5), rleCase(10**5, 3, 600)])

# ---------------- 1876 Substrings of Size Three with Distinct Characters ----------------
def countGoodSubstrings(s): return sum(len(set(s[i:i + 3])) == 3 for i in range(len(s) - 2))
def cgs_b(s):
    return sum(1 for i in range(len(s)) for j in range(i + 1, len(s) + 1) if j - i == 3 and s[i] != s[i + 1] != s[i + 2] != s[i])
check(countGoodSubstrings, cgs_b, lambda: [word(ri(1, 10), "abcd")])
P(1876, "countGoodSubstrings", [["s", "string"]], "number",
"""Count the substrings of `s` that have length 3 and three different characters. Equal substrings at different positions are counted separately.

Constraints: 1 ≤ s.length ≤ 100, s consists of lowercase English letters.""", countGoodSubstrings,
 [["xyzzaz"], ["aababcabc"], ["ab"], ["aaa"], ["abc"]] + [[word(ri(5, 100), "abcd")] for _ in range(3)] + [[word(100, AZ)], ["ab" * 50]])

# ---------------- 1877 Minimize Maximum Pair Sum in Array ----------------
def minPairSum(nums):
    a = sorted(nums); n = len(a)
    return max(a[i] + a[n - 1 - i] for i in range(n // 2))
def mps_b(nums):
    @lru_cache(None)
    def go(t):
        if not t: return 0
        return min(max(t[0] + t[j], go(t[1:j] + t[j + 1:])) for j in range(1, len(t)))
    return go(tuple(nums))
check(minPairSum, mps_b, lambda: [arr(2 * ri(1, 4), 1, 20)], 300)
P(1877, "minPairSum", [["nums", "number[]"]], "number",
"""`nums` has even length `n`. Split it into `n / 2` pairs so that every element is in exactly one pair. Return the smallest possible value of the largest pair sum.

Constraints: 2 ≤ n ≤ 3000, n is even, 1 ≤ nums[i] ≤ 10⁵.""", minPairSum,
 [[[3, 5, 2, 3]], [[3, 5, 4, 2, 4, 6]], [[1, 1]], [[7, 7, 7, 7]], [[1, 100000]]]
 + [[arr(2 * ri(2, 30), 1, 100)] for _ in range(3)] + [[arr(3000, 1, 10**5)], [arr(3000, 1, 3)]])

# ---------------- 1885 Count Pairs in Two Arrays ----------------
def countPairs1885(nums1, nums2):
    d = sorted(a - b for a, b in zip(nums1, nums2)); n = len(d); t = 0; lo, hi = 0, n - 1
    while lo < hi:
        if d[lo] + d[hi] > 0: t += hi - lo; hi -= 1
        else: lo += 1
    return t
def cp_b(a, b):
    n = len(a); return sum(a[i] + a[j] > b[i] + b[j] for i in range(n) for j in range(i + 1, n))
check(countPairs1885, cp_b, lambda: (lambda n: [arr(n, 1, 6), arr(n, 1, 6)])(ri(1, 10)), 400)
P(1885, "countPairs", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""`nums1` and `nums2` have the same length `n`. Count the index pairs `i < j` with `nums1[i] + nums1[j] > nums2[i] + nums2[j]`.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums1[i], nums2[i] ≤ 10⁵.""", countPairs1885,
 [[[2, 1, 2, 1], [1, 2, 1, 2]], [[1, 10, 6, 2], [1, 4, 1, 5]], [[5], [1]], [[3, 3], [3, 3]], [[4, 1], [1, 3]]]
 + [(lambda n: [arr(n, 1, 20), arr(n, 1, 20)])(ri(5, 60)) for _ in range(3)]
 + [[arr(2000, 1, 10**5), arr(2000, 1, 10**5)], [arr(2000, 1, 5), arr(2000, 1, 5)]])

# ---------------- 1898 Maximum Number of Removable Characters ----------------
def maximumRemovals(s, p, removable):
    def ok(k):
        gone = set(removable[:k]); j = 0
        for i, c in enumerate(s):
            if j < len(p) and i not in gone and c == p[j]: j += 1
        return j == len(p)
    lo, hi = 0, len(removable)
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ok(m): lo = m
        else: hi = m - 1
    return lo
def mr_b(s, p, removable):
    def sub(t):
        it = iter(t); return all(c in it for c in p)
    k = 0
    while k < len(removable):
        gone = set(removable[:k + 1])
        if not sub([c for i, c in enumerate(s) if i not in gone]): break
        k += 1
    return k
def mrCase(n, abc, m):
    s = word(n, abc); idx = sorted(R.sample(range(n), ri(1, min(m, n))))
    p = "".join(s[i] for i in idx)
    rem = R.sample(range(n), ri(1, n)) if R.random() < .7 else R.sample([i for i in range(n) if i not in idx] or [0], 1)
    return [s, p, rem]
check(maximumRemovals, mr_b, lambda: mrCase(ri(1, 10), "ab", 4), 400)
P(1898, "maximumRemovals", [["s", "string"], ["p", "string"], ["removable", "number[]"]], "number",
"""`p` is a subsequence of `s`, and `removable` is a list of distinct indices of `s`. Choose `k` and remove the characters of `s` at indices `removable[0], ..., removable[k - 1]` (indices refer to the original `s`). Return the largest `k` (0 ≤ k ≤ removable.length) for which `p` is still a subsequence of what is left.

Constraints: 1 ≤ p.length ≤ s.length ≤ 2500, 0 ≤ removable.length ≤ s.length, removable has distinct indices in [0, s.length), s and p consist of lowercase English letters.""", maximumRemovals,
 [["abcacb", "ab", [3, 1, 0]], ["abcbddddd", "abcd", [3, 2, 1, 4, 5, 6]], ["abcab", "abc", [0, 1, 2, 3, 4]],
  ["a", "a", []], ["aaa", "a", [0, 1, 2]], ["ab", "ab", [1]]]
 + [mrCase(ri(10, 60), "abc", 8) for _ in range(3)]
 + [mrCase(2500, "ab", 300), [word(2000, "abc"), "abc" * 50, R.sample(range(2000), 1800)]])

# ---------------- 1918 Kth Smallest Subarray Sum ----------------
def kthSmallestSubarraySum(nums, k):
    def cnt(x):   # number of subarrays with sum <= x
        t = l = s = 0
        for r, v in enumerate(nums):
            s += v
            while s > x: s -= nums[l]; l += 1
            t += r - l + 1
        return t
    lo, hi = min(nums), sum(nums)
    while lo < hi:
        m = (lo + hi) // 2
        if cnt(m) >= k: hi = m
        else: lo = m + 1
    return lo
def kss_b(nums, k):
    n = len(nums)
    return sorted(sum(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1))[k - 1]
check(kthSmallestSubarraySum, kss_b, lambda: (lambda n: [arr(n, 1, 9), ri(1, n * (n + 1) // 2)])(ri(1, 8)), 400)
P(1918, "kthSmallestSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""Among the sums of all `n(n + 1) / 2` non-empty contiguous subarrays of `nums` (counted with repetition), return the `k`-th smallest.

Constraints: 1 ≤ n = nums.length ≤ 3000, 1 ≤ nums[i] ≤ 5·10⁴, 1 ≤ k ≤ n(n + 1) / 2.""", kthSmallestSubarraySum,
 [[[2, 1, 3], 4], [[3, 3, 5, 5], 7], [[7], 1], [[1, 1, 1], 6], [[5, 1], 2]]
 + [(lambda n: [arr(n, 1, 20), ri(1, n * (n + 1) // 2)])(ri(5, 40)) for _ in range(3)]
 + [[arr(3000, 1, 50000), 3000 * 3001 // 2 // 3], [arr(3000, 1, 3), 1]])

# ---------------- 1956 Minimum Time For K Virus Variants to Spread ----------------
def minDayskVariants(points, k):
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    best = 10**9
    for x in range(min(xs), max(xs) + 1):
        dx = [abs(x - a) for a in xs]
        for y in range(min(ys), max(ys) + 1):
            d = sorted([dx[i] + abs(y - ys[i]) for i in range(len(points))])[k - 1]
            if d < best: best = d
    return best
def mdk_b(points, k):
    return min(sorted(abs(x - a) + abs(y - b) for a, b in points)[k - 1] for x in range(-3, 25) for y in range(-3, 25))
check(minDayskVariants, mdk_b, lambda: (lambda n: [[[ri(1, 20), ri(1, 20)] for _ in range(n)], ri(2, n)])(ri(2, 6)), 60)
P(1956, "minDayskVariants", [["points", "number[][]"], ["k", "number"]], "number",
"""On an infinite grid, `n` different virus variants start on day 0 at the cells `points[i] = [x, y]`. Every day, each infected cell passes each of its variants to its four side-neighbours. Variants spread independently, so a cell can hold several of them.

Return the minimum number of days after which some cell holds at least `k` different variants.

Constraints: 2 ≤ n ≤ 30, 2 ≤ k ≤ n, 1 ≤ x, y ≤ 30.""", minDayskVariants,
 [[[[1, 1], [6, 1]], 2], [[[3, 3], [1, 2], [9, 2]], 2], [[[3, 3], [1, 2], [9, 2]], 3], [[[5, 5], [5, 5]], 2], [[[1, 1], [30, 30]], 2]]
 + [(lambda n: [[[ri(1, 30), ri(1, 30)] for _ in range(n)], ri(2, n)])(ri(3, 12)) for _ in range(3)]
 + [[[[ri(1, 30), ri(1, 30)] for _ in range(30)], 17], [[[1, 1], [30, 1], [1, 30], [30, 30]] * 1 + [[15, 15]], 4]])

# ---------------- 1960 Maximum Product of the Length of Two Palindromic Substrings ----------------
def maxProduct1960(s):
    n = len(s); d = [0] * n; l, r = 0, -1
    for i in range(n):   # Manacher, odd: d[i] = number of palindromes centred at i (radius + 1)
        k = 1 if i > r else min(d[l + r - i], r - i + 1)
        while i - k >= 0 and i + k < n and s[i - k] == s[i + k]: k += 1
        d[i] = k
        if i + k - 1 > r: l, r = i - k + 1, i + k - 1
    pre = [0] * n   # pre[i]: longest odd palindrome ending at or before i
    for i in range(n):   # palindrome centred i ends at i + d[i] - 1 with length 2d-1
        e = i + d[i] - 1; pre[e] = max(pre[e], 2 * d[i] - 1)
    for i in range(n - 2, -1, -1): pre[i] = max(pre[i], pre[i + 1] - 2)
    for i in range(1, n): pre[i] = max(pre[i], pre[i - 1])
    suf = [0] * n
    for i in range(n):
        b = i - d[i] + 1; suf[b] = max(suf[b], 2 * d[i] - 1)
    for i in range(1, n): suf[i] = max(suf[i], suf[i - 1] - 2)
    for i in range(n - 2, -1, -1): suf[i] = max(suf[i], suf[i + 1])
    return max(pre[i] * suf[i + 1] for i in range(n - 1))
def mp_b(s):
    n = len(s)
    P_ = [(i, j) for i in range(n) for j in range(i, n) if (j - i) % 2 == 0 and s[i:j + 1] == s[i:j + 1][::-1]]
    return max((j - i + 1) * (l - k + 1) for i, j in P_ for k, l in P_ if j < k)
check(maxProduct1960, mp_b, lambda: [word(ri(2, 12), R.choice(["ab", "abc"]))], 400)
P(1960, "maxProduct", [["s", "string"]], "number",
"""Choose two non-overlapping substrings of `s`, both palindromes of odd length. Return the largest possible product of their lengths.

Constraints: 2 ≤ s.length ≤ 12000, s consists of lowercase English letters.""", maxProduct1960,
 [["ababbb"], ["zaaaxbbby"], ["ab"], ["aaaa"], ["abacaba"]]
 + [[word(ri(10, 60), "ab")] for _ in range(3)]
 + [["a" * 12000], [word(12000, "ab")], [(lambda h: h + "c" + h[::-1])(word(2500, "ab")) + word(10, "xy") + (lambda h: h + "d" + h[::-1])(word(1500, "ab"))]])

# ---------------- 1961 Check If String Is a Prefix of Array ----------------
def isPrefixString(s, words):
    t = ""
    for w in words:
        t += w
        if t == s: return True
        if len(t) >= len(s): return False
    return False
def ips_b(s, words): return any("".join(words[:k]) == s for k in range(1, len(words) + 1))
def ipsCase():
    ws = [word(ri(1, 3), "ab") for _ in range(ri(1, 5))]
    s = "".join(ws[:ri(1, len(ws))])
    if R.random() < .5: s = s[:-1] or "a" if R.random() < .5 else s + "a"
    return [s, ws]
check(isPrefixString, ips_b, ipsCase, 400)
P(1961, "isPrefixString", [["s", "string"], ["words", "string[]"]], "boolean",
"""Return `true` if `s` equals the concatenation of the first `k` strings of `words` for some `k` with `1 ≤ k ≤ words.length`, otherwise `false`.

Constraints: 1 ≤ words.length ≤ 100, 1 ≤ words[i].length ≤ 20, 1 ≤ s.length ≤ 1000, all strings consist of lowercase English letters.""", isPrefixString,
 [["iloveleetcode", ["i", "love", "leetcode", "apples"]], ["iloveleetcode", ["apples", "i", "love", "leetcode"]], ["ab", ["a", "bc"]],
  ["a", ["a"]], ["aa", ["a"]], ["abc", ["ab", "c", "d"]]]
 + [ipsCase() for _ in range(3)]
 + [(lambda ws: ["".join(ws[:50]), ws])([word(ri(1, 20), "ab") for _ in range(100)]), (lambda ws: ["".join(ws[:60])[:-1], ws])([word(ri(1, 16), "ab") for _ in range(100)])])

# ---------------- 1963 Minimum Number of Swaps to Make the String Balanced ----------------
def minSwaps1963(s):
    bal = worst = 0
    for c in s:
        bal += 1 if c == "[" else -1; worst = min(worst, bal)
    return (-worst + 1) // 2
def msw_b(s):
    def good(t):
        b = 0
        for c in t:
            b += 1 if c == "[" else -1
            if b < 0: return False
        return True
    dist = {s: 0}; q = deque([s])
    while q:
        u = q.popleft()
        if good(u): return dist[u]
        for i in range(len(u)):
            for j in range(i + 1, len(u)):
                if u[i] != u[j]:
                    v = list(u); v[i], v[j] = v[j], v[i]; v = "".join(v)
                    if v not in dist: dist[v] = dist[u] + 1; q.append(v)
def brk(m): a = list("[" * m + "]" * m); R.shuffle(a); return "".join(a)
check(minSwaps1963, msw_b, lambda: [brk(ri(1, 5))], 300)
P(1963, "minSwaps", [["s", "string"]], "number",
"""`s` has even length and consists of exactly `s.length / 2` characters `'['` and `s.length / 2` characters `']'`. In one move you may swap the characters at any two indices. Return the minimum number of moves needed to make `s` a balanced bracket string.

Constraints: 2 ≤ s.length ≤ 14000, s.length is even, s has equally many '[' and ']'.""", minSwaps1963,
 [["][]["], ["]]][[["], ["[]"], ["]["], ["[[]]"], ["]]]]][[[[["]]
 + [[brk(ri(3, 30))] for _ in range(3)] + [[brk(12000)], ["]" * 7000 + "[" * 7000]])

# ---------------- 1984 Minimum Difference Between Highest and Lowest of K Scores ----------------
def minimumDifference(nums, k):
    a = sorted(nums); return min(a[i + k - 1] - a[i] for i in range(len(a) - k + 1))
def mdiff_b(nums, k): return min(max(c) - min(c) for c in combinations(nums, k))
check(minimumDifference, mdiff_b, lambda: (lambda n: [arr(n, 0, 30), ri(1, n)])(ri(1, 8)), 300)
P(1984, "minimumDifference", [["nums", "number[]"], ["k", "number"]], "number",
"""`nums[i]` is the score of student `i`. Pick any `k` students. Return the smallest possible difference between the highest and the lowest score among the chosen students.

Constraints: 1 ≤ k ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 10⁵.""", minimumDifference,
 [[[90], 1], [[9, 4, 1, 7], 2], [[1, 5, 9, 14], 4], [[3, 3, 3], 2], [[100000, 0], 1]]
 + [(lambda n: [arr(n, 0, 1000), ri(1, n)])(ri(5, 60)) for _ in range(3)] + [[arr(1000, 0, 10**5), 37], [arr(1000, 0, 10**5), 1000]])

# ---------------- 1989 Maximum Number of People That Can Be Caught in Tag ----------------
def catchMaximumAmountofPeople(team, dist):
    n = len(team); i = j = 0; t = 0
    while i < n and j < n:
        if team[i] != 1: i += 1; continue
        if team[j] != 0: j += 1; continue
        if j < i - dist: j += 1
        elif j > i + dist: i += 1
        else: t += 1; i += 1; j += 1
    return t
def cmp_b(team, dist):
    its = [i for i, v in enumerate(team) if v == 1]; match = {}
    def aug(i, seen):
        for j in range(max(0, i - dist), min(len(team), i + dist + 1)):
            if team[j] == 0 and j not in seen:
                seen.add(j)
                if j not in match or aug(match[j], seen): match[j] = i; return True
        return False
    return sum(aug(i, set()) for i in its)
check(catchMaximumAmountofPeople, cmp_b, lambda: (lambda n: [arr(n, 0, 1), ri(1, n)])(ri(1, 12)), 400)
P(1989, "catchMaximumAmountofPeople", [["team", "number[]"], ["dist", "number"]], "number",
"""People stand in a line. `team[i]` is 1 if person `i` is "it" and 0 otherwise. A person who is "it" at index `i` can catch at most one person who is not "it", and only someone at an index in `[i - dist, i + dist]`. Each person who is not "it" can be caught at most once. Return the largest number of people that can be caught.

Constraints: 1 ≤ team.length ≤ 10⁴, team[i] is 0 or 1, 1 ≤ dist ≤ team.length.""", catchMaximumAmountofPeople,
 [[[0, 1, 0, 1, 0], 3], [[1], 1], [[0], 1], [[1, 1, 0, 0], 1], [[1, 0, 0, 0, 0, 1], 2], [[0, 0, 1, 1, 1], 2]]
 + [(lambda n: [arr(n, 0, 1), ri(1, 5)])(ri(10, 60)) for _ in range(3)]
 + [[arr(10000, 0, 1), 3], [[1] * 3000 + [0] * 3000, 4000]])

# ---------------- 2000 Reverse Prefix of Word ----------------
def reversePrefix(word, ch):
    i = word.find(ch)
    return word[:i + 1][::-1] + word[i + 1:] if i >= 0 else word
P(2000, "reversePrefix", [["word", "string"], ["ch", "string"]], "string",
"""Find the first occurrence of the character `ch` in `word` and reverse the part of `word` from index 0 up to and including that occurrence. If `ch` does not occur, leave `word` unchanged. Return the result.

Constraints: 1 ≤ word.length ≤ 250, word consists of lowercase English letters, ch is a lowercase English letter.""", reversePrefix,
 [["abcdefd", "d"], ["xyxzxe", "z"], ["abcd", "z"], ["a", "a"], ["ba", "a"], ["aaab", "a"]]
 + [[word(ri(5, 50), "abcdef"), R.choice("abcdefg")] for _ in range(3)] + [[word(250, AZ), "q"]])

# ---------------- 2009 Minimum Number of Operations to Make Array Continuous ----------------
def minOperations2009(nums):
    n = len(nums); a = sorted(set(nums)); best = 0; j = 0
    for i in range(len(a)):
        while j < len(a) and a[j] <= a[i] + n - 1: j += 1
        best = max(best, j - i)
    return n - best
def mo_b(nums):
    n = len(nums); s = set(nums)
    return n - max(sum(1 for v in range(lo, lo + n) if v in s) for lo in range(min(nums) - n, max(nums) + 1))
check(minOperations2009, mo_b, lambda: [arr(ri(1, 9), 1, 20)], 400)
P(2009, "minOperations", [["nums", "number[]"]], "number",
"""An array of length `n` is *continuous* if its elements are all distinct and `max - min = n - 1`. In one operation you may replace any element of `nums` with any integer. Return the minimum number of operations to make `nums` continuous.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", minOperations2009,
 [[[4, 2, 5, 3]], [[1, 2, 3, 5, 6]], [[1, 10, 100, 1000]], [[8]], [[5, 5, 5]], [[1, 1000000000]]]
 + [[arr(ri(5, 60), 1, 80)] for _ in range(3)] + [[arr(2000, 1, 10**9)], [arr(2000, 1, 3000)]])

# ---------------- 2046 Sort Linked List Already Sorted Using Absolute Values ----------------
def sortLinkedList(head):
    neg = [v for v in head if v < 0]; pos = [v for v in head if v >= 0]
    return neg[::-1] + pos
check(sortLinkedList, sorted, lambda: [sorted(arr(ri(1, 10), -9, 9), key=abs)])
P(2046, "sortLinkedList", [["head", "ListNode"]], "ListNode",
"""The values of the linked list are sorted in non-decreasing order of their absolute values. Return the head of the list with its values sorted in non-decreasing order of their actual values. Aim for O(n) time.

Constraints: 1 ≤ number of nodes ≤ 2500, -5000 ≤ Node.val ≤ 5000, the list is sorted by absolute value.""", sortLinkedList,
 [[[0, 2, -3, 5, -10]], [[0, 1, 2]], [[1]], [[-1, -2, -3]], [[-1, 1, -1, 1]]]
 + [[sorted(arr(ri(5, 50), -50, 50), key=abs)] for _ in range(3)] + [[sorted(arr(2500, -5000, 5000), key=abs)]])

dump(__file__)

from pk import *

INF = float("inf")

def parts(n):
    """all ways to cut range(n) into consecutive non-empty pieces, as lists of (l, r) half-open"""
    for mask in range(1 << max(n - 1, 0)):
        cuts = [0] + [i + 1 for i in range(n - 1) if mask >> i & 1] + [n]
        yield [(cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]

# ---------------- 3469 ----------------
def rem3(nums):
    n = len(nums)
    # f[x] for current i: best cost when the remaining array is [nums[x]] + nums[i:]
    ilist = list(range(1, n + 1, 2))
    after = None
    for i in reversed(ilist):
        cur = [0] * i
        for x in range(i):
            if n - i == 0: cur[x] = nums[x]
            elif n - i == 1: cur[x] = max(nums[x], nums[i])
            else:
                a, b, c = nums[x], nums[i], nums[i + 1]
                cur[x] = min(max(b, c) + after[x], max(a, b) + after[i + 1], max(a, c) + after[i])
        after = cur
    return after[0]
def rem3b(nums):
    @lru_cache(None)
    def f(t):
        if len(t) < 3: return max(t)
        res = INF
        for p, q in ((0, 1), (0, 2), (1, 2)):
            rest = tuple(t[k] for k in range(len(t)) if k != p and k != q)
            res = min(res, max(t[p], t[q]) + (f(rest) if rest else 0))
        return res
    return f(tuple(nums))
check(rem3, rem3b, lambda: [arr(ri(1, 9), 1, 9)])
P(3469, "minCost", [["nums", "number[]"]], "number",
"""You repeatedly shrink the array `nums` until it is empty:

- While at least three elements remain, pick any two of the first three elements and remove them; this costs the larger of the two removed values.
- When one or two elements remain, remove them all in one step; this costs the largest of them.

Return the minimum possible total cost.

Constraints: 1 ≤ nums.length ≤ 400, 1 ≤ nums[i] ≤ 10⁶.""", rem3,
 [[[6, 2, 8, 4]], [[2, 1, 3, 3]], [[7]], [[5, 9]], [[4, 4, 4, 4, 4]], [[1, 10, 1, 10, 1, 10, 1]]] +
 [[arr(ri(1, 60), 1, 20)] for _ in range(4)] + [[arr(400, 1, 10**6)], [arr(399, 1, 10**6)]])

# ---------------- 3563 ----------------
def adjc(a, b):
    d = abs(ord(a) - ord(b)); return d == 1 or d == 25
def lexrem(s):
    n = len(s)
    can = [[False] * (n + 1) for _ in range(n + 1)]   # can[i][j]: s[i:j] removable entirely
    for i in range(n + 1): can[i][i] = True
    for L in range(2, n + 1, 2):
        for i in range(n - L + 1):
            j = i + L
            ok = adjc(s[i], s[j - 1]) and can[i + 1][j - 1]
            if not ok:
                ci = can[i]
                for k in range(i + 2, j, 2):
                    if ci[k] and can[k][j]: ok = True; break
            can[i][j] = ok
    best = [""] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = s[i] + best[i + 1]
        for j in range(i + 2, n + 1, 2):
            if can[i][j] and best[j] < b: b = best[j]
        best[i] = b
    return best[0]
def lexremb(s):
    seen = {s}; st = [s]
    while st:
        t = st.pop()
        for i in range(len(t) - 1):
            if adjc(t[i], t[i + 1]):
                u = t[:i] + t[i + 2:]
                if u not in seen: seen.add(u); st.append(u)
    return min(seen)
check(lexrem, lexremb, lambda: [word(ri(1, 10), R.choice(["abc", "abcd", "abz", "xyza", "bcd"]))], 300)
P(3563, "lexicographicallySmallestString", [["s", "string"]], "string",
"""Two letters are *neighbours* if they are next to each other in the alphabet, treating the alphabet as a circle (so `a`–`b`, `b`–`c`, … and also `z`–`a` are neighbours, in either order).

As many times as you like, choose two adjacent characters of `s` that are neighbours and delete both; the remaining characters close the gap. Return the lexicographically smallest string you can end up with (possibly the empty string).

Constraints: 1 ≤ s.length ≤ 120, s consists of lowercase English letters.""", lexrem,
 [["abc"], ["bcda"], ["zdce"], ["a"], ["az"], ["ba"], ["cab"], ["aaaa"]] +
 [[word(ri(5, 40), R.choice(["abcd", "abz", "xyzab"]))] for _ in range(5)] + [[word(120, "abcde")], [word(120, "yzab")]])

# ---------------- 140 ----------------
def wb2(s, wordDict):
    ws = set(wordDict); n = len(s)
    @lru_cache(None)
    def go(i):
        if i == n: return [[]]
        out = []
        for j in range(i + 1, n + 1):
            if s[i:j] in ws:
                for rest in go(j): out.append([s[i:j]] + rest)
        return out
    return sorted(" ".join(x) for x in go(0))
def wb2b(s, wordDict):
    ws = set(wordDict); res = []
    for p in parts(len(s)):
        pieces = [s[l:r] for l, r in p]
        if all(x in ws for x in pieces): res.append(" ".join(pieces))
    return sorted(res)
def mkdict(abc, cnt, mx):
    return sorted({word(ri(1, mx), abc) for _ in range(cnt)})
def small_wb():
    while True:
        c = [word(ri(8, 14), "ab"), mkdict("ab", ri(3, 6), 4)]
        if 1 <= len(wb2(*c)) <= 40: return c
check(wb2, wb2b, lambda: [word(ri(1, 10), "ab"), mkdict("ab", ri(1, 6), 3)])
P(140, "wordBreak", [["s", "string"], ["wordDict", "string[]"]], "string[]",
"""Insert spaces into `s` so that every resulting piece is a word from `wordDict` (a word may be used any number of times). Return every sentence that can be made this way, in any order. Return an empty list if none exist.

Constraints: 1 ≤ s.length ≤ 20, 1 ≤ wordDict.length ≤ 30, 1 ≤ wordDict[i].length ≤ 10, all words are distinct and lowercase, and there are at most 2000 sentences.""", wb2,
 [["catsanddog", ["cat", "cats", "and", "sand", "dog"]], ["pineapplepenapple", ["apple", "pen", "applepen", "pine", "pineapple"]], ["catsandog", ["cats", "dog", "sand", "and", "cat"]],
  ["a", ["a"]], ["a", ["b"]], ["aaaaaaa", ["aaaa", "aa", "a"]], ["abcd", ["a", "abc", "b", "cd", "bcd", "d"]]] +
 [small_wb() for _ in range(4)] + [["a" * 10, ["a", "aa", "aaa"]]], cmp="sorted")

# ---------------- 472 ----------------
def concat(words):
    ws = set(words); res = []
    for w in words:
        n = len(w)
        ok = [True] + [False] * n
        for i in range(1, n + 1):
            for j in range(i):
                if ok[j] and (j > 0 or i < n) and w[j:i] in ws: ok[i] = True; break
        if n and ok[n]: res.append(w)
    return sorted(res)
def concatb(words):
    ws = set(words); res = []
    for w in words:
        for p in parts(len(w)):
            if len(p) >= 2 and all(w[l:r] in ws for l, r in p): res.append(w); break
    return sorted(res)
check(concat, concatb, lambda: [sorted({word(ri(1, 7), "ab") for _ in range(ri(1, 10))})])
def mkcat(base, cnt):
    out = set(base)
    while len(out) < cnt:
        out.add("".join(R.choice(base) for _ in range(ri(2, 4))) if R.random() < .5 else word(ri(1, 12), "abcdef"))
    out = list(out); R.shuffle(out); return out
P(472, "findAllConcatenatedWordsInADict", [["words", "string[]"]], "string[]",
"""`words` holds distinct strings. A word is *composite* if it can be written as the concatenation of at least two words from the list (pieces may repeat, and a piece is never the whole word itself). Return all composite words, in any order.

Constraints: 1 ≤ words.length ≤ 400, 1 ≤ words[i].length ≤ 30, words consist of lowercase letters and are distinct.""", concat,
 [[["cat", "cats", "catsdogcats", "dog", "dogcatsdog", "hippopotamuses", "rat", "ratcatdogcat"]], [["cat", "dog", "catdog"]], [["a", "b", "ab", "abc"]],
  [["x"]], [["a", "aa", "aaa", "aaaa"]], [["abc", "def"]]] +
 [[mkcat([word(ri(1, 4), "abc") for _ in range(6)], 40)] for _ in range(3)] + [[mkcat([word(ri(2, 6), "abcd") for _ in range(30)], 400)]], cmp="sorted")

# ---------------- 813 ----------------
def lsa(nums, k):
    n = len(nums); pre = [0] + list(accumulate(nums))
    dp = [pre[i] / i if i else 0.0 for i in range(n + 1)]   # 1 group
    for g in range(2, k + 1):
        nd = dp[:]
        for i in range(g, n + 1):
            nd[i] = max(dp[j] + (pre[i] - pre[j]) / (i - j) for j in range(g - 1, i))
        dp = nd
    return round(dp[n], 9)
def lsab(nums, k):
    best = 0
    for p in parts(len(nums)):
        if len(p) <= k: best = max(best, sum(sum(nums[l:r]) / (r - l) for l, r in p))
    return round(best, 9)
check(lambda a, k: round(lsa(a, k), 6), lambda a, k: round(lsab(a, k), 6), lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 8), 1, 20)))
P(813, "largestSumOfAverages", [["nums", "number[]"], ["k", "number"]], "number",
"""Cut `nums` into at most `k` non-empty runs of consecutive elements (every element in exactly one run). The score is the sum, over the runs, of each run's average. Return the largest possible score. Answers within 10⁻⁶ of the true value are accepted.

Constraints: 1 ≤ nums.length ≤ 100, 1 ≤ k ≤ nums.length, 1 ≤ nums[i] ≤ 10⁴.""", lsa,
 [[[9, 1, 2, 3, 9], 3], [[1, 2, 3, 4, 5, 6, 7], 4], [[5], 1], [[4, 4, 4], 2], [[1, 2, 3], 1], [[3, 1, 2], 3]] +
 [(lambda a: [a, ri(1, len(a))])(arr(ri(5, 40), 1, 10000)) for _ in range(4)] + [[arr(100, 1, 10000), 50], [arr(100, 1, 10000), 7]], cmp="float")

# ---------------- 1105 ----------------
def shelves(books, shelfWidth):
    n = len(books); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        w = h = 0
        for j in range(i, 0, -1):
            w += books[j - 1][0]
            if w > shelfWidth: break
            h = max(h, books[j - 1][1]); dp[i] = min(dp[i], dp[j - 1] + h)
    return dp[n]
def shelvesb(books, W):
    best = INF
    for p in parts(len(books)):
        if all(sum(b[0] for b in books[l:r]) <= W for l, r in p):
            best = min(best, sum(max(b[1] for b in books[l:r]) for l, r in p))
    return best
def mkbooks(n, W, H): return [[ri(1, W), ri(1, H)] for _ in range(n)]
check(shelves, shelvesb, lambda: (lambda W: [mkbooks(ri(1, 8), W, 9), W])(ri(1, 10)))
P(1105, "minHeightShelves", [["books", "number[][]"], ["shelfWidth", "number"]], "number",
"""`books[i] = [thickness, height]`. Place the books, in the given order, onto a bookcase built shelf by shelf: each shelf holds a consecutive group of books whose total thickness is at most `shelfWidth`, and the next shelf continues with the following book. A shelf is as tall as its tallest book. Return the minimum total height of all shelves.

Constraints: 1 ≤ books.length ≤ 1000, 1 ≤ thickness ≤ shelfWidth ≤ 1000, 1 ≤ height ≤ 1000.""", shelves,
 [[[[1, 1], [2, 3], [2, 3], [1, 1], [1, 1], [1, 1], [1, 2]], 4], [[[1, 3], [2, 4], [3, 2]], 6], [[[5, 7]], 5], [[[3, 2], [3, 5], [3, 1]], 3]] +
 [(lambda W: [mkbooks(ri(5, 60), W, 20), W])(ri(3, 15)) for _ in range(4)] + [[mkbooks(1000, 30, 1000), 100]])

# ---------------- 1335 ----------------
def jobs(jd, d):
    n = len(jd)
    if n < d: return -1
    dp = [INF] * (n + 1); m = 0
    for i in range(1, n + 1): m = max(m, jd[i - 1]); dp[i] = m
    for g in range(2, d + 1):
        nd = [INF] * (n + 1)
        for i in range(g, n + 1):
            m = 0; b = INF
            for j in range(i - 1, g - 2, -1):
                m = max(m, jd[j]); v = dp[j] + m
                if v < b: b = v
            nd[i] = b
        dp = nd
    return dp[n]
def jobsb(jd, d):
    best = INF
    for p in parts(len(jd)):
        if len(p) == d: best = min(best, sum(max(jd[l:r]) for l, r in p))
    return -1 if best == INF else best
check(jobs, jobsb, lambda: [arr(ri(1, 8), 0, 9), ri(1, 9)])
P(1335, "minDifficulty", [["jobDifficulty", "number[]"], ["d", "number"]], "number",
"""Jobs must be done in the given order, and job `i` has difficulty `jobDifficulty[i]`. Spread them over exactly `d` days, doing at least one job per day; each day therefore handles a consecutive block of jobs. A day's difficulty is the largest difficulty among its jobs. Return the smallest possible sum of the daily difficulties, or `-1` if no valid schedule exists.

Constraints: 1 ≤ jobDifficulty.length ≤ 300, 0 ≤ jobDifficulty[i] ≤ 1000, 1 ≤ d ≤ 10.""", jobs,
 [[[6, 5, 4, 3, 2, 1], 2], [[9, 9, 9], 4], [[1, 1, 1], 3], [[7], 1], [[0, 0, 0, 0], 2], [[11, 111, 22, 222, 33, 333, 44, 444], 6]] +
 [[arr(ri(5, 50), 0, 1000), ri(1, 10)] for _ in range(4)] + [[arr(300, 0, 1000), 10], [arr(300, 0, 1000), 3]])

# ---------------- 1478 ----------------
def mailbox(houses, k):
    h = sorted(houses); n = len(h); pre = [0] + list(accumulate(h))
    def cost(i, j):   # houses i..j-1 served by one box at median
        m = (i + j) // 2
        return h[m] * (m - i) - (pre[m] - pre[i]) + (pre[j] - pre[m + 1]) - h[m] * (j - m - 1)
    dp = [cost(0, i) if i else 0 for i in range(n + 1)]
    for g in range(2, k + 1):
        nd = dp[:]
        for i in range(g, n + 1):
            nd[i] = min(dp[j] + cost(j, i) for j in range(g - 1, i))
        dp = nd
    return dp[n]
def mailboxb(houses, k):
    best = INF
    for boxes in combinations(range(1, 31), k):
        best = min(best, sum(min(abs(x - b) for b in boxes) for x in houses))
    return best
check(mailbox, mailboxb, lambda: (lambda hs: [hs, ri(1, min(3, len(hs)))])(R.sample(range(1, 31), ri(1, 7))), 150)
P(1478, "minDistance", [["houses", "number[]"], ["k", "number"]], "number",
"""Houses stand on a number line at the distinct positions `houses[i]`. Place `k` mailboxes at any integer positions. Each house uses its nearest mailbox. Return the minimum possible sum of the distances from every house to its nearest mailbox.

Constraints: 1 ≤ k ≤ houses.length ≤ 100, 1 ≤ houses[i] ≤ 10⁴, all houses[i] are distinct.""", mailbox,
 [[[1, 4, 8, 10, 20], 3], [[2, 3, 5, 12, 18], 2], [[7], 1], [[3, 6, 9], 3], [[1, 2, 3, 4, 100], 1]] +
 [(lambda hs: [hs, ri(1, len(hs))])(R.sample(range(1, 10001), ri(5, 60))) for _ in range(4)] + [[R.sample(range(1, 10001), 100), 10], [R.sample(range(1, 10001), 100), 50]])

# ---------------- 1687 ----------------
def boxes_(boxes, portsCount, maxBoxes, maxWeight):
    n = len(boxes); C = [0] * (n + 1); W = [0] * (n + 1)
    for i in range(n):
        C[i + 1] = C[i] + (1 if i and boxes[i][0] != boxes[i - 1][0] else 0)
        W[i + 1] = W[i] + boxes[i][1]
    dp = [0] * (n + 1); dq = deque([0]); g = lambda j: dp[j] - C[j + 1]
    for i in range(1, n + 1):
        while dq and (i - dq[0] > maxBoxes or W[i] - W[dq[0]] > maxWeight): dq.popleft()
        dp[i] = g(dq[0]) + C[i] + 2
        if i < n:
            while dq and g(dq[-1]) >= g(i): dq.pop()
            dq.append(i)
    return dp[n]
def boxesb(boxes, portsCount, maxBoxes, maxWeight):
    n = len(boxes); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        for j in range(i):
            seg = boxes[j:i]
            if len(seg) <= maxBoxes and sum(b[1] for b in seg) <= maxWeight:
                trips = 2 + sum(1 for t in range(1, len(seg)) if seg[t][0] != seg[t - 1][0])
                dp[i] = min(dp[i], dp[j] + trips)
    return dp[n]
def mkship(n, P_, MB, MW):
    return [[[ri(1, P_), ri(1, MW)] for _ in range(n)], P_, MB, MW]
check(boxes_, boxesb, lambda: mkship(ri(1, 9), ri(1, 3), ri(1, 4), ri(1, 8)))
P(1687, "boxDelivering", [["boxes", "number[][]"], ["portsCount", "number"], ["maxBoxes", "number"], ["maxWeight", "number"]], "number",
"""Boxes wait in storage in a fixed order; `boxes[i] = [port, weight]` says box `i` goes to port `port` (ports are numbered 1 to `portsCount`). A ship delivers them in that same order. On each run it loads the next group of boxes from the front of the queue — at most `maxBoxes` boxes with total weight at most `maxWeight` — then sails to each box's port in order, unloading it. Sailing from one place to a different place counts as one trip; consecutive boxes for the same port need no extra trip. After unloading its last box of the run, the ship sails back to storage (one more trip).

Return the minimum total number of trips needed to deliver every box.

Constraints: 1 ≤ boxes.length ≤ 1500, 1 ≤ portsCount, maxBoxes ≤ 1500, 1 ≤ weight ≤ maxWeight ≤ 10⁵.""", boxes_,
 [[[[1, 1], [2, 1], [1, 1]], 2, 3, 3], [[[1, 2], [3, 3], [3, 1], [3, 1], [2, 4]], 3, 3, 6], [[[1, 4], [1, 2], [2, 1], [2, 1], [3, 2], [3, 4]], 3, 6, 7],
  [[[1, 5]], 1, 1, 5], [[[2, 1], [2, 1], [2, 1], [2, 1]], 2, 4, 4], [[[1, 1], [2, 1], [1, 1], [2, 1]], 2, 1, 100]] +
 [mkship(ri(10, 80), ri(1, 5), ri(1, 10), ri(5, 30)) for _ in range(4)] + [mkship(1500, 3, 50, 1000), mkship(1500, 1500, 1500, 100000)])

# ---------------- 1959 ----------------
def waste(nums, k):
    n = len(nums); pre = [0] + list(accumulate(nums)); segs = min(k + 1, n)
    cost = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        m = 0
        for j in range(i + 1, n + 1):
            m = max(m, nums[j - 1]); cost[i][j] = m * (j - i) - (pre[j] - pre[i])
    dp = [cost[0][i] for i in range(n + 1)]
    for g in range(2, segs + 1):
        nd = dp[:]
        for i in range(g, n + 1):
            nd[i] = min(dp[j] + cost[j][i] for j in range(g - 1, i))
        dp = nd
    return dp[n]
def wasteb(nums, k):
    best = INF
    for p in parts(len(nums)):
        if len(p) <= k + 1: best = min(best, sum(max(nums[l:r]) * (r - l) - sum(nums[l:r]) for l, r in p))
    return best
check(waste, wasteb, lambda: (lambda a: [a, ri(0, len(a) - 1)])(arr(ri(1, 8), 1, 20)))
P(1959, "minSpaceWastedKResizing", [["nums", "number[]"], ["k", "number"]], "number",
"""You run a dynamic array over time. At moment `t` it must hold `nums[t]` elements, so its capacity at that moment must be at least `nums[t]`; the waste at moment `t` is capacity minus `nums[t]`. You pick any starting capacity, and you may change the capacity (to any value) at most `k` times in total, with each change taking effect from some moment on. Return the minimum possible total waste over all moments.

Constraints: 1 ≤ nums.length ≤ 200, 1 ≤ nums[i] ≤ 10⁶, 0 ≤ k ≤ nums.length − 1.""", waste,
 [[[10, 20], 0], [[10, 20, 30], 1], [[10, 20, 15, 30, 20], 2], [[5], 0], [[3, 3, 3, 3], 0], [[1, 9, 1, 9], 3]] +
 [(lambda a: [a, ri(0, len(a) - 1)])(arr(ri(5, 40), 1, 10**6)) for _ in range(4)] + [[arr(200, 1, 10**6), 15], [arr(200, 1, 10**6), 0]])

# ---------------- 2052 ----------------
def rows(sentence, k):
    L = [len(w) for w in sentence.split(" ")]; n = len(L); dp = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        b = INF; w = -1
        for j in range(i, n):
            w += L[j] + 1
            if w > k: break
            b = min(b, 0 if j == n - 1 else (k - w) ** 2 + dp[j + 1])
        dp[i] = b
    return dp[0]
def rowsb(sentence, k):
    ws = sentence.split(" "); best = INF
    for p in parts(len(ws)):
        lens = [len(" ".join(ws[l:r])) for l, r in p]
        if max(lens) <= k: best = min(best, sum((k - x) ** 2 for x in lens[:-1]))
    return best
def mksent(cnt, mx): return " ".join(word(ri(1, mx), "abcdefg") for _ in range(cnt))
check(rows, rowsb, lambda: [mksent(ri(1, 8), 5), ri(5, 14)])
P(2052, "minimumCost", [["sentence", "string"], ["k", "number"]], "number",
"""`sentence` is made of lowercase words separated by single spaces. Break it into rows between words (keeping word order, never splitting a word) so that every row, counting the single spaces between its words, has length at most `k`. Each row except the last costs `(k − rowLength)²`; the last row is free. Return the minimum total cost.

Constraints: 1 ≤ sentence.length ≤ 5000, 1 ≤ k ≤ 5000, every word is at most k long, no leading or trailing spaces.""", rows,
 [["i love leetcode", 12], ["apples and bananas taste great", 7], ["a", 5], ["ab cd ef", 2], ["hello world", 11], ["aa bb cc dd", 5]] +
 [[mksent(ri(5, 30), 6), ri(6, 20)] for _ in range(4)] + [[mksent(800, 5), 40], [mksent(600, 6), 200]])

# ---------------- 2369 ----------------
def vpart(nums):
    n = len(nums); dp = [True] + [False] * n
    for i in range(2, n + 1):
        a = nums[i - 1]
        if nums[i - 2] == a and dp[i - 2]: dp[i] = True
        elif i >= 3 and dp[i - 3] and ((nums[i - 3] == nums[i - 2] == a) or (nums[i - 3] + 1 == nums[i - 2] and nums[i - 2] + 1 == a)): dp[i] = True
    return dp[n]
def vpartb(nums):
    def good(s): return (len(s) == 2 and s[0] == s[1]) or (len(s) == 3 and (s[0] == s[1] == s[2] or s[0] + 1 == s[1] == s[2] - 1))
    return any(all(good(nums[l:r]) for l, r in p) for p in parts(len(nums)))
check(vpart, vpartb, lambda: [arr(ri(2, 10), 1, 3)], 300)
P(2369, "validPartition", [["nums", "number[]"]], "boolean",
"""Decide whether `nums` can be cut into runs of consecutive elements such that every run is one of:

- exactly 2 equal elements, like `[5, 5]`;
- exactly 3 equal elements, like `[5, 5, 5]`;
- exactly 3 elements each one greater than the previous, like `[4, 5, 6]`.

Constraints: 2 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁶.""", vpart,
 [[[4, 4, 4, 5, 6]], [[1, 1, 1, 2]], [[3, 3]], [[1, 2]], [[1, 2, 3]], [[3, 2, 1]], [[2, 2, 2, 2, 2]]] +
 [[arr(ri(5, 30), 1, 3)] for _ in range(5)] + [[[x for v in range(1, 1200) for x in ([v, v] if v % 3 else [v, v + 1, v + 2])]], [[7] * 4000 + [8]]])

# ---------------- 2436 ----------------
def gsplit(nums):
    cnt = 1; g = 0
    for x in nums:
        g2 = math.gcd(g, x)
        if g2 == 1: cnt += 1; g = x
        else: g = g2
    return cnt
def gsplitb(nums):
    return min(len(p) for p in parts(len(nums)) if all(reduce(math.gcd, nums[l:r]) > 1 for l, r in p))
check(gsplit, gsplitb, lambda: [arr(ri(1, 9), 2, 30)])
P(2436, "minimumSplits", [["nums", "number[]"]], "number",
"""Cut `nums` into runs of consecutive elements so that the greatest common divisor of every run is greater than 1. Return the minimum number of runs.

Constraints: 1 ≤ nums.length ≤ 2000, 2 ≤ nums[i] ≤ 10⁹.""", gsplit,
 [[[12, 6, 3, 14, 8]], [[4, 12, 6, 14]], [[7]], [[2, 3, 5, 7]], [[6, 10, 15]], [[30, 42, 70, 105]]] +
 [[arr(ri(5, 50), 2, 60)] for _ in range(4)] + [[arr(1500, 2, 10**9)], [[R.choice([2, 4, 6, 8]) * ri(1, 10**8) for _ in range(1500)]]])

# ---------------- 2463 ----------------
def robots(robot, factory):
    rb = sorted(robot); fs = sorted(factory); R_ = len(rb)
    dp = [0] + [INF] * R_   # dp[i]: first i robots fixed using factories so far
    for pos, lim in fs:
        nd = dp[:]
        for i in range(1, R_ + 1):
            d = 0
            for t in range(1, min(lim, i) + 1):
                d += abs(rb[i - t] - pos)
                v = dp[i - t] + d
                if v < nd[i]: nd[i] = v
        dp = nd
    return dp[R_]
def robotsb(robot, factory):
    best = INF
    for asg in product(range(len(factory)), repeat=len(robot)):
        c = Counter(asg)
        if all(c[f] <= factory[f][1] for f in c):
            best = min(best, sum(abs(robot[i] - factory[asg[i]][0]) for i in range(len(robot))))
    return best
def mkrob(r, f, span):
    pos = R.sample(range(-span, span + 1), r + f); rb = pos[:r]
    lims = [0] * f
    for _ in range(r): lims[ri(0, f - 1)] += 1
    for i in range(f):
        lims[i] = min(r, lims[i] + ri(0, 2))
    return [rb, [[pos[r + i], lims[i]] for i in range(f)]]
check(robots, robotsb, lambda: mkrob(ri(1, 5), ri(1, 4), 15), 150)
P(2463, "minimumTotalDistance", [["robot", "number[]"], ["factory", "number[][]"]], "number",
"""Robots and factories sit on a number line. `robot[i]` is a robot's position; `factory[j] = [position, limit]` describes a factory that can repair at most `limit` robots. All positions are distinct. Each robot must travel to some factory to be repaired; its travel cost is the distance it moves. The limits are large enough that every robot can be repaired. Return the minimum total distance travelled by all robots.

Constraints: 1 ≤ robot.length, factory.length ≤ 100, −10⁹ ≤ positions ≤ 10⁹, 0 ≤ limit ≤ robot.length.""", robots,
 [[[0, 4, 6], [[2, 2], [6, 2]]], [[1, -1], [[-2, 1], [2, 1]]], [[5], [[9, 1]]], [[1, 2, 3], [[10, 3], [0, 0]]], [[-5, 5], [[0, 2]]]] +
 [mkrob(ri(3, 20), ri(1, 10), 100) for _ in range(4)] + [mkrob(100, 100, 10**9), mkrob(100, 30, 10**9)])

# ---------------- 2464 ----------------
def vsplit(nums):
    n = len(nums); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        b = nums[i - 1]
        for j in range(i):
            if dp[j] + 1 < dp[i] and math.gcd(nums[j], b) > 1: dp[i] = dp[j] + 1
    return -1 if dp[n] == INF else dp[n]
def vsplitb(nums):
    v = [len(p) for p in parts(len(nums)) if all(math.gcd(nums[l], nums[r - 1]) > 1 for l, r in p)]
    return min(v) if v else -1
check(vsplit, vsplitb, lambda: [arr(ri(1, 9), 1, 20)])
P(2464, "validSubarraySplit", [["nums", "number[]"]], "number",
"""Cut `nums` into runs of consecutive elements so that, in every run, the greatest common divisor of the run's first and last element is greater than 1 (for a run of one element, that element itself must be greater than 1). Return the minimum number of runs, or `-1` if no such cut exists.

Constraints: 1 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁵.""", vsplit,
 [[[2, 6, 3, 4, 3]], [[3, 5]], [[1, 2, 1]], [[1]], [[6]], [[2, 3, 5, 7, 2]]] +
 [[arr(ri(5, 60), 1, 30)] for _ in range(4)] + [[arr(1000, 1, 10**5)], [[R.choice([3, 5, 7, 11, 13]) for _ in range(1000)]]])

# ---------------- 2478 ----------------
PR = set("2357")
def beaut(s, k, minLength):
    n = len(s)
    if s[0] not in PR or s[-1] in PR: return 0
    # valid boundary positions p (0<p<n): s[p-1] non-prime, s[p] prime
    okb = [p == 0 or p == n or (s[p - 1] not in PR and s[p] in PR) for p in range(n + 1)]
    dp = [1] + [0] * n   # dp[p]: ways to split s[:p] into g parts, p a boundary
    for g in range(1, k + 1):
        nd = [0] * (n + 1); acc = 0
        for p in range(1, n + 1):
            q = p - minLength
            if q >= 0 and okb[q]: acc = (acc + dp[q]) % MOD
            if okb[p]: nd[p] = acc
        dp = nd
    return dp[n]
def beautb(s, k, m):
    c = 0
    for p in parts(len(s)):
        if len(p) == k and all(r - l >= m and s[l] in PR and s[r - 1] not in PR for l, r in p): c += 1
    return c % MOD
def mkb(n): return "".join(R.choice("123456789") for _ in range(n))
check(beaut, beautb, lambda: [R.choice(["2", "3", "5", "7"]) + mkb(ri(0, 8)) + R.choice("14689"), ri(1, 4), ri(1, 3)], 300)
P(2478, "beautifulPartitions", [["s", "string"], ["k", "number"], ["minLength", "number"]], "number",
"""`s` is a string of digits `1`–`9`. Call `2`, `3`, `5`, `7` the prime digits. Count the ways to cut `s` into exactly `k` non-empty consecutive pieces such that every piece has length at least `minLength`, starts with a prime digit, and ends with a non-prime digit. Return the count modulo 10⁹ + 7.

Constraints: 1 ≤ k, minLength ≤ s.length ≤ 1000, s consists of digits 1 to 9.""", beaut,
 [["23542185131", 3, 2], ["23542185131", 3, 3], ["3312958", 3, 1], ["1", 1, 1], ["21", 1, 2], ["2121", 2, 3], ["2", 1, 1]] +
 [[R.choice("2357") + mkb(ri(10, 40)) + R.choice("14689"), ri(1, 6), ri(1, 4)] for _ in range(4)] +
 [["".join(R.choice("2357") + R.choice("1469") for _ in range(500)), 100, 2], ["2" + mkb(998) + "9", 30, 5]])

# ---------------- 2522 ----------------
def kpart(s, k):
    cnt = 1; cur = 0
    for ch in s:
        d = int(ch)
        if d > k: return -1
        if cur * 10 + d > k: cnt += 1; cur = d
        else: cur = cur * 10 + d
    return cnt
def kpartb(s, k):
    v = [len(p) for p in parts(len(s)) if all(int(s[l:r]) <= k for l, r in p)]
    return min(v) if v else -1
check(kpart, kpartb, lambda: [mkb(ri(1, 9)), ri(1, 400)])
P(2522, "minimumPartition", [["s", "string"], ["k", "number"]], "number",
"""`s` is a string of digits `1`–`9`. Cut it into consecutive non-empty pieces so that each piece, read as a decimal number, is at most `k`. Return the minimum number of pieces, or `-1` if it cannot be done.

Constraints: 1 ≤ s.length ≤ 15000, 1 ≤ k ≤ 10⁹.""", kpart,
 [["165462", 60], ["238182", 5], ["9", 9], ["9", 8], ["1111", 1], ["123456789", 10**9]] +
 [[mkb(ri(5, 40)), ri(1, 1000)] for _ in range(4)] + [[mkb(15000), ri(10**8, 10**9)], [mkb(15000), 97]])

# ---------------- 2547 ----------------
def splitcost(nums, k):
    n = len(nums); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        cnt = [0] * n; tr = 0; b = INF
        for j in range(i - 1, -1, -1):
            x = nums[j]; cnt[x] += 1
            if cnt[x] == 2: tr += 2
            elif cnt[x] > 2: tr += 1
            v = dp[j] + k + tr
            if v < b: b = v
        dp[i] = b
    return dp[n]
def splitcostb(nums, k):
    best = INF
    for p in parts(len(nums)):
        tot = 0
        for l, r in p:
            c = Counter(nums[l:r]); tot += k + sum(v for v in c.values() if v > 1)
        best = min(best, tot)
    return best
check(splitcost, splitcostb, lambda: (lambda n: [arr(n, 0, n - 1), ri(1, 6)])(ri(1, 9)))
P(2547, "minCost", [["nums", "number[]"], ["k", "number"]], "number",
"""Cut `nums` into consecutive non-empty pieces. The cost of a piece is `k` plus the number of elements in it whose value appears at least twice in that piece (count every copy). For example, in the piece `[1, 2, 1, 3, 3, 3]` five elements have repeated values. Return the minimum total cost of the pieces.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] < nums.length, 1 ≤ k ≤ 10⁹.""", splitcost,
 [[[1, 2, 1, 2, 1, 3, 3], 2], [[1, 2, 1, 2, 1], 2], [[1, 2, 1, 2, 1], 5], [[0], 7], [[0, 0, 0, 0], 1], [[0, 1, 2, 3], 3]] +
 [(lambda n: [arr(n, 0, n - 1), ri(1, 10)])(ri(5, 60)) for _ in range(4)] + [[arr(700, 0, 20), 5], [arr(700, 0, 699), 10**9]])

# ---------------- 2707 ----------------
def extra(s, dictionary):
    ws = set(dictionary); n = len(s); dp = [0] * (n + 1)
    for i in range(n - 1, -1, -1):
        dp[i] = 1 + dp[i + 1]
        for j in range(i + 1, n + 1):
            if s[i:j] in ws: dp[i] = min(dp[i], dp[j])
    return dp[0]
def extrab(s, dictionary):
    ws = set(dictionary)
    return min(sum(r - l for l, r in p if s[l:r] not in ws) for p in parts(len(s)))
check(extra, extrab, lambda: [word(ri(1, 10), "abc"), mkdict("abc", ri(1, 6), 3)])
P(2707, "minExtraChar", [["s", "string"], ["dictionary", "string[]"]], "number",
"""Choose some non-overlapping substrings of `s`, each equal to a word in `dictionary` (words may be reused). Every character of `s` not covered by a chosen substring is *left over*. Return the minimum number of left-over characters.

Constraints: 1 ≤ s.length ≤ 50, 1 ≤ dictionary.length ≤ 50, 1 ≤ dictionary[i].length ≤ 50, lowercase letters only, dictionary words are distinct.""", extra,
 [["leetscode", ["leet", "code", "leetcode"]], ["sayhelloworld", ["hello", "world"]], ["abc", ["d"]], ["a", ["a"]], ["aaaa", ["aa", "aaa"]], ["abab", ["ab", "ba", "aba"]]] +
 [[word(ri(10, 50), "abc"), mkdict("abc", ri(3, 20), 5)] for _ in range(4)] + [[word(50, "ab"), mkdict("ab", 50, 8)], ["a" * 50, ["b", "aab"]]])

# ---------------- 2767 ----------------
P5 = {bin(5 ** e)[2:] for e in range(8)}
def beaut5(s):
    n = len(s); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        for j in range(i):
            if s[j:i] in P5: dp[i] = min(dp[i], dp[j] + 1)
    return -1 if dp[n] == INF else dp[n]
def beaut5b(s):
    def good(t):
        if t[0] == "0": return False
        v = int(t, 2)
        while v % 5 == 0: v //= 5
        return v == 1
    v = [len(p) for p in parts(len(s)) if all(good(s[l:r]) for l, r in p)]
    return min(v) if v else -1
check(beaut5, beaut5b, lambda: [word(ri(1, 12), "01")], 300)
def mk5(cnt): return "".join(R.choice(["1", "101", "11001", "1111101"]) for _ in range(cnt))
P(2767, "minimumBeautifulSubstrings", [["s", "string"]], "number",
"""`s` is a binary string. A piece of it is *good* if it has no leading zero and, read as a binary number, equals a power of 5 (1, 5, 25, …). Cut `s` into good pieces and return the minimum number of pieces, or `-1` if that is impossible.

Constraints: 1 ≤ s.length ≤ 15, s consists of 0s and 1s.""", beaut5,
 [["1011"], ["111"], ["0"], ["1"], ["101"], ["10"], ["1111101"], ["110011111101"]] +
 [[mk5(ri(2, 5))[:15]] for _ in range(4)] + [[word(15, "01")] for _ in range(3)] + [["111111111111111"]])

# ---------------- 2911 ----------------
def divs_lt(L): return [d for d in range(1, L) if L % d == 0]
def semicost(t):
    L = len(t); best = INF
    for d in divs_lt(L):
        c = 0
        for r in range(d):
            g = t[r::d]; m = len(g)
            for a in range(m // 2):
                if g[a] != g[m - 1 - a]: c += 1
        best = min(best, c)
    return best
def semik(s, k):
    n = len(s)
    cost = [[INF] * (n + 1) for _ in range(n + 1)]
    for i in range(n):
        for j in range(i + 2, n + 1): cost[i][j] = semicost(s[i:j])
    dp = [0] + [INF] * n
    for g in range(1, k + 1):
        nd = [INF] * (n + 1)
        for i in range(2 * g, n + 1):
            nd[i] = min(dp[j] + cost[j][i] for j in range(2 * (g - 1), i - 1))
        dp = nd
    return dp[n]
def semikb(s, k):
    def sc(t):
        L = len(t); b = INF
        for d in range(1, L):
            if L % d: continue
            ch = 0
            for i in range(L):
                # partner of position i within its residue class
                r, q = i % d, i // d; m = L // d; j = r + (m - 1 - q) * d
                if i < j and t[i] != t[j]: ch += 1
            b = min(b, ch)
        return b
    return min(sum(sc(s[l:r]) for l, r in p) for p in parts(len(s)) if len(p) == k)
check(semik, semikb, lambda: (lambda s: [s, ri(1, len(s) // 2)])(word(ri(2, 10), "abc")), 200)
P(2911, "minimumChanges", [["s", "string"], ["k", "number"]], "number",
"""A string `t` of length `L` is *semi-palindromic* if there is a divisor `d` of `L` with `1 ≤ d < L` such that, for every remainder `r` in `0..d−1`, the characters at indices `r, r+d, r+2d, …` read the same forwards and backwards. (A single character is never semi-palindromic, since no such `d` exists.)

Cut `s` into exactly `k` non-empty consecutive pieces, then change as few characters as possible so that every piece becomes semi-palindromic. Return the minimum number of characters that must be changed.

Constraints: 2 ≤ s.length ≤ 80, 1 ≤ k ≤ s.length / 2, lowercase letters only.""", semik,
 [["abcac", 2], ["abcdef", 2], ["aabbaa", 3], ["ab", 1], ["abab", 1], ["abcd", 2], ["aaaa", 2]] +
 [(lambda s: [s, ri(1, len(s) // 2)])(word(ri(5, 30), "abc")) for _ in range(4)] + [[word(80, "abcd"), 5], [word(80, "ab"), 20]])

# ---------------- 2945 ----------------
def maxlen(nums):
    n = len(nums); pre = [0] + list(accumulate(nums))
    dp = [0] * (n + 1); last = [0] * (n + 1); dq = deque([0]); best_j = 0
    for i in range(1, n + 1):
        while dq and pre[dq[0]] + last[dq[0]] <= pre[i]: best_j = dq.popleft()
        dp[i] = dp[best_j] + 1; last[i] = pre[i] - pre[best_j]
        key = pre[i] + last[i]
        while dq and pre[dq[-1]] + last[dq[-1]] >= key: dq.pop()
        dq.append(i)
    return dp[n]
def maxlenb(nums):
    best = 0
    for p in parts(len(nums)):
        s = [sum(nums[l:r]) for l, r in p]
        if all(s[i] <= s[i + 1] for i in range(len(s) - 1)): best = max(best, len(s))
    return best
check(maxlen, maxlenb, lambda: [arr(ri(1, 10), 1, 10)], 400)
P(2945, "findMaximumLength", [["nums", "number[]"]], "number",
"""As many times as you like, pick a non-empty run of consecutive elements of `nums` and replace the whole run by a single element equal to its sum. Return the greatest length the array can have once it is non-decreasing.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵.""", maxlen,
 [[[5, 2, 2]], [[1, 2, 3, 4]], [[4, 3, 2, 6]], [[7]], [[9, 1, 1, 1, 1]], [[1, 1, 1, 1]]] +
 [[arr(ri(5, 60), 1, 20)] for _ in range(4)] + [[arr(4000, 1, 10**5)], [list(range(3000, 0, -1))]])

# ---------------- 3117 ----------------
def andsplit(nums, andValues):
    n, m = len(nums), len(andValues)
    ext = [0] + [INF] * n   # ext[l]: best cost covering nums[:l] with j parts
    for j in range(m):
        t = andValues[j]
        # sparse table over ext
        sp = [ext[:]]; s = 1
        while 2 * s <= n + 1:
            a = sp[-1]; sp.append([min(a[i], a[i + s]) for i in range(n + 2 - 2 * s)]); s *= 2
        def q(lo, hi):
            lv = (hi - lo + 1).bit_length() - 1; a = sp[lv]
            return min(a[lo], a[hi - (1 << lv) + 1])
        new = [INF] * (n + 1); groups = []   # [and, lo, hi] for left endpoints l
        for r in range(n):
            x = nums[r]; ng = []
            for v, lo, hi in groups:
                v &= x
                if ng and ng[-1][0] == v: ng[-1][2] = hi
                else: ng.append([v, lo, hi])
            if ng and ng[-1][0] == x: ng[-1][2] = r
            else: ng.append([x, r, r])
            groups = ng
            for v, lo, hi in groups:
                if v == t:
                    c = q(lo, hi)
                    if c < INF: new[r + 1] = c + x
                    break
        ext = new
    return -1 if ext[n] == INF else ext[n]
def andsplitb(nums, andValues):
    best = INF
    for p in parts(len(nums)):
        if len(p) == len(andValues) and all(reduce(lambda a, b: a & b, nums[l:r]) == andValues[i] for i, (l, r) in enumerate(p)):
            best = min(best, sum(nums[r - 1] for l, r in p))
    return -1 if best == INF else best
def mkand(n, m, hi):
    nums = arr(n, 0, hi)
    cuts = sorted(R.sample(range(1, n), m - 1)) if m > 1 else []
    cuts = [0] + cuts + [n]
    av = [reduce(lambda a, b: a & b, nums[cuts[i]:cuts[i + 1]]) for i in range(m)]
    return [nums, av]
check(andsplit, andsplitb, lambda: (lambda n: mkand(n, ri(1, min(n, 4)), 15) if R.random() < .7 else [arr(n, 0, 7), arr(ri(1, n), 0, 7)])(ri(1, 8)), 300)
P(3117, "minimumValueSum", [["nums", "number[]"], ["andValues", "number[]"]], "number",
"""Cut `nums` into exactly `m = andValues.length` non-empty consecutive pieces so that the bitwise AND of all elements of the `i`-th piece equals `andValues[i]`. The value of a piece is its last element. Return the minimum possible sum of the values of the pieces, or `-1` if no such cut exists.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ andValues.length ≤ min(nums.length, 10), 0 ≤ nums[i], andValues[i] < 10⁵.""", andsplit,
 [[[1, 4, 3, 3, 2], [0, 3, 3, 2]], [[2, 3, 5, 7, 7, 7, 5], [0, 7, 5]], [[1, 2, 3, 4], [2]], [[5], [5]], [[5], [4]], [[7, 7, 7, 7], [7, 7]]] +
 [mkand(ri(8, 40), ri(1, 5), 31) for _ in range(4)] + [mkand(3000, 10, 99999), [arr(3000, 0, 99999), [0] * 10]])

# ---------------- 3144 ----------------
def balparts(s):
    n = len(s); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        cnt = [0] * 26; mx = 0; dist = 0; b = INF
        for j in range(i - 1, -1, -1):
            c = ord(s[j]) - 97
            if cnt[c] == 0: dist += 1
            cnt[c] += 1
            if cnt[c] > mx: mx = cnt[c]
            if mx * dist == i - j and dp[j] + 1 < b: b = dp[j] + 1
        dp[i] = b
    return dp[n]
def balpartsb(s):
    return min(len(p) for p in parts(len(s)) if all(len(set(Counter(s[l:r]).values())) == 1 for l, r in p))
check(balparts, balpartsb, lambda: [word(ri(1, 10), "abc")])
P(3144, "minimumSubstringsInPartition", [["s", "string"]], "number",
"""A string is *balanced* if every character that occurs in it occurs the same number of times. Cut `s` into consecutive non-empty balanced pieces and return the minimum number of pieces.

Constraints: 1 ≤ s.length ≤ 600, lowercase letters only.""", balparts,
 [["fabccddg"], ["abababaccddb"], ["a"], ["aabb"], ["aab"], ["abcabcab"]] +
 [[word(ri(10, 60), "abc")] for _ in range(4)] + [[word(600, "abcdefghijklmnopqrstuvwxyz")], [word(600, "ab")]])

# ---------------- 3213 ----------------
def buildcost(target, words, costs):
    trie = [{}]; endc = [INF]
    for w, c in zip(words, costs):
        u = 0
        for ch in w:
            if ch not in trie[u]: trie[u][ch] = len(trie); trie.append({}); endc.append(INF)
            u = trie[u][ch]
        endc[u] = min(endc[u], c)
    n = len(target); dp = [0] + [INF] * n
    for i in range(n):
        if dp[i] == INF: continue
        u = 0; base = dp[i]
        for j in range(i, n):
            u = trie[u].get(target[j])
            if u is None: break
            if endc[u] < INF and base + endc[u] < dp[j + 1]: dp[j + 1] = base + endc[u]
    return -1 if dp[n] == INF else dp[n]
def buildcostb(target, words, costs):
    n = len(target); dp = [0] + [INF] * n
    for i in range(1, n + 1):
        for w, c in zip(words, costs):
            if len(w) <= i and target[i - len(w):i] == w: dp[i] = min(dp[i], dp[i - len(w)] + c)
    return -1 if dp[n] == INF else dp[n]
def mkbc(n, cnt, mx, abc):
    t = word(n, abc); ws = []
    for _ in range(cnt):
        if R.random() < .7:
            i = ri(0, n - 1); ws.append(t[i:i + ri(1, mx)])
        else: ws.append(word(ri(1, mx), abc))
    return [t, ws, arr(cnt, 1, 1000)]
check(buildcost, buildcostb, lambda: mkbc(ri(1, 10), ri(1, 6), 4, "ab"))
P(3213, "minimumCost", [["target", "string"], ["words", "string[]"], ["costs", "number[]"]], "number",
"""Start with an empty string. In one step you may append `words[i]` to it, paying `costs[i]`; any word may be used any number of times. Return the minimum total cost to build exactly `target`, or `-1` if it cannot be built.

Constraints: 1 ≤ target.length ≤ 3000, 1 ≤ words.length = costs.length ≤ 300, 1 ≤ words[i].length ≤ target.length, total length of words ≤ 3000, 1 ≤ costs[i] ≤ 10⁴, lowercase letters only (words may repeat).""", buildcost,
 [["abcdef", ["abdef", "abc", "d", "def", "ef"], [100, 1, 1, 10, 5]], ["aaaa", ["z", "zz", "zzz"], [1, 10, 100]], ["aaa", ["a", "aa", "a"], [3, 4, 1]],
  ["x", ["x"], [7]], ["ab", ["a"], [1]]] +
 [mkbc(ri(10, 60), ri(3, 15), 5, "abc") for _ in range(4)] + [mkbc(3000, 300, 10, "ab"), ["a" * 3000, ["a", "aa", "aaaaa", "a" * 30], [5, 9, 20, 100]]])

dump(__file__)

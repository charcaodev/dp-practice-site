from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 23 Merge k Sorted Lists ----------------
def mergeKLists(lists):
    h = [(l[0], i, 0) for i, l in enumerate(lists) if l]
    heapq.heapify(h); out = []
    while h:
        v, i, j = heapq.heappop(h); out.append(v)
        if j + 1 < len(lists[i]): heapq.heappush(h, (lists[i][j + 1], i, j + 1))
    return out
def mk_b(lists): return sorted(x for l in lists for x in l)
def mkCase(k, m, lo, hi): return [sorted(arr(ri(0, m), lo, hi)) for _ in range(k)]
check(mergeKLists, mk_b, lambda: [mkCase(ri(0, 5), 5, -10, 10)])
P(23, "mergeKLists", [["lists", "number[][]"]], "number[]",
"""You are given `k` lists of integers, each sorted in non-decreasing order (think of each one as a sorted linked list, given here as an array of its values). Merge them all into one sorted list and return its values.

A good solution uses a min-heap of the current heads and runs in O(N log k) for N values in total.

Constraints: 0 ≤ k ≤ 300, 0 ≤ lists[i].length ≤ 50, total values ≤ 2000, -10⁴ ≤ value ≤ 10⁴, each list is sorted.""", mergeKLists,
 [[[[1, 4, 5], [1, 3, 4], [2, 6]]], [[]], [[[], [-2, 0]]], [[[], [], []]], [[[7]]], [[[1, 1, 1], [1, 1]]]]
 + [[mkCase(ri(1, 20), 10, -100, 100)] for _ in range(3)] + [[mkCase(300, 12, -10**4, 10**4)]])

# ---------------- 215 Kth Largest Element ----------------
def findKthLargest(nums, k):
    h = nums[:k]; heapq.heapify(h)
    for x in nums[k:]:
        if x > h[0]: heapq.heapreplace(h, x)
    return h[0]
check(findKthLargest, lambda a, k: sorted(a)[-k], lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 10), -5, 5)))
P(215, "findKthLargest", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the `k`-th largest value of `nums` in sorted order (counting duplicates, so it is the value at position `k` when the array is sorted from largest to smallest). Try to do better than sorting the whole array.

Constraints: 1 ≤ k ≤ nums.length ≤ 3000, -10⁴ ≤ nums[i] ≤ 10⁴.""", findKthLargest,
 [[[3, 2, 1, 5, 6, 4], 2], [[3, 2, 3, 1, 2, 4, 5, 5, 6], 4], [[-1], 1], [[2, 2, 2], 3], [[1, 9], 1]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(1, 200), -100, 100)) for _ in range(3)]
 + [[arr(3000, -10**4, 10**4), 1500], [arr(2500, -10**4, 10**4), 1]])

# ---------------- 218 The Skyline Problem ----------------
def getSkyline(buildings):
    xs = sorted({x for l, r, _ in buildings for x in (l, r)})
    h = [(0, float("inf"))]; i = 0; res = []
    for x in xs:
        while i < len(buildings) and buildings[i][0] <= x:
            heapq.heappush(h, (-buildings[i][2], buildings[i][1])); i += 1
        while h[0][1] <= x: heapq.heappop(h)
        y = -h[0][0]
        if not res or res[-1][1] != y: res.append([x, y])
    return res
def sky_b(buildings):
    xs = sorted({x for l, r, _ in buildings for x in (l, r)}); res = []
    for x in xs:
        y = max([hh for l, r, hh in buildings if l <= x < r], default=0)
        if not res or res[-1][1] != y: res.append([x, y])
    return res
def skyCase(n, X, H):
    b = []
    for _ in range(n):
        l = ri(0, X - 1); b.append([l, ri(l + 1, X), ri(1, H)])
    return [sorted(b)]
check(getSkyline, sky_b, lambda: skyCase(ri(1, 6), 12, 6))
P(218, "getSkyline", [["buildings", "number[][]"]], "number[][]",
"""Each building is a rectangle `[left, right, height]` standing on flat ground at height 0, covering x from `left` to `right`. The buildings are sorted by `left`. The skyline is the outline of their union seen from far away.

Return the skyline as its key points `[x, y]`, sorted by `x`: each key point is the left end of a horizontal segment of the outline at height `y`, placed where the height changes. The last key point has `y = 0` and marks where the rightmost building ends. Consecutive key points never have the same height (merge such segments).

Constraints: 1 ≤ buildings.length ≤ 1500, 0 ≤ left < right ≤ 10⁶, 1 ≤ height ≤ 10⁶, buildings sorted by left.""", getSkyline,
 [[[[2, 9, 10], [3, 7, 15], [5, 12, 12], [15, 20, 10], [19, 24, 8]]], [[[0, 2, 3], [2, 5, 3]]], [[[1, 5, 4], [1, 5, 6]]], [[[0, 1, 1]]],
  [[[1, 10, 5], [2, 3, 5], [4, 6, 2]]]]
 + [skyCase(ri(2, 30), 60, 20) for _ in range(3)] + [skyCase(1500, 10**6, 10**6)])

# ---------------- 347 Top K Frequent Elements ----------------
def topKFrequent(nums, k):
    c = Counter(nums)
    return [x for x, _ in heapq.nlargest(k, c.items(), key=lambda t: t[1])]
def tkCase(n, lo, hi):
    a = arr(n, lo, hi); f = sorted(Counter(a).values(), reverse=True)
    ks = [i + 1 for i in range(len(f)) if i + 1 == len(f) or f[i] > f[i + 1]]
    return [a, R.choice(ks)]
for _ in range(200):
    a, k = tkCase(ri(1, 12), 0, 5); c = Counter(a)
    assert sorted(topKFrequent(a, k)) == sorted(x for x in c if sum(1 for y in c if c[y] > c[x]) < k)
P(347, "topKFrequent", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Return the `k` values that occur most often in `nums`, in any order. The tests guarantee the answer is unique: the `k`-th most frequent value is strictly more frequent than every value left out.

Aim for better than O(n log n).

Constraints: 1 ≤ nums.length ≤ 3000, -10⁴ ≤ nums[i] ≤ 10⁴, 1 ≤ k ≤ number of distinct values, answer unique.""", topKFrequent,
 [[[1, 1, 1, 2, 2, 3], 2], [[4], 1], [[5, 6, 5, 7, 6, 5], 1], [[2, 2, 3, 3], 2]]
 + [tkCase(ri(5, 100), 0, 20) for _ in range(4)] + [tkCase(2500, -10**4, 10**4), tkCase(3000, -50, 50)], cmp="sorted")

# ---------------- 355 Design Twitter ----------------
def twitter(ops, args):
    posts = defaultdict(list); fol = defaultdict(set); t = 0; out = []
    for op, a in zip(ops, args):
        if op == "postTweet": posts[a[0]].append((t, a[1])); t += 1
        elif op == "follow":
            if a[0] != a[1]: fol[a[0]].add(a[1])
        elif op == "unfollow": fol[a[0]].discard(a[1])
        elif op == "getNewsFeed":
            us = fol[a[0]] | {a[0]}
            out.append([tid for _, tid in heapq.nlargest(10, (p for u in us for p in posts[u][-10:]))])
    return out
def tw_b(ops, args):
    allp = []; fol = set(); out = []
    for op, a in zip(ops, args):
        if op == "postTweet": allp.append((a[0], a[1]))
        elif op == "follow": fol.add((a[0], a[1]))
        elif op == "unfollow": fol.discard((a[0], a[1]))
        elif op == "getNewsFeed":
            out.append([tid for u, tid in reversed(allp) if u == a[0] or (a[0], u) in fol][:10])
    return out
def twCase(m, U):
    ops, args = ["Twitter"], [[]]; ids = R.sample(range(1, 10**4 + 1), m)
    for i in range(m):
        r = R.random(); u = ri(1, U)
        if r < .4: ops.append("postTweet"); args.append([u, ids[i]])
        elif r < .6: ops.append("follow"); args.append([u, ri(1, U)])
        elif r < .7: ops.append("unfollow"); args.append([u, ri(1, U)])
        else: ops.append("getNewsFeed"); args.append([u])
    return [ops, args]
check(twitter, tw_b, lambda: twCase(ri(1, 40), 4))
P(355, "twitter", [["ops", "string[]"], ["args", "number[][]"]], "number[][]",
"""Simulate a tiny social network. `ops[0]` is `"Twitter"` (with `args[0] = []`) and creates an empty network. Each later operation uses its arguments from `args` at the same index:

- `"postTweet"` `[userId, tweetId]`: the user posts a tweet. Tweet ids are all different.
- `"follow"` `[followerId, followeeId]`: the follower starts following the followee. Following yourself or someone you already follow changes nothing.
- `"unfollow"` `[followerId, followeeId]`: the follower stops following the followee (nothing happens if they were not following).
- `"getNewsFeed"` `[userId]`: output the ids of the 10 most recent tweets posted by the user or by anyone the user currently follows, most recent first (fewer if there are fewer such tweets).

Return the outputs of the `"getNewsFeed"` operations, in order.

Constraints: 1 ≤ ops.length ≤ 700, 1 ≤ userId ≤ 50, 1 ≤ tweetId ≤ 10⁴.""", twitter,
 [[["Twitter", "postTweet", "getNewsFeed", "follow", "postTweet", "getNewsFeed", "unfollow", "getNewsFeed"], [[], [1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]],
  [["Twitter", "getNewsFeed"], [[], [3]]],
  [["Twitter", "postTweet", "follow", "unfollow", "getNewsFeed"], [[], [1, 7], [1, 1], [1, 1], [1]]]]
 + [twCase(ri(10, 60), 4) for _ in range(3)] + [twCase(400, 3), twCase(700, 50)])

# ---------------- 358 Rearrange String k Distance Apart ----------------
def rearrangeString(s, k):
    if k <= 1: return True
    h = [(-c, ch) for ch, c in Counter(s).items()]; heapq.heapify(h)
    wait = deque(); n = 0
    while h:
        c, ch = heapq.heappop(h); n += 1
        wait.append((c + 1, ch))
        if len(wait) >= k:
            c2, ch2 = wait.popleft()
            if c2 < 0: heapq.heappush(h, (c2, ch2))
    return n == len(s)
def rs_b(s, k):
    for p in set(permutations(s)):
        if all(p[i] != p[j] for i in range(len(p)) for j in range(i + 1, min(len(p), i + k))): return True
    return False
check(rearrangeString, rs_b, lambda: [word(ri(1, 7), "abcd"), ri(0, 4)], 150)
P(358, "rearrangeString", [["s", "string"], ["k", "number"]], "boolean",
"""Decide whether the letters of `s` can be rearranged so that any two equal letters are at least `k` positions apart (positions `i < j` holding the same letter must satisfy `j - i ≥ k`). Return `true` if such an arrangement exists, `false` otherwise. With `k ≤ 1` every arrangement works.

Constraints: 1 ≤ s.length ≤ 1.2·10⁴, s has lowercase English letters, 0 ≤ k ≤ s.length.""", rearrangeString,
 [["aabbcc", 3], ["aaabc", 3], ["aaadbbcc", 2], ["a", 0], ["aa", 2], ["ab", 2], ["abab", 3]]
 + [[word(ri(5, 40), "abcde"), ri(0, 6)] for _ in range(4)]
 + [[word(12000, AZ), 26], [word(12000, AZ), 28], ["a" * 1000 + word(9000, "bcdefgh"), 8]])

# ---------------- 373 Find K Pairs with Smallest Sums ----------------
def kSmallestPairs(nums1, nums2, k):
    h = [(nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))]; heapq.heapify(h); out = []
    while len(out) < k:
        s, i, j = heapq.heappop(h); out.append(s)
        if j + 1 < len(nums2): heapq.heappush(h, (nums1[i] + nums2[j + 1], i, j + 1))
    return out
def ksp_b(a, b, k): return sorted(x + y for x in a for y in b)[:k]
def kspCase(n, m, lo, hi, K):
    a, b = sorted(arr(n, lo, hi)), sorted(arr(m, lo, hi)); return [a, b, ri(1, min(K, n * m))]
check(kSmallestPairs, ksp_b, lambda: kspCase(ri(1, 6), ri(1, 6), -10, 10, 40))
P(373, "kSmallestPairs", [["nums1", "number[]"], ["nums2", "number[]"], ["k", "number"]], "number[]",
"""`nums1` and `nums2` are sorted in non-decreasing order. A pair takes one element from each array, `(nums1[i], nums2[j])`; pairs with different index pairs `(i, j)` count as different even if their values match. Find the `k` pairs with the smallest sums, and return their sums in non-decreasing order (several sets of pairs may qualify, but their sums are always the same).

Constraints: 1 ≤ nums1.length, nums2.length ≤ 1000, -10⁵ ≤ values ≤ 10⁵, both sorted, 1 ≤ k ≤ min(nums1.length · nums2.length, 1000).""", kSmallestPairs,
 [[[1, 7, 11], [2, 4, 6], 3], [[1, 1, 2], [1, 2, 3], 2], [[1, 2], [3], 2], [[5], [5], 1]]
 + [kspCase(ri(2, 30), ri(2, 30), -50, 50, 100) for _ in range(3)]
 + [kspCase(1000, 1000, -10**5, 10**5, 1000)[:2] + [1000], [list(range(1000)), [0] * 900, 1000]])

# ---------------- 407 Trapping Rain Water II ----------------
def trapRainWater(heightMap):
    m, n = len(heightMap), len(heightMap[0]); seen = [[False] * n for _ in range(m)]; h = []
    for i in range(m):
        for j in range(n):
            if i in (0, m - 1) or j in (0, n - 1): heapq.heappush(h, (heightMap[i][j], i, j)); seen[i][j] = True
    tot = 0
    while h:
        lv, i, j = heapq.heappop(h)
        for x, y in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= x < m and 0 <= y < n and not seen[x][y]:
                seen[x][y] = True; v = heightMap[x][y]
                tot += max(0, lv - v); heapq.heappush(h, (max(lv, v), x, y))
    return tot
def trw_b(g):
    m, n = len(g), len(g[0]); INF = 10**9
    w = [[g[i][j] if i in (0, m - 1) or j in (0, n - 1) else INF for j in range(n)] for i in range(m)]
    ch = True
    while ch:
        ch = False
        for i in range(1, m - 1):
            for j in range(1, n - 1):
                v = max(g[i][j], min(w[i + 1][j], w[i - 1][j], w[i][j + 1], w[i][j - 1]))
                if v < w[i][j]: w[i][j] = v; ch = True
    return sum(w[i][j] - g[i][j] for i in range(m) for j in range(n))
check(trapRainWater, trw_b, lambda: [grid(ri(1, 6), ri(1, 6), 0, 6)])
P(407, "trapRainWater", [["heightMap", "number[][]"]], "number",
"""`heightMap[i][j]` is the height of a unit square column in an `m × n` grid. Rain falls and fills the grid; water flows between side-adjacent cells (not diagonally) and spills off the outer border. Return the total volume of water that stays trapped.

Constraints: 1 ≤ m, n ≤ 60, 0 ≤ heightMap[i][j] ≤ 2·10⁴.""", trapRainWater,
 [[[[1, 4, 3, 1, 3, 2], [3, 2, 1, 3, 2, 4], [2, 3, 3, 2, 3, 1]]], [[[3, 3, 3], [3, 0, 3], [3, 3, 3]]], [[[5]]],
  [[[3, 3, 3, 3, 3], [3, 2, 2, 2, 3], [3, 2, 1, 2, 3], [3, 2, 2, 2, 3], [3, 3, 3, 3, 3]]], [[[1, 2], [2, 1]]]]
 + [[grid(ri(3, 15), ri(3, 15), 0, 30)] for _ in range(3)] + [[grid(60, 60, 0, 2 * 10**4)], [grid(50, 50, 0, 9)]])

# ---------------- 420 Strong Password Checker ----------------
def strongPasswordChecker(password, hi=20):
    s = password; n = len(s)
    miss = 3 - any(c.islower() for c in s) - any(c.isupper() for c in s) - any(c.isdigit() for c in s)
    if n < 6: return max(miss, 6 - n)
    reps = []; i = 0
    while i < n:
        j = i
        while j < n and s[j] == s[i]: j += 1
        if j - i >= 3: reps.append(j - i)
        i = j
    repl = sum(L // 3 for L in reps)
    if n <= hi: return max(miss, repl)
    dele = n - hi; d = dele
    for L in reps:
        if L % 3 == 0 and d >= 1: d -= 1; repl -= 1
    for L in reps:
        if L % 3 == 1 and d >= 2: d -= 2; repl -= 1
    repl -= min(repl, d // 3)
    return dele + max(miss, repl)
def spc_b(s):
    def typ(c): return 1 if c.islower() else 2 if c.isupper() else 4 if c.isdigit() else 0
    n = len(s); INF = 10**9
    cur = {(0, None, 0, 0): 0}   # (length, last char or None for a fresh char, run, mask)
    for i in range(n + 1):
        # insertions inside this column (increase length)
        for L in range(0, 21):
            for st, c in [(st, c) for st, c in cur.items() if st[0] == L]:
                if L < 20:
                    for t in (1, 2, 4):
                        ns = (L + 1, None, 1, st[3] | t)
                        if cur.get(ns, INF) > c + 1: cur[ns] = c + 1
        if i == n: break
        nxt = {}
        def put(k, v):
            if nxt.get(k, INF) > v: nxt[k] = v
        ch = s[i]
        for (L, last, run, mask), c in cur.items():
            put((L, last, run, mask), c + 1)                     # delete
            if L < 20:
                for t in (1, 2, 4): put((L + 1, None, 1, mask | t), c + 1)   # replace
                if last == ch:
                    if run < 2: put((L + 1, ch, run + 1, mask | typ(ch)), c)
                else: put((L + 1, ch, 1, mask | typ(ch)), c)
        cur = nxt
    return min(c for (L, _, _, m), c in cur.items() if 6 <= L <= 20 and m == 7)
def pwd(n): return "".join(R.choice("aaaAA11.") * ri(1, 4) for _ in range(n))[:n]
check(strongPasswordChecker, spc_b, lambda: [pwd(ri(1, 30))], 120)
P(420, "strongPasswordChecker", [["password", "string"]], "number",
"""A password is *strong* when all of these hold:

- its length is between 6 and 20 inclusive;
- it contains at least one lowercase letter, one uppercase letter and one digit;
- it has no three identical characters in a row (`"aaa"` anywhere is not allowed, `"aa"` is fine).

One step inserts one character, deletes one character, or replaces one character with another. Return the minimum number of steps that make `password` strong (0 if it already is).

Constraints: 1 ≤ password.length ≤ 50, password consists of letters, digits, `.` and `!`.""", strongPasswordChecker,
 [["a"], ["aA1"], ["1337C0d3"], ["aaa111"], ["aaaaaaaaaaaaaaaaaaaaaaa"], ["ABABABABABABABABABAB1"], ["bbaaaaaaaaaaaaaaacccccc"], ["!!!!!!"], ["aaaabbbbccccddeeddeeddeedd"]]
 + [[pwd(ri(1, 50)).replace(".", R.choice(".!"))] for _ in range(8)])

# ---------------- 451 Sort Characters By Frequency ----------------
def frequencySort(s):
    c = Counter(s)
    return "".join(ch * k for ch, k in sorted(c.items(), key=lambda t: (-t[1], t[0])))
def fs_b(s):
    return "".join(sorted(s, key=lambda ch: (-s.count(ch), ch)))
check(frequencySort, fs_b, lambda: [word(ri(1, 15), "aAb1Z")])
P(451, "frequencySort", [["s", "string"]], "string",
"""Rearrange the characters of `s` so that characters that occur more often come first, with all copies of a character next to each other. When two characters occur equally often, the one with the smaller character code comes first (so digits before uppercase letters before lowercase letters). Return the resulting string.

Constraints: 1 ≤ s.length ≤ 1.5·10⁴, s consists of English letters and digits.""", frequencySort,
 [["tree"], ["cccaaa"], ["Aabb"], ["z"], ["a1A"]]
 + [[word(ri(5, 60), "abcABC0123")] for _ in range(3)] + [[word(15000, AZ + AZ.upper() + "0123456789")]])

# ---------------- 502 IPO ----------------
def findMaximizedCapital(k, w, profits, capital):
    pr = sorted(zip(capital, profits)); h = []; i = 0
    for _ in range(k):
        while i < len(pr) and pr[i][0] <= w: heapq.heappush(h, -pr[i][1]); i += 1
        if not h: break
        w -= heapq.heappop(h)
    return w
def ipo_b(k, w, profits, capital):
    n = len(profits)
    @lru_cache(None)
    def go(mask, w, k):
        best = w
        if k:
            for i in range(n):
                if not mask >> i & 1 and capital[i] <= w: best = max(best, go(mask | 1 << i, w + profits[i], k - 1))
        return best
    return go(0, w, k)
check(findMaximizedCapital, ipo_b, lambda: (lambda n: [ri(1, n), ri(0, 4), arr(n, 0, 5), arr(n, 0, 8)])(ri(1, 6)))
P(502, "findMaximizedCapital", [["k", "number"], ["w", "number"], ["profits", "number[]"], ["capital", "number[]"]], "number",
"""You start with capital `w` and may finish at most `k` distinct projects, one after another. Project `i` can only be started when your current capital is at least `capital[i]`; finishing it adds `profits[i]` to your capital (the required capital is not spent). Return the largest capital you can end up with.

Constraints: 1 ≤ k ≤ 10⁵, 0 ≤ w ≤ 10⁹, 1 ≤ n ≤ 1000 projects, 0 ≤ profits[i] ≤ 10⁴, 0 ≤ capital[i] ≤ 10⁹.""", findMaximizedCapital,
 [[2, 0, [1, 2, 3], [0, 1, 1]], [3, 0, [1, 2, 3], [0, 1, 2]], [1, 0, [5], [1]], [5, 10, [1, 1], [0, 100]]]
 + [(lambda n: [ri(1, n), ri(0, 20), arr(n, 0, 30), arr(n, 0, 100)])(ri(3, 40)) for _ in range(4)]
 + [[500, 0, arr(1000, 0, 10**4), arr(1000, 0, 10**6)], [10**5, 10**9, arr(900, 0, 10**4), arr(900, 0, 10**9)]])

# ---------------- 506 Relative Ranks ----------------
def findRelativeRanks(score):
    order = sorted(range(len(score)), key=lambda i: -score[i]); out = [""] * len(score)
    for r, i in enumerate(order):
        out[i] = ["Gold Medal", "Silver Medal", "Bronze Medal"][r] if r < 3 else str(r + 1)
    return out
def frr_b(score):
    names = {1: "Gold Medal", 2: "Silver Medal", 3: "Bronze Medal"}
    return [names.get(r, str(r)) for r in (1 + sum(y > x for y in score) for x in score)]
check(findRelativeRanks, frr_b, lambda: [R.sample(range(50), ri(1, 10))])
P(506, "findRelativeRanks", [["score", "number[]"]], "string[]",
"""`score[i]` is the score of athlete `i`; all scores are different. The athlete with the highest score places 1st, the next 2nd, and so on. Return, for each athlete in input order, `"Gold Medal"` for 1st place, `"Silver Medal"` for 2nd, `"Bronze Medal"` for 3rd, and the place number as a string (like `"4"`) otherwise.

Constraints: 1 ≤ score.length ≤ 2000, 0 ≤ score[i] ≤ 10⁶, all scores distinct.""", findRelativeRanks,
 [[[5, 4, 3, 2, 1]], [[10, 3, 8, 9, 4]], [[7]], [[1, 2]]]
 + [[R.sample(range(100), ri(3, 30))] for _ in range(4)] + [[R.sample(range(10**6 + 1), 2000)]])

# ---------------- 621 Task Scheduler ----------------
def leastInterval(tasks, n):
    c = Counter(tasks).values(); f = max(c)
    return max(len(tasks), (f - 1) * (n + 1) + sum(1 for x in c if x == f))
def li_b(tasks, n):
    rem = Counter(tasks); ready = {t: 0 for t in rem}; t = 0
    while any(rem.values()):
        av = [x for x in rem if rem[x] and ready[x] <= t]
        if av:
            x = max(av, key=lambda y: rem[y]); rem[x] -= 1; ready[x] = t + n + 1
        t += 1
    return t
check(leastInterval, li_b, lambda: [list(word(ri(1, 12), "ABCD")), ri(0, 4)])
P(621, "leastInterval", [["tasks", "string[]"], ["n", "number"]], "number",
"""A CPU runs tasks, each labelled by an uppercase letter and each taking one time unit. In each unit the CPU either runs one task or stays idle. Two runs of the same label must be separated by at least `n` units (if a label runs at time `t`, it cannot run again before time `t + n + 1`). Tasks may run in any order. Return the minimum number of time units needed to run every task in `tasks`.

Constraints: 1 ≤ tasks.length ≤ 4000, tasks[i] is an uppercase letter, 0 ≤ n ≤ 100.""", leastInterval,
 [[["A", "A", "A", "B", "B", "B"], 2], [["A", "C", "A", "B", "D", "B"], 1], [["A", "A", "A", "B", "B", "B"], 0], [["A"], 100], [["A", "A", "A", "A", "B"], 3]]
 + [[list(word(ri(5, 60), "ABCDEF")), ri(0, 6)] for _ in range(4)] + [[list(word(4000, AZ.upper())), 50], [list(word(2500, "ABC")), 100]])

# ---------------- 630 Course Schedule III ----------------
def scheduleCourse(courses):
    h = []; t = 0
    for d, last in sorted(courses, key=lambda c: c[1]):
        heapq.heappush(h, -d); t += d
        if t > last: t += heapq.heappop(h)
    return len(h)
def sc_b(courses):
    best = 0; n = len(courses)
    for m in range(1 << n):
        sel = sorted((courses[i] for i in range(n) if m >> i & 1), key=lambda c: c[1]); t = 0; ok = True
        for d, l in sel:
            t += d
            if t > l: ok = False; break
        if ok: best = max(best, len(sel))
    return best
def scCase(n, D, L): return [[[ri(1, D), ri(1, L)] for _ in range(n)]]
check(scheduleCourse, sc_b, lambda: scCase(ri(1, 9), 6, 15))
P(630, "scheduleCourse", [["courses", "number[][]"]], "number",
"""Course `i` is `[duration, lastDay]`: taking it occupies `duration` consecutive days, and it must be finished no later than day `lastDay`. You start on day 1 and take courses one at a time, never two at once; a course started at the beginning of day `s` ends at the end of day `s + duration - 1`. Return the largest number of courses you can complete.

Constraints: 1 ≤ courses.length ≤ 2000, 1 ≤ duration, lastDay ≤ 10⁴.""", scheduleCourse,
 [[[[100, 200], [200, 1300], [1000, 1250], [2000, 3200]]], [[[1, 2]]], [[[3, 2], [4, 3]]], [[[5, 5], [4, 6], [2, 6]]]]
 + [scCase(ri(5, 40), 20, 100) for _ in range(4)] + [scCase(1800, 10**4, 10**4), scCase(1200, 50, 10**4)])


# ---------------- 642 Design Search Autocomplete System ----------------
def autocomplete(sentences, times, typed):
    root = {}; cnt = Counter()
    def add(s, t):
        cnt[s] += t; node = root
        for ch in s:
            node = node.setdefault(ch, {}); node.setdefault("$", set()).add(s)
    for s, t in zip(sentences, times): add(s, t)
    out = []; cur = ""; node = root
    for ch in typed:
        if ch == "#":
            add(cur, 1); cur = ""; node = root; out.append([]); continue
        cur += ch
        node = node.get(ch, {}) if node is not None else {}
        out.append(sorted(node.get("$", ()), key=lambda x: (-cnt[x], x))[:3])
    return out
def ac_b(sentences, times, typed):
    cnt = Counter()
    for s, t in zip(sentences, times): cnt[s] += t
    out = []; cur = ""
    for ch in typed:
        if ch == "#": cnt[cur] += 1; cur = ""; out.append([]); continue
        cur += ch
        out.append(sorted((x for x in cnt if x.startswith(cur)), key=lambda x: (-cnt[x], x))[:3])
    return out
def acCase(m, L, q, abc="ab "):
    sents = list({word(ri(1, L), "ab") + word(ri(0, L), abc) for _ in range(m)})
    typed = "".join((R.choice(sents)[:ri(1, L)] if R.random() < .7 else word(ri(1, L), abc)) + "#" for _ in range(q))
    return [sents, [ri(1, 5) for _ in sents], typed]
check(autocomplete, ac_b, lambda: acCase(ri(1, 6), 4, ri(1, 4)))
P(642, "autocomplete", [["sentences", "string[]"], ["times", "number[]"], ["typed", "string"]], "string[][]",
"""Build a search-bar autocomplete. The history starts with sentence `sentences[i]` having been typed `times[i]` times (sentences are distinct). Then the user types the characters of `typed` one at a time.

- For a normal character (a lowercase letter or a space), append it to the current input and output the up to 3 history sentences that start with the current input, ordered by how many times they were typed (more first), ties broken by plain character-code order (a space comes before letters). Output fewer if fewer match.
- For `#`, the current input is complete: record it as typed once more (adding it to the history if new), reset the current input to empty, and output an empty list.

Return the outputs, one list per character of `typed`. `typed` ends with `#`.

Constraints: 1 ≤ sentences.length ≤ 100, 1 ≤ sentence length ≤ 40, 1 ≤ times[i] ≤ 50, 1 ≤ typed.length ≤ 500, sentences use lowercase letters and spaces.""", autocomplete,
 [[["i love you", "island", "iron man", "i love coding"], [5, 3, 2, 2], "i a#"], [["ab", "abc"], [1, 1], "ab#ab#"], [["x"], [1], "y#y#"]]
 + [acCase(ri(3, 10), 5, ri(2, 6)) for _ in range(4)]
 + [acCase(100, 20, 25, "abc "), acCase(60, 40, 15, "ab")])

# ---------------- 659 Split Array into Consecutive Subsequences ----------------
def isPossibleSplit(nums):
    left = Counter(nums); tails = Counter()
    for x in nums:
        if not left[x]: continue
        left[x] -= 1
        if tails[x - 1]: tails[x - 1] -= 1; tails[x] += 1
        elif left[x + 1] and left[x + 2]: left[x + 1] -= 1; left[x + 2] -= 1; tails[x + 2] += 1
        else: return False
    return True
def ip_b(nums):
    @lru_cache(None)
    def go(t):
        if not t: return True
        a = list(t); x = a[0]; seq = []
        for L in range(1, len(a) + 1):
            v = x + L - 1
            if v not in a: break
            a.remove(v)
            if L >= 3 and go(tuple(a)): return True
        return False
    return go(tuple(nums))
def chains(c):
    out = []
    for _ in range(c):
        st = ri(-1000, 980); out += range(st, st + ri(3, 20))
    return sorted(x for x in out if x <= 1000)
check(isPossibleSplit, ip_b, lambda: [sorted(arr(ri(1, 10), 0, 4))])
P(659, "isPossible", [["nums", "number[]"]], "boolean",
"""`nums` is sorted in non-decreasing order. Decide whether it can be split into one or more subsequences so that every element belongs to exactly one subsequence and each subsequence is a run of consecutive integers increasing by exactly 1 (like `4, 5, 6`) with length at least 3.

Constraints: 1 ≤ nums.length ≤ 10⁴, -1000 ≤ nums[i] ≤ 1000, nums is sorted.""", isPossibleSplit,
 [[[1, 2, 3, 3, 4, 5]], [[1, 2, 3, 4, 4, 5]], [[1, 2, 3, 3, 4, 4, 5, 5]], [[7]], [[1, 1, 2, 2, 3, 3]], [[1, 2, 3, 5, 6, 7]]]
 + [[sorted(arr(ri(5, 40), 0, 8))] for _ in range(3)]
 + [[chains(200)], [sorted(chains(200) + [0])], [sorted(chains(150) + [5, 6])]])

# ---------------- 675 Cut Off Trees for Golf Event ----------------
def cutOffTree(forest):
    m, n = len(forest), len(forest[0])
    trees = sorted((forest[i][j], i, j) for i in range(m) for j in range(n) if forest[i][j] > 1)
    def bfs(a, b, c, d):
        if (a, b) == (c, d): return 0
        dist = {(a, b): 0}; q = deque([(a, b)])
        while q:
            x, y = q.popleft()
            for u, v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if 0 <= u < m and 0 <= v < n and forest[u][v] and (u, v) not in dist:
                    if (u, v) == (c, d): return dist[x, y] + 1
                    dist[u, v] = dist[x, y] + 1; q.append((u, v))
        return -1
    tot = 0; x, y = 0, 0
    for _, i, j in trees:
        d = bfs(x, y, i, j)
        if d < 0: return -1
        tot += d; x, y = i, j
    return tot
def cot_b(forest):
    m, n = len(forest), len(forest[0]); cells = [(i, j) for i in range(m) for j in range(n) if forest[i][j]]
    INF = 10**9; D = {(a, b): (0 if a == b else 1 if abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 else INF) for a in cells for b in cells}
    for k in cells:
        for a in cells:
            for b in cells:
                if D[a, k] + D[k, b] < D[a, b]: D[a, b] = D[a, k] + D[k, b]
    order = [(0, 0)] + [c for _, c in sorted((forest[i][j], (i, j)) for i, j in cells if forest[i][j] > 1)]
    s = sum(D[a, b] for a, b in zip(order, order[1:]))
    return -1 if s >= INF else s
def cotCase(m, n, pw):
    hs = R.sample(range(2, 10**6), m * n)
    g = [[0 if R.random() < pw else (1 if R.random() < .5 else hs[i * n + j]) for j in range(n)] for i in range(m)]
    if g[0][0] == 0: g[0][0] = 1
    return [g]
check(cutOffTree, cot_b, lambda: cotCase(ri(1, 4), ri(1, 5), .25))
P(675, "cutOffTree", [["forest", "number[][]"]], "number",
"""A forest is an `m × n` grid: `0` is an obstacle you cannot enter, `1` is open ground, and a value greater than 1 is a tree of that height (you can walk through tree cells). All tree heights are different. You stand at `(0, 0)`, which is never an obstacle, and each step moves you one cell up, down, left or right.

You must cut every tree in order of increasing height; cutting is free once you stand on the tree's cell, and the cell then becomes open ground. Return the minimum total number of steps needed to cut all trees, or `-1` if some tree cannot be reached.

Constraints: 1 ≤ m, n ≤ 20, 0 ≤ forest[i][j] < 10⁶, heights > 1 are distinct, forest[0][0] ≠ 0.""", cutOffTree,
 [[[[1, 2, 3], [0, 0, 4], [7, 6, 5]]], [[[1, 2, 3], [0, 0, 0], [7, 6, 5]]], [[[2, 3, 4], [0, 0, 5], [8, 7, 6]]], [[[1]]], [[[5, 1, 3]]]]
 + [cotCase(ri(3, 8), ri(3, 8), .2) for _ in range(3)] + [cotCase(20, 20, .1), cotCase(20, 20, .3), cotCase(15, 15, 0)])

# ---------------- 692 Top K Frequent Words ----------------
def topKFrequentWords(words, k):
    c = Counter(words)
    return heapq.nsmallest(k, c, key=lambda w: (-c[w], w))
def tkw_b(words, k):
    c = Counter(words); return sorted(c, key=lambda w: (-c[w], w))[:k]
def tkwCase(n, L, abc, K):
    ws = [word(ri(1, L), abc) for _ in range(n)]; return [ws, ri(1, min(K, len(set(ws))))]
check(topKFrequentWords, tkw_b, lambda: tkwCase(ri(1, 12), 2, "abc", 5))
P(692, "topKFrequent", [["words", "string[]"], ["k", "number"]], "string[]",
"""Return the `k` most frequent strings in `words`, ordered from most to least frequent. Strings with the same frequency are ordered alphabetically (lexicographically smaller first).

Constraints: 1 ≤ words.length ≤ 2500, 1 ≤ words[i].length ≤ 10, lowercase letters only, 1 ≤ k ≤ number of distinct strings.""", topKFrequentWords,
 [[["i", "love", "code", "i", "love", "coding"], 2], [["b", "a", "c", "a", "b"], 3], [["z"], 1], [["the", "day", "is", "the", "day", "the", "is", "sunny"], 4]]
 + [tkwCase(ri(10, 80), 3, "abc", 10) for _ in range(4)] + [tkwCase(2500, 3, "abcdef", 300), tkwCase(1200, 10, AZ, 1000)])

# ---------------- 759 Employee Free Time ----------------
def employeeFreeTime(schedule):
    iv = sorted((r[i], r[i + 1]) for r in schedule for i in range(0, len(r), 2)); out = []
    end = iv[0][1]
    for s, e in iv[1:]:
        if s > end: out.append([end, s])
        end = max(end, e)
    return out
def eft_b(schedule):
    iv = [(r[i], r[i + 1]) for r in schedule for i in range(0, len(r), 2)]
    lo, hi = min(s for s, _ in iv), max(e for _, e in iv); out = []
    for t in range(lo, hi):
        if not any(s <= t and t + 1 <= e for s, e in iv):
            if out and out[-1][1] == t: out[-1][1] = t + 1
            else: out.append([t, t + 1])
    return out
def eftCase(k, m, T):
    sch = []
    for _ in range(k):
        cnt = ri(1, m); pts = sorted(R.sample(range(T + 1), 2 * cnt)); sch.append(pts)
    return [sch]
check(employeeFreeTime, eft_b, lambda: eftCase(ri(1, 4), 3, 20))
P(759, "employeeFreeTime", [["schedule", "number[][]"]], "number[][]",
"""Each employee has a list of working intervals that do not overlap and are sorted. Row `schedule[i]` lists employee `i`'s intervals flattened: `[s1, e1, s2, e2, ...]` means intervals `[s1, e1]`, `[s2, e2]`, ... with `s < e` and `e1 < s2`.

Return the intervals of time when every employee is free, as `[start, end]` pairs with `start < end`, sorted by start, and merged so that they do not touch or overlap. Only finite gaps count: ignore the time before the first interval starts and after the last one ends. Intervals that only touch at an endpoint (`[1, 2]` and `[2, 3]`) leave no free time between them.

Constraints: 1 ≤ schedule.length ≤ 50, 1 ≤ intervals per employee ≤ 50, 0 ≤ s < e ≤ 10⁸.""", employeeFreeTime,
 [[[[1, 2, 5, 6], [1, 3], [4, 10]]], [[[1, 3, 6, 7], [2, 4], [2, 5, 9, 12]]], [[[1, 2], [2, 3]]], [[[0, 5]]], [[[1, 2, 4, 5, 7, 8]]]]
 + [eftCase(ri(2, 8), 5, 100) for _ in range(3)] + [eftCase(50, 20, 10**8), eftCase(40, 30, 10**5)])

# ---------------- 767 Reorganize String ----------------
def reorganizeString(s):
    cnt = Counter(s); m = len(s); out = []; prev = ""
    def feasible(m, prev):
        if m == 0: return True
        mx = max(cnt.values()); lim = (m + 1) // 2
        return mx <= lim and not (m % 2 == 1 and cnt.get(prev, 0) == lim)
    if not feasible(m, ""): return ""
    for _ in range(len(s)):
        for ch in sorted(c for c in cnt if cnt[c] and c != prev):
            cnt[ch] -= 1
            if feasible(m - 1, ch): out.append(ch); prev = ch; m -= 1; break
            cnt[ch] += 1
    return "".join(out)
def ro_b(s):
    for p in sorted(set(permutations(s))):
        if all(a != b for a, b in zip(p, p[1:])): return "".join(p)
    return ""
check(reorganizeString, ro_b, lambda: [word(ri(1, 7), "abc")])
P(767, "reorganizeString", [["s", "string"]], "string",
"""Rearrange the letters of `s` so that no two neighbouring letters are equal. Among all such rearrangements return the lexicographically smallest one, or `""` if none exists.

Constraints: 1 ≤ s.length ≤ 500, s consists of lowercase English letters.""", reorganizeString,
 [["aab"], ["aaab"], ["bbaac"], ["z"], ["aa"], ["aabbcc"], ["cbaabbb"]]
 + [[word(ri(5, 40), "abcd")] for _ in range(4)] + [[word(500, AZ)], ["a" * 250 + word(250, "bcz")], ["a" * 251 + word(249, "bc")]])

# ---------------- 855 Exam Room ----------------
def seat_pick(seats, N):
    if not seats: return 0
    best, p = seats[0], 0
    for x, y in zip(seats, seats[1:]):
        if (y - x) // 2 > best: best, p = (y - x) // 2, x + (y - x) // 2
    if N - 1 - seats[-1] > best: p = N - 1
    return p
def examRoom(ops, args):
    out = []; seats = []
    for op, a in zip(ops, args):
        if op == "ExamRoom": N = a[0]; seats = []; out.append(-1)
        elif op == "seat": p = seat_pick(seats, N); bisect.insort(seats, p); out.append(p)
        else: seats.pop(bisect.bisect_left(seats, a[0])); out.append(-1)
    return out
def er_b(ops, args):
    out = []; occ = set()
    for op, a in zip(ops, args):
        if op == "ExamRoom": N = a[0]; out.append(-1)
        elif op == "seat":
            best = max(range(N), key=lambda p: (-1 if p in occ else (N if not occ else min(abs(p - q) for q in occ)), -p))
            occ.add(best); out.append(best)
        else: occ.discard(a[0]); out.append(-1)
    return out
def erCase(N, m):
    ops, args, seats = ["ExamRoom"], [[N]], []
    for _ in range(m):
        if seats and (len(seats) == N or R.random() < .3):
            p = R.choice(seats); seats.remove(p); ops.append("leave"); args.append([p])
        else:
            p = seat_pick(seats, N); bisect.insort(seats, p); ops.append("seat"); args.append([])
    return [ops, args]
check(examRoom, er_b, lambda: erCase(ri(1, 10), ri(1, 15)))
P(855, "examRoom", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""An exam room has one row of `n` seats numbered `0` to `n - 1`. `ops[0]` is `"ExamRoom"` with `args[0] = [n]` and creates an empty room. Later operations:

- `"seat"` (`args[i] = []`): a student enters and takes the seat that maximises the distance to the closest seated student; if several seats tie, the lowest number. In an empty room the student takes seat 0. Output the seat number.
- `"leave"` (`args[i] = [p]`): the student in seat `p` leaves (seat `p` is always occupied). Output `-1`.

The constructor also outputs `-1`. Return all outputs in order. A seat is only requested when the room is not full.

Constraints: 1 ≤ n ≤ 10⁹, 1 ≤ ops.length ≤ 1001.""", examRoom,
 [[["ExamRoom", "seat", "seat", "seat", "seat", "leave", "seat"], [[10], [], [], [], [], [4], []]], [["ExamRoom", "seat", "leave", "seat"], [[1], [], [0], []]],
  [["ExamRoom", "seat", "seat", "seat"], [[4], [], [], []]]]
 + [erCase(ri(2, 12), ri(5, 30)) for _ in range(4)] + [erCase(10**9, 700), erCase(500, 1000)])

# ---------------- 857 Minimum Cost to Hire K Workers ----------------
def mincostToHireWorkers(quality, wage, k):
    ws = sorted(zip(quality, wage), key=lambda t: t[1] / t[0]); h = []; sq = 0; best = float("inf")
    for q, w in ws:
        heapq.heappush(h, -q); sq += q
        if len(h) > k: sq += heapq.heappop(h)
        if len(h) == k: best = min(best, sq * w / q)
    return round(best, 9)
def mch_b(quality, wage, k):
    best = min(max(Fraction(wage[i], quality[i]) for i in c) * sum(quality[i] for i in c) for c in combinations(range(len(quality)), k))
    return round(float(best), 9)
from fractions import Fraction
def mchCase(n, Q, W): return [arr(n, 1, Q), arr(n, 1, W), ri(1, n)]
for _ in range(200):
    a = mchCase(ri(1, 7), 10, 20); assert abs(mincostToHireWorkers(*a) - mch_b(*a)) < 1e-6, a
P(857, "mincostToHireWorkers", [["quality", "number[]"], ["wage", "number[]"], ["k", "number"]], "number",
"""Worker `i` has quality `quality[i]` and will not work for less than `wage[i]`. You must hire exactly `k` workers and pay each of them so that:

- pay is proportional to quality: within the group, every worker earns the same amount per unit of quality;
- every hired worker gets at least their minimum wage.

Return the minimum total pay for such a group. Answers within 10⁻⁵ of the correct value are accepted.

Constraints: 1 ≤ k ≤ n ≤ 2000, 1 ≤ quality[i], wage[i] ≤ 10⁴.""", mincostToHireWorkers,
 [[[10, 20, 5], [70, 50, 30], 2], [[3, 1, 10, 10, 1], [4, 8, 2, 2, 7], 3], [[5], [9], 1], [[2, 2], [4, 4], 2]]
 + [mchCase(ri(5, 40), 50, 100) for _ in range(4)] + [mchCase(2000, 10**4, 10**4), [arr(1500, 1, 10**4), arr(1500, 1, 10**4), 1]], cmp="float")

# ---------------- 912 Sort an Array ----------------
def sortArray(nums):
    def ms(a):
        if len(a) <= 1: return a
        l, r = ms(a[:len(a) // 2]), ms(a[len(a) // 2:]); out = []; i = j = 0
        while i < len(l) and j < len(r):
            if l[i] <= r[j]: out.append(l[i]); i += 1
            else: out.append(r[j]); j += 1
        return out + l[i:] + r[j:]
    return ms(nums)
check(sortArray, sorted, lambda: [arr(ri(1, 12), -5, 5)])
P(912, "sortArray", [["nums", "number[]"]], "number[]",
"""Return `nums` sorted in non-decreasing order without using a built-in sort. Aim for O(n log n) time.

Constraints: 1 ≤ nums.length ≤ 2000, -5·10⁴ ≤ nums[i] ≤ 5·10⁴.""", sortArray,
 [[[5, 2, 3, 1]], [[5, 1, 1, 2, 0, 0]], [[-3]], [[2, 2, 2]], [[9, 8, 7, 6, 5, 4]]]
 + [[arr(ri(5, 100), -100, 100)] for _ in range(3)] + [[arr(2000, -5 * 10**4, 5 * 10**4)], [list(range(1000, 0, -1))]])

# ---------------- 973 K Closest Points to Origin ----------------
def kClosest(points, k):
    return heapq.nsmallest(k, points, key=lambda p: p[0] ** 2 + p[1] ** 2)
def kcCase(n, C):
    while True:
        pts = [[ri(-C, C), ri(-C, C)] for _ in range(n)]; k = ri(1, n)
        d = sorted(x * x + y * y for x, y in pts)
        if k == n or d[k - 1] < d[k]: return [pts, k]
for _ in range(200):
    pts, k = kcCase(ri(1, 8), 4)
    assert sorted(kClosest(pts, k)) == sorted(sorted(pts, key=lambda p: p[0] ** 2 + p[1] ** 2)[:k])
P(973, "kClosest", [["points", "number[][]"], ["k", "number"]], "number[][]",
"""Given points `[x, y]` in the plane, return the `k` points closest to the origin by Euclidean distance, in any order. The tests guarantee the answer is unique: every returned point is strictly closer than every point left out. Points may repeat; return each copy that belongs to the answer.

Constraints: 1 ≤ k ≤ points.length ≤ 1800, -10⁴ ≤ x, y ≤ 10⁴.""", kClosest,
 [[[[1, 3], [-2, 2]], 1], [[[3, 3], [5, -1], [-2, 4]], 2], [[[0, 0]], 1], [[[1, 1], [1, 1], [5, 5]], 2]]
 + [kcCase(ri(5, 50), 20) for _ in range(4)] + [kcCase(1800, 10**4)], cmp="sorted")

# ---------------- 1046 Last Stone Weight ----------------
def lastStoneWeight(stones):
    h = [-x for x in stones]; heapq.heapify(h)
    while len(h) > 1:
        a, b = -heapq.heappop(h), -heapq.heappop(h)
        if a != b: heapq.heappush(h, b - a)
    return -h[0] if h else 0
def lsw_b(stones):
    s = sorted(stones)
    while len(s) > 1:
        a, b = s.pop(), s.pop()
        if a != b: s.append(a - b); s.sort()
    return s[0] if s else 0
check(lastStoneWeight, lsw_b, lambda: [arr(ri(1, 10), 1, 10)])
P(1046, "lastStoneWeight", [["stones", "number[]"]], "number",
"""Each stone has a positive weight. Repeatedly take the two heaviest stones, of weights `x ≤ y`, and smash them together: if `x == y` both are destroyed, otherwise the `x` stone is destroyed and the other one now weighs `y - x`. Stop when at most one stone is left. Return its weight, or 0 if no stone is left.

Constraints: 1 ≤ stones.length ≤ 3000, 1 ≤ stones[i] ≤ 1000.""", lastStoneWeight,
 [[[2, 7, 4, 1, 8, 1]], [[1]], [[3, 3]], [[10, 4]], [[1, 1, 1]]]
 + [[arr(ri(5, 50), 1, 50)] for _ in range(3)] + [[arr(3000, 1, 1000)], [arr(2999, 900, 1000)]])

# ---------------- 1054 Distant Barcodes ----------------
def rearrangeBarcodes(barcodes):
    cnt = Counter(barcodes); m = len(barcodes); out = []; prev = None; keys = sorted(cnt)
    lst = sorted(cnt.values())
    def feasible(m, prev):
        if m == 0: return True
        lim = (m + 1) // 2
        return lst[-1] <= lim and not (m % 2 == 1 and cnt.get(prev, 0) == lim)
    for _ in range(len(barcodes)):
        for x in keys:
            if not cnt[x] or x == prev: continue
            i = bisect.bisect_left(lst, cnt[x]); lst[i] -= 1; cnt[x] -= 1
            # restore sortedness: lst[i] decreased; equal values before it are >= so swap to front of run
            if feasible(m - 1, x): out.append(x); prev = x; m -= 1; break
            lst[i] += 1; cnt[x] += 1
    return out
def rb_b(b):
    for p in sorted(set(permutations(b))):
        if all(x != y for x, y in zip(p, p[1:])): return list(p)
def rbCase(n, V):
    while True:
        a = arr(n, 1, V)
        if max(Counter(a).values()) <= (n + 1) // 2: return [a]
check(rearrangeBarcodes, rb_b, lambda: rbCase(ri(1, 7), 3))
P(1054, "rearrangeBarcodes", [["barcodes", "number[]"]], "number[]",
"""Rearrange `barcodes` so that no two neighbouring values are equal. Such an arrangement always exists for the tests. Among all valid arrangements return the lexicographically smallest one (compare element by element as numbers).

Constraints: 1 ≤ barcodes.length ≤ 1000, 1 ≤ barcodes[i] ≤ 100, a valid arrangement exists.""", rearrangeBarcodes,
 [[[1, 1, 1, 2, 2, 2]], [[1, 1, 1, 1, 2, 2, 3, 3]], [[7]], [[2, 1, 2]], [[3, 3, 1, 1, 2]]]
 + [rbCase(ri(5, 40), 5) for _ in range(3)] + [rbCase(1000, 100), [[5] * 500 + arr(499, 1, 9)], rbCase(800, 3)])

# ---------------- 1057 Campus Bikes ----------------
def assignBikes(workers, bikes):
    pairs = sorted((abs(w[0] - b[0]) + abs(w[1] - b[1]), i, j) for i, w in enumerate(workers) for j, b in enumerate(bikes))
    res = [-1] * len(workers); used = set()
    for d, i, j in pairs:
        if res[i] < 0 and j not in used: res[i] = j; used.add(j)
    return res
def ab_b(workers, bikes):
    res = [-1] * len(workers); used = set()
    for _ in workers:
        d, i, j = min((abs(w[0] - b[0]) + abs(w[1] - b[1]), i, j) for i, w in enumerate(workers) if res[i] < 0
                      for j, b in enumerate(bikes) if j not in used)
        res[i] = j; used.add(j)
    return res
def abCase(n, m, C):
    pts = R.sample([(x, y) for x in range(C) for y in range(C)], n + m) if C <= 60 else list({(ri(0, C - 1), ri(0, C - 1)) for _ in range(3 * (n + m))})[:n + m]
    pts = [list(p) for p in pts]; R.shuffle(pts); return [pts[:n], pts[n:]]
check(assignBikes, ab_b, lambda: (lambda n: abCase(n, ri(n, 6), 5))(ri(1, 5)))
P(1057, "assignBikes", [["workers", "number[][]"], ["bikes", "number[][]"]], "number[]",
"""Points on a grid: `workers[i] = [x, y]` and `bikes[j] = [x, y]`, with at least as many bikes as workers and all points distinct. Distance is Manhattan distance `|x1 - x2| + |y1 - y2|`.

Assign bikes one at a time: among all pairs of a worker without a bike and a bike not yet taken, pick the pair with the smallest distance; break ties by the smaller worker index, then by the smaller bike index. Repeat until every worker has a bike. Return `res` where `res[i]` is the index of the bike given to worker `i`.

Constraints: 1 ≤ workers.length ≤ bikes.length ≤ 120, 0 ≤ x, y < 1000, all points distinct.""", assignBikes,
 [[[[0, 0], [2, 1]], [[1, 2], [3, 3]]], [[[0, 0], [1, 1], [2, 0]], [[1, 0], [2, 2], [2, 1]]], [[[5, 5]], [[0, 0], [9, 9], [5, 6]]]]
 + [(lambda n: abCase(n, ri(n, 15), 20))(ri(2, 10)) for _ in range(4)] + [abCase(100, 120, 1000), abCase(120, 120, 40)])

# ---------------- 1086 High Five ----------------
def highFive(items):
    d = defaultdict(list)
    for i, sc in items:
        heapq.heappush(d[i], sc)
        if len(d[i]) > 5: heapq.heappop(d[i])
    return [[i, sum(d[i]) // 5] for i in sorted(d)]
def hf_b(items):
    ids = sorted({i for i, _ in items})
    return [[i, sum(sorted((s for j, s in items if j == i), reverse=True)[:5]) // 5] for i in ids]
def hfCase(k, extra, I):
    ids = R.sample(range(1, I + 1), k); items = [[i, ri(0, 100)] for i in ids for _ in range(5)]
    items += [[R.choice(ids), ri(0, 100)] for _ in range(extra)]; R.shuffle(items); return [items]
check(highFive, hf_b, lambda: hfCase(ri(1, 3), ri(0, 6), 5))
P(1086, "highFive", [["items", "number[][]"]], "number[][]",
"""Each item is `[id, score]`, one test score of a student. Every student has at least five scores. For each student, take their five highest scores and compute the average using integer division (sum // 5). Return `[id, average]` pairs sorted by id.

Constraints: 5 ≤ items.length ≤ 1500, 1 ≤ id ≤ 1000, 0 ≤ score ≤ 100, each id appears at least 5 times.""", highFive,
 [[[[1, 91], [1, 92], [2, 93], [2, 97], [1, 60], [2, 77], [1, 65], [1, 87], [1, 100], [2, 100], [2, 76]]], [[[7, 100]] * 5], [[[3, 1], [3, 2], [3, 3], [3, 4], [3, 5], [3, 6]]]]
 + [hfCase(ri(2, 6), ri(0, 20), 30) for _ in range(4)] + [hfCase(150, 500, 1000), hfCase(5, 1400, 10)])

# ---------------- 1167 Minimum Cost to Connect Sticks ----------------
def connectSticks(sticks):
    h = sticks[:]; heapq.heapify(h); tot = 0
    while len(h) > 1:
        x = heapq.heappop(h) + heapq.heappop(h); tot += x; heapq.heappush(h, x)
    return tot
def cs_b(sticks):
    @lru_cache(None)
    def go(t):
        if len(t) == 1: return 0
        best = None
        for i, j in combinations(range(len(t)), 2):
            r = [t[k] for k in range(len(t)) if k not in (i, j)] + [t[i] + t[j]]
            v = t[i] + t[j] + go(tuple(sorted(r)))
            best = v if best is None else min(best, v)
        return best
    return go(tuple(sorted(sticks)))
check(connectSticks, cs_b, lambda: [arr(ri(1, 6), 1, 20)])
P(1167, "connectSticks", [["sticks", "number[]"]], "number",
"""You have sticks with positive integer lengths. Joining two sticks of lengths `x` and `y` makes one stick of length `x + y` and costs `x + y`. Keep joining until one stick remains. Return the minimum total cost (0 if there is only one stick).

Constraints: 1 ≤ sticks.length ≤ 4000, 1 ≤ sticks[i] ≤ 10⁴.""", connectSticks,
 [[[2, 4, 3]], [[1, 8, 3, 5]], [[5]], [[1, 1, 1, 1]], [[10, 1]]]
 + [[arr(ri(5, 50), 1, 100)] for _ in range(3)] + [[arr(4000, 1, 10**4)], [[10**4] * 3000]])

# ---------------- 1183 Maximum Number of Ones ----------------
def maximumNumberOfOnes(width, height, sideLength, maxOnes):
    c = sorted((((width - i - 1) // sideLength + 1) * ((height - j - 1) // sideLength + 1)
                for i in range(sideLength) for j in range(sideLength)), reverse=True)
    return sum(c[:maxOnes])
def mno_b(W, H, S, K):
    best = 0
    for m in range(1 << (W * H)):
        b = bin(m).count("1")
        if b <= best: continue
        if all(sum(m >> ((r + a) * W + (c + d)) & 1 for a in range(S) for d in range(S)) <= K
               for r in range(H - S + 1) for c in range(W - S + 1)): best = b
    return best
def mnoCase(W, H):
    S = ri(1, min(W, H)); return [W, H, S, ri(0, S * S)]
check(maximumNumberOfOnes, mno_b, lambda: (lambda W: mnoCase(W, ri(1, 12 // W)))(ri(1, 4)), 80)
P(1183, "maximumNumberOfOnes", [["width", "number"], ["height", "number"], ["sideLength", "number"], ["maxOnes", "number"]], "number",
"""Fill a matrix of `height` rows and `width` columns with 0s and 1s so that every square sub-matrix of size `sideLength × sideLength` contains at most `maxOnes` ones. Return the largest possible number of ones in the whole matrix.

Constraints: 1 ≤ width, height ≤ 100, 1 ≤ sideLength ≤ min(width, height), 0 ≤ maxOnes ≤ sideLength².""", maximumNumberOfOnes,
 [[3, 3, 2, 1], [3, 3, 2, 2], [4, 2, 2, 0], [1, 1, 1, 1], [5, 7, 3, 9], [100, 100, 1, 1], [100, 100, 100, 7]]
 + [mnoCase(ri(1, 20), ri(1, 20)) for _ in range(4)] + [mnoCase(100, 100), [99, 97, 10, 37]])

# ---------------- 1199 Minimum Time to Build Blocks ----------------
def minBuildTime(blocks, split):
    h = blocks[:]; heapq.heapify(h)
    while len(h) > 1:
        heapq.heappop(h); heapq.heappush(h, heapq.heappop(h) + split)
    return h[0]
def mbt_b(blocks, split):
    n = len(blocks)
    @lru_cache(None)
    def f(S):
        if S & (S - 1) == 0: return blocks[S.bit_length() - 1]
        best = None; A = (S - 1) & S
        while A:
            B = S ^ A
            if A < B:
                v = split + max(f(A), f(B)); best = v if best is None else min(best, v)
            A = (A - 1) & S
        return best
    return f((1 << n) - 1)
check(minBuildTime, mbt_b, lambda: [arr(ri(1, 7), 1, 20), ri(1, 10)])
P(1199, "minBuildTime", [["blocks", "number[]"], ["split", "number"]], "number",
"""Block `i` takes `blocks[i]` units of time to build, and each block must be built by its own worker. You start with one worker. A worker can either split into two workers, which takes `split` units of time, or build one block and then leave. Workers act in parallel. Return the minimum time until all blocks are built.

Constraints: 1 ≤ blocks.length ≤ 1000, 1 ≤ blocks[i] ≤ 10⁵, 1 ≤ split ≤ 100.""", minBuildTime,
 [[[1], 1], [[1, 2], 5], [[1, 2, 3], 1], [[4, 4, 4, 4], 3], [[10, 1, 1, 1], 2]]
 + [[arr(ri(5, 50), 1, 100), ri(1, 20)] for _ in range(3)] + [[arr(1000, 1, 10**5), 100], [arr(1000, 1, 10), 1]])

# ---------------- 1263 Minimum Moves to Move a Box ----------------
def minPushBox(grid):
    m, n = len(grid), len(grid[0])
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "S": S = (i, j)
            elif grid[i][j] == "B": B = (i, j)
            elif grid[i][j] == "T": T = (i, j)
    free = lambda x, y: 0 <= x < m and 0 <= y < n and grid[x][y] != "#"
    def reach(src, dst, box):
        if src == dst: return True
        seen = {src, box}; q = deque([src])
        while q:
            x, y = q.popleft()
            for u, v in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if (u, v) == dst: return True
                if free(u, v) and (u, v) not in seen: seen.add((u, v)); q.append((u, v))
        return False
    q = deque([(B, S, 0)]); seen = {(B, S)}
    while q:
        b, p, d = q.popleft()
        if b == T: return d
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nb = (b[0] + dx, b[1] + dy); pb = (b[0] - dx, b[1] - dy)
            if free(*nb) and free(*pb) and (nb, b) not in seen and reach(p, pb, b):
                seen.add((nb, b)); q.append((nb, b, d + 1))
    return -1
def mpb_b(grid):
    m, n = len(grid), len(grid[0])
    pos = {grid[i][j]: (i, j) for i in range(m) for j in range(n) if grid[i][j] in "SBT"}
    free = lambda x, y: 0 <= x < m and 0 <= y < n and grid[x][y] != "#"
    st = (pos["S"], pos["B"]); dist = {st: 0}; q = deque([st])
    while q:
        p, b = q.popleft(); d = dist[p, b]
        if b == pos["T"]: return d
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            np_ = (p[0] + dx, p[1] + dy)
            if not free(*np_): continue
            if np_ == b:
                nb = (b[0] + dx, b[1] + dy)
                if free(*nb) and dist.get((np_, nb), 10**9) > d + 1: dist[np_, nb] = d + 1; q.append((np_, nb))
            elif dist.get((np_, b), 10**9) > d: dist[np_, b] = d; q.appendleft((np_, b))
    return -1
def mpbCase(m, n, pw):
    g = [["#" if R.random() < pw else "." for _ in range(n)] for _ in range(m)]
    cells = R.sample([(i, j) for i in range(m) for j in range(n)], 3)
    for ch, (i, j) in zip("SBT", cells): g[i][j] = ch
    return [["".join(r) for r in g]]
check(minPushBox, mpb_b, lambda: mpbCase(ri(2, 6), ri(2, 6), .25), 300)
P(1263, "minPushBox", [["grid", "string[]"]], "number",
"""A warehouse is a grid given as strings: `#` is a wall, `.` is floor, `S` is the player, `B` is the box and `T` is the target (all three on floor cells, each appearing once). The player walks one cell up, down, left or right onto floor cells, and cannot walk through the box. Standing next to the box and walking into it pushes the box one cell further in that direction, which is only possible if that cell is floor (not a wall and inside the grid).

Return the minimum number of pushes needed to get the box onto the target, or `-1` if it is impossible. Walking without pushing is free.

Constraints: 1 ≤ m, n ≤ 20, grid[i] has length n, grid has exactly one `S`, `B` and `T`.""", minPushBox,
 [[["######", "#T####", "#..B.#", "#.##.#", "#...S#", "######"]], [["######", "#T####", "#..B.#", "####.#", "#...S#", "######"]],
  [["#######", "#S#.###", "#.B..T#", "#######"]], [["SBT"]], [["TBS"]], [["S.", "BT"]]]
 + [mpbCase(ri(4, 8), ri(4, 8), .2) for _ in range(3)] + [mpbCase(20, 20, .15), mpbCase(20, 20, .3), mpbCase(20, 20, .05)])

# ---------------- 1338 Reduce Array Size to The Half ----------------
def minSetSize(arr_):
    tot = 0; k = 0
    for c in sorted(Counter(arr_).values(), reverse=True):
        tot += c; k += 1
        if 2 * tot >= len(arr_): return k
def mss_b(a):
    vals = sorted(set(a))
    for k in range(1, len(vals) + 1):
        for c in combinations(vals, k):
            if 2 * sum(1 for x in a if x not in c) <= len(a): return k
check(minSetSize, mss_b, lambda: [arr(2 * ri(1, 6), 1, 6)])
P(1338, "minSetSize", [["arr", "number[]"]], "number",
"""`arr` has even length. Choose a set of values and delete every occurrence of each chosen value from `arr`. Return the smallest number of values to choose so that at least half of the elements are deleted.

Constraints: 2 ≤ arr.length ≤ 4000, arr.length is even, 1 ≤ arr[i] ≤ 10⁵.""", minSetSize,
 [[[3, 3, 3, 3, 5, 5, 5, 2, 2, 7]], [[7, 7, 7, 7, 7, 7]], [[1, 2, 3, 4]], [[1, 9]], [[1, 1, 2, 3]]]
 + [[arr(2 * ri(5, 40), 1, 15)] for _ in range(3)] + [[arr(3000, 1, 10**5)], [arr(4000, 1, 100)]])

# ---------------- 1353 Maximum Number of Events ----------------
def maxEvents(events):
    ev = sorted(events); h = []; i = 0; day = 0; res = 0
    while i < len(ev) or h:
        if not h: day = max(day, ev[i][0])
        while i < len(ev) and ev[i][0] <= day: heapq.heappush(h, ev[i][1]); i += 1
        while h and h[0] < day: heapq.heappop(h)
        if h: heapq.heappop(h); res += 1; day += 1
    return res
def me_b(events):
    match = {}
    def aug(e, seen):
        for d in range(events[e][0], events[e][1] + 1):
            if d in seen: continue
            seen.add(d)
            if d not in match or aug(match[d], seen): match[d] = e; return True
        return False
    return sum(aug(e, set()) for e in range(len(events)))
def meCase(n, D, L):
    out = []
    for _ in range(n):
        s = ri(1, D); out.append([s, min(D, s + ri(0, L))])
    return [out]
check(maxEvents, me_b, lambda: meCase(ri(1, 8), 8, 3))
P(1353, "maxEvents", [["events", "number[][]"]], "number",
"""Event `i` is `[startDay, endDay]`: you can attend it on any single day `d` with `startDay ≤ d ≤ endDay`. You can attend at most one event per day, and each event at most once. Return the maximum number of events you can attend.

Constraints: 1 ≤ events.length ≤ 1200, 1 ≤ startDay ≤ endDay ≤ 10⁵.""", maxEvents,
 [[[[1, 2], [2, 3], [3, 4]]], [[[1, 2], [2, 3], [3, 4], [1, 2]]], [[[1, 1], [1, 1], [1, 1]]], [[[5, 9]]], [[[1, 5], [1, 5], [1, 5], [2, 3], [2, 3]]]]
 + [meCase(ri(5, 40), 30, 5) for _ in range(3)] + [meCase(1200, 10**5, 10**5), meCase(1200, 800, 3)])

# ---------------- 1354 Construct Target Array With Multiple Sums ----------------
def isPossibleTarget(target):
    h = [-x for x in target]; heapq.heapify(h); tot = sum(target)
    while True:
        x = -heapq.heappop(h); rest = tot - x
        if x == 1 or rest == 1: return True
        if rest == 0 or x <= rest: return False
        nx = x % rest
        if nx == 0: return False
        tot = rest + nx; heapq.heappush(h, -nx)
def ipt_b(target):
    n = len(target); T = tuple(target)
    @lru_cache(None)
    def go(a):
        if a == T: return True
        s = sum(a)
        return any(s <= T[i] and s != a[i] and go(a[:i] + (s,) + a[i + 1:]) for i in range(n))
    return go((1,) * n)
check(isPossibleTarget, ipt_b, lambda: [arr(ri(1, 4), 1, 25)], 300)
P(1354, "isPossible", [["target", "number[]"]], "boolean",
"""Start with an array `a` of `n` ones, where `n = target.length`. In one step, let `x` be the sum of all elements of `a`, choose an index `i`, and set `a[i] = x`. Return whether some sequence of steps turns `a` into `target`.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ target[i] ≤ 10⁹.""", isPossibleTarget,
 [[[9, 3, 5]], [[1, 1, 1, 2]], [[8, 5]], [[1]], [[2]], [[1, 1000000000]], [[5, 50]], [[2, 900000001]]]
 + [[arr(ri(2, 4), 1, 30)] for _ in range(3)] + [[arr(2000, 1, 10**9)], [[1] * 1499 + [1499 * 333 + 1]], [[1] * 1499 + [1499 * 7 + 1]]])

# ---------------- 1383 Maximum Performance of a Team ----------------
def maxPerformance(n, speed, efficiency, k):
    h = []; s = 0; best = 0
    for e, sp in sorted(zip(efficiency, speed), reverse=True):
        heapq.heappush(h, sp); s += sp
        if len(h) > k: s -= heapq.heappop(h)
        best = max(best, s * e)
    return best % MOD
def mp_b(n, speed, efficiency, k):
    return max(sum(speed[i] for i in c) * min(efficiency[i] for i in c) for r in range(1, k + 1) for c in combinations(range(n), r)) % MOD
def mpCase(n, S, E): return [n, arr(n, 1, S), arr(n, 1, E), ri(1, n)]
check(maxPerformance, mp_b, lambda: mpCase(ri(1, 7), 20, 20))
P(1383, "maxPerformance", [["n", "number"], ["speed", "number[]"], ["efficiency", "number[]"], ["k", "number"]], "number",
"""There are `n` engineers; engineer `i` has `speed[i]` and `efficiency[i]`. Pick a team of at least 1 and at most `k` engineers. A team's performance is the sum of its members' speeds multiplied by the smallest efficiency among them. Find the maximum performance, then return it modulo 10⁹ + 7 (maximise first, take the modulo at the end).

Constraints: 1 ≤ k ≤ n ≤ 1000, speed.length = efficiency.length = n, 1 ≤ speed[i] ≤ 10⁵, 1 ≤ efficiency[i] ≤ 10⁸.""", maxPerformance,
 [[6, [2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 2], [6, [2, 10, 3, 1, 5, 8], [5, 4, 3, 9, 7, 2], 3], [1, [7], [9], 1], [3, [1, 1, 1], [5, 5, 5], 3]]
 + [mpCase(ri(5, 40), 100, 100) for _ in range(4)] + [mpCase(1000, 10**5, 10**8), [800, arr(800, 9 * 10**4, 10**5), arr(800, 9 * 10**7, 10**8), 800]])

# ---------------- 1405 Longest Happy String ----------------
def longestDiverseString(a, b, c):
    cnt = {"a": a, "b": b, "c": c}; res = []
    while True:
        for ch in sorted(cnt, key=lambda x: -cnt[x]):
            if cnt[ch] == 0: return len(res)
            if len(res) >= 2 and res[-1] == res[-2] == ch: continue
            res.append(ch); cnt[ch] -= 1; break
        else: return len(res)
def lds_b(a, b, c):
    @lru_cache(None)
    def go(cs, last, run):
        best = 0
        for i in range(3):
            if cs[i] and not (i == last and run == 2):
                n = list(cs); n[i] -= 1
                best = max(best, 1 + go(tuple(n), i, run + 1 if i == last else 1))
        return best
    return go((a, b, c), -1, 0)
check(longestDiverseString, lds_b, lambda: [ri(0, 7), ri(0, 7), ri(0, 7)])
P(1405, "longestDiverseString", [["a", "number"], ["b", "number"], ["c", "number"]], "number",
"""A string is *happy* if it uses only the letters `a`, `b` and `c`, never contains `"aaa"`, `"bbb"` or `"ccc"`, and uses at most `a` copies of the letter `a`, at most `b` copies of `b` and at most `c` copies of `c`. Return the length of the longest happy string (0 if only the empty string qualifies).

Constraints: 0 ≤ a, b, c ≤ 10⁴.""", longestDiverseString,
 [[1, 1, 7], [7, 1, 0], [2, 2, 1], [0, 0, 0], [0, 0, 5], [10, 2, 2]]
 + [[ri(0, 30), ri(0, 30), ri(0, 30)] for _ in range(3)] + [[10**4, 10**4, 10**4], [10**4, 1, 1], [10**4, 3000, 1500], [0, 4000, 10**4]])

# ---------------- 1424 Diagonal Traverse II ----------------
def findDiagonalOrder(nums):
    d = defaultdict(list)
    for i in range(len(nums) - 1, -1, -1):
        for j, v in enumerate(nums[i]): d[i + j].append(v)
    return [v for k in sorted(d) for v in d[k]]
def fdo_b(nums):
    cells = sorted(((i + j, -i), v) for i, r in enumerate(nums) for j, v in enumerate(r))
    return [v for _, v in cells]
def fdoCase(r, c, V): return [[arr(ri(1, c), 1, V) for _ in range(r)]]
check(findDiagonalOrder, fdo_b, lambda: fdoCase(ri(1, 5), 5, 9))
P(1424, "findDiagonalOrder", [["nums", "number[][]"]], "number[]",
"""`nums` is a 2D array whose rows may have different lengths. Element `nums[i][j]` lies on anti-diagonal `i + j`. Return all elements ordered by anti-diagonal from `0` upward; within one anti-diagonal, go from the bottom row up (larger `i` first).

Constraints: 1 ≤ nums.length ≤ 500, 1 ≤ nums[i].length ≤ 500, total elements ≤ 3000, 1 ≤ nums[i][j] ≤ 10⁵.""", findDiagonalOrder,
 [[[[1, 2, 3], [4, 5, 6], [7, 8, 9]]], [[[1, 2, 3, 4, 5], [6, 7], [8], [9, 10, 11], [12, 13, 14, 15, 16]]], [[[5]]], [[[1], [2], [3]]], [[[1, 2, 3, 4]]]]
 + [fdoCase(ri(3, 20), 20, 100) for _ in range(3)] + [fdoCase(100, 30, 10**5), [[arr(500, 1, 9)] + [[1]] * 499]])

# ---------------- 1464 Maximum Product of Two Elements ----------------
def maxProduct(nums):
    a, b = heapq.nlargest(2, nums); return (a - 1) * (b - 1)
def mxp_b(nums): return max((nums[i] - 1) * (nums[j] - 1) for i in range(len(nums)) for j in range(len(nums)) if i != j)
check(maxProduct, mxp_b, lambda: [arr(ri(2, 8), 1, 10)])
P(1464, "maxProduct", [["nums", "number[]"]], "number",
"""Choose two different indices `i` and `j` of `nums` and return the largest possible value of `(nums[i] - 1) * (nums[j] - 1)`.

Constraints: 2 ≤ nums.length ≤ 500, 1 ≤ nums[i] ≤ 1000.""", maxProduct,
 [[[3, 4, 5, 2]], [[1, 5, 4, 5]], [[3, 7]], [[1, 1]], [[1000, 1, 1000]]]
 + [[arr(ri(3, 50), 1, 100)] for _ in range(3)] + [[arr(500, 1, 1000)]])

dump(__file__)

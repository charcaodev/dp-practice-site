from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 3695 ----------------
def maxAlternatingSum(nums, swaps):
    n = len(nums); par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for p, q in swaps: par[f(p)] = f(q)
    groups = defaultdict(list)
    for i in range(n): groups[f(i)].append(i)
    tot = 0
    for idx in groups.values():
        vals = sorted((nums[i] for i in idx), reverse=True)
        ev = sum(1 for i in idx if i % 2 == 0)
        tot += sum(vals[:ev]) - sum(vals[ev:])
    return tot
def mas_b(nums, swaps):
    start = tuple(nums); seen = {start}; q = [start]
    for s in q:
        for p, r in swaps:
            t = list(s); t[p], t[r] = t[r], t[p]; t = tuple(t)
            if t not in seen: seen.add(t); q.append(t)
    return max(sum(v if i % 2 == 0 else -v for i, v in enumerate(s)) for s in seen)
def masCase(n, m, hi):
    sw = []
    for _ in range(m):
        if n < 2: break
        p, q = R.sample(range(n), 2); sw.append([p, q])
    return [arr(n, 1, hi), sw]
check(maxAlternatingSum, mas_b, lambda: masCase(ri(1, 6), ri(0, 4), 9))
P(3695, "maxAlternatingSum", [["nums", "number[]"], ["swaps", "number[][]"]], "number",
"""The alternating sum of an array is `nums[0] - nums[1] + nums[2] - nums[3] + ...`: elements at even indices are added, elements at odd indices are subtracted.

Each pair `[p, q]` in `swaps` lets you swap `nums[p]` and `nums[q]`. You may use any allowed swap any number of times, in any order. Return the largest alternating sum you can reach.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵, 0 ≤ swaps.length ≤ 2000, 0 ≤ p, q < nums.length, p ≠ q.""", maxAlternatingSum,
 [[[1, 2, 3], [[0, 2], [1, 2]]], [[5, 9, 1], []], [[4, 1, 7, 2], [[1, 3]]], [[7], []], [[3, 3, 3, 3], [[0, 1], [2, 3]]]]
 + [masCase(ri(2, 8), ri(0, 5), 20) for _ in range(5)] + [masCase(60, 30, 100) for _ in range(2)]
 + [masCase(2000, 1000, 10**5)])

# ---------------- 3720 ----------------
def lexGreaterPermutation(s, target):
    n = len(s); L = 0
    c2 = Counter(s)
    for ch in target:
        if c2[ch] == 0: break
        c2[ch] -= 1; L += 1
    # counts after removing target[:i]
    cur = Counter(s)
    for ch in target[:min(L, n - 1)]: cur[ch] -= 1
    for i in range(min(L, n - 1), -1, -1):
        if i < min(L, n - 1): cur[target[i]] += 1
        for c in AZ:
            if c > target[i] and cur[c] > 0:
                cur[c] -= 1
                rest = "".join(ch * cur[ch] for ch in AZ)
                return target[:i] + c + rest
    return ""
def lgp_b(s, target):
    best = None
    for p in set(permutations(s)):
        p = "".join(p)
        if p > target and (best is None or p < best): best = p
    return best or ""
def lgpCase(n, abc):
    s = word(n, abc)
    if R.random() < .5:
        t = list(s); R.shuffle(t)
        if R.random() < .5 and n > 0: t[ri(0, n - 1)] = R.choice(abc)
        return [s, "".join(t)]
    return [s, word(n, abc)]
check(lexGreaterPermutation, lgp_b, lambda: lgpCase(ri(1, 6), "abc"), 400)
P(3720, "lexGreaterPermutation", [["s", "string"], ["target", "string"]], "string",
"""You are given two strings `s` and `target` of the same length, made of lowercase English letters. Return the lexicographically smallest rearrangement of the letters of `s` that is strictly greater than `target`. If no rearrangement of `s` is greater than `target`, return the empty string.

Constraints: 1 ≤ s.length = target.length ≤ 3000, s and target contain only lowercase English letters.""", lexGreaterPermutation,
 [["abc", "bba"], ["leet", "tcod"], ["baba", "bbaa"], ["a", "a"], ["a", "b"], ["zz", "az"], ["aab", "aba"]]
 + [lgpCase(ri(2, 10), "abcd") for _ in range(5)]
 + [lgpCase(3000, AZ), lgpCase(3000, "ab")])

# ---------------- 3723 ----------------
def maxSumOfSquares(num, sum):
    if sum > 9 * num: return ""
    q, r = divmod(sum, 9)
    out = "9" * q
    if len(out) < num: out += str(r) + "0" * (num - q - 1)
    return out
def mss_b(num, sum):
    best = None
    for x in range(10 ** (num - 1), 10 ** num):
        d = [int(c) for c in str(x)]
        if sum_(d) != sum: continue
        key = (sum_(v * v for v in d), x)
        if best is None or key > best: best = key
    return "" if best is None else str(best[1])
import builtins
sum_ = builtins.sum
check(maxSumOfSquares, mss_b, lambda: [ri(1, 4), ri(1, 40)], 150)
P(3723, "maxSumOfSquares", [["num", "number"], ["sum", "number"]], "string",
"""A positive integer is called good if it has exactly `num` digits (no leading zeros) and its digits add up to `sum`. The score of a good integer is the sum of the squares of its digits.

Return, as a string, the good integer with the largest score. If several good integers share the largest score, return the largest of them. If no good integer exists, return the empty string.

Constraints: 1 ≤ num ≤ 3000, 1 ≤ sum ≤ 30000.""", maxSumOfSquares,
 [[2, 3], [2, 17], [1, 10], [1, 1], [3, 27], [4, 28], [5, 9], [6, 50], [3000, 27000], [3000, 26999], [3000, 27001], [3000, 5]])

# ---------------- 3724 ----------------
def minOperations3724(nums1, nums2):
    n = len(nums1); t = nums2[n]
    base = sum_(abs(a - b) for a, b in zip(nums1, nums2))
    extra = min(0 if min(a, b) <= t <= max(a, b) else min(abs(a - t), abs(b - t)) for a, b in zip(nums1, nums2))
    return base + 1 + extra
def mo24_b(nums1, nums2):
    n = len(nums1); t = nums2[n]
    base = sum_(abs(a - b) for a, b in zip(nums1, nums2)); best = None
    for a, b in zip(nums1, nums2):
        for v in range(-1, 12):
            c = base - abs(a - b) + abs(a - v) + abs(v - b) + abs(v - t) + 1
            best = c if best is None else min(best, c)
    return best
check(minOperations3724, mo24_b, lambda: (lambda n: [arr(n, 1, 10), arr(n + 1, 1, 10)])(ri(1, 5)))
P(3724, "minOperations", [["nums1", "number[]"], ["nums2", "number[]"]], "number",
"""You are given `nums1` of length `n` and `nums2` of length `n + 1`. Turn `nums1` into `nums2` using these operations, each costing 1:

- add 1 to any element of `nums1`;
- subtract 1 from any element of `nums1`;
- append a copy of any current element of `nums1` to its end.

Return the minimum number of operations.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ nums1[i], nums2[i] ≤ 10⁵.""", minOperations3724,
 [[[2], [1, 3]], [[1, 3, 6], [2, 4, 5, 3]], [[2, 8], [4, 2, 7]], [[5], [5, 5]], [[1, 1], [1, 1, 9]]]
 + [(lambda n: [arr(n, 1, 20), arr(n + 1, 1, 20)])(ri(1, 8)) for _ in range(4)]
 + [[arr(2000, 1, 10**5), arr(2001, 1, 10**5)]])

# ---------------- 3727 ----------------
def maxAlternatingSum3727(nums):
    sq = sorted(x * x for x in nums); n = len(nums); k = n // 2
    return sum_(sq[k:]) - sum_(sq[:k])
def mas27_b(nums):
    return max(sum_(v * v if i % 2 == 0 else -v * v for i, v in enumerate(p)) for p in permutations(nums))
check(maxAlternatingSum3727, mas27_b, lambda: [arr(ri(1, 6), -9, 9)])
P(3727, "maxAlternatingSum", [["nums", "number[]"]], "number",
"""You may reorder `nums` any way you like. The score of an arrangement is `nums[0]² - nums[1]² + nums[2]² - nums[3]² + ...`: squares at even indices are added, squares at odd indices are subtracted. Return the largest possible score.

Constraints: 1 ≤ nums.length ≤ 10⁴, -4·10⁴ ≤ nums[i] ≤ 4·10⁴.""", maxAlternatingSum3727,
 [[[1, 2, 3]], [[1, -1, 2, -2, 3, -3]], [[-5]], [[4, 4]], [[0, 0, 0]]]
 + [[arr(ri(2, 10), -20, 20)] for _ in range(4)] + [[arr(4000, -4 * 10**4, 4 * 10**4)]])

# ---------------- 3732 ----------------
def maxProduct(nums):
    a = sorted((abs(x) for x in nums), reverse=True)
    return a[0] * a[1] * 10**5
def mp_b(nums):
    n = len(nums); best = None
    for r in range(n):
        for x in (-10**5, 10**5):
            b = nums[:]; b[r] = x
            for i, j, k in combinations(range(n), 3):
                v = b[i] * b[j] * b[k]
                best = v if best is None else max(best, v)
    return best
check(maxProduct, mp_b, lambda: [arr(ri(3, 6), -10, 10)])
P(3732, "maxProduct", [["nums", "number[]"]], "number",
"""You must replace exactly one element of `nums` with any integer in the range `[-10⁵, 10⁵]`. After that, choose three elements at distinct indices. Return the largest product the three chosen elements can have.

Constraints: 3 ≤ nums.length ≤ 10⁵, -10⁵ ≤ nums[i] ≤ 10⁵.""", maxProduct,
 [[[-5, 7, 0]], [[-4, -2, -1, -3]], [[0, 10, 0]], [[0, 0, 0]], [[1, 1, 1]], [[-100000, 100000, 3]]]
 + [[arr(ri(3, 10), -50, 50)] for _ in range(4)] + [[arr(4000, -10**5, 10**5)]])

# ---------------- 3745 ----------------
def maximizeExpressionOfThree(nums):
    a = sorted(nums)
    return a[-1] + a[-2] - a[0]
def me_b(nums):
    return max(nums[i] + nums[j] - nums[k] for i, j, k in permutations(range(len(nums)), 3))
check(maximizeExpressionOfThree, me_b, lambda: [arr(ri(3, 7), -10, 10)])
P(3745, "maximizeExpressionOfThree", [["nums", "number[]"]], "number",
"""Pick three elements `a`, `b` and `c` of `nums` at three distinct indices. Return the largest possible value of `a + b - c`.

Constraints: 3 ≤ nums.length ≤ 100, -100 ≤ nums[i] ≤ 100.""", maximizeExpressionOfThree,
 [[[1, 4, 2, 5]], [[-2, 0, 5, -2, 4]], [[3, 3, 3]], [[-100, -100, -100]], [[100, -100, 100]]]
 + [[arr(ri(3, 12), -100, 100)] for _ in range(4)] + [[arr(100, -100, 100)]])

# ---------------- 3776 ----------------
def minMoves(balance):
    n = len(balance)
    if sum_(balance) < 0: return -1
    neg = [i for i in range(n) if balance[i] < 0]
    if not neg: return 0
    i = neg[0]; need = -balance[i]; cost = 0; d = 1
    while need > 0:
        js = {(i - d) % n, (i + d) % n}
        for j in js:
            if j == i: continue
            take = min(need, balance[j]); need -= take; cost += take * d
            balance[j] -= take
        d += 1
    return cost
def mm_b(balance):
    n = len(balance)
    if sum_(balance) < 0: return -1
    neg = [i for i in range(n) if balance[i] < 0]
    if not neg: return 0
    i = neg[0]; need = -balance[i]
    INF = float("inf"); dp = [0] + [INF] * need
    for j in range(n):
        if j == i: continue
        d = min((i - j) % n, (j - i) % n)
        nd = dp[:]
        for have in range(need + 1):
            if dp[have] == INF: continue
            for g in range(1, balance[j] + 1):
                h = min(need, have + g); nd[h] = min(nd[h], dp[have] + g * d)
        dp = nd
    return dp[need]
def mmCase(n, hi, neglo):
    b = arr(n, 0, hi)
    if R.random() < .9: b[ri(0, n - 1)] = -ri(1, neglo)
    return [b]
check(minMoves, mm_b, lambda: mmCase(ri(1, 7), 4, 15), 300)
P(3776, "minMoves", [["balance", "number[]"]], "number",
"""People sit in a circle; `balance[i]` is the balance of person `i`, and person `n - 1` is next to person `0`. In one move, a person gives exactly 1 unit of their balance to the neighbour on their left or right.

At most one person starts with a negative balance. Return the minimum number of moves after which every balance is non-negative, or `-1` if that cannot happen.

Constraints: 1 ≤ balance.length ≤ 10⁵ (tests use at most 2000), -10⁹ ≤ balance[i] ≤ 10⁹, at most one balance[i] is negative.""", minMoves,
 [[[5, 1, -4]], [[1, 2, -5, 2]], [[-3, 2]], [[0, 0, 0]], [[-1]], [[3]], [[1, 0, 0, 0, 0, -1]]]
 + [mmCase(ri(2, 10), 10, 40) for _ in range(4)]
 + [mmCase(2000, 10**4, 10**6), [[10**4] * 1000 + [-10**7 + 7] + [10**4] * 999]])

# ---------------- 3785 ----------------
def minSwaps(nums, forbidden):
    n = len(nums); cn = Counter(nums); cf = Counter(forbidden)
    for v, c in cn.items():
        if c > n - cf[v]: return -1
    bad = Counter(nums[i] for i in range(n) if nums[i] == forbidden[i])
    tot = sum_(bad.values())
    return max((tot + 1) // 2, max(bad.values(), default=0))
def ms_b(nums, forbidden):
    n = len(nums); start = tuple(nums)
    ok = lambda s: all(s[i] != forbidden[i] for i in range(n))
    dist = {start: 0}; q = deque([start])
    while q:
        s = q.popleft()
        if ok(s): return dist[s]
        for i in range(n):
            for j in range(i + 1, n):
                t = list(s); t[i], t[j] = t[j], t[i]; t = tuple(t)
                if t not in dist: dist[t] = dist[s] + 1; q.append(t)
    return -1
check(minSwaps, ms_b, lambda: (lambda n, k: [arr(n, 1, k), arr(n, 1, k)])(ri(1, 6), ri(1, 4)), 400)
P(3785, "minSwaps", [["nums", "number[]"], ["forbidden", "number[]"]], "number",
"""You are given two arrays `nums` and `forbidden` of the same length `n`. In one operation you may swap `nums[i]` and `nums[j]` for any two distinct indices.

Return the minimum number of swaps needed so that `nums[i] != forbidden[i]` for every index `i`, or `-1` if no sequence of swaps achieves this.

Constraints: 1 ≤ n ≤ 10⁵ (tests use at most 1500), 1 ≤ nums[i], forbidden[i] ≤ 10⁹.""", minSwaps,
 [[[1, 2, 3], [1, 2, 4]], [[4, 6, 6, 5], [4, 6, 5, 5]], [[7, 7], [8, 7]], [[3, 3], [3, 1]], [[1], [2]], [[5, 5, 5, 1], [5, 5, 2, 2]]]
 + [(lambda n, k: [arr(n, 1, k), arr(n, 1, k)])(ri(3, 10), ri(2, 4)) for _ in range(4)]
 + [(lambda a: [a, [x if R.random() < .6 else ri(1, 50) for x in a]])(arr(1500, 1, 50)),
    (lambda a: [a, a[:]])(arr(1000, 1, 10**5))])

# ---------------- 3789 ----------------
def minimumCost(cost1, cost2, costBoth, need1, need2):
    best = None
    for k in {0, min(need1, need2), max(need1, need2)}:
        c = k * costBoth + max(0, need1 - k) * cost1 + max(0, need2 - k) * cost2
        best = c if best is None else min(best, c)
    return best
def mc_b(cost1, cost2, costBoth, need1, need2):
    return min(k * costBoth + max(0, need1 - k) * cost1 + max(0, need2 - k) * cost2
               for k in range(max(need1, need2) + 1))
check(minimumCost, mc_b, lambda: [ri(1, 10), ri(1, 10), ri(1, 20), ri(0, 10), ri(0, 10)], 400)
P(3789, "minimumCost", [["cost1", "number"], ["cost2", "number"], ["costBoth", "number"], ["need1", "number"], ["need2", "number"]], "number",
"""A shop sells three kinds of packs, each in unlimited supply: a pack with one item of type 1 for `cost1`, a pack with one item of type 2 for `cost2`, and a pack with one item of each type for `costBoth`.

Return the minimum total cost to own at least `need1` items of type 1 and at least `need2` items of type 2.

Constraints: 1 ≤ cost1, cost2, costBoth ≤ 10⁶, 0 ≤ need1, need2 ≤ 10⁹.""", minimumCost,
 [[3, 2, 1, 3, 2], [5, 4, 15, 2, 3], [5, 4, 7, 4, 1], [1, 1, 1, 0, 0], [10, 10, 1, 0, 5], [10**6, 10**6, 10**6, 10**9, 10**9],
  [1, 100, 50, 10**9, 7]]
 + [[ri(1, 20), ri(1, 20), ri(1, 40), ri(0, 1000), ri(0, 1000)] for _ in range(4)])

# ---------------- 3796 ----------------
def findMaxVal(n, restrictions, diff):
    INF = float("inf"); cap = [INF] * n; cap[0] = 0
    for i, m in restrictions: cap[i] = min(cap[i], m)
    for i in range(1, n): cap[i] = min(cap[i], cap[i - 1] + diff[i - 1])
    for i in range(n - 2, -1, -1): cap[i] = min(cap[i], cap[i + 1] + diff[i])
    return max(cap)
def fmv_b(n, restrictions, diff):
    lim = [10**9] * n
    for i, m in restrictions: lim[i] = min(lim[i], m)
    best = 0
    def go(i, prev, mx):
        nonlocal best
        if i == n: best = max(best, mx); return
        for v in range(max(0, prev - diff[i - 1]), prev + diff[i - 1] + 1):
            if v <= lim[i]: go(i + 1, v, max(mx, v))
    go(1, 0, 0)
    return best
def fmvCase(n, dhi, mhi, k):
    idx = R.sample(range(1, n), min(k, n - 1)) if n > 1 else []
    return [n, [[i, ri(0, mhi)] for i in idx], arr(n - 1, 0, dhi)]
check(findMaxVal, fmv_b, lambda: fmvCase(ri(2, 6), 3, 6, ri(0, 3)), 300)
P(3796, "findMaxVal", [["n", "number"], ["restrictions", "number[][]"], ["diff", "number[]"]], "number",
"""Build a sequence `a` of `n` non-negative integers with these rules:

- `a[0] = 0`;
- `|a[i + 1] - a[i]| ≤ diff[i]` for every `0 ≤ i < n - 1`;
- for every `[idx, maxVal]` in `restrictions`, `a[idx] ≤ maxVal`.

Return the largest value that can appear anywhere in such a sequence.

Constraints: 2 ≤ n ≤ 10⁵ (tests use at most 3000), 0 ≤ diff[i] ≤ 10, 0 ≤ restrictions.length ≤ n - 1, 1 ≤ idx < n, the idx values are distinct, 0 ≤ maxVal ≤ 10⁶.""", findMaxVal,
 [[5, [[2, 1]], [3, 3, 3, 3]], [4, [], [1, 2, 3]], [3, [[1, 0], [2, 5]], [4, 4]], [2, [], [0]], [2, [[1, 0]], [10]]]
 + [fmvCase(ri(3, 12), 5, 20, ri(0, 5)) for _ in range(4)]
 + [fmvCase(3000, 10, 10**4, 300), fmvCase(3000, 10, 10**6, 0)])

dump(__file__)

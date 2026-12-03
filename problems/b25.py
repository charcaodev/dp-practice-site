from pk import *

# ---------------- 1182 ----------------
def sdc(colors, queries):
    n = len(colors); INF = float("inf")
    L = [[INF] * n for _ in range(4)]; Rr = [[INF] * n for _ in range(4)]
    last = [None] * 4
    for i, c in enumerate(colors):
        last[c] = i
        for k in (1, 2, 3):
            if last[k] is not None: L[k][i] = i - last[k]
    last = [None] * 4
    for i in range(n - 1, -1, -1):
        last[colors[i]] = i
        for k in (1, 2, 3):
            if last[k] is not None: Rr[k][i] = last[k] - i
    out = []
    for i, c in queries:
        d = min(L[c][i], Rr[c][i]); out.append(-1 if d == INF else d)
    return out
def sdc_b(colors, queries):
    out = []
    for i, c in queries:
        ds = [abs(i - j) for j, x in enumerate(colors) if x == c]
        out.append(min(ds) if ds else -1)
    return out
def g1182(n, q, cs=(1, 2, 3)):
    col = [R.choice(cs) for _ in range(n)]
    return [col, [[ri(0, n - 1), ri(1, 3)] for _ in range(q)]]
check(sdc, sdc_b, lambda: g1182(ri(1, 10), ri(1, 6), R.choice([(1, 2, 3), (1, 2), (3,)])))
P(1182, "shortestDistanceColor", [["colors", "number[]"], ["queries", "number[][]"]], "number[]",
"""Each position of `colors` holds a colour 1, 2 or 3. Each query `[i, c]` asks for the smallest distance `|i − j|` such that `colors[j] = c`. Answer `-1` if colour `c` does not appear at all. Return the answers in query order.

Constraints: 1 ≤ colors.length ≤ 3000, 1 ≤ colors[i] ≤ 3, 1 ≤ queries.length ≤ 2000, 0 ≤ i < colors.length, 1 ≤ c ≤ 3.""", sdc,
 [[[1, 1, 2, 1, 3, 2, 2, 3, 3], [[1, 3], [2, 2], [6, 1]]], [[1, 2], [[0, 3]]], [[3, 1, 3], [[1, 3], [0, 2], [2, 1]]],
  [[2], [[0, 2], [0, 1]]], [[1] * 6, [[3, 1], [5, 2]]]]
 + [g1182(ri(1, 40), ri(1, 15)) for _ in range(3)] + [g1182(200, 100, (1, 2))] + [g1182(3000, 2000)])

# ---------------- 1402 ----------------
def dishes(sat):
    s = sorted(sat, reverse=True); tot = best = cur = 0
    for x in s:
        cur += x
        if cur <= 0: break
        tot += cur
    return tot
def dishes_b(sat):
    best = 0
    for m in range(1 << len(sat)):
        sub = sorted(sat[i] for i in range(len(sat)) if m >> i & 1)
        best = max(best, sum((k + 1) * v for k, v in enumerate(sub)))
    return best
check(dishes, dishes_b, lambda: [arr(ri(1, 8), -10, 10)])
P(1402, "maxSatisfaction", [["satisfaction", "number[]"]], "number",
"""A chef has dishes with satisfaction levels `satisfaction[i]`. Each dish takes one unit of time to cook. If a dish is the `t`-th one cooked (t = 1, 2, …), it contributes `t · satisfaction[i]`. The chef may cook the chosen dishes in any order and may skip any dishes. Return the largest possible total contribution (0 if no dish is cooked).

Constraints: 1 ≤ satisfaction.length ≤ 500, −1000 ≤ satisfaction[i] ≤ 1000.""", dishes,
 [[[-1, -8, 0, 5, -9]], [[4, 3, 2]], [[-1, -4, -5]], [[0]], [[7]], [[-2, 5, -1, 0, 3, -3]]]
 + [[arr(ri(1, 30), -20, 20)] for _ in range(4)] + [[arr(500, -1000, 1000)], [arr(500, -1000, 300)]])

# ---------------- 1524 ----------------
def oddsub(arr_):
    ev, od, s, ans = 1, 0, 0, 0
    for x in arr_:
        s += x
        if s % 2: ans += ev; od += 1
        else: ans += od; ev += 1
    return ans % MOD
def oddsub_b(a):
    return sum(1 for i in range(len(a)) for j in range(i, len(a)) if sum(a[i:j + 1]) % 2) % MOD
check(oddsub, oddsub_b, lambda: [arr(ri(1, 10), 1, 6)])
P(1524, "numOfSubarrays", [["arr", "number[]"]], "number",
"""Return how many non-empty runs of consecutive elements of `arr` have an odd sum, modulo 10⁹ + 7.

Constraints: 1 ≤ arr.length ≤ 10⁴, 1 ≤ arr[i] ≤ 100.""", oddsub,
 [[[1, 3, 5]], [[2, 4, 6]], [[1, 2, 3, 4, 5, 6, 7]], [[7]], [[100]], [[1] * 50]]
 + [[arr(ri(1, 40), 1, 100)] for _ in range(3)] + [[arr(6000, 1, 100)], [arr(6000, 1, 2)]])

# ---------------- 1525 ----------------
def goodsplit(s):
    right = Counter(s); left = set(); ans = 0
    for ch in s[:-1]:
        left.add(ch); right[ch] -= 1
        if right[ch] == 0: del right[ch]
        if len(left) == len(right): ans += 1
    return ans
def goodsplit_b(s):
    return sum(1 for i in range(1, len(s)) if len(set(s[:i])) == len(set(s[i:])))
check(goodsplit, goodsplit_b, lambda: [word(ri(1, 12), "abcd")])
P(1525, "numSplits", [["s", "string"]], "number",
"""Cut the string `s` into two non-empty parts, a prefix and the remaining suffix. A cut is good when both parts contain the same number of distinct letters. Return the number of good cuts.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` has only lowercase English letters.""", goodsplit,
 [["aacaba"], ["abcd"], ["aaaaa"], ["a"], ["ab"], ["abcabc"]]
 + [[word(ri(2, 40), "abcde")] for _ in range(3)] + [[word(10000, "abcdefghijklmnopqrstuvwxyz")], [word(10000, "ab") + word(10, "xyz")]])

# ---------------- 1526 ----------------
def minincr(target):
    return target[0] + sum(max(0, target[i] - target[i - 1]) for i in range(1, len(target)))
def minincr_b(t):
    def f(seg, base):
        if not seg: return 0
        m = min(seg); res = m - base; cur = []
        for x in seg + [m]:
            if x == m: res += f(cur, m); cur = []
            else: cur.append(x)
        return res
    return f(list(t), 0)
check(minincr, minincr_b, lambda: [arr(ri(1, 10), 1, 6)])
P(1526, "minNumberOperations", [["target", "number[]"]], "number",
"""Start with an array of zeros of the same length as `target`. In one operation you choose any contiguous subarray and add 1 to each of its elements. Return the minimum number of operations needed to turn the zeros into `target`.

Constraints: 1 ≤ target.length ≤ 10⁴, 1 ≤ target[i] ≤ 10⁵.""", minincr,
 [[[1, 2, 3, 2, 1]], [[3, 1, 1, 2]], [[3, 1, 5, 4, 2]], [[1]], [[5, 5, 5]], [[1, 100000, 1, 100000]]]
 + [[arr(ri(1, 40), 1, 20)] for _ in range(3)] + [[arr(5000, 1, 100000)]])

# ---------------- 1578 ----------------
def rope(colors, t):
    ans = 0; i = 0; n = len(colors)
    while i < n:
        j = i; s = mx = 0
        while j < n and colors[j] == colors[i]: s += t[j]; mx = max(mx, t[j]); j += 1
        ans += s - mx; i = j
    return ans
def rope_b(colors, t):
    n = len(colors); best = float("inf")
    for m in range(1 << n):
        kept = [colors[i] for i in range(n) if not m >> i & 1]
        if all(kept[i] != kept[i + 1] for i in range(len(kept) - 1)):
            best = min(best, sum(t[i] for i in range(n) if m >> i & 1))
    return best
check(rope, rope_b, lambda: (lambda n: [word(n, "ab"), arr(n, 1, 9)])(ri(1, 10)))
P(1578, "minCost", [["colors", "string"], ["neededTime", "number[]"]], "number",
"""Balloons hang on a rope in a row; balloon `i` has colour `colors[i]` and takes `neededTime[i]` seconds to remove. Remove some balloons so that no two adjacent remaining balloons share a colour. Return the minimum total removal time.

Constraints: 1 ≤ colors.length = neededTime.length ≤ 10⁴, `colors` has only lowercase English letters, 1 ≤ neededTime[i] ≤ 10⁴.""", rope,
 [["abaac", [1, 2, 3, 4, 5]], ["abc", [1, 2, 3]], ["aabaa", [1, 2, 3, 4, 1]], ["a", [5]], ["aaaa", [3, 3, 3, 3]], ["bbbab", [9, 1, 4, 2, 2]]]
 + [(lambda n: [word(n, "abc"), arr(n, 1, 50)])(ri(1, 40)) for _ in range(3)] + [[word(5000, "ab"), arr(5000, 1, 10000)]])

# ---------------- 1653 ----------------
def balanced(s):
    b = ans = 0
    for ch in s:
        if ch == "b": b += 1
        else: ans = min(ans + 1, b)
    return ans
def balanced_b(s):
    return min(s[:k].count("b") + s[k:].count("a") for k in range(len(s) + 1))
check(balanced, balanced_b, lambda: [word(ri(1, 14), "ab")])
P(1653, "minimumDeletions", [["s", "string"]], "number",
"""The string `s` consists of letters `'a'` and `'b'`. It is balanced when no `'b'` appears before an `'a'` (every `'a'` comes before every `'b'`). Return the minimum number of characters to delete to make `s` balanced.

Constraints: 1 ≤ s.length ≤ 2·10⁴, `s[i]` is `'a'` or `'b'`.""", balanced,
 [["aababbab"], ["bbaaaaabb"], ["ba"], ["a"], ["bbbb"], ["abab"]]
 + [[word(ri(1, 40), "ab")] for _ in range(3)] + [[word(20000, "ab")], ["b" * 5000 + "a" * 5000]])

# ---------------- 1714 ----------------
def special(nums, queries):
    n = len(nums); B = max(1, int(n ** 0.5)); cache = {}; out = []
    for x, y in queries:
        if y <= B:
            if y not in cache:
                suf = [0] * (n + y)
                for i in range(n - 1, -1, -1): suf[i] = (nums[i] + suf[i + y]) % MOD
                cache[y] = suf
            out.append(cache[y][x])
        else:
            out.append(sum(nums[x::y]) % MOD)
    return out
def special_b(nums, queries):
    return [sum(nums[j] for j in range(x, len(nums)) if (j - x) % y == 0) % MOD for x, y in queries]
def g1714(n, q, hi):
    return [arr(n, 0, hi), [[ri(0, n - 1), ri(1, max(1, n))] if R.random() < .5 else [ri(0, n - 1), ri(1, 4)] for _ in range(q)]]
check(special, special_b, lambda: g1714(ri(1, 12), ri(1, 6), 10**9))
P(1714, "solve", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[x, y]`, add up `nums[j]` over every index `j` with `j ≥ x` and `(j − x)` divisible by `y`, that is `nums[x] + nums[x + y] + nums[x + 2y] + …` while the index stays in range. Return each sum modulo 10⁹ + 7, in query order.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 10⁹, 1 ≤ queries.length ≤ 1000, 0 ≤ x < nums.length, 1 ≤ y ≤ 1000.""", special,
 [[[0, 1, 2, 3, 4, 5, 6, 7], [[0, 3], [5, 1], [4, 2]]], [[100, 200, 101, 201, 102, 202, 103, 203], [[0, 7]]], [[5], [[0, 1], [0, 3]]],
  [[10**9] * 6, [[0, 1], [1, 2]]]]
 + [g1714(ri(1, 30), ri(1, 10), 100) for _ in range(3)] + [g1714(1000, 400, 10**9), g1714(800, 1000, 9)])

# ---------------- 1888 ----------------
def flips(s):
    n = len(s); t = s + s; d0 = 0; best = n
    for i, ch in enumerate(t):
        if int(ch) != i % 2: d0 += 1
        if i >= n and int(t[i - n]) != (i - n) % 2: d0 -= 1
        if i >= n - 1: best = min(best, d0, n - d0)
    return best
def flips_b(s):
    n = len(s); best = n
    for k in range(n):
        r = s[k:] + s[:k]
        for p in (0, 1): best = min(best, sum(int(c) != (i + p) % 2 for i, c in enumerate(r)))
    return best
check(flips, flips_b, lambda: [word(ri(1, 12), "01")])
P(1888, "minFlips", [["s", "string"]], "number",
"""You have a binary string `s` and two kinds of operations:

1. Move the first character of `s` to the end (free, any number of times).
2. Flip any single character (`'0'` ↔ `'1'`).

Return the minimum number of flips needed so that, after some sequence of operations, no two adjacent characters of `s` are equal.

Constraints: 1 ≤ s.length ≤ 10⁴, `s[i]` is `'0'` or `'1'`.""", flips,
 [["111000"], ["010"], ["1110"], ["1"], ["00"], ["0001100"]]
 + [[word(ri(1, 40), "01")] for _ in range(3)] + [[word(10000, "01")], [word(9999, "01")]])

# ---------------- 2086 ----------------
def buckets(h):
    n = len(h); b = [False] * n; ans = 0
    for i, c in enumerate(h):
        if c != "H": continue
        if i > 0 and b[i - 1]: continue
        if i + 1 < n and h[i + 1] == ".": b[i + 1] = True; ans += 1
        elif i > 0 and h[i - 1] == ".": b[i - 1] = True; ans += 1
        else: return -1
    return ans
def buckets_b(h):
    n = len(h); dots = [i for i in range(n) if h[i] == "."]; best = -1
    for m in range(1 << len(dots)):
        S = {dots[k] for k in range(len(dots)) if m >> k & 1}
        if all(i - 1 in S or i + 1 in S for i in range(n) if h[i] == "H"):
            c = len(S)
            if best == -1 or c < best: best = c
    return best
check(buckets, buckets_b, lambda: [word(ri(1, 12), "H.")])
P(2086, "minimumBuckets", [["hamsters", "string"]], "number",
"""In the string `hamsters`, `'H'` marks a hamster and `'.'` an empty spot. You may put food buckets on empty spots. A hamster at index `i` is fed if there is a bucket at index `i − 1` or `i + 1`. Return the minimum number of buckets needed to feed every hamster, or `-1` if it cannot be done.

Constraints: 1 ≤ hamsters.length ≤ 2·10⁴, each character is `'H'` or `'.'`.""", buckets,
 [["H..H"], [".H.H."], [".HHH."], ["H"], ["."], ["H.H.H"], ["HH."]]
 + [[word(ri(1, 40), "H..")] for _ in range(3)] + [["H." * 9000], [word(18000, "H.")]])

# ---------------- 2100 ----------------
def rob_days(sec, time):
    n = len(sec); dn = [0] * n; up = [0] * n
    for i in range(1, n): dn[i] = dn[i - 1] + 1 if sec[i - 1] >= sec[i] else 0
    for i in range(n - 2, -1, -1): up[i] = up[i + 1] + 1 if sec[i + 1] >= sec[i] else 0
    return [i for i in range(n) if dn[i] >= time and up[i] >= time]
def rob_days_b(sec, time):
    n = len(sec); out = []
    for i in range(time, n - time):
        if all(sec[j] >= sec[j + 1] for j in range(i - time, i)) and all(sec[j] <= sec[j + 1] for j in range(i, i + time)): out.append(i)
    return out
check(rob_days, rob_days_b, lambda: [arr(ri(1, 10), 0, 3), ri(0, 4)])
P(2100, "goodDaysToRobBank", [["security", "number[]"], ["time", "number"]], "number[]",
"""`security[i]` is the number of guards on duty on day `i`. Day `i` is good when there are at least `time` days before it and after it, the counts on days `i − time, …, i` never increase from one day to the next, and the counts on days `i, …, i + time` never decrease from one day to the next. Return all good days in increasing order.

Constraints: 1 ≤ security.length ≤ 5000, 0 ≤ security[i] ≤ 10⁵, 0 ≤ time ≤ 5000.""", rob_days,
 [[[5, 3, 3, 3, 5, 6, 2], 2], [[1, 1, 1, 1, 1], 0], [[1, 2, 3, 4, 5, 6], 2], [[4], 0], [[4], 1], [[3, 3, 3, 3, 3], 2]]
 + [[arr(ri(1, 40), 0, 3), ri(0, 3)] for _ in range(3)] + [[arr(5000, 0, 2), 2], [[5000 - i for i in range(1500)] + list(range(1500)), 1499]])

# ---------------- 2163 ----------------
def mindiff(nums):
    n = len(nums) // 3
    h = [-x for x in nums[:n]]; heapq.heapify(h); s = sum(nums[:n]); left = [s]
    for i in range(n, 2 * n):
        heapq.heappush(h, -nums[i]); s += nums[i] + heapq.heappop(h); left.append(s)
    h = nums[2 * n:]; heapq.heapify(h); s = sum(h); right = [s]
    for i in range(2 * n - 1, n - 1, -1):
        heapq.heappush(h, nums[i]); s += nums[i] - heapq.heappop(h); right.append(s)
    right.reverse()
    return min(l - r for l, r in zip(left, right))
def mindiff_b(nums):
    n = len(nums) // 3; best = None
    for rem in combinations(range(3 * n), n):
        rs = set(rem); k = [nums[i] for i in range(3 * n) if i not in rs]
        v = sum(k[:n]) - sum(k[n:])
        if best is None or v < best: best = v
    return best
check(mindiff, mindiff_b, lambda: [arr(3 * ri(1, 3), 1, 9)])
P(2163, "minimumDifference", [["nums", "number[]"]], "number",
"""`nums` has `3n` elements. Delete exactly `n` of them (any positions). The remaining `2n` elements keep their order; let `A` be the sum of the first `n` of them and `B` the sum of the last `n`. Return the smallest possible value of `A − B`.

Constraints: nums.length = 3n, 1 ≤ n ≤ 1500, 1 ≤ nums[i] ≤ 10⁵.""", mindiff,
 [[[3, 1, 2]], [[7, 9, 5, 8, 1, 3]], [[1, 1, 1, 1, 1, 1]], [[5, 5, 1, 9, 2, 2]], [[100000, 1, 50000]]]
 + [[arr(3 * ri(1, 12), 1, 50)] for _ in range(3)] + [[arr(4500, 1, 100000)], [arr(3000, 1, 10)]])

# ---------------- 2167 ----------------
def cars(s):
    n = len(s); best = n; left = 0
    for i, ch in enumerate(s):
        left = min(left + (2 if ch == "1" else 0), i + 1)
        best = min(best, left + n - 1 - i)
    return best
def cars_b(s):
    n = len(s)
    return min(l + (n - r) + 2 * s[l:r].count("1") for l in range(n + 1) for r in range(l, n + 1))
check(cars, cars_b, lambda: [word(ri(1, 12), "01")])
P(2167, "minimumTime", [["s", "string"]], "number",
"""A train is a binary string `s`; `'1'` marks a car carrying illegal goods. You may repeatedly remove a car from the left end (1 unit of time), from the right end (1 unit), or from anywhere in the middle (2 units). Return the minimum total time to remove every car containing illegal goods.

Constraints: 1 ≤ s.length ≤ 18000, `s[i]` is `'0'` or `'1'`.""", cars,
 [["1100101"], ["0010"], ["0000"], ["1"], ["11111"], ["0100010"]]
 + [[word(ri(1, 40), "01")] for _ in range(3)] + [[word(18000, "0001")], [word(18000, "01")]])

# ---------------- 2289 ----------------
def steps(nums):
    st = []; ans = 0
    for x in nums:
        t = 0
        while st and st[-1][0] <= x: t = max(t, st.pop()[1])
        t = t + 1 if st else 0
        ans = max(ans, t); st.append((x, t))
    return ans
def steps_b(nums):
    a = list(nums); k = 0
    while True:
        b = [a[0]] + [a[i] for i in range(1, len(a)) if a[i - 1] <= a[i]]
        if len(b) == len(a): return k
        a = b; k += 1
check(steps, steps_b, lambda: [arr(ri(1, 10), 1, 6)])
P(2289, "totalSteps", [["nums", "number[]"]], "number",
"""In one step, every element `nums[i]` (with `i > 0`) that is smaller than the element just before it, `nums[i − 1]`, is removed. All removals in a step happen at once. Return how many steps are performed until the array stops changing (becomes non-decreasing).

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", steps,
 [[[5, 3, 4, 4, 7, 3, 6, 11, 8, 5, 11]], [[4, 5, 7, 7, 13]], [[10, 1, 2, 3, 4, 5]], [[1]], [[3, 2, 1]], [[7, 7, 7]]]
 + [[arr(ri(1, 40), 1, 20)] for _ in range(3)] + [[arr(2000, 1, 10**9)], [[10**9] + list(range(1, 2000))]])

# ---------------- 2420 ----------------
def goodidx(nums, k):
    n = len(nums); dn = [1] * n; up = [1] * n
    for i in range(1, n):
        if nums[i] <= nums[i - 1]: dn[i] = dn[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]: up[i] = up[i + 1] + 1
    return [i for i in range(k, n - k) if dn[i - 1] >= k and up[i + 1] >= k]
def goodidx_b(nums, k):
    n = len(nums); out = []
    for i in range(k, n - k):
        a = nums[i - k:i]; b = nums[i + 1:i + k + 1]
        if all(a[j] >= a[j + 1] for j in range(k - 1)) and all(b[j] <= b[j + 1] for j in range(k - 1)): out.append(i)
    return out
check(goodidx, goodidx_b, lambda: (lambda n: [arr(n, 1, 3), ri(1, max(1, n // 2))])(ri(3, 12)))
P(2420, "goodIndices", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Index `i` of `nums` is good when `k ≤ i < n − k`, the `k` elements just before it (`nums[i − k .. i − 1]`) never increase from left to right, and the `k` elements just after it (`nums[i + 1 .. i + k]`) never decrease from left to right. The element at `i` itself is not checked. Return all good indices in increasing order.

Constraints: 3 ≤ n = nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁶, 1 ≤ k ≤ n / 2.""", goodidx,
 [[[2, 1, 1, 1, 3, 4, 1], 2], [[2, 1, 1, 2], 2], [[5, 4, 9, 1, 2], 1], [[1, 1, 1], 1], [[3, 2, 1, 1, 2, 3], 3]]
 + [(lambda n: [arr(n, 1, 3), ri(1, n // 2)])(ri(3, 40)) for _ in range(3)] + [[arr(4000, 1, 2), 2], [list(range(1500, 0, -1)) + list(range(1, 1501)), 1500]])

# ---------------- 2439 ----------------
def minmax(nums):
    s = best = 0
    for i, x in enumerate(nums):
        s += x; best = max(best, -(-s // (i + 1)))
    return best
def minmax_b(nums):
    def ok(m):
        carry = 0
        for x in reversed(nums[1:]): carry = max(0, x + carry - m)
        return nums[0] + carry <= m
    lo, hi = 0, max(nums)
    while lo < hi:
        mid = (lo + hi) // 2
        if ok(mid): hi = mid
        else: lo = mid + 1
    return lo
check(minmax, minmax_b, lambda: [arr(ri(2, 10), 0, 9)])
P(2439, "minimizeArrayValue", [["nums", "number[]"]], "number",
"""In one operation, pick an index `i` with `1 ≤ i < n` and `nums[i] > 0`, decrease `nums[i]` by 1 and increase `nums[i − 1]` by 1. After any number of operations, return the smallest possible value of the maximum element of `nums`.

Constraints: 2 ≤ n = nums.length ≤ 3001, 0 ≤ nums[i] ≤ 10⁹.""", minmax,
 [[[3, 7, 1, 6]], [[10, 1]], [[0, 0, 9]], [[0, 0]], [[1, 2, 3, 4]]]
 + [[arr(ri(2, 40), 0, 20)] for _ in range(3)] + [[arr(2000, 0, 10**9)], [[0] * 3000 + [10**9]]])

# ---------------- 2616 ----------------
def pairs(nums, p):
    a = sorted(nums); n = len(a)
    def cnt(m):
        c = i = 0
        while i < n - 1:
            if a[i + 1] - a[i] <= m: c += 1; i += 2
            else: i += 1
        return c
    lo, hi = 0, a[-1] - a[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if cnt(mid) >= p: hi = mid
        else: lo = mid + 1
    return lo
def pairs_b(nums, p):
    best = [float("inf")]
    def go(rest, k, cur):
        if k == 0: best[0] = min(best[0], cur); return
        if len(rest) < 2: return
        go(rest[1:], k, cur)
        for j in range(1, len(rest)):
            go(rest[1:j] + rest[j + 1:], k - 1, max(cur, abs(rest[0] - rest[j])))
    go(list(nums), p, 0)
    return best[0]
check(pairs, pairs_b, lambda: (lambda n: [arr(n, 0, 20), ri(0, n // 2)])(ri(1, 8)))
P(2616, "minimizeMax", [["nums", "number[]"], ["p", "number"]], "number",
"""Choose `p` pairs of indices of `nums` so that no index is used in more than one pair. The cost of a choice is the largest `|nums[i] − nums[j]|` over the chosen pairs (0 if `p = 0`). Return the minimum possible cost.

Constraints: 1 ≤ nums.length ≤ 1500, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ p ≤ nums.length / 2.""", pairs,
 [[[10, 1, 2, 7, 1, 3], 2], [[4, 2, 1, 2], 1], [[5, 1], 0], [[3], 0], [[1, 100], 1], [[8, 8, 8, 8], 2]]
 + [(lambda n: [arr(n, 0, 100), ri(0, n // 2)])(ri(1, 40)) for _ in range(3)] + [[arr(1500, 0, 10**9), 600], [arr(1500, 0, 10**9), 750]])

# ---------------- 2712 ----------------
def eqcost(s):
    n = len(s)
    return sum(min(i, n - i) for i in range(1, n) if s[i] != s[i - 1])
def eqcost_b(s):
    n = len(s); dist = {s: 0}; pq = [(0, s)]
    flip = lambda t: "".join("1" if c == "0" else "0" for c in t)
    while pq:
        d, t = heapq.heappop(pq)
        if d > dist[t]: continue
        if len(set(t)) == 1: return d
        for i in range(n):
            for u, c in ((flip(t[:i + 1]) + t[i + 1:], i + 1), (t[:i] + flip(t[i:]), n - i)):
                if d + c < dist.get(u, 1e18): dist[u] = d + c; heapq.heappush(pq, (d + c, u))
check(eqcost, eqcost_b, lambda: [word(ri(1, 8), "01")], n=150)
P(2712, "minimumCost", [["s", "string"]], "number",
"""`s` is a binary string of length `n`. Two operations are available:

1. Pick `i` and flip every character in `s[0..i]`; this costs `i + 1`.
2. Pick `i` and flip every character in `s[i..n − 1]`; this costs `n − i`.

Flipping turns `'0'` into `'1'` and vice versa. Return the minimum total cost to make all characters of `s` equal.

Constraints: 1 ≤ n = s.length ≤ 18000, `s[i]` is `'0'` or `'1'`.""", eqcost,
 [["0011"], ["010101"], ["1"], ["0000"], ["10"], ["0110"]]
 + [[word(ri(1, 40), "01")] for _ in range(3)] + [[word(18000, "01")], ["0" * 9000 + "1" * 9000]])

# ---------------- 2892 ----------------
def prodmerge(nums, k):
    ans = 0; cur = None
    for x in nums:
        if cur is not None and cur * x <= k: cur *= x
        else: ans += 1; cur = x
    return ans
def prodmerge_b(nums, k):
    seen = {tuple(nums)}; q = deque([tuple(nums)]); best = len(nums)
    while q:
        t = q.popleft(); best = min(best, len(t))
        for i in range(len(t) - 1):
            if t[i] * t[i + 1] <= k:
                u = t[:i] + (t[i] * t[i + 1],) + t[i + 2:]
                if u not in seen: seen.add(u); q.append(u)
    return best
check(prodmerge, prodmerge_b, lambda: [arr(ri(1, 7), 1, 5), ri(1, 30)])
P(2892, "minArrayLength", [["nums", "number[]"], ["k", "number"]], "number",
"""In one operation you may pick two adjacent elements `x` and `y` of `nums` with `x · y ≤ k` and replace both of them by the single element `x · y`. Return the minimum possible length of `nums` after any number of operations.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ 10⁹.""", prodmerge,
 [[[2, 3, 3, 7, 3, 5], 20], [[3, 3, 3, 3], 6], [[5], 1], [[1, 1, 1, 1], 1], [[10, 10], 99], [[2, 1, 5, 1, 3], 10]]
 + [[arr(ri(1, 40), 1, 6), ri(1, 100)] for _ in range(3)] + [[arr(4000, 1, 3), 1000], [arr(1500, 1, 10**9), 10**9]])

# ---------------- 3192 ----------------
def flipones(nums):
    f = 0; ans = 0
    for x in nums:
        if x ^ f == 0: ans += 1; f ^= 1
    return ans
def flipones_b(nums):
    a = list(nums); k = 0
    for i in range(len(a)):
        if a[i] == 0:
            k += 1
            for j in range(i, len(a)): a[j] ^= 1
    return k
check(flipones, flipones_b, lambda: [arr(ri(1, 12), 0, 1)])
P(3192, "minOperations", [["nums", "number[]"]], "number",
"""`nums` is a binary array. In one operation you pick an index `i` and flip every element from `i` to the end of the array (0 ↔ 1). Return the minimum number of operations to make every element equal to 1.

Constraints: 1 ≤ nums.length ≤ 18000, `nums[i]` is 0 or 1.""", flipones,
 [[[0, 1, 1, 0, 1]], [[1, 0, 0, 0]], [[1, 1, 1]], [[0]], [[1]], [[0, 0, 0, 0]]]
 + [[arr(ri(1, 40), 0, 1)] for _ in range(3)] + [[arr(18000, 0, 1)]])

# ---------------- 3229 ----------------
def arreq(nums, target):
    d = [t - x for x, t in zip(nums, target)]; ans = 0; prev = 0
    for x in d:
        if x > 0: ans += max(0, x - max(prev, 0))
        elif x < 0: ans += max(0, -x - max(-prev, 0))
        prev = x
    return ans
def arreq_b(nums, target):
    st = tuple(t - x for x, t in zip(nums, target)); n = len(st)
    seen = {st: 0}; q = deque([st]); goal = (0,) * n
    while q:
        t = q.popleft()
        if t == goal: return seen[t]
        for i in range(n):
            for j in range(i, n):
                for s in (1, -1):
                    u = t[:i] + tuple(v + s for v in t[i:j + 1]) + t[j + 1:]
                    if max(map(abs, u)) <= 3 and u not in seen: seen[u] = seen[t] + 1; q.append(u)
check(arreq, arreq_b, lambda: (lambda n: [arr(n, 1, 3), arr(n, 1, 3)])(ri(1, 4)), n=120)
P(3229, "minimumOperations", [["nums", "number[]"], ["target", "number[]"]], "number",
"""`nums` and `target` have the same length. In one operation you choose a contiguous subarray of `nums` and either add 1 to every element in it or subtract 1 from every element in it. Return the minimum number of operations to make `nums` equal to `target`.

Constraints: 1 ≤ nums.length = target.length ≤ 1500, 1 ≤ nums[i], target[i] ≤ 10⁸.""", arreq,
 [[[3, 5, 1, 2], [4, 6, 2, 4]], [[1, 3, 2], [2, 1, 4]], [[7], [7]], [[5], [1]], [[1, 1, 1], [3, 1, 3]], [[4, 4, 4, 4], [1, 6, 1, 6]]]
 + [(lambda n: [arr(n, 1, 10), arr(n, 1, 10)])(ri(1, 40)) for _ in range(3)] + [[arr(1500, 1, 10**8), arr(1500, 1, 10**8)]])

# ---------------- 3660 ----------------
def jump9(nums):
    n = len(nums); pre = list(accumulate(nums, max)); ans = [0] * n; sufmin = float("inf")
    for i in range(n - 1, -1, -1):
        ans[i] = ans[i + 1] if i + 1 < n and pre[i] > sufmin else pre[i]
        sufmin = min(sufmin, nums[i])
    return ans
def jump9_b(nums):
    n = len(nums); out = []
    for s in range(n):
        seen = {s}; st = [s]
        while st:
            i = st.pop()
            for j in range(n):
                if j not in seen and ((j > i and nums[j] < nums[i]) or (j < i and nums[j] > nums[i])): seen.add(j); st.append(j)
        out.append(max(nums[j] for j in seen))
    return out
check(jump9, jump9_b, lambda: [arr(ri(1, 9), 1, 8)])
P(3660, "maxValue", [["nums", "number[]"]], "number[]",
"""From index `i` of `nums` you may jump to any index `j > i` with `nums[j] < nums[i]`, or to any index `j < i` with `nums[j] > nums[i]`. Jumps can be chained. For every starting index `i`, find the largest value `nums[k]` over all indices `k` reachable from `i` (including `i` itself). Return these values as an array.

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ nums[i] ≤ 10⁹.""", jump9,
 [[[2, 1, 3]], [[2, 3, 1]], [[1, 2, 3, 4]], [[5]], [[4, 4, 4]], [[3, 1, 4, 2, 6, 5]]]
 + [[arr(ri(1, 30), 1, 20)] for _ in range(3)] + [[arr(1200, 1, 10**9)], [list(range(1, 1501))]])

# ---------------- 3738 ----------------
def longnd(nums):
    n = len(nums)
    if n == 1: return 1
    L = [1] * n; Rr = [1] * n
    for i in range(1, n):
        if nums[i] >= nums[i - 1]: L[i] = L[i - 1] + 1
    for i in range(n - 2, -1, -1):
        if nums[i] <= nums[i + 1]: Rr[i] = Rr[i + 1] + 1
    best = min(n, max(L) + 1)
    for i in range(n):
        if i == 0: c = Rr[1] + 1
        elif i == n - 1: c = L[n - 2] + 1
        elif nums[i - 1] <= nums[i + 1]: c = L[i - 1] + 1 + Rr[i + 1]
        else: c = max(L[i - 1], Rr[i + 1]) + 1
        best = max(best, c)
    return best
def longnd_b(nums):
    def lnd(a):
        b = c = 1
        for i in range(1, len(a)):
            c = c + 1 if a[i] >= a[i - 1] else 1; b = max(b, c)
        return b
    best = lnd(nums); vals = set(nums) | {-10**10, 10**10}
    for i in range(len(nums)):
        for v in vals: best = max(best, lnd(nums[:i] + [v] + nums[i + 1:]))
    return best
check(longnd, longnd_b, lambda: [arr(ri(1, 9), -5, 5)])
P(3738, "longestSubarray", [["nums", "number[]"]], "number",
"""You may replace at most one element of `nums` with any integer you like. Return the maximum possible length of a contiguous subarray whose elements are non-decreasing from left to right.

Constraints: 1 ≤ nums.length ≤ 3001, −10⁹ ≤ nums[i] ≤ 10⁹.""", longnd,
 [[[1, 2, 3, 1, 2]], [[2, 2, 2, 2, 2]], [[5, 4, 3, 2, 1]], [[7]], [[1, 5, 2, 3, 4]], [[3, 1, 2, 0, 5, 6]]]
 + [[arr(ri(1, 40), -5, 5)] for _ in range(3)] + [[arr(2000, -10**9, 10**9)], [list(range(1500)) + [-1] + list(range(1500, 3000))]])

dump(__file__)

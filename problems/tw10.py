from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 3794 Reverse String Prefix ----------------
def reversePrefix(s, k):
    return s[:k][::-1] + s[k:]
P(3794, "reversePrefix", [["s", "string"], ["k", "number"]], "string",
"""Reverse the first `k` characters of `s` and leave the rest unchanged. Return the resulting string.

Constraints: 1 ≤ s.length ≤ 100, 1 ≤ k ≤ s.length, `s` consists of lowercase English letters.""", reversePrefix,
 [["abcdef", 3], ["xyz", 1], ["leet", 4], ["a", 1], ["aaaa", 2]]
 + [(lambda w: [w, ri(1, len(w))])(word(ri(1, 100), AZ)) for _ in range(5)])

# ---------------- 3795 Minimum Subarray Length With Distinct Sum At Least K ----------------
def minLength(nums, k):
    cnt = defaultdict(int); s = 0; l = 0; best = math.inf
    for r, x in enumerate(nums):
        cnt[x] += 1
        if cnt[x] == 1: s += x
        while s >= k:
            best = min(best, r - l + 1)
            y = nums[l]; cnt[y] -= 1
            if cnt[y] == 0: s -= y
            l += 1
    return -1 if best == math.inf else best
def minLength_b(nums, k):
    n = len(nums); best = -1
    for i in range(n):
        for j in range(i, n):
            if sum(set(nums[i:j + 1])) >= k:
                if best == -1 or j - i + 1 < best: best = j - i + 1
                break
    return best
check(minLength, minLength_b, lambda: [arr(ri(1, 10), 1, 6), ri(1, 25)], 400)
P(3795, "minLength", [["nums", "number[]"], ["k", "number"]], "number",
"""For a subarray, its *distinct sum* is the sum of the distinct values it contains, each value counted once no matter how often it appears.

Return the length of the shortest non-empty subarray of `nums` whose distinct sum is at least `k`, or `-1` if there is none.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k ≤ 10⁹.""", minLength,
 [[[2, 2, 3, 1], 4], [[3, 2, 3, 4], 5], [[5, 5, 4], 10], [[7], 7], [[1, 1, 1, 1], 2], [[4, 4, 4], 4]]
 + [[arr(ri(5, 60), 1, 20), ri(10, 100)] for _ in range(3)]
 + [[arr(2000, 1, 10**5), ri(10**6, 10**7)], [arr(2000, 1, 50), 1275], [arr(2000, 1, 10**5), 10**9]])

# ---------------- 3814 Maximum Capacity Within Budget ----------------
def maxCapacity(costs, capacity, budget):
    it = sorted(zip(costs, capacity)); cs = [c for c, _ in it]
    pm = []; m = 0
    for _, v in it: m = max(m, v); pm.append(m)
    best = 0
    for i, (c, v) in enumerate(it):
        if c >= budget: break
        best = max(best, v)
        j = min(i, bisect.bisect_left(cs, budget - c))   # partners j < i with cs[j] < budget - c
        if j > 0: best = max(best, v + pm[j - 1])
    return best
def maxCapacity_b(costs, capacity, budget):
    n = len(costs); best = 0
    for i in range(n):
        if costs[i] < budget: best = max(best, capacity[i])
        for j in range(i + 1, n):
            if costs[i] + costs[j] < budget: best = max(best, capacity[i] + capacity[j])
    return best
def mcCase(n, cmax, vmax, bmax):
    return [arr(n, 1, cmax), arr(n, 1, vmax), ri(1, bmax)]
check(maxCapacity, maxCapacity_b, lambda: mcCase(ri(1, 8), 10, 10, 25), 400)
P(3814, "maxCapacity", [["costs", "number[]"], ["capacity", "number[]"], ["budget", "number"]], "number",
"""There are `n` machines; machine `i` costs `costs[i]` and has capacity `capacity[i]`. Choose at most two different machines whose total cost is strictly less than `budget`. Return the largest total capacity you can get (choosing nothing gives `0`).

Constraints: 1 ≤ n ≤ 1500, `costs.length == capacity.length == n`, 1 ≤ costs[i], capacity[i] ≤ 10⁵, 1 ≤ budget ≤ 2·10⁵.""", maxCapacity,
 [[[4, 8, 5, 3], [1, 5, 2, 7], 8], [[3, 5, 7, 4], [2, 4, 3, 6], 7], [[2, 2, 2], [3, 5, 4], 4],
  [[5], [9], 5], [[5], [9], 6], [[1, 1], [2, 3], 3]]
 + [mcCase(ri(5, 60), 50, 100, 120) for _ in range(3)]
 + [mcCase(1500, 10**5, 10**5, 2 * 10**5), mcCase(1000, 1000, 1000, 500)])

# ---------------- 3823 Reverse Letters Then Special Characters ----------------
def reverseByType(s):
    a = list(s)
    for pred in (str.isalpha, lambda c: not c.isalpha()):
        idx = [i for i, c in enumerate(a) if pred(c)]
        vals = [a[i] for i in idx][::-1]
        for i, c in zip(idx, vals): a[i] = c
    return "".join(a)
P(3823, "reverseByType", [["s", "string"]], "string",
"""The string `s` contains lowercase letters and special characters. First reverse the order of the letters among themselves, leaving every special character where it is. Then reverse the order of the special characters among themselves, leaving every letter where it is. Return the result.

Constraints: 1 ≤ s.length ≤ 100, `s` consists of lowercase English letters and the characters `!@#$%^&*()`.""", reverseByType,
 [[")ebc#da@f("], ["z"], ["ab!c"], ["!@#$"], ["abcd"], ["a!b@c#"]]
 + [[word(ri(5, 100), AZ[:8] + "!@#$%^&*()")] for _ in range(4)])

# ---------------- 3845 Maximum Subarray XOR with Bounded Range ----------------
B15 = 15
def maxXor(nums, k):
    n = len(nums); px = [0]
    for x in nums: px.append(px[-1] ^ x)
    ch = [[0, 0]]; cnt = [0]
    def upd(v, d):
        t = 0
        for b in range(B15 - 1, -1, -1):
            bit = v >> b & 1
            if not ch[t][bit]: ch.append([0, 0]); cnt.append(0); ch[t][bit] = len(ch) - 1
            t = ch[t][bit]; cnt[t] += d
    def qry(v):
        t = 0; r = 0
        for b in range(B15 - 1, -1, -1):
            want = (v >> b & 1) ^ 1; c = ch[t][want]
            if c and cnt[c] > 0: r |= 1 << b; t = c
            else: t = ch[t][want ^ 1]
        return r
    mx, mn = deque(), deque(); l = 0; best = 0
    for r in range(n):
        x = nums[r]
        while mx and nums[mx[-1]] <= x: mx.pop()
        while mn and nums[mn[-1]] >= x: mn.pop()
        mx.append(r); mn.append(r)
        upd(px[r], 1)                       # prefix index r is a candidate start
        while nums[mx[0]] - nums[mn[0]] > k:
            upd(px[l], -1); l += 1
            if mx[0] < l: mx.popleft()
            if mn[0] < l: mn.popleft()
        best = max(best, qry(px[r + 1]))
    return best
def maxXor_b(nums, k):
    n = len(nums); best = 0
    for i in range(n):
        x = 0
        for j in range(i, n):
            x ^= nums[j]
            if max(nums[i:j + 1]) - min(nums[i:j + 1]) <= k: best = max(best, x)
    return best
check(maxXor, maxXor_b, lambda: [arr(ri(1, 10), 0, 31), ri(0, 20)], 400)
P(3845, "maxXor", [["nums", "number[]"], ["k", "number"]], "number",
"""A subarray is *allowed* if its largest element minus its smallest element is at most `k`. Return the largest bitwise XOR of all elements of an allowed non-empty subarray of `nums`.

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i] < 2¹⁵, 0 ≤ k < 2¹⁵.""", maxXor,
 [[[5, 4, 5, 6], 2], [[5, 4, 5, 6], 1], [[1, 8], 0], [[7], 0], [[3, 3, 3, 3], 0], [[0, 0], 5]]
 + [[arr(ri(5, 60), 0, 63), ri(0, 30)] for _ in range(3)]
 + [[arr(2000, 0, 2**15 - 1), ri(0, 3000)], [arr(2000, 0, 2**15 - 1), 2**15 - 1], [arr(1500, 1000, 1200), 20]])

# ---------------- 3859 Count Subarrays With K Distinct Integers ----------------
def countSubarrays(nums, k, m):
    n = len(nums); cnt = defaultdict(int); occ = defaultdict(list)
    key = {}; h = []; l = 0; distinct = 0; tot = 0
    for r, x in enumerate(nums):
        occ[x].append(r); cnt[x] += 1
        if cnt[x] == 1: distinct += 1
        while distinct > k:
            y = nums[l]; cnt[y] -= 1
            if cnt[y] == 0: distinct -= 1
            l += 1
        key[x] = occ[x][-m] if len(occ[x]) >= m else -1
        heapq.heappush(h, (key[x], x))
        if distinct == k:
            while True:
                kv, v = h[0]
                if cnt[v] == 0 or key[v] != kv: heapq.heappop(h); continue
                break
            if kv >= l: tot += kv - l + 1
    return tot
def countSubarrays_b(nums, k, m):
    n = len(nums); tot = 0
    for i in range(n):
        c = Counter()
        for j in range(i, n):
            c[nums[j]] += 1
            if len(c) == k and min(c.values()) >= m: tot += 1
    return tot
check(countSubarrays, countSubarrays_b, lambda: [arr(ri(1, 12), 1, 4), ri(1, 3), ri(1, 3)], 500)
P(3859, "countSubarrays", [["nums", "number[]"], ["k", "number"], ["m", "number"]], "number",
"""Count the non-empty subarrays of `nums` that contain exactly `k` distinct values, where each of those values occurs at least `m` times in the subarray.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵, 1 ≤ k, m ≤ nums.length.""", countSubarrays,
 [[[1, 2, 1, 2, 2], 2, 2], [[3, 1, 2, 4], 2, 1], [[5, 5, 5], 1, 2], [[1], 1, 1], [[1, 2, 3], 4, 1], [[7, 7, 7, 7], 1, 5]]
 + [[arr(ri(5, 60), 1, 4), ri(1, 3), ri(1, 3)] for _ in range(3)]
 + [[arr(3000, 1, 5), 3, 4], [arr(3000, 1, 50), 20, 2], [arr(2000, 1, 10**5), 2, 1]])

# ---------------- 3867 Sum of GCD of Formed Pairs ----------------
def gcdSum(nums):
    g = []; mx = 0
    for x in nums: mx = max(mx, x); g.append(math.gcd(x, mx))
    g.sort(); i, j = 0, len(g) - 1; s = 0
    while i < j: s += math.gcd(g[i], g[j]); i += 1; j -= 1
    return s
def gcdSum_b(nums):
    g = sorted(math.gcd(nums[i], max(nums[:i + 1])) for i in range(len(nums))); s = 0
    while len(g) >= 2: s += math.gcd(g.pop(0), g.pop())
    return s
check(gcdSum, gcdSum_b, lambda: [arr(ri(1, 10), 1, 30)])
assert gcdSum([2, 6, 4]) == 2 and gcdSum([3, 6, 2, 8]) == 5
P(3867, "gcdSum", [["nums", "number[]"]], "number",
"""Build an array `prefixGcd` of the same length as `nums`: `prefixGcd[i] = gcd(nums[i], mx)`, where `mx` is the largest value among `nums[0..i]`.

Sort `prefixGcd` in non-decreasing order. Then repeatedly pair the smallest unpaired element with the largest unpaired element and add the gcd of the pair to a total. If the length is odd, the single middle element stays unpaired and is ignored. Return the total.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", gcdSum,
 [[[2, 6, 4]], [[3, 6, 2, 8]], [[5]], [[4, 4]], [[1, 2, 3, 4, 5, 6]], [[12, 18, 6, 9, 24]]]
 + [[arr(ri(5, 40), 1, 60)] for _ in range(3)]
 + [[arr(2000, 1, 10**9)], [arr(2000, 1, 1000)]])

# ---------------- 3884 First Matching Character From Both Ends ----------------
def firstMatchingIndex(s):
    n = len(s)
    for i in range((n + 1) // 2):
        if s[i] == s[n - 1 - i]: return i
    return -1
P(3884, "firstMatchingIndex", [["s", "string"]], "number",
"""Return the smallest index `i` such that `s[i] == s[n - 1 - i]`, where `n` is the length of `s`. Return `-1` if there is no such index.

Constraints: 1 ≤ s.length ≤ 100, `s` consists of lowercase English letters.""", firstMatchingIndex,
 [["abcacbd"], ["abcd"], ["xyx"], ["q"], ["ab"], ["aa"]]
 + [[word(ri(2, 100), "abc")] for _ in range(3)] + [["abcdefghij" * 10], ["ab" * 50]])

# ---------------- 3896 Alternating Prime ----------------
LIM = 100200
SV = bytearray([1]) * LIM; SV[0] = SV[1] = 0
for i in range(2, int(LIM ** .5) + 1):
    if SV[i]: SV[i * i::i] = bytearray(len(SV[i * i::i]))
NXP = [0] * LIM; nxt = None
for v in range(LIM - 1, -1, -1):
    if SV[v]: nxt = v
    NXP[v] = nxt
def minOperations(nums):
    t = 0
    for i, x in enumerate(nums):
        if i % 2 == 0: t += NXP[x] - x
        else:
            y = x
            while SV[y]: y += 1
            t += y - x
    return t
def minOperations_b(nums):
    def isp(v): return v > 1 and all(v % d for d in range(2, int(v ** .5) + 1))
    t = 0
    for i, x in enumerate(nums):
        y = x
        while isp(y) != (i % 2 == 0): y += 1
        t += y - x
    return t
check(minOperations, minOperations_b, lambda: [arr(ri(1, 10), 1, 200)], 400)
P(3896, "minOperations", [["nums", "number[]"]], "number",
"""An array is *alternating prime* if every element at an even index is prime and every element at an odd index is not prime (indices start at 0; 1 is not prime). In one operation you may increase any element by 1. Return the minimum number of operations to make `nums` alternating prime.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁵.""", minOperations,
 [[[1, 2, 3, 4]], [[5, 6, 7, 8]], [[4, 2]], [[1]], [[2, 3]], [[100000, 100000, 99991]]]
 + [[arr(ri(5, 50), 1, 100)] for _ in range(3)]
 + [[arr(3000, 1, 10**5)], [arr(3000, 1, 30)]])

dump(__file__)

from pk import *

def subseqs(a):
    n = len(a)
    for m in range(1, 1 << n):
        yield [a[i] for i in range(n) if m >> i & 1]

def idxsubs(n):
    for m in range(1, 1 << n):
        yield [i for i in range(n) if m >> i & 1]

# ---------------- LIS family ----------------
def arith(arr, difference):
    d = {}
    for x in arr: d[x] = d.get(x - difference, 0) + 1
    return max(d.values())
def arith_b(arr, difference):
    return max(len(s) for s in subseqs(arr) if all(s[i + 1] - s[i] == difference for i in range(len(s) - 1)))
check(arith, arith_b, lambda: [arr(ri(1, 9), -4, 4), ri(-2, 2)])
P(1218, "longestSubsequence", [["arr", "number[]"], ["difference", "number"]], "number",
"""Return the length of the longest subsequence of `arr` in which every element minus the element before it equals `difference`.

Constraints: 1 ≤ arr.length ≤ 3000, −10⁴ ≤ arr[i], difference ≤ 10⁴.""", arith,
 [[[3, 5, 4, 6, 7, 2], 1], [[9, 2, 7, 4, 5, 3, 1], -2], [[4, 4, 1, 4], 0], [[7], 3], [[1, 3, 5], 1]]
 + [[arr(ri(5, 300), -20, 20), ri(-3, 3)] for _ in range(5)] + [[arr(3000, -10000, 10000), 0], [arr(3000, -60, 60), 2]])

def team(scores, ages):
    pl = sorted(zip(ages, scores))
    vals = sorted(set(scores)); idx = {v: i + 1 for i, v in enumerate(vals)}; m = len(vals)
    bit = [0] * (m + 1); best = 0
    for _, s in pl:
        i = idx[s]; q = 0; j = i
        while j: q = max(q, bit[j]); j -= j & -j
        v = q + s; best = max(best, v)
        while i <= m: bit[i] = max(bit[i], v); i += i & -i
    return best
def team_b(scores, ages):
    n = len(scores); best = 0
    for S in idxsubs(n):
        if all(not (ages[i] < ages[j] and scores[i] > scores[j]) for i in S for j in S):
            best = max(best, sum(scores[i] for i in S))
    return best
def gteam():
    n = ri(1, 9); return [arr(n, 1, 8), arr(n, 1, 5)]
check(team, team_b, gteam)
def gteam_big(n, smax, amax): return [arr(n, 1, smax), arr(n, 1, amax)]
P(1626, "bestTeamScore", [["scores", "number[]"], ["ages", "number[]"]], "number",
"""Player `i` has score `scores[i]` and age `ages[i]`. Pick any group of players. The group has a conflict if some player is strictly younger than another player in the group yet has a strictly higher score. Players of the same age never conflict. Return the largest total score of a group without conflicts.

Constraints: 1 ≤ scores.length = ages.length ≤ 1000, 1 ≤ scores[i] ≤ 10⁶, 1 ≤ ages[i] ≤ 1000.""", team,
 [[[2, 6, 4, 9], [1, 2, 3, 4]], [[8, 3, 5, 2], [1, 2, 2, 3]], [[3, 7, 7], [5, 5, 1]], [[7], [3]], [[5, 5, 5], [1, 1, 1]]]
 + [gteam_big(ri(5, 60), 50, 20) for _ in range(4)] + [gteam_big(1000, 10**6, 1000), gteam_big(1000, 100, 50)])

def lis_lens(a):
    t = []; out = []
    for x in a:
        j = bisect.bisect_left(t, x)
        if j == len(t): t.append(x)
        else: t[j] = x
        out.append(j + 1)
    return out
def mountain(nums):
    n = len(nums); L = lis_lens(nums); Rr = lis_lens(nums[::-1])[::-1]
    best = max(L[i] + Rr[i] - 1 for i in range(n) if L[i] > 1 and Rr[i] > 1)
    return n - best
def mountain_b(nums):
    n = len(nums); best = None
    for s in subseqs(nums):
        if len(s) < 3: continue
        for p in range(1, len(s) - 1):
            if all(s[i] < s[i + 1] for i in range(p)) and all(s[i] > s[i + 1] for i in range(p, len(s) - 1)):
                best = len(s) if best is None else max(best, len(s)); break
    return None if best is None else n - best
def gmount(n, hi):
    while True:
        a = arr(n, 1, hi)
        if n > 10 or mountain_b(a) is not None: return a
check(mountain, mountain_b, lambda: [gmount(ri(3, 9), 6)])
P(1671, "minimumMountainRemovals", [["nums", "number[]"]], "number",
"""An array is a mountain if it has at least 3 elements and some index `p` other than the first and last such that the elements strictly increase up to index `p` and strictly decrease after it.

Return the fewest elements you must delete from `nums` so that what remains is a mountain. The input always allows this.

Constraints: 3 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁹.""", mountain,
 [[[2, 5, 3]], [[3, 1, 4, 7, 2, 6, 5, 1]], [[5, 5, 2, 8, 8, 6, 1]], [[1, 2, 3, 4, 4, 3, 2, 1]], [[1, 2, 1, 2, 1]]]
 + [[gmount(ri(5, 60), 20)] for _ in range(4)] + [[gmount(1000, 10**9)], [gmount(1000, 50)]])

def cub(cuboids):
    c = sorted(sorted(x) for x in cuboids); dp = []
    for i, (a, b, h) in enumerate(c):
        best = 0
        for j in range(i):
            if c[j][0] <= a and c[j][1] <= b and c[j][2] <= h: best = max(best, dp[j])
        dp.append(best + h)
    return max(dp)
def cub_b(cuboids):
    n = len(cuboids)
    def go(top, used):
        best = 0
        for i in range(n):
            if used >> i & 1: continue
            for p in set(permutations(cuboids[i])):
                if top is None or all(p[t] <= top[t] for t in range(3)):
                    best = max(best, p[2] + go(p, used | 1 << i))
        return best
    return go(None, 0)
check(cub, cub_b, lambda: [[arr(3, 1, 6) for _ in range(ri(1, 4))]], n=80)
P(1691, "maxHeight", [["cuboids", "number[][]"]], "number",
"""Each `cuboids[i] = [w, l, h]` is a box. You may rotate any box so that any of its three dimensions is the height. Build a single stack from some of the boxes: a box may sit on another box only if each of its width, length and height is no larger than the corresponding dimension of the box below. Return the tallest stack possible.

Constraints: 1 ≤ cuboids.length ≤ 100, 1 ≤ each dimension ≤ 100.""", cub,
 [[[[4, 9, 2], [10, 3, 8], [5, 1, 6]]], [[[30, 2, 20], [6, 40, 9]]], [[[2, 3, 5], [5, 3, 2], [3, 5, 2]]], [[[1, 1, 1]]], [[[2, 2, 2], [3, 1, 3]]]]
 + [[[arr(3, 1, 10) for _ in range(ri(2, 15))]] for _ in range(4)] + [[[arr(3, 1, 100) for _ in range(100)]], [[arr(3, 1, 20) for _ in range(100)]]])

def ideal(s, k):
    dp = [0] * 26
    for ch in s:
        c = ord(ch) - 97
        dp[c] = 1 + max(dp[max(0, c - k):c + k + 1])
    return max(dp)
def ideal_b(s, k):
    return max(len(t) for t in subseqs(list(s)) if all(abs(ord(t[i]) - ord(t[i + 1])) <= k for i in range(len(t) - 1)))
check(ideal, ideal_b, lambda: [word(ri(1, 10), "abcdef"), ri(0, 3)])
P(2370, "longestIdealString", [["s", "string"], ["k", "number"]], "number",
"""Return the length of the longest subsequence of `s` in which every two adjacent letters are at most `k` apart in the alphabet (for example `a` and `c` are 2 apart). The alphabet does not wrap around.

Constraints: 1 ≤ s.length ≤ 10⁴, 0 ≤ k ≤ 25, `s` has only lowercase English letters.""", ideal,
 [["bdgehc", 2], ["mnop", 3], ["zaz", 1], ["q", 0], ["azaz", 25]]
 + [[word(ri(5, 200), "abcdefghijklmnopqrstuvwxyz"), ri(0, 5)] for _ in range(4)] + [[word(10000, "abcdefghijklmnopqrstuvwxyz"), 1], [word(10000, "aeimquy"), 3]])

def lis2(nums, k):
    m = max(nums) + 1; size = 1
    while size < m: size *= 2
    t = [0] * (2 * size); best = 0
    for x in nums:
        lo, hi = max(0, x - k) + size, x + size; q = 0   # query [x-k, x-1]
        while lo < hi:
            if lo & 1: q = max(q, t[lo]); lo += 1
            if hi & 1: hi -= 1; q = max(q, t[hi])
            lo >>= 1; hi >>= 1
        v = q + 1; best = max(best, v); i = x + size
        if t[i] < v:
            t[i] = v; i >>= 1
            while i: t[i] = max(t[2 * i], t[2 * i + 1]); i >>= 1
    return best
def lis2_b(nums, k):
    return max(len(s) for s in subseqs(nums) if all(0 < s[i + 1] - s[i] <= k for i in range(len(s) - 1)))
check(lis2, lis2_b, lambda: [arr(ri(1, 10), 1, 12), ri(1, 4)])
P(2407, "lengthOfLIS", [["nums", "number[]"], ["k", "number"]], "number",
"""Return the length of the longest subsequence of `nums` that is strictly increasing and in which each element exceeds the previous one by at most `k`.

Constraints: 1 ≤ nums.length ≤ 2500, 1 ≤ nums[i], k ≤ 10⁵.""", lis2,
 [[[3, 1, 6, 2, 5, 9, 4, 7, 10], 2], [[10, 6, 8, 1, 14, 20, 6, 9], 6], [[1, 5], 1], [[3, 3, 3], 10], [[9], 1]]
 + [[arr(ri(5, 300), 1, 50), ri(1, 5)] for _ in range(4)] + [[arr(2500, 1, 100000), 100000], [arr(2500, 1, 2000), 3]])

def streak(nums):
    s = set(nums); best = 0
    for x in sorted(s):
        c = 0; y = x
        while y in s: c += 1; y *= y
        best = max(best, c)
    return best if best >= 2 else -1
def streak_b(nums):
    best = -1
    for t in subseqs(nums):
        t = sorted(t)
        if len(t) >= 2 and all(t[i + 1] == t[i] * t[i] for i in range(len(t) - 1)): best = max(best, len(t))
    return best
check(streak, streak_b, lambda: [[R.choice([2, 3, 4, 5, 9, 16, 25, 81, 7]) for _ in range(ri(1, 9))]])
def gstreak(n, hi):
    a = arr(n, 2, hi)
    for _ in range(n // 10):
        x = ri(2, 20)
        while x <= hi:
            if R.random() < .7: a[ri(0, n - 1)] = x
            x *= x
    return a
P(2501, "longestSquareStreak", [["nums", "number[]"]], "number",
"""A square streak is a subsequence of `nums` with at least 2 elements which, once sorted, has every element equal to the square of the element before it. Return the length of the longest square streak, or −1 if there is none.

Constraints: 2 ≤ nums.length ≤ 3000, 2 ≤ nums[i] ≤ 10⁵.""", streak,
 [[[9, 5, 3, 7, 81, 10]], [[2, 3, 5, 6, 7]], [[256, 4, 16, 2, 65536]], [[3, 9, 9, 3]], [[5, 6]]]
 + [[gstreak(ri(10, 200), 1000)] for _ in range(4)] + [[gstreak(3000, 100000)], [arr(2500, 2, 100000)]])

def three(nums):
    d = [0, 0, 0]
    for x in nums:
        a, b, c = d
        a2 = a + (x != 1); b2 = min(a, b) + (x != 2); c2 = min(a, b, c) + (x != 3)
        d = [a2, b2, c2]
    return min(d)
def three_b(nums):
    n = len(nums); best = n
    for S in idxsubs(n):
        t = [nums[i] for i in S]
        if all(t[i] <= t[i + 1] for i in range(len(t) - 1)): best = min(best, n - len(t))
    return best
check(three, three_b, lambda: [arr(ri(1, 10), 1, 3)])
P(2826, "minimumOperations", [["nums", "number[]"]], "number",
"""Every element of `nums` is 1, 2 or 3. In one operation you delete one element. Return the fewest operations that leave `nums` in non-decreasing order.

Constraints: 1 ≤ nums.length ≤ 8000, 1 ≤ nums[i] ≤ 3.""", three,
 [[[3, 1, 2, 1, 3]], [[1, 2, 3, 2, 3, 1, 3]], [[1, 1, 2, 3, 3]], [[3, 2, 1]], [[1]]]
 + [[arr(ri(5, 300), 1, 3)] for _ in range(4)] + [[arr(8000, 1, 3)], [sorted(arr(6000, 1, 3))]])

def gwords(n, abc, lens):
    seen = set(); out = []
    while len(out) < n:
        w = word(R.choice(lens), abc)
        if w not in seen: seen.add(w); out.append(w)
    return out

def alt1(words, groups):
    return 1 + sum(groups[i] != groups[i - 1] for i in range(1, len(groups)))
def alt1_b(words, groups):
    n = len(groups)
    return max(len(S) for S in idxsubs(n) if all(groups[S[i]] != groups[S[i + 1]] for i in range(len(S) - 1)))
def galt1(n): return [gwords(n, "abcdefgh", [1, 2, 3]), arr(n, 0, 1)]
check(alt1, alt1_b, lambda: galt1(ri(1, 9)))
P(2900, "getLongestSubsequence", [["words", "string[]"], ["groups", "number[]"]], "number",
"""You get `n` distinct strings `words` and a binary array `groups`, where `groups[i]` labels `words[i]`. Choose a subsequence of indices such that every two consecutive chosen indices carry different labels. Return the largest number of indices such a subsequence can have.

Constraints: 1 ≤ n = words.length = groups.length ≤ 100, 1 ≤ words[i].length ≤ 10, `groups[i]` is 0 or 1, the strings in `words` are distinct lowercase strings.""", alt1,
 [[["u", "v", "w"], [1, 1, 0]], [["dog", "c", "ox", "e"], [0, 1, 0, 0]], [["x", "y"], [1, 1]], [["q"], [0]]]
 + [galt1(ri(5, 30)) for _ in range(3)] + [galt1(100), [gwords(100, "abcdefghij", [4, 6, 10]), [i % 2 for i in range(100)]]])

def alt2(words, groups):
    n = len(words); dp = [1] * n
    for i in range(n):
        wi = words[i]; L = len(wi); gi = groups[i]; b = 0
        for j in range(i):
            if groups[j] != gi and dp[j] > b:
                wj = words[j]
                if len(wj) == L and sum(x != y for x, y in zip(wi, wj)) == 1: b = dp[j]
        dp[i] = b + 1
    return max(dp)
def alt2_b(words, groups):
    n = len(words)
    def ok(i, j): return groups[i] != groups[j] and len(words[i]) == len(words[j]) and sum(x != y for x, y in zip(words[i], words[j])) == 1
    return max(len(S) for S in idxsubs(n) if all(ok(S[i], S[i + 1]) for i in range(len(S) - 1)))
def galt2(n, abc, lens, g): return [gwords(n, abc, lens), arr(n, 1, g)]
check(alt2, alt2_b, lambda: galt2(ri(1, 9), "ab", [2, 3], 3))
P(2901, "getWordsInLongestSubsequence", [["words", "string[]"], ["groups", "number[]"]], "number",
"""You get `n` distinct strings `words` and an array `groups`, where `groups[i]` labels `words[i]`. Choose a subsequence of indices in which every two consecutive chosen indices `i` and `j` satisfy all of these: `groups[i] ≠ groups[j]`, `words[i]` and `words[j]` have the same length, and they differ in exactly one position. Return the largest number of indices such a subsequence can have.

Constraints: 1 ≤ n = words.length = groups.length ≤ 400, 1 ≤ words[i].length ≤ 10, 1 ≤ groups[i] ≤ n, the strings in `words` are distinct lowercase strings.""", alt2,
 [[["cat", "cot", "dot", "dog"], [1, 2, 1, 1]], [["x", "y", "z"], [1, 2, 3]], [["ab", "cd"], [1, 2]], [["z"], [1]]]
 + [galt2(ri(5, 40), "abc", [2, 3, 4], 4) for _ in range(3)] + [galt2(400, "abc", [4, 5, 6], 5), galt2(400, "ab", [5, 6, 7, 8], 3), galt2(300, "abcdefghijklmnopqrstuvwxyz", [10], 300)])

def balanced(nums):
    keys = sorted(set(x - i for i, x in enumerate(nums))); idx = {v: i + 1 for i, v in enumerate(keys)}; m = len(keys)
    bit = [-(1 << 60)] * (m + 1); best = -(1 << 60)
    for i, x in enumerate(nums):
        p = idx[x - i]; j = p; q = 0
        while j: q = max(q, bit[j]); j -= j & -j
        v = x + q; best = max(best, v)
        while p <= m: bit[p] = max(bit[p], v); p += p & -p
    return best
def balanced_b(nums):
    return max(sum(nums[i] for i in S) for S in idxsubs(len(nums))
               if all(nums[S[t + 1]] - nums[S[t]] >= S[t + 1] - S[t] for t in range(len(S) - 1)))
check(balanced, balanced_b, lambda: [arr(ri(1, 10), -6, 8)])
P(2926, "maxBalancedSubsequenceSum", [["nums", "number[]"]], "number",
"""Pick a non-empty subsequence of `nums` at indices `i₁ < i₂ < … < iₘ`. It is balanced if for every consecutive pair, `nums[iⱼ] − nums[iⱼ₋₁] ≥ iⱼ − iⱼ₋₁`. A single element is always balanced. Return the largest sum of a balanced subsequence.

Constraints: 1 ≤ nums.length ≤ 2000, −10⁹ ≤ nums[i] ≤ 10⁹.""", balanced,
 [[[2, 4, 4, 7]], [[6, -2, -5, 9]], [[-4, -3]], [[0]], [[1, 2, 3, 4, 5]], [[5, 4, 3, 2, 1]]]
 + [[arr(ri(5, 300), -30, 60)] for _ in range(4)] + [[arr(2000, -10**9, 10**9)], [[i * 2 + ri(-3, 3) for i in range(2000)]]])

def consec(nums):
    dp = {}
    for x in sorted(nums):
        dp[x + 1] = dp.get(x, 0) + 1
        dp[x] = dp.get(x - 1, 0) + 1
    return max(dp.values())
def consec_b(nums):
    n = len(nums); best = 0
    for m in range(1 << n):
        s = set(nums[i] + (m >> i & 1) for i in range(n))
        for v in s:
            if v - 1 not in s:
                c = 0
                while v + c in s: c += 1
                best = max(best, c)
    return best
check(consec, consec_b, lambda: [arr(ri(1, 8), 1, 9)])
P(3041, "maxSelectedElements", [["nums", "number[]"]], "number",
"""`nums` holds positive integers. First you may raise any elements by 1 each (each element at most once). Then select one or more elements so that, once sorted, they form a run of consecutive integers such as `[4, 5, 6]`. Return the largest number of elements you can select.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁶.""", consec,
 [[[3, 2, 2, 6, 4]], [[2, 5, 8, 11]], [[1, 1, 1, 1]], [[8]], [[3, 3, 5, 5, 7, 7]]]
 + [[arr(ri(5, 300), 1, 60)] for _ in range(4)] + [[arr(2000, 1, 10**6)], [arr(2000, 1, 1500)]])

def good(nums, k):
    dp = {}; best = [0] * (k + 1)
    for x in nums:
        row = dp.setdefault(x, [0] * (k + 1))
        for j in range(k, -1, -1):
            v = row[j] + 1
            if j and best[j - 1] + 1 > v: v = best[j - 1] + 1
            row[j] = v
            if v > best[j]: best[j] = v
    return max(best)
def good_b(nums, k):
    return max(len(s) for s in subseqs(nums) if sum(s[i] != s[i + 1] for i in range(len(s) - 1)) <= k)
def ggood(n, hi, kmax): return [arr(n, 1, hi), ri(0, min(n, kmax))]
check(good, good_b, lambda: ggood(ri(1, 10), 4, 4))
P(3176, "maximumLength", [["nums", "number[]"], ["k", "number"]], "number",
"""Call a sequence good if at most `k` of its adjacent pairs hold different values. Return the length of the longest good subsequence of `nums`.

Constraints: 1 ≤ nums.length ≤ 500, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ min(nums.length, 25).""", good,
 [[[3, 1, 3, 3, 2], 1], [[2, 4, 6, 8, 2], 0], [[5, 5, 5], 0], [[7], 1], [[1, 2, 1, 2, 1, 2], 1]]
 + [ggood(ri(10, 100), 6, 25) for _ in range(4)] + [ggood(500, 20, 25), [arr(500, 1, 10**9), 25], [arr(500, 1, 3), 0]])

P(3177, "maximumLength", [["nums", "number[]"], ["k", "number"]], "number",
"""Call a sequence good if at most `k` of its adjacent pairs hold different values. Return the length of the longest good subsequence of `nums`. This version has larger inputs.

Constraints: 1 ≤ nums.length ≤ 3000, 1 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ min(nums.length, 50).""", good,
 [[[3, 1, 3, 3, 2], 1], [[2, 4, 6, 8, 2], 0], [[4, 4, 2, 4], 1], [[7], 1], [[1, 2, 1, 2, 1, 2], 1]]
 + [ggood(ri(10, 300), 8, 50) for _ in range(3)] + [ggood(3000, 100, 50), [arr(1500, 1, 10**9), 50], [arr(2000, 1, 5), 3]])

def valid1(nums):
    e = sum(x % 2 == 0 for x in nums); o = len(nums) - e
    alt = 0; last = -1
    for x in nums:
        if x % 2 != last: alt += 1; last = x % 2
    return max(e, o, alt)
def valid_b(nums, k):
    return max(len(s) for s in subseqs(nums) if len({(s[i] + s[i + 1]) % k for i in range(len(s) - 1)}) <= 1)
check(valid1, lambda a: valid_b(a, 2), lambda: [arr(ri(2, 10), 1, 9)])
P(3201, "maximumLength", [["nums", "number[]"]], "number",
"""A sequence `s` is valid if `(s[0] + s[1]) % 2`, `(s[1] + s[2]) % 2`, … are all the same. Return the length of the longest valid subsequence of `nums`.

Constraints: 2 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁷.""", valid1,
 [[[2, 3, 5, 6]], [[3, 4, 3, 3, 4, 3, 4]], [[1, 3]], [[2, 4, 6, 1]], [[1, 2, 4, 6, 3, 5]]]
 + [[arr(ri(5, 300), 1, 100)] for _ in range(4)] + [[arr(2500, 1, 10**7)], [[ri(0, 4) * 2 + 1 for _ in range(5000)]]])

def valid2(nums, k):
    dp = [[0] * k for _ in range(k)]; best = 0
    for x in nums:
        r = x % k; row = dp[r]
        for p in range(k):
            v = dp[p][r] + 1; row[p] = v
            if v > best: best = v
    return best
check(valid2, valid_b, lambda: [arr(ri(2, 10), 1, 12), ri(1, 5)])
P(3202, "maximumLength", [["nums", "number[]"], ["k", "number"]], "number",
"""A sequence `s` is valid if `(s[0] + s[1]) % k`, `(s[1] + s[2]) % k`, … are all the same. Return the length of the longest valid subsequence of `nums`.

Constraints: 2 ≤ nums.length ≤ 1000, 1 ≤ nums[i] ≤ 10⁷, 1 ≤ k ≤ 1000.""", valid2,
 [[[6, 7, 8, 9, 10], 2], [[2, 5, 1, 4, 2, 5], 3], [[5, 10], 1], [[3, 8], 1000], [[1, 2, 3, 10, 2], 6]]
 + [[arr(ri(5, 200), 1, 100), ri(2, 10)] for _ in range(4)] + [[arr(1000, 1, 10**7), 150], [arr(200, 1, 10**7), 1000], [arr(1000, 1, 50), 7]])

def goodsum(nums):
    cnt = {}; sm = {}; tot = 0
    for x in nums:
        c = (1 + cnt.get(x - 1, 0) + cnt.get(x + 1, 0)) % MOD
        s = (x * c + sm.get(x - 1, 0) + sm.get(x + 1, 0)) % MOD
        cnt[x] = (cnt.get(x, 0) + c) % MOD; sm[x] = (sm.get(x, 0) + s) % MOD
        tot = (tot + s) % MOD
    return tot
def goodsum_b(nums):
    return sum(sum(s) for s in subseqs(nums) if all(abs(s[i] - s[i + 1]) == 1 for i in range(len(s) - 1))) % MOD
check(goodsum, goodsum_b, lambda: [arr(ri(1, 10), 0, 4)])
P(3351, "sumOfGoodSubsequences", [["nums", "number[]"]], "number",
"""A subsequence is good if every two adjacent elements in it differ by exactly 1. Every single element on its own is a good subsequence. Subsequences taken at different index sets count separately even if their values match. Return the sum, over all good subsequences of `nums`, of the sum of their elements, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁵.""", goodsum,
 [[[2, 3, 2]], [[5, 6, 7]], [[7, 7]], [[0]], [[0, 1, 0, 1]]]
 + [[arr(ri(5, 300), 0, 6)] for _ in range(4)] + [[arr(3000, 0, 3)], [arr(2500, 0, 100000)], [arr(3000, 50, 60)]])

def decdiff(nums):
    F = [[0] * 300 for _ in range(301)]; ans = 1
    for x in nums:
        ex = [0] * 300
        for d in range(300):
            b = 0
            if x - d >= 1: b = F[x - d][d]
            if x + d <= 300 and F[x + d][d] > b: b = F[x + d][d]
            if b: ex[d] = b + 1
        row = F[x]; cur = 1
        for d in range(299, -1, -1):
            if ex[d] > cur: cur = ex[d]
            if cur > row[d]: row[d] = cur
        if cur > ans: ans = cur
    return ans
def decdiff_b(nums):
    return max(len(s) for s in subseqs(nums)
               if all(abs(s[i + 1] - s[i]) <= abs(s[i] - s[i - 1]) for i in range(1, len(s) - 1)))
check(decdiff, decdiff_b, lambda: [arr(ri(2, 10), 1, R.choice([5, 300]))])
P(3409, "longestSubsequence", [["nums", "number[]"]], "number",
"""For a subsequence `s₀, s₁, …, sₘ` of `nums`, look at the absolute differences `|s₁ − s₀|, |s₂ − s₁|, …`. Return the length of the longest subsequence whose differences form a non-increasing sequence.

Constraints: 2 ≤ nums.length ≤ 600, 1 ≤ nums[i] ≤ 300.""", decdiff,
 [[[20, 9, 3]], [[8, 7, 5, 6, 4, 3]], [[5, 15, 5, 14, 5, 15]], [[1, 1]], [[1, 300]]]
 + [[arr(ri(5, 60), 1, 30)] for _ in range(3)] + [[arr(600, 1, 300)], [arr(400, 1, 20)]])

# ---------------- two strings ----------------
def wild(s, p):
    m = len(p); dp = [False] * (m + 1); dp[0] = True
    for j in range(m): dp[j + 1] = dp[j] and p[j] == "*"
    for ch in s:
        nd = [False] * (m + 1)
        for j in range(m):
            c = p[j]
            if c == "*": nd[j + 1] = nd[j] or dp[j + 1]
            else: nd[j + 1] = dp[j] and (c == "?" or c == ch)
        dp = nd
    return dp[m]
def wild_b(s, p):
    return re.fullmatch("".join(".*" if c == "*" else "." if c == "?" else c for c in p), s, re.S) is not None
def gwild(n, m):
    s = word(n, "ab"); p = "".join(R.choice("ab??**") for _ in range(m))
    return [s, p]
def gwild_match(n):
    s = word(n, "abc"); p = []; i = 0
    while i < n:
        r = R.random()
        if r < .15: j = ri(i, n); p.append("*"); i = j
        elif r < .3: p.append("?"); i += 1
        else: p.append(s[i]); i += 1
    return [s, "".join(p)]
check(wild, wild_b, lambda: gwild(ri(0, 8), ri(0, 6)), n=400)
P(44, "isMatch", [["s", "string"], ["p", "string"]], "boolean",
"""Decide whether pattern `p` matches all of string `s`. In the pattern, `?` matches any one character and `*` matches any run of characters, including an empty one. Every other pattern character matches only itself.

Constraints: 0 ≤ s.length, p.length ≤ 300, `s` has only lowercase letters, `p` has only lowercase letters, `?` and `*`.""", wild,
 [["bb", "b"], ["xyzw", "x*w"], ["ab", "?c"], ["", "***"], ["", "?"], ["cabdab", "*a*b"], ["badcd", "b*d?d"], ["abc", ""]]
 + [gwild(ri(1, 12), ri(1, 8)) for _ in range(6)] + [gwild_match(ri(20, 60)) for _ in range(3)]
 + [gwild_match(300), ["a" * 300, "*" + "a*" * 100 + "b"], gwild(300, 300)])

def issub(s, t):
    it = iter(t)
    return all(c in it for c in s)
def issub_b(s, t):
    @lru_cache(None)
    def f(i, j):
        if i == len(s): return True
        if j == len(t): return False
        return (s[i] == t[j] and f(i + 1, j + 1)) or f(i, j + 1)
    return f(0, 0)
check(issub, issub_b, lambda: [word(ri(0, 5), "ab"), word(ri(0, 10), "abc")])
def gsub(n, m, yes):
    t = word(m, "abcdefghijklmnopqrstuvwxyz")
    if yes: return ["".join(t[i] for i in sorted(R.sample(range(m), n))), t]
    return [word(n, "abcdefghijklmnopqrstuvwxyz"), t]
P(392, "isSubsequence", [["s", "string"], ["t", "string"]], "boolean",
"""Return whether `s` can be obtained from `t` by deleting zero or more characters without reordering the rest.

Constraints: 0 ≤ s.length ≤ 100, 0 ≤ t.length ≤ 10⁴, both strings have only lowercase letters.""", issub,
 [["bdf", "abcdefg"], ["fdb", "abcdefg"], ["", "xyz"], ["a", ""], ["", ""], ["zz", "z"]]
 + [gsub(ri(1, 10), ri(10, 50), R.random() < .5) for _ in range(4)] + [gsub(100, 10000, True), gsub(100, 10000, False), ["a" * 100, "a" * 99 + "b" * 9901]])

def ring(ring, key):
    n = len(ring); pos = defaultdict(list)
    for i, c in enumerate(ring): pos[c].append(i)
    cur = {0: 0}
    for c in key:
        nxt = {}
        for j in pos[c]:
            nxt[j] = min(v + min(abs(i - j), n - abs(i - j)) for i, v in cur.items())
        cur = nxt
    return min(cur.values()) + len(key)
RING = ring
def ring_b(ring, key):
    n = len(ring); dist = {(0, 0): 0}; pq = [(0, 0, 0)]
    while pq:
        d, p, k = heapq.heappop(pq)
        if k == len(key): return d
        if d > dist[(p, k)]: continue
        nb = [((p + 1) % n, k), ((p - 1) % n, k)]
        if ring[p] == key[k]: nb.append((p, k + 1))
        for st in nb:
            if d + 1 < dist.get(st, 1 << 30): dist[st] = d + 1; heapq.heappush(pq, (d + 1, *st))
def gring(n, m, abc):
    r = word(n, abc); return [r, "".join(R.choice(r) for _ in range(m))]
check(RING, ring_b, lambda: gring(ri(1, 8), ri(1, 5), "abc"))
P(514, "findRotateSteps", [["ring", "string"], ["key", "string"]], "number",
"""A dial has the characters of `ring` written clockwise around it. Position 0 starts at the top. To spell `key`, for each of its characters in order you rotate the dial until a position holding that character is at the top, then press a button. Rotating by one position in either direction costs 1 step, and each press costs 1 step. Return the fewest steps needed to spell all of `key`. Every character of `key` appears in `ring`.

Constraints: 1 ≤ ring.length, key.length ≤ 100, both strings have only lowercase letters.""", RING,
 [["banana", "nab"], ["abcde", "ea"], ["aaa", "aaaa"], ["z", "z"], ["abcabc", "cba"]]
 + [gring(ri(3, 20), ri(1, 15), "abcd") for _ in range(4)] + [gring(100, 100, "abcdefghijklmnopqrstuvwxyz"), gring(100, 100, "abcde")])

def lcs(a, b):
    m = len(b); dp = [0] * (m + 1)
    for ch in a:
        prev = 0
        for j in range(m):
            t = dp[j + 1]
            dp[j + 1] = prev + 1 if ch == b[j] else (dp[j] if dp[j] > t else t)
            prev = t
    return dp[m]
def delop(word1, word2): return len(word1) + len(word2) - 2 * lcs(word1, word2)
def delop_b(word1, word2):
    @lru_cache(None)
    def f(i, j):
        if i == len(word1): return len(word2) - j
        if j == len(word2): return len(word1) - i
        r = 1 + min(f(i + 1, j), f(i, j + 1))
        return min(r, f(i + 1, j + 1)) if word1[i] == word2[j] else r
    return f(0, 0)
check(delop, delop_b, lambda: [word(ri(1, 8), "abc"), word(ri(1, 8), "abc")])
P(583, "minDistance", [["word1", "string"], ["word2", "string"]], "number",
"""In one step you delete one character from either string. Return the fewest steps that make `word1` and `word2` equal.

Constraints: 1 ≤ word1.length, word2.length ≤ 300, both strings have only lowercase letters.""", delop,
 [["pat", "tap"], ["horse", "hose"], ["abc", "abc"], ["a", "b"], ["ab", "ba"]]
 + [[word(ri(3, 40), "abcd"), word(ri(3, 40), "abcd")] for _ in range(4)] + [[word(300, "abcdefghijklmnopqrstuvwxyz"), word(300, "abcdefghijklmnopqrstuvwxyz")], [word(300, "ab"), word(250, "ab")]])

def asc(s1, s2):
    m = len(s2); dp = [0] * (m + 1)
    for ch in s1:
        prev = 0; o = ord(ch)
        for j in range(m):
            t = dp[j + 1]
            dp[j + 1] = prev + o if ch == s2[j] else (dp[j] if dp[j] > t else t)
            prev = t
    return sum(map(ord, s1)) + sum(map(ord, s2)) - 2 * dp[m]
def asc_b(s1, s2):
    @lru_cache(None)
    def f(i, j):
        if i == len(s1): return sum(map(ord, s2[j:]))
        if j == len(s2): return sum(map(ord, s1[i:]))
        r = min(ord(s1[i]) + f(i + 1, j), ord(s2[j]) + f(i, j + 1))
        return min(r, f(i + 1, j + 1)) if s1[i] == s2[j] else r
    return f(0, 0)
check(asc, asc_b, lambda: [word(ri(1, 8), "abcz"), word(ri(1, 8), "abcz")])
P(712, "minimumDeleteSum", [["s1", "string"], ["s2", "string"]], "number",
"""Deleting a character costs its ASCII code (for example `a` costs 97). Return the cheapest total cost of deletions from `s1` and `s2` that makes the two strings equal.

Constraints: 1 ≤ s1.length, s2.length ≤ 300, both strings have only lowercase letters.""", asc,
 [["pat", "tap"], ["remove", "move"], ["abc", "abc"], ["a", "z"], ["za", "az"]]
 + [[word(ri(3, 40), "abcz"), word(ri(3, 40), "abcz")] for _ in range(4)] + [[word(300, "abcdefghijklmnopqrstuvwxyz"), word(300, "abcdefghijklmnopqrstuvwxyz")], [word(300, "az"), word(280, "az")]])

dump(__file__)

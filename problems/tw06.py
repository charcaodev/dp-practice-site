from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 2067 Number of Equal Count Substrings ----------------
def equalCountSubstrings(s, count):
    n, tot = len(s), 0
    for u in range(1, 27):
        L = u * count
        if L > n: break
        c = [0] * 26; good = 0
        for i, ch in enumerate(s):
            x = ord(ch) - 97; c[x] += 1
            if c[x] == count: good += 1
            elif c[x] == count + 1: good -= 1
            if i >= L:
                y = ord(s[i - L]) - 97; c[y] -= 1
                if c[y] == count: good += 1
                elif c[y] == count - 1: good -= 1
            if i >= L - 1 and good == u: tot += 1
    return tot
def ecs_b(s, count):
    t = 0
    for i in range(len(s)):
        for j in range(i + 1, len(s) + 1):
            if all(v == count for v in Counter(s[i:j]).values()): t += 1
    return t
check(equalCountSubstrings, ecs_b, lambda: [word(ri(1, 12), "abc"), ri(1, 3)], 300)
P(2067, "equalCountSubstrings", [["s", "string"], ["count", "number"]], "number",
"""A substring of `s` is an *equal count substring* if every distinct letter that appears in it appears exactly `count` times.

Return the number of equal count substrings of `s` (substrings at different positions count separately).

Constraints: 1 ≤ s.length ≤ 4000, 1 ≤ count ≤ 4000, `s` consists of lowercase English letters.""", equalCountSubstrings,
 [["aaabcbbcc", 3], ["abcd", 2], ["a", 5], ["aaaa", 1], ["abab", 1], ["zz", 1]]
 + [[word(ri(5, 60), "abc"), ri(1, 4)] for _ in range(4)]
 + [[word(4000, "ab"), 2], [word(4000, AZ), 1], [word(4000, "abcde"), 3]])

# ---------------- 2071 Maximum Number of Tasks You Can Assign ----------------
def maxTaskAssign(tasks, workers, pills, strength):
    tasks = sorted(tasks); workers = sorted(workers)
    def ok(k):
        if k == 0: return True
        ws = workers[-k:]; dq = deque(); p = pills; ti = 0
        for w in ws:
            while ti < k and tasks[ti] <= w + strength:
                dq.append(tasks[ti]); ti += 1
            if not dq: return False
            if dq[0] <= w: dq.popleft()
            else:
                if p == 0: return False
                p -= 1; dq.pop()
        return True
    lo, hi = 0, min(len(tasks), len(workers))
    while lo < hi:
        m = (lo + hi + 1) // 2
        if ok(m): lo = m
        else: hi = m - 1
    return lo
def mta_b(tasks, workers, pills, strength):
    best = 0
    def go(i, used, p, cnt):
        nonlocal best
        best = max(best, cnt)
        if i == len(tasks): return
        go(i + 1, used, p, cnt)
        for j, w in enumerate(workers):
            if used >> j & 1: continue
            if w >= tasks[i]: go(i + 1, used | 1 << j, p, cnt + 1)
            elif p and w + strength >= tasks[i]: go(i + 1, used | 1 << j, p - 1, cnt + 1)
    go(0, 0, pills, 0)
    return best
check(maxTaskAssign, mta_b, lambda: [arr(ri(1, 5), 0, 10), arr(ri(1, 5), 0, 10), ri(0, 3), ri(0, 6)], 300)
P(2071, "maxTaskAssign", [["tasks", "number[]"], ["workers", "number[]"], ["pills", "number"], ["strength", "number"]], "number",
"""Task `i` needs strength `tasks[i]`, and worker `j` has strength `workers[j]`. Each worker can do at most one task, and only a task whose requirement is at most the worker's strength.

You also have `pills` magic pills. A pill raises one worker's strength by `strength`; each worker can take at most one pill.

Return the maximum number of tasks that can be done.

Constraints: 1 ≤ tasks.length, workers.length ≤ 2000, 0 ≤ pills ≤ workers.length, 0 ≤ tasks[i], workers[j], strength ≤ 10⁹.""", maxTaskAssign,
 [[[3, 2, 1], [0, 3, 3], 1, 1], [[5, 4], [0, 0, 0], 1, 5], [[10, 15, 30], [0, 10, 10, 10, 10], 3, 10],
  [[5, 9, 8, 5, 9], [1, 6, 4, 2, 6], 1, 5], [[7], [1], 0, 100], [[0], [0], 0, 0]]
 + [[arr(ri(1, 50), 0, 100), arr(ri(1, 50), 0, 100), ri(0, 20), ri(0, 60)] for _ in range(3)]
 + [[arr(1500, 0, 10**9), arr(1200, 0, 10**9), 600, 3 * 10**8], [arr(1500, 1, 1000), arr(1200, 1, 800), 400, 300]])

# ---------------- 2090 K Radius Subarray Averages ----------------
def getAverages(nums, k):
    n = len(nums); out = [-1] * n; w = 2 * k + 1
    if w > n: return out
    s = sum(nums[:w])
    for c in range(k, n - k):
        out[c] = s // w
        if c + k + 1 < n: s += nums[c + k + 1] - nums[c - k]
    return out
def ga_b(nums, k):
    n = len(nums)
    return [sum(nums[i - k:i + k + 1]) // (2 * k + 1) if i - k >= 0 and i + k < n else -1 for i in range(n)]
check(getAverages, ga_b, lambda: [arr(ri(1, 12), 0, 20), ri(0, 6)])
P(2090, "getAverages", [["nums", "number[]"], ["k", "number"]], "number[]",
"""For each index `i`, the *k-radius average* is the average of `nums[i - k], ..., nums[i + k]` (2k + 1 elements), rounded down to an integer. If fewer than `k` elements exist on either side of `i`, it is -1.

Return the array of k-radius averages for every index.

Constraints: 1 ≤ nums.length ≤ 4000, 0 ≤ nums[i] ≤ 10⁵, 0 ≤ k ≤ 5000.""", getAverages,
 [[[7, 4, 3, 9, 1, 8, 5, 2, 6], 3], [[100000], 0], [[8], 100000 // 20]]
 + [[[1, 2, 3], 1], [[5, 5], 1]]
 + [[arr(ri(1, 40), 0, 100), ri(0, 10)] for _ in range(3)]
 + [[arr(4000, 0, 9), 200], [arr(1500, 0, 10**5), 1]])

# ---------------- 2095 Delete the Middle Node of a Linked List ----------------
def deleteMiddle(head):
    a = head[:]; del a[len(a) // 2]; return a
def deleteMiddle_ptr(head):
    h = lnode(head)
    if h.next is None: return []
    slow, fast = h, h.next.next
    while fast and fast.next: slow = slow.next; fast = fast.next.next
    slow.next = slow.next.next
    return llist(h)
check(deleteMiddle, deleteMiddle_ptr, lambda: [arr(ri(1, 10), 1, 9)])
P(2095, "deleteMiddle", [["head", "ListNode"]], "ListNode",
"""Remove the middle node of a linked list and return the head of the modified list. For a list of `n` nodes indexed from 0, the middle node is node `⌊n / 2⌋`. A list with one node becomes empty.

Constraints: 1 ≤ number of nodes ≤ 5000, 1 ≤ Node.val ≤ 10⁵.""", deleteMiddle,
 [[[1, 3, 4, 7, 1, 2, 6]], [[1, 2, 3, 4]], [[2, 1]], [[5]], [[9, 9, 9]]]
 + [[arr(ri(2, 30), 1, 100)] for _ in range(3)] + [[arr(5000, 1, 99)]])

# ---------------- 2105 Watering Plants II ----------------
def minimumRefill(plants, capacityA, capacityB):
    i, j, a, b, r = 0, len(plants) - 1, capacityA, capacityB, 0
    while i < j:
        if a < plants[i]: r += 1; a = capacityA
        a -= plants[i]
        if b < plants[j]: r += 1; b = capacityB
        b -= plants[j]
        i += 1; j -= 1
    if i == j and max(a, b) < plants[i]: r += 1
    return r
assert minimumRefill([2, 2, 3, 3], 5, 5) == 1
assert minimumRefill([2, 2, 3, 3], 3, 4) == 2
assert minimumRefill([5], 10, 8) == 0
assert minimumRefill([1, 2, 4, 4, 5], 6, 5) == 2
assert minimumRefill([3, 4, 3], 4, 4) == 1   # both have 1 left at the middle plant
def wpCase(n, cap):
    p = arr(n, 1, cap); m = max(p)
    return [p, ri(m, m + cap), ri(m, m + cap)]
P(2105, "minimumRefill", [["plants", "number[]"], ["capacityA", "number"], ["capacityB", "number"]], "number",
"""Plants stand in a row; plant `i` needs `plants[i]` units of water. Alice starts at the left end with a full can of capacity `capacityA`, and Bob starts at the right end with a full can of capacity `capacityB`. They water at the same time, one plant per step, Alice moving right and Bob moving left.

Each of them waters a plant fully in one go: if their can holds less than the plant needs, they first refill it to full instantly (this counts as one refill). If they reach the same plant, only the one with more water in their can waters it (Alice on a tie), refilling first if needed.

Return the total number of refills.

Constraints: 1 ≤ plants.length ≤ 6000, 1 ≤ plants[i] ≤ 10⁶, max(plants) ≤ capacityA, capacityB ≤ 10⁹.""", minimumRefill,
 [[[2, 2, 3, 3], 5, 5], [[2, 2, 3, 3], 3, 4], [[5], 10, 8], [[1, 2, 4, 4, 5], 6, 5], [[3, 4, 3], 4, 4], [[7, 7, 7], 7, 7]]
 + [wpCase(ri(1, 40), 10) for _ in range(3)] + [wpCase(6000, 9), wpCase(2000, 10**6)])

# ---------------- 2107 Number of Unique Flavors After Sharing K Candies ----------------
def shareCandies(candies, k):
    n = len(candies); c = Counter(candies[k:]); best = len(c)
    for i in range(k, n):
        c[candies[i - k]] += 1
        c[candies[i]] -= 1
        if c[candies[i]] == 0: del c[candies[i]]
        best = max(best, len(c))
    return best
def sc_b(candies, k):
    return max(len(set(candies[:i] + candies[i + k:])) for i in range(len(candies) - k + 1))
check(shareCandies, sc_b, lambda: (lambda a: [a, ri(0, len(a))])(arr(ri(1, 10), 1, 5)))
P(2107, "shareCandies", [["candies", "number[]"], ["k", "number"]], "number",
"""Candies lie in a row, and `candies[i]` is the flavor of candy `i`. You must give exactly `k` consecutive candies to your sister and keep the rest.

Return the maximum number of distinct flavors you can keep.

Constraints: 1 ≤ candies.length ≤ 4000, 1 ≤ candies[i] ≤ 10⁵, 0 ≤ k ≤ candies.length.""", shareCandies,
 [[[1, 2, 2, 3, 4, 3], 3], [[2, 2, 2, 2, 3, 3], 2], [[2, 4, 5], 0], [[7], 1], [[1, 2, 3], 3], [[5, 5, 5, 5], 2]]
 + [(lambda a: [a, ri(0, len(a))])(arr(ri(5, 50), 1, 10)) for _ in range(3)]
 + [[arr(4000, 1, 1000), 800], [arr(2500, 1, 10**5), 7]])

# ---------------- 2108 Find First Palindromic String in the Array ----------------
def firstPalindrome(words):
    return next((w for w in words if w == w[::-1]), "")
P(2108, "firstPalindrome", [["words", "string[]"]], "string",
"""Return the first string in `words` that reads the same forwards and backwards. If there is none, return the empty string `""`.

Constraints: 1 ≤ words.length ≤ 100, 1 ≤ words[i].length ≤ 100, lowercase English letters only.""", firstPalindrome,
 [[["abc", "car", "ada", "racecar", "cool"]], [["notapalindrome", "racecar"]], [["def", "ghi"]], [["a"]], [["ab", "ba"]]]
 + [[[word(ri(1, 4), "ab") for _ in range(ri(1, 20))]] for _ in range(4)]
 + [[[word(100, "ab") for _ in range(99)] + ["x" * 100]]])

# ---------------- 2109 Adding Spaces to a String ----------------
def addSpaces(s, spaces):
    out, j = [], 0
    for i, ch in enumerate(s):
        if j < len(spaces) and spaces[j] == i: out.append(" "); j += 1
        out.append(ch)
    return "".join(out)
def as_b(s, spaces):
    for i in reversed(spaces): s = s[:i] + " " + s[i:]
    return s
check(addSpaces, as_b, lambda: (lambda s: [s, sorted(R.sample(range(len(s)), ri(1, len(s))))])(word(ri(1, 10), "ab")))
def spCase(n, m):
    s = word(n, AZ + AZ.upper()); return [s, sorted(R.sample(range(n), m))]
P(2109, "addSpaces", [["s", "string"], ["spaces", "number[]"]], "string",
"""`spaces` is a strictly increasing list of indices into `s`. Insert one space just before each character `s[spaces[j]]` and return the resulting string.

Constraints: 1 ≤ s.length ≤ 4000, 1 ≤ spaces.length ≤ s.length, 0 ≤ spaces[j] < s.length, `spaces` is strictly increasing, `s` consists of English letters.""", addSpaces,
 [["HelloThereWorld", [5, 10]], ["abcd", [0, 1, 2, 3]], ["xyz", [0]], ["Q", [0]]]
 + [spCase(ri(2, 40), 2) for _ in range(3)] + [spCase(4000, 1000), spCase(2000, 2000)])

# ---------------- 2122 Recover the Original Array ----------------
def recoverArray(nums):
    a = sorted(nums); n = len(a) // 2
    for j in range(1, len(a)):
        d = a[j] - a[0]
        if d <= 0 or d % 2: continue
        c = Counter(a); res = []
        for x in a:
            if c[x] == 0: continue
            if c[x + d] == 0: break
            c[x] -= 1; c[x + d] -= 1; res.append(x + d // 2)
        if len(res) == n: return res
    return []
def ra_b(nums):
    n = len(nums) // 2; best = None
    for L in combinations(range(2 * n), n):
        Ls = set(L)
        lo = sorted(nums[i] for i in L); hi = sorted(nums[i] for i in range(2 * n) if i not in Ls)
        d = hi[0] - lo[0]
        if d > 0 and d % 2 == 0 and all(h - l == d for l, h in zip(lo, hi)):
            cand = (d // 2, [l + d // 2 for l in lo])
            if best is None or cand < best: best = cand
    return best[1]
def raCase(n, hi, kmax):
    k = ri(1, kmax); base = arr(n, k + 1, hi)
    v = [x - k for x in base] + [x + k for x in base]; R.shuffle(v); return [v]
check(recoverArray, ra_b, lambda: raCase(ri(1, 5), 12, 5), 200)
P(2122, "recoverArray", [["nums", "number[]"]], "number[]",
"""Someone had an array `arr` of `n` positive integers and chose a positive integer `k`. They built `lower[i] = arr[i] - k` and `higher[i] = arr[i] + k`, then lost `arr` and `k` and mixed `lower` and `higher` together into `nums`, of length `2n`, in some order.

Recover `arr` and return it sorted in ascending order. Several values of `k` may explain `nums`; use the smallest positive `k` that works. At least one valid `k` exists.

Constraints: 2 ≤ nums.length ≤ 1000 and is even, 1 ≤ nums[i] ≤ 10⁹, the test data is generated from a real `arr` and `k`.""", recoverArray,
 [[[2, 10, 6, 4, 8, 12]], [[1, 1, 3, 3]], [[5, 435]], [[1, 3, 3, 5]], [[3, 3, 3, 3, 5, 5, 5, 5]]]
 + [raCase(ri(2, 10), 30, 6) for _ in range(3)]
 + [raCase(500, 10**9 - 10**6, 10**6), raCase(500, 50, 3), [[7] * 250 + [9] * 250 + [11] * 250 + [13] * 250]])

# ---------------- 2130 Maximum Twin Sum of a Linked List ----------------
def pairSum(head):
    n = len(head); return max(head[i] + head[n - 1 - i] for i in range(n // 2))
def ps_ptr(head):
    h = lnode(head); slow = fast = h; prev = None
    while fast:
        fast = fast.next.next
        nx = slow.next; slow.next = prev; prev = slow; slow = nx
    best = 0
    while slow: best = max(best, prev.val + slow.val); prev = prev.next; slow = slow.next
    return best
check(pairSum, ps_ptr, lambda: [arr(2 * ri(1, 6), 1, 20)])
P(2130, "pairSum", [["head", "ListNode"]], "number",
"""A linked list has an even number of nodes `n`. Node `i` (0-indexed) and node `n - 1 - i` are *twins*, and their *twin sum* is the sum of their values.

Return the largest twin sum in the list.

Constraints: 2 ≤ number of nodes ≤ 6000 and is even, 1 ≤ Node.val ≤ 10⁵.""", pairSum,
 [[[5, 4, 2, 1]], [[4, 2, 2, 3]], [[1, 100000]], [[3, 3, 3, 3, 3, 3]]]
 + [[arr(2 * ri(1, 15), 1, 100)] for _ in range(3)] + [[arr(6000, 1, 99)], [arr(2000, 1, 10**5)]])

# ---------------- 2134 Minimum Swaps to Group All 1's Together II ----------------
def minSwaps(nums):
    n, k = len(nums), sum(nums)
    if k == 0: return 0
    cur = sum(nums[:k]); best = cur
    for i in range(1, n):
        cur += nums[(i + k - 1) % n] - nums[i - 1]; best = max(best, cur)
    return k - best
def msw_b(nums):
    n, k = len(nums), sum(nums)
    return min(k - sum(nums[(i + t) % n] for t in range(k)) for i in range(n))
check(minSwaps, msw_b, lambda: [arr(ri(1, 12), 0, 1)])
P(2134, "minSwaps", [["nums", "number[]"]], "number",
"""`nums` is a circular binary array: its first and last elements are adjacent. A swap exchanges the values at any two positions.

Return the minimum number of swaps needed so that all the 1s sit in one contiguous block of the circle.

Constraints: 1 ≤ nums.length ≤ 10⁴, nums[i] is 0 or 1.""", minSwaps,
 [[[0, 1, 0, 1, 1, 0, 0]], [[0, 1, 1, 1, 0, 0, 1, 1, 0]], [[1, 0, 0, 1]], [[0, 0, 0]], [[1]], [[1, 1, 1]]]
 + [[arr(ri(5, 40), 0, 1)] for _ in range(3)] + [[arr(10**4, 0, 1)], [[R.choice([0, 0, 0, 1]) for _ in range(6000)]]])

# ---------------- 2149 Rearrange Array Elements by Sign ----------------
def rearrangeArray(nums):
    p = [x for x in nums if x > 0]; q = [x for x in nums if x < 0]
    return [v for pair in zip(p, q) for v in pair]
def raCase2(m):
    v = [ri(1, 10**5) for _ in range(m)] + [-ri(1, 10**5) for _ in range(m)]; R.shuffle(v); return [v]
P(2149, "rearrangeArray", [["nums", "number[]"]], "number[]",
"""`nums` has even length and contains equally many positive and negative integers (no zeros). Rearrange it so that signs alternate, starting with a positive number, and the positives keep their original relative order, as do the negatives. Return the rearranged array.

Constraints: 2 ≤ nums.length ≤ 2400 and is even, 1 ≤ |nums[i]| ≤ 10⁵, half of the elements are positive and half negative.""", rearrangeArray,
 [[[3, 1, -2, -5, 2, -4]], [[-1, 1]], [[-3, -7, 4, 9]], [[5, -5, 5, -5]]]
 + [raCase2(ri(1, 15)) for _ in range(3)] + [raCase2(700), [[-ri(1, 9) for _ in range(1200)] + [ri(1, 9) for _ in range(1200)]]])

# ---------------- 2156 Find Substring With Given Hash Value ----------------
def subStrHash(s, power, modulo, k, hashValue):
    n = len(s); h = 0; pk = pow(power, k, modulo); ans = 0
    for i in range(n - 1, -1, -1):
        h = (h * power + ord(s[i]) - 96) % modulo
        if i + k < n: h = (h - (ord(s[i + k]) - 96) * pk) % modulo
        if i + k <= n and h == hashValue: ans = i
    return s[ans:ans + k]
def hs(t, p, m): return sum((ord(c) - 96) * pow(p, i, m) for i, c in enumerate(t)) % m
def shs_b(s, power, modulo, k, hashValue):
    for i in range(len(s) - k + 1):
        if hs(s[i:i + k], power, modulo) == hashValue: return s[i:i + k]
def shCase(n, abc, pmax, mmax):
    s = word(n, abc); k = ri(1, n); p = ri(1, pmax); m = ri(1, mmax); i = ri(0, n - k)
    return [s, p, m, k, hs(s[i:i + k], p, m)]
check(subStrHash, shs_b, lambda: shCase(ri(1, 10), "abc", 30, 20), 300)
def shBig(n, k):
    s = word(n, AZ); p = ri(2, 10**9); m = ri(10**8, 10**9); i = ri(min(n // 2, n - k), n - k)
    return [s, p, m, k, hs(s[i:i + k], p, m)]
P(2156, "subStrHash", [["s", "string"], ["power", "number"], ["modulo", "number"], ["k", "number"], ["hashValue", "number"]], "string",
"""Give each lowercase letter a value: `val('a') = 1`, ..., `val('z') = 26`. The hash of a string `t` of length `k` is

`hash(t) = (val(t[0])·p⁰ + val(t[1])·p¹ + ... + val(t[k-1])·pᵏ⁻¹) mod m`.

Return the first (leftmost) substring of `s` of length `k` whose hash with `p = power` and `m = modulo` equals `hashValue`. Such a substring always exists. Note that intermediate products can exceed 2⁵³.

Constraints: 1 ≤ k ≤ s.length ≤ 5000, 1 ≤ power, modulo ≤ 10⁹, 0 ≤ hashValue < modulo, `s` consists of lowercase English letters.""", subStrHash,
 [["leetcode", 7, 20, 2, 0], ["fbxzaad", 31, 100, 3, 32], ["abc", 1, 1, 1, 0]]
 + [shCase(ri(5, 30), "abc", 100, 50) for _ in range(3)] + [shCase(40, "ab", 3, 5)]
 + [shBig(5000, 300), shBig(5000, 1), shBig(4000, 4000)])

# ---------------- 2161 Partition Array According to Given Pivot ----------------
def pivotArray(nums, pivot):
    return [x for x in nums if x < pivot] + [x for x in nums if x == pivot] + [x for x in nums if x > pivot]
def pvCase(n, lo, hi):
    a = arr(n, lo, hi); return [a, R.choice(a)]
P(2161, "pivotArray", [["nums", "number[]"], ["pivot", "number"]], "number[]",
"""`pivot` is one of the values in `nums`. Rearrange `nums` so that every element less than `pivot` comes first, then every element equal to `pivot`, then every element greater than `pivot`. Within the "less" group and within the "greater" group, keep the elements in their original relative order. Return the result.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁶ ≤ nums[i] ≤ 10⁶, `pivot` occurs in `nums`.""", pivotArray,
 [[[9, 12, 5, 10, 14, 3, 10], 10], [[-3, 4, 3, 2], 2], [[1], 1], [[2, 2, 2], 2]]
 + [pvCase(ri(2, 30), -10, 10) for _ in range(3)] + [pvCase(1200, -10**6, 10**6), pvCase(3000, 0, 9)])

# ---------------- 2193 Minimum Number of Moves to Make Palindrome ----------------
def minMovesToMakePalindrome(s):
    a = list(s); res = 0
    while a:
        j = len(a) - 1 - a[::-1].index(a[0])
        if j == 0:
            res += len(a) // 2; a.pop(0)
        else:
            res += len(a) - 1 - j; a.pop(j); a.pop(0)
    return res
def mmp_b(s):
    dist = {s: 0}; q = deque([s])
    while q:
        t = q.popleft()
        if t == t[::-1]: return dist[t]
        for i in range(len(t) - 1):
            u = t[:i] + t[i + 1] + t[i] + t[i + 2:]
            if u not in dist: dist[u] = dist[t] + 1; q.append(u)
def palPerm(n, abc):
    half = [R.choice(abc) for _ in range(n // 2)]
    v = half + half + ([R.choice(abc)] if n % 2 else []); R.shuffle(v); return "".join(v)
check(minMovesToMakePalindrome, mmp_b, lambda: [palPerm(ri(1, 8), "abc")], 200)
P(2193, "minMovesToMakePalindrome", [["s", "string"]], "number",
"""In one move you may swap two adjacent characters of `s`. Return the minimum number of moves needed to turn `s` into a palindrome. The input can always be rearranged into a palindrome.

Constraints: 1 ≤ s.length ≤ 1200, `s` consists of lowercase English letters and some permutation of it is a palindrome.""", minMovesToMakePalindrome,
 [["aabb"], ["letelt"], ["z"], ["abcba"], ["aab"], ["ccbbaa"]]
 + [[palPerm(ri(5, 40), "abcd")] for _ in range(3)] + [[palPerm(1200, AZ)], [palPerm(1199, "ab")]])

# ---------------- 2200 Find All K-Distant Indices in an Array ----------------
def findKDistantIndices(nums, key, k):
    n = len(nums); out = []; last = -1
    for j in range(n):
        if nums[j] == key:
            for i in range(max(last + 1, j - k), min(n, j + k + 1)): out.append(i)
            last = min(n - 1, j + k)
    return out
def fk_b(nums, key, k):
    return [i for i in range(len(nums)) if any(nums[j] == key and abs(i - j) <= k for j in range(len(nums)))]
def fkCase(n, hi):
    a = arr(n, 1, hi); return [a, R.choice(a), ri(1, n)]
check(findKDistantIndices, fk_b, lambda: fkCase(ri(1, 12), 4))
P(2200, "findKDistantIndices", [["nums", "number[]"], ["key", "number"], ["k", "number"]], "number[]",
"""An index `i` is *k-distant* if some index `j` with `|i - j| ≤ k` has `nums[j] == key`. Return all k-distant indices in increasing order.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 1000, `key` occurs in `nums`, 1 ≤ k ≤ nums.length.""", findKDistantIndices,
 [[[3, 4, 9, 1, 3, 9, 5], 9, 1], [[2, 2, 2, 2, 2], 2, 2], [[1], 1, 1], [[1, 5, 1, 1, 1, 1, 5], 5, 1]]
 + [fkCase(ri(5, 40), 6) for _ in range(3)] + [[(lambda a: a[:1000] + [7] + a[1001:])(arr(2000, 1, 1000)), 7, 3], [[1] * 2000, 1, 2000]])

# ---------------- 2260 Minimum Consecutive Cards to Pick Up ----------------
def minimumCardPickup(cards):
    last = {}; best = 10**9
    for i, c in enumerate(cards):
        if c in last: best = min(best, i - last[c] + 1)
        last[c] = i
    return -1 if best == 10**9 else best
def mcp_b(cards):
    n = len(cards)
    return min((j - i + 1 for i in range(n) for j in range(i + 1, n) if cards[i] == cards[j]), default=-1)
check(minimumCardPickup, mcp_b, lambda: [arr(ri(1, 10), 0, 8)])
P(2260, "minimumCardPickup", [["cards", "number[]"]], "number",
"""`cards[i]` is the value of the i-th card in a row. Return the minimum number of consecutive cards you must pick up so that the picked cards include two with the same value. Return -1 if that is impossible.

Constraints: 1 ≤ cards.length ≤ 2500, 0 ≤ cards[i] ≤ 10⁶.""", minimumCardPickup,
 [[[3, 4, 2, 3, 4, 7]], [[1, 0, 5, 3]], [[6, 6]], [[8]], [[1, 2, 3, 1, 2, 2]]]
 + [[arr(ri(3, 40), 0, 30)] for _ in range(3)] + [[R.sample(range(10**6), 2500)], [arr(1500, 0, 10**6)]])

# ---------------- 2269 Find the K-Beauty of a Number ----------------
def divisorSubstrings(num, k):
    s = str(num)
    return sum(1 for i in range(len(s) - k + 1) if int(s[i:i + k]) and num % int(s[i:i + k]) == 0)
P(2269, "divisorSubstrings", [["num", "number"], ["k", "number"]], "number",
"""Write `num` in decimal (no leading zeros). The *k-beauty* of `num` is the number of its substrings of length `k` that, read as an integer (leading zeros allowed), are a divisor of `num`. A substring equal to 0 is never a divisor. Substrings at different positions count separately.

Return the k-beauty of `num`.

Constraints: 1 ≤ num ≤ 10⁹, 1 ≤ k ≤ number of digits of num.""", divisorSubstrings,
 [[240, 2], [430043, 2], [7, 1], [1000000000, 1], [1000000000, 10], [111111111, 3], [123456789, 9], [10203, 2]]
 + [(lambda x: [x, ri(1, len(str(x)))])(ri(1, 10**9)) for _ in range(5)])

# ---------------- 2300 Successful Pairs of Spells and Potions ----------------
def successfulPairs(spells, potions, success):
    p = sorted(potions); m = len(p)
    return [m - bisect.bisect_left(p, (success + s - 1) // s) for s in spells]
def sp_b(spells, potions, success): return [sum(1 for q in potions if s * q >= success) for s in spells]
check(successfulPairs, sp_b, lambda: [arr(ri(1, 6), 1, 10), arr(ri(1, 6), 1, 10), ri(1, 60)])
P(2300, "successfulPairs", [["spells", "number[]"], ["potions", "number[]"], ["success", "number"]], "number[]",
"""A spell of strength `a` and a potion of strength `b` form a successful pair if `a · b ≥ success`. For each spell, count the potions it forms a successful pair with. Return the counts in the order of `spells`.

Constraints: 1 ≤ spells.length, potions.length ≤ 2000, 1 ≤ spells[i], potions[j] ≤ 10⁵, 1 ≤ success ≤ 10¹⁰.""", successfulPairs,
 [[[5, 1, 3], [1, 2, 3, 4, 5], 7], [[3, 1, 2], [8, 5, 8], 16], [[1], [1], 10**10]]
 + [[arr(ri(1, 30), 1, 20), arr(ri(1, 30), 1, 20), ri(1, 400)] for _ in range(3)]
 + [[arr(1500, 1, 10**5), arr(2000, 1, 10**5), ri(1, 10**10)], [[10**5] * 10, [10**5] * 10, 10**10]])

# ---------------- 2330 Valid Palindrome IV ----------------
def makePalindrome(s):
    return sum(s[i] != s[-1 - i] for i in range(len(s) // 2)) <= 2
def mp_b(s):
    n = len(s)
    for i in range(n):
        for c in "abc":
            t = s[:i] + c + s[i + 1:]
            if t != s and t == t[::-1]: return True
            for j in range(i + 1, n):
                for d in "abc":
                    u = t[:j] + d + t[j + 1:]
                    if t != s and u != t and u == u[::-1]: return True
    return False
check(makePalindrome, mp_b, lambda: [word(ri(1, 7), "abc")], 300)
P(2330, "makePalindrome", [["s", "string"]], "boolean",
"""In one operation you can change any single character of `s` into any other lowercase letter. Return `true` if `s` can be turned into a palindrome using exactly one or exactly two operations, and `false` otherwise.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of lowercase English letters.""", makePalindrome,
 [["abcdba"], ["aa"], ["abcdef"], ["a"], ["abcd"], ["abcde"], ["racecar"]]
 + [[word(ri(4, 12), "ab")] for _ in range(3)] + [["ab" * 5000], ["a" * 4999 + "bc" + "a" * 4999]])

# ---------------- 2332 The Latest Time to Catch a Bus ----------------
def latestTimeCatchTheBus(buses, passengers, capacity):
    b = sorted(buses); p = sorted(passengers); j = 0; c = 0
    for t in b:
        c = capacity
        while j < len(p) and p[j] <= t and c > 0: j += 1; c -= 1
    ans = b[-1] if c > 0 else p[j - 1]
    ps = set(p)
    while ans in ps: ans -= 1
    return ans
def ltb_b(buses, passengers, capacity):
    ps = set(passengers); best = None
    for t in range(1, max(buses) + 1):
        if t in ps: continue
        q = sorted(passengers + [t]); j = 0; got = False
        for bt in sorted(buses):
            c = capacity
            while j < len(q) and q[j] <= bt and c > 0:
                if q[j] == t: got = True
                j += 1; c -= 1
        if got: best = t
    return best
def ltCase(nb, npas, hi, cap):
    return [R.sample(range(2, hi + 1), nb), R.sample(range(2, hi + 1), npas), cap]
check(latestTimeCatchTheBus, ltb_b, lambda: ltCase(ri(1, 4), ri(1, 8), 15, ri(1, 3)), 300)
P(2332, "latestTimeCatchTheBus", [["buses", "number[]"], ["passengers", "number[]"], ["capacity", "number"]], "number",
"""`buses[i]` is the departure time of bus `i` and `passengers[j]` is the arrival time of passenger `j` at the station; all bus times are distinct and all passenger times are distinct. Every bus holds at most `capacity` passengers.

When a bus leaves at time `t`, the waiting passengers who arrived at or before `t` board in order of arrival until the bus is full; the rest wait for a later bus.

You want to catch a bus too. You may arrive at any integer time that is not the arrival time of another passenger. Return the latest such time at which you still get on some bus.

Constraints: 1 ≤ buses.length, passengers.length ≤ 1200, 1 ≤ capacity ≤ 1200, 2 ≤ buses[i], passengers[j] ≤ 10⁹.""", latestTimeCatchTheBus,
 [[[10, 20], [2, 17, 18, 19], 2], [[20, 30, 10], [19, 13, 26, 4, 25, 11, 21], 2], [[3], [2], 1],
  [[5], [2, 3, 4, 5], 4], [[2], [2], 1], [[10], [3], 5]]
 + [ltCase(ri(1, 10), ri(1, 30), 60, ri(1, 4)) for _ in range(3)]
 + [ltCase(800, 1200, 10**9, 2), ltCase(60, 600, 3000, 15), [[10**9], list(range(10**9 - 599, 10**9 + 1)), 600]])

# ---------------- 2337 Move Pieces to Obtain a String ----------------
def canChange(start, target):
    if start.replace("_", "") != target.replace("_", ""): return False
    a = [(c, i) for i, c in enumerate(start) if c != "_"]
    b = [i for i, c in enumerate(target) if c != "_"]
    return all((i >= j) if c == "L" else (i <= j) for (c, i), j in zip(a, b))
def cc_b(start, target):
    seen = {start}; q = [start]
    while q:
        s = q.pop()
        if s == target: return True
        for i in range(len(s) - 1):
            if s[i] == "R" and s[i + 1] == "_": t = s[:i] + "_R" + s[i + 2:]
            elif s[i] == "_" and s[i + 1] == "L": t = s[:i] + "L_" + s[i + 2:]
            else: continue
            if t not in seen: seen.add(t); q.append(t)
    return False
def ccCase(n):
    s = word(n, "LR__")
    if R.random() < .5:
        t = s
        for _ in range(3 * n):
            i = ri(0, max(0, n - 2))
            if n > 1 and t[i] == "R" and t[i + 1] == "_": t = t[:i] + "_R" + t[i + 2:]
            elif n > 1 and t[i] == "_" and t[i + 1] == "L": t = t[:i] + "L_" + t[i + 2:]
        if R.random() < .3: i = ri(0, n - 1); t = t[:i] + R.choice("LR_") + t[i + 1:]
        return [s, t]
    return [s, word(n, "LR__")]
check(canChange, cc_b, lambda: ccCase(ri(1, 8)), 400)
P(2337, "canChange", [["start", "string"], ["target", "string"]], "boolean",
"""Two strings of equal length consist of `'L'`, `'R'` and `'_'` (a blank). A piece `'L'` may move one step left whenever the cell to its left is blank, and a piece `'R'` may move one step right whenever the cell to its right is blank. Any number of moves is allowed.

Return `true` if `start` can be turned into `target` this way, and `false` otherwise.

Constraints: 1 ≤ start.length = target.length ≤ 5000, both consist of `'L'`, `'R'` and `'_'`.""", canChange,
 [["_L__R__R_", "L______RR"], ["R_L_", "__LR"], ["_R", "R_"], ["_", "_"], ["L_", "_L"], ["RL", "LR"]]
 + [ccCase(ri(4, 30)) for _ in range(3)] + [ccCase(5000), ccCase(3000), ["_" * 2500 + "L" * 2500, "L" * 2500 + "_" * 2500]])

# ---------------- 2367 Number of Arithmetic Triplets ----------------
def arithmeticTriplets(nums, diff):
    s = set(nums); return sum(1 for x in nums if x + diff in s and x + 2 * diff in s)
def at_b(nums, diff):
    return sum(1 for i, j, k in combinations(range(len(nums)), 3) if nums[j] - nums[i] == diff == nums[k] - nums[j])
def atCase(n, d): return [sorted(R.sample(range(0, 201), n)), d]
check(arithmeticTriplets, at_b, lambda: [sorted(R.sample(range(0, 20), ri(3, 10))), ri(1, 5)])
P(2367, "arithmeticTriplets", [["nums", "number[]"], ["diff", "number"]], "number",
"""`nums` is strictly increasing. Count the index triples `i < j < k` with `nums[j] - nums[i] == diff` and `nums[k] - nums[j] == diff`.

Constraints: 3 ≤ nums.length ≤ 200, 0 ≤ nums[i] ≤ 200, 1 ≤ diff ≤ 50, `nums` is strictly increasing.""", arithmeticTriplets,
 [[[0, 1, 4, 6, 7, 10], 3], [[4, 5, 6, 7, 8, 9], 2], [[1, 2, 4], 1], [list(range(200)), 1], [list(range(0, 200, 2)), 50]]
 + [atCase(ri(3, 60), ri(1, 10)) for _ in range(3)])

# ---------------- 2379 Minimum Recolors to Get K Consecutive Black Blocks ----------------
def minimumRecolors(blocks, k):
    return min(blocks[i:i + k].count("W") for i in range(len(blocks) - k + 1))
P(2379, "minimumRecolors", [["blocks", "string"], ["k", "number"]], "number",
"""`blocks` is a row of white (`'W'`) and black (`'B'`) blocks. One operation recolors a white block black. Return the minimum number of operations needed so that some `k` consecutive blocks are all black.

Constraints: 1 ≤ k ≤ blocks.length ≤ 100, `blocks` consists of `'W'` and `'B'`.""", minimumRecolors,
 [["WBBWWBBWBW", 7], ["WBWBBBW", 2], ["W", 1], ["BBBB", 4], ["WWWW", 3]]
 + [(lambda s: [s, ri(1, len(s))])(word(ri(1, 100), "WB")) for _ in range(5)])

# ---------------- 2396 Strictly Palindromic Number ----------------
def isStrictlyPalindromic(n): return False
def isp_b(n):
    for b in range(2, n - 1):
        d, x = [], n
        while x: d.append(x % b); x //= b
        if d != d[::-1]: return False
    return True
for _n in range(4, 300): assert isStrictlyPalindromic(_n) == isp_b(_n)
P(2396, "isStrictlyPalindromic", [["n", "number"]], "boolean",
"""An integer `n` is *strictly palindromic* if, for every base `b` from 2 to `n - 2` inclusive, the digits of `n` written in base `b` form a palindrome. Return `true` if `n` is strictly palindromic, otherwise `false`.

Constraints: 4 ≤ n ≤ 10⁵.""", isStrictlyPalindromic,
 [[9], [4], [5], [6], [99999], [100000], [10], [77]])

# ---------------- 2401 Longest Nice Subarray ----------------
def longestNiceSubarray(nums):
    used = 0; l = 0; best = 0
    for r, x in enumerate(nums):
        while used & x: used ^= nums[l]; l += 1
        used |= x; best = max(best, r - l + 1)
    return best
def lns_b(nums):
    n = len(nums); best = 1
    for i in range(n):
        for j in range(i, n):
            if all(nums[a] & nums[b] == 0 for a in range(i, j + 1) for b in range(a + 1, j + 1)): best = max(best, j - i + 1)
    return best
check(longestNiceSubarray, lns_b, lambda: [[1 << ri(0, 4) if R.random() < .7 else ri(1, 31) for _ in range(ri(1, 9))]])
def lnsCase(n): return [[(1 << ri(0, 29)) if R.random() < .8 else ri(1, 10**9) for _ in range(n)]]
P(2401, "longestNiceSubarray", [["nums", "number[]"]], "number",
"""A subarray is *nice* if the bitwise AND of every pair of its elements at different positions is 0. A subarray of length 1 is always nice.

Return the length of the longest nice subarray of `nums`.

Constraints: 1 ≤ nums.length ≤ 2000, 1 ≤ nums[i] ≤ 10⁹.""", longestNiceSubarray,
 [[[1, 3, 8, 48, 10]], [[3, 1, 5, 11, 13]], [[7]], [[1, 2, 4, 8, 16, 32]], [[5, 5, 5]]]
 + [[[1 << ri(0, 6) for _ in range(ri(5, 40))]] for _ in range(3)] + [lnsCase(2000), [arr(1500, 1, 10**9)]])

# ---------------- 2410 Maximum Matching of Players With Trainers ----------------
def matchPlayersAndTrainers(players, trainers):
    p = sorted(players); t = sorted(trainers); i = 0
    for x in t:
        if i < len(p) and p[i] <= x: i += 1
    return i
def mpt_b(players, trainers):
    best = 0
    for pp in permutations(players):
        for tt in permutations(trainers):
            best = max(best, sum(1 for a, b in zip(pp, tt) if a <= b))
    return best
check(matchPlayersAndTrainers, mpt_b, lambda: [arr(ri(1, 5), 1, 10), arr(ri(1, 5), 1, 10)], 100)
P(2410, "matchPlayersAndTrainers", [["players", "number[]"], ["trainers", "number[]"]], "number",
"""`players[i]` is the ability of player `i` and `trainers[j]` is the training capacity of trainer `j`. Player `i` can be matched with trainer `j` if `players[i] ≤ trainers[j]`. Each player and each trainer can be in at most one match.

Return the maximum number of matches.

Constraints: 1 ≤ players.length, trainers.length ≤ 2000, 1 ≤ players[i], trainers[j] ≤ 10⁹.""", matchPlayersAndTrainers,
 [[[4, 7, 9], [8, 2, 5, 8]], [[1, 1, 1], [10]], [[10], [1]], [[3, 3], [3, 3]]]
 + [[arr(ri(1, 30), 1, 50), arr(ri(1, 30), 1, 50)] for _ in range(3)]
 + [[arr(1500, 1, 10**9), arr(1200, 1, 10**9)], [arr(2000, 1, 100), arr(2000, 1, 100)]])

# ---------------- 2411 Smallest Subarrays With Maximum Bitwise OR ----------------
def smallestSubarrays(nums):
    n = len(nums); last = [0] * 31; out = [1] * n
    for i in range(n - 1, -1, -1):
        for b in range(31):
            if nums[i] >> b & 1: last[b] = i
        out[i] = max(1, max(last) - i + 1)
    return out
def ss_b(nums):
    n = len(nums); out = []
    for i in range(n):
        target = reduce(lambda a, b: a | b, nums[i:]); cur = 0
        for j in range(i, n):
            cur |= nums[j]
            if cur == target: out.append(j - i + 1); break
    return out
check(smallestSubarrays, ss_b, lambda: [arr(ri(1, 10), 0, 15)])
P(2411, "smallestSubarrays", [["nums", "number[]"]], "number[]",
"""For each index `i`, consider the subarrays that start at `i`. Among them, find the bitwise OR value that is largest, and return the length of the shortest subarray starting at `i` that reaches it. Return these lengths for every `i`.

Constraints: 1 ≤ nums.length ≤ 3000, 0 ≤ nums[i] ≤ 10⁹.""", smallestSubarrays,
 [[[1, 0, 2, 1, 3]], [[1, 2]], [[0, 0, 0]], [[7]], [[4, 2, 1, 8]]]
 + [[arr(ri(5, 40), 0, 31)] for _ in range(3)] + [[arr(1500, 0, 10**9)], [[1 << ri(0, 29) if R.random() < .1 else 0 for _ in range(3000)]]])

# ---------------- 2422 Merge Operations to Turn Array Into a Palindrome ----------------
def minimumOperations2422(nums):
    i, j = 0, len(nums) - 1; a, b = nums[i], nums[j]; ops = 0
    while i < j:
        if a == b:
            i += 1; j -= 1; a, b = nums[i], nums[j]
        elif a < b: i += 1; a += nums[i]; ops += 1
        else: j -= 1; b += nums[j]; ops += 1
    return ops
def mo_b(nums):
    s = tuple(nums); dist = {s: 0}; q = deque([s])
    while q:
        t = q.popleft()
        if t == t[::-1]: return dist[t]
        for i in range(len(t) - 1):
            u = t[:i] + (t[i] + t[i + 1],) + t[i + 2:]
            if u not in dist: dist[u] = dist[t] + 1; q.append(u)
check(minimumOperations2422, mo_b, lambda: [arr(ri(1, 8), 1, 4)], 300)
P(2422, "minimumOperations", [["nums", "number[]"]], "number",
"""`nums` holds positive integers. In one operation you pick two adjacent elements and replace them with a single element equal to their sum (the array gets one shorter).

Return the minimum number of operations needed to make `nums` a palindrome.

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁶.""", minimumOperations2422,
 [[[4, 3, 2, 1, 2, 3, 1]], [[1, 2, 3, 4]], [[5]], [[1, 1]], [[2, 9, 2]], [[1, 2]]]
 + [[arr(ri(5, 40), 1, 5)] for _ in range(3)] + [[arr(2500, 1, 10**6)], [arr(4000, 1, 3)]])

# ---------------- 2441 Largest Positive Integer That Exists With Its Negative ----------------
def findMaxK(nums):
    s = set(nums); return max((x for x in nums if x > 0 and -x in s), default=-1)
def fmkCase(n, m): return [[x for x in arr(n, -m, m) if x != 0] or [1]]
P(2441, "findMaxK", [["nums", "number[]"]], "number",
"""`nums` contains no zeros. Return the largest positive integer `k` such that both `k` and `-k` appear in `nums`, or -1 if there is no such integer.

Constraints: 1 ≤ nums.length ≤ 1000, -1000 ≤ nums[i] ≤ 1000, nums[i] ≠ 0.""", findMaxK,
 [[[-1, 2, -3, 3]], [[-1, 10, 6, 7, -7, 1]], [[-10, 8, 6, 7, -2, -3]], [[5]], [[-4, 4, 4, -4]]]
 + [fmkCase(ri(2, 30), 20) for _ in range(3)] + [fmkCase(1000, 1000), [list(range(1, 1001))]])

# ---------------- 2444 Count Subarrays With Fixed Bounds ----------------
def countSubarrays(nums, minK, maxK):
    bad = lo = hi = -1; t = 0
    for i, x in enumerate(nums):
        if x < minK or x > maxK: bad = i
        if x == minK: lo = i
        if x == maxK: hi = i
        t += max(0, min(lo, hi) - bad)
    return t
def cs_b(nums, minK, maxK):
    n = len(nums)
    return sum(1 for i in range(n) for j in range(i, n) if min(nums[i:j + 1]) == minK and max(nums[i:j + 1]) == maxK)
def csCase(n, hi):
    a = arr(n, 1, hi); x, y = ri(1, hi), ri(1, hi); return [a, min(x, y), max(x, y)]
check(countSubarrays, cs_b, lambda: csCase(ri(1, 10), 5), 300)
P(2444, "countSubarrays", [["nums", "number[]"], ["minK", "number"], ["maxK", "number"]], "number",
"""A subarray is a *fixed-bound subarray* if its minimum equals `minK` and its maximum equals `maxK`. Return the number of fixed-bound subarrays of `nums`.

Constraints: 2 ≤ nums.length ≤ 6000, 1 ≤ nums[i], minK, maxK ≤ 10⁶, minK ≤ maxK.""", countSubarrays,
 [[[1, 3, 5, 2, 7, 5], 1, 5], [[1, 1, 1, 1], 1, 1], [[2, 4], 1, 4], [[3, 1, 3, 1, 3], 1, 3]]
 + [csCase(ri(5, 40), 6) for _ in range(3)] + [csCase(6000, 8), [arr(2000, 1, 10**6), 1000, 999000]])

# ---------------- 2460 Apply Operations to an Array ----------------
def applyOperations(nums):
    a = nums[:]
    for i in range(len(a) - 1):
        if a[i] == a[i + 1]: a[i] *= 2; a[i + 1] = 0
    nz = [x for x in a if x]; return nz + [0] * (len(a) - len(nz))
P(2460, "applyOperations", [["nums", "number[]"]], "number[]",
"""Process `nums` in place for `i = 0, 1, ..., n - 2` in that order: if `nums[i] == nums[i + 1]`, double `nums[i]` and set `nums[i + 1]` to 0 (otherwise do nothing). Each step sees the changes made by earlier steps.

After all steps, move every 0 to the end of the array while keeping the order of the nonzero elements. Return the resulting array.

Constraints: 2 ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 1000.""", applyOperations,
 [[[1, 2, 2, 1, 1, 0]], [[0, 1]], [[2, 2, 2, 2]], [[0, 0, 0]], [[4, 4, 8, 8]]]
 + [[arr(ri(2, 30), 0, 3)] for _ in range(3)] + [[arr(2000, 0, 2)], [arr(2000, 0, 1000)]])

# ---------------- 2461 Maximum Sum of Distinct Subarrays With Length K ----------------
def maximumSubarraySum(nums, k):
    c = Counter(); s = 0; best = 0
    for i, x in enumerate(nums):
        c[x] += 1; s += x
        if i >= k:
            y = nums[i - k]; c[y] -= 1; s -= y
            if c[y] == 0: del c[y]
        if i >= k - 1 and len(c) == k: best = max(best, s)
    return best
def mss_b(nums, k):
    return max((sum(nums[i:i + k]) for i in range(len(nums) - k + 1) if len(set(nums[i:i + k])) == k), default=0)
check(maximumSubarraySum, mss_b, lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 10), 1, 6)))
P(2461, "maximumSubarraySum", [["nums", "number[]"], ["k", "number"]], "number",
"""Among the subarrays of `nums` of length exactly `k` whose elements are all distinct, return the largest sum. If there is no such subarray, return 0.

Constraints: 1 ≤ k ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 10⁵.""", maximumSubarraySum,
 [[[1, 5, 4, 2, 9, 9, 9], 3], [[4, 4, 4], 3], [[7], 1], [[1, 2, 1, 2], 2], [[3, 3], 1]]
 + [(lambda a: [a, ri(1, 6)])(arr(ri(5, 40), 1, 10)) for _ in range(3)]
 + [[arr(2500, 1, 10**5), 50], [arr(4000, 1, 200), 12]])

# ---------------- 2462 Total Cost to Hire K Workers ----------------
def totalCost(costs, k, candidates):
    n = len(costs); l, r = 0, n - 1; h = []
    while l <= r and l < candidates: heapq.heappush(h, (costs[l], l)); l += 1
    while l <= r and r >= n - candidates: heapq.heappush(h, (costs[r], r)); r -= 1
    tot = 0
    for _ in range(k):
        c, i = heapq.heappop(h); tot += c
        if l <= r:
            if i < l: heapq.heappush(h, (costs[l], l)); l += 1
            else: heapq.heappush(h, (costs[r], r)); r -= 1
    return tot
def tc_b(costs, k, candidates):
    a = list(enumerate(costs)); tot = 0
    for _ in range(k):
        pool = a if len(a) <= 2 * candidates else a[:candidates] + a[-candidates:]
        j = min(pool, key=lambda t: (t[1], t[0])); tot += j[1]; a.remove(j)
    return tot
def tcCase(n, hi):
    return [arr(n, 1, hi), ri(1, n), ri(1, n)]
check(totalCost, tc_b, lambda: tcCase(ri(1, 10), 6), 400)
P(2462, "totalCost", [["costs", "number[]"], ["k", "number"], ["candidates", "number"]], "number",
"""Workers stand in a row and hiring worker `i` costs `costs[i]`. You hire exactly `k` workers in `k` rounds. In each round, look at the first `candidates` workers and the last `candidates` workers still in the row (if fewer than `2 · candidates` remain, look at all of them), and hire the cheapest one among them; break ties by the smaller original index. A hired worker leaves the row.

Return the total cost of the `k` hires.

Constraints: 1 ≤ costs.length ≤ 5000, 1 ≤ costs[i] ≤ 10⁵, 1 ≤ k, candidates ≤ costs.length.""", totalCost,
 [[[17, 12, 10, 2, 7, 2, 11, 20, 8], 3, 4], [[1, 2, 4, 1], 3, 3], [[5], 1, 1], [[3, 3, 3, 3, 3], 5, 1], [[9, 1, 1, 9, 1, 9], 2, 1]]
 + [tcCase(ri(5, 40), 20) for _ in range(3)] + [[arr(2500, 1, 10**5), 1200, 300], [arr(5000, 1, 100), 5000, 2]])

# ---------------- 2465 Number of Distinct Averages ----------------
def distinctAverages(nums):
    a = sorted(nums); n = len(a)
    return len({a[i] + a[n - 1 - i] for i in range(n // 2)})
def da_b(nums):
    a = nums[:]; s = set()
    while a:
        x = min(a); a.remove(x); y = max(a); a.remove(y); s.add((x + y) / 2)
    return len(s)
check(distinctAverages, da_b, lambda: [arr(2 * ri(1, 5), 0, 10)])
P(2465, "distinctAverages", [["nums", "number[]"]], "number",
"""`nums` has even length. Repeat until `nums` is empty: remove its minimum and its maximum (one copy of each), and record their average. Return how many distinct averages were recorded.

Constraints: 2 ≤ nums.length ≤ 100 and is even, 0 ≤ nums[i] ≤ 100.""", distinctAverages,
 [[[4, 1, 4, 0, 3, 5]], [[1, 100]], [[7, 7, 7, 7]], [[0, 0]], [[1, 2, 3, 4, 5, 6]]]
 + [[arr(2 * ri(1, 50), 0, 100)] for _ in range(4)])

dump(__file__)

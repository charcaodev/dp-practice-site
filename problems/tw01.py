from pk import *
AZ = "abcdefghijklmnopqrstuvwxyz"

# ======================= Sliding window on strings =======================

def lengthOfLongestSubstring(s):
    last, lo, best = {}, 0, 0
    for i, ch in enumerate(s):
        if last.get(ch, -1) >= lo: lo = last[ch] + 1
        last[ch] = i; best = max(best, i - lo + 1)
    return best
def lols_b(s):
    return max((j - i for i in range(len(s)) for j in range(i, len(s) + 1) if len(set(s[i:j])) == j - i), default=0)
check(lengthOfLongestSubstring, lols_b, lambda: [word(ri(0, 12), "abcd ")])
P(3, "lengthOfLongestSubstring", [["s", "string"]], "number",
"""Return the length of the longest substring of `s` (a contiguous run of characters) in which no character appears twice.

Constraints: 0 ≤ s.length ≤ 15000, `s` consists of English letters, digits, spaces and the symbols `!?.,-`.""", lengthOfLongestSubstring,
 [["xyzxyzz"], ["qqqq"], ["dvdf ab"], [""], ["a"], ["ab cd! ef"], ["abba"]]
 + [[word(ri(5, 200), "abcde")] for _ in range(3)] + [[word(ri(50, 300), AZ + " ")] for _ in range(2)]
 + [[word(15000, AZ + "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 !?.,-")]])

def lengthOfLongestSubstringTwoDistinct(s):
    cnt, lo, best = Counter(), 0, 0
    for i, ch in enumerate(s):
        cnt[ch] += 1
        while len(cnt) > 2:
            cnt[s[lo]] -= 1
            if not cnt[s[lo]]: del cnt[s[lo]]
            lo += 1
        best = max(best, i - lo + 1)
    return best
def l2_b(s):
    return max((j - i for i in range(len(s)) for j in range(i, len(s) + 1) if len(set(s[i:j])) <= 2), default=0)
check(lengthOfLongestSubstringTwoDistinct, l2_b, lambda: [word(ri(1, 12), "abcd")])
P(159, "lengthOfLongestSubstringTwoDistinct", [["s", "string"]], "number",
"""Return the length of the longest substring of `s` that contains at most two distinct characters.

Constraints: 1 ≤ s.length ≤ 20000, `s` consists of lowercase English letters.""", lengthOfLongestSubstringTwoDistinct,
 [["abaccc"], ["mnmnmpmmn"], ["z"], ["zzzz"], ["ab"], ["abc"]]
 + [[word(ri(5, 300), "abc")] for _ in range(3)] + [[word(ri(20, 300), "abcdef")] for _ in range(2)]
 + [[word(20000, "abcd")]])

def minWindow(s, t):
    need = Counter(t); missing = len(t); lo = 0; best = (10**9, 0)
    for i, ch in enumerate(s):
        if need[ch] > 0: missing -= 1
        need[ch] -= 1
        while missing == 0:
            if i - lo + 1 < best[0]: best = (i - lo + 1, lo)
            need[s[lo]] += 1
            if need[s[lo]] > 0: missing += 1
            lo += 1
    return "" if best[0] == 10**9 else s[best[1]:best[1] + best[0]]
def mw_b(s, t):
    need = Counter(t)
    for L in range(1, len(s) + 1):
        for i in range(len(s) - L + 1):
            if not (need - Counter(s[i:i + L])): return s[i:i + L]
    return ""
check(minWindow, mw_b, lambda: [word(ri(1, 12), "abcd"), word(ri(1, 4), "abcd")])
P(76, "minWindow", [["s", "string"], ["t", "string"]], "string",
"""Find the shortest substring of `s` that contains every character of `t`, counting repeats (if `t` has a character twice, the substring needs it at least twice). Return it, or `""` if no such substring exists. If several shortest substrings exist, return the leftmost one.

Constraints: 1 ≤ s.length, t.length ≤ 15000, `s` and `t` consist of English letters (case matters).""", minWindow,
 [["XAYBZCAXBC", "ABC"], ["k", "k"], ["k", "kk"], ["ab", "B"], ["abab", "ba"], ["aaflslflsldkalskaaa", "aaa"]]
 + [[word(ri(10, 200), "abcde"), word(ri(1, 5), "abcde")] for _ in range(3)]
 + [[word(ri(50, 300), "abcdefABCDEF"), word(ri(1, 8), "abcdefABCDEF")] for _ in range(2)]
 + [[word(15000, AZ), "".join(R.sample(AZ, 20))], [word(15000, "abcAB"), word(300, "abcAB")]])

def findSubstring(s, words):
    L, k = len(words[0]), len(words); need = Counter(words); out = []
    for off in range(L):
        lo, cnt, used = off, Counter(), 0
        for j in range(off, len(s) - L + 1, L):
            w = s[j:j + L]
            if w not in need:
                cnt.clear(); used = 0; lo = j + L; continue
            cnt[w] += 1; used += 1
            while cnt[w] > need[w]:
                cnt[s[lo:lo + L]] -= 1; used -= 1; lo += L
            if used == k:
                out.append(lo)
                cnt[s[lo:lo + L]] -= 1; used -= 1; lo += L
    return sorted(out)
def fs_b(s, words):
    L, k = len(words[0]), len(words); need = Counter(words)
    return [i for i in range(len(s) - L * k + 1) if Counter(s[i + j * L:i + j * L + L] for j in range(k)) == need]
check(findSubstring, fs_b, lambda: (lambda L: [word(ri(1, 20), "ab"), [word(L, "ab") for _ in range(ri(1, 3))]])(ri(1, 3)))
P(30, "findSubstring", [["s", "string"], ["words", "string[]"]], "number[]",
"""All strings in `words` have the same length. A concatenation of `words` is any string formed by joining all of them, each used exactly once (duplicates in `words` must be used as many times as they appear), in any order. Return every starting index in `s` where a substring that is such a concatenation begins.

Constraints: 1 ≤ s.length ≤ 5000, 1 ≤ words.length ≤ 300, 1 ≤ words[i].length ≤ 30, all `words[i]` have equal length, lowercase English letters only.""", findSubstring,
 [["catdogxdogcatcat", ["cat", "dog"]], ["aaaaaa", ["aa", "aa"]], ["abcd", ["xy"]], ["a", ["a"]], ["ab", ["a", "b", "a"]],
  ["foofoobarbazfoo", ["foo", "bar", "foo"]]]
 + [(lambda L: [word(ri(20, 300), "ab"), [word(L, "ab") for _ in range(ri(1, 4))]])(ri(1, 3)) for _ in range(4)]
 + [[word(5000, "ab"), [word(4, "ab") for _ in range(6)]], ["a" * 2500, ["a"] * 300]])

def findRepeatedDnaSequences(s):
    seen, rep = set(), set()
    for i in range(len(s) - 9):
        w = s[i:i + 10]
        if w in seen: rep.add(w)
        seen.add(w)
    return sorted(rep)
def frd_b(s):
    c = Counter(s[i:i + 10] for i in range(len(s) - 9))
    return sorted(w for w in c if c[w] > 1)
check(findRepeatedDnaSequences, frd_b, lambda: [word(ri(1, 30), "AC")])
P(187, "findRepeatedDnaSequences", [["s", "string"]], "string[]",
"""`s` is a DNA string over the letters `A`, `C`, `G`, `T`. Return every string of length 10 that occurs as a substring of `s` at least twice (occurrences may overlap). Each such string appears once in the answer, in any order.

Constraints: 1 ≤ s.length ≤ 20000, `s[i]` is one of `A`, `C`, `G`, `T`.""", findRepeatedDnaSequences,
 [["GATTACAGATTACAGATTACA"], ["CCCCCCCCCCCC"], ["ACGT"], ["AAAAAAAAAA"], ["AAAAAAAAAAA"]]
 + [[word(ri(10, 60), "AC")] for _ in range(3)] + [[word(ri(100, 500), "ACGT")] for _ in range(2)]
 + [[word(20000, "ACGT")]], cmp="sorted")

def strStr(haystack, needle):
    # KMP
    f = [0] * len(needle); k = 0
    for i in range(1, len(needle)):
        while k and needle[i] != needle[k]: k = f[k - 1]
        if needle[i] == needle[k]: k += 1
        f[i] = k
    k = 0
    for i, ch in enumerate(haystack):
        while k and ch != needle[k]: k = f[k - 1]
        if ch == needle[k]: k += 1
        if k == len(needle): return i - k + 1
    return -1
check(strStr, lambda h, n: h.find(n), lambda: [word(ri(1, 15), "ab"), word(ri(1, 4), "ab")])
P(28, "strStr", [["haystack", "string"], ["needle", "string"]], "number",
"""Return the index of the first position where `needle` occurs as a substring of `haystack`, or -1 if it never does.

Constraints: 1 ≤ haystack.length, needle.length ≤ 8000, both consist of lowercase English letters.""", strStr,
 [["thistleisthis", "this"], ["banana", "nab"], ["aaab", "aab"], ["a", "a"], ["a", "aa"], ["abc", "c"]]
 + [[word(ri(10, 200), "ab"), word(ri(1, 6), "ab")] for _ in range(3)]
 + [["a" * 7999 + "b", "a" * 3000 + "b"], ["a" * 8000, "a" * 3999 + "b"]])

# ======================= Two pointers on arrays =======================

def maxArea(height):
    i, j, best = 0, len(height) - 1, 0
    while i < j:
        best = max(best, (j - i) * min(height[i], height[j]))
        if height[i] < height[j]: i += 1
        else: j -= 1
    return best
def ma_b(h): return max((j - i) * min(h[i], h[j]) for i in range(len(h)) for j in range(i + 1, len(h)))
check(maxArea, ma_b, lambda: [arr(ri(2, 10), 0, 10)])
P(11, "maxArea", [["height", "number[]"]], "number",
"""Vertical lines stand at x = 0, 1, ..., n - 1, the line at x = i having height `height[i]`. Pick two lines; together with the x-axis they form a container whose water level can reach the shorter of the two. Return the largest area of water such a container can hold (width times the shorter height).

Constraints: 2 ≤ height.length ≤ 3000, 0 ≤ height[i] ≤ 1000.""", maxArea,
 [[[2, 9, 4, 3, 8, 1]], [[1, 1]], [[5, 0, 0, 0, 5]], [[0, 0]], [[1, 2, 3, 4, 5, 6]]]
 + [[arr(ri(2, 50), 0, 100)] for _ in range(3)] + [[arr(3000, 0, 1000)], [[min(i, 1000) for i in range(3000, 0, -1)]]])

def threeSum(nums):
    a = sorted(nums); n = len(a); out = []
    for i in range(n - 2):
        if i and a[i] == a[i - 1]: continue
        j, k = i + 1, n - 1
        while j < k:
            s = a[i] + a[j] + a[k]
            if s < 0: j += 1
            elif s > 0: k -= 1
            else:
                out.append([a[i], a[j], a[k]]); j += 1
                while j < k and a[j] == a[j - 1]: j += 1
    return out
def ts_b(nums): return sorted(set(c for c in combinations(sorted(nums), 3) if sum(c) == 0))
check(lambda x: sorted(map(tuple, threeSum(x))), ts_b, lambda: [arr(ri(3, 9), -5, 5)])
P(15, "threeSum", [["nums", "number[]"]], "number[][]",
"""Return every distinct triple of values `[a, b, c]` that can be taken from three different positions of `nums` and sums to 0. Write each triple in non-decreasing order (`a ≤ b ≤ c`); no triple may appear twice. The triples themselves may be listed in any order.

Constraints: 3 ≤ nums.length ≤ 400, -10⁵ ≤ nums[i] ≤ 10⁵.""", threeSum,
 [[[-2, 0, 1, 1, 2, -1]], [[1, 2, -4]], [[0, 0, 0, 0]], [[3, -3, 0]], [[-1, -1, 2, 2, -4]]]
 + [[arr(ri(3, 40), -10, 10)] for _ in range(3)] + [[arr(120, -60, 60)], [arr(400, -10**5, 10**5)], [arr(400, -5000, 5000)]], cmp="sorted")

def threeSumClosest(nums, target):
    a = sorted(nums); best = a[0] + a[1] + a[2]
    for i in range(len(a) - 2):
        j, k = i + 1, len(a) - 1
        while j < k:
            s = a[i] + a[j] + a[k]
            if abs(s - target) < abs(best - target): best = s
            if s < target: j += 1
            elif s > target: k -= 1
            else: return s
    return best
def tsc_b(nums, target): return min((sum(c) for c in combinations(nums, 3)), key=lambda s: abs(s - target))
def tsc_ok(nums, target):
    s = set(sum(c) for c in combinations(nums, 3)) if len(nums) <= 60 else None
    if s is None: return True
    d = min(abs(x - target) for x in s)
    return not (d and target - d in s and target + d in s)
def tsc_gen(n, lo, hi):
    while True:
        a = [arr(n, lo, hi), ri(3 * lo, 3 * hi)]
        if tsc_ok(*a): return a
check(threeSumClosest, tsc_b, lambda: tsc_gen(ri(3, 8), -10, 10))
def tsc_big(n):
    while True:
        a, t = arr(n, -1000, 1000), ri(-3000, 3000)
        r = threeSumClosest(a, t); d = abs(r - t)
        # ensure the closest sum is unique: if d > 0, the other side must be impossible
        if d == 0: return [a, t]
        other = 2 * t - r
        if threeSumClosest(a, other) != other: return [a, t]
P(16, "threeSumClosest", [["nums", "number[]"], ["target", "number"]], "number",
"""Choose three different positions of `nums`. Return the sum of the three chosen values that is closest to `target`. The tests guarantee that the closest sum is unique.

Constraints: 3 ≤ nums.length ≤ 500, -1000 ≤ nums[i] ≤ 1000, -10⁴ ≤ target ≤ 10⁴.""", threeSumClosest,
 [[[-3, 1, 4, 2], 2], [[0, 0, 0], 5], [[1, 1, 1, 0], -100]]
 + [tsc_gen(ri(3, 30), -50, 50) for _ in range(4)] + [tsc_big(300), tsc_big(500)])

def fourSum(nums, target):
    a = sorted(nums); n = len(a); out = []
    for i in range(n - 3):
        if i and a[i] == a[i - 1]: continue
        for j in range(i + 1, n - 2):
            if j > i + 1 and a[j] == a[j - 1]: continue
            k, l = j + 1, n - 1
            while k < l:
                s = a[i] + a[j] + a[k] + a[l]
                if s < target: k += 1
                elif s > target: l -= 1
                else:
                    out.append([a[i], a[j], a[k], a[l]]); k += 1
                    while k < l and a[k] == a[k - 1]: k += 1
    return out
def fsum_b(nums, target): return sorted(set(c for c in combinations(sorted(nums), 4) if sum(c) == target))
check(lambda x, t: sorted(map(tuple, fourSum(x, t))), fsum_b, lambda: [arr(ri(4, 9), -4, 4), ri(-4, 4)])
P(18, "fourSum", [["nums", "number[]"], ["target", "number"]], "number[][]",
"""Return every distinct quadruple of values `[a, b, c, d]` taken from four different positions of `nums` with `a + b + c + d = target`. Write each quadruple in non-decreasing order; no quadruple may appear twice. The quadruples may be listed in any order.

Constraints: 1 ≤ nums.length ≤ 200, -10⁹ ≤ nums[i] ≤ 10⁹, -10⁹ ≤ target ≤ 10⁹.""", fourSum,
 [[[2, -1, 0, 1, -2, 0], 0], [[3, 3, 3, 3, 3], 12], [[1, 2, 3], 6], [[1000000000, 1000000000, 1000000000, 1000000000], -294967296]]
 + [[arr(ri(4, 30), -8, 8), ri(-10, 10)] for _ in range(3)]
 + [[arr(200, -10**6, 10**6), ri(-100, 100)], [arr(200, -10**9, 10**9), 0], [arr(30, -15, 15), 3], [[10**9] * 100 + [-10**9] * 100, 0]], cmp="sorted")

def twoSum167(numbers, target):
    i, j = 0, len(numbers) - 1
    while True:
        s = numbers[i] + numbers[j]
        if s == target: return [i + 1, j + 1]
        if s < target: i += 1
        else: j -= 1
def ts167_gen(n, lo, hi):
    while True:
        a = sorted(arr(n, lo, hi)); i, j = sorted(R.sample(range(n), 2)); t = a[i] + a[j]
        if sum(1 for x, y in combinations(range(n), 2) if a[x] + a[y] == t) == 1 or n > 80:
            if n > 80:
                seen = Counter(a)
                if sum(seen[t - v] - (t - v == v) for v in a) != 2: continue
            return [a, t]
def ts167_big(n):
    ev = R.sample(range(-5000, 5000), n - 1); o = 2 * ri(-5000, 4999) + 1
    a = sorted([2 * v for v in ev] + [o])
    return [a, o + 2 * R.choice(ev)]
check(twoSum167, lambda a, t: next([x + 1, y + 1] for x, y in combinations(range(len(a)), 2) if a[x] + a[y] == t), lambda: ts167_gen(ri(2, 10), -20, 20))
P(167, "twoSum", [["numbers", "number[]"], ["target", "number"]], "number[]",
"""`numbers` is sorted in non-decreasing order, and exactly one pair of different positions has values summing to `target`. Return those two positions as 1-based indices `[i, j]` with `i < j`. Use only O(1) extra space.

Constraints: 2 ≤ numbers.length ≤ 3000, -10⁴ ≤ numbers[i] ≤ 10⁴, exactly one valid pair exists.""", twoSum167,
 [[[1, 3, 6, 10], 13], [[-4, 0, 5], 1], [[2, 2], 4]]
 + [ts167_gen(ri(2, 40), -50, 50) for _ in range(4)] + [ts167_big(3000), ts167_big(2000)])

def removeDuplicates26(nums):
    k = 0
    for x in nums:
        if k == 0 or nums[k - 1] != x: nums[k] = x; k += 1
    return nums[:k]
check(removeDuplicates26, lambda a: sorted(set(a)), lambda: [sorted(arr(ri(1, 10), -3, 3))])
P(26, "removeDuplicates", [["nums", "number[]"]], "number[]",
"""`nums` is sorted in non-decreasing order. Rearrange it in place so that its first `k` positions hold each distinct value exactly once, in the original order, using O(1) extra space. Return that prefix `nums[0..k-1]` (on LeetCode you would return `k`; here return the prefix so it can be checked).

Constraints: 1 ≤ nums.length ≤ 3·10⁴, -100 ≤ nums[i] ≤ 100, `nums` is sorted.""", removeDuplicates26,
 [[[1, 1, 3, 4, 4, 4, 7]], [[5]], [[-2, -2, -2]], [[1, 2, 3]]]
 + [[sorted(arr(ri(1, 50), -10, 10))] for _ in range(3)] + [[sorted(arr(8000, -100, 100))]])

def removeDuplicates80(nums):
    k = 0
    for x in nums:
        if k < 2 or nums[k - 2] != x: nums[k] = x; k += 1
    return nums[:k]
def rd80_b(a):
    c = Counter(a); out = []
    for v in sorted(c): out += [v] * min(2, c[v])
    return out
check(removeDuplicates80, rd80_b, lambda: [sorted(arr(ri(1, 12), -3, 3))])
P(80, "removeDuplicates", [["nums", "number[]"]], "number[]",
"""`nums` is sorted in non-decreasing order. Rearrange it in place so that its first `k` positions keep each value at most twice, in the original order, using O(1) extra space. Return that prefix `nums[0..k-1]` (on LeetCode you would return `k`; here return the prefix so it can be checked).

Constraints: 1 ≤ nums.length ≤ 3·10⁴, -10⁴ ≤ nums[i] ≤ 10⁴, `nums` is sorted.""", removeDuplicates80,
 [[[2, 2, 2, 3, 5, 5, 5, 5]], [[7]], [[1, 1]], [[1, 2, 3]]]
 + [[sorted(arr(ri(1, 50), -5, 5))] for _ in range(3)] + [[sorted(arr(4000, -1000, 1000))]])

def removeElement(nums, val):
    k = 0
    for x in nums:
        if x != val: nums[k] = x; k += 1
    return nums[:k]
check(removeElement, lambda a, v: [x for x in a if x != v], lambda: [arr(ri(0, 10), 0, 3), ri(0, 3)])
P(27, "removeElement", [["nums", "number[]"], ["val", "number"]], "number[]",
"""Remove every occurrence of `val` from `nums` in place with O(1) extra space, so that the first `k` positions hold the remaining elements. Return those `k` elements (on LeetCode you would return `k`; here return `nums[0..k-1]`). Their order may change, so any order is accepted.

Constraints: 0 ≤ nums.length ≤ 100, 0 ≤ nums[i] ≤ 50, 0 ≤ val ≤ 100.""", removeElement,
 [[[4, 1, 4, 2, 4], 4], [[], 0], [[3, 3], 3], [[1, 2, 3], 9]]
 + [[arr(ri(1, 30), 0, 4), ri(0, 4)] for _ in range(3)] + [[arr(100, 0, 50), ri(0, 50)], [arr(100, 0, 2), 1]], cmp="sorted")

def merge(nums1, m, nums2, n):
    i, j, k = m - 1, n - 1, m + n - 1
    while j >= 0:
        if i >= 0 and nums1[i] > nums2[j]: nums1[k] = nums1[i]; i -= 1
        else: nums1[k] = nums2[j]; j -= 1
        k -= 1
    return nums1
def mg_gen(m, n, lo, hi): return [sorted(arr(m, lo, hi)) + [0] * n, m, sorted(arr(n, lo, hi)), n]
check(merge, lambda a, m, b, n: sorted(a[:m] + b), lambda: mg_gen(ri(0, 6), ri(0, 6), -5, 5))
P(88, "merge", [["nums1", "number[]"], ["m", "number"], ["nums2", "number[]"], ["n", "number"]], "number[]",
"""`nums1` has length `m + n`: its first `m` values are sorted in non-decreasing order and the last `n` are zeros that act as free space. `nums2` holds `n` sorted values. Merge `nums2` into `nums1` in place so that `nums1` becomes one sorted array, and return `nums1`.

Constraints: 0 ≤ m, n ≤ 200, 1 ≤ m + n ≤ 200, -10⁹ ≤ values ≤ 10⁹.""", merge,
 [[[1, 4, 6, 0, 0], 3, [2, 7], 2], [[5], 1, [], 0], [[0, 0], 0, [-1, 3], 2], [[3, 3, 0], 2, [3], 1]]
 + [mg_gen(ri(0, 20), ri(1, 20), -10, 10) for _ in range(3)] + [mg_gen(100, 100, -10**9, 10**9)])

def sortColors(nums):
    lo, i, hi = 0, 0, len(nums) - 1
    while i <= hi:
        if nums[i] == 0: nums[lo], nums[i] = nums[i], nums[lo]; lo += 1; i += 1
        elif nums[i] == 2: nums[hi], nums[i] = nums[i], nums[hi]; hi -= 1
        else: i += 1
    return nums
check(sortColors, sorted, lambda: [arr(ri(1, 12), 0, 2)])
P(75, "sortColors", [["nums", "number[]"]], "number[]",
"""Each value of `nums` is a color: 0, 1 or 2. Sort the array in place so that all 0s come first, then all 1s, then all 2s, without using a library sort, ideally in one pass with O(1) extra space. Return `nums`.

Constraints: 1 ≤ nums.length ≤ 3000, `nums[i]` is 0, 1 or 2.""", sortColors,
 [[[2, 0, 1, 2, 0, 1]], [[1]], [[2, 2, 0]], [[0, 0, 0]]]
 + [[arr(ri(1, 40), 0, 2)] for _ in range(3)] + [[arr(3000, 0, 2)]])

def rotate(nums, k):
    n = len(nums); k %= n
    def rev(i, j):
        while i < j: nums[i], nums[j] = nums[j], nums[i]; i += 1; j -= 1
    rev(0, n - 1); rev(0, k - 1); rev(k, n - 1)
    return nums
check(rotate, lambda a, k: a[len(a) - k % len(a):] + a[:len(a) - k % len(a)], lambda: [arr(ri(1, 8), 0, 9), ri(0, 20)])
P(189, "rotate", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Rotate `nums` to the right by `k` steps: each step moves the last element to the front. Do it in place with O(1) extra space and return `nums`.

Constraints: 1 ≤ nums.length ≤ 2500, -10⁴ ≤ nums[i] ≤ 10⁴, 0 ≤ k ≤ 10⁵.""", rotate,
 [[[1, 2, 3, 4, 5, 6], 2], [[9, 8], 3], [[4], 100000], [[1, 2, 3], 0], [[1, 2, 3], 3]]
 + [[arr(ri(1, 30), -50, 50), ri(0, 60)] for _ in range(3)] + [[arr(2500, -10**4, 10**4), ri(0, 10**5)]])

def nextPermutation(nums):
    n = len(nums); i = n - 2
    while i >= 0 and nums[i] >= nums[i + 1]: i -= 1
    if i >= 0:
        j = n - 1
        while nums[j] <= nums[i]: j -= 1
        nums[i], nums[j] = nums[j], nums[i]
    nums[i + 1:] = reversed(nums[i + 1:])
    return nums
def np_b(nums):
    ps = sorted(set(permutations(nums))); t = tuple(nums); i = ps.index(t)
    return list(ps[(i + 1) % len(ps)])
check(nextPermutation, np_b, lambda: [arr(ri(1, 6), 0, 3)])
P(31, "nextPermutation", [["nums", "number[]"]], "number[]",
"""Rearrange `nums` into the next permutation in lexicographic order: the smallest arrangement of the same values that is lexicographically larger than the current one. If none exists (the array is in non-increasing order), rearrange it into the smallest arrangement, sorted ascending. Do it in place with O(1) extra space and return `nums`.

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i] ≤ 100.""", nextPermutation,
 [[[1, 3, 5, 4, 2]], [[3, 2, 1]], [[1, 5, 1]], [[7]], [[2, 2, 2]], [[1, 2]]]
 + [[arr(ri(2, 12), 0, 4)] for _ in range(3)] + [[arr(2000, 0, 100)], [sorted(arr(2000, 0, 100), reverse=True)]])

def isPalindrome(s):
    t = [c.lower() for c in s if c.isascii() and c.isalnum()]
    return t == t[::-1]
def pal_gen(n):
    half = "".join(R.choice("abcAB09") for _ in range(n))
    s = half + R.choice(["", "x"]) + half[::-1].swapcase()
    s = "".join(c + (R.choice(" ,.:!'") if R.random() < .3 else "") for c in s)
    if R.random() < .4:
        i = R.randrange(len(s)); s = s[:i] + R.choice("abc019") + s[i + 1:]
    return [s]
P(125, "isPalindrome", [["s", "string"]], "boolean",
"""Keep only the letters and digits of `s` and turn every uppercase letter into lowercase. Return whether the resulting string reads the same forwards and backwards. (A string with no letters or digits counts as a palindrome.)

Constraints: 1 ≤ s.length ≤ 2·10⁴, `s` consists of printable ASCII characters.""", isPalindrome,
 [["Step on no pets!"], ["race a car"], [" .,"], ["0P"], ["a"], ["Ab:bA"]]
 + [pal_gen(ri(1, 40)) for _ in range(4)] + [pal_gen(6000), ["x" * 9999 + "y" + "X" * 9999]])

def reverseWords(s): return " ".join(reversed(s.split()))
P(151, "reverseWords", [["s", "string"]], "string",
"""A word is a maximal run of non-space characters. Return the words of `s` in reverse order, joined by single spaces, with no leading or trailing spaces, even if `s` has extra spaces at the ends or between words.

Constraints: 1 ≤ s.length ≤ 10⁴, `s` consists of English letters, digits and spaces, and contains at least one word.""", reverseWords,
 [["the cat sat"], ["  fly   me  to "], ["x"], ["a b"], ["   Hello9   "]]
 + [[" ".join(word(ri(1, 6), "abcXY12") for _ in range(ri(1, 10))).replace(" ", " " * ri(1, 3)) + " " * ri(0, 2)] for _ in range(3)]
 + [[" ".join(word(ri(1, 8), AZ) for _ in range(1500))]])

def reverseWordsChars(s):
    s.reverse(); i = 0; n = len(s)
    while i < n:
        j = i
        while j < n and s[j] != " ": j += 1
        s[i:j] = s[i:j][::-1]; i = j + 1
    return s
check(reverseWordsChars, lambda s: list(" ".join(reversed("".join(s).split(" ")))),
      lambda: [list(" ".join(word(ri(1, 4), "abc") for _ in range(ri(1, 4))))])
P(186, "reverseWords", [["s", "string[]"]], "string[]",
"""`s` is an array of single characters forming words separated by exactly one space; it has no leading or trailing spaces. Reverse the order of the words in place, using O(1) extra space, and return `s`.

Constraints: 1 ≤ s.length ≤ 5000, `s[i]` is an English letter, a digit or a space, words are separated by single spaces.""", reverseWordsChars,
 [[list("sky is blue")], [list("a")], [list("ab cd")], [list("one")]]
 + [[list(" ".join(word(ri(1, 5), "abcXY9") for _ in range(ri(1, 8))))] for _ in range(3)]
 + [[list(" ".join(word(ri(1, 6), AZ) for _ in range(600)))]])

def isOneEditDistance(s, t):
    if len(s) > len(t): s, t = t, s
    if len(t) - len(s) > 1: return False
    for i in range(len(s)):
        if s[i] != t[i]:
            return s[i + 1:] == t[i + 1:] if len(s) == len(t) else s[i:] == t[i + 1:]
    return len(t) == len(s) + 1
def oed_b(s, t):
    m, n = len(s), len(t); d = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        for j in range(n + 1):
            d[i][j] = i + j if not i or not j else min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (s[i - 1] != t[j - 1]))
    return d[m][n] == 1
check(isOneEditDistance, oed_b, lambda: [word(ri(0, 5), "ab"), word(ri(0, 5), "ab")])
def oed_gen(n):
    s = word(n, AZ); r = R.random()
    if r < .25: t = s[:n // 2] + "q" + s[n // 2:]
    elif r < .5: i = ri(0, n - 1); t = s[:i] + s[i + 1:]
    elif r < .75: i = ri(0, n - 1); t = s[:i] + R.choice(AZ) + s[i + 1:]
    else: i, j = sorted(R.sample(range(n), 2)); t = s[:i] + R.choice(AZ) + s[i + 1:j] + R.choice(AZ) + s[j + 1:]
    return [s, t]
P(161, "isOneEditDistance", [["s", "string"], ["t", "string"]], "boolean",
"""Return whether `s` and `t` are exactly one edit apart. One edit is inserting one character, deleting one character, or replacing one character with a different character. Two equal strings are zero edits apart, so the answer for them is `false`.

Constraints: 0 ≤ s.length, t.length ≤ 10⁴, `s` and `t` consist of lowercase letters, uppercase letters and digits.""", isOneEditDistance,
 [["abc", "abxc"], ["dog", "dig"], ["same", "same"], ["", ""], ["", "Z"], ["ab", "ba"], ["a1", "a12x"]]
 + [oed_gen(ri(2, 30)) for _ in range(4)] + [oed_gen(10000), oed_gen(9000)])

def compareVersion(version1, version2):
    a = list(map(int, version1.split("."))); b = list(map(int, version2.split(".")))
    n = max(len(a), len(b)); a += [0] * (n - len(a)); b += [0] * (n - len(b))
    return (a > b) - (a < b)
def ver(k): return ".".join(R.choice(["0", "1", "2", "01", "001", "10"]) for _ in range(ri(1, k)))
P(165, "compareVersion", [["version1", "string"], ["version2", "string"]], "number",
"""A version string is a list of revisions separated by dots; each revision is a non-negative integer that may have leading zeros (`"01"` and `"1"` are equal). Compare two versions revision by revision from the left, treating a missing revision as 0. Return 1 if `version1` is larger, -1 if it is smaller, and 0 if they are equal.

Constraints: 1 ≤ version.length ≤ 500, versions consist of digits and dots, start and end with a digit, have no two dots in a row, and every revision fits in a 32-bit integer.""", compareVersion,
 [["1.02", "1.10"], ["1.0.0", "1"], ["2.5", "2.4.9"], ["0.1", "1.1"], ["1.0.1", "1"], ["7.5.2.4", "7.5.3"]]
 + [[ver(5), ver(5)] for _ in range(4)] + [[".".join(["0"] * 200) + ".1", "0"], [".".join(["123"] * 120), ".".join(["123"] * 120)]])

# ======================= Linked lists =======================

def removeNthFromEnd(head, n):
    d = ListNode(0, lnode(head)); fast = slow = d
    for _ in range(n): fast = fast.next
    while fast.next: fast = fast.next; slow = slow.next
    slow.next = slow.next.next
    return llist(d.next)
check(removeNthFromEnd, lambda a, n: a[:len(a) - n] + a[len(a) - n + 1:], lambda: (lambda a: [a, ri(1, len(a))])(arr(ri(1, 8), 0, 9)))
P(19, "removeNthFromEnd", [["head", "ListNode"], ["n", "number"]], "ListNode",
"""Remove the `n`-th node counted from the end of the linked list (`n = 1` is the last node) and return the head of the resulting list. Try to do it in one pass.

Constraints: 1 ≤ list length ≤ 3000, 0 ≤ Node.val ≤ 100, 1 ≤ n ≤ list length.""", removeNthFromEnd,
 [[[4, 7, 1, 9, 3], 2], [[5], 1], [[1, 2], 2], [[1, 2], 1]]
 + [(lambda a: [a, ri(1, len(a))])(arr(ri(1, 30), 0, 100)) for _ in range(3)] + [[arr(3000, 0, 100), 1777]])

def rotateRight(head, k):
    if not head: return []
    n = len(head); k %= n
    return head[n - k:] + head[:n - k]
def rr_b(head, k):
    a = head[:]
    for _ in range(k % max(1, len(a))): a = a[-1:] + a[:-1]
    return a
check(rotateRight, rr_b, lambda: [arr(ri(0, 6), 0, 9), ri(0, 20)])
P(61, "rotateRight", [["head", "ListNode"], ["k", "number"]], "ListNode",
"""Rotate the linked list to the right by `k` places: each place moves the last node to the front. Return the new head. Note that `k` can be much larger than the list length.

Constraints: 0 ≤ list length ≤ 500, -100 ≤ Node.val ≤ 100, 0 ≤ k ≤ 2·10⁹.""", rotateRight,
 [[[1, 2, 3, 4, 5], 2], [[0, 1, 2], 4], [[], 3], [[7], 2000000000], [[1, 2], 2]]
 + [[arr(ri(1, 30), -100, 100), ri(0, 100)] for _ in range(3)] + [[arr(500, -100, 100), 2 * 10**9]])

def deleteDuplicates(head):
    c = Counter(head)
    return [x for x in head if c[x] == 1]
def dd_list(head):
    d = ListNode(0, lnode(head)); p = d
    while p.next:
        q = p.next
        if q.next and q.next.val == q.val:
            v = q.val
            while q and q.val == v: q = q.next
            p.next = q
        else: p = q
    return llist(d.next)
check(dd_list, deleteDuplicates, lambda: [sorted(arr(ri(0, 10), 0, 5))])
P(82, "deleteDuplicates", [["head", "ListNode"]], "ListNode",
"""The linked list is sorted in non-decreasing order. Delete every node whose value appears more than once, keeping only values that occur exactly once, and return the head of the result (still sorted).

Constraints: 0 ≤ list length ≤ 3000, -100 ≤ Node.val ≤ 100, the list is sorted.""", dd_list,
 [[[1, 2, 2, 3, 4, 4, 5]], [[3, 3, 3, 4]], [[6, 6]], [[]], [[1]]]
 + [[sorted(arr(ri(1, 30), -5, 5))] for _ in range(3)] + [[sorted(arr(3000, -100, 100))], [sorted(R.sample(range(-100, 101), 150) + arr(30, -100, 100))]])

def partition(head, x):
    return [v for v in head if v < x] + [v for v in head if v >= x]
def part_list(head, x):
    a, b = ListNode(), ListNode(); pa, pb = a, b; h = lnode(head)
    while h:
        if h.val < x: pa.next = h; pa = h
        else: pb.next = h; pb = h
        h = h.next
    pb.next = None; pa.next = b.next
    return llist(a.next)
check(part_list, partition, lambda: [arr(ri(0, 10), -5, 5), ri(-6, 6)])
P(86, "partition", [["head", "ListNode"], ["x", "number"]], "ListNode",
"""Rearrange the linked list so that every node with value less than `x` comes before every node with value greater than or equal to `x`. Within each of the two groups, keep the nodes in their original relative order. Return the new head.

Constraints: 0 ≤ list length ≤ 2000, -100 ≤ Node.val ≤ 100, -200 ≤ x ≤ 200.""", part_list,
 [[[3, 6, 1, 4, 2, 5], 4], [[2, 1], 2], [[], 0], [[5, 5, 5], 5], [[1, 2, 3], 10]]
 + [[arr(ri(1, 30), -10, 10), ri(-10, 10)] for _ in range(3)] + [[arr(2000, -100, 100), 0]])

def hasCycle(head, pos):
    slow = fast = lnode(head, pos)
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
        if slow is fast: return True
    return False
def cyc_gen(n):
    a = arr(n, -10**5, 10**5); return [a, R.choice([-1, ri(0, n - 1)]) if n else -1]
check(hasCycle, lambda a, p: p >= 0, lambda: cyc_gen(ri(0, 8)))
P(141, "hasCycle", [["head", "ListNode"], ["pos", "number"]], "boolean",
"""Return whether the linked list contains a cycle, that is, whether following `next` pointers from the head ever reaches a node already visited. Try to use O(1) extra memory.

`pos` is used only to build the test input: the judge links the last node back to the node at index `pos` (no link when `pos` is -1). A good solution looks only at `head`.

Constraints: 0 ≤ list length ≤ 10⁴, -10⁵ ≤ Node.val ≤ 10⁵, `pos` is -1 or a valid index.""", hasCycle,
 [[[4, 8, 15, 16], 1], [[1, 2], 0], [[9], -1], [[], -1], [[7], 0], [[1, 1, 1, 1], -1]]
 + [cyc_gen(ri(1, 30)) for _ in range(3)] + [[arr(3000, -10**5, 10**5), 2999], [arr(3000, -10**5, 10**5), -1]], link=[0, 1])

def detectCycle(head, pos):
    h = lnode(head, pos); slow = fast = h
    while fast and fast.next:
        slow = slow.next; fast = fast.next.next
        if slow is fast:
            p, i = h, 0
            while p is not slow: p = p.next; slow = slow.next; i += 1
            return i
    return -1
check(detectCycle, lambda a, p: p, lambda: cyc_gen(ri(0, 8)))
P(142, "detectCycle", [["head", "ListNode"], ["pos", "number"]], "number",
"""If the linked list contains a cycle, return the index (0-based, counted from the head) of the node where the cycle begins, the first node reached twice when walking from the head. If there is no cycle, return -1. Do not modify the list; try to use O(1) extra memory.

`pos` is used only to build the test input: the judge links the last node back to the node at index `pos` (no link when `pos` is -1). A good solution looks only at `head`; values may repeat, so a node's value does not identify it.

Constraints: 0 ≤ list length ≤ 10⁴, -10⁵ ≤ Node.val ≤ 10⁵, `pos` is -1 or a valid index.""", detectCycle,
 [[[4, 8, 15, 16], 1], [[1, 2], 0], [[9], -1], [[], -1], [[7], 0], [[3, 3, 3, 3, 3], 2]]
 + [cyc_gen(ri(1, 30)) for _ in range(3)] + [[arr(3000, 0, 5), 1234], [arr(3000, -10**5, 10**5), -1]], link=[0, 1])

def reorderList(head):
    out, i, j = [], 0, len(head) - 1
    while i <= j:
        out.append(head[i])
        if i != j: out.append(head[j])
        i += 1; j -= 1
    return out
def ro_list(head):
    h = lnode(head)
    if not h: return []
    slow = fast = h
    while fast.next and fast.next.next: slow = slow.next; fast = fast.next.next
    prev, cur = None, slow.next; slow.next = None
    while cur: cur.next, prev, cur = prev, cur, cur.next
    a, b = h, prev
    while b: a.next, b.next, a, b = b, a.next, a.next, b.next
    return llist(h)
check(ro_list, reorderList, lambda: [arr(ri(0, 9), 0, 9)])
P(143, "reorderList", [["head", "ListNode"]], "ListNode",
"""The list is `L0 → L1 → ... → Ln-1`. Rearrange its nodes (not just their values) into the order `L0 → Ln-1 → L1 → Ln-2 → L2 → ...`, alternating between the front and the back. Return the head of the reordered list (on LeetCode the list is changed in place and nothing is returned).

Constraints: 0 ≤ list length ≤ 5000, 1 ≤ Node.val ≤ 1000.""", ro_list,
 [[[1, 2, 3, 4, 5]], [[10, 20, 30, 40]], [[7]], [[]], [[1, 2]]]
 + [[arr(ri(1, 30), 1, 1000)] for _ in range(3)] + [[arr(5000, 1, 1000)]])

def sortList(head):
    def ms(h):
        if not h or not h.next: return h
        slow, fast = h, h.next
        while fast and fast.next: slow = slow.next; fast = fast.next.next
        b = slow.next; slow.next = None
        a, b = ms(h), ms(b); d = t = ListNode()
        while a and b:
            if a.val <= b.val: t.next = a; a = a.next
            else: t.next = b; b = b.next
            t = t.next
        t.next = a or b
        return d.next
    return llist(ms(lnode(head)))
check(sortList, sorted, lambda: [arr(ri(0, 12), -5, 5)])
P(148, "sortList", [["head", "ListNode"]], "ListNode",
"""Sort the linked list in ascending order and return its head. Aim for O(n log n) time; a merge sort on the nodes needs only O(log n) extra space.

Constraints: 0 ≤ list length ≤ 2500, -10⁵ ≤ Node.val ≤ 10⁵.""", sortList,
 [[[4, 2, 1, 3]], [[-1, 5, 3, 4, 0]], [[]], [[8]], [[2, 2, 1, 1]]]
 + [[arr(ri(1, 40), -50, 50)] for _ in range(3)] + [[arr(2500, -10**5, 10**5)]])

# ======================= Hashing =======================

def twoSumDesign(ops, vals):
    cnt, out = Counter(), []
    for op, v in zip(ops, vals):
        if op == "add": cnt[v] += 1
        else:
            out.append(any(v - x in cnt and (v - x != x or cnt[x] > 1) for x in cnt))
    return out
def tsd_b(ops, vals):
    a, out = [], []
    for op, v in zip(ops, vals):
        if op == "add": a.append(v)
        else: out.append(any(a[i] + a[j] == v for i in range(len(a)) for j in range(i + 1, len(a))))
    return out
def tsd_gen(m, lo, hi, fq=.4):
    ops, vals = [], []
    for _ in range(m):
        if R.random() < fq: ops.append("find"); vals.append(ri(2 * lo, 2 * hi))
        else: ops.append("add"); vals.append(ri(lo, hi))
    return [ops, vals]
check(twoSumDesign, tsd_b, lambda: tsd_gen(ri(1, 15), -5, 5))
P(170, "twoSumDesign", [["ops", "string[]"], ["vals", "number[]"]], "boolean[]",
"""Simulate a structure that receives a stream of integers. Operation `ops[i]` has argument `vals[i]`:

- `"add"`: add `vals[i]` to the structure (the same number may be added several times).
- `"find"`: output whether there are two numbers in the structure, added as two separate `add` operations, whose sum is `vals[i]`.

The structure starts empty. Return the outputs of the `"find"` operations, in order.

Constraints: 1 ≤ ops.length ≤ 1500, at most 300 `"find"` operations, -10⁵ ≤ added value ≤ 10⁵, -2·10⁵ ≤ find value ≤ 2·10⁵.""", twoSumDesign,
 [[["add", "add", "add", "find", "find", "find"], [1, 3, 5, 4, 7, 2]], [["add", "find", "add", "find"], [3, 6, 3, 6]], [["find"], [0]]]
 + [tsd_gen(ri(5, 40), -10, 10) for _ in range(4)] + [tsd_gen(1500, -500, 500, 0.15)])

def isHappy(n):
    seen = set()
    while n != 1 and n not in seen:
        seen.add(n); n = sum(int(d) ** 2 for d in str(n))
    return n == 1
HAPPY_SMALL = {1, 7, 10, 13, 19, 23, 28, 31, 32, 44, 49, 68, 70, 79, 82, 86, 91, 94, 97, 100}
assert {x for x in range(1, 101) if isHappy(x)} == HAPPY_SMALL
P(202, "isHappy", [["n", "number"]], "boolean",
"""Starting from `n`, repeatedly replace the number by the sum of the squares of its decimal digits. `n` is happy if this process eventually reaches 1; otherwise it loops forever without reaching 1. Return whether `n` is happy.

Constraints: 1 ≤ n ≤ 2³¹ - 1.""", isHappy,
 [[19], [4], [1], [7], [2], [100], [2147483647], [1111111]] + [[ri(1, 2**31 - 1)] for _ in range(6)])

def containsNearbyDuplicate(nums, k):
    last = {}
    for i, x in enumerate(nums):
        if x in last and i - last[x] <= k: return True
        last[x] = i
    return False
def cnd_b(nums, k): return any(nums[i] == nums[j] for i in range(len(nums)) for j in range(i + 1, min(len(nums), i + k + 1)))
check(containsNearbyDuplicate, cnd_b, lambda: [arr(ri(1, 10), 0, 6), ri(0, 5)])
P(219, "containsNearbyDuplicate", [["nums", "number[]"], ["k", "number"]], "boolean",
"""Return whether there are two different indices `i` and `j` with `nums[i] == nums[j]` and `|i - j| ≤ k`.

Constraints: 1 ≤ nums.length ≤ 3000, -10⁹ ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁵.""", containsNearbyDuplicate,
 [[[5, 1, 2, 5], 3], [[5, 1, 2, 5], 2], [[3, 3], 0], [[8], 4], [[1, 2, 1, 2], 1]]
 + [[arr(ri(2, 30), 0, 10), ri(0, 6)] for _ in range(3)]
 + [[R.sample(range(-10**9, 10**9), 1500), 10**5], [list(range(1200)) * 2, 1200], [list(range(1200)) * 2, 1199]])

dump(__file__)

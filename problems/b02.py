from pk import *

# ---------------- 2327 secret ----------------
def secret(n, delay, forget):
    dp = [0] * (n + 1); dp[1] = 1
    for d in range(2, n + 1):
        dp[d] = sum(dp[max(0, d - forget + 1):max(0, d - delay + 1)]) % MOD
    return sum(dp[max(1, n - forget + 1):]) % MOD
def secret_b(n, delay, forget):
    people = [1]
    for d in range(2, n + 1):
        people = [x for x in people if d - x < forget]
        people += [d for x in people if d - x >= delay]
    return len(people) % MOD
def _sec():
    f = ri(2, 12); return [ri(f, 13), ri(1, f - 1), f]
check(secret, secret_b, _sec)
def secret_fast(n, delay, forget):
    dp = [0] * (n + 1); dp[1] = 1; share = 0
    for d in range(2, n + 1):
        if d - delay >= 1: share += dp[d - delay]
        if d - forget >= 1: share -= dp[d - forget]
        share %= MOD; dp[d] = share
    return sum(dp[max(1, n - forget + 1):]) % MOD
check(secret_fast, secret, lambda: (lambda f: [ri(f, 60), ri(1, f - 1), f])(ri(2, 40)))
P(2327, "peopleAwareOfSecret", [["n", "number"], ["delay", "number"], ["forget", "number"]], "number",
"""On day 1 exactly one person learns a secret. A person who learns it on day `d` tells one new person on every day from day `d + delay` onward, and forgets it on day `d + forget` (on that day and after they neither share nor count as knowing it). Return how many people know the secret at the end of day `n`, modulo 10⁹ + 7.

Constraints: 2 ≤ n ≤ 1000, 1 ≤ delay < forget ≤ n.""", secret_fast,
 [[6, 2, 4], [4, 1, 3], [2, 1, 2], [10, 1, 10], [1000, 1, 2], [1000, 1, 1000], [1000, 3, 7]] +
 [(lambda n: (lambda f: [n, ri(1, f - 1), f])(ri(2, n)))(ri(2, 1000)) for _ in range(5)])

# ---------------- 2355 books ----------------
def books(b):
    st = []; dp = [0] * len(b); best = 0
    for i, x in enumerate(b):
        while st and b[st[-1]] - st[-1] >= x - i: st.pop()
        j = st[-1] if st else -1
        c = min(i - j, x)
        dp[i] = c * x - c * (c - 1) // 2
        if j >= 0 and c == i - j: dp[i] += dp[j]
        best = max(best, dp[i]); st.append(i)
    return best
def books_b(b):
    best = 0
    for r in range(len(b)):
        cur = b[r]; s = 0
        for i in range(r, -1, -1):
            cur = min(cur, b[i])
            if cur <= 0: break
            s += cur; cur -= 1
        best = max(best, s)
    return best
check(books, books_b, lambda: [arr(ri(1, 9), 0, 10)], 400)
P(2355, "maximumBooks", [["books", "number[]"]], "number",
"""Shelf `i` holds `books[i]` books. Pick a contiguous range of shelves `l..r` and take some books from every shelf in the range, such that for each `l ≤ i < r` you take strictly fewer books from shelf `i` than from shelf `i + 1`. You cannot take more books than a shelf holds. Return the largest total number of books you can take.

Constraints: 1 ≤ books.length ≤ 3000, 0 ≤ books[i] ≤ 10⁵.""", books,
 [[[8, 5, 2, 7, 9]], [[7, 0, 3, 4, 5]], [[8, 2, 3, 7, 3, 4, 0, 1, 4, 3]], [[0]], [[0, 0, 0]], [[100000]], [[5, 5, 5, 5, 5]],
  [list(range(1, 3001))]] + [[arr(ri(1, 3000), 0, R.choice([10, 1000, 100000]))] for _ in range(5)])

# ---------------- 2466 good strings ----------------
def goodstr(low, high, zero, one):
    dp = [0] * (high + 1); dp[0] = 1
    for i in range(1, high + 1):
        dp[i] = ((dp[i - zero] if i >= zero else 0) + (dp[i - one] if i >= one else 0)) % MOD
    return sum(dp[low:]) % MOD
def goodstr_b(low, high, zero, one):
    @lru_cache(None)
    def f(L):
        if L > high: return 0
        return (L >= low) + f(L + zero) + f(L + one)
    return f(0) % MOD
check(goodstr, goodstr_b, lambda: (lambda lo: [lo, ri(lo, 30), ri(1, 5), ri(1, 5)])(ri(1, 30)))
P(2466, "countGoodStrings", [["low", "number"], ["high", "number"], ["zero", "number"], ["one", "number"]], "number",
"""Build a string starting from empty. Each step appends either `zero` copies of the character '0' or `one` copies of the character '1'. A string is good if it can be built this way and its length lies between `low` and `high` inclusive. Return the number of different good strings, modulo 10⁹ + 7.

Constraints: 1 ≤ low ≤ high ≤ 10⁵, 1 ≤ zero, one ≤ low.""", goodstr,
 [[3, 3, 1, 1], [2, 3, 1, 2], [4, 7, 2, 3], [1, 1, 1, 1], [5, 5, 5, 5], [100000, 100000, 1, 1], [50000, 100000, 3, 7]] +
 [(lambda lo: [lo, ri(lo, 100000), ri(1, min(lo, 20)), ri(1, min(lo, 20))])(ri(1, 50000)) for _ in range(3)])

# ---------------- 2533 good binary strings ----------------
def goodbin(minL, maxL, og, zg):
    dp = [0] * (maxL + 1); dp[0] = 1
    for i in range(1, maxL + 1):
        dp[i] = ((dp[i - og] if i >= og else 0) + (dp[i - zg] if i >= zg else 0)) % MOD
    return sum(dp[minL:]) % MOD
def goodbin_b(minL, maxL, og, zg):
    c = 0
    for L in range(minL, maxL + 1):
        for t in product("01", repeat=L):
            s = "".join(t)
            if all(len(g) % og == 0 for g in s.split("0") if g) and all(len(g) % zg == 0 for g in s.split("1") if g): c += 1
    return c % MOD
check(goodbin, goodbin_b, lambda: (lambda lo: [lo, ri(lo, 10), ri(1, 4), ri(1, 4)])(ri(1, 10)), 150)
P(2533, "goodBinaryStrings", [["minLength", "number"], ["maxLength", "number"], ["oneGroup", "number"], ["zeroGroup", "number"]], "number",
"""A binary string is good when its length is between `minLength` and `maxLength` inclusive, every maximal block of consecutive '1's has a length that is a multiple of `oneGroup`, and every maximal block of consecutive '0's has a length that is a multiple of `zeroGroup`. Return the number of good binary strings, modulo 10⁹ + 7.

Constraints: 1 ≤ minLength ≤ maxLength ≤ 10⁵, 1 ≤ oneGroup, zeroGroup ≤ maxLength.""", goodbin,
 [[2, 3, 1, 2], [4, 4, 4, 3], [1, 3, 2, 2], [1, 1, 1, 1], [1, 7, 6, 7], [100000, 100000, 1, 1], [1, 100000, 2, 3]] +
 [(lambda lo: (lambda hi: [lo, hi, ri(1, min(hi, 30)), ri(1, min(hi, 30))])(ri(lo, 100000)))(ri(1, 50000)) for _ in range(3)])

# ---------------- 2560 house robber IV ----------------
def rob4(nums, k):
    def ok(c):
        cnt = 0; i = 0
        while i < len(nums):
            if nums[i] <= c: cnt += 1; i += 2
            else: i += 1
        return cnt >= k
    lo, hi = min(nums), max(nums)
    while lo < hi:
        m = (lo + hi) // 2
        if ok(m): hi = m
        else: lo = m + 1
    return lo
def rob4_b(nums, k):
    n = len(nums); best = None
    for mask in range(1, 1 << n):
        if mask & (mask >> 1) or bin(mask).count("1") < k: continue
        c = max(nums[i] for i in range(n) if mask >> i & 1)
        best = c if best is None else min(best, c)
    return best
check(rob4, rob4_b, lambda: (lambda n: [arr(n, 1, 20), ri(1, (n + 1) // 2)])(ri(1, 10)))
P(2560, "minCapability", [["nums", "number[]"], ["k", "number"]], "number",
"""Houses in a row hold `nums[i]` money each. A robber will rob at least `k` houses, never two adjacent ones. The robber's capability is the largest amount taken from any single robbed house. Return the smallest possible capability. It is always possible to rob `k` houses.

Constraints: 1 ≤ nums.length ≤ 10⁴, 1 ≤ nums[i] ≤ 10⁹, 1 ≤ k ≤ (nums.length + 1) / 2.""", rob4,
 [[[2, 3, 5, 9], 2], [[2, 7, 9, 3, 1], 2], [[4, 1, 6], 1], [[7], 1], [[5, 5, 5, 5, 5], 3], [[1, 100, 1, 100, 1], 3]] +
 [(lambda n: [arr(n, 1, 10**9), ri(1, (n + 1) // 2)])(ri(1, 800)) for _ in range(2)] + [[arr(30, 1, 50), 10], [arr(2500, 1, 1000), 600]])

# ---------------- 2770 max jumps ----------------
def jumps(nums, target):
    n = len(nums); dp = [-1] * n; dp[0] = 0
    for j in range(1, n):
        for i in range(j):
            if dp[i] >= 0 and abs(nums[j] - nums[i]) <= target and dp[i] + 1 > dp[j]: dp[j] = dp[i] + 1
    return dp[-1]
def jumps_b(nums, target):
    n = len(nums)
    @lru_cache(None)
    def f(i):
        if i == n - 1: return 0
        r = -1
        for j in range(i + 1, n):
            if abs(nums[j] - nums[i]) <= target:
                v = f(j)
                if v >= 0: r = max(r, v + 1)
        return r
    return f(0)
check(jumps, jumps_b, lambda: [arr(ri(2, 9), -5, 5), ri(0, 4)])
P(2770, "maximumJumps", [["nums", "number[]"], ["target", "number"]], "number",
"""You start at index 0 of `nums`. From index `i` you may jump to any index `j > i` with `|nums[j] − nums[i]| ≤ target`. Return the largest number of jumps in a route that ends at the last index, or −1 if the last index cannot be reached.

Constraints: 2 ≤ nums.length ≤ 600, −10⁹ ≤ nums[i] ≤ 10⁹, 0 ≤ target ≤ 2·10⁹.""", jumps,
 [[[1, 3, 6, 4, 1, 2], 2], [[1, 3, 6, 4, 1, 2], 3], [[1, 3, 6, 4, 1, 2], 0], [[5, 5], 0], [[0, 10], 9], [[1, 2, 3, 4, 5], 2000000000]] +
 [[arr(ri(2, 600), -10**9, 10**9), ri(0, 2 * 10**9)] for _ in range(2)] + [[arr(600, 0, 50), ri(0, 10)] for _ in range(3)])

# ---------------- 2919 beautiful array ----------------
def beaut(nums, k):
    a = b = c = 0
    for x in nums: a, b, c = b, c, max(0, k - x) + min(a, b, c)
    return min(a, b, c)
def beaut_b(nums, k):
    n = len(nums); best = None
    for mask in range(1 << n):
        v = [k if mask >> i & 1 else x for i, x in enumerate(nums)]
        if all(max(v[i:i + 3]) >= k for i in range(n - 2)):
            c = sum(max(0, k - nums[i]) for i in range(n) if mask >> i & 1)
            best = c if best is None else min(best, c)
    return best
check(beaut, beaut_b, lambda: [arr(ri(3, 10), 0, 10), ri(0, 10)])
P(2919, "minIncrementOperations", [["nums", "number[]"], ["k", "number"]], "number",
"""One operation adds 1 to any element of `nums`. The array is beautiful if every contiguous subarray of length 3 or more has a maximum of at least `k`. Return the fewest operations needed to make `nums` beautiful.

Constraints: 3 ≤ nums.length ≤ 10⁵, 0 ≤ nums[i] ≤ 10⁹, 0 ≤ k ≤ 10⁹.""", beaut,
 [[[2, 3, 0, 0, 2], 4], [[0, 1, 3, 3], 5], [[1, 1, 2], 1], [[0, 0, 0], 0], [[0, 0, 0], 1000000000], [[9, 9, 9, 9], 5]] +
 [[arr(ri(3, 800), 0, 10**9), ri(0, 10**9)] for _ in range(2)] + [[arr(3000, 0, 100), 80]])

# ---------------- 2944 / 2969 fruits ----------------
def fruits(prices):
    n = len(prices); dp = [0] * (n + 2)
    for i in range(n, 0, -1):
        dp[i] = prices[i - 1] + (0 if 2 * i >= n else min(dp[i + 1:2 * i + 2]))
    return dp[1]
def fruits_fast(prices):
    n = len(prices); dp = [0] * (n + 2); dq = deque()
    for i in range(n, 0, -1):
        while dq and dq[0] > 2 * i + 1: dq.popleft()
        dp[i] = prices[i - 1] + (0 if 2 * i >= n else dp[dq[0]])
        while dq and dp[dq[-1]] >= dp[i]: dq.pop()
        dq.append(i)
    return dp[1]
def fruits_b(prices):
    n = len(prices); best = None
    for mask in range(1 << n):
        bought = [i + 1 for i in range(n) if mask >> i & 1]
        if all((mask >> (j - 1) & 1) or any(i < j <= 2 * i for i in bought) for j in range(1, n + 1)):
            c = sum(prices[i - 1] for i in bought)
            best = c if best is None else min(best, c)
    return best
check(fruits, fruits_b, lambda: [arr(ri(1, 10), 1, 20)])
check(fruits_fast, fruits, lambda: [arr(ri(1, 60), 1, 30)])
_ftxt = """Fruits are numbered from 1 to `n`, and buying fruit `i` costs `prices[i − 1]` coins. Whenever you buy fruit `i`, you may also take each of the next `i` fruits (numbers `i + 1` to `2i`) for free. Taking a fruit for free does not stop you from buying it, which earns you its own free fruits. Return the fewest coins needed to obtain every fruit."""
P(2944, "minimumCoins", [["prices", "number[]"]], "number", _ftxt + """

Constraints: 1 ≤ prices.length ≤ 1000, 1 ≤ prices[i] ≤ 10⁵.""", fruits,
 [[[3, 1, 2]], [[1, 10, 1, 1]], [[26, 18, 6, 12, 49, 7, 45, 45]], [[5]], [[7, 7]], [[1] * 10]] +
 [[arr(ri(1, 1000), 1, 10**5)] for _ in range(4)] + [[arr(1000, 1, 10)]])
P(2969, "minimumCoins", [["prices", "number[]"]], "number", _ftxt + """

Constraints: 1 ≤ prices.length ≤ 2·10⁴, 1 ≤ prices[i] ≤ 10⁵.""", fruits_fast,
 [[[3, 1, 2]], [[1, 10, 1, 1]], [[26, 18, 6, 12, 49, 7, 45, 45]], [[5]], [[2, 1]], [[100000] * 50]] +
 [[arr(ri(1, 1000), 1, 10**5)] for _ in range(2)] + [[arr(2500, 1, 10**5)], [arr(4000, 1, 9)]])

# ---------------- 3147 dungeon ----------------
def energy(e, k):
    s = e[:]
    for i in range(len(e) - 1 - k, -1, -1): s[i] += s[i + k]
    return max(s)
def energy_b(e, k):
    return max(sum(e[i::k]) for i in range(len(e)))
check(energy, energy_b, lambda: (lambda n: [arr(n, -10, 10), ri(1, n - 1)])(ri(2, 12)))
P(3147, "maximumEnergy", [["energy", "number[]"], ["k", "number"]], "number",
"""Magicians stand in a line; magician `i` gives you `energy[i]` (possibly negative) when you visit. You choose a starting magician, then keep jumping from magician `i` to magician `i + k`, absorbing energy at every visited magician, until the next index would be past the end. Return the largest total energy you can end with.

Constraints: 2 ≤ energy.length ≤ 10⁵, −1000 ≤ energy[i] ≤ 1000, 1 ≤ k ≤ energy.length − 1.""", energy,
 [[[5, 2, -10, -5, 1], 3], [[-2, -3, -1], 2], [[1, 2], 1], [[-5, -5, -5, -5], 1], [[4, -1, 4, -1, 4], 2]] +
 [(lambda n: [arr(n, -1000, 1000), ri(1, n - 1)])(ri(2, 1500)) for _ in range(3)] + [[arr(3000, -1000, 1000), 3]])

# ---------------- 3165 segment tree house robber with updates ----------------
def segrob(nums, queries):
    n = len(nums); size = 1
    while size < n: size *= 2
    T = [(0, 0, 0, 0)] * (2 * size)   # (a00, a01, a10, a11): first bit = left end usable, second = right end usable
    def comb(L, R):
        l00, l01, l10, l11 = L; r00, r01, r10, r11 = R
        return (max(l00 + r10, l01 + r00), max(l00 + r11, l01 + r01),
                max(l10 + r10, l11 + r00), max(l10 + r11, l11 + r01))
    for i, x in enumerate(nums): T[size + i] = (0, 0, 0, max(0, x))
    for i in range(size - 1, 0, -1): T[i] = comb(T[2 * i], T[2 * i + 1])
    tot = 0
    for p, x in queries:
        i = size + p; T[i] = (0, 0, 0, max(0, x)); i //= 2
        while i: T[i] = comb(T[2 * i], T[2 * i + 1]); i //= 2
        tot += T[1][3]
    return tot % MOD
def segrob_b(nums, queries):
    nums = nums[:]; tot = 0
    for p, x in queries:
        nums[p] = x; a = b = 0
        for v in nums: a, b = b, max(b, a + v)
        tot += b
    return tot % MOD
check(segrob, segrob_b, lambda: (lambda n: [arr(n, -10, 10), [[ri(0, n - 1), ri(-10, 10)] for _ in range(ri(1, 6))]])(ri(1, 9)), 300)
P(3165, "maximumSumSubsequence", [["nums", "number[]"], ["queries", "number[][]"]], "number",
"""You are given `nums` and a list of queries `[pos, x]`. Process the queries in order: for each one, first set `nums[pos] = x`, then compute the largest sum of a subsequence of `nums` that never uses two adjacent indices (the empty subsequence, with sum 0, is allowed). Return the sum of these answers over all queries, modulo 10⁹ + 7.

Constraints: 1 ≤ nums.length ≤ 1000, −10⁵ ≤ nums[i], x ≤ 10⁵, 1 ≤ queries.length ≤ 1000, 0 ≤ pos < nums.length.""", segrob,
 [[[3, 5, 9], [[1, -2], [0, -3]]], [[0, -1], [[0, -5]]], [[4, 1, 1, 4], [[2, 10], [0, 0], [3, 0]]], [[-7], [[0, -1], [0, 8]]], [[1, 1, 1, 1], [[0, 1]]]] +
 [(lambda n: [arr(n, -10**5, 10**5), [[ri(0, n - 1), ri(-10**5, 10**5)] for _ in range(ri(1, 300))]])(ri(1, 300)) for _ in range(3)] +
 [[arr(1000, -10**5, 10**5), [[ri(0, 999), ri(-10**5, 10**5)] for _ in range(1000)]]])

# ---------------- 3186 spell damage ----------------
def spells(power):
    c = Counter(power); v = sorted(c); dp = [0] * (len(v) + 1); j = 0
    for i, x in enumerate(v):
        while v[j] < x - 2: j += 1
        dp[i + 1] = max(dp[i], dp[j] + x * c[x])
    return dp[-1]
def spells_b(power):
    c = Counter(power); v = sorted(c); best = 0
    for mask in range(1 << len(v)):
        s = [v[i] for i in range(len(v)) if mask >> i & 1]
        if all(b - a > 2 for a, b in zip(s, s[1:])): best = max(best, sum(x * c[x] for x in s))
    return best
check(spells, spells_b, lambda: [arr(ri(1, 12), 1, 15)])
P(3186, "maximumTotalDamage", [["power", "number[]"]], "number",
"""Each spell `i` deals `power[i]` damage, and several spells may share the same damage value. Each spell can be cast at most once. If you cast a spell with damage `p`, you cannot cast any spell whose damage is `p − 2`, `p − 1`, `p + 1` or `p + 2`. Return the largest total damage you can deal.

Constraints: 1 ≤ power.length ≤ 10⁵, 1 ≤ power[i] ≤ 10⁹.""", spells,
 [[[1, 1, 3, 4]], [[7, 1, 6, 6]], [[5, 6, 7, 8, 9]], [[1]], [[2, 2, 2, 2]], [[1, 4, 7, 10]]] +
 [[arr(ri(1, 1500), 1, R.choice([20, 1000, 10**9]))] for _ in range(3)] + [[arr(3000, 1, 3000)]])

# ---------------- 3205 hopping ----------------
def hop(nums):
    s = 0; m = 0
    for x in reversed(nums[1:]): m = max(m, x); s += m
    return s
def hop_b(nums):
    n = len(nums); dp = [0] * n
    for j in range(1, n): dp[j] = max(dp[i] + (j - i) * nums[j] for i in range(j))
    return dp[-1]
check(hop, hop_b, lambda: [arr(ri(2, 12), 1, 20)])
P(3205, "maxScore", [["nums", "number[]"]], "number",
"""You start at index 0 of `nums` and must reach the last index. Each hop goes from index `i` to some index `j > i` and earns `(j − i) · nums[j]` points. Return the largest total score.

Constraints: 2 ≤ nums.length ≤ 10³, 1 ≤ nums[i] ≤ 10⁵.""", hop,
 [[[1, 5, 8]], [[4, 5, 2, 8, 9, 1, 3]], [[3, 1]], [[1, 1, 1, 1]], [[9, 1, 2, 3, 4, 5]]] +
 [[arr(ri(2, 1000), 1, 10**5)] for _ in range(4)] + [[arr(1000, 1, 10**5)]])

# ---------------- 413 arithmetic slices ----------------
def arith(nums):
    tot = cur = 0
    for i in range(2, len(nums)):
        cur = cur + 1 if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2] else 0
        tot += cur
    return tot
def arith_b(nums):
    n = len(nums)
    return sum(1 for i in range(n) for j in range(i + 2, n) if len({nums[t + 1] - nums[t] for t in range(i, j)}) == 1)
check(arith, arith_b, lambda: [arr(ri(1, 12), 0, 3)])
P(413, "numberOfArithmeticSlices", [["nums", "number[]"]], "number",
"""A run of consecutive elements is arithmetic if it has at least three elements and every pair of neighbours in it differs by the same amount. Return the number of arithmetic runs (contiguous subarrays) in `nums`.

Constraints: 1 ≤ nums.length ≤ 5000, −1000 ≤ nums[i] ≤ 1000.""", arith,
 [[[1, 2, 3, 4]], [[7]], [[3, -1, -5, -9, 0, 0, 0]], [[1, 2]], [[5, 5, 5, 5, 5]], [[1, 2, 4, 8]]] +
 [[arr(ri(1, 2000), 0, 2)] for _ in range(3)] + [[arr(2500, -1000, 1000)], [list(range(-1000, 1000, 3))]])

# ---------------- 487 max consecutive ones II ----------------
def ones2(nums):
    a = b = best = 0   # a: run with no flip, b: run with one flip used
    for x in nums:
        if x: a += 1; b += 1
        else: b = a + 1; a = 0
        best = max(best, a, b)
    return best
def ones2_b(nums):
    best = 0
    for f in range(-1, len(nums)):
        v = nums[:]
        if f >= 0: v[f] = 1
        cur = 0
        for x in v: cur = cur + 1 if x else 0; best = max(best, cur)
    return best
check(ones2, ones2_b, lambda: [arr(ri(1, 12), 0, 1)])
P(487, "findMaxConsecutiveOnes", [["nums", "number[]"]], "number",
"""`nums` contains only 0s and 1s. You may change at most one 0 into a 1. Return the length of the longest run of consecutive 1s you can obtain.

Constraints: 1 ≤ nums.length ≤ 10⁵, nums[i] is 0 or 1.""", ones2,
 [[[1, 0, 1, 1, 0]], [[1, 0, 1, 1, 0, 1]], [[0]], [[1]], [[0, 0, 0]], [[1, 1, 1, 1]]] +
 [[arr(ri(1, 5000), 0, 1)] for _ in range(3)] + [[[R.choice([0, 1, 1, 1, 1, 1]) for _ in range(8000)]]])

# ---------------- 689 three subarrays ----------------
def three(nums, k):
    n = len(nums); w = [0] * (n - k + 1); s = sum(nums[:k]); w[0] = s
    for i in range(1, n - k + 1): s += nums[i + k - 1] - nums[i - 1]; w[i] = s
    m = len(w); L = [0] * m; Rr = [0] * m
    for i in range(1, m): L[i] = i if w[i] > w[L[i - 1]] else L[i - 1]
    Rr[m - 1] = m - 1
    for i in range(m - 2, -1, -1): Rr[i] = i if w[i] >= w[Rr[i + 1]] else Rr[i + 1]
    best = None
    for j in range(k, m - k):
        a, c = L[j - k], Rr[j + k]; t = w[a] + w[j] + w[c]
        if best is None or t > best[0]: best = (t, [a, j, c])
    return best[1]
def three_b(nums, k):
    n = len(nums); best = None
    for a in range(n):
        for b in range(a + k, n):
            for c in range(b + k, n - k + 1):
                t = sum(nums[a:a + k]) + sum(nums[b:b + k]) + sum(nums[c:c + k])
                if best is None or t > best[0]: best = (t, [a, b, c])
    return best[1]
check(three, three_b, lambda: (lambda k: [arr(ri(3 * k, 13), 1, 5), k])(ri(1, 4)), 300)
P(689, "maxSumOfThreeSubarrays", [["nums", "number[]"], ["k", "number"]], "number[]",
"""Choose three non-overlapping contiguous subarrays of `nums`, each of length exactly `k`, with the largest possible combined sum. Return their starting indices in increasing order. If several choices tie, return the lexicographically smallest list of indices.

Constraints: 3 ≤ nums.length ≤ 5000, 1 ≤ nums[i] ≤ 10⁵ (positive), 1 ≤ k ≤ nums.length / 3.""", three,
 [[[1, 2, 1, 2, 6, 7, 5, 1], 2], [[1, 2, 1, 2, 1, 2, 1, 2, 1], 2], [[4, 3, 9], 1], [[5, 5, 5, 5, 5, 5], 2], [[1, 1, 1, 9, 1, 1, 1], 1]] +
 [(lambda n: [arr(n, 1, R.choice([3, 10**5])), ri(1, n // 3)])(ri(3, 1000)) for _ in range(4)] + [[arr(2500, 1, 10**5), 7]])

# ---------------- 898 ORs ----------------
def ors(a):
    res = set(); cur = set()
    for x in a:
        cur = {x | y for y in cur} | {x}; res |= cur
    return len(res)
def ors_b(a):
    s = set()
    for i in range(len(a)):
        v = 0
        for j in range(i, len(a)): v |= a[j]; s.add(v)
    return len(s)
check(ors, ors_b, lambda: [arr(ri(1, 12), 0, 40)])
P(898, "subarrayBitwiseORs", [["arr", "number[]"]], "number",
"""For every non-empty contiguous subarray of `arr`, take the bitwise OR of its elements. Return how many distinct values appear among these results.

Constraints: 1 ≤ arr.length ≤ 2·10⁴, 0 ≤ arr[i] ≤ 10⁹.""", ors,
 [[[0]], [[1, 1, 2]], [[1, 2, 4]], [[7, 7, 7]], [[0, 0, 0, 1]]] +
 [[arr(ri(1, 400), 0, 10**9)] for _ in range(3)] + [[arr(1500, 0, 10**9)], [arr(2000, 0, 255)]])

# ---------------- 978 turbulent ----------------
def turb(a):
    up = down = best = 1
    for i in range(1, len(a)):
        if a[i] > a[i - 1]: up, down = down + 1, 1
        elif a[i] < a[i - 1]: up, down = 1, up + 1
        else: up = down = 1
        best = max(best, up, down)
    return best
def turb_b(a):
    n = len(a); best = 1
    for i in range(n):
        for j in range(i + 1, n):
            d = [(a[t + 1] > a[t]) - (a[t + 1] < a[t]) for t in range(i, j)]
            if all(x != 0 for x in d) and all(d[t] != d[t + 1] for t in range(len(d) - 1)): best = max(best, j - i + 1)
    return best
check(turb, turb_b, lambda: [arr(ri(1, 12), 0, 4)])
P(978, "maxTurbulenceSize", [["arr", "number[]"]], "number",
"""A contiguous subarray is turbulent if the comparison between neighbouring elements strictly alternates: up, down, up, ... or down, up, down, ... (equal neighbours break it). Every single element counts as turbulent. Return the length of the longest turbulent subarray of `arr`.

Constraints: 1 ≤ arr.length ≤ 4·10⁴, 0 ≤ arr[i] ≤ 10⁹.""", turb,
 [[[9, 4, 2, 10, 7, 8, 8, 1, 9]], [[4, 8, 12, 16]], [[100]], [[5, 5, 5]], [[1, 2, 1, 2, 1, 2]]] +
 [[arr(ri(1, 1500), 0, R.choice([2, 10**9]))] for _ in range(3)] + [[arr(4000, 0, 3)], [[i % 2 for i in range(4000)]]])

# ---------------- 1031 two subarrays ----------------
def two(nums, a, b):
    p = [0] + list(accumulate(nums))
    def go(x, y):
        best = 0; bx = 0
        for i in range(x + y, len(nums) + 1):
            bx = max(bx, p[i - y] - p[i - y - x])
            best = max(best, bx + p[i] - p[i - y])
        return best
    return max(go(a, b), go(b, a))
def two_b(nums, a, b):
    n = len(nums); best = 0
    for i in range(n - a + 1):
        for j in range(n - b + 1):
            if i + a <= j or j + b <= i: best = max(best, sum(nums[i:i + a]) + sum(nums[j:j + b]))
    return best
check(two, two_b, lambda: (lambda n: (lambda a: [arr(n, 0, 9), a, ri(1, n - a)])(ri(1, n - 1)))(ri(2, 12)))
P(1031, "maxSumTwoNoOverlap", [["nums", "number[]"], ["firstLen", "number"], ["secondLen", "number"]], "number",
"""Choose two non-overlapping contiguous subarrays of `nums`, one of length `firstLen` and one of length `secondLen`, in either order. Return the largest possible sum of all elements in the two subarrays.

Constraints: 2 ≤ firstLen + secondLen ≤ nums.length ≤ 1000, firstLen, secondLen ≥ 1, 0 ≤ nums[i] ≤ 1000.""", two,
 [[[0, 6, 5, 2, 2, 5, 1, 9, 4], 1, 2], [[3, 8, 1, 3, 2, 1, 8, 9, 0], 3, 2], [[2, 1, 5, 6, 0, 9, 5, 0, 3, 8], 4, 3], [[1, 2], 1, 1], [[0, 0, 0, 0], 2, 2]] +
 [(lambda n: (lambda a: [arr(n, 0, 1000), a, ri(1, n - a)])(ri(1, n - 1)))(ri(2, 1000)) for _ in range(4)] + [[arr(1000, 0, 1000), 37, 250]])

dump(__file__)

from pk import *

I32 = 2**31
def i32(): return ri(-I32, I32 - 1)
def u32(): return ri(0, 2**32 - 1)
AZ = "abcdefghijklmnopqrstuvwxyz"

# ---------------- 29 Divide Two Integers ----------------
def divide(dividend, divisor):
    neg = (dividend < 0) != (divisor < 0)
    a, b = abs(dividend), abs(divisor); q = 0
    for s in range(31, -1, -1):
        if (b << s) <= a: a -= b << s; q |= 1 << s
    q = -q if neg else q
    return max(-I32, min(I32 - 1, q))
def divide_b(x, y):
    q = abs(x) // abs(y)
    if (x < 0) != (y < 0): q = -q
    return max(-I32, min(I32 - 1, q))
check(divide, divide_b, lambda: [ri(-200, 200), R.choice([ri(-20, -1), ri(1, 20)])], 400)
check(divide, divide_b, lambda: [i32(), R.choice([i32(), ri(-5, -1), ri(1, 5)]) or 1], 400)
P(29, "divide", [["dividend", "number"], ["divisor", "number"]], "number",
"""Divide `dividend` by `divisor` without using multiplication, division or the modulo operator. The quotient is truncated toward zero (so `-7 / 2` gives `-3`).

Both inputs are signed 32-bit integers. If the true quotient is larger than 2³¹ − 1, return 2³¹ − 1; if it is smaller than −2³¹, return −2³¹.

Constraints: −2³¹ ≤ dividend, divisor ≤ 2³¹ − 1, divisor ≠ 0.""", divide,
 [[10, 3], [7, -3], [-2**31, -1], [0, 5], [1, 1], [-2**31, 1], [2**31 - 1, -1], [-2**31, 2**31 - 1], [5, 7]]
 + [[i32(), ri(1, 2**31 - 1) * R.choice([1, -1])] for _ in range(4)] + [[i32(), ri(1, 50) * R.choice([1, -1])] for _ in range(3)])

# ---------------- 67 Add Binary ----------------
def addBinary(a, b): return bin(int(a, 2) + int(b, 2))[2:]
def addBinary_b(a, b):
    a, b = a[::-1], b[::-1]; out = []; c = 0
    for i in range(max(len(a), len(b))):
        s = c + (int(a[i]) if i < len(a) else 0) + (int(b[i]) if i < len(b) else 0)
        out.append(str(s & 1)); c = s >> 1
    if c: out.append("1")
    r = "".join(out[::-1]).lstrip("0")
    return r or "0"
def bstr(n): return "1" + word(n - 1, "01") if n > 1 or R.random() < .5 else R.choice("01")
check(addBinary, addBinary_b, lambda: [bstr(ri(1, 8)), bstr(ri(1, 8))])
P(67, "addBinary", [["a", "string"], ["b", "string"]], "string",
"""Two non-negative integers are given as binary strings (no leading zeros, except the number zero itself, written `"0"`). Return their sum as a binary string in the same form.

Constraints: 1 ≤ a.length, b.length ≤ 3000; a and b contain only '0' and '1' and have no leading zeros unless equal to "0".""", addBinary,
 [["11", "1"], ["1010", "1011"], ["0", "0"], ["0", "1"], ["1111111", "1"], ["1", "111"]]
 + [[bstr(ri(1, 60)), bstr(ri(1, 60))] for _ in range(3)] + [[bstr(3000), bstr(2999)]])

# ---------------- 136 Single Number ----------------
def singleNumber(nums):
    x = 0
    for v in nums: x ^= v
    return x
def sn_b(nums): return [k for k, c in Counter(nums).items() if c == 1][0]
def snCase(m, lo, hi, times):
    vals = R.sample(range(lo, hi + 1), m + 1)
    a = [vals[0]] + [v for v in vals[1:] for _ in range(times)]
    R.shuffle(a); return [a]
check(singleNumber, sn_b, lambda: snCase(ri(0, 5), -9, 9, 2))
P(136, "singleNumber", [["nums", "number[]"]], "number",
"""Every value in `nums` appears exactly twice, except one value that appears once. Return that value. Aim for O(n) time and O(1) extra space.

Constraints: 1 ≤ nums.length ≤ 3001 (odd), −3·10⁴ ≤ nums[i] ≤ 3·10⁴.""", singleNumber,
 [[[2, 2, 1]], [[4, 1, 2, 1, 2]], [[1]], [[-5, 3, 3]], [[0, 7, 7, -1, -1]]]
 + [snCase(ri(1, 50), -30000, 30000, 2) for _ in range(3)] + [snCase(1500, -30000, 30000, 2)])

# ---------------- 137 Single Number II ----------------
def singleNumber2(nums):
    ones = twos = 0
    for v in nums:
        ones = (ones ^ v) & ~twos
        twos = (twos ^ v) & ~ones
    return ones
check(singleNumber2, sn_b, lambda: snCase(ri(0, 5), -9, 9, 3))
P(137, "singleNumber", [["nums", "number[]"]], "number",
"""Every value in `nums` appears exactly three times, except one value that appears exactly once. Return that value. Aim for O(n) time and O(1) extra space.

Constraints: 1 ≤ nums.length ≤ 1801, nums.length ≡ 1 (mod 3), −2³¹ ≤ nums[i] ≤ 2³¹ − 1.""", singleNumber2,
 [[[2, 2, 3, 2]], [[0, 1, 0, 1, 0, 1, 99]], [[-4]], [[-2**31, 5, -2**31, 5, -2**31, 5, 2**31 - 1]]]
 + [snCase(ri(1, 40), -2**31, 2**31 - 1, 3) for _ in range(3)] + [snCase(ri(1, 40), -10, 10, 3)] + [snCase(600, -2**31, 2**31 - 1, 3)])

# ---------------- 190 Reverse Bits ----------------
def reverseBits(n): return int(format(n, "032b")[::-1], 2)
def rb_b(n):
    r = 0
    for i in range(32):
        if n >> i & 1: r |= 1 << (31 - i)
    return r
check(reverseBits, rb_b, lambda: [u32()])
P(190, "reverseBits", [["n", "number"]], "number",
"""Treat `n` as a 32-bit unsigned integer (it is given as a value in [0, 2³²)). Reverse the order of its 32 bits, so bit 0 becomes bit 31 and so on, and return the result as an unsigned value in [0, 2³²). In JavaScript, use `>>> 0` to turn a signed result into this unsigned form.

Constraints: 0 ≤ n < 2³².""", reverseBits,
 [[43261596], [4294967293], [1], [0], [2**32 - 1], [2**31]] + [[u32()] for _ in range(4)])

# ---------------- 191 Number of 1 Bits ----------------
def hammingWeight(n): return bin(n).count("1")
P(191, "hammingWeight", [["n", "number"]], "number",
"""Return the number of bits equal to 1 in the binary representation of `n`, treated as an unsigned 32-bit integer.

Constraints: 0 ≤ n < 2³².""", hammingWeight,
 [[11], [128], [2147483645], [0], [2**32 - 1], [2**31]] + [[u32()] for _ in range(4)])
assert hammingWeight(2147483645) == 30

# ---------------- 201 Bitwise AND of Numbers Range ----------------
def rangeBitwiseAnd(left, right):
    s = 0
    while left != right: left >>= 1; right >>= 1; s += 1
    return left << s
def rba_b(l, r): return reduce(lambda x, y: x & y, range(l, r + 1))
check(rangeBitwiseAnd, rba_b, lambda: (lambda a: [a, a + ri(0, 70)])(ri(0, 300)))
P(201, "rangeBitwiseAnd", [["left", "number"], ["right", "number"]], "number",
"""Return the bitwise AND of every integer in the inclusive range `[left, right]`.

Constraints: 0 ≤ left ≤ right ≤ 2³¹ − 1.""", rangeBitwiseAnd,
 [[5, 7], [0, 0], [1, 2147483647], [12, 15], [2**30, 2**31 - 1], [7, 7]]
 + [(lambda a: [a, a + ri(0, 1000)])(ri(0, 2**31 - 1002)) for _ in range(3)] + [(lambda a: [a, ri(a, 2**31 - 1)])(ri(0, 2**31 - 1))])

# ---------------- 231 Power of Two ----------------
def isPowerOfTwo(n): return n > 0 and n & (n - 1) == 0
P(231, "isPowerOfTwo", [["n", "number"]], "boolean",
"""Return true if `n` equals 2ˣ for some integer x ≥ 0, and false otherwise. Try to do it without loops.

Constraints: −2³¹ ≤ n ≤ 2³¹ − 1.""", isPowerOfTwo,
 [[1], [16], [6], [0], [-16], [-2**31], [2**30], [2**31 - 1], [3 * 2**20], [1024]])
assert [isPowerOfTwo(x) for x in (1, 16, 6, 0, -16)] == [True, True, False, False, False]

# ---------------- 260 Single Number III ----------------
def singleNumber3(nums):
    x = 0
    for v in nums: x ^= v
    low = x & -x; a = 0
    for v in nums:
        if v & low: a ^= v
    return sorted([a, a ^ x])
def sn3_b(nums): return sorted(k for k, c in Counter(nums).items() if c == 1)
def sn3Case(m, lo, hi):
    vals = R.sample(range(lo, hi + 1), m + 2)
    a = vals[:2] + [v for v in vals[2:] for _ in range(2)]
    R.shuffle(a); return [a]
check(singleNumber3, sn3_b, lambda: sn3Case(ri(0, 5), -9, 9))
P(260, "singleNumber", [["nums", "number[]"]], "number[]",
"""Exactly two values in `nums` appear once; every other value appears exactly twice. Return the two single values, in any order. Aim for O(n) time and O(1) extra space.

Constraints: 2 ≤ nums.length ≤ 1602, −2³¹ ≤ nums[i] ≤ 2³¹ − 1.""", singleNumber3,
 [[[1, 2, 1, 3, 2, 5]], [[-1, 0]], [[0, 1]], [[-2**31, 2**31 - 1]], [[4, 4, 6, 7, 6, 9]]]
 + [sn3Case(ri(1, 40), -2**31, 2**31 - 1) for _ in range(3)] + [sn3Case(ri(1, 10), -6, 6)] + [sn3Case(800, -2**31, 2**31 - 1)], cmp="sorted")

# ---------------- 266 Palindrome Permutation ----------------
def canPermutePalindrome(s): return sum(c & 1 for c in Counter(s).values()) <= 1
def cpp_b(s): return any(p == p[::-1] for p in set(permutations(s)))
check(canPermutePalindrome, cpp_b, lambda: [word(ri(1, 7), "abc")])
P(266, "canPermutePalindrome", [["s", "string"]], "boolean",
"""Return true if the letters of `s` can be rearranged to form a palindrome, and false otherwise.

Constraints: 1 ≤ s.length ≤ 5000, s consists of lowercase English letters.""", canPermutePalindrome,
 [["code"], ["aab"], ["carerac"], ["a"], ["ab"], ["aabbccdd"]]
 + [[word(ri(1, 12), "abc")] for _ in range(3)] + [[(lambda w: w + w[::-1])(word(2500, AZ))], [word(5000, AZ)]])

# ---------------- 318 Maximum Product of Word Lengths ----------------
def maxProduct(words):
    best = {}
    for w in words:
        m = 0
        for ch in w: m |= 1 << (ord(ch) - 97)
        best[m] = max(best.get(m, 0), len(w))
    items = list(best.items()); r = 0
    for i in range(len(items)):
        mi, li = items[i]
        for j in range(i + 1, len(items)):
            if mi & items[j][0] == 0: r = max(r, li * items[j][1])
    return r
def mp_b(words):
    return max([len(a) * len(b) for a, b in combinations(words, 2) if not set(a) & set(b)], default=0)
check(maxProduct, mp_b, lambda: [[word(ri(1, 4), "abcdef") for _ in range(ri(2, 7))]])
P(318, "maxProduct", [["words", "string[]"]], "number",
"""Pick two words from `words` (at different indices) that have no letter in common, and return the largest possible product of their lengths. Return 0 if no such pair exists.

Constraints: 2 ≤ words.length ≤ 600, 1 ≤ words[i].length ≤ 12, words[i] consists of lowercase English letters.""", maxProduct,
 [[["abcw", "baz", "foo", "bar", "xtfn", "abcdef"]], [["a", "ab", "abc", "d", "cd", "bcd", "abcd"]], [["a", "aa", "aaa", "aaaa"]], [["x", "y"]]]
 + [[[word(ri(1, 6), "abcdefgh") for _ in range(ri(2, 30))]] for _ in range(4)]
 + [[[word(ri(1, 12), AZ) for _ in range(600)]], [[word(ri(1, 12), AZ[:18]) for _ in range(600)]]])

# ---------------- 342 Power of Four ----------------
def isPowerOfFour(n): return n > 0 and n & (n - 1) == 0 and n & 0x55555555 != 0
P(342, "isPowerOfFour", [["n", "number"]], "boolean",
"""Return true if `n` equals 4ˣ for some integer x ≥ 0, and false otherwise. Try to do it without loops.

Constraints: −2³¹ ≤ n ≤ 2³¹ − 1.""", isPowerOfFour,
 [[16], [5], [1], [8], [0], [-4], [4**15], [2**31 - 1], [2**29], [64]])
assert [isPowerOfFour(x) for x in (16, 5, 1, 8, 2**29, 4**15)] == [True, False, True, False, False, True]

# ---------------- 371 Sum of Two Integers ----------------
def getSum(a, b):
    M = 0xFFFFFFFF
    while b & M: a, b = (a ^ b), (a & b) << 1
    a &= M
    return a if a < 2**31 else a - 2**32
check(getSum, lambda a, b: a + b, lambda: [ri(-1000, 1000), ri(-1000, 1000)])
P(371, "getSum", [["a", "number"], ["b", "number"]], "number",
"""Return `a + b` without using the operators `+` or `-`.

Constraints: −1000 ≤ a, b ≤ 1000.""", getSum,
 [[1, 2], [2, 3], [-1, 1], [0, 0], [-1000, -1000], [1000, 1000], [-7, 3]] + [[ri(-1000, 1000), ri(-1000, 1000)] for _ in range(3)])

# ---------------- 389 Find the Difference ----------------
def findTheDifference(s, t): return chr(reduce(lambda x, c: x ^ ord(c), s + t, 0))
def ftd_b(s, t): return list((Counter(t) - Counter(s)).keys())[0]
def ftdCase(n, abc=AZ):
    s = word(n, abc); t = list(s + R.choice(abc)); R.shuffle(t); return [s, "".join(t)]
check(findTheDifference, ftd_b, lambda: ftdCase(ri(0, 6), "abc"))
P(389, "findTheDifference", [["s", "string"], ["t", "string"]], "string",
"""String `t` is made by shuffling the letters of `s` and inserting one more letter at some position. Return that added letter as a one-character string.

Constraints: 0 ≤ s.length ≤ 1000, t.length = s.length + 1, both consist of lowercase English letters.""", findTheDifference,
 [["abcd", "abcde"], ["", "y"], ["aab", "abaa"]] + [ftdCase(ri(1, 10), "abc") for _ in range(3)] + [ftdCase(ri(1, 50)) for _ in range(2)] + [ftdCase(1000)])

# ---------------- 393 UTF-8 Validation ----------------
def validUtf8(data):
    need = 0
    for b in data:
        if need:
            if b >> 6 != 0b10: return False
            need -= 1
        elif b >> 7 == 0: pass
        elif b >> 5 == 0b110: need = 1
        elif b >> 4 == 0b1110: need = 2
        elif b >> 3 == 0b11110: need = 3
        else: return False
    return need == 0
def vu_b(data):
    s = "".join(format(b, "08b") for b in data)
    return re.fullmatch(r"(0.{7}|110.{5}10.{6}|1110.{4}(10.{6}){2}|11110.{3}(10.{6}){3})*", s) is not None
def utfChar():
    k = R.choice([1, 1, 2, 3, 4])
    if k == 1: return [ri(0, 127)]
    head = [None, None, ri(0xC0, 0xDF), ri(0xE0, 0xEF), ri(0xF0, 0xF7)][k]
    return [head] + [ri(0x80, 0xBF) for _ in range(k - 1)]
def utfCase(m, noise):
    a = [b for _ in range(m) for b in utfChar()]
    for _ in range(noise):
        if a: a[ri(0, len(a) - 1)] = ri(0, 255)
    return [a]
check(validUtf8, vu_b, lambda: utfCase(ri(1, 4), R.choice([0, 0, 1])), 600)
P(393, "validUtf8", [["data", "number[]"]], "boolean",
"""Each value in `data` is one byte (0 to 255). Decide whether the whole sequence is a valid UTF-8 encoding, using these rules for each character:

- A 1-byte character is `0xxxxxxx`.
- An n-byte character (n = 2, 3 or 4) starts with a byte made of n ones followed by a zero (`110xxxxx`, `1110xxxx`, `11110xxx`), followed by n − 1 bytes of the form `10xxxxxx`.

Only these bit patterns matter (no other validity checks). Return true if `data` splits exactly into such characters.

Constraints: 1 ≤ data.length ≤ 6000, 0 ≤ data[i] ≤ 255.""", validUtf8,
 [[[197, 130, 1]], [[235, 140, 4]], [[240, 162, 138, 147, 65]], [[145]], [[248, 130, 130, 130]], [[230, 136, 145]], [[0]]]
 + [utfCase(ri(1, 10), 0) for _ in range(2)] + [utfCase(ri(1, 10), 1) for _ in range(2)] + [utfCase(1400, 0), utfCase(1400, 1)])

# ---------------- 405 Convert a Number to Hexadecimal ----------------
def toHex(num): return format(num & 0xFFFFFFFF, "x")
def th_b(num):
    if num < 0: num += 2**32
    if num == 0: return "0"
    s = ""
    while num: s = "0123456789abcdef"[num % 16] + s; num //= 16
    return s
check(toHex, th_b, lambda: [i32()])
P(405, "toHex", [["num", "number"]], "string",
"""Return the hexadecimal representation of the signed 32-bit integer `num`, using lowercase letters `a`–`f` and no leading zeros (zero is `"0"`). A negative number is written as its 32-bit two's complement. Do not use a built-in conversion.

Constraints: −2³¹ ≤ num ≤ 2³¹ − 1.""", toHex,
 [[26], [-1], [0], [-2**31], [2**31 - 1], [16], [255]] + [[i32()] for _ in range(4)])

# ---------------- 461 Hamming Distance ----------------
def hammingDistance(x, y): return bin(x ^ y).count("1")
def hd_b(x, y): return sum((x >> i & 1) != (y >> i & 1) for i in range(32))
check(hammingDistance, hd_b, lambda: [ri(0, 2**31 - 1), ri(0, 2**31 - 1)])
P(461, "hammingDistance", [["x", "number"], ["y", "number"]], "number",
"""Return the number of bit positions at which `x` and `y` differ.

Constraints: 0 ≤ x, y ≤ 2³¹ − 1.""", hammingDistance,
 [[1, 4], [3, 1], [7, 7], [0, 2**31 - 1], [0, 0]] + [[ri(0, 2**31 - 1), ri(0, 2**31 - 1)] for _ in range(4)])

# ---------------- 476 Number Complement ----------------
def findComplement(num): return num ^ ((1 << num.bit_length()) - 1)
def fc_b(num): return int("".join("1" if c == "0" else "0" for c in bin(num)[2:]), 2)
check(findComplement, fc_b, lambda: [ri(1, 10**6)])
P(476, "findComplement", [["num", "number"]], "number",
"""Write `num` in binary without leading zeros, flip every bit, and return the resulting number.

Constraints: 1 ≤ num ≤ 2³¹ − 1.""", findComplement,
 [[5], [1], [10], [2**31 - 1], [2**30], [2]] + [[ri(1, 2**31 - 1)] for _ in range(4)])

# ---------------- 477 Total Hamming Distance ----------------
def totalHammingDistance(nums):
    n = len(nums); t = 0
    for b in range(31):
        c = sum(v >> b & 1 for v in nums); t += c * (n - c)
    return t
def thd_b(nums): return sum(bin(a ^ b).count("1") for a, b in combinations(nums, 2))
check(totalHammingDistance, thd_b, lambda: [arr(ri(1, 8), 0, 100)])
P(477, "totalHammingDistance", [["nums", "number[]"]], "number",
"""The Hamming distance of two integers is the number of bit positions where they differ. Return the sum of Hamming distances over all pairs `i < j` of `nums`.

Constraints: 1 ≤ nums.length ≤ 2500, 0 ≤ nums[i] ≤ 10⁹.""", totalHammingDistance,
 [[[4, 14, 2]], [[4, 14, 4]], [[7]], [[0, 10**9]], [[5, 5, 5, 5]]]
 + [[arr(ri(1, 30), 0, 1000)] for _ in range(3)] + [[arr(2500, 0, 10**9)]])

# ---------------- 645 Set Mismatch ----------------
def findErrorNums(nums):
    n = len(nums); c = Counter(nums)
    dup = next(k for k, v in c.items() if v == 2)
    return [dup, n * (n + 1) // 2 - sum(nums) + dup]
def fen_b(nums):
    n = len(nums)
    return [next(v for v in range(1, n + 1) if nums.count(v) == 2), next(v for v in range(1, n + 1) if v not in nums)]
def femCase(n):
    a = list(range(1, n + 1)); i, j = R.sample(range(n), 2); a[i] = a[j]; R.shuffle(a); return [a]
check(findErrorNums, fen_b, lambda: femCase(ri(2, 9)))
P(645, "findErrorNums", [["nums", "number[]"]], "number[]",
"""`nums` should contain every integer from 1 to n exactly once (n = nums.length), but one number was replaced by a copy of another, so one value appears twice and one value is missing. Return `[duplicated, missing]`.

Constraints: 2 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ nums.length.""", findErrorNums,
 [[[1, 2, 2, 4]], [[1, 1]], [[3, 2, 3, 4, 6, 5]], [[2, 2]]] + [femCase(ri(2, 30)) for _ in range(3)] + [femCase(4000)])

# ---------------- 672 Bulb Switcher II ----------------
def flipLights(n, presses):
    n = min(n, 3)
    if presses == 0: return 1
    if presses == 1: return [2, 3, 4][n - 1]
    if presses == 2: return [2, 4, 7][n - 1]
    return [2, 4, 8][n - 1]
def fl_b(n, presses):
    seen = set()
    for p in product([0, 1], repeat=4):
        s = sum(p)
        if s > presses or (presses - s) % 2: continue
        st = tuple((p[0] + (p[1] if i % 2 == 0 else 0) + (p[2] if i % 2 == 1 else 0) + (p[3] if i % 3 == 1 else 0)) & 1
                   for i in range(1, n + 1))
        seen.add(st)
    return len(seen)
check(flipLights, fl_b, lambda: [ri(1, 12), ri(0, 6)])
P(672, "flipLights", [["n", "number"], ["presses", "number"]], "number",
"""There are `n` bulbs labeled 1 to n, all on. There are four buttons:

- Button 1 toggles every bulb.
- Button 2 toggles bulbs with even labels.
- Button 3 toggles bulbs with odd labels.
- Button 4 toggles bulbs with labels 1, 4, 7, 10, … (labels of the form 3k + 1, k ≥ 0).

You press buttons exactly `presses` times in total, each press on any one button (repeats allowed). Return how many different on/off patterns of the bulbs are possible at the end.

Constraints: 1 ≤ n ≤ 1000, 0 ≤ presses ≤ 1000.""", flipLights,
 [[1, 1], [2, 1], [3, 1], [1, 0], [3, 2], [1000, 1000], [2, 5], [7, 3], [5, 2], [4, 0]])

# ---------------- 693 Binary Number with Alternating Bits ----------------
def hasAlternatingBits(n):
    x = n ^ (n >> 1); return x & (x + 1) == 0
def hab_b(n):
    s = bin(n)[2:]; return all(a != b for a, b in zip(s, s[1:]))
check(hasAlternatingBits, hab_b, lambda: [ri(1, 3000)], 1000)
P(693, "hasAlternatingBits", [["n", "number"]], "boolean",
"""Return true if every two neighbouring bits in the binary representation of `n` (without leading zeros) are different, and false otherwise.

Constraints: 1 ≤ n ≤ 2³¹ − 1.""", hasAlternatingBits,
 [[5], [7], [11], [1], [10], [0x55555555], [0x2AAAAAAA], [2**31 - 1], [ri(1, 2**31 - 1)]])

# ---------------- 751 IP to CIDR ----------------
def ipToInt(ip): return reduce(lambda x, p: x * 256 + int(p), ip.split("."), 0)
def intToIp(x): return ".".join(str(x >> s & 255) for s in (24, 16, 8, 0))
def ipToCIDR(ip, n):
    x = ipToInt(ip); out = []
    while n > 0:
        step = x & -x if x else 1 << 32
        while step > n: step >>= 1
        out.append(f"{intToIp(x)}/{33 - step.bit_length()}")
        x += step; n -= step
    return out
def cidr_b(ip, n):
    x0 = ipToInt(ip)
    def g(rem):
        if rem == 0: return 0
        x = x0 + n - rem; best = 10**9
        for k in range(33):
            s = 1 << k
            if s > rem or x % s: break
            best = min(best, 1 + g2(rem - s))
        return best
    @lru_cache(None)
    def g2(rem): return g(rem)
    out = []; rem = n
    while rem:
        x = x0 + n - rem
        k = max(k for k in range(33) if (1 << k) <= rem and x % (1 << k) == 0 and 1 + g2(rem - (1 << k)) == g2(rem))
        out.append(f"{intToIp(x)}/{32 - k}"); rem -= 1 << k
    return out
def ipCase(n, lo=0, hi=2**32 - 1):
    x = ri(lo, min(hi, 2**32 - n)); return [intToIp(x), n]
check(ipToCIDR, cidr_b, lambda: ipCase(ri(1, 40), 0, 3000), 300)
check(ipToCIDR, cidr_b, lambda: ipCase(ri(1, 40)), 200)
P(751, "ipToCIDR", [["ip", "string"], ["n", "number"]], "string[]",
"""An IPv4 address is a 32-bit number written as four bytes in decimal separated by dots, e.g. `"255.0.0.7"`. A CIDR block `"a.b.c.d/k"` stands for all addresses whose first `k` bits equal the first `k` bits of `a.b.c.d`; here the address must be the first address of its block (its last 32 − k bits are zero), so the block has 2³²⁻ᵏ addresses starting at `a.b.c.d`.

Return the shortest list of CIDR blocks that together cover exactly the `n` consecutive addresses starting at `ip` and nothing else, ordered by starting address. (The shortest such list is unique.)

Constraints: ip is a valid IPv4 address, 1 ≤ n ≤ 1000, the range does not go past 255.255.255.255.""", ipToCIDR,
 [["255.0.0.7", 10], ["0.0.0.0", 1], ["117.145.102.62", 8], ["0.0.0.0", 1000], ["255.255.255.255", 1], ["10.0.0.0", 256], ["1.2.3.4", 1]]
 + [ipCase(ri(1, 1000)) for _ in range(4)])

# ---------------- 762 Prime Number of Set Bits ----------------
PR = {2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31}
def countPrimeSetBits(left, right): return sum(bin(x).count("1") in PR for x in range(left, right + 1))
def cpsb_b(l, r):
    return sum(1 for x in range(l, r + 1) if (lambda c: c > 1 and all(c % d for d in range(2, c)))(bin(x).count("1")))
check(countPrimeSetBits, cpsb_b, lambda: (lambda a: [a, a + ri(0, 50)])(ri(1, 2000)))
P(762, "countPrimeSetBits", [["left", "number"], ["right", "number"]], "number",
"""Count the integers `x` in `[left, right]` whose number of 1 bits in binary is a prime number.

Constraints: 1 ≤ left ≤ right ≤ 10⁶, right − left ≤ 10⁴.""", countPrimeSetBits,
 [[6, 10], [10, 15], [1, 1], [1, 10000], [990000, 1000000], [3, 3]] + [(lambda a: [a, a + ri(0, 10**4)])(ri(1, 10**6 - 10**4)) for _ in range(3)])

# ---------------- 779 K-th Symbol in Grammar ----------------
def kthGrammar(n, k): return bin(k - 1).count("1") & 1
def kg_b(n, k):
    s = "0"
    for _ in range(n - 1): s = "".join("01" if c == "0" else "10" for c in s)
    return int(s[k - 1])
check(kthGrammar, kg_b, lambda: (lambda n: [n, ri(1, 2**(n - 1))])(ri(1, 10)))
P(779, "kthGrammar", [["n", "number"], ["k", "number"]], "number",
"""Row 1 is the string `"0"`. Each next row is made from the previous one by replacing every `0` with `01` and every `1` with `10` (so row 2 is `"01"`, row 3 is `"0110"`). Return the `k`-th symbol (1-indexed) of row `n`, as the number 0 or 1.

Constraints: 1 ≤ n ≤ 30, 1 ≤ k ≤ 2ⁿ⁻¹.""", kthGrammar,
 [[1, 1], [2, 1], [2, 2], [3, 3], [30, 2**29], [30, 1]] + [(lambda n: [n, ri(1, 2**(n - 1))])(ri(1, 30)) for _ in range(4)])

# ---------------- 782 Transform to Chessboard ----------------
def movesToChessboard(board):
    n = len(board)
    for i in range(n):
        for j in range(n):
            if board[0][0] ^ board[i][0] ^ board[0][j] ^ board[i][j]: return -1
    rs = sum(board[0]); cs = sum(board[i][0] for i in range(n))
    if not (n // 2 <= rs <= (n + 1) // 2 and n // 2 <= cs <= (n + 1) // 2): return -1
    rw = sum(board[i][0] == i % 2 for i in range(n)); cw = sum(board[0][i] == i % 2 for i in range(n))
    if n % 2:
        if rw % 2: rw = n - rw
        if cw % 2: cw = n - cw
    else:
        rw = min(rw, n - rw); cw = min(cw, n - cw)
    return (rw + cw) // 2
def mtc_b(board):
    n = len(board); start = tuple(map(tuple, board))
    good = {tuple(tuple((i + j + s) % 2 for j in range(n)) for i in range(n)) for s in (0, 1)}
    dist = {start: 0}; q = deque([start])
    while q:
        b = q.popleft()
        if b in good: return dist[b]
        for i, j in combinations(range(n), 2):
            r = list(b); r[i], r[j] = r[j], r[i]; r = tuple(r)
            c = tuple(tuple(row[j] if k == i else row[i] if k == j else row[k] for k in range(n)) for row in b)
            for nb in (r, c):
                if nb not in dist: dist[nb] = dist[b] + 1; q.append(nb)
    return -1
def mtcCase(n, flip):
    s = ri(0, 1); b = [[(i + j + s) % 2 for j in range(n)] for i in range(n)]
    pr = list(range(n)); pc = list(range(n)); R.shuffle(pr); R.shuffle(pc)
    b = [[b[pr[i]][pc[j]] for j in range(n)] for i in range(n)]
    for _ in range(flip): b[ri(0, n - 1)][ri(0, n - 1)] ^= 1
    return [b]
check(movesToChessboard, mtc_b, lambda: mtcCase(ri(2, 4), R.choice([0, 0, 0, 1])), 150)
check(movesToChessboard, mtc_b, lambda: mtcCase(5, R.choice([0, 0, 0, 1])), 15)
check(movesToChessboard, mtc_b, lambda: (lambda n: [grid(n, n, 0, 1)])(ri(2, 4)), 100)
P(782, "movesToChessboard", [["board", "number[][]"]], "number",
"""`board` is an n × n grid of 0s and 1s. In one move you may swap any two rows or any two columns. Return the minimum number of moves needed to turn it into a chessboard (no two side-by-side or vertically adjacent cells are equal), or -1 if it is impossible.

Constraints: 2 ≤ n ≤ 30, board[i][j] is 0 or 1.""", movesToChessboard,
 [[[[0, 1, 1, 0], [0, 1, 1, 0], [1, 0, 0, 1], [1, 0, 0, 1]]], [[[0, 1], [1, 0]]], [[[1, 0], [1, 0]]], [[[1, 1, 0], [0, 0, 1], [0, 0, 1]]]]
 + [mtcCase(ri(2, 8), 0) for _ in range(3)] + [mtcCase(ri(3, 8), 1) for _ in range(2)] + [mtcCase(30, 0), mtcCase(29, 0), mtcCase(30, 1)])

# ---------------- 810 Chalkboard XOR Game ----------------
def xorGame(nums): return reduce(lambda a, b: a ^ b, nums) == 0 or len(nums) % 2 == 0
def xg_b(nums):
    @lru_cache(None)
    def win(st):
        if reduce(lambda a, b: a ^ b, st, 0) == 0: return True
        for i in range(len(st)):
            rest = st[:i] + st[i + 1:]
            if reduce(lambda a, b: a ^ b, rest, 0) != 0 and not win(rest): return True
        return False
    return win(tuple(sorted(nums)))
check(xorGame, xg_b, lambda: [arr(ri(1, 7), 0, 7)], 300)
P(810, "xorGame", [["nums", "number[]"]], "boolean",
"""Integers `nums` are written on a board. Alice and Bob take turns erasing exactly one number, Alice first. If a player's erasure makes the bitwise XOR of the remaining numbers equal 0, that player loses (the XOR of no numbers is 0). Also, if the XOR of the numbers on the board is already 0 when a player's turn starts, that player wins. Return true if Alice wins when both play optimally.

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] < 2¹⁶.""", xorGame,
 [[[1, 1, 2]], [[0, 1]], [[1, 2, 3]], [[5]], [[0]], [[3, 3, 3]]] + [[arr(ri(1, 9), 0, 7)] for _ in range(3)] + [[arr(999, 0, 2**16 - 1)], [arr(1000, 0, 2**16 - 1)]])

# ---------------- 861 Score After Flipping Matrix ----------------
def matrixScore(grid):
    m, n = len(grid), len(grid[0]); t = 0
    for j in range(n):
        c = sum(grid[i][j] == grid[i][0] for i in range(m))
        t += max(c, m - c) << (n - 1 - j)
    return t
def ms_b(g):
    m, n = len(g), len(g[0]); best = 0
    for rm in range(1 << m):
        rows = [[v ^ (rm >> i & 1) for v in g[i]] for i in range(m)]
        for cm in range(1 << n):
            best = max(best, sum(int("".join(str(r[j] ^ (cm >> j & 1)) for j in range(n)), 2) for r in rows))
    return best
check(matrixScore, ms_b, lambda: [grid(ri(1, 3), ri(1, 4), 0, 1)], 150)
P(861, "matrixScore", [["grid", "number[][]"]], "number",
"""`grid` is a 0/1 matrix. A move toggles every value in one row or in one column. After any number of moves, each row is read as a binary number (first column is the most significant bit), and the score is the sum of these numbers. Return the highest possible score.

Constraints: 1 ≤ rows, columns ≤ 20, grid[i][j] is 0 or 1.""", matrixScore,
 [[[[0, 0, 1, 1], [1, 0, 1, 0], [1, 1, 0, 0]]], [[[0]]], [[[1, 0], [0, 1]]]]
 + [[grid(ri(1, 5), ri(1, 5), 0, 1)] for _ in range(4)] + [[grid(20, 20, 0, 1)], [grid(20, 1, 0, 1)]])

# ---------------- 864 Shortest Path to Get All Keys ----------------
D4 = ((1, 0), (-1, 0), (0, 1), (0, -1))
def shortestPathAllKeys(grid):
    m, n = len(grid), len(grid[0]); full = 0
    for i in range(m):
        for j in range(n):
            c = grid[i][j]
            if c == "@": s = (i, j)
            elif c.islower(): full |= 1 << (ord(c) - 97)
    st = (s[0], s[1], 0); dist = {st: 0}; q = deque([st])
    while q:
        i, j, k = q.popleft()
        if k == full: return dist[(i, j, k)]
        for di, dj in D4:
            a, b = i + di, j + dj
            if not (0 <= a < m and 0 <= b < n): continue
            c = grid[a][b]
            if c == "#" or (c.isupper() and not k >> (ord(c) - 65) & 1): continue
            nk = k | (1 << (ord(c) - 97)) if c.islower() else k
            if (a, b, nk) not in dist: dist[(a, b, nk)] = dist[(i, j, k)] + 1; q.append((a, b, nk))
    return -1
def spak_b(grid):
    m, n = len(grid), len(grid[0]); pos = {}
    for i in range(m):
        for j in range(n):
            if grid[i][j] == "@" or grid[i][j].islower(): pos[grid[i][j]] = (i, j)
    keys = sorted(k for k in pos if k != "@")
    def bfs(src, dst, have):
        d = {src: 0}; q = deque([src])
        while q:
            u = q.popleft()
            if u == dst: return d[u]
            for di, dj in D4:
                a, b = u[0] + di, u[1] + dj
                if 0 <= a < m and 0 <= b < n and (a, b) not in d:
                    c = grid[a][b]
                    if c == "#" or (c.isupper() and c.lower() not in have): continue
                    d[(a, b)] = d[u] + 1; q.append((a, b))
        return None
    best = None
    for order in permutations(keys):
        cur, have, tot = pos["@"], set(), 0
        for k in order:
            dd = bfs(cur, pos[k], have)
            if dd is None: tot = None; break
            tot += dd; cur = pos[k]; have.add(k)
        if tot is not None and (best is None or tot < best): best = tot
    return -1 if best is None else best
def keysCase(m, n, k, wall=.25):
    g = [["#" if R.random() < wall else "." for _ in range(n)] for _ in range(m)]
    cells = R.sample([(i, j) for i in range(m) for j in range(n)], 2 * k + 1)
    g[cells[0][0]][cells[0][1]] = "@"
    for t in range(k):
        g[cells[1 + t][0]][cells[1 + t][1]] = AZ[t]
        g[cells[1 + k + t][0]][cells[1 + k + t][1]] = AZ[t].upper()
    return [["".join(r) for r in g]]
check(shortestPathAllKeys, spak_b, lambda: keysCase(ri(3, 5), ri(3, 5), ri(1, 3)), 300)
P(864, "shortestPathAllKeys", [["grid", "string[]"]], "number",
"""`grid` is a map: `'.'` is open floor, `'#'` is a wall, `'@'` is your start (open floor), a lowercase letter is a key (open floor) and an uppercase letter is a lock. Each step moves one cell up, down, left or right; you cannot leave the grid or enter a wall. You pick up a key by stepping on its cell, and you can enter a lock's cell only if you already hold the key with the same letter in lowercase.

If the grid has `k` keys, they are the first `k` lowercase letters, each exactly once, and each matching uppercase lock appears exactly once. Return the fewest steps needed to hold all keys, or -1 if that is impossible.

Constraints: 1 ≤ rows, columns ≤ 30, 1 ≤ k ≤ 6, exactly one '@'.""", shortestPathAllKeys,
 [[["@.a..", "###.#", "b.A.B"]], [["@..aA", "..B#.", "....b"]], [["@Aa"]], [["@#a"]], [["a@b"]]]
 + [keysCase(ri(3, 8), ri(3, 8), ri(1, 4)) for _ in range(4)] + [keysCase(30, 30, 6, .2), keysCase(30, 30, 6, .3), keysCase(30, 30, 5, .1)])

# ---------------- 868 Binary Gap ----------------
def binaryGap(n):
    idx = [i for i in range(32) if n >> i & 1]
    return max((b - a for a, b in zip(idx, idx[1:])), default=0)
def bg_b(n):
    s = bin(n)[2:].strip("0"); parts = s.split("1")
    return max((len(p) + 1 for p in parts[1:-1]), default=0)
check(binaryGap, bg_b, lambda: [ri(1, 5000)], 500)
P(868, "binaryGap", [["n", "number"]], "number",
"""Look at the positions of the 1 bits of `n`. Return the largest distance between two 1 bits that have only 0s between them (distance = difference of their bit positions). Return 0 if `n` has fewer than two 1 bits.

Constraints: 1 ≤ n ≤ 10⁹.""", binaryGap,
 [[22], [8], [5], [1], [6], [2**29 + 1], [10**9]] + [[ri(1, 10**9)] for _ in range(3)])

# ---------------- 957 Prison Cells After N Days ----------------
def step957(c): return [0] + [int(c[i - 1] == c[i + 1]) for i in range(1, 7)] + [0]
def prisonAfterNDays(cells, n):
    seen = {}; c = cells[:]
    while n > 0:
        t = tuple(c)
        if t in seen: n %= seen[t] - n
        seen[t] = n
        if n > 0: c = step957(c); n -= 1
    return c
def pand_b(cells, n):
    for _ in range(n): cells = step957(cells)
    return cells
check(prisonAfterNDays, pand_b, lambda: [arr(8, 0, 1), ri(0, 60)], 400)
P(957, "prisonAfterNDays", [["cells", "number[]"], ["n", "number"]], "number[]",
"""Eight prison cells in a row are each occupied (1) or empty (0). Every day the row changes at once: a cell becomes occupied if its two neighbours were both occupied or both empty the day before, and empty otherwise. The first and last cells have only one neighbour, so they are always empty after a day. Return the state after `n` days.

Constraints: cells.length = 8, cells[i] is 0 or 1, 0 ≤ n ≤ 10⁹.""", prisonAfterNDays,
 [[[0, 1, 0, 1, 1, 0, 0, 1], 7], [[1, 0, 0, 1, 0, 0, 1, 0], 1000000000], [[1, 1, 1, 1, 1, 1, 1, 1], 0], [[0, 0, 0, 0, 0, 0, 0, 0], 1], [[1, 1, 1, 1, 1, 1, 1, 1], 1]]
 + [[arr(8, 0, 1), ri(1, 20)] for _ in range(2)] + [[arr(8, 0, 1), ri(1, 10**9)] for _ in range(3)])
assert prisonAfterNDays([0, 1, 0, 1, 1, 0, 0, 1], 7) == [0, 0, 1, 1, 0, 0, 0, 0]

# ---------------- 982 Triples with Bitwise AND Equal To Zero ----------------
def countTriplets(nums):
    pc = Counter(a & b for a in nums for b in nums); t = 0
    for x in nums:
        comp = ~x & 0xFFFF; s = comp
        while True:
            t += pc.get(s, 0)
            if s == 0: break
            s = (s - 1) & comp
    return t
def ct_b(nums): return sum(1 for a in nums for b in nums for c in nums if a & b & c == 0)
check(countTriplets, ct_b, lambda: [arr(ri(1, 7), 0, 15)])
P(982, "countTriplets", [["nums", "number[]"]], "number",
"""Count the ordered index triples `(i, j, k)` (indices may repeat) such that `nums[i] & nums[j] & nums[k] == 0`, where `&` is bitwise AND.

Constraints: 1 ≤ nums.length ≤ 300, 0 ≤ nums[i] < 2¹⁶.""", countTriplets,
 [[[2, 1, 3]], [[0, 0, 0]], [[1]], [[0]], [[65535, 65535]]] + [[arr(ri(2, 20), 0, 15)] for _ in range(3)]
 + [[arr(300, 0, 2**16 - 1)], [[ri(0, 2**16 - 1) & ri(0, 2**16 - 1) for _ in range(300)]]])
assert countTriplets([2, 1, 3]) == 12 and countTriplets([0, 0, 0]) == 27

# ---------------- 1009 Complement of Base 10 Integer ----------------
def bitwiseComplement(n): return 1 if n == 0 else n ^ ((1 << n.bit_length()) - 1)
check(bitwiseComplement, lambda n: int("".join("1" if c == "0" else "0" for c in bin(n)[2:]), 2), lambda: [ri(0, 10**6)])
P(1009, "bitwiseComplement", [["n", "number"]], "number",
"""Write `n` in binary without leading zeros (zero is written `0`), flip every bit, and return the resulting number.

Constraints: 0 ≤ n ≤ 10⁹.""", bitwiseComplement,
 [[5], [7], [10], [0], [1], [10**9], [2**29]] + [[ri(0, 10**9)] for _ in range(3)])

dump(__file__)

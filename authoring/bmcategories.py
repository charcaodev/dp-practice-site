# Bit-manipulation patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in bits_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "READ": ("Reading and counting bits", "Test, shift and mask one bit at a time (n & 1, n >>= 1) to read, count or reverse the bits of a number.",
   [191, 190, 461, 476, 1009, 693, 762, 868, 1342, 1356, 2220, 2595, 2859, 3226, 401, 3950, 3011, 3173, 3688, 2980,
    3064, 3094, 405]),
 "POW": ("Powers of two and low-bit tricks", "n & (n - 1) drops the lowest set bit and n & -n isolates it, so powers of two and runs of ones are one-line checks.",
   [231, 342, 2568, 3370, 3827, 3314, 3315, 751, 1558, 2749, 2438, 2835, 3495, 3145, 4059]),
 "XOR": ("XOR to cancel pairs", "x ^ x = 0 and x ^ 0 = x, so XOR-ing everything together cancels the pairs and leaves what is unmatched.",
   [136, 268, 389, 645, 1486, 1720, 2206, 3158, 1506, 137, 260, 1734, 2425, 2683, 2997, 3595, 2527, 1835, 810,
    3199, 3215, 3513, 3514, 3702]),
 "BIN": ("Binary strings and binary arithmetic", "Treat the bits as digits: add, divide or parse with carries and shifts, or slide over a binary string keeping its value.",
   [67, 371, 29, 1018, 1404, 1680, 1016, 1461, 393, 2546, 2564, 3309, 832, 2128, 3191, 995, 3750, 4030, 3955]),
 "PREFX": ("Prefix XOR and parity masks", "Keep a running XOR, or a mask of which letters have odd counts; two equal prefixes bound a zero-XOR or balanced range.",
   [1310, 1442, 2433, 1738, 1829, 266, 1371, 1915, 1542, 1177, 2588, 1457, 2791, 3841, 3755]),
 "SET": ("Bitmasks as sets", "Store a small set (letters, flags, seats) as the bits of one integer, so union, intersection and membership are single operations.",
   [1684, 2351, 2032, 2657, 2869, 1763, 2506, 318, 187, 1386, 2135, 2306, 2157]),
 "ANDOR": ("Bitwise AND and OR over ranges and subarrays", "AND only loses bits and OR only gains them, so each changes at most 32 times along a range: track the few distinct values.",
   [201, 2317, 3674, 2419, 2401, 2411, 2871, 3095, 3097, 2680, 2505, 1521, 3171, 3209, 3108, 3644, 3878]),
 "PERBIT": ("Per-bit counting", "Bit positions are independent: count how many numbers have each bit set and add up each position's contribution.",
   [1318, 477, 2275, 2917, 1863, 2354, 2897, 3344, 3825]),
 "SUBSET": ("Subset enumeration", "Loop mask from 0 to 2^n - 1 (or over the submasks of a mask) to try every subset of a small set.",
   [78, 90, 784, 491, 320, 411, 1239, 2044, 1601, 2151, 2212, 2397, 2732, 3211, 3566, 1178, 982, 2959, 3116,
    3435, 3910, 3646]),
 "STATE": ("Bitmask states in search", "Add a mask of what has been collected or visited to the search state, then BFS or backtrack over (position, mask).",
   [864, 980, 1284, 2174, 3141, 756, 3283, 3568, 3594]),
 "CONS": ("Gray code and bit-level constructions", "Build the answer from its binary form: reflect for Gray code, follow the bits of k down a recursive structure, or fill free bits.",
   [89, 1238, 779, 3304, 3307, 1256, 2802, 3133, 672, 3677, 3766, 3990]),
 "GREEDY": ("Greedy bit by bit", "Decide bits from the highest down: keep a bit if the rest can still be completed, since one high bit beats all lower ones.",
   [861, 2429, 2939, 3849, 3022, 3858, 3806, 3821, 3681, 3630]),
 "TRIE": ("Binary trie for XOR queries", "Insert numbers into a trie by bits from the top; to maximise XOR with x, walk towards the opposite bit at each level.",
   [2932, 421, 1707, 1803, 1938, 2935, 3632, 3845]),
 "MISC": ("Bits inside bigger algorithms", "Bit tricks as one step inside binary search, tree DFS, hashing or simulation.",
   [222, 287, 957, 1930, 782, 2322, 2857, 3526, 4033, 4042, 4036]),
}

CLASSICS = {191, 190, 461, 1356, 231, 342, 1558, 136, 268, 137, 260, 389, 67, 371, 29, 1680, 1310, 1442, 1371, 1915,
            1457, 318, 187, 1684, 2306, 201, 2419, 2411, 3097, 477, 1318, 2275, 1863, 78, 90, 784, 1239, 1178,
            864, 980, 1284, 89, 779, 1238, 861, 2429, 2939, 421, 1707, 1803, 222, 287, 1930}

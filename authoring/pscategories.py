# Prefix-sum patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in prefix_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "RUN": ("Running sums", "Keep one running total as you scan: each prefix sum is the previous one plus the current item.",
   [1480, 1732, 1413, 724, 1991, 2485, 2574, 3427, 3432, 2640, 1588, 2145, 3028, 3179, 3354]),
 "PRESUF": ("Prefix and suffix arrays", "Precompute an answer for every prefix and every suffix, then combine left[i] with right[i + 1] at each split point.",
   [238, 1422, 2256, 2270, 2483, 1664, 2017, 2873, 2874, 2909, 3096, 2219, 848, 1737, 1769, 1930, 2207, 2391,
    2680, 2906, 3698, 3707, 3788, 3862, 3903, 3904]),
 "RANGE": ("Range queries in O(1)", "Store prefix sums (or prefix counts per value) once; the sum of a[l..r] is pre[r + 1] - pre[l].",
   [303, 1352, 1744, 1862, 1906, 2055, 2438, 2559, 2955, 3152, 3361, 3709, 3756, 3919]),
 "GRID": ("2-D prefix sums", "pre[i][j] holds the sum of the rectangle above and left of (i, j); any rectangle is four lookups by inclusion-exclusion.",
   [304, 1314, 1292, 1895, 2428, 3070, 3212, 2245, 1878, 3546, 3548, 1738, 2536, 2132, 363, 3933]),
 "DIFF": ("Difference arrays", "For a range update, add at the start and subtract just past the end; one prefix sum at the end applies every update.",
   [370, 1094, 1109, 2381, 1854, 1893, 2848, 1589, 798, 995, 3191, 2772, 1674, 3224, 2237, 2528, 3355, 3356, 3362, 3964]),
 "SWEEP": ("Sweep line over events", "Turn intervals into +1 / -1 events at their endpoints, sort the coordinates, and sweep while keeping a running count.",
   [253, 731, 732, 1943, 2015, 2021, 2251, 2406, 3346, 3347]),
 "HCNT": ("Prefix sums + hash map: count subarrays", "A subarray sums to k when two prefix sums differ by k: count earlier prefix sums equal to pre - k in a hash map.",
   [560, 930, 1248, 1074, 548, 1546, 1788, 2025, 2083, 2488, 2489, 2947, 2950, 3026, 3694, 3728, 3969, 3972]),
 "HMOD": ("Prefix remainders mod k", "A subarray sum is divisible by k when two prefix sums leave the same remainder: hash the remainders.",
   [523, 974, 1590, 2845, 3381, 2949, 3729, 4063, 4064]),
 "HLEN": ("Prefix sums + hash map: longest or shortest", "Store the first (or last) index of each prefix value; the distance to it gives the longest (or shortest) subarray.",
   [325, 525, 1124, 1983, 3714, 3900]),
 "MASK": ("XOR and parity-mask prefixes", "Prefix XOR, or a bitmask of letter parities: a substring is balanced when two prefixes share a mask, or differ in one bit.",
   [1310, 1442, 1829, 1177, 1371, 1915, 2588, 3755, 3632]),
 "WIN": ("Binary search & sliding window on prefix sums", "With non-negative values prefix sums only grow, so binary search or a two-pointer window finds the subarray bounds.",
   [209, 713, 1004, 1208, 1423, 1658, 2024, 528, 497, 644, 1508, 1712, 1894, 2106, 2271, 2302, 2875, 3261, 3364,
    3413, 3652, 3771, 4008, 4012, 4044]),
 "SORT": ("Sorted values & sums of distances", "Sort first; then the cost to move every value to a target splits into a prefix part and a suffix part.",
   [1685, 2389, 2602, 2615, 2121, 1838, 2171, 2448, 2587, 2731, 2971, 1703, 1889, 2234, 2819, 2838, 2968]),
 "MONO": ("Prefix sums with a monotonic stack or deque", "Pair prefix sums with a monotonic stack (how far each element is the minimum) or a deque (best earlier prefix).",
   [862, 1856, 2281, 2398, 3845]),
 "ADV": ("Advanced combinations", "Prefix sums inside a bigger technique: union-find, segment trees, sqrt decomposition, tree paths or number theory.",
   [2382, 2505, 2983, 3015, 3017, 3086, 3279, 3312, 3425, 3445, 3480, 3486, 3494, 3511, 3540, 3636, 3653, 3655,
    3656, 3719, 3721, 3737, 3739, 3748, 3864, 3888, 3985, 4011, 4013, 4033, 4042, 4051]),
}

# Well-known problems worth doing first in each level
CLASSICS = {1480, 724, 238, 303, 304, 1314, 370, 1109, 1094, 253, 732, 560, 930, 1248, 1074, 523, 974, 1590, 525,
            1310, 1371, 209, 713, 528, 1685, 2615, 862, 1856}

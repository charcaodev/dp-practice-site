# Heap / priority-queue patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in heap_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "SIM": ("Repeatedly take the largest or smallest", "Put everything in a heap, then pop the max (or min), change it, and push the result back until done.",
   [1046, 1464, 2558, 2500, 2974, 2357, 912, 2231, 2335, 3264, 3507, 4065, 1753, 1962, 2530, 2208, 3066, 1167,
    1199, 3506, 2679, 2593, 3080, 1792, 2233, 2333, 1648, 3296, 3266, 1354, 1675, 3170, 2462, 2344]),
 "TOPK": ("Top k and k-th largest", "Keep a min-heap of size k while scanning; the root is the k-th largest and the heap holds the top k.",
   [215, 703, 506, 1337, 1086, 347, 692, 451, 973, 658, 272, 1985, 2343, 2099, 2512, 2146, 1338, 2342, 2497,
    2456, 3318, 3478, 3462, 3275, 3935, 1738, 1878, 3572, 3780, 1183]),
 "MERGE": ("Merge k sorted inputs", "Push the head of each sorted list; pop the smallest and push the next item from the same list.",
   [23, 632, 1424, 2931]),
 "KPAIR": ("K smallest pairs and sums", "Start from the best combination and push its neighbours as candidates, popping the next best k times.",
   [373, 378, 786, 1439, 2386, 3691, 1057]),
 "REARR": ("Rearrange by the most frequent remaining", "Count each item, then always place the most frequent one that is allowed next, holding back the one just used.",
   [767, 358, 621, 1054, 1405, 2182, 3081, 659]),
 "SORTH": ("Sort, then sweep with a heap", "Sort by one key, sweep in that order, and keep the best choices by the other key in a heap.",
   [502, 857, 1383, 2542, 1353, 1705, 1851, 3362, 2551, 2611, 1686, 3476, 3645, 3763, 3767, 3947, 1488, 2285,
    3781]),
 "REGRET": ("Regret greedy: take now, undo the worst later", "Accept every choice as you go; when a limit is broken, pop the worst choice taken so far from the heap and undo it.",
   [1642, 2599, 3711, 630, 2813]),
 "EVT": ("Scheduling and simulation with an event heap", "Keep busy resources in a heap keyed by the time they become free, and process events in time order.",
   [253, 1094, 2406, 759, 218, 2015, 1834, 1882, 1942, 2402, 1606, 2532, 1801, 1776]),
 "TWO": ("Two heaps for a running median", "A max-heap holds the smaller half and a min-heap the larger half; rebalance so the median sits at the tops.",
   [295, 480, 1825, 3013, 3321, 2102, 3369, 3422]),
 "WIN": ("Sliding window maximum and minimum", "Keep window candidates in a heap or a monotonic deque and drop those that fall out of the window.",
   [239, 862, 1438, 1499, 2398, 2762, 683, 2454]),
 "DESIGN": ("Design with a heap", "Back a class's operations with a heap so the smallest free id or best item is always at the top.",
   [1845, 2336, 1500, 855, 2424, 1172, 355, 642, 1268, 2254]),
 "LAZY": ("Lazy deletion: heap plus hash map", "Store the true current value in a hash map; when a popped heap entry is stale, discard it and pop again.",
   [2034, 2349, 2353, 1912, 3092, 3408, 3815, 3885, 3391, 3607]),
 "DIJK": ("Dijkstra's shortest paths", "Pop the closest unfinished node from a min-heap and relax its edges; each node is settled once.",
   [743, 1514, 505, 2642, 2662, 2737, 2473, 3928, 1368, 2290, 1810, 3112, 3123, 2203, 2699, 882, 3341, 3342,
    3604, 3650, 3286, 2959, 675, 3377]),
 "MINMAX": ("Minimax paths and spanning trees", "Pop the cheapest edge or cell next (Prim's algorithm); a path's cost is its worst step, not the sum.",
   [1135, 1168, 1724, 778, 1631, 1102, 2812, 407, 2503]),
 "STATE": ("Dijkstra with extra state", "The heap holds (cost, node, extra state) such as discounts used, hops left or direction, and dist is kept per state.",
   [2093, 2714, 3594, 3970, 4003, 4046, 499, 1263, 2577]),
 "ADV": ("Heaps inside bigger techniques", "A heap supports a larger idea: binary search on the answer, linked lists, Euler paths, offline queries.",
   [420, 332, 3510, 3962, 3049, 2940]),
}

CLASSICS = {1046, 1167, 1962, 215, 347, 973, 703, 23, 632, 373, 378, 786, 767, 621, 358, 502, 857, 1383, 2542,
            1642, 630, 2599, 253, 1834, 218, 2402, 295, 480, 239, 862, 1438, 2336, 1845, 355, 2034, 2353, 3092,
            743, 1631, 1514, 1368, 1135, 778, 407, 2093, 499, 332, 2940}

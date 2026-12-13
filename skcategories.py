# Stack patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in stack_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "PAREN": ("Matching brackets", "Push each opener and pop it when its closer arrives; a mismatch or a leftover opener means the string is unbalanced.",
   [20, 921, 1021, 1614, 1249, 1541, 1963, 2116, 856, 1111, 1003, 591, 3746]),
 "ADJ": ("Cancel adjacent pairs", "Compare each new item with the stack top: if they cancel or merge, pop; otherwise push. The stack is the string that survives.",
   [1047, 1209, 844, 1544, 2390, 3174, 2696, 1910, 1717, 3561, 3834, 2197, 3703]),
 "SIM": ("Simulation and undo", "Replay the operations in order, pushing each new state and popping to undo, go back, or close the current frame.",
   [682, 1441, 946, 1598, 71, 388, 636, 1700, 2000, 2216, 4103, 3412, 3170]),
 "DESIGN": ("Design a stack", "Store extra data beside each entry (current min, counts, lazy increments) or combine stacks and queues to support the required operations.",
   [155, 716, 895, 225, 232, 1381, 1172, 1472, 2296]),
 "LIST": ("Linked lists in reverse", "Push the nodes or digits of a list so they can be read back from the end, pairing the back half with the front.",
   [143, 234, 445, 1265, 2130, 2816]),
 "TREE": ("Trees and iterators with a stack", "Replace recursion with an explicit stack of pending nodes; pause between pops to build an iterator or check a traversal order.",
   [94, 144, 145, 589, 590, 173, 1586, 341, 114, 426, 897, 1214, 272, 255, 331, 1008, 536, 654, 2764]),
 "CALC": ("Expression evaluation and calculators", "Keep a stack of operands (and operators or signs); apply an operator when precedence or a closing bracket says it is ready.",
   [150, 227, 224, 772, 770, 1006, 439, 1106, 736, 3749, 1597, 1628]),
 "NEST": ("Decoding nested strings", "On an opening bracket push the current partial result and start a fresh one; on the closer pop it and combine.",
   [394, 1190, 726, 880, 1087, 1096, 364, 385]),
 "COLL": ("Collisions and fleets", "Items moving toward each other meet the stack top first: pop whatever the new item destroys or joins, then push the survivor.",
   [735, 2211, 2751, 853, 1776, 4045]),
 "NGE": ("Next greater element", "Keep a monotonic stack of indices still waiting for an answer; each new value pops and answers every smaller one on top.",
   [496, 503, 739, 1019, 1475, 901, 1762, 2487, 1944, 2454, 2282, 456, 2345, 1996, 3221, 3676, 3542]),
 "GREEDY": ("Smallest number by removing digits", "Scan left to right and pop a larger top while you still may delete it, so smaller values move to the front.",
   [402, 316, 1081, 1673, 2375, 484, 2434, 321, 2030, 3816]),
 "RAMP": ("Widest ramp", "Build a decreasing stack of candidate left ends, then scan from the right and pop every left end that still works.",
   [962, 1124, 2863]),
 "SORTED": ("Sorted boundaries and chunks", "Track prefix maxima with a stack (or both ends) to find where order breaks and which blocks can be sorted on their own.",
   [581, 769, 768, 1574, 1966, 3555, 3523]),
 "SPAN": ("Largest rectangle and spans", "Find for each element the nearest smaller (or larger) on both sides; the span between them is where it is the minimum.",
   [84, 1793, 1856, 2334, 1950, 2832, 2865, 2866]),
 "CONTRIB": ("Sum of subarray minimums", "Count how many subarrays have each element as their min or max from its two boundaries, and add its contribution.",
   [2104, 1063, 2281, 3113, 2818, 3430, 3878]),
 "ADV": ("Advanced combinations", "A stack inside a bigger technique: binary search, offline queries, heaps, greedy scheduling or reverse simulation.",
   [2589, 2736, 2813, 2940, 3359, 3420, 2524, 936, 4054, 4055]),
}

# Well-known problems worth doing first in each level
CLASSICS = {20, 1249, 921, 856, 1047, 1209, 844, 2390, 682, 71, 946, 636, 155, 232, 225, 895, 234, 445, 143,
            94, 144, 173, 341, 150, 227, 224, 394, 726, 1190, 735, 853, 496, 503, 739, 901, 456, 402, 316, 1673,
            962, 1124, 581, 769, 768, 84, 1856, 1793, 2104, 2281, 1063, 2940, 2736}

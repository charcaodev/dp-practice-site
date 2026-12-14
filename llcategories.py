# Linked-list patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in linked_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "TRAV": ("Traversal and dummy-head edits", "Walk the list with one pointer, and put a dummy node before the head so deleting or inserting at the front is no special case.",
   [83, 203, 237, 1474, 3217, 2807, 2181, 3263, 3294, 2326, 3062, 1669, 82, 708, 382, 2058]),
 "REV": ("Reversal: whole list, sublist, k-group", "Keep prev, cur and next pointers and flip one link at a time; for a sublist or a group, reverse the piece and reconnect both ends.",
   [206, 92, 24, 25, 2074, 1265]),
 "FAST": ("Fast and slow pointers", "Move one pointer two steps and another one step (or start one n steps ahead) to find the middle, a cycle, or the n-th node from the end in one pass.",
   [876, 141, 142, 19, 160, 2095, 1721, 61, 234, 2130]),
 "MERGE": ("Merging and sorting lists", "Merge two sorted lists by repeatedly linking the smaller head; k lists use a heap, and merge sort sorts a list in O(n log n).",
   [21, 23, 147, 148, 2046]),
 "SPLIT": ("Splitting, reordering and partitioning", "Cut the list into separate chains (by position, value or size) with their own tails, then stitch the chains back together.",
   [86, 328, 143, 725, 2674]),
 "MATH": ("Arithmetic on digit lists", "Treat each node as a digit and walk the lists together with a carry; reverse the lists or use a stack when the most significant digit comes first.",
   [2, 445, 369, 2816, 1290, 1634]),
 "HELPERS": ("Lists with stacks, hash maps and heaps", "Pair the list with a helper structure: a monotonic stack for next-greater values, a hash map of prefix sums or counts, or a heap over live nodes.",
   [1019, 2487, 1171, 817, 1836, 3063, 3507, 3510]),
 "PTR": ("Extra pointers and lists from trees", "Nodes carry more than one link (random, child, left/right): map old nodes to new ones or rewire the extra pointers while you traverse.",
   [138, 430, 426, 114, 116, 117, 109, 1367]),
 "DESIGN": ("Design with linked lists", "Build a data structure on nodes: a doubly linked list plus a hash map gives O(1) moves and removals, as in an LRU cache.",
   [707, 705, 706, 622, 641, 1472, 1670, 1756, 379, 355, 1797, 146, 460, 432, 716, 2296, 1206]),
}

# Well-known problems worth doing first in each level
CLASSICS = {83, 203, 82, 237, 206, 92, 25, 24, 876, 141, 142, 19, 160, 21, 23, 148, 86, 328, 143,
            2, 445, 1019, 1171, 138, 430, 114, 116, 707, 146, 460, 622}

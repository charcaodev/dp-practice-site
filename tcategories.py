# Tree patterns: code -> (name, idea, [problem ids]); every id in tree_problems.txt appears exactly once.
# Left out: 3515, 3526, 3841 (they need a segment tree / Fenwick tree / balanced BST, out of interview scope).

EXTRA = []

CATS = {
 "TRAV": ("Traversal basics", "Preorder, inorder and postorder, recursive and with a stack; N-ary trees and children lists built from parent arrays.",
   [94, 144, 145, 582, 589, 590, 690, 965, 1469, 1506, 2236]),
 "LEVEL": ("BFS level order & views", "Process the tree one level at a time with a queue: per-level sums, zigzags, right side views, vertical order.",
   [102, 103, 107, 116, 117, 199, 314, 429, 513, 515, 545, 637, 655, 958, 987, 993, 1161, 1302, 1602, 1609, 2415, 2471, 2583,
    2641, 3157, 3831, 3902]),
 "TOP": ("Top-down DFS: root-to-node paths", "Pass state down from parent to child (running sum, path so far, max on the path) and check it at leaves.",
   [112, 113, 129, 257, 298, 404, 666, 988, 1022, 1026, 1315, 1367, 1376, 1430, 1448, 1457, 1766, 3331, 3425, 3486,
    3715, 3879]),
 "POST": ("Postorder: subtree aggregates", "Each call returns a fact about its subtree (height, size, sum, min/max) and the parent combines its children.",
   [104, 110, 111, 250, 366, 508, 559, 563, 671, 1120, 1273, 1973, 2265, 2331, 2689, 2773, 2792, 2973, 3004, 3249, 3319, 3965, 3967,
    3997, 4015]),
 "DIAM": ("Paths through a node (diameter-style)", "Return the best downward path; at each node join the two best child paths to update a global answer.",
   [124, 543, 549, 687, 1245, 1522, 1617, 2246, 3203, 3313, 3787]),
 "DP": ("DP on trees", "Several states per node (take / skip, covered / not covered, parity) combined bottom-up.",
   [337, 968, 1372, 1916, 2005, 2313, 2378, 2646, 2920, 2925, 3068, 3367, 3544, 3562, 3575, 3593, 3812, 3939, 3949, 4100, 4108]),
 "REROOT": ("Rerooting", "Compute the answer for one root, then move the root across each edge in O(1) to get every node's answer.",
   [834, 2538, 2581, 3241, 3772]),
 "CUT": ("Edge cuts & per-edge contribution", "Removing an edge splits the tree into a subtree and the rest; count what crosses each edge using subtree sizes or sums.",
   [663, 979, 1145, 1339, 1443, 2049, 2322, 2440, 2477, 2872, 3786, 4018]),
 "PATHS": ("Counting paths & pairs", "Count paths between any two nodes: prefix sums or bitmasks along the root path, or merge child results at each node.",
   [437, 1530, 2421, 2791, 2867, 3067]),
 "LCA": ("Lowest common ancestor & ancestors", "Find where two paths meet: recursive LCA, parent pointers, or binary lifting for many queries.",
   [235, 236, 865, 1123, 1257, 1483, 1644, 1650, 1676, 1740, 2096, 2277, 2846, 3553, 3559, 3585, 3973]),
 "GRAPH": ("Tree as a graph", "Add parent links or an adjacency list, then BFS outward from any node (distance k, infection spread, leaf peeling).",
   [742, 863, 1377, 2368, 2385, 2467, 2603, 3372, 3373, 3558, 3820]),
 "BST": ("Binary search trees", "Use the ordering: inorder is sorted, search / insert / delete by comparing, and carry (low, high) bounds to validate.",
   [98, 99, 173, 230, 255, 270, 272, 285, 333, 426, 450, 501, 510, 530, 538, 653, 669, 700, 701, 776, 783, 897, 938, 1038, 1214,
    1305, 1373, 1382, 1902, 2476]),
 "BUILD": ("Construction", "Build a tree from traversals, sorted arrays, strings or parent-child descriptions, usually by divide and conquer or a stack.",
   [95, 96, 105, 106, 108, 109, 427, 536, 558, 654, 889, 894, 998, 1008, 1028, 1361, 1569, 1597, 1719, 1932, 2196]),
 "MOD": ("Modify & prune", "Change the tree in place: invert, flatten, merge, delete nodes, re-root, prune subtrees that fail a test.",
   [114, 156, 226, 617, 623, 814, 1080, 1110, 1325, 1516, 1660, 1666]),
 "CMP": ("Compare, clone & hash subtrees", "Walk two trees in step, or give each subtree a canonical signature to find equal or duplicate subtrees.",
   [100, 101, 572, 652, 872, 951, 971, 1379, 1485, 1490, 1612]),
 "SER": ("Serialize & encode", "Turn a tree into a string or sequence and back; check whether a sequence can be a valid traversal.",
   [297, 331, 428, 431, 449, 606, 2764]),
 "IDX": ("Indexed & complete trees", "Number nodes like a heap (children 2i and 2i+1) to measure widths, find paths by arithmetic or count nodes fast.",
   [222, 662, 1104, 1261, 2445, 2509, 2673]),
 "EULER": ("Euler tour & small-to-large merging", "Flatten subtrees into ranges with entry/exit times, or merge child sets largest-first, to answer per-subtree queries.",
   [1519, 2003, 2458, 2479, 3327, 3590]),
 "DESIGN": ("Design & iterators", "A class over a tree: iterators with a stack, an inserter, inheritance order, locking, k-th ancestor queries.",
   [341, 703, 919, 1586, 1600, 1628, 1993]),
}

# Well-known problems worth doing first in each pattern
CLASSICS = {94, 144, 145, 102, 103, 199, 112, 113, 129, 1448, 104, 110, 124, 543, 337, 968, 834, 979, 437, 236, 235, 863, 98, 230,
            450, 105, 106, 108, 114, 226, 100, 101, 572, 297, 222, 662, 173}

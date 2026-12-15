"""Learning roadmaps: for each topic, the patterns in the order to learn them.

ROADMAPS[topic] = list of stages; a stage is (title, blurb, steps); a step is (category key, why now, [builds-on keys]).
Every category of a topic appears exactly once. build.py turns these into <topic>-roadmap.html.
"""

ROADMAPS = {
"dp": [
    ("Foundations", "Learn to name a state and write its recurrence. Everything later is this idea with a bigger state.", [
        ("L", "The smallest possible state: one index, built from a couple of earlier answers. Get comfortable going from recursion to memo to a table here.", []),
        ("K", "The first state that means \"best answer ending exactly at i\", which comes back in LIS, strings and stocks.", ["L"]),
        ("G", "The same recurrence with two indices. You learn to fill a table in the right order and squeeze it to one row.", ["L"]),
    ]),
    ("Classic families", "The named problems interviewers expect you to recognise on sight.", [
        ("KS", "Take or skip each item under a budget. The loop order (items outside, capacity inside, backwards) is the lesson.", ["L", "G"]),
        ("UK", "Knapsack where items can be reused: flip the capacity loop to go forwards and count or minimise ways.", ["KS"]),
        ("LIS", "\"Ending at i\" again, but now looking back over every earlier j. Then the O(n log n) version with binary search.", ["K"]),
        ("TS", "dp[i][j] over prefixes of two strings: LCS and edit distance are the templates for this whole family.", ["G"]),
        ("PAL", "dp[i][j] over one string's substrings, filled by length. A bridge from two-string DP to interval DP.", ["TS"]),
    ]),
    ("Shaping the state", "Problems where the hard part is choosing what the state should remember.", [
        ("STK", "Hold or not hold: a tiny state machine with a clear story. Six variants of one problem show how limits add states.", ["L"]),
        ("SM", "Generalises stocks: a few states per step (colour, last choice, mode) with transitions between them.", ["STK"]),
        ("PART", "dp[i] = best way to cut the prefix into valid pieces. Word break is the template.", ["L", "PAL"]),
        ("STR", "Decoding, parentheses and counting over a single string, mixing partition and state-machine ideas.", ["PART", "SM"]),
        ("INT", "dp[l][r] by choosing the split or the last action inside the range. Hardest of the classic families; burst balloons is the key example.", ["PAL"]),
    ]),
    ("Advanced states", "Bigger or stranger state spaces. Tackle these once the classics feel routine.", [
        ("BM", "When n is about 20, the set of used items fits in an integer. The state is (mask, last).", ["KS", "SM"]),
        ("DIG", "Count numbers up to N digit by digit with a tight flag. A fixed template that unlocks a whole class of counting problems.", ["SM"]),
        ("TREE", "Post-order: combine the children's answers, with a take or skip state per node.", ["SM"]),
        ("GAME", "Both players play optimally: memoise the score difference or a win/lose flag.", ["INT"]),
        ("CNT", "Count arrangements mod 1e9+7. The same recurrences, but with sums instead of maxima and care with overcounting.", ["KS", "SM"]),
        ("PROB", "Store a probability or an expected value instead of a count.", ["CNT"]),
    ]),
    ("Mixed techniques", "DP combined with sorting, graphs or maths. Use these as review once the rest is solid.", [
        ("SCHED", "Sort by time, then dp with a binary search for the previous compatible job.", ["LIS", "KS"]),
        ("GRAPH", "DP along a DAG, or shortest paths with an extra dimension in the state.", ["G", "BM"]),
        ("MATH", "DP over integers: ugly numbers, egg drop, divisibility.", ["L"]),
        ("PRE", "Tagged DP but solved with left and right passes, stacks or greedy. Good practice in spotting when DP isn't needed.", ["K"]),
    ]),
],
"graph": [
    ("Explore", "Represent a graph and walk it. Every later pattern starts from a DFS or BFS.", [
        ("DEG", "Warm-up: many easy graph problems need only in- and out-degrees, no traversal at all.", []),
        ("TRAV", "Build an adjacency list, then DFS and BFS with a visited set: who can reach whom.", ["DEG"]),
        ("FLOOD", "The same traversal on a grid: each cell is a node and its four neighbours are its edges.", ["TRAV"]),
        ("BIP", "Traversal with a colour per node; an edge between two same-coloured nodes breaks bipartiteness.", ["TRAV"]),
    ]),
    ("Shortest paths", "From unweighted BFS up to Dijkstra with a richer state.", [
        ("BFS", "BFS finds shortest paths when every edge costs 1. Learn multi-source BFS and BFS over (node, extra state).", ["TRAV", "FLOOD"]),
        ("ZB", "Edges cost 0 or 1: a deque replaces the heap. A small step between BFS and Dijkstra.", ["BFS"]),
        ("DIJK", "Non-negative weights: pop the closest node from a heap. The most common pattern on this page.", ["BFS"]),
        ("HOP", "When the number of edges is limited, relax round by round (Bellman-Ford) instead.", ["DIJK"]),
        ("FLOYD", "All pairs at once when n is small: three nested loops.", ["DIJK"]),
    ]),
    ("Structure", "Order, connect and decompose a graph.", [
        ("TOPO", "Order a DAG with Kahn's algorithm, detect cycles, and run DP along the order. Course schedule is the template.", ["TRAV"]),
        ("UF", "Merge components as edges arrive; answers connectivity faster than re-running a traversal.", ["TRAV"]),
        ("MST", "Kruskal is sort the edges plus Union-Find, so it comes right after it.", ["UF"]),
        ("CYC", "Every node has one outgoing edge: walk it, colour it, find the cycle and the tails leading into it.", ["TOPO"]),
        ("TREE", "Undirected trees as graphs: diameter with two BFS passes, centres by peeling leaves, rerooting.", ["BFS", "TOPO"]),
    ]),
    ("Advanced", "Rarer algorithms and implicit graphs.", [
        ("IMPL", "The graph is hidden in the problem: ratios, word rules or positions become nodes and edges.", ["BFS", "DIJK"]),
        ("BMS", "Small n: search over (visited set, position) with BFS, Dijkstra or DP.", ["BFS"]),
        ("EUL", "Use every edge exactly once: check degrees, then Hierholzer's algorithm.", ["DEG", "TRAV"]),
        ("SCC", "Tarjan low-link values find bridges, articulation points and strongly connected components.", ["TRAV"]),
        ("GAME", "Solve game states backwards from the terminal positions (retrograde analysis).", ["TOPO", "BFS"]),
        ("MATCH", "Bipartite matching with augmenting paths.", ["BIP"]),
    ]),
],
"tree": [
    ("Walk the tree", "Recursion on a tree: what each call receives from its parent and what it returns.", [
        ("TRAV", "Preorder, inorder and postorder, recursively and with an explicit stack.", []),
        ("LEVEL", "A queue processes one level at a time: level sums, zigzags, right-side views.", ["TRAV"]),
        ("TOP", "Pass state down from parent to child (running sum, path so far) and check at the leaves.", ["TRAV"]),
        ("POST", "Each call returns a fact about its subtree (height, size, sum) and the parent combines them.", ["TRAV"]),
    ]),
    ("Use the shape", "Search trees, building trees and comparing them.", [
        ("BST", "Inorder of a BST is sorted; search, insert and delete by comparing, and pass (low, high) bounds down.", ["TRAV", "TOP"]),
        ("DESIGN", "Classes over a tree, such as the BST iterator: an inorder traversal paused on a stack.", ["TRAV", "BST"]),
        ("CMP", "Walk two trees in step, or give each subtree a signature to find duplicates.", ["POST"]),
        ("MOD", "Change the tree in place: invert, flatten, delete nodes, prune.", ["POST"]),
        ("BUILD", "Rebuild a tree from traversals or a sorted array, usually by recursing on index ranges.", ["TRAV", "BST"]),
        ("SER", "Turn a tree into a string and back, and check whether a sequence can be a valid tree.", ["BUILD"]),
        ("IDX", "Number nodes like a heap (children 2i and 2i+1) to measure widths and find paths with arithmetic.", ["LEVEL"]),
    ]),
    ("Combine subtrees", "Answers that join information from both children.", [
        ("DIAM", "Return the best downward path, and at each node join the two best child paths into a global answer.", ["POST"]),
        ("DP", "Several states per node (take or skip, covered or not) combined bottom-up.", ["POST", "DIAM"]),
        ("LCA", "Where two root paths meet: recursive LCA, parent pointers, then binary lifting for many queries.", ["POST", "TOP"]),
        ("GRAPH", "Add parent links so you can BFS outward from any node: distance k, infection spread.", ["LEVEL", "LCA"]),
    ]),
    ("Whole-tree techniques", "Contest-style ideas that look at every edge or every possible root.", [
        ("CUT", "Removing an edge splits off one subtree; count what crosses each edge using subtree sizes.", ["POST"]),
        ("PATHS", "Count paths between any two nodes with prefix sums or bitmasks along the root path.", ["TOP", "LCA"]),
        ("REROOT", "Compute the answer for one root, then move the root across each edge in O(1).", ["DP", "CUT"]),
        ("EULER", "Flatten subtrees into ranges with entry and exit times, or merge child sets largest-first.", ["CUT"]),
    ]),
],
"backtracking": [
    ("Choose items", "The three core shapes. Each one is a small change to the same recursive function.", [
        ("SUB", "For each item, take it or skip it. The simplest search tree, and the one the others are built from.", []),
        ("COMB", "Recurse from a start index so order doesn't matter; reuse an item by recursing from i, not i + 1.", ["SUB"]),
        ("PERM", "Order matters: a used[] array, trying every unused item at each position and skipping equal neighbours.", ["SUB"]),
    ]),
    ("Build under a rule", "Grow a string or sequence and prune as soon as a prefix breaks the rule.", [
        ("GEN", "Build the answer one character at a time under a rule, like balanced parentheses.", ["COMB"]),
        ("PART", "Pick where the next piece ends; if the piece is valid, recurse on the rest of the string.", ["COMB"]),
        ("EXPR", "Between items, try each operator, carrying the running value and the last term.", ["PART"]),
    ]),
    ("Search with constraints", "Larger searches where pruning decides whether the solution is fast enough.", [
        ("PATH", "DFS that marks a cell as visited, recurses, then unmarks it so other paths can use it.", ["PERM"]),
        ("PUZ", "Place one piece at a time, check conflicts, recurse, undo: N-Queens and Sudoku.", ["PERM", "GEN"]),
        ("BUCK", "Give each item to one of k groups; sort large items first and skip equal buckets to prune.", ["COMB", "PUZ"]),
    ]),
],
"prefix": [
    ("Basics", "One running total, and what it gives you.", [
        ("RUN", "Each prefix sum is the previous one plus the current item. Everything else builds on this.", []),
        ("PRESUF", "Precompute an answer for every prefix and every suffix, then combine them at each split point.", ["RUN"]),
        ("RANGE", "Store prefix sums once and any range sum is a subtraction: pre[r + 1] - pre[l].", ["RUN"]),
    ]),
    ("More dimensions and updates", "The same idea on grids, in reverse for updates, and over events.", [
        ("GRID", "Prefix sums in two dimensions: any rectangle is four lookups.", ["RANGE"]),
        ("DIFF", "The reverse of a prefix sum: mark the edges of each range update, then one prefix sum applies them all.", ["RANGE"]),
        ("SWEEP", "Intervals become +1 and -1 events; sort them and sweep, keeping a running count.", ["DIFF"]),
    ]),
    ("Prefix sums with a hash map", "Count or measure subarrays by looking up an earlier prefix in a hash map.", [
        ("HCNT", "A subarray sums to k when two prefix sums differ by k: count earlier prefixes equal to pre - k.", ["RANGE"]),
        ("HMOD", "Divisible by k means two prefixes share a remainder. Hash remainders instead of sums.", ["HCNT"]),
        ("HLEN", "For a fixed sum, keep the earliest index of each prefix for the longest range, or its latest index for the shortest.", ["HCNT"]),
        ("MASK", "Prefix XOR, or a bitmask of letter parities, hashed the same way.", ["HCNT", "HLEN"]),
    ]),
    ("Prefix sums inside other techniques", "Prefix sums as one step in a bigger algorithm.", [
        ("WIN", "With non-negative values prefix sums only grow, so binary search or a sliding window finds the boundary.", ["RANGE"]),
        ("SORT", "Sort first, then the cost of moving everything to a target splits into a prefix part and a suffix part.", ["PRESUF", "WIN"]),
        ("MONO", "Pair prefix sums with a monotonic stack or deque.", ["WIN"]),
        ("ADV", "Prefix sums alongside union-find, segment trees or tree traversals. Save these for last.", ["MONO", "HCNT"]),
    ]),
],
}

# The newer topics keep their roadmap next to their categories.
import importlib as _il
for _k in ("window", "bsearch", "stack", "heap", "linked", "trie", "bits", "greedy"):
    ROADMAPS[_k] = _il.import_module(f"roadmap_{_k}").ROADMAP

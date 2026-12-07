# Backtracking patterns: code -> (name, idea, [problem ids]); every id in backtracking_problems.txt appears exactly once.
# Three choices recur inside Subsets, Combinations and Permutations rather than being patterns of their own:
# reuse an item or not (recurse from i, or from i + 1), skip duplicates (sort, then skip nums[i] == nums[i-1] at the
# same depth), and fixed size k or any size.

EXTRA = []

CATS = {
 "SUB": ("Subsets (include / exclude)", "For each item, take it or skip it; record every node of the search or only the full-length leaves.",
   [78, 90, 491, 784, 1863, 2044, 2597, 320, 401, 411, 1239, 1255, 2002, 2212, 2397, 2151, 1601, 2708, 1774, 3955]),
 "COMB": ("Combinations & combination sum", "Choose from a start index so order doesn't matter: recurse from i to allow reuse, from i + 1 to use each item once; sort and skip equal neighbours to avoid duplicate answers.",
   [77, 39, 40, 216, 254, 1286, 3669, 2178, 357]),
 "PERM": ("Permutations", "A used[] array: at each position try every unused item; sort and skip equal unused neighbours to avoid duplicate orders.",
   [46, 47, 3437, 267, 526, 996, 1079, 1718, 2992, 949, 681, 2048]),
 "PART": ("Partition a string", "Pick where the next piece ends; if the piece is valid, recurse on the rest of the string.",
   [131, 93, 306, 842, 1593, 1849, 140, 816, 2698, 2767, 1258, 291]),
 "EXPR": ("Expressions & operators", "Between items, try each operator or sign, carrying the running value (and the last term, for precedence).",
   [282, 494, 679, 301, 1307]),
 "GEN": ("Generate valid sequences", "Build the answer one character or digit at a time under a rule, pruning as soon as the prefix can't lead to a valid answer.",
   [17, 22, 89, 1238, 967, 1215, 1415, 3211, 1980, 2375, 1087, 1096, 1088, 3646, 3348, 2014, 95]),
 "PUZ": ("Constraint puzzles", "Place one piece at a time, check row, column, diagonal or box conflicts, recurse, then undo.",
   [37, 51, 52, 1240, 2664, 2056, 425, 3799, 756]),
 "PATH": ("Path search in grids & graphs", "DFS that marks a cell or node as visited, recurses into neighbours, then unmarks it so other paths can use it.",
   [79, 212, 980, 1219, 797, 2065, 113, 257, 988, 126, 489, 351, 773, 294]),
 "BUCK": ("Distribute into buckets", "Give each item to one of k groups or workers; prune by sorting large items first, skipping equal buckets, and cutting branches worse than the best so far.",
   [473, 698, 1723, 2305, 1986, 465, 1655, 1066, 1947, 2850, 1799, 638, 691, 3376, 2152, 1467]),
}

# Well-known problems worth doing first in each pattern
CLASSICS = {78, 90, 491, 784, 1239, 77, 39, 40, 216, 46, 47, 526, 1079, 131, 93, 140, 306, 842, 282, 494, 679, 301,
            17, 22, 89, 967, 1415, 51, 52, 37, 425, 79, 212, 980, 1219, 797, 698, 473, 1723, 2305}

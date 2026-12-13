ROADMAP = [
    ("Pointers on one sequence", "Two indices walking one array or string, from the ends or in the same direction.", [
        ("PAL", "The simplest two-pointer move: one index at each end, stepping toward the middle.", []),
        ("INPL", "Both pointers now move the same way at different speeds, which lets you edit an array in place.", ["PAL"]),
        ("RUNS", "A second pointer that jumps to the end of a group is the same read-pointer idea, applied to runs.", ["INPL"]),
    ]),
    ("Sorted input and several sequences", "Sorted order tells you which pointer to move.", [
        ("OPP", "Once the array is sorted, comparing a pair with the target tells you which end to move.", ["PAL"]),
        ("MERGE", "With two sorted sequences, keep one pointer in each and always advance the one that is behind.", ["INPL"]),
        ("PART", "Several write pointers at once: each one marks the edge of a region in the array.", ["INPL", "OPP"]),
        ("FAST", "Same-direction pointers on linked lists, where you cannot index and speed differences reveal the structure.", ["INPL"]),
    ]),
    ("Sort first, then scan", "Sorting turns a search over pairs or tuples into a linear scan.", [
        ("GREEDY", "Sort, then pair items from the ends or sweep sorted intervals; the scan is easy, the proof is the new part.", ["OPP", "MERGE"]),
        ("KSUM", "3Sum and its relatives: fix one element and run the pair-sum scan on the rest.", ["OPP"]),
        ("PERM", "A right-to-left scan plus a reversal, the same moves as the first stage used to build the next ordering.", ["PAL"]),
    ]),
    ("Sliding windows", "A contiguous range whose two ends both move forward.", [
        ("FIX", "The window has a set length, so each step adds one item and removes one. Start here before windows that change size.", ["INPL"]),
        ("VAR", "Now the left end moves only when the window breaks the rule, usually tracked with a count map.", ["FIX"]),
        ("MINW", "The mirror image: shrink while the window still satisfies the rule to find the shortest one.", ["VAR"]),
        ("ATMOST", "Count windows instead of measuring them, and turn exactly k into two at-most counts.", ["VAR"]),
    ]),
    ("Extra structure and combined methods", "When a count map is not enough, or the scan is one step of a bigger method.", [
        ("MONOQ", "Max, min or median of a window needs a deque, heaps or a sorted set alongside the two pointers.", ["VAR", "FIX"]),
        ("STRM", "Matching a pattern is a window of fixed length moving along the text; hashing or KMP makes each step cheap.", ["FIX", "MERGE"]),
        ("BSRCH", "Binary search picks a candidate answer and a two-pointer scan checks it, so both parts must already be familiar.", ["OPP", "VAR"]),
        ("ADV", "Two pointers as one step in a bigger algorithm. Save these for last.", ["MONOQ", "ATMOST", "BSRCH"]),
    ]),
]

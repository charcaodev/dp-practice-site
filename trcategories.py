# Trie patterns, ordered as levels from basic to advanced: code -> (name, idea, [problem ids]).
# Every id in trie_problems.txt appears exactly once. Problems LeetCode also tags Dynamic Programming are left out:
# they live on the DP page. build.py numbers the patterns as levels and lists each level Easy -> Medium -> Hard.

EXTRA = []

CATS = {
 "BASIC": ("Build a trie and look up prefixes", "Insert each word one character at a time into nested child maps and mark word ends; a lookup walks the same path and stops at the first missing child.",
   [14, 208, 648, 720, 1858, 3043, 3491]),
 "PATH": ("Path tries for file systems", "Split each path on '/' and store the folder names as trie levels, so creating, listing or pruning a folder is a walk down that path.",
   [1166, 1233, 588, 1948]),
 "COUNT": ("Prefix counts and autocomplete", "Store a counter (or sum, or best candidates) on every node passed during insert, so one walk to the end of a prefix answers how many or which words start with it.",
   [1804, 677, 2416, 1268, 642, 692, 527, 3485]),
 "WILD": ("Wildcard and fuzzy search with DFS", "When a query character can match several letters, branch into every matching child with DFS, carrying how many wildcards or edits are still allowed.",
   [211, 676, 1023, 2452, 2227]),
 "MATCH": ("Matching dictionary words inside a text", "Start a trie walk at each position of the text and follow it as far as it goes, recording every word end you pass on the way.",
   [1065, 616, 758, 3758, 3597]),
 "LEX": ("Lexicographic order on a number trie", "Numbers form an implicit 10-ary trie; a preorder walk lists them in dictionary order, and counting the nodes under a prefix lets you skip whole subtrees.",
   [386, 440]),
 "SUF": ("Suffix tries and reversed words", "Insert words reversed, or insert every suffix (or substring) of a string, so suffix questions and distinct-substring counts become prefix walks.",
   [820, 745, 1032, 3093, 3042, 3045, 336, 1698, 1316, 2261, 3076]),
 "SEARCH": ("Trie-guided backtracking", "Run a backtracking search (over a grid, a square, or letter sets) while walking the trie in step, and cut off any branch whose prefix is not in the trie.",
   [212, 425, 1178]),
 "XOR": ("Binary tries for maximum XOR", "Insert numbers bit by bit from the highest bit; to maximise XOR with x, greedily take the child with the opposite bit at each level, and keep counts to handle ranges and removals.",
   [421, 2932, 1707, 1803, 1938, 2479, 2935, 3632, 3845]),
}

CLASSICS = {14, 208, 648, 720, 1166, 1233, 588, 1268, 677, 642, 1804, 211, 676, 1065, 616, 386, 440,
            820, 745, 1032, 336, 212, 425, 421, 1707, 1803}

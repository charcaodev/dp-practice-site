ROADMAP = [
    ("Basics", "Build a trie and walk it.", [
        ("BASIC", "Inserting words into nested child maps and walking a prefix is the base every other trie problem uses.", []),
        ("PATH", "The same trie with folder names instead of letters. It shows that a node's key can be any token.", ["BASIC"]),
        ("COUNT", "Store a count or a best answer on each node during insert, so a single walk answers questions about all words under a prefix.", ["BASIC"]),
    ]),
    ("Searching the trie", "Walk the trie in more than one way at a time.", [
        ("WILD", "A wildcard lets one character match many children, so the walk becomes a DFS. This is the first time you branch inside the trie.", ["BASIC"]),
        ("MATCH", "Start a walk at every position of a text to find all dictionary words inside it.", ["BASIC"]),
        ("LEX", "Numbers as an implicit trie: preorder gives dictionary order, and counting a subtree lets you skip it.", ["COUNT"]),
    ]),
    ("Advanced tries", "Tries built from suffixes or bits, or combined with backtracking.", [
        ("SUF", "Insert reversed words or every suffix, so suffix and substring questions turn into the prefix walks you already know.", ["MATCH", "COUNT"]),
        ("SEARCH", "Backtracking over a grid or a square while walking the trie in step, pruning dead prefixes. Word Search II is the key example.", ["WILD"]),
        ("XOR", "A trie over bits instead of letters: go to the opposite bit at each level to maximise XOR. Save these for last.", ["COUNT"]),
    ]),
]

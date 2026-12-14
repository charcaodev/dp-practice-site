ROADMAP = [
    ("First greedy moves", "Make the best local choice, usually after sorting, and learn to argue it is safe.", [
        ("ONE", "The simplest greedy: one scan, one obvious choice per step. Practise saying why the choice never hurts later.", []),
        ("SORT", "Most greedy problems start by sorting. Once sorted, taking the best item first is often the whole solution.", ["ONE"]),
        ("PAIR", "Sorting plus two pointers lets you match items from two lists or from both ends of one list.", ["SORT"]),
        ("COUNT", "Here the order of items does not matter, only how often each appears. The most frequent value usually decides the answer.", ["SORT"]),
    ]),
    ("Order and reach", "Choices that depend on where things start and end, or on what you have built so far.", [
        ("INTV", "Interval problems are sorting with a twist: sort by end time and keep what finishes earliest.", ["SORT"]),
        ("PREF", "Keep a running total or furthest reach as you scan. Gas station and jump-style problems follow this shape.", ["ONE"]),
        ("DIGIT", "Build the answer from the most significant position down, making each digit as good as it can be.", ["ONE", "COUNT"]),
        ("STACK", "Builds on digit-by-digit greedy: a stack lets you take back an earlier, worse choice when a better one arrives.", ["DIGIT"]),
    ]),
    ("Proving the choice", "Patterns where the greedy rule comes from a balance, a swap count or an exchange argument.", [
        ("BAL", "A running balance, like in prefix problems, now applied to parentheses and paired characters.", ["PREF"]),
        ("SWAP", "Count how many items must cross each other. This often pairs a counting argument with a running balance.", ["COUNT", "BAL"]),
        ("HEAP", "When the best choice changes as you go, a heap keeps it ready. Many problems also let you undo an earlier pick.", ["SORT", "INTV"]),
        ("EXCH", "Learn to find the sort order itself by comparing two neighbours. This is the main proof tool for greedy.", ["SORT", "PAIR"]),
    ]),
    ("Math and construction", "Greedy ideas that rest on arithmetic, bits or building an answer from scratch.", [
        ("MATH", "Replace simulation with a formula or a parity argument, often by working backwards from the target.", ["ONE", "COUNT"]),
        ("CONS", "Build a valid array or order step by step. Uses the counting and math ideas from earlier steps.", ["COUNT", "MATH"]),
        ("BIT", "Digit-by-digit greedy in base 2: a higher bit beats all lower bits together.", ["DIGIT", "MATH"]),
        ("GAME", "Two players or a step-by-step process. Find each side's obvious move and check it with a short simulation.", ["EXCH", "COUNT"]),
    ]),
    ("Greedy inside bigger techniques", "Greedy used as one part of a harder solution.", [
        ("BSA", "Guess the answer and verify it with a greedy pass. Needs the simple greedy checks from earlier stages.", ["SORT", "PREF", "HEAP"]),
        ("ADV", "The greedy rule is simple but needs a Fenwick tree, ordered set or union-find to run fast enough. Do these last.", ["HEAP", "SWAP"]),
    ]),
]

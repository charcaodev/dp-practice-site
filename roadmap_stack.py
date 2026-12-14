ROADMAP = [
    ("Stack basics", "Push, pop and peek on strings and simple operation logs.", [
        ("PAREN", "Matching brackets is the smallest problem where the most recent open item is the one that matters.", []),
        ("ADJ", "The same push-or-pop check, now with any pair that cancels instead of brackets.", ["PAREN"]),
        ("SIM", "Use the stack as a history of states that you can undo, step back through, or close.", ["ADJ"]),
    ]),
    ("Stacks as a tool", "Build stacks with extra features and use them where recursion would go.", [
        ("DESIGN", "Once push and pop feel natural, add what each entry must remember to answer extra queries fast.", ["SIM"]),
        ("LIST", "A stack reads a list back to front. A short step before replacing recursion on trees.", ["SIM"]),
        ("TREE", "An explicit stack replaces the call stack, which also lets you pause a traversal as an iterator.", ["LIST"]),
    ]),
    ("Parsing", "Read nested and operator-heavy strings with one or two stacks.", [
        ("CALC", "Calculators combine bracket matching with a stack of pending numbers and operators.", ["PAREN", "SIM"]),
        ("NEST", "Saving the partial result on each opener is the same move as in calculators, applied to strings.", ["CALC"]),
        ("COLL", "Moving items that meet the stack top are a good last simulation before monotonic stacks.", ["ADJ"]),
    ]),
    ("Monotonic stacks", "Keep the stack sorted so each pop answers a question about the nearest larger or smaller item.", [
        ("NGE", "The core monotonic stack: every element waits on the stack until something greater arrives.", ["COLL"]),
        ("GREEDY", "Pop larger tops to get a smaller result, but only while the deletion budget allows it.", ["NGE"]),
        ("RAMP", "A decreasing stack of left ends, scanned from the right, finds the widest valid pair.", ["NGE"]),
        ("SORTED", "Prefix maxima on a stack show where the order breaks and which blocks sort on their own.", ["NGE"]),
    ]),
    ("Spans and counting", "Nearest smaller on both sides gives each element a range; measure or count over it.", [
        ("SPAN", "Run next-smaller in both directions to get the range where each element is the minimum.", ["NGE"]),
        ("CONTRIB", "Turn each element's range into a count of subarrays and add up its contribution.", ["SPAN"]),
        ("ADV", "Monotonic stacks combined with binary search, heaps or offline queries. Review once the rest is solid.", ["CONTRIB"]),
    ]),
]

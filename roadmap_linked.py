ROADMAP = [
    ("Pointer basics", "Learn to move, cut and relink nodes without losing the rest of the list.", [
        ("TRAV", "Every other pattern starts with a safe walk over the list. The dummy head removes the special case at the front.", []),
        ("REV", "Reversal is the first problem where you must hold three pointers at once. Many later problems reverse part of a list as one step.", ["TRAV"]),
        ("FAST", "Two pointers at different speeds find the middle, a cycle or the n-th node from the end without counting first.", ["TRAV"]),
    ]),
    ("Combining lists", "Build new lists out of old ones by merging, cutting and walking several lists together.", [
        ("MERGE", "Merging two sorted lists uses the dummy head; sorting a list adds finding the middle to split it.", ["TRAV", "FAST"]),
        ("SPLIT", "Reorder and partition problems split the list into chains and join them again, often using the middle and a reversal.", ["REV", "FAST", "MERGE"]),
        ("MATH", "Walking two lists side by side with a carry is the merge loop again; the reversed-digit versions reuse reversal.", ["REV", "MERGE"]),
    ]),
    ("Lists inside bigger structures", "Use linked lists together with other structures, or as the core of a design.", [
        ("HELPERS", "Once plain pointer work is easy, add a stack, hash map or heap to handle questions the list alone cannot answer quickly.", ["TRAV"]),
        ("PTR", "Random, child and tree pointers mean each node has several links to keep straight; a hash map from old to new nodes often helps.", ["TRAV", "HELPERS"]),
        ("DESIGN", "Design problems put everything together: a doubly linked list for order and a hash map for O(1) access.", ["TRAV", "HELPERS", "PTR"]),
    ]),
]

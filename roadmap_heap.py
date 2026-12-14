ROADMAP = [
    ("Heap basics", "Learn what a heap gives you: the max or min in O(log n), over and over.", [
        ("SIM", "The simplest use: pop the extreme, change it, push it back. Get used to the heap API and to negating values for a max-heap.", []),
        ("TOPK", "A heap of size k instead of a full sort. This is the pattern interviewers ask for most.", ["SIM"]),
        ("MERGE", "The heap now holds one pointer per list, and popping one item tells you which list to advance.", ["TOPK"]),
        ("KPAIR", "Like merging, but the candidates are generated as you go from the best one popped so far.", ["MERGE"]),
    ]),
    ("Greedy with a heap", "The heap answers \"what is the best choice right now\" inside a greedy.", [
        ("REARR", "Greedy on counts: take the most frequent item, but hold it out for a step so it does not repeat.", ["SIM"]),
        ("SORTH", "Sorting handles one key and the heap the other. IPO and hiring workers are the templates.", ["TOPK"]),
        ("REGRET", "A twist on sort and sweep: take everything and use the heap to give back the worst choice when you run out.", ["SORTH"]),
        ("EVT", "The heap key becomes a time. Meeting rooms is the start; CPU and server simulations add more state.", ["SORTH"]),
    ]),
    ("Keeping order as data changes", "Heaps that must follow insertions, removals and windows.", [
        ("TWO", "Two heaps split the data in half. Balancing them is the new skill; sliding median adds removals.", ["TOPK"]),
        ("WIN", "A window needs old elements removed: drop stale heap tops, or switch to a monotonic deque.", ["TWO"]),
        ("DESIGN", "Wrap a heap in a class with a few operations. Mostly bookkeeping on top of earlier patterns.", ["SIM", "TOPK"]),
        ("LAZY", "When values change, do not search the heap: push the new value and skip stale entries when they reach the top.", ["DESIGN", "WIN"]),
    ]),
    ("Graphs and beyond", "Heaps as the engine of shortest-path searches and larger algorithms.", [
        ("DIJK", "Dijkstra is a heap of tentative distances with lazy deletion of outdated entries, so it comes after LAZY.", ["LAZY"]),
        ("MINMAX", "The same loop with a different cost: the worst edge on a path, or the cheapest edge to grow a tree.", ["DIJK"]),
        ("STATE", "Add what the path must remember to each node. The graph grows but the loop stays the same.", ["DIJK"]),
        ("ADV", "Mixed problems where the heap is one part of a bigger idea. Use them as review.", ["SORTH", "DIJK"]),
    ]),
]

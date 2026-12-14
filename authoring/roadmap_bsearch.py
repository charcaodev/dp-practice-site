ROADMAP = [
    ("Search a sorted array", "Learn the loop and its boundaries on plain sorted data.", [
        ("SEARCH", "The basic loop: keep lo and hi, look at mid, drop half. Get the off-by-one rules right here first.", []),
        ("BOUND", "Most real uses ask for the first position that passes a test rather than an exact match. This is the template everything later reuses.", ["SEARCH"]),
        ("ROT", "The array is only sorted in pieces, so you must decide which half is sorted before choosing a side.", ["SEARCH"]),
        ("PEAK", "The data is not sorted at all; comparing mid with its neighbour is enough to pick a side.", ["BOUND"]),
        ("INDEX", "The test at mid compares a value with its index or a count, a first step away from comparing with a target.", ["BOUND"]),
    ]),
    ("Other search spaces", "The same loop over a matrix, the integers and sorted copies of the input.", [
        ("MATRIX", "A sorted matrix is a sorted array with two indices, or a staircase walked from one corner.", ["SEARCH"]),
        ("MATH", "Search the integers instead of an array: the sorted order comes from a formula you can evaluate.", ["BOUND"]),
        ("PAIR", "Sort the input first, then search for each element's partner. Two pointers often do the same job.", ["BOUND"]),
        ("WIN", "Prefix sums of non-negative values are sorted, so you can binary search for subarray ends.", ["PAIR"]),
        ("TIME", "Group positions or timestamps by key and binary search each list. This is the usual shape of design questions.", ["BOUND"]),
    ]),
    ("Binary search on the answer", "Guess the answer and check it; the check, not the search, is the hard part.", [
        ("ANS", "When feasibility is monotone in the answer, search the answer itself and write a greedy check.", ["MATH", "BOUND"]),
        ("MINMAX", "A common form of answer search: fix the limit and greedily split or place items under it.", ["ANS"]),
        ("GRAPH", "The same idea with a BFS, DFS or union-find check. Do it once answer search feels routine.", ["ANS"]),
        ("KTH", "Search a value and count how many candidates are below it; counting fast is the real work.", ["ANS", "MATRIX"]),
    ]),
    ("Binary search inside data structures", "Keep data sorted as it changes and search it at each step.", [
        ("LIS", "Patience sorting keeps an array of tails sorted, so each new value is one lower-bound search.", ["BOUND"]),
        ("ORD", "When values arrive one by one you need a sorted set, Fenwick tree or segment tree instead of one sorted array.", ["TIME", "LIS"]),
        ("MISC", "Problems where binary search is one step of a larger method. Use them as review.", ["ANS", "ORD"]),
    ]),
]

ROADMAP = [
    ("Basics", "Learn the operators and the identities that every later pattern relies on.", [
        ("READ", "Shifting and masking single bits is the vocabulary for everything else, so start by reading and counting bits.", []),
        ("POW", "Once single bits are familiar, n & (n - 1) and n & -n give one-line answers about powers of two and the lowest set bit.", ["READ"]),
        ("XOR", "XOR's cancelling property is the most used bit identity in interviews. Single Number is the template.", ["READ"]),
        ("BIN", "Bits as digits: binary addition, shifts for division and parsing binary strings reuse the basic operators.", ["READ"]),
    ]),
    ("Masks and running values", "Carry a mask or a running value through an array or string.", [
        ("PREFX", "Prefix XOR is prefix sums with XOR; a mask of odd letter counts extends it to palindrome and parity questions.", ["XOR"]),
        ("SET", "Small sets of letters or flags fit in one integer. This makes masks feel like data, which subset enumeration needs.", ["READ"]),
        ("ANDOR", "AND and OR are monotone along a range, so only a few distinct values exist. Range AND is the gentle start.", ["POW"]),
        ("PERBIT", "Many sums over pairs or subsets split into 32 independent bit positions. Count per bit and add up.", ["READ", "XOR"]),
    ]),
    ("Searching over masks", "Use masks to enumerate subsets or to remember progress during a search.", [
        ("SUBSET", "With a mask as a set, looping over all masks tries every subset. Learn submask enumeration too.", ["SET"]),
        ("STATE", "Add a mask to a BFS or backtracking state when you must remember which items were collected or visited.", ["SUBSET"]),
    ]),
    ("Building answers bit by bit", "Construct or optimise a number one bit at a time, from the top.", [
        ("CONS", "Gray code and recursive bit structures show how to build an answer directly from a binary form.", ["XOR", "POW"]),
        ("GREEDY", "Deciding bits from the highest down is the core of most maximise or minimise XOR/OR problems.", ["PERBIT", "ANDOR"]),
        ("TRIE", "A trie over bits runs the same greedy for many queries at once. Maximum XOR of Two Numbers is the template.", ["GREEDY"]),
        ("MISC", "Bits used as one step inside other algorithms. Review these once the patterns above are solid.", ["SET", "PREFX"]),
    ]),
]

# Batches for the newer topic pages: additions to AGENT_BRIEF.md

Covers two pointers & sliding window, binary search, stacks, heaps, linked lists, tries, bit manipulation and greedy. Everything in `AGENT_BRIEF.md` applies, with these changes. `TREE_BRIEF.md` (trees as input or output) and `GRAPH_BRIEF.md` (graphs, design classes) also apply where your problems need them.

- **Files:** write `authoring/problems/<batch>.py` (your batch name, e.g. `authoring/problems/tw03.py`). Running it writes `authoring/out/<batch>.json`. Touch no other file. Other agents are writing other batches at the same time.
- **Run:** `cd <project root> && PYTHONPATH=authoring python3 authoring/problems/<batch>.py`. It must finish with no assertion errors and without `PK_WARN`.
- **Style:** look at a finished batch such as `authoring/problems/ps02.py` and `authoring/problems/b27.py` for the house style.

## Linked lists
- Use type `"ListNode"` for a linked-list input or output. Tests pass the list as a plain array of values (`[1, 2, 3]`, the empty list is `[]`); the solver receives a `ListNode` head with `val` and `next`.
- Your reference receives the raw array. Call `lnode(a)` for `ListNode` objects if you want them. When the return type is `"ListNode"`, the reference returns the array of values: `return llist(head)` (or just build the list of values).
- **Cycles** (141, 142): add a `pos` parameter of type `number` (−1 for no cycle) and pass `link=[i, j]` to `P`, where `i` is the index of the `ListNode` parameter and `j` the index of `pos`. The judge then links the tail to node `pos`. The solver must not get `pos` in a way that gives the answer away: say in the statement that `pos` is only used to build the input. Answers that are nodes become values or indices (142: return the index of the node where the cycle starts, or −1).
- **Shared nodes** (two lists that intersect, 160) cannot be built by the judge: reformulate with plain arrays only if the problem keeps its point, otherwise skip it.
- **Extra pointers** (`random`, `child`, `prev`): reformulate as plain data (e.g. `[[val, random_index]]` in and out) only if the answer stays exactly checkable, otherwise skip.
- Problems that modify the list in place ("reorder", "delete node given only the node"): ask the solver to return the head, or reformulate. State it.

## Design classes (very common on these pages)
A class with methods (min stack, LRU cache, trie, median finder, iterators, rate limiters) becomes one function `ops: string[]` and `args: number[][]` (or `string[][]`) that returns the list of outputs, as in `GRAPH_BRIEF.md`. Methods that return nothing contribute `null` only if needed; prefer to record a fixed sentinel such as -1 or `""` and say so in the statement. Use the constructor as the first operation.

## Interactive problems
Guess games, `isBadVersion`, `MountainArray`, `ArrayReader`, hidden grids: the function receives the hidden data directly (`n` and `bad`, the array itself, and so on) and returns the plain answer. Say in the statement which value is hidden and that a good solution should make O(log n) queries. If the problem loses its point that way, skip it.

## Bit manipulation
- Keep every value a non-negative integer below 2^31 unless the problem is about signed 32-bit behaviour. For those (e.g. reverse bits, number of 1 bits of a negative number), state exactly how the input is represented (for example as an unsigned value in [0, 2^32)) so that Python and JavaScript solutions give the same answer. JavaScript bit operators work on signed 32-bit integers, so mention `>>> 0` when relevant in the statement only if the problem needs unsigned results.
- All values in tests and answers must stay below 2^53.

## Greedy
Many greedy problems have several valid outputs (any valid schedule, any arrangement). Ask for something unique instead: the minimum or maximum value, a count, a yes/no, or the lexicographically smallest valid answer. State the rule.

## Premium problems
Problems marked Premium in your list: write them only if you know them exactly. Otherwise skip them and say so. Skipping is expected for many of them.

## Reply
Reply in at most 8 lines: how many problems you wrote, which numbers you skipped (one short reason each), and anything you are unsure about. Do not paste code.

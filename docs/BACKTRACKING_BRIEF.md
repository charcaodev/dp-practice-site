# Backtracking batches: additions to AGENT_BRIEF.md

Everything in `AGENT_BRIEF.md` applies, with these changes. `TREE_BRIEF.md` (trees as input or output) and `GRAPH_BRIEF.md` (design classes, graphs as input) also apply where your problems need them.

- **Files:** write `authoring/problems/bkNN.py` (your batch name, e.g. `authoring/problems/bk03.py`). Running it writes `authoring/out/bkNN.json`. Touch no other file. Other agents are writing other batches at the same time.
- **Run:** `cd <project root> && PYTHONPATH=authoring python3 authoring/problems/bkNN.py`. It must finish with no assertion errors and without `PK_WARN`.

## Answers that are lists of solutions
Most backtracking problems return every solution: all subsets, all permutations, all boards. The judge compares with `cmp="sorted"`, which ignores the order of the outer list only. The order inside each solution is still compared exactly. So:
- When the order inside a solution is part of the answer (a permutation, a path, a board row), leave it as it is.
- When it is not (a subset, a combination, a multiset of factors), the statement must fix a canonical order, for example "list each combination in increasing order". Your reference must follow that order too.
- When the full list would exceed 40 KB at a size that still makes brute force slow, keep inputs small. If that makes the problem pointless, ask for the count instead, and say so in the statement.

## Other conventions
- **Boards solved in place** (Sudoku): the solver returns the solved board, as `string[]` or `string[][]`.
- **Interactive problems** (a robot API, a hidden grid): the function receives the hidden data directly and returns a plain value. If the point of the problem is lost that way, skip it.
- **Design classes and iterators** (1286): one function that takes a list of operations plus arguments and returns the list of outputs.
- **Several valid answers** where LeetCode accepts any one (a valid order, any knight's tour): ask for something unique instead, such as the lexicographically smallest, a count, or a yes/no. State the rule.
- **Constraints line:** it must state the largest inputs your tests actually use, not LeetCode's limits. This rule was broken in an earlier batch, so check it before you finish.
- **Brute force for `check()`:** use a method that differs from your backtracking reference, such as `itertools` (`permutations`, `combinations`, `product`), a bitmask loop over all subsets, or plain enumeration.

## Premium problems
Problems marked Premium in your list: write them only if you know them exactly. Otherwise skip them and say so.

## Reply
Reply in at most 8 lines: how many problems you wrote, which numbers you skipped (one short reason each), and anything you are unsure about. Do not paste code.

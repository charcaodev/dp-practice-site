# Graph batches: additions to AGENT_BRIEF.md

Everything in `AGENT_BRIEF.md` applies, with these changes.

- **Files:** write `authoring/problems/gNN.py` (your batch name, e.g. `authoring/problems/g04.py`). Running it writes `authoring/out/gNN.json`. Touch no other file. Other agents are writing other batches at the same time.
- **Look at a finished DP batch** such as `authoring/problems/b27.py` for the exact style.
- **Graphs as input:** pass graphs the way LeetCode does: `n` plus an edge list (`number[][]`, e.g. `[[u, v]]` or `[[u, v, w]]`), an adjacency list (`number[][]`), or a grid (`number[][]` or `string[]`). Say in the statement whether nodes are 0- or 1-indexed and whether edges are directed.
- **Node objects** (e.g. Clone Graph) become plain data: take an adjacency list, return an adjacency list.
- **Interactive problems** (a hidden grid, a "knows(a, b)" API) become ordinary functions that receive the hidden data directly. Say so in the statement.
- **Design problems** (a class with methods) become one function taking a list of operations and a list of arguments and returning the list of outputs (use `null`-free outputs: return -1 or a sentinel the statement names instead of None).
- **Several valid answers** (a topological order, an itinerary, a path): ask for something unique instead. Examples: the lexicographically smallest valid order, a count, a length, a cost, or a yes/no; use `cmp="sorted"` when the answer is a set of items in any order. State the rule in the statement.
- **Generators:** build random connected graphs, trees (`[[ri(0, i - 1), i] for i in range(1, n)]`), DAGs (edges from lower to higher index, then relabel), and grids with `grid(...)`. Make sure large tests still fit the 40 KB and 1 s limits.
- **Brute force:** for small graphs, enumerate (all paths, all subsets, all orders) or use a simple slow algorithm (Floyd-Warshall, BFS over all states) that differs from your reference.
- **Examples:** you know these problems from memory, so write your own examples; do not copy LeetCode's text. Skip any problem you cannot state exactly (premium problems you never saw, or ones you are unsure of) and say which in your reply.
- Check the first few test answers by hand-reasoning for at least one small case per problem.

Reply in at most 8 lines: how many problems you wrote, which you skipped (one short reason each), and anything you are unsure about. Do not paste code.

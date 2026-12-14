# Tree batches: additions to AGENT_BRIEF.md

Everything in `AGENT_BRIEF.md` applies, with these changes.

- **Files:** write `authoring/problems/tNN.py` (your batch name, e.g. `authoring/problems/t04.py`). Running it writes `authoring/out/tNN.json`. Touch no other file. Other agents are writing other batches at the same time.
- **Run:** `cd <project root> && PYTHONPATH=authoring python3 authoring/problems/tNN.py`. It must finish with no assertion errors and without `PK_WARN`.
- **Style:** look at the tree problems in `authoring/problems/core.py` (search for `"TreeNode"`) for the house style.

## Trees in and out
- **Tree inputs** are type `TreeNode`, passed as LeetCode level-order lists with `None` gaps. Your reference receives the raw list: call `troot(a)` (TreeNode objects) or `build(a)` (nested `[val, left, right]`). The empty tree is `[]` (do not call `rtree(0)`; it fails).
- **Tree outputs:** use return type `"TreeNode"`. The solver returns a `TreeNode` root (or `None`); the judge turns it into a level-order list. Your reference must return that list itself: `return tlist(root)`. Problems that change a tree in place ("flatten", "connect", "recover") should ask the solver to return the root.
- **Generators:** `rtree(n, lo, hi)` gives a random tree with possibly repeated values; `rbst(n, lo, hi)` gives a random BST with distinct values. For distinct values in a general tree, build one yourself (e.g. `R.sample`). For trees of a given shape (complete, perfect, skewed), build with `TreeNode` objects and `tlist`.
- **Depth limit:** the in-page Python allows recursion depth 3000. Keep every test tree's height at or below 1000 so a plain recursive solution works.
- **Node arguments** (`p`, `q`, `target`, `node`): pass the node's value (a `number`), and say in the statement that values are distinct. When the answer is a node, return its value, and name the value to return when there is none (for example -1).
- **N-ary and general rooted trees:** use `parent: number[]` (parent[0] = -1) or `edges: number[][]`, or `children: number[][]` (node i's children in order, root 0), with `vals: number[]` if nodes carry values. Say which in the statement. Do not invent a new Node class.
- **Linked lists** (as input or output) become `number[]`.
- **Extra pointers** (`next`, `random`, a parent pointer): reformulate so the answer is a plain value. Example for 116: the solver receives the tree, and returns for each level the values met by following `next` from that level's leftmost node, as `number[][]`. If you can't make the answer exactly checkable, skip the problem.
- **Iterators and design classes:** turn them into one function that takes a list of operations plus arguments and returns the list of outputs, as in `GRAPH_BRIEF.md`.

## Premium problems
Problems marked Premium in your list: write them only if you know them exactly. Otherwise skip them and say so. Skipping is expected for many of them.

## Reply
Reply in at most 8 lines: how many problems you wrote, which numbers you skipped (one short reason each), and anything you are unsure about. Do not paste code.

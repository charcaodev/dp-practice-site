# Brief: write practice problems for the DP practice site

The site lists LeetCode's dynamic-programming problems and lets people solve some of them in the page, in Python, against hidden tests. You are adding a batch of problems. Many agents work at once, each on its own batch.

## Your files: only these two
- Write `authoring/problems/<batch>.py` (for example `authoring/problems/b07.py`).
- Running it writes `authoring/out/<batch>.json`.
- Do not edit, create or delete any other file. In particular, leave `authoring/pk.py`, `authoring/problems/core.py` and other agents' files alone.

Run it from the project root with Git Bash:
```
cd "<project root>" && PYTHONPATH=authoring python authoring/problems/<batch>.py
```
It must finish with no assertion errors. `PK_WARN=1` turns size and time failures into warnings while you iterate, but the final run must pass without it.

## File shape
```python
from pk import *

def solve(nums): ...            # reference solution
def brute(nums): ...            # brute force for small inputs
check(solve, brute, lambda: [arr(ri(1, 8), 0, 9)])   # cross-check

P(198, "rob", [["nums", "number[]"]], "number",
"""Statement in your own words...

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 400.""", solve,
 [[[2, 7, 9, 3, 1]], [[5]], [[2, 1, 1, 2]]] + [[arr(ri(1, 1000), 0, 400)] for _ in range(8)])

dump(__file__)
```
Read `authoring/pk.py` (the helpers and the rules `P` enforces) and skim `authoring/problems/core.py`, which has 64 finished problems in the house style. Helpers: `ri`, `arr`, `word`, `grid`, `rtree`, `build`, `check`, `MOD`, and a seeded `R`.

## Rules
1. **Original text only.** Do not open LeetCode or any other website, and do not reproduce LeetCode's wording or examples. Write each statement from your own understanding of the problem: plain, precise, short. Examples are the first test cases you generate.
2. **Skip what you are unsure of.** If you don't know a problem well enough to state it exactly (common for problems numbered above about 3000), skip it. Do not guess. Skipping is fine; a wrong problem is not.
3. **Every answer must be checkable exactly.** If several outputs are valid, make the output deterministic: ask for a length, count or cost instead, or use `cmp="sorted"` when any order of a list is fine. Use `cmp="float"` for probabilities, and round the reference to 9 digits. If none of these works, skip the problem.
4. **Class or design problems** (an object with methods) become a single function that takes a list of operations or queries and returns a list of answers.
5. **Types:** `number`, `number[]`, `number[][]`, `string`, `string[]`, `string[][]`, `boolean`, `boolean[]`, `TreeNode`. Trees are passed as level-order lists with `None` (see `rtree`); the solver gets `TreeNode` objects with `val`, `left` and `right`. Return a plain value, never a node. Answers that are too big take a modulus, and the statement must say "modulo 10⁹ + 7".
6. **Function names** are camelCase, like LeetCode's method names, because people write `class Solution: def <fn>(self, ...)`.
7. **Correctness:** cross-check every reference against a brute force with `check()` on small random inputs, unless no feasible brute force exists. In that case, test known hand-computed answers with `assert`.
8. **Tests:** at least 8 cases. The first 3 are shown as examples, so make them small and instructive. Then cover edge cases (minimum sizes, all equal, impossible cases), random cases, and one or two large ones that make a slow approach time out. `P` rejects a problem if the reference takes over 1 second across all tests, or the tests exceed 40 KB. People solve these in Python running in the browser, which is slower, so keep the largest inputs modest.
9. **Constraints line:** end every statement with `Constraints: ...` matching the inputs your tests actually use.
10. Use the problem's LeetCode number as `pid`, and only numbers from your batch.

## When done
Reply in no more than 8 lines: how many problems you wrote, which numbers you skipped (one short reason each), and anything you are unsure about. Do not paste code.

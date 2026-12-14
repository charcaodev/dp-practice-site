# LeetCode Problems by Pattern

A small site with a homepage and thirteen topic pages:

- **Dynamic programming** (`dp.html`): LeetCode's 687 DP problems in 23 patterns.
- **Graphs** (`graph.html`): LeetCode's Graph Theory problems plus 26 classic grid problems, 216 in all, in 20 patterns (flood fill, BFS, Dijkstra, topological sort, Union-Find, MST, Eulerian paths and more).
- **Trees** (`tree.html`): LeetCode's Tree problems, 269 in all, in 19 patterns (traversals, level order, top-down and postorder DFS, tree DP, rerooting, LCA, BSTs, construction, serialization and more). Three that need a segment tree or balanced BST are left out.
- **Backtracking** (`backtracking.html`): LeetCode's Backtracking problems, 114 in all, in 9 patterns (subsets, combinations, permutations, string partitioning, expressions, sequence generation, constraint puzzles, path search, distributing into buckets).
- **Prefix sums** (`prefix.html`): LeetCode's Prefix Sum problems that aren't also tagged Dynamic Programming, 222 in all, in 14 levels from running sums through 2-D prefix sums, difference arrays, sweep lines and hash-map counting (Levels 7–10) to advanced combinations. Each level lists its problems Easy → Medium → Hard.

Eight more pages each take a LeetCode tag and leave out anything also tagged Dynamic Programming (those are on the DP page):

- **Two pointers & sliding window** (`window.html`): 391 problems in 18 patterns.
- **Binary search** (`binary-search.html`): 310 problems in 17 patterns, from searching a sorted array to binary search on the answer.
- **Stacks & monotonic stacks** (`stack.html`): 161 problems in 16 patterns.
- **Heaps** (`heap.html`): 205 problems in 16 patterns.
- **Linked lists** (`linked-list.html`): 81 problems in 9 patterns.
- **Tries** (`trie.html`): 54 problems in 9 patterns.
- **Bit manipulation** (`bits.html`): 207 problems in 14 patterns.
- **Greedy** (`greedy.html`): 419 problems in 18 patterns.

Most problems can be solved right in the page in Python or JavaScript, judged against hidden tests. The rest are LeetCode Premium-only or have many valid answers, so they're listed without tests. Progress ticks are shared between the pages.

Each topic also has a **roadmap** (`<topic>-roadmap.html`, for example `dp-roadmap.html` or `heap-roadmap.html`): its patterns in the order to learn them, grouped into stages, with why each step comes where it does, which earlier steps it builds on, and a few starter problems (the classics first). A Problems / Roadmap switch in the top bar moves between the two views.

Prefix sums also has a **Learn** tab (`prefix-learn.html`): an article on the basics (building the prefix array, the extra zero, range queries, prefix and suffix together) with step-through animations of the indices, common mistakes, and starter problems.

## Download and run offline

Get a matching archive from the [GitHub Releases page](https://github.com/charcaodev/dp-practice-site/releases).
Extract the whole archive. On Windows, run `Patterns.exe`. On macOS and Linux,
open a terminal in the extracted directory and run `./Patterns`.

The launcher opens `http://127.0.0.1:8765` in your browser. Python 3, JavaScript,
Java 21, and C++20 work offline with the bundled runtime and toolchains. A web
browser is the only prerequisite. Keep the launcher running while you practice.
The first C++ compilation can take longer while the compiler fills its cache.

Releases target Windows x64, Linux x64 (Ubuntu 22.04 or compatible), and macOS
13 or newer on Intel and Apple Silicon. The macOS and Windows executables are unsigned.
Run only Java and C++ solutions you trust. They run locally with your account's
permissions. Links to LeetCode require internet access.

### Run from source

Use Python 3.12 or newer to run `python3 offline/launcher.py` from this directory.
The source launcher uses an installed JDK and Zig or Clang if available.
For static hosting, run `python3 -m http.server 8765` and open
`http://localhost:8765`. The static site offers JavaScript and downloads Pyodide
on demand for Python. Use a release archive for offline Python.

### Build release downloads

Run the **Offline release** GitHub Actions workflow to build and smoke-test
archives, then download its artifacts. Supply an optional version such as
`v1.0.0` to publish the archives after all platform checks pass. Pushing a
version tag also starts the release workflow.
To build for the current machine, install PyInstaller and run
`python3 offline/package.py`. Build-time downloads require internet access.

## What's in the folder

| Path | What it is |
| --- | --- |
| `index.html` | The homepage (built by `build.py`). |
| `dp.html`, `graph.html`, `tree.html`, `backtracking.html`, `prefix.html`, `window.html`, `binary-search.html`, `stack.html`, `heap.html`, `linked-list.html`, `trie.html`, `bits.html`, `greedy.html` | The topic pages (built from `template.html`). |
| `practice/`, `gpractice/`, `tpractice/`, `bkpractice/`, `pspractice/`, `wpractice/`, `bspractice/`, `skpractice/`, `hppractice/`, `llpractice/`, `trpractice/`, `bmpractice/`, `gypractice/` | Problem statements and hidden tests, one `<PATTERN>.json` per pattern, loaded when needed. Each folder has a matching `*solvable.json`. |
| `*-roadmap.html` | The roadmap pages (built by `build.py` with `roadmap_page.py`). |
| `roadmaps.py`, `roadmap_<topic>.py` | The learning order for each topic: stages, steps, why each step comes where it does, and what it builds on. The first five topics are in `roadmaps.py`; the newer eight each have their own file. |
| `roadmap_page.py` | Renders a roadmap page. |
| `articles/prefix-basics.html`, `learn_page.py` | The prefix sum basics article and the code that wraps it into `prefix-learn.html`. |
| `template.html` | The page source: layout, styles, editor, syntax highlighting, and the Python and JavaScript judges. |
| `problems.txt`, `<topic>_problems.txt` | The problem lists: `id|title|acceptance|difficulty`. |
| `categories.py`, `gcategories.py`, `tcategories.py`, `bkcategories.py`, `pscategories.py`, `wcategories.py`, `bscategories.py`, `skcategories.py`, `hpcategories.py`, `llcategories.py`, `trcategories.py`, `bmcategories.py`, `gycategories.py` | The patterns and which problems belong to each (`gcategories.py` also holds the 26 added grid classics). |
| `pk.py` | Toolkit for writing problems (`P`, `check`, `dump`, input helpers, `troot`/`tlist`/`rbst` for trees, and `lnode`/`llist` for linked lists). |
| `problems/core.py`, `b01.py` … `b37.py` | DP problem batches: reference solution, brute-force cross-check and tests for each problem. |
| `problems/g01.py` … `g15.py` | Graph problem batches. |
| `problems/t01.py` … `t12.py` | Tree problem batches. |
| `problems/bk01.py` … `bk05.py` | Backtracking problem batches. |
| `problems/ps01.py` … `ps06.py` | Prefix-sum problem batches. |
| `problems/tw*.py`, `bs*.py`, `sk*.py`, `hp*.py`, `ll01.py`, `tr01.py`, `bm*.py`, `gy*.py` | Batches for the eight newer pages. A problem is written once, for the first page that lists it; later pages reuse it. |
| `out/*.json` | Output of each batch. |
| `merge.py` | Re-validates batch output. `python merge.py` writes `practice/` and `solvable.json`; `python merge.py graph` writes `gpractice/` and `gsolvable.json`; `python merge.py tree` writes `tpractice/` and `tsolvable.json`; `python merge.py backtracking` writes `bkpractice/` and `bksolvable.json`; `python merge.py prefix` writes `pspractice/` and `pssolvable.json`; the newer pages use `window`, `bsearch`, `stack`, `heap`, `linked`, `trie`, `bits` and `greedy`. Every page reuses problems written for any other page, so run all the merges again after adding a batch. |
| `build.py` | Writes `index.html`, all topic pages, the roadmaps and the prefix article. |
| `specs.md`, `gspecs.md` | Restated statements for the newest DP and graph problems, read from LeetCode. |
| `AGENT_BRIEF.md`, `GRAPH_BRIEF.md`, `TREE_BRIEF.md`, `BACKTRACKING_BRIEF.md`, `TOPICS_BRIEF.md`, `batches.json` | The briefs and batch plan used to write problems in parallel. |

## Rebuild after changes

Run these from the folder (Git Bash, or any shell with `PYTHONPATH` set):

```bash
PYTHONPATH=. python problems/b26.py   # rerun a batch you changed; writes out/b26.json
python merge.py                       # DP: validates and writes practice/*.json + solvable.json
python merge.py graph                 # graphs: validates out/g*.json, writes gpractice/*.json + gsolvable.json
python merge.py tree                  # trees: validates out/t*.json, writes tpractice/*.json + tsolvable.json
python merge.py backtracking          # backtracking: validates out/bk*.json, writes bkpractice/*.json + bksolvable.json
python merge.py prefix                # prefix sums: validates out/ps*.json, writes pspractice/*.json + pssolvable.json
python merge.py heap                  # likewise window, bsearch, stack, linked, trie, bits, greedy
python build.py                       # writes index.html and all topic pages
```

Edit `template.html` (topic pages) or `build.py` (homepage), not the built HTML, then run `python build.py`. Problems are written once in Python; the same JSON tests judge both languages.

## Add a problem

Follow `AGENT_BRIEF.md`. In short, in a batch file under `problems/`:

```python
from pk import *

def solve(nums): ...            # reference solution
def brute(nums): ...            # brute force for small inputs
check(solve, brute, lambda: [arr(ri(1, 8), 0, 9)])

P(198, "rob", [["nums", "number[]"]], "number",
"""Statement in your own words...

Constraints: 1 ≤ nums.length ≤ 1000, 0 ≤ nums[i] ≤ 400.""", solve,
 [[[2, 7, 9, 3, 1]], [[5]]] + [[arr(ri(1, 1000), 0, 400)] for _ in range(6)])

dump(__file__)
```

`P` enforces these rules: at least 6 tests, a Constraints line, integers below 2⁵³, the reference finishing within 1 s over all tests, and under 40 KB of tests per problem. Set `PK_WARN=1` to turn the time and size failures into warnings while you work.

## Judging

Answers are compared in one of three ways: exact JSON equality (`eq`), ignoring the order of the outer list (`sorted`), or within 1e-5 (`float`). Float answers may be numbers or lists of numbers, compared element by element. Trees are passed in as LeetCode-style level-order lists and arrive as `TreeNode` objects in either language; a returned `TreeNode` is turned back into a level-order list before comparing. Linked lists work the same way with `ListNode`: they're passed in as arrays and a returned list is read back into an array. For cycle problems a `pos` argument says which node the tail links back to (-1 for none). Pick the language above the editor; your code is saved in the browser's localStorage for each problem and language.

## License

The original project code is available under the [MIT License](LICENSE).
Bundled third-party components are distributed under their own licenses.
See `START.txt` in the release archive for component notices.

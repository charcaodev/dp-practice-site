"""Merge out/*.json into one page's practice folder (see MODES), re-validating everything. Usage: python merge.py <mode>"""
import json, glob, os, re, shutil, sys
from pathlib import Path

AUTHORING = Path(__file__).resolve().parent
SITE = AUTHORING.parent / "site"
# mode -> (categories module, output dir, solvable file, out/ batch-name pattern). Page order matters:
# problems written for one page are reused by later pages, so merge in this order.
MODES = {
    "dp": ("categories", "practice", "solvable.json", r"(b\d|core)"),
    "graph": ("gcategories", "gpractice", "gsolvable.json", r"g\d"),
    "tree": ("tcategories", "tpractice", "tsolvable.json", r"t\d"),
    "backtracking": ("bkcategories", "bkpractice", "bksolvable.json", r"bk\d"),
    "prefix": ("pscategories", "pspractice", "pssolvable.json", r"ps\d"),
    "window": ("wcategories", "wpractice", "wsolvable.json", r"tw\d"),
    "bsearch": ("bscategories", "bspractice", "bssolvable.json", r"bs\d"),
    "stack": ("skcategories", "skpractice", "sksolvable.json", r"sk\d"),
    "heap": ("hpcategories", "hppractice", "hpsolvable.json", r"hp\d"),
    "linked": ("llcategories", "llpractice", "llsolvable.json", r"ll\d"),
    "trie": ("trcategories", "trpractice", "trsolvable.json", r"tr\d"),
    "bits": ("bmcategories", "bmpractice", "bmsolvable.json", r"bm\d"),
    "greedy": ("gycategories", "gypractice", "gysolvable.json", r"gy\d"),
}
MODE = sys.argv[1] if len(sys.argv) > 1 else "dp"
assert MODE in MODES, "usage: python authoring/merge.py [" + "|".join(MODES) + "]"
GRAPH = MODE == "graph"
import importlib
CATS = importlib.import_module(MODES[MODE][0]).CATS
PDIR, SOLV, PREFIX = MODES[MODE][1:]
PDIR = SITE / PDIR
SOLV = AUTHORING / SOLV
FILES = sorted(f for f in glob.glob(str(AUTHORING / "out" / "*.json")) if re.match(PREFIX, os.path.basename(f)))

TYPES = {"number", "number[]", "number[][]", "string", "string[]", "string[][]", "boolean", "boolean[]", "TreeNode", "ListNode"}
ID = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
KW = {"False","None","True","and","as","assert","async","await","break","class","continue","def","del","elif","else","except","finally","for","from","global","if","import","in","is","lambda","nonlocal","not","or","pass","raise","return","try","while","with","yield","self","List","Optional","TreeNode","ListNode"}
cat_of = {i: k for k, v in CATS.items() for i in v[2]}
allp, problems, src = {}, [], {}
bad = []
for f in FILES:
    d = json.load(open(f, encoding="utf-8"))
    for k, v in d.items():
        pid = int(k)
        why = None
        if pid not in cat_of: why = f"id not in the {MODE} list"
        elif pid in allp: why = f"duplicate (also in {src[pid]})"
        elif not ID.match(v["fn"]): why = "bad function name"
        elif any(p[1] not in TYPES or not ID.match(p[0]) or p[0] in KW for p in v["params"]): why = "bad parameter"
        elif v["ret"] not in TYPES: why = "bad return type"
        elif v["cmp"] not in ("eq", "sorted", "float"): why = "bad cmp"
        elif len(v["tests"]) < 6: why = "too few tests"
        elif any(len(a) != len(v["params"]) for a, _ in v["tests"]): why = "test arity"
        elif "Constraints" not in v["text"]: why = "no constraints"
        if why: bad.append((pid, f, why)); continue
        allp[pid] = v; src[pid] = os.path.basename(f)

if MODE != "dp":   # problems already written for other pages are reused as they are
    order = list(MODES)
    earlier = [MODES[k][1] for k in order[:order.index(MODE)]] + [MODES[k][1] for k in order[order.index(MODE) + 1:]]
    for f in [g for d in earlier for g in sorted(glob.glob(str(SITE / d / "*.json")))]:
        for k, v in json.load(open(f, encoding="utf-8")).items():
            if int(k) in cat_of and int(k) not in allp: allp[int(k)] = v; src[int(k)] = f"reused from {os.path.dirname(f)}"
shutil.rmtree(PDIR, ignore_errors=True); os.makedirs(PDIR)
by = {}
for pid, v in allp.items(): by.setdefault(cat_of[pid], {})[pid] = v
for c, d in by.items():
    json.dump(d, open(f"{PDIR}/{c}.json", "w", encoding="utf-8"), separators=(",", ":"), ensure_ascii=False)
json.dump(sorted(allp), open(SOLV, "w"))
print(f"{len(allp)} problems merged into {len(by)} files; rejected {len(bad)}")
for b in bad: print("  rejected", *b)
for c in CATS:
    p = f"{PDIR}/{c}.json"
    if os.path.exists(p): print(f"  {c:6} {len(by[c]):3} problems {os.path.getsize(p)//1024:5} KB")

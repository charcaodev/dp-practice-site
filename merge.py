"""Merge out/*.json into practice/ (DP, out/b<n>* and core), gpractice/ (graph, out/g*), tpractice/ (tree, out/t*)
bkpractice/ (backtracking, out/bk*) or pspractice/ (prefix sums, out/ps*), re-validating everything."""
import json, glob, os, re, shutil, sys
MODE = sys.argv[1] if len(sys.argv) > 1 else "dp"   # dp | graph | tree | backtracking | prefix
assert MODE in ("dp", "graph", "tree", "backtracking", "prefix"), "usage: python merge.py [graph|tree|backtracking|prefix]"
GRAPH = MODE == "graph"
if MODE == "graph": from gcategories import CATS
elif MODE == "tree": from tcategories import CATS
elif MODE == "backtracking": from bkcategories import CATS
elif MODE == "prefix": from pscategories import CATS
else: from categories import CATS
PDIR, SOLV = {"dp": ("practice", "solvable.json"), "graph": ("gpractice", "gsolvable.json"),
              "tree": ("tpractice", "tsolvable.json"), "backtracking": ("bkpractice", "bksolvable.json"),
              "prefix": ("pspractice", "pssolvable.json")}[MODE]
PREFIX = {"graph": r"g\d", "tree": r"t\d", "backtracking": r"bk\d", "prefix": r"ps\d", "dp": r"(b\d|core)"}[MODE]
FILES = sorted(f for f in glob.glob("out/*.json") if re.match(PREFIX, os.path.basename(f)))

TYPES = {"number", "number[]", "number[][]", "string", "string[]", "string[][]", "boolean", "boolean[]", "TreeNode"}
ID = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
KW = {"False","None","True","and","as","assert","async","await","break","class","continue","def","del","elif","else","except","finally","for","from","global","if","import","in","is","lambda","nonlocal","not","or","pass","raise","return","try","while","with","yield","self","List","Optional","TreeNode"}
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

if MODE != "dp":   # problems already written for earlier pages are reused as they are
    earlier = {"graph": ["practice"], "tree": ["practice", "gpractice"], "backtracking": ["practice", "gpractice", "tpractice"],
              "prefix": ["practice", "gpractice", "tpractice", "bkpractice"]}[MODE]
    for f in [g for d in earlier for g in sorted(glob.glob(f"{d}/*.json"))]:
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

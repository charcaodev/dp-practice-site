from pk import *

DESIGN = "The first operation is always the constructor, with an empty argument list; it produces no output."

def wl(n, lo, hi, abc="abc"): return [word(ri(lo, hi), abc) for _ in range(n)]
def dwl(n, lo, hi, abc="abc"):
    """n distinct words (or fewer if the space is small)"""
    s = set()
    for _ in range(n * 20):
        if len(s) >= n: break
        s.add(word(ri(lo, hi), abc))
    out = sorted(s); R.shuffle(out); return out
def pickw(pool, L, abc, p=.5):
    return R.choice(pool) if pool and R.random() < p else word(ri(1, L), abc)

# ---------------- 14 Longest Common Prefix ----------------
def lcp14(strs):
    p = strs[0]
    for s in strs[1:]:
        while not s.startswith(p): p = p[:-1]
    return p
def lcp14_b(strs):
    best = ""
    for L in range(min(map(len, strs)) + 1):
        if len({s[:L] for s in strs}) == 1: best = strs[0][:L]
    return best
def lcp14_case(n, pl, rest, abc="abc"):
    pre = word(pl, abc); return [[pre + word(ri(0, rest), abc) for _ in range(n)]]
check(lcp14, lcp14_b, lambda: lcp14_case(ri(1, 5), ri(0, 3), 3))
P(14, "longestCommonPrefix", [["strs", "string[]"]], "string",
"""Given a list of strings, return the longest string that is a prefix of every one of them. If they share no common prefix, return the empty string.

Constraints: 1 ≤ strs.length ≤ 200, 0 ≤ strs[i].length ≤ 200, strings contain only lowercase English letters.""", lcp14,
 [[["interview", "internet", "interval"]], [["dog", "cat", "dove"]], [["solo"]], [["", "abc"]], [["same", "same", "same"]],
  [["ab", "a"]]] + [lcp14_case(ri(2, 20), ri(0, 6), 6) for _ in range(4)] + [lcp14_case(200, 120, 30), lcp14_case(150, 0, 100, "ab")])

# ---------------- 208 Implement Trie ----------------
def trie208(ops, args):
    root = {}; out = []
    for op, a in zip(ops, args):
        if op == "Trie": continue
        node = root; ok = True
        if op == "insert":
            for c in a[0]: node = node.setdefault(c, {})
            node["$"] = 1; continue
        for c in a[0]:
            if c not in node: ok = False; break
            node = node[c]
        out.append(ok and (op == "startsWith" or "$" in node))
    return out
def trie208_b(ops, args):
    S = []; out = []
    for op, a in zip(ops, args):
        if op == "insert": S.append(a[0])
        elif op == "search": out.append(a[0] in S)
        elif op == "startsWith": out.append(any(w.startswith(a[0]) for w in S))
    return out
def trie208_case(m, abc="ab", L=4):
    ops, args, pool = ["Trie"], [[]], []
    for _ in range(m):
        op = R.choice(["insert", "search", "startsWith"])
        if op == "insert": w = word(ri(1, L), abc); pool.append(w)
        else:
            w = pickw(pool, L, abc)
            if op == "startsWith" and R.random() < .5: w = w[:ri(1, len(w))]
        ops.append(op); args.append([w])
    return [ops, args]
check(trie208, trie208_b, lambda: trie208_case(ri(1, 15)))
P(208, "trie", [["ops", "string[]"], ["args", "string[][]"]], "boolean[]",
"""Implement a prefix tree (trie) of lowercase words. Operations come in `ops`, with their arguments in `args` at the same index:

- `"Trie"`: create an empty trie. """ + DESIGN + """
- `"insert"`, `[word]`: add `word`. Produces no output.
- `"search"`, `[word]`: output whether `word` was inserted before.
- `"startsWith"`, `[prefix]`: output whether some inserted word starts with `prefix`.

Return the outputs of the `search` and `startsWith` operations in order.

Constraints: 1 ≤ ops.length ≤ 1000, 1 ≤ word.length, prefix.length ≤ 12, lowercase English letters only.""", trie208,
 [[["Trie", "insert", "search", "search", "startsWith", "insert", "search"], [[], ["tree"], ["tree"], ["tr"], ["tr"], ["tr"], ["tr"]]],
  [["Trie", "search", "startsWith"], [[], ["a"], ["a"]]],
  [["Trie", "insert", "insert", "startsWith", "search", "search"], [[], ["car"], ["cart"], ["cart"], ["ca"], ["cart"]]]]
 + [trie208_case(ri(5, 40)) for _ in range(4)] + [trie208_case(900, "abc", 8), trie208_case(600, "ab", 12)])

# ---------------- 211 Add and Search Words ----------------
def wd211(ops, args):
    root = {}; out = []
    def dfs(node, w, i):
        if i == len(w): return "$" in node
        c = w[i]
        if c == ".": return any(dfs(ch, w, i + 1) for k, ch in node.items() if k != "$")
        return c in node and dfs(node[c], w, i + 1)
    for op, a in zip(ops, args):
        if op == "addWord":
            node = root
            for c in a[0]: node = node.setdefault(c, {})
            node["$"] = {}
        elif op == "search": out.append(dfs(root, a[0], 0))
    return out
def wd211_b(ops, args):
    S = []; out = []
    for op, a in zip(ops, args):
        if op == "addWord": S.append(a[0])
        elif op == "search":
            p = a[0]; out.append(any(len(w) == len(p) and all(x == "." or x == y for x, y in zip(p, w)) for w in S))
    return out
def wd211_case(m, abc="ab", L=4):
    ops, args, pool = ["WordDictionary"], [[]], []
    for _ in range(m):
        if R.random() < .45:
            w = word(ri(1, L), abc); pool.append(w); ops.append("addWord")
        else:
            w = list(pickw(pool, L, abc))
            for _ in range(ri(0, 2)): w[ri(0, len(w) - 1)] = "."
            w = "".join(w); ops.append("search")
        args.append([w])
    return [ops, args]
check(wd211, wd211_b, lambda: wd211_case(ri(1, 15)))
P(211, "wordDictionary", [["ops", "string[]"], ["args", "string[][]"]], "boolean[]",
"""Build a dictionary that stores words and answers pattern searches. Operations come in `ops`, with their arguments in `args` at the same index:

- `"WordDictionary"`: create an empty dictionary. """ + DESIGN + """
- `"addWord"`, `[word]`: store `word`. Produces no output.
- `"search"`, `[pattern]`: output whether some stored word matches `pattern`. A pattern matches a word of the same length when every position is equal, where the character `'.'` in the pattern matches any letter.

Return the outputs of the `search` operations in order.

Constraints: 1 ≤ ops.length ≤ 1000, 1 ≤ word.length, pattern.length ≤ 10, words are lowercase letters, patterns are lowercase letters and at most 2 dots.""", wd211,
 [[["WordDictionary", "addWord", "addWord", "search", "search", "search", "search"], [[], ["cat"], ["cot"], ["c.t"], ["ca"], [".a."], ["..g"]]],
  [["WordDictionary", "search"], [[], ["."]]],
  [["WordDictionary", "addWord", "search", "search"], [[], ["a"], ["."], [".."]]]]
 + [wd211_case(ri(5, 40)) for _ in range(4)] + [wd211_case(1000, "abc", 6), wd211_case(700, "ab", 10)])

# ---------------- 336 Palindrome Pairs ----------------
def pp336(words):
    idx = {w: i for i, w in enumerate(words)}; res = set()
    for i, w in enumerate(words):
        for k in range(len(w) + 1):
            pre, suf = w[:k], w[k:]
            if pre == pre[::-1]:
                j = idx.get(suf[::-1])
                if j is not None and j != i: res.add((j, i))
            if suf == suf[::-1]:
                j = idx.get(pre[::-1])
                if j is not None and j != i: res.add((i, j))
    return [list(p) for p in sorted(res)]
def pp336_b(words):
    n = len(words)
    return [[i, j] for i in range(n) for j in range(n) if i != j and (words[i] + words[j]) == (words[i] + words[j])[::-1]]
check(pp336, pp336_b, lambda: [dwl(ri(1, 8), 0, 4, "ab")])
P(336, "palindromePairs", [["words", "string[]"]], "number[][]",
"""You are given a list of distinct strings. Return every pair of indices `[i, j]` with `i ≠ j` such that `words[i] + words[j]` (concatenation) reads the same forwards and backwards. The pairs may be returned in any order.

Constraints: 1 ≤ words.length ≤ 500, 0 ≤ words[i].length ≤ 8, lowercase English letters, all words distinct.""", pp336,
 [[["ab", "ba", "c", "bac"]], [["", "aba", "xy"]], [["abc", "def"]], [["a"]], [["a", "aa", "aaa", ""]]]
 + [[dwl(ri(5, 40), 0, 5, "ab")] for _ in range(3)] + [[dwl(500, 1, 8, "abc")], [dwl(300, 0, 8, "ab")]], cmp="sorted")

# ---------------- 386 Lexicographical Numbers ----------------
def lex386(n):
    out = []; x = 1
    for _ in range(n):
        out.append(x)
        if x * 10 <= n: x *= 10
        else:
            while x % 10 == 9 or x + 1 > n: x //= 10
            x += 1
    return out
check(lex386, lambda n: sorted(range(1, n + 1), key=str), lambda: [ri(1, 300)])
P(386, "lexicalOrder", [["n", "number"]], "number[]",
"""Return the integers from 1 to `n` sorted as if they were strings (dictionary order of their decimal forms). Aim for O(n) time and O(1) extra space besides the output.

Constraints: 1 ≤ n ≤ 3000.""", lex386,
 [[13], [1], [21], [9], [10], [100], [199], [ri(200, 999)], [2000], [3000]])

# ---------------- 421 Maximum XOR of Two Numbers ----------------
def mx421(nums):
    best = 0
    for b in range(30, -1, -1):
        cand = best | (1 << b); pre = {x >> b for x in nums}
        if any(((cand >> b) ^ p) in pre for p in pre): best = cand
    return best
check(mx421, lambda nums: max(a ^ b for a in nums for b in nums), lambda: [arr(ri(1, 10), 0, ri(1, 2**31 - 1))])
P(421, "findMaximumXOR", [["nums", "number[]"]], "number",
"""Return the largest value of `nums[i] XOR nums[j]` over all pairs of indices `0 ≤ i ≤ j < n`. Aim for better than O(n²).

Constraints: 1 ≤ nums.length ≤ 2500, 0 ≤ nums[i] < 2³¹.""", mx421,
 [[[5, 9, 12, 3]], [[7]], [[8, 8, 1]], [[0, 0]], [[2**31 - 1, 0]], [arr(20, 0, 100)]]
 + [[arr(ri(2, 200), 0, 2**31 - 1)] for _ in range(3)] + [[arr(2500, 0, 2**31 - 1)]])

# ---------------- 440 K-th Smallest in Lexicographical Order ----------------
def kth440(n, k):
    cur = 1; k -= 1
    while k:
        steps, a, b = 0, cur, cur + 1
        while a <= n: steps += min(n + 1, b) - a; a *= 10; b *= 10
        if steps <= k: k -= steps; cur += 1
        else: k -= 1; cur *= 10
    return cur
check(kth440, lambda n, k: sorted(range(1, n + 1), key=str)[k - 1], lambda: (lambda n: [n, ri(1, n)])(ri(1, 500)), 400)
P(440, "findKthNumber", [["n", "number"], ["k", "number"]], "number",
"""Sort the integers from 1 to `n` as strings (dictionary order of their decimal forms) and return the `k`-th one (1-indexed). `n` can be large, so do not build the whole list.

Constraints: 1 ≤ k ≤ n ≤ 10⁹.""", kth440,
 [[15, 4], [1, 1], [100, 3], [10, 10], [1000, 1000], [10**9, 1], [10**9, 10**9], [10**9, 123456789], [987654321, 500000000]]
 + [(lambda n: [n, ri(1, n)])(ri(1, 10**9)) for _ in range(3)])

# ---------------- 527 Word Abbreviation ----------------
def wa527(words):
    n = len(words); res = list(words); groups = defaultdict(list)
    for i, w in enumerate(words): groups[(len(w), w[0], w[-1])].append(i)
    def lcp(a, b):
        k = 0
        while k < len(a) and a[k] == b[k]: k += 1
        return k
    for g in groups.values():
        g.sort(key=lambda i: words[i])
        for t, i in enumerate(g):
            w = words[i]; p = 0
            if t: p = max(p, lcp(w, words[g[t - 1]]))
            if t + 1 < len(g): p = max(p, lcp(w, words[g[t + 1]]))
            p += 1
            if p < len(w) - 2: res[i] = w[:p] + str(len(w) - p - 1) + w[-1]
    return res
def wa527_b(words):
    n = len(words); p = [1] * n
    def ab(i):
        w = words[i]; L = len(w)
        return w if p[i] >= L - 2 else w[:p[i]] + str(L - p[i] - 1) + w[-1]
    while True:
        a = [ab(i) for i in range(n)]; c = Counter(a)
        dup = [i for i in range(n) if c[a[i]] > 1]
        if not dup: return a
        for i in dup: p[i] += 1
check(wa527, wa527_b, lambda: [dwl(ri(1, 10), 2, 9, "ab")], 400)
P(527, "wordsAbbreviation", [["words", "string[]"]], "string[]",
"""Give each word in a list of distinct words the shortest abbreviation by these rules:

1. Start with the abbreviation made of the first character, then the number of characters skipped, then the last character. For example `"abcdef"` becomes `"a4f"`.
2. While two or more words have the same abbreviation, lengthen the kept prefix of every one of those words by one character (`"abcdef"` would become `"ab3f"`, then `"abc2f"`), and check again. Repeat until all abbreviations are distinct.
3. Finally, if a word's abbreviation is not shorter than the word itself, use the word itself.

Return the final abbreviations in the same order as the input.

Constraints: 1 ≤ words.length ≤ 400, 2 ≤ words[i].length ≤ 30, lowercase English letters, all words distinct.""", wa527,
 [[["apple", "ample", "applet", "orange", "ox", "intern", "interval"]], [["abcd", "abed"]], [["banana", "bandana", "cabana"]],
  [["ab"]], [["abcdefghij"]], [["aaaaab", "aaaacb", "aaabbb"]]]
 + [[dwl(ri(5, 40), 2, 10, "ab")] for _ in range(3)] + [[dwl(400, 8, 30, "ab")], [dwl(400, 2, 12, "abc")]])

# ---------------- 588 Design In-Memory File System ----------------
def fs588(ops, args):
    root = {"k": {}, "f": None}; out = []
    def walk(path):
        node = root
        for part in [x for x in path.split("/") if x]:
            if part not in node["k"]: node["k"][part] = {"k": {}, "f": None}
            node = node["k"][part]
        return node
    for op, a in zip(ops, args):
        if op == "ls":
            node = walk(a[0])
            out.append([a[0].split("/")[-1]] if node["f"] is not None else sorted(node["k"]))
        elif op == "mkdir": walk(a[0])
        elif op == "addContentToFile":
            node = walk(a[0]); node["f"] = (node["f"] or "") + a[1]
        elif op == "readContentFromFile": out.append([walk(a[0])["f"]])
    return out
def par(p): return "/" + "/".join(p.split("/")[1:-1]) if p.count("/") > 1 else "/"
def pref(p):
    parts = p.split("/")[1:]; return ["/" + "/".join(parts[:i]) for i in range(1, len(parts) + 1)]
def fs588_b(ops, args):
    dirs = {"/"}; files = {}; out = []
    for op, a in zip(ops, args):
        if op == "mkdir": dirs.update(pref(a[0]))
        elif op == "addContentToFile":
            dirs.update(pref(par(a[0])) if a[0].count("/") > 1 else [])
            files[a[0]] = files.get(a[0], "") + a[1]
        elif op == "readContentFromFile": out.append([files[a[0]]])
        elif op == "ls":
            p = a[0]
            if p in files: out.append([p.split("/")[-1]])
            else: out.append(sorted(x.split("/")[-1] for x in list(dirs) + list(files) if x != "/" and par(x) == p))
    return out
def fs588_case(m, names="abcd", depth=3):
    dirs, files = {"/"}, set()
    ops, args = ["FileSystem"], [[]]
    def rp(): return "/" + "/".join(R.choice(names) for _ in range(ri(1, depth)))
    while len(ops) <= m:
        t = R.random()
        if t < .25:
            p = rp()
            if any(q in files for q in pref(p)): continue
            dirs.update(pref(p)); ops.append("mkdir"); args.append([p])
        elif t < .55:
            p = R.choice(sorted(files)) if files and R.random() < .3 else rp()
            if p in dirs or any(q in files for q in pref(p)[:-1]): continue
            dirs.update(pref(p)[:-1]); files.add(p)
            ops.append("addContentToFile"); args.append([p, word(ri(1, 4), "xyz")])
        elif t < .85:
            p = R.choice(sorted(dirs | files)); ops.append("ls"); args.append([p])
        else:
            if not files: continue
            ops.append("readContentFromFile"); args.append([R.choice(sorted(files))])
    return [ops, args]
check(fs588, fs588_b, lambda: fs588_case(ri(1, 20)))
P(588, "fileSystem", [["ops", "string[]"], ["args", "string[][]"]], "string[][]",
"""Simulate an in-memory file system. Paths are absolute, like `"/a/b/c"`; the root is `"/"`. Operations come in `ops`, with their arguments in `args` at the same index:

- `"FileSystem"`: create a file system containing only the empty root directory. """ + DESIGN + """
- `"ls"`, `[path]`: if `path` is a file, output a list holding just the file's name. If it is a directory, output the names of the files and directories directly inside it, sorted lexicographically.
- `"mkdir"`, `[path]`: create the directory `path`, along with any missing directories on the way. Produces no output.
- `"addContentToFile"`, `[path, content]`: if the file `path` does not exist, create it (with any missing parent directories) holding `content`; otherwise append `content` to its contents. Produces no output.
- `"readContentFromFile"`, `[path]`: output a one-element list holding the file's contents.

Return the outputs of `ls` and `readContentFromFile` in order. Every operation is valid: `ls` and `readContentFromFile` paths exist, no directory is created where a file is, and no file is created where a directory is.

Constraints: 1 ≤ ops.length ≤ 600, names are lowercase letters, paths have depth at most 4, 1 ≤ content.length ≤ 4.""", fs588,
 [[["FileSystem", "ls", "mkdir", "addContentToFile", "ls", "ls", "readContentFromFile", "addContentToFile", "readContentFromFile"],
   [[], ["/"], ["/x/y"], ["/x/y/notes", "hi"], ["/"], ["/x/y/notes"], ["/x/y/notes"], ["/x/y/notes", "yo"], ["/x/y/notes"]]],
  [["FileSystem", "ls"], [[], ["/"]]],
  [["FileSystem", "mkdir", "mkdir", "addContentToFile", "ls"], [[], ["/b"], ["/a"], ["/c", "z"], ["/"]]]]
 + [fs588_case(ri(5, 40)) for _ in range(4)] + [fs588_case(600, "abcde", 4), fs588_case(400, "ab", 4)])

# ---------------- 616 / 758 Bold tags ----------------
def bold_ref(s, words):
    n = len(s); b = [False] * n
    for i in range(n):
        for w in words:
            if w and s.startswith(w, i):
                for j in range(i, i + len(w)): b[j] = True
    out = []
    for i, c in enumerate(s):
        if b[i] and (i == 0 or not b[i - 1]): out.append("<b>")
        out.append(c)
        if b[i] and (i == n - 1 or not b[i + 1]): out.append("</b>")
    return "".join(out)
def bold_b(s, words):
    iv = []
    for w in words:
        st = s.find(w)
        while w and st != -1: iv.append([st, st + len(w)]); st = s.find(w, st + 1)
    iv.sort(); mg = []
    for a, b in iv:
        if mg and a <= mg[-1][1]: mg[-1][1] = max(mg[-1][1], b)
        else: mg.append([a, b])
    out = s
    for a, b in reversed(mg): out = out[:a] + "<b>" + out[a:b] + "</b>" + out[b:]
    return out
def addBoldTag(s, words): return bold_ref(s, words)
check(addBoldTag, bold_b, lambda: [word(ri(1, 15), "ab"), wl(ri(1, 4), 1, 3, "abc")], 400)
def bold_case(n, m, L, abc):
    s = word(n, abc); ws = []
    for _ in range(m):
        if R.random() < .7:
            i = ri(0, n - 1); ws.append(s[i:i + ri(1, L)])
        else: ws.append(word(ri(1, L), abc))
    return [s, ws]
P(616, "addBoldTag", [["s", "string"], ["words", "string[]"]], "string",
"""Mark in bold every character of `s` that is covered by some occurrence of a word from `words` as a substring. Wrap each maximal run of marked characters in a single `<b>` ... `</b>` pair, so two marked stretches that overlap or touch each other share one pair of tags. Return the resulting string.

Constraints: 1 ≤ s.length ≤ 1000, 0 ≤ words.length ≤ 100, 1 ≤ words[i].length ≤ 10, `s` and the words consist of lowercase letters and digits.""", addBoldTag,
 [["xyz12xyz34", ["xyz", "12"]], ["aaabbcc", ["aaa", "aab", "bc"]], ["hello", ["world"]], ["a", ["a"]], ["abc", []], ["aaaa", ["aa"]]]
 + [bold_case(ri(5, 60), ri(1, 8), 4, "ab12") for _ in range(3)] + [bold_case(1000, 100, 6, "ab1"), bold_case(1000, 30, 10, "abc")])

def boldWords(words, s): return bold_ref(s, words)
check(boldWords, lambda w, s: bold_b(s, w), lambda: [wl(ri(0, 4), 1, 3, "abc"), word(ri(1, 15), "ab")], 300)
P(758, "boldWords", [["words", "string[]"], ["s", "string"]], "string",
"""Every occurrence in `s` of a keyword from `words` (as a substring) must be shown in bold. Insert `<b>` and `</b>` tags so that exactly the characters covered by some keyword occurrence are bold, using as few tags as possible: each maximal run of covered characters gets one `<b>` before it and one `</b>` after it. Return the result.

Constraints: 0 ≤ words.length ≤ 50, 1 ≤ words[i].length ≤ 10, 1 ≤ s.length ≤ 500, all strings use lowercase English letters.""", boldWords,
 [[["cd", "de"], "abcdefcd"], [["ab", "bc"], "aabcd"], [["zz"], "abc"], [[], "abc"], [["a"], "aaa"], [["ab", "ba"], "ababab"]]
 + [(lambda c: [c[1][:ri(0, 8)], c[0]])(bold_case(ri(5, 60), 8, 4, "ab")) for _ in range(3)]
 + [(lambda c: [c[1], c[0]])(bold_case(500, 50, 10, "abc")), (lambda c: [c[1], c[0]])(bold_case(500, 20, 3, "abcd"))])

# ---------------- 648 Replace Words ----------------
def rw648(dictionary, sentence):
    root = {}
    for w in dictionary:
        node = root
        for c in w: node = node.setdefault(c, {})
        node["$"] = w
    out = []
    for w in sentence.split(" "):
        node = root; rep = w
        for c in w:
            if c not in node: break
            node = node[c]
            if "$" in node: rep = node["$"]; break
        out.append(rep)
    return " ".join(out)
def rw648_b(dictionary, sentence):
    out = []
    for w in sentence.split(" "):
        c = [r for r in dictionary if w.startswith(r)]
        out.append(min(c, key=len) if c else w)
    return " ".join(out)
def rw_case(d, n, abc="abc"):
    roots = dwl(d, 1, 3, abc)
    return [roots, " ".join(word(ri(1, 7), abc) for _ in range(n))]
check(rw648, rw648_b, lambda: rw_case(ri(1, 5), ri(1, 6)))
P(648, "replaceWords", [["dictionary", "string[]"], ["sentence", "string"]], "string",
"""You are given a list of roots and a sentence of words separated by single spaces. Replace every word that starts with some root by the shortest such root; leave other words unchanged. Return the new sentence.

Constraints: 1 ≤ dictionary.length ≤ 200, 1 ≤ dictionary[i].length ≤ 10, 1 ≤ sentence.length ≤ 6000, all lowercase letters, words separated by single spaces with no leading or trailing space.""", rw648,
 [[["cat", "ca", "dog"], "the cattle and the dogs eat"], [["a", "b"], "apple banana cherry"], [["xyz"], "x xy xyz xyzw"],
  [["abc"], "ab"], [["a", "aa", "aaa"], "aaaa aaa aa a"]]
 + [rw_case(ri(1, 8), ri(1, 20)) for _ in range(3)] + [rw_case(200, 1000, "abcd"), rw_case(50, 1000, "abcdefgh")])

# ---------------- 676 Magic Dictionary ----------------
def md676(ops, args):
    pat = {}; out = []
    for op, a in zip(ops, args):
        if op == "buildDict":
            for w in a:
                for i in range(len(w)):
                    pat.setdefault(w[:i] + "*" + w[i + 1:], Counter())[w[i]] += 1
        elif op == "search":
            w = a[0]; ok = False
            for i in range(len(w)):
                c = pat.get(w[:i] + "*" + w[i + 1:])
                if c and sum(c.values()) - c[w[i]] > 0: ok = True; break
            out.append(ok)
    return out
def md676_b(ops, args):
    D = []; out = []
    for op, a in zip(ops, args):
        if op == "buildDict": D = a
        elif op == "search":
            out.append(any(len(w) == len(a[0]) and sum(x != y for x, y in zip(w, a[0])) == 1 for w in D))
    return out
def md_case(d, m, abc="ab", L=4):
    D = dwl(d, 1, L, abc); ops, args = ["MagicDictionary", "buildDict"], [[], D]
    for _ in range(m):
        w = list(R.choice(D))
        for _ in range(ri(0, 2)): w[ri(0, len(w) - 1)] = R.choice(abc)
        if R.random() < .2: w = list(word(ri(1, L), abc))
        ops.append("search"); args.append(["".join(w)])
    return [ops, args]
check(md676, md676_b, lambda: md_case(ri(1, 6), ri(1, 8)))
P(676, "magicDictionary", [["ops", "string[]"], ["args", "string[][]"]], "boolean[]",
"""Build a dictionary that answers: can you change exactly one character of a word to turn it into a dictionary word? Operations come in `ops`, with their arguments in `args` at the same index:

- `"MagicDictionary"`: create an empty structure. """ + DESIGN + """
- `"buildDict"`, `words`: the argument list itself is the dictionary (distinct words). This is called exactly once, right after the constructor, and produces no output.
- `"search"`, `[word]`: output `true` if changing exactly one character of `word` to a different letter gives a word in the dictionary, otherwise `false`.

Return the outputs of the `search` operations in order.

Constraints: 1 ≤ dictionary size ≤ 300, 1 ≤ word lengths ≤ 10, 1 ≤ number of searches ≤ 500, lowercase English letters.""", md676,
 [[["MagicDictionary", "buildDict", "search", "search", "search", "search"], [[], ["seat", "moon"], ["seat"], ["beat"], ["moan"], ["seats"]]],
  [["MagicDictionary", "buildDict", "search"], [[], ["a"], ["b"]]],
  [["MagicDictionary", "buildDict", "search", "search"], [[], ["ab", "ac"], ["ab"], ["bb"]]]]
 + [md_case(ri(2, 15), ri(5, 30)) for _ in range(4)] + [md_case(300, 500, "abc", 6), md_case(100, 500, "ab", 10)])

# ---------------- 677 Map Sum Pairs ----------------
def ms677(ops, keys, vals):
    root = {"s": 0}; old = {}; out = []
    for op, k, v in zip(ops, keys, vals):
        if op == "insert":
            d = v - old.get(k, 0); old[k] = v; node = root
            for c in k:
                node = node.setdefault(c, {"s": 0}); node["s"] += d
        elif op == "sum":
            node = root
            for c in k:
                if c not in node: node = None; break
                node = node[c]
            out.append(node["s"] if node else 0)
    return out
def ms677_b(ops, keys, vals):
    m = {}; out = []
    for op, k, v in zip(ops, keys, vals):
        if op == "insert": m[k] = v
        elif op == "sum": out.append(sum(x for kk, x in m.items() if kk.startswith(k)))
    return out
def ms_case(m, abc="ab", L=4):
    ops, keys, vals, pool = ["MapSum"], [""], [0], []
    for _ in range(m):
        if R.random() < .5:
            k = pickw(pool, L, abc, .3); pool.append(k); ops.append("insert"); keys.append(k); vals.append(ri(1, 1000))
        else:
            k = pickw(pool, L, abc); k = k[:ri(1, len(k))]; ops.append("sum"); keys.append(k); vals.append(0)
    return [ops, keys, vals]
check(ms677, ms677_b, lambda: ms_case(ri(1, 15)))
P(677, "mapSum", [["ops", "string[]"], ["keys", "string[]"], ["vals", "number[]"]], "number[]",
"""Build a map from string keys to integer values that can sum values by key prefix. Operation `i` is `ops[i]`, with arguments `keys[i]` and `vals[i]`:

- `"MapSum"`: create an empty map (its key is `""` and value `0`). """ + DESIGN + """
- `"insert"`: set the value of key `keys[i]` to `vals[i]`, replacing any earlier value of that key. Produces no output.
- `"sum"`: output the sum of the values of all keys that start with the prefix `keys[i]` (`vals[i]` is `0` and unused).

Return the outputs of the `sum` operations in order.

Constraints: 1 ≤ ops.length ≤ 1000, 1 ≤ keys[i].length ≤ 10 (except the constructor), 1 ≤ inserted value ≤ 1000, lowercase English letters.""", ms677,
 [[["MapSum", "insert", "sum", "insert", "sum", "insert", "sum"], ["", "apple", "ap", "app", "ap", "apple", "ap"], [0, 3, 0, 2, 0, 10, 0]],
  [["MapSum", "sum"], ["", "a"], [0, 0]],
  [["MapSum", "insert", "insert", "sum", "sum"], ["", "b", "ba", "b", "ba"], [0, 4, 6, 0, 0]]]
 + [ms_case(ri(5, 40)) for _ in range(4)] + [ms_case(1000, "abc", 8), ms_case(700, "ab", 10)])

# ---------------- 720 / 1858 Longest word built from prefixes ----------------
def lw_ref(words):
    S = set(words); best = ""
    for w in sorted(S, key=len):
        if all(w[:i] in S for i in range(1, len(w))) and (len(w) > len(best) or w < best): best = w
    return best
def lw_ref2(words):
    root = {};
    for w in words:
        node = root
        for c in w: node = node.setdefault(c, {})
        node["$"] = w
    best = ""; st = [root]
    while st:
        node = st.pop()
        for c, ch in node.items():
            if c != "$" and "$" in ch:
                w = ch["$"]
                if len(w) > len(best) or (len(w) == len(best) and w < best): best = w
                st.append(ch)
    return best
def lw_b(words):
    S = set(words); ok = [w for w in S if all(w[:i] in S for i in range(1, len(w)))]
    return min(ok, key=lambda w: (-len(w), w)) if ok else ""
def lw_case(n, L, abc="abc"):
    S = set()
    for _ in range(n):
        if S and R.random() < .75:
            w = R.choice(sorted(S))
            if len(w) < L: S.add(w + R.choice(abc))
        else: S.add(word(ri(1, 2), abc))
    out = sorted(S); R.shuffle(out); return [out]
check(lw_ref, lw_b, lambda: [wl(ri(1, 8), 1, 4, "ab")], 300)
check(lw_ref2, lw_b, lambda: lw_case(ri(1, 12), 5), 300)
P(720, "longestWord", [["words", "string[]"]], "string",
"""Find the longest word in `words` that can be built one character at a time from other words in the list: every proper non-empty prefix of it (dropping one character at a time from the end) must also be in `words`. A one-letter word always qualifies. If several qualifying words have the greatest length, return the lexicographically smallest. If none qualifies, return the empty string.

Constraints: 1 ≤ words.length ≤ 1000, 1 ≤ words[i].length ≤ 30, lowercase English letters (the list may contain repeats).""", lw_ref,
 [[["b", "ba", "bat", "bath", "bt", "cat"]], [["ox", "oxe", "x", "o"]], [["xy", "xyz"]], [["q"]], [["a", "b", "c"]], [["ab", "a", "ac", "a"]]]
 + [lw_case(ri(5, 40), 6) for _ in range(3)] + [lw_case(1000, 30, "ab"), lw_case(1000, 10, "abcd")])

check(lw_ref2, lw_b, lambda: [dwl(ri(1, 8), 1, 4, "ab")], 300)
P(1858, "longestWord", [["words", "string[]"]], "string",
"""Return the longest string in `words` all of whose prefixes are also in `words` (for example, for `"abc"` the strings `"a"`, `"ab"` and `"abc"` must all be present). If several strings of the greatest length qualify, return the lexicographically smallest one. If none does, return the empty string.

Constraints: 1 ≤ words.length ≤ 2000, 1 ≤ words[i].length ≤ 40, lowercase English letters.""", lw_ref2,
 [[["k", "ki", "kir", "kira", "kiran"]], [["a", "banana", "app", "appl", "ap", "apply", "apple"]], [["abc", "bc", "ab", "qwe"]],
  [["z"]], [["ba", "b", "a", "ab"]], [["abc"]]]
 + [lw_case(ri(5, 40), 6) for _ in range(3)] + [lw_case(2000, 40, "ab"), lw_case(2000, 8, "abcdef")])

# ---------------- 745 Prefix and Suffix Search ----------------
def wf745(words, queries):
    D = {}
    for i, w in enumerate(words):
        for a in range(1, len(w) + 1):
            for b in range(len(w)):
                D[(w[:a], w[b:])] = i
    return [D.get((p, s), -1) for p, s in queries]
def wf745_b(words, queries):
    out = []
    for p, s in queries:
        out.append(max((i for i, w in enumerate(words) if w.startswith(p) and w.endswith(s)), default=-1))
    return out
def wf_case(n, q, abc="ab", L=4):
    ws = wl(n, 1, L, abc); qs = []
    for _ in range(q):
        if R.random() < .7:
            w = R.choice(ws); qs.append([w[:ri(1, len(w))], w[ri(0, len(w) - 1):]])
        else: qs.append([word(ri(1, L), abc), word(ri(1, L), abc)])
    return [ws, qs]
check(wf745, wf745_b, lambda: wf_case(ri(1, 8), ri(1, 8)))
P(745, "wordFilter", [["words", "string[]"], ["queries", "string[][]"]], "number[]",
"""A filter is built once from the list `words`. Then each query `[pref, suff]` asks for the largest index `i` such that `words[i]` starts with `pref` and ends with `suff`, or -1 if there is none. Return the answers in query order. Prefix and suffix may overlap inside the word.

Constraints: 1 ≤ words.length ≤ 700, 1 ≤ words[i].length ≤ 7, 1 ≤ queries.length ≤ 700, 1 ≤ pref.length, suff.length ≤ 7, lowercase English letters.""", wf745,
 [[["stone", "store", "tone"], [["st", "e"], ["sto", "ne"], ["t", "one"], ["s", "x"]]], [["a"], [["a", "a"], ["a", "b"]]],
  [["abab", "aba"], [["ab", "ab"], ["aba", "ba"], ["abab", "b"]]]]
 + [wf_case(ri(3, 30), ri(5, 30)) for _ in range(4)] + [wf_case(700, 700, "abc", 7), wf_case(500, 500, "ab", 7)])

# ---------------- 820 Short Encoding of Words ----------------
def enc820(words):
    S = set(words)
    for w in list(S):
        for k in range(1, len(w)): S.discard(w[k:])
    return sum(len(w) + 1 for w in S)
def enc820_b(words):
    U = set(words)
    return sum(len(w) + 1 for w in U if not any(v != w and v.endswith(w) for v in U))
check(enc820, enc820_b, lambda: [wl(ri(1, 8), 1, 4, "ab")])
P(820, "minimumLengthEncoding", [["words", "string[]"]], "number",
"""Encode a list of words as one reference string `s` that ends with `'#'`, plus an index for each word, so that each word equals the substring of `s` starting at its index and ending just before the next `'#'`. Return the length of the shortest possible reference string.

Constraints: 1 ≤ words.length ≤ 2000, 1 ≤ words[i].length ≤ 7, lowercase English letters.""", enc820,
 [[["lime", "me", "time"]], [["a"]], [["ab", "cd", "b", "d"]], [["abc", "abc"]], [["a", "ba", "cba", "dcba"]], [["x", "y"]]]
 + [[wl(ri(5, 40), 1, 5, "ab")] for _ in range(3)] + [[wl(2000, 1, 7, "abc")], [wl(2000, 1, 7, "ab")]])

# ---------------- 1032 Stream of Characters ----------------
def sc1032(words, letters):
    root = {}; M = 0
    for w in words:
        M = max(M, len(w)); node = root
        for c in reversed(w): node = node.setdefault(c, {})
        node["$"] = 1
    st = []; out = []
    for ch in letters:
        st.append(ch); node = root; ok = False
        for i in range(len(st) - 1, max(-1, len(st) - 1 - M), -1):
            node = node.get(st[i])
            if node is None: break
            if "$" in node: ok = True; break
        out.append(ok)
    return out
def sc1032_b(words, letters):
    s = ""; out = []
    for c in letters: s += c; out.append(any(s.endswith(w) for w in words))
    return out
check(sc1032, sc1032_b, lambda: [wl(ri(1, 5), 1, 4, "ab"), word(ri(1, 20), "abc")])
P(1032, "streamChecker", [["words", "string[]"], ["letters", "string"]], "boolean[]",
"""Letters arrive one at a time, in the order given by `letters`. After each letter arrives, report whether some suffix of everything received so far (including this letter) is equal to one of the strings in `words`. Return the list of answers, one per letter.

Constraints: 1 ≤ words.length ≤ 300, 1 ≤ words[i].length ≤ 20, 1 ≤ letters.length ≤ 3000, lowercase English letters.""", sc1032,
 [[["cd", "f", "kl"], "abcdefghijkl"], [["ab", "ba", "aaab"], "aaabab"], [["z"], "aaa"], [["a"], "a"]]
 + [[wl(ri(1, 10), 1, 4, "ab"), word(ri(10, 60), "ab")] for _ in range(3)]
 + [[wl(300, 1, 20, "ab"), word(2000, "ab")], [wl(200, 1, 5, "abc"), word(1500, "abc")]])

# ---------------- 1065 Index Pairs of a String ----------------
def ip1065(text, words):
    root = {}
    for w in words:
        node = root
        for c in w: node = node.setdefault(c, {})
        node["$"] = 1
    out = []
    for i in range(len(text)):
        node = root
        for j in range(i, len(text)):
            node = node.get(text[j])
            if node is None: break
            if "$" in node: out.append([i, j])
    return out
def ip1065_b(text, words):
    S = set(words); n = len(text)
    return [[i, j] for i in range(n) for j in range(i, n) if text[i:j + 1] in S]
check(ip1065, ip1065_b, lambda: [word(ri(1, 15), "ab"), dwl(ri(1, 4), 1, 3, "abc")])
P(1065, "indexPairs", [["text", "string"], ["words", "string[]"]], "number[][]",
"""Return every pair `[i, j]` such that the substring `text[i..j]` (inclusive) is one of the strings in `words`. Sort the pairs by `i`, and pairs with equal `i` by `j`.

Constraints: 1 ≤ text.length ≤ 100, 1 ≤ words.length ≤ 20, 1 ≤ words[i].length ≤ 50, lowercase English letters, all words distinct.""", ip1065,
 [["thecatsatonthemat", ["cat", "the", "mat", "at"]], ["ababa", ["aba", "ab"]], ["xyz", ["q"]], ["a", ["a"]], ["aaaa", ["a", "aa", "aaa", "aaaa"]]]
 + [[word(ri(5, 40), "ab"), dwl(ri(1, 6), 1, 4, "ab")] for _ in range(3)]
 + [[word(100, "ab"), dwl(20, 1, 8, "ab")], [word(100, "abc"), dwl(20, 1, 4, "abc")]])

# ---------------- 1166 Design File System ----------------
def fs1166(ops, paths, vals):
    root = {}; out = []
    for op, p, v in zip(ops, paths, vals):
        if op == "FileSystem": continue
        parts = p.split("/")[1:]; node = root
        for x in parts[:-1]:
            if x not in node: node = None; break
            node = node[x][1]
        if op == "createPath":
            if node is None or parts[-1] in node: out.append(0)
            else: node[parts[-1]] = [v, {}]; out.append(1)
        else:
            out.append(node[parts[-1]][0] if node is not None and parts[-1] in node else -1)
    return out
def fs1166_b(ops, paths, vals):
    D = {}; out = []
    for op, p, v in zip(ops, paths, vals):
        if op == "createPath":
            q = p[:p.rfind("/")]
            if p in D or (q and q not in D): out.append(0)
            else: D[p] = v; out.append(1)
        elif op == "get": out.append(D.get(p, -1))
    return out
def fs1166_case(m, names="abc", depth=3):
    ex = []; ops, paths, vals = ["FileSystem"], [""], [0]
    def rp(): return "/" + "/".join(R.choice(names) for _ in range(ri(1, depth)))
    for _ in range(m):
        if R.random() < .55:
            p = (R.choice(ex) + "/" + R.choice(names)) if ex and R.random() < .7 else rp()
            if R.random() < .1 and ex: p = R.choice(ex)
            ops.append("createPath"); paths.append(p); vals.append(ri(1, 10**9)); ex.append(p)
        else:
            ops.append("get"); paths.append(R.choice(ex) if ex and R.random() < .7 else rp()); vals.append(0)
    return [ops, paths, vals]
check(fs1166, fs1166_b, lambda: fs1166_case(ri(1, 15)))
P(1166, "fileSystem", [["ops", "string[]"], ["paths", "string[]"], ["vals", "number[]"]], "number[]",
"""Build a store of paths with values. A path is one or more lowercase names, each preceded by `'/'`, like `"/a"` or `"/a/b"`. Operation `i` is `ops[i]` with arguments `paths[i]` and `vals[i]`:

- `"FileSystem"`: create an empty store (its path is `""` and value `0`). """ + DESIGN + """
- `"createPath"`: create `paths[i]` with value `vals[i]`. It succeeds only if the path does not exist yet and its parent path exists (a top-level path like `"/a"` has the root as parent, which always exists). Output `1` on success, `0` otherwise.
- `"get"`: output the value stored at `paths[i]`, or -1 if the path does not exist (`vals[i]` is `0` and unused).

Return all outputs in order.

Constraints: 1 ≤ ops.length ≤ 500, paths have depth at most 6 and names of 1 to 3 lowercase letters, 1 ≤ created value ≤ 10⁹.""", fs1166,
 [[["FileSystem", "createPath", "get", "createPath", "createPath", "get", "get"], ["", "/home", "/home", "/home/me", "/x/y", "/home/me", "/x"], [0, 5, 0, 8, 3, 0, 0]],
  [["FileSystem", "get"], ["", "/a"], [0, 0]],
  [["FileSystem", "createPath", "createPath", "get"], ["", "/a", "/a", "/a"], [0, 1, 2, 0]]]
 + [fs1166_case(ri(5, 40)) for _ in range(4)] + [fs1166_case(500, "abc", 6), fs1166_case(400, ["ab", "cd", "x"], 4)])

# ---------------- 1178 Number of Valid Words for Each Puzzle ----------------
def nv1178(words, puzzles):
    cnt = Counter()
    for w in words:
        m = 0
        for c in w: m |= 1 << (ord(c) - 97)
        cnt[m] += 1
    out = []
    for p in puzzles:
        first = 1 << (ord(p[0]) - 97); rest = 0
        for c in p[1:]: rest |= 1 << (ord(c) - 97)
        sub = rest; tot = 0
        while True:
            tot += cnt.get(sub | first, 0)
            if sub == 0: break
            sub = (sub - 1) & rest
        out.append(tot)
    return out
def nv1178_b(words, puzzles):
    return [sum(1 for w in words if p[0] in w and set(w) <= set(p)) for p in puzzles]
def nv_case(nw, npz, abc="abcdefghij"):
    return [wl(nw, 4, 10, abc), ["".join(R.sample(abc, 7)) for _ in range(npz)]]
check(nv1178, nv1178_b, lambda: nv_case(ri(1, 10), ri(1, 5), "abcdefgh"))
P(1178, "findNumOfValidWords", [["words", "string[]"], ["puzzles", "string[]"]], "number[]",
"""A word is valid for a puzzle when it contains the puzzle's first letter and every letter of the word appears in the puzzle (letters may repeat in the word). For each puzzle, return how many of the words are valid for it.

Constraints: 1 ≤ words.length ≤ 1500, 4 ≤ words[i].length ≤ 10, 1 ≤ puzzles.length ≤ 400, each puzzle has exactly 7 distinct letters, lowercase English letters.""", nv1178,
 [[["able", "bale", "cable", "lace", "ball", "abcde"], ["abcelsx", "lacebdz", "zyxwvut"]], [["aaaa"], ["abcdefg", "bacdefg"]],
  [["abcd", "dcba", "aabb"], ["abcdxyz", "dabcxyz", "cdxyzab"]]]
 + [nv_case(ri(5, 50), ri(3, 20)) for _ in range(4)] + [nv_case(1500, 400), nv_case(1000, 300, "abcdefgh")])

# ---------------- 1233 Remove Sub-Folders ----------------
def rs1233(folder):
    out = []
    for f in sorted(folder):
        if not out or not f.startswith(out[-1] + "/"): out.append(f)
    return out
def rs1233_b(folder):
    return [f for f in folder if not any(g != f and f.startswith(g + "/") for g in folder)]
def rs_case(n, names=("a", "b", "ab", "c"), depth=4):
    S = set()
    for _ in range(n * 3):
        if len(S) >= n: break
        S.add("/" + "/".join(R.choice(names) for _ in range(ri(1, depth))))
    out = sorted(S); R.shuffle(out); return [out]
check(lambda f: sorted(rs1233(f)), lambda f: sorted(rs1233_b(f)), lambda: rs_case(ri(1, 10)))
P(1233, "removeSubfolders", [["folder", "string[]"]], "string[]",
"""You are given distinct folder paths like `"/a/b"`. A folder is a sub-folder of another if its path starts with the other's path followed by `'/'` (so `"/a/bc"` is not a sub-folder of `"/a/b"`). Remove every sub-folder and return the remaining folders in any order.

Constraints: 1 ≤ folder.length ≤ 2000, each path has 1 to 5 names of lowercase letters, all paths distinct.""", rs1233,
 [[["/a", "/a/b", "/c/d", "/c/d/e", "/c/f"]], [["/x", "/x/y/z", "/x/yz"]], [["/a/b", "/a/bc", "/a/b/c"]], [["/q"]]]
 + [rs_case(ri(5, 40)) for _ in range(3)] + [rs_case(2000, ("a", "b", "ab", "c", "dd"), 5), rs_case(1500, ("a", "b"), 5)], cmp="sorted")

# ---------------- 1316 Distinct Echo Substrings ----------------
def de1316(text):
    n = len(text); M = (1 << 61) - 1; B = 131
    h = [0] * (n + 1); pw = [1] * (n + 1)
    for i, c in enumerate(text): h[i + 1] = (h[i] * B + ord(c)) % M; pw[i + 1] = pw[i] * B % M
    seen = set()
    for L in range(1, n // 2 + 1):
        cnt = 0
        for i in range(n - L):
            if text[i] == text[i + L]:
                cnt += 1
                if cnt >= L:
                    s = i - L + 1; seen.add((L, (h[s + L] - h[s] * pw[L]) % M))
            else: cnt = 0
    return len(seen)
def de1316_b(text):
    n = len(text)
    return len({text[i:j] for i in range(n) for j in range(i + 2, n + 1, 2) if text[i:(i + j) // 2] == text[(i + j) // 2:j]})
check(de1316, de1316_b, lambda: [word(ri(1, 25), R.choice(["a", "ab", "abc"]))], 400)
P(1316, "distinctEchoSubstrings", [["text", "string"]], "number",
"""Count the distinct non-empty substrings of `text` that can be written as some string concatenated with itself (`a + a`). Equal substrings at different positions count once.

Constraints: 1 ≤ text.length ≤ 500, lowercase English letters.""", de1316,
 [["abcabcab"], ["aaaa"], ["xyz"], ["a"], ["aa"], ["abab"], [word(40, "ab")], [word(100, "abc")], ["a" * 500], [word(500, "ab")], [word(500, "abcdef")]])

# ---------------- 1698 Number of Distinct Substrings ----------------
def cd1698(s):
    root = {}; cnt = 0
    for i in range(len(s)):
        node = root
        for c in s[i:]:
            if c not in node: node[c] = {}; cnt += 1
            node = node[c]
    return cnt
check(cd1698, lambda s: len({s[i:j] for i in range(len(s)) for j in range(i + 1, len(s) + 1)}), lambda: [word(ri(1, 15), "ab")])
P(1698, "countDistinct", [["s", "string"]], "number",
"""Return the number of distinct non-empty substrings of `s`.

Constraints: 1 ≤ s.length ≤ 500, lowercase English letters.""", cd1698,
 [["abab"], ["aaa"], ["abc"], ["z"], [word(30, "ab")], [word(100, "abc")], ["a" * 500], [word(500, "ab")], [word(400, "abcdefghij")]])

# ---------------- 1707 Maximum XOR With an Element From Array ----------------
def mx1707(nums, queries):
    nums = sorted(nums); order = sorted(range(len(queries)), key=lambda i: queries[i][1])
    root = [None, None]; out = [-1] * len(queries); p = 0; B = 20
    for qi in order:
        x, m = queries[qi]
        while p < len(nums) and nums[p] <= m:
            node = root; v = nums[p]
            for b in range(B - 1, -1, -1):
                t = (v >> b) & 1
                if node[t] is None: node[t] = [None, None]
                node = node[t]
            p += 1
        if p == 0: continue
        node = root; r = 0
        for b in range(B - 1, -1, -1):
            t = ((x >> b) & 1) ^ 1
            if node[t] is not None: r |= 1 << b; node = node[t]
            else: node = node[t ^ 1]
        out[qi] = r
    return out
def mx1707_b(nums, queries):
    return [max((x ^ v for v in nums if v <= m), default=-1) for x, m in queries]
def mx_case(n, q, hi):
    return [arr(n, 0, hi), [[ri(0, hi), ri(0, hi)] for _ in range(q)]]
check(mx1707, mx1707_b, lambda: mx_case(ri(1, 8), ri(1, 8), R.choice([7, 50, 1000])))
P(1707, "maximizeXor", [["nums", "number[]"], ["queries", "number[][]"]], "number[]",
"""For each query `[x, m]`, return the largest value of `x XOR nums[j]` over the elements with `nums[j] ≤ m`. If no element is at most `m`, the answer is -1. Return the answers in query order.

Constraints: 1 ≤ nums.length, queries.length ≤ 800, 0 ≤ nums[j], x, m ≤ 10⁶.""", mx1707,
 [[[0, 1, 2, 3, 4], [[3, 1], [1, 3], [5, 6]]], [[5, 2, 4, 6, 6, 3], [[12, 4], [8, 1], [6, 3]]], [[10], [[7, 9], [7, 10]]]]
 + [mx_case(ri(5, 50), ri(5, 50), 100) for _ in range(3)] + [mx_case(200, 200, 10**6), mx_case(800, 800, 10**6), mx_case(400, 400, 1000)])

# ---------------- 1803 Count Pairs With XOR in a Range ----------------
def cp1803(nums, low, high):
    B = 15
    def below(lim):
        root = [None, None, 0]; tot = 0
        for v in nums:
            node = root
            for b in range(B - 1, -1, -1):
                if node is None: break
                vb = (v >> b) & 1; lb = (lim >> b) & 1
                if lb:
                    if node[vb] is not None: tot += node[vb][2]
                    node = node[vb ^ 1]
                else: node = node[vb]
            node = root
            for b in range(B - 1, -1, -1):
                t = (v >> b) & 1
                if node[t] is None: node[t] = [None, None, 0]
                node = node[t]; node[2] += 1
        return tot
    return below(high + 1) - below(low)
def cp1803_b(nums, low, high):
    n = len(nums); return sum(1 for i in range(n) for j in range(i + 1, n) if low <= nums[i] ^ nums[j] <= high)
def cp_case(n, hi):
    a = ri(1, hi); b = ri(1, hi); return [arr(n, 1, hi), min(a, b), max(a, b)]
check(cp1803, cp1803_b, lambda: cp_case(ri(1, 12), R.choice([7, 30, 20000])))
P(1803, "countPairs", [["nums", "number[]"], ["low", "number"], ["high", "number"]], "number",
"""Count the pairs of indices `(i, j)` with `i < j` such that `low ≤ nums[i] XOR nums[j] ≤ high`. Aim for about O(n log(max)).

Constraints: 1 ≤ nums.length ≤ 4000, 1 ≤ nums[i] ≤ 2·10⁴, 1 ≤ low ≤ high ≤ 2·10⁴.""", cp1803,
 [[[1, 4, 2, 7], 2, 6], [[9, 8, 4, 2, 1], 5, 14], [[5], 1, 1], [[3, 3, 3], 1, 20000], [[1, 2], 3, 3]]
 + [cp_case(ri(5, 60), 100) for _ in range(3)] + [cp_case(4000, 20000), cp_case(3000, 2000)])

# ---------------- 1804 Implement Trie II ----------------
def trie1804(ops, args):
    root = [{}, 0, 0]; out = []   # children, pass count, end count
    for op, a in zip(ops, args):
        if op == "Trie": continue
        w = a[0]
        if op in ("insert", "erase"):
            d = 1 if op == "insert" else -1; node = root
            for c in w:
                if c not in node[0]: node[0][c] = [{}, 0, 0]
                node = node[0][c]; node[1] += d
            node[2] += d; continue
        node = root
        for c in w:
            node = node[0].get(c)
            if node is None: break
        out.append(0 if node is None else (node[2] if op == "countWordsEqualTo" else node[1]))
    return out
def trie1804_b(ops, args):
    C = Counter(); out = []
    for op, a in zip(ops, args):
        if op == "insert": C[a[0]] += 1
        elif op == "erase": C[a[0]] -= 1
        elif op == "countWordsEqualTo": out.append(C[a[0]])
        elif op == "countWordsStartingWith": out.append(sum(v for k, v in C.items() if k.startswith(a[0])))
    return out
def t2_case(m, abc="ab", L=4):
    ops, args, C = ["Trie"], [[]], Counter()
    for _ in range(m):
        t = R.random(); live = [k for k, v in C.items() if v > 0]
        if t < .4: w = pickw(list(C), L, abc, .3); C[w] += 1; op = "insert"
        elif t < .55 and live: w = R.choice(sorted(live)); C[w] -= 1; op = "erase"
        elif t < .78: w = pickw(list(C), L, abc); op = "countWordsEqualTo"
        else: w = pickw(list(C), L, abc); w = w[:ri(1, len(w))]; op = "countWordsStartingWith"
        ops.append(op); args.append([w])
    return [ops, args]
check(trie1804, trie1804_b, lambda: t2_case(ri(1, 20)))
P(1804, "trie", [["ops", "string[]"], ["args", "string[][]"]], "number[]",
"""Implement a trie that stores a multiset of words (the same word can be stored several times). Operations come in `ops`, with their arguments in `args` at the same index:

- `"Trie"`: create an empty trie. """ + DESIGN + """
- `"insert"`, `[word]`: add one copy of `word`. Produces no output.
- `"countWordsEqualTo"`, `[word]`: output how many copies of `word` are stored.
- `"countWordsStartingWith"`, `[prefix]`: output how many stored words (counting copies) start with `prefix`.
- `"erase"`, `[word]`: remove one copy of `word`. At least one copy is always stored when this is called. Produces no output.

Return the outputs of the two counting operations in order.

Constraints: 1 ≤ ops.length ≤ 800, 1 ≤ word.length, prefix.length ≤ 10, lowercase English letters.""", trie1804,
 [[["Trie", "insert", "insert", "countWordsEqualTo", "countWordsStartingWith", "erase", "countWordsEqualTo", "countWordsStartingWith", "erase", "countWordsStartingWith"],
   [[], ["pen"], ["pen"], ["pen"], ["pe"], ["pen"], ["pen"], ["p"], ["pen"], ["p"]]],
  [["Trie", "countWordsEqualTo"], [[], ["a"]]],
  [["Trie", "insert", "insert", "countWordsStartingWith", "countWordsEqualTo"], [[], ["ab"], ["abc"], ["ab"], ["ab"]]]]
 + [t2_case(ri(5, 40)) for _ in range(4)] + [t2_case(800, "abc", 6), t2_case(600, "ab", 10)])

# ---------------- 1938 Maximum Genetic Difference Query ----------------
def mg1938(parents, queries):
    n = len(parents); B = 18; ch = [[] for _ in range(n)]; root = 0
    for v, p in enumerate(parents):
        if p == -1: root = v
        else: ch[p].append(v)
    byn = defaultdict(list)
    for qi, (v, val) in enumerate(queries): byn[v].append(qi)
    out = [0] * len(queries); T = [None, None, 0]
    def upd(v, d):
        node = T
        for b in range(B - 1, -1, -1):
            t = (v >> b) & 1
            if node[t] is None: node[t] = [None, None, 0]
            node = node[t]; node[2] += d
    def best(x):
        node = T; r = 0
        for b in range(B - 1, -1, -1):
            t = ((x >> b) & 1) ^ 1
            if node[t] is not None and node[t][2] > 0: r |= 1 << b; node = node[t]
            else: node = node[t ^ 1]
        return r
    st = [(root, 0)]
    while st:
        v, s = st.pop()
        if s == 0:
            upd(v, 1)
            for qi in byn[v]: out[qi] = best(queries[qi][1])
            st.append((v, 1))
            for c in ch[v]: st.append((c, 0))
        else: upd(v, -1)
    return out
def mg1938_b(parents, queries):
    out = []
    for v, val in queries:
        b = 0
        while v != -1: b = max(b, v ^ val); v = parents[v]
        out.append(b)
    return out
def mg_case(n, q, hi=2 * 10**5):
    perm = list(range(n)); R.shuffle(perm); p = [-1] * n
    for i in range(1, n): p[perm[i]] = perm[ri(max(0, i - 5) if R.random() < .5 else 0, i - 1)]
    return [p, [[ri(0, n - 1), ri(0, hi)] for _ in range(q)]]
check(mg1938, mg1938_b, lambda: mg_case(ri(1, 12), ri(1, 6), 40))
P(1938, "maxGeneticDifference", [["parents", "number[]"], ["queries", "number[][]"]], "number[]",
"""A rooted tree has nodes `0..n-1`; `parents[i]` is the parent of node `i`, and the root has parent -1. Each node's genetic value equals its own number. For each query `[node, val]`, return the largest `val XOR p` where `p` is the genetic value of a node on the path from `node` up to the root (both ends included).

Constraints: 1 ≤ n ≤ 1200, exactly one root, 1 ≤ queries.length ≤ 700, 0 ≤ val ≤ 2·10⁵.""", mg1938,
 [[[-1, 0, 1, 1], [[0, 2], [3, 2], [2, 5]]], [[3, 7, -1, 2, 0, 7, 0, 2], [[4, 6], [1, 15], [0, 5]]], [[-1], [[0, 0], [0, 9]]]]
 + [mg_case(ri(5, 60), ri(5, 30)) for _ in range(3)] + [mg_case(1200, 700), [[-1] + list(range(999)), [[ri(0, 999), ri(0, 2 * 10**5)] for _ in range(600)]]])

# ---------------- 1948 Delete Duplicate Folders ----------------
def ddf1948(paths):
    root = {}
    for p in paths:
        node = root
        for x in p: node = node.setdefault(x, {})
    ser = {}; cnt = Counter()
    def go(node):
        s = "".join("(" + k + go(node[k]) + ")" for k in sorted(node))
        ser[id(node)] = s
        if s: cnt[s] += 1
        return s
    go(root); out = []
    def coll(node, path):
        for k, c in node.items():
            s = ser[id(c)]
            if s and cnt[s] > 1: continue
            out.append(path + [k]); coll(c, path + [k])
    coll(root, [])
    return sorted(out)
def ddf1948_b(paths):
    root = {}
    for p in paths:
        node = root
        for x in p: node = node.setdefault(x, {})
    nodes = []
    def walk(node, path):
        for k, c in node.items(): nodes.append((tuple(path + [k]), c)); walk(c, path + [k])
    walk(root, [])
    def same(a, b): return set(a) == set(b) and all(same(a[k], b[k]) for k in a)
    bad = set()
    for i, (p, a) in enumerate(nodes):
        for j, (q, b) in enumerate(nodes):
            if i != j and a and b and same(a, b): bad.add(p)
    return sorted(list(p) for p in (q for q, _ in nodes) if not any(p[:t] in bad for t in range(1, len(p) + 1)))
def ddf_case(maxn, names="abc", depth=4):
    out = []
    def gen(path, d):
        if len(out) >= maxn: return
        if d < depth:
            for x in names:
                if R.random() < (.65 if d < 2 else .4) and len(out) < maxn:
                    out.append(path + [x]); gen(path + [x], d + 1)
    while not out: gen([], 0)
    R.shuffle(out); return [out]
check(ddf1948, ddf1948_b, lambda: ddf_case(ri(1, 15), "ab", 3), 300)
P(1948, "deleteDuplicateFolder", [["paths", "string[][]"]], "string[][]",
"""Each `paths[i]` is the absolute path of a folder, given as its list of folder names from the top level down; for every listed folder, its parent folder is listed too. Two folders are identical if they have the same non-empty set of direct subfolder names and each pair of same-named subfolders is identical in turn (folder names themselves do not matter, and leaf folders are never identical to anything). Mark every folder that is identical to at least one other folder, then delete all marked folders together with everything inside them, in one round (folders that become identical after the deletion are kept). Return the paths of the remaining folders, in any order.

Constraints: 1 ≤ paths.length ≤ 400, folder names are 1 to 3 lowercase letters, all paths distinct, every listed folder's parent is also listed.""", ddf1948,
 [[[["a"], ["c"], ["d"], ["a", "b"], ["c", "b"], ["d", "a"]]], [[["x"], ["x", "y"], ["x", "y", "z"], ["w"], ["w", "y"], ["w", "y", "z"], ["w", "q"]]],
  [[["a"], ["b"], ["a", "z"], ["b", "z"], ["b", "z", "k"]]]]
 + [ddf_case(ri(5, 30), "ab", 3) for _ in range(4)] + [ddf_case(400, "abc", 5), ddf_case(300, ["ab", "x"], 7)], cmp="sorted")

# ---------------- 2227 Encrypt and Decrypt Strings ----------------
def en2227(keys, values, dictionary, ops, args):
    enc = dict(zip(keys, values))
    def e(w):
        if any(c not in enc for c in w): return None
        return "".join(enc[c] for c in w)
    C = Counter(e(w) for w in dictionary); out = []
    for op, a in zip(ops, args):
        if op == "encrypt":
            r = e(a); out.append("" if r is None else r)
        else: out.append(str(C.get(a, 0)))
    return out
def en2227_b(keys, values, dictionary, ops, args):
    rev = defaultdict(list)
    for k, v in zip(keys, values): rev[v].append(k)
    D = set(dictionary); out = []
    for op, a in zip(ops, args):
        if op == "encrypt":
            out.append("".join(values[keys.index(c)] for c in a) if all(c in keys for c in a) else "")
        else:
            cur = [""]
            for i in range(0, len(a), 2): cur = [s + k for s in cur for k in rev.get(a[i:i + 2], [])]
            out.append(str(sum(1 for s in cur if s in D)))
    return out
def en_case(nk, nd, m, vabc="xy", L=4):
    keys = R.sample("abcdefgh", nk); values = [word(2, vabc) for _ in keys]
    D = dwl(nd, 1, L, "".join(keys) + "z")
    ops, args = [], []
    enc = dict(zip(keys, values))
    for _ in range(m):
        if R.random() < .45: ops.append("encrypt"); args.append(word(ri(1, L), "".join(keys) + ("z" if R.random() < .15 else "")))
        else:
            ops.append("decrypt"); w = R.choice(D)
            args.append("".join(enc.get(c, "xy") for c in w) if R.random() < .7 else word(2 * ri(1, L), vabc))
    return [keys, values, D, ops, args]
check(en2227, en2227_b, lambda: en_case(ri(1, 5), ri(1, 6), ri(1, 8)))
P(2227, "encrypter", [["keys", "string[]"], ["values", "string[]"], ["dictionary", "string[]"], ["ops", "string[]"], ["args", "string[]"]], "string[]",
"""An encrypter maps each character `keys[i]` to the two-letter string `values[i]`. Keys are distinct; values may repeat. `dictionary` is a list of distinct words. Then operation `i` is `ops[i]` with argument `args[i]`:

- `"encrypt"`: replace every character of `args[i]` by its value and output the result. If some character is not among the keys, output `""`.
- `"decrypt"`: output how many words of `dictionary` encrypt to exactly `args[i]`, written as a decimal string (for example `"2"`).

Return all outputs in order.

Constraints: 1 ≤ keys.length ≤ 8, values[i] has length 2, 1 ≤ dictionary.length ≤ 300, 1 ≤ word lengths ≤ 8, 1 ≤ ops.length ≤ 500, decrypt arguments have even length, all lowercase English letters.""", en2227,
 [[["a", "b", "c", "d"], ["ei", "zf", "ei", "am"], ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"], ["encrypt", "decrypt", "encrypt"], ["abcd", "eizfeiam", "abz"]],
  [["a"], ["xx"], ["a", "aa"], ["decrypt", "decrypt", "encrypt"], ["xx", "xxxxxx", "aa"]],
  [["a", "b"], ["pq", "pq"], ["ab", "ba", "bb", "c"], ["decrypt", "encrypt"], ["pqpq", "c"]]]
 + [en_case(ri(2, 6), ri(3, 20), ri(5, 20)) for _ in range(4)] + [en_case(8, 300, 500, "xy", 8), en_case(6, 300, 500, "x", 6)])

# ---------------- 2261 K Divisible Elements Subarrays ----------------
def kd2261(nums, k, p):
    S = set(); n = len(nums)
    for i in range(n):
        c = 0
        for j in range(i, n):
            c += nums[j] % p == 0
            if c > k: break
            S.add(tuple(nums[i:j + 1]))
    return len(S)
def kd2261_b(nums, k, p):
    n = len(nums)
    return len({tuple(nums[i:j]) for i in range(n) for j in range(i + 1, n + 1) if sum(x % p == 0 for x in nums[i:j]) <= k})
def kd_case(n, hi):
    return [arr(n, 1, hi), ri(1, n), ri(1, hi)]
check(kd2261, kd2261_b, lambda: kd_case(ri(1, 10), R.choice([3, 6, 20])))
P(2261, "countDistinct", [["nums", "number[]"], ["k", "number"], ["p", "number"]], "number",
"""Count the distinct non-empty subarrays of `nums` that contain at most `k` elements divisible by `p`. Two subarrays are distinct if they differ in length or in some position's value.

Constraints: 1 ≤ nums.length ≤ 200, 1 ≤ nums[i], p ≤ 200, 1 ≤ k ≤ nums.length.""", kd2261,
 [[[3, 4, 4, 2, 3], 2, 2], [[1, 2, 3], 3, 7], [[5, 5, 5], 1, 5], [[7], 1, 7], [[1, 1, 1, 1], 1, 1]]
 + [kd_case(ri(5, 40), 6) for _ in range(3)] + [kd_case(200, 3), kd_case(200, 200), [[2] * 200, 200, 2]])

# ---------------- 2416 Sum of Prefix Scores ----------------
def sp2416(words):
    root = {}
    for w in words:
        node = root
        for c in w:
            node = node.setdefault(c, {"#": 0}); node["#"] += 1
    out = []
    for w in words:
        node = root; t = 0
        for c in w: node = node[c]; t += node["#"]
        out.append(t)
    return out
def sp2416_b(words):
    return [sum(sum(1 for v in words if v.startswith(w[:i])) for i in range(1, len(w) + 1)) for w in words]
check(sp2416, sp2416_b, lambda: [wl(ri(1, 8), 1, 5, "ab")])
P(2416, "sumPrefixScores", [["words", "string[]"]], "number[]",
"""The score of a string `t` is the number of words in `words` (counted with repeats) that start with `t`. For each `words[i]`, return the sum of the scores of all its non-empty prefixes, including itself.

Constraints: 1 ≤ words.length ≤ 1000, 1 ≤ words[i].length ≤ 30, lowercase English letters.""", sp2416,
 [[["abc", "ab", "b", "bc"]], [["solo"]], [["aa", "aa", "a"]], [["x", "y"]]]
 + [[wl(ri(5, 40), 1, 6, "ab")] for _ in range(3)] + [[wl(800, 1, 30, "ab")], [wl(1000, 5, 12, "abc")]])

# ---------------- 2452 Words Within Two Edits ----------------
def te2452(queries, dictionary):
    D = set(dictionary)
    return [q for q in queries if any(sum(a != b for a, b in zip(q, d)) <= 2 for d in D)]
def te2452_b(queries, dictionary):
    out = []
    for q in queries:
        ok = False
        for d in dictionary:
            diff = [i for i in range(len(q)) if q[i] != d[i]]
            if len(diff) <= 2: ok = True
        if ok: out.append(q)
    return out
def te_case(nq, nd, L, abc="abcd"):
    return [wl(nq, L, L, abc), wl(nd, L, L, abc)]
check(te2452, te2452_b, lambda: (lambda L: te_case(ri(1, 6), ri(1, 6), L, "ab"))(ri(1, 6)))
P(2452, "twoEditWords", [["queries", "string[]"], ["dictionary", "string[]"]], "string[]",
"""All strings in `queries` and `dictionary` have the same length. An edit changes one letter of a word into any other letter. Return the words of `queries` that can be made equal to some dictionary word with at most two edits, keeping their original order (repeats included).

Constraints: 1 ≤ queries.length, dictionary.length ≤ 100, 1 ≤ length ≤ 100, lowercase English letters.""", te2452,
 [[["sand", "bond", "mint", "wave"], ["bend", "mind", "save"]], [["yes"], ["not"]], [["ab", "ab"], ["zz"]], [["q"], ["z"]]]
 + [te_case(ri(5, 20), ri(5, 20), ri(3, 6)) for _ in range(3)] + [te_case(100, 100, 100, "ab"), te_case(100, 100, 8, "abc")])

# ---------------- 3042 / 3045 Count Prefix and Suffix Pairs ----------------
def cps_ref(words):
    root = [{}, 0]; tot = 0
    for w in words:
        node = root; L = len(w)
        for t in range(L):
            node = node[0].get((w[t], w[L - 1 - t]))
            if node is None: break
            tot += node[1]
        node = root
        for t in range(L):
            k = (w[t], w[L - 1 - t])
            if k not in node[0]: node[0][k] = [{}, 0]
            node = node[0][k]
        node[1] += 1
    return tot
def cps_b(words):
    n = len(words)
    return sum(1 for i in range(n) for j in range(i + 1, n) if words[j].startswith(words[i]) and words[j].endswith(words[i]))
def cps_case(n, abc="ab", L=6):
    base = [word(ri(1, 3), abc) for _ in range(4)]; out = []
    for _ in range(n):
        r = R.random(); b = R.choice(base)
        if r < .4: out.append(b + (word(ri(0, 2), abc) + b if R.random() < .7 else ""))
        else: out.append(word(ri(1, L), abc))
    return [out]
def countPrefixSuffixPairs(words): return cps_ref(words)
check(countPrefixSuffixPairs, cps_b, lambda: cps_case(ri(1, 10)), 400)
P(3042, "countPrefixSuffixPairs", [["words", "string[]"]], "number",
"""Count the index pairs `(i, j)` with `i < j` such that `words[i]` is both a prefix and a suffix of `words[j]`.

Constraints: 1 ≤ words.length ≤ 50, 1 ≤ words[i].length ≤ 10, lowercase English letters.""", countPrefixSuffixPairs,
 [[["a", "aba", "ababa", "aa"]], [["pa", "papa", "ma", "mama"]], [["abab", "ab"]], [["x"]], [["a", "a", "a"]]]
 + [cps_case(ri(5, 30)) for _ in range(4)] + [cps_case(50, "ab", 10), [["a" * ri(1, 10) for _ in range(50)]]])

def cps2(words): return cps_ref(words)
P(3045, "countPrefixSuffixPairs", [["words", "string[]"]], "number",
"""Count the index pairs `(i, j)` with `i < j` such that `words[i]` is both a prefix and a suffix of `words[j]`. The list is large, so comparing every pair is too slow.

Constraints: 1 ≤ words.length ≤ 2000, 1 ≤ words[i].length ≤ 12, total length ≤ 20000, lowercase English letters.""", cps2,
 [[["b", "bab", "babab", "bb"]], [["ab", "abxab", "ba"]], [["abc", "abc", "abc"]], [["q"]], [["aa", "a"]]]
 + [cps_case(ri(20, 100)) for _ in range(3)] + [cps_case(2000, "ab", 12), [["a" * ri(1, 12) for _ in range(1500)]]])

# ---------------- 3043 Longest Common Prefix between two arrays ----------------
def lcp3043(arr1, arr2):
    S = set()
    for x in arr1:
        while x: S.add(x); x //= 10
    best = 0
    for y in arr2:
        while y and y not in S: y //= 10
        if y: best = max(best, len(str(y)))
    return best
def lcp3043_b(arr1, arr2):
    best = 0
    for x in arr1:
        for y in arr2:
            a, b = str(x), str(y); k = 0
            while k < min(len(a), len(b)) and a[k] == b[k]: k += 1
            best = max(best, k)
    return best
def l43_case(n, m, hi):
    base = ri(1, hi)
    def g(): return ri(1, hi) if R.random() < .7 else int(str(base)[:ri(1, len(str(base)))] + str(ri(0, 999)))
    return [[min(g(), 10**8) for _ in range(n)], [min(g(), 10**8) for _ in range(m)]]
check(lcp3043, lcp3043_b, lambda: l43_case(ri(1, 6), ri(1, 6), R.choice([100, 10**5, 10**8])))
P(3043, "longestCommonPrefix", [["arr1", "number[]"], ["arr2", "number[]"]], "number",
"""Treat positive integers as their decimal digit strings. A common prefix of two integers is a leading digit sequence they share (for example, 5655 and 56554 share 565; 123 and 456 share nothing). Over all pairs `(x, y)` with `x` from `arr1` and `y` from `arr2`, return the length of the longest common prefix, or 0 if no pair shares one.

Constraints: 1 ≤ arr1.length, arr2.length ≤ 1000, 1 ≤ arr1[i], arr2[i] ≤ 10⁸.""", lcp3043,
 [[[1, 10, 100], [1000]], [[1, 2, 3], [4, 4, 4]], [[5655, 359], [56554, 3]], [[100000000], [100000000]], [[9], [1]]]
 + [l43_case(ri(5, 30), ri(5, 30), 10**5) for _ in range(3)] + [l43_case(1000, 1000, 10**8), l43_case(1000, 800, 10**6)])

# ---------------- 3076 Shortest Uncommon Substring ----------------
def su3076(arr):
    own = defaultdict(set)
    for i, s in enumerate(arr):
        for a in range(len(s)):
            for b in range(a + 1, len(s) + 1): own[s[a:b]].add(i)
    out = []
    for i, s in enumerate(arr):
        ans = ""
        for L in range(1, len(s) + 1):
            c = sorted({s[a:a + L] for a in range(len(s) - L + 1) if len(own[s[a:a + L]]) == 1})
            if c: ans = c[0]; break
        out.append(ans)
    return out
def su3076_b(arr):
    out = []
    for i, s in enumerate(arr):
        subs = sorted({s[a:b] for a in range(len(s)) for b in range(a + 1, len(s) + 1)}, key=lambda t: (len(t), t))
        out.append(next((t for t in subs if not any(t in arr[j] for j in range(len(arr)) if j != i)), ""))
    return out
check(su3076, su3076_b, lambda: [wl(ri(2, 5), 1, 5, "ab")])
P(3076, "shortestSubstrings", [["arr", "string[]"]], "string[]",
"""For each `arr[i]`, find the shortest non-empty substring of it that does not occur as a substring of any other string in `arr` (other indices only; equal strings at other indices count). If several substrings have that shortest length, take the lexicographically smallest. If none exists, use the empty string. Return the results in order.

Constraints: 2 ≤ arr.length ≤ 100, 1 ≤ arr[i].length ≤ 20, lowercase English letters.""", su3076,
 [[["cab", "ad", "bad", "c"]], [["abc", "bcd", "abcd"]], [["aa", "aa"]], [["x", "y"]], [["ab", "ba", "aba"]]]
 + [[wl(ri(3, 15), 1, 8, "ab")] for _ in range(3)] + [[wl(100, 10, 20, "abc")], [wl(100, 1, 20, "ab")]])

# ---------------- 3093 Longest Common Suffix Queries ----------------
def sq3093(wordsContainer, wordsQuery):
    def better(i, j): return j is None or (len(wordsContainer[i]), i) < (len(wordsContainer[j]), j)
    root = [{}, None]
    for i, w in enumerate(wordsContainer):
        node = root
        if better(i, node[1]): node[1] = i
        for c in reversed(w):
            if c not in node[0]: node[0][c] = [{}, None]
            node = node[0][c]
            if better(i, node[1]): node[1] = i
    out = []
    for q in wordsQuery:
        node = root
        for c in reversed(q):
            if c not in node[0]: break
            node = node[0][c]
        out.append(node[1])
    return out
def sq3093_b(wordsContainer, wordsQuery):
    def cs(a, b):
        k = 0
        while k < min(len(a), len(b)) and a[-1 - k] == b[-1 - k]: k += 1
        return k
    return [min(range(len(wordsContainer)), key=lambda i: (-cs(wordsContainer[i], q), len(wordsContainer[i]), i)) for q in wordsQuery]
check(sq3093, sq3093_b, lambda: [wl(ri(1, 6), 1, 5, "ab"), wl(ri(1, 6), 1, 5, "abc")])
P(3093, "stringIndices", [["wordsContainer", "string[]"], ["wordsQuery", "string[]"]], "number[]",
"""For each query word, find the string in `wordsContainer` that shares the longest common suffix with it. If several share that longest suffix (possibly of length 0), pick the shortest one, and among equally short ones the one with the smallest index. Return the chosen indices in query order.

Constraints: 1 ≤ wordsContainer.length, wordsQuery.length ≤ 800, 1 ≤ string lengths ≤ 12, lowercase English letters.""", sq3093,
 [[["abcd", "bcd", "xbcd"], ["cd", "bcd", "xyz"]], [["abcdefgh", "poiuygh", "ghghgh"], ["gh", "acbfgh", "acbfegh"]], [["a"], ["b"]], [["ba", "a", "ca"], ["xa", "zz"]]]
 + [[wl(ri(3, 20), 1, 6, "ab"), wl(ri(3, 20), 1, 6, "abc")] for _ in range(3)]
 + [[wl(800, 1, 12, "ab"), wl(800, 1, 12, "ab")], [wl(700, 3, 10, "abc"), wl(700, 1, 12, "abc")]])

# ---------------- 3485 LCP of K Strings After Removal ----------------
def lk3485(words, k):
    n = len(words)
    if n - 1 < k: return [0] * n
    root = [{}, 0]; paths = []
    for w in words:
        node = root; pth = []
        for c in w:
            if c not in node[0]: node[0][c] = [{}, 0]
            node = node[0][c]; node[1] += 1; pth.append(node)
        paths.append(pth)
    c = Counter()   # depth -> nodes with count >= k
    st = [(root, 0)]
    while st:
        node, d = st.pop()
        for ch in node[0].values():
            if ch[1] >= k: c[d + 1] += 1; st.append((ch, d + 1))
    D1 = max(c) if c else 0
    D2 = max([d for d in c if c[d] >= 2], default=0)
    out = []
    for pth in paths:
        ans = D2
        for d in range(D1, D2, -1):
            if not (d <= len(pth) and pth[d - 1][1] == k): ans = d; break
        out.append(ans)
    return out
def lk3485_b(words, k):
    out = []
    for i in range(len(words)):
        rest = words[:i] + words[i + 1:]; best = 0
        if len(rest) >= k:
            cnt = Counter(w[:L] for w in rest for L in range(1, len(w) + 1))
            best = max([len(p) for p, v in cnt.items() if v >= k], default=0)
        out.append(best)
    return out
check(lk3485, lk3485_b, lambda: (lambda ws: [ws, ri(1, len(ws))])(wl(ri(1, 8), 1, 5, "ab")), 500)
P(3485, "longestCommonPrefix", [["words", "string[]"], ["k", "number"]], "number[]",
"""For each index `i`, remove `words[i]` from the list, then choose any `k` of the remaining strings (at distinct indices) so that their longest common prefix is as long as possible. `answer[i]` is that length, or 0 if fewer than `k` strings remain. Return `answer`.

Constraints: 1 ≤ k ≤ words.length ≤ 800, 1 ≤ words[i].length ≤ 20, lowercase English letters.""", lk3485,
 [[["jump", "run", "run", "jump", "run"], 2], [["dog", "racer", "car"], 2], [["abc"], 1], [["ab", "ab"], 1], [["aaa", "aab", "aac", "b"], 3]]
 + [(lambda ws: [ws, ri(1, 4)])(wl(ri(5, 30), 1, 6, "ab")) for _ in range(3)]
 + [[wl(800, 1, 20, "ab"), 5], [wl(600, 1, 20, "abc"), 1], [wl(600, 3, 12, "ab"), 200]])

# ---------------- 3491 Phone Number Prefix ----------------
def ph3491(numbers):
    s = sorted(numbers)
    return not any(s[i + 1].startswith(s[i]) for i in range(len(s) - 1))
def ph3491_b(numbers):
    return not any(i != j and b.startswith(a) for i, a in enumerate(numbers) for j, b in enumerate(numbers))
def ph_case(n, L):
    S = set()
    while len(S) < n: S.add(word(ri(1, L), "0123456789" if L > 3 else "012"))
    out = sorted(S); R.shuffle(out); return [out]
check(ph3491, ph3491_b, lambda: ph_case(ri(1, 6), 3))
P(3491, "phonePrefix", [["numbers", "string[]"]], "boolean",
"""You are given distinct phone numbers as digit strings. Return `true` if no number is a prefix of another number in the list, otherwise `false`.

Constraints: 1 ≤ numbers.length ≤ 1500, 1 ≤ numbers[i].length ≤ 10, digits only, all numbers distinct.""", ph3491,
 [[["1", "23", "456"]], [["911", "91125", "555"]], [["7"]], [["12", "21"]], [["0", "00"]]]
 + [ph_case(ri(3, 15), 3) for _ in range(3)] + [ph_case(1500, 10), [[str(10**6 + i) for i in range(1500)]], ph_case(500, 4)])

# ---------------- 3597 Partition String ----------------
def ps3597(s):
    seen = set(); out = []; cur = ""
    for c in s:
        cur += c
        if cur not in seen: seen.add(cur); out.append(cur); cur = ""
    return out
def ps3597_b(s):
    out = []; i = 0
    while i < len(s):
        j = i + 1
        while j <= len(s) and s[i:j] in out: j += 1
        if j > len(s): break
        out.append(s[i:j]); i = j
    return out
check(ps3597, ps3597_b, lambda: [word(ri(1, 30), R.choice(["a", "ab", "abc"]))])
P(3597, "partitionString", [["s", "string"]], "string[]",
"""Split `s` greedily from left to right. Start an empty current segment; take the next character and append it to the segment. If the segment has not been produced before, record it as a new segment and start a fresh empty one; otherwise keep extending it. When the string ends, discard an unfinished segment (one that was already produced before). Return the recorded segments in order.

Constraints: 1 ≤ s.length ≤ 5000, lowercase English letters.""", ps3597,
 [["abbccccd"], ["aaaa"], ["abc"], ["z"], ["aab"]] + [[word(ri(10, 60), "ab")] for _ in range(3)]
 + [["a" * 5000], [word(5000, "ab")], [word(3000, "abcdefghijklmnopqrstuvwxyz")]])

# ---------------- 3632 Subarrays with XOR at Least K ----------------
def cx3632(nums, k):
    B = 31; root = [None, None, 0]; tot = 0
    def ins(v):
        node = root
        for b in range(B - 1, -1, -1):
            t = (v >> b) & 1
            if node[t] is None: node[t] = [None, None, 0]
            node = node[t]; node[2] += 1
    ins(0); x = 0
    for v in nums:
        x ^= v; node = root
        for b in range(B - 1, -1, -1):
            xb = (x >> b) & 1; kb = (k >> b) & 1
            if kb == 0:
                if node[xb ^ 1] is not None: tot += node[xb ^ 1][2]
                node = node[xb]
            else: node = node[xb ^ 1]
            if node is None: break
        else: tot += node[2]
        ins(x)
    return tot
def cx3632_b(nums, k):
    n = len(nums); tot = 0
    for i in range(n):
        x = 0
        for j in range(i, n):
            x ^= nums[j]; tot += x >= k
    return tot
check(cx3632, cx3632_b, lambda: (lambda hi: [arr(ri(1, 12), 0, hi), ri(0, hi)])(R.choice([3, 15, 1000, 2**30 - 1])), 400)
P(3632, "countXorSubarrays", [["nums", "number[]"], ["k", "number"]], "number",
"""Count the non-empty subarrays of `nums` whose bitwise XOR of all elements is greater than or equal to `k`. Aim for better than O(n²).

Constraints: 1 ≤ nums.length ≤ 2000, 0 ≤ nums[i], k < 2³⁰.""", cx3632,
 [[[3, 1, 2, 3], 2], [[0, 0, 0], 0], [[5], 6], [[7, 7], 7], [[1, 2, 4, 8], 9]]
 + [[arr(ri(5, 60), 0, 15), ri(0, 15)] for _ in range(3)] + [[arr(2000, 0, 2**30 - 1), ri(0, 2**30 - 1)], [arr(2000, 0, 63), 32]])

dump(__file__)

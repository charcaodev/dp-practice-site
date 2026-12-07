from pk import *
from fractions import Fraction

def cuts(s):
    """brute helper: every way to split s into contiguous non-empty pieces (bitmask over the gaps)"""
    n = len(s)
    for m in range(1 << max(n - 1, 0)):
        parts, st = [], 0
        for i in range(n - 1):
            if m >> i & 1: parts.append(s[st:i + 1]); st = i + 1
        parts.append(s[st:])
        yield parts

def nolead(t):
    return t == "0" or not t.startswith("0")

# ---------------- 681 Next Closest Time ----------------
def next_closest(time):
    digs = sorted(set(time.replace(":", "")))
    cur = int(time[:2]) * 60 + int(time[3:])
    best = None
    def go(acc):
        nonlocal best
        if len(acc) == 4:
            h, m = int(acc[:2]), int(acc[2:])
            if h < 24 and m < 60:
                d = (h * 60 + m - cur) % 1440 or 1440
                if best is None or d < best[0]: best = (d, acc)
            return
        for c in digs: go(acc + c)
    go("")
    return best[1][:2] + ":" + best[1][2:]
def next_closest_b(time):
    allowed = set(time.replace(":", ""))
    cur = int(time[:2]) * 60 + int(time[3:])
    for d in range(1, 1441):
        t = (cur + d) % 1440
        s = "%02d:%02d" % (t // 60, t % 60)
        if set(s.replace(":", "")) <= allowed: return s
def rtime():
    if R.random() < .5:
        return "%02d:%02d" % (ri(0, 23), ri(0, 59))
    while True:
        ds = R.sample("0123456789", ri(1, 3)); s = "".join(R.choice(ds) for _ in range(4))
        if int(s[:2]) < 24 and int(s[2:]) < 60: return s[:2] + ":" + s[2:]
check(next_closest, next_closest_b, lambda: [rtime()], 400)

P(681, "nextClosestTime", [["time", "string"]], "string",
"""You are given a valid 24-hour clock time `time` in the form `"HH:MM"` (from `"00:00"` to `"23:59"`).

Build the next time, strictly later on the clock, whose four digits are all digits that appear in `time`. Each digit may be reused any number of times. The clock wraps around after `"23:59"`, so the next time may be on the following day. If no other time can be built, the answer is `time` itself (a full day later).

Return the answer in the same `"HH:MM"` form.

Constraints: `time` is a valid time `"HH:MM"` with 00 ≤ HH ≤ 23 and 00 ≤ MM ≤ 59.""", next_closest,
 [["13:55"], ["23:49"], ["22:22"], ["00:00"], ["17:38"], ["20:48"], ["11:11"], ["01:32"], ["23:58"], ["12:09"]]
 + [[rtime()] for _ in range(8)])

# ---------------- 2048 Next Greater Numerically Balanced Number ----------------
def _balanced_list():
    out = []
    def go(d, used, cnt):   # choose a multiset of digits d..9 with digit d used d times
        if d == 10:
            if 0 < used <= 7:
                ms = []
                for k in range(1, 10):
                    if cnt[k]: ms += [str(k)] * k
                for p in set(permutations(ms)): out.append(int("".join(p)))
            return
        go(d + 1, used, cnt)
        if used + d <= 7:
            cnt[d] = 1; go(d + 1, used + d, cnt); cnt[d] = 0
    go(1, 0, [0] * 10)
    return sorted(out)
BAL = _balanced_list()
def next_bal(n):
    return BAL[bisect.bisect_right(BAL, n)]
def is_bal(x):
    c = Counter(str(x))
    return all(int(k) == v for k, v in c.items())
def next_bal_b(n):
    x = n + 1
    while not is_bal(x): x += 1
    return x
check(next_bal, next_bal_b, lambda: [ri(0, 10 ** ri(0, 5))], 200)
assert next_bal(10 ** 6) == 1224444

P(2048, "nextBeautifulNumber", [["n", "number"]], "number",
"""Call a positive integer *balanced* if, for every digit `d` that appears in its decimal form, `d` appears exactly `d` times. For example 22, 1333 and 4444 are balanced, while 23 and 13333 are not. No balanced number contains the digit 0.

Given `n`, return the smallest balanced number that is strictly greater than `n`.

Constraints: 0 ≤ n ≤ 10⁶.""", next_bal,
 [[25], [1400], [4000], [0], [22], [10 ** 6], [999999], [666665], [122], [55554]]
 + [[ri(0, 10 ** 6)] for _ in range(8)])

# ---------------- 93 Restore IP Addresses ----------------
def restore_ip(s):
    res = []
    def go(i, parts):
        if len(parts) == 4:
            if i == len(s): res.append(".".join(parts))
            return
        rest = 4 - len(parts)
        if not (rest <= len(s) - i <= 3 * rest): return
        for l in range(1, 4):
            t = s[i:i + l]
            if len(t) < l: break
            if (l > 1 and t[0] == "0") or int(t) > 255: break
            go(i + l, parts + [t])
    go(0, [])
    return res
def restore_ip_b(s):
    out = []
    for p in cuts(s):
        if len(p) == 4 and all(len(t) <= 3 and nolead(t) and int(t) <= 255 for t in p):
            out.append(".".join(p))
    return sorted(out)
def ipgen():
    if R.random() < .5:
        return "".join(str(ri(0, 255)) for _ in range(4))
    return word(ri(1, 13), "0123456789" if R.random() < .5 else "0125")
check(lambda s: sorted(restore_ip(s)), restore_ip_b, lambda: [ipgen()], 300)

P(93, "restoreIpAddresses", [["s", "string"]], "string[]",
"""An IPv4 address is four integers from 0 to 255 joined by dots, such as `"10.0.12.255"`. Each of the four parts is written without leading zeros: `"0"` is allowed, but `"00"` or `"012"` are not.

You are given a string `s` of digits. Insert exactly three dots into `s` (without changing, reordering or removing any digit) so that the result is a valid IPv4 address. Return all addresses that can be formed this way, in any order.

Constraints: 1 ≤ s.length ≤ 20, `s` consists of digits only.""", restore_ip,
 [["19216801"], ["1000"], ["202530"], ["1"], ["255255255255"], ["256256256256"], ["010010"], ["1111"],
  ["11111111111111111111"], ["1921680"], ["2552552551"], ["000256"]]
 + [[ipgen()] for _ in range(6)], cmp="sorted")

# ---------------- 306 Additive Number ----------------
def additive(num):
    n = len(num)
    for i in range(1, n):
        if num[0] == "0" and i > 1: break
        for j in range(i + 1, n):
            if num[i] == "0" and j > i + 1: break
            a, b, k = int(num[:i]), int(num[i:j]), j
            while k < n:
                c = str(a + b)
                if not num.startswith(c, k): break
                k += len(c); a, b = b, int(c)
            if k == n and k > j: return True
    return False
def additive_b(num):
    for p in cuts(num):
        if len(p) >= 3 and all(map(nolead, p)) and \
           all(int(p[k]) == int(p[k - 1]) + int(p[k - 2]) for k in range(2, len(p))):
            return True
    return False
def addgen(maxlen, big=False):
    if R.random() < .5:
        a, b = (ri(0, 10 ** ri(1, 8)), ri(0, 10 ** ri(1, 8))) if big else (ri(0, 30), ri(0, 30))
        s = str(a) + str(b)
        while True:
            a, b = b, a + b
            if len(s) + len(str(b)) > maxlen: break
            s += str(b)
        if R.random() < .4:
            k = ri(0, len(s) - 1); s = s[:k] + str(ri(0, 9)) + s[k + 1:]
        return s
    return word(ri(1, maxlen), "0123456789" if R.random() < .5 else "0112")
check(additive, additive_b, lambda: [addgen(12)], 400)

P(306, "isAdditiveNumber", [["num", "string"]], "boolean",
"""A string of digits is *additive* if it can be cut into a sequence of at least three numbers where every number after the first two equals the sum of the two numbers just before it.

The pieces are read as decimal numbers and may not have leading zeros: a piece `"0"` is fine, but `"03"` is not. For example `"112358"` is additive (1, 1, 2, 3, 5, 8), and so is `"199100199"` (1, 99, 100, 199).

Given `num`, return `true` if it is additive and `false` otherwise.

Constraints: 1 ≤ num.length ≤ 35, `num` consists of digits only.""", additive,
 [["123581321"], ["1910111201"], ["1124"], ["000"], ["101"], ["0235813"], ["1"], ["11235813213455890144"],
  ["12122436"], ["99999999999999999991999999999999999998"[:35]], ["211738"], ["198019823962"]]
 + [[addgen(35, True)] for _ in range(6)] + [[addgen(35)] for _ in range(4)])

# ---------------- 842 Split Array into Fibonacci Sequence ----------------
LIM = 2 ** 31
def split_fib(num):
    n = len(num)
    for i in range(1, min(10, n) + 1):
        if num[0] == "0" and i > 1: break
        for j in range(i + 1, min(i + 10, n) + 1):
            if num[i] == "0" and j > i + 1: break
            seq = [int(num[:i]), int(num[i:j])]
            if seq[0] >= LIM or seq[1] >= LIM: continue
            k = j
            while k < n:
                c = seq[-1] + seq[-2]
                if c >= LIM: break
                t = str(c)
                if not num.startswith(t, k): break
                seq.append(c); k += len(t)
            if k == n and len(seq) >= 3: return seq
    return []
def split_fib_b(num):
    best = None
    for p in cuts(num):
        if len(p) >= 3 and all(map(nolead, p)) and all(int(t) < LIM for t in p) and \
           all(int(p[k]) == int(p[k - 1]) + int(p[k - 2]) for k in range(2, len(p))):
            key = (len(p[0]), len(p[1]))
            if best is None or key < best[0]: best = (key, [int(t) for t in p])
    return best[1] if best else []
def fibgen(maxlen, big=False):
    if R.random() < .6:
        a, b = (ri(0, 10 ** ri(1, 9)), ri(0, 10 ** ri(1, 9))) if big else (ri(0, 20), ri(0, 20))
        s = str(a) + str(b)
        while True:
            a, b = b, a + b
            if len(s) + len(str(b)) > maxlen: break
            s += str(b)
        if R.random() < .3:
            k = ri(0, len(s) - 1); s = s[:k] + str(ri(0, 9)) + s[k + 1:]
        return s
    return word(ri(1, maxlen), "0123456789" if R.random() < .5 else "0112")
check(split_fib, split_fib_b, lambda: [fibgen(12)], 400)

def fib_str(a, b, cnt):
    s = [a, b]
    while len(s) < cnt: s.append(s[-1] + s[-2])
    return "".join(map(str, s))

P(842, "splitIntoFibonacci", [["num", "string"]], "number[]",
"""Cut the digit string `num` into a sequence of numbers `f[0], f[1], ..., f[k-1]` with:
- `k ≥ 3`;
- every piece read as a decimal number with no leading zeros (`"0"` is allowed, `"07"` is not);
- every number satisfies `0 ≤ f[i] < 2³¹`;
- `f[i] + f[i+1] == f[i+2]` for every valid `i`.

Once the first two pieces are chosen, the rest of the sequence is forced. Among all valid cuts, choose the one whose first piece has the fewest digits; if several remain, the one whose second piece has the fewest digits. Return that sequence as a list of numbers, or an empty list if `num` cannot be cut this way.

Constraints: 1 ≤ num.length ≤ 200, `num` consists of digits only.""", split_fib,
 [["2020406"], ["11011"], ["0235"], ["000000"], ["123456579"], ["11235813"], ["1"], ["5510152540"],
  [fib_str(0, 1, 40)], [fib_str(1, 1, 39) + "1"], [fib_str(10 ** 9, 1147483647, 3)], [fib_str(10 ** 9, 1147483648, 3)], ["0" * 200], [fib_str(123456789, 987654321, 3)],
  [fib_str(1, 2, 30)]]
 + [[fibgen(200, True)] for _ in range(4)] + [[fibgen(200)] for _ in range(3)])

# ---------------- 1593 Split a String Into the Max Number of Unique Substrings ----------------
def max_unique(s):
    n, best, seen = len(s), 0, set()
    def go(i):
        nonlocal best
        if len(seen) + (n - i) <= best: return
        if i == n: best = max(best, len(seen)); return
        for j in range(i + 1, n + 1):
            t = s[i:j]
            if t not in seen:
                seen.add(t); go(j); seen.discard(t)
    go(0)
    return best
def max_unique_b(s):
    return max(len(p) for p in cuts(s) if len(set(p)) == len(p))
check(max_unique, max_unique_b, lambda: [word(ri(1, 11), R.choice(["ab", "abc", "a", "abcd"]))], 300)

P(1593, "maxUniqueSplit", [["s", "string"]], "number",
"""Cut the string `s` into non-empty contiguous pieces so that no two pieces are equal. Return the largest number of pieces such a cut can have.

Constraints: 1 ≤ s.length ≤ 16, `s` consists of lowercase English letters.""", max_unique,
 [["abcabcc"], ["aab"], ["bb"], ["a"], ["abcdefghijklmnop"], ["a" * 16], ["abababababababab"],
  ["aabbaabbaabbaabb"], ["abcabcabcabcabca"]]
 + [[word(16, R.choice(["ab", "abc", "abcd"]))] for _ in range(6)] + [[word(ri(1, 15), "abc")] for _ in range(2)])

# ---------------- 1849 Splitting a String Into Descending Consecutive Values ----------------
def split_desc(s):
    n = len(s)
    def go(i, prev):
        if i == n: return True
        v = 0
        for j in range(i, n):
            v = v * 10 + int(s[j])
            if v == prev - 1 and go(j + 1, v): return True
            if v >= prev: break
        return False
    v = 0
    for j in range(n - 1):
        v = v * 10 + int(s[j])
        if go(j + 1, v): return True
    return False
def split_desc_b(s):
    for p in cuts(s):
        if len(p) >= 2 and all(int(p[k - 1]) - int(p[k]) == 1 for k in range(1, len(p))):
            return True
    return False
def descgen(maxlen):
    if R.random() < .5:
        v = ri(1, 10 ** ri(1, 6)); s = ""
        while v >= 0 and len(s) + len(str(v)) <= maxlen:
            s += "0" * (R.random() < .2) + str(v); v -= 1
            if R.random() < .2: break
        s = s[:maxlen]
        if s and R.random() < .3:
            k = ri(0, len(s) - 1); s = s[:k] + str(ri(0, 9)) + s[k + 1:]
        return s or "1"
    return word(ri(1, maxlen), "0123456789" if R.random() < .5 else "0019")
check(split_desc, split_desc_b, lambda: [descgen(12)], 400)

P(1849, "splitString", [["s", "string"]], "boolean",
"""You are given a string `s` of digits. Decide whether `s` can be cut into **two or more** non-empty contiguous pieces whose numeric values, read left to right, strictly decrease by exactly 1 from each piece to the next.

Pieces are read as plain decimal numbers, so leading zeros are allowed: `"007"` has value 7 and `"00"` has value 0. For example `"0090089"` can be cut as `"0090"`, `"089"` (90, 89).

Return `true` if such a cut exists, otherwise `false`.

Constraints: 1 ≤ s.length ≤ 20, `s` consists of digits only.""", split_desc,
 [["100099"], ["2019"], ["7008"], ["10009998"], ["0090089"], ["1"], ["10"], ["00000000000000000000"],
  ["99999999999999999999"], ["1000000000999999999"], ["4321"], ["200100"], ["01"]]
 + [[descgen(20)] for _ in range(7)])

# ---------------- 816 Ambiguous Coordinates ----------------
def ambiguous(s):
    def forms(t):
        out = []
        for k in range(1, len(t) + 1):
            a, b = t[:k], t[k:]
            if (a.startswith("0") and a != "0") or b.endswith("0"): continue
            out.append(a + ("." + b if b else ""))
        return out
    d = s[1:-1]; res = []
    for i in range(1, len(d)):
        for x in forms(d[:i]):
            for y in forms(d[i:]):
                res.append("(" + x + ", " + y + ")")
    return res
NUM_RE = re.compile(r"^(0|[1-9][0-9]*)(\.[0-9]*[1-9])?$")
def ambiguous_b(s):
    d = s[1:-1]; out = []
    for i in range(1, len(d)):
        L, Rt = d[:i], d[i:]
        for p in range(len(L) + 1):
            for q in range(len(Rt) + 1):
                x = L if p == len(L) else L[:p] + "." + L[p:]
                y = Rt if q == len(Rt) else Rt[:q] + "." + Rt[q:]
                if NUM_RE.match(x) and NUM_RE.match(y): out.append("(" + x + ", " + y + ")")
    return sorted(out)
def ambgen(maxd):
    return "(" + word(ri(2, maxd), R.choice(["0123456789", "01", "0", "10"])) + ")"
check(lambda s: sorted(ambiguous(s)), ambiguous_b, lambda: [ambgen(10)], 400)

P(816, "ambiguousCoordinates", [["s", "string"]], "string[]",
"""Someone wrote down a 2-D coordinate such as `"(1, 3)"` or `"(2.5, 0.07)"`, and then erased every comma, space and decimal point, leaving a string like `"(13)"` or `"(25007)"`.

The original numbers were written in the shortest form, so a number never looked like `"00"`, `"01"`, `"1.0"`, `"0.50"`, `"001.2"`, `".5"` or `"5."`. In other words: the integer part is `"0"` or has no leading zero, and if there is a decimal point it has at least one digit on each side and the fractional part does not end in `0`.

Given the erased string `s`, return every coordinate that could have been the original, written as `"(x, y)"` with exactly one space after the comma. Return them in any order.

Constraints: 4 ≤ s.length ≤ 12, `s[0]` is `'('`, the last character is `')'`, and the rest are digits.""", ambiguous,
 [["(205)"], ["(1001)"], ["(000)"], ["(100)"], ["(00)"], ["(0000000000)"], ["(1234567890)"], ["(0101010101)"],
  ["(1111111111)"], ["(10001)"]]
 + [[ambgen(10)] for _ in range(8)], cmp="sorted")

# ---------------- 2698 Find the Punishment Number of an Integer ----------------
def _can(sq, target):
    if target < 0: return False
    if not sq: return target == 0
    for k in range(1, len(sq) + 1):
        if _can(sq[k:], target - int(sq[:k])): return True
    return False
def punish(n):
    return sum(i * i for i in range(1, n + 1) if _can(str(i * i), i))
def punish_b(n):
    return sum(i * i for i in range(1, n + 1) if any(sum(map(int, p)) == i for p in cuts(str(i * i))))
check(punish, punish_b, lambda: [ri(1, 300)], 30)
assert punish(10) == 182 and punish(36) == 1478

P(2698, "punishmentNumber", [["n", "number"]], "number",
"""Call an integer `i ≥ 1` *special* if the decimal digits of `i * i` can be cut into contiguous pieces whose integer values add up to `i`. For example 9 is special because 81 = "8" + "1" and 8 + 1 = 9, and 36 is special because 1296 = "1" + "29" + "6" and 1 + 29 + 6 = 36. (Pieces may have leading zeros; `"01"` counts as 1.)

Given `n`, return the sum of `i * i` over all special `i` with `1 ≤ i ≤ n`.

Constraints: 1 ≤ n ≤ 1000.""", punish,
 [[12], [40], [1], [9], [100], [1000], [999], [500], [45], [297]]
 + [[ri(1, 1000)] for _ in range(4)])

# ---------------- 1258 Synonymous Sentences ----------------
def synonyms(synonyms, text):
    par = {}
    def find(x):
        par.setdefault(x, x)
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in synonyms: par[find(a)] = find(b)
    groups = defaultdict(list)
    for w in list(par): groups[find(w)].append(w)
    words = text.split(" "); res = []
    def go(i, acc):
        if i == len(words): res.append(" ".join(acc)); return
        w = words[i]
        opts = sorted(groups[find(w)]) if w in par else [w]
        for o in opts: go(i + 1, acc + [o])
    go(0, [])
    return sorted(res)
def synonyms_b(syn, text):
    adj = defaultdict(set)
    for a, b in syn: adj[a].add(b); adj[b].add(a)
    def comp(w):
        seen, q = {w}, [w]
        while q:
            x = q.pop()
            for y in adj[x]:
                if y not in seen: seen.add(y); q.append(y)
        return seen
    return sorted(" ".join(p) for p in product(*[comp(w) for w in text.split(" ")]))
VOC = ["happy", "joy", "glad", "cheerful", "sad", "sorrow", "down", "blue", "big", "large", "huge", "small",
       "tiny", "i", "am", "today", "but", "was", "yesterday", "fast", "quick", "slow"]
def syngen(npairs, nwords, voc=10):
    v = VOC[:voc]
    pairs, seen = [], set()
    while len(pairs) < npairs:
        a, b = R.sample(v, 2)
        if (a, b) in seen or (b, a) in seen: continue
        seen.add((a, b)); pairs.append([a, b])
    return [pairs, " ".join(R.choice(v) for _ in range(nwords))]
FILL = ["the", "it", "is", "we", "so", "and"]
def syngen_cap(npairs, nwords, voc, cap=150):
    while True:
        pairs, text = syngen(npairs, nwords, voc)
        text = " ".join(w if R.random() < .4 else R.choice(FILL) for w in text.split(" "))
        if len(synonyms(pairs, text)) <= cap: return [pairs, text]
check(synonyms, synonyms_b, lambda: syngen(ri(0, 5), ri(1, 4), 8), 300)

P(1258, "generateSentences", [["synonyms", "string[][]"], ["text", "string"]], "string[]",
"""Each entry `[s, t]` of `synonyms` says that words `s` and `t` mean the same thing. Being a synonym is transitive: if `a`~`b` and `b`~`c`, then `a`~`c`.

`text` is a sentence of words separated by single spaces. Replace any of its words with any synonym of that word (or leave it as is), independently for every position. Return every distinct sentence you can form, sorted in lexicographical (dictionary) order.

Constraints: 0 ≤ synonyms.length ≤ 10, the words in `synonyms` are distinct within a pair and no pair is repeated, 1 ≤ number of words in `text` ≤ 10, all words are non-empty lowercase English strings.""", synonyms,
 [[[["big", "large"], ["large", "huge"], ["fast", "quick"]], "a big dog is fast"],
  [[["happy", "glad"], ["sad", "blue"]], "we are glad not sad"],
  [[["a", "b"], ["c", "d"], ["e", "f"]], "a c e"],
  [[], "hello world"], [[["big", "large"]], "small"],
  [[["fast", "quick"], ["quick", "slow"], ["slow", "down"]], "fast fast"],
  [[["a", "b"], ["b", "c"], ["c", "d"], ["d", "e"]], "a x e x c"]]
 + [syngen_cap(ri(3, 10), ri(3, 10), 22) for _ in range(5)] + [syngen_cap(10, 10, 14)])

# ---------------- 291 Word Pattern II ----------------
def word_pattern(pattern, s):
    mp, used = {}, set()
    def go(i, j):
        if i == len(pattern): return j == len(s)
        if len(pattern) - i > len(s) - j: return False
        c = pattern[i]
        if c in mp:
            w = mp[c]
            return s.startswith(w, j) and go(i + 1, j + len(w))
        for k in range(j + 1, len(s) + 1):
            w = s[j:k]
            if w in used: continue
            mp[c] = w; used.add(w)
            if go(i + 1, k): return True
            del mp[c]; used.discard(w)
        return False
    return go(0, 0)
def word_pattern_b(pattern, s):
    for p in cuts(s):
        if len(p) != len(pattern): continue
        f, g = {}, {}
        if all(f.setdefault(c, w) == w and g.setdefault(w, c) == c for c, w in zip(pattern, p)):
            return True
    return False
def wpgen(plen, maxpiece, pabc="ab", sabc="xy"):
    pat = word(plen, pabc)
    if R.random() < .6:
        mp = {c: word(ri(1, maxpiece), sabc) for c in set(pat)}
        s = "".join(mp[c] for c in pat)
        if R.random() < .3 and len(s) > 1:
            k = ri(0, len(s) - 1); s = s[:k] + R.choice(sabc) + s[k + 1:]
        return [pat, s]
    return [pat, word(ri(1, 10), sabc)]
check(word_pattern, word_pattern_b, lambda: wpgen(ri(1, 4), 3, R.choice(["ab", "abc"])), 400)
def wpbig(plen, maxpiece, pabc, sabc, maxs=20):
    while True:
        a = wpgen(plen, maxpiece, pabc, sabc)
        if len(a[1]) <= maxs: return a

P(291, "wordPatternMatch", [["pattern", "string"], ["s", "string"]], "boolean",
"""Decide whether string `s` *follows* `pattern`. That is the case when every letter of `pattern` can be assigned a non-empty string such that:
- replacing each letter of `pattern` by its assigned string and joining the results gives exactly `s`;
- equal letters get the same string, and different letters get different strings.

Return `true` if such an assignment exists, otherwise `false`.

Constraints: 1 ≤ pattern.length, s.length ≤ 20, both consist of lowercase English letters.""", word_pattern,
 [["xyx", "catdogcat"], ["aba", "aaaa"], ["abc", "pqpqp"], ["a", "x"], ["ab", "aa"],
  ["abcdefghijklmnopqrst", "xxxxxxxxxxxxxxxxxxxx"], ["aaaaaaaaaaaaaaaaaaab", "xxxxxxxxxxxxxxxxxxxx"],
  ["abba", "dogcatcatdog"], ["abc", "xx"], ["abcabcabcd", "xyzxyzxyzxyzxyzxyzxy"]]
 + [wpbig(ri(4, 8), 3, "abcd", "xy") for _ in range(6)] + [wpbig(ri(8, 14), 2, "abcde", "xyz") for _ in range(2)])

# ---------------- 282 Expression Add Operators ----------------
def add_ops(num, target):
    res, n = [], len(num)
    def go(i, expr, val, last):
        if i == n:
            if val == target: res.append(expr)
            return
        for j in range(i + 1, n + 1):
            t = num[i:j]
            if len(t) > 1 and t[0] == "0": break
            x = int(t)
            if i == 0: go(j, t, x, x)
            else:
                go(j, expr + "+" + t, val + x, x)
                go(j, expr + "-" + t, val - x, -x)
                go(j, expr + "*" + t, val - last + last * x, last * x)
    go(0, "", 0, 0)
    return res
def add_ops_b(num, target):
    out = []
    for ops in product(["", "+", "-", "*"], repeat=len(num) - 1):
        e = num[0] + "".join(o + d for o, d in zip(ops, num[1:]))
        if all(nolead(t) for t in re.split(r"[-+*]", e)) and eval(e) == target: out.append(e)
    return sorted(out)
def aogen(n):
    s = word(n, "0123456789" if R.random() < .7 else "012")
    return [s, R.choice([ri(-20, 50), eval(s[0] + "".join(R.choice("+-*") + d for d in s[1:])) if R.random() < .8 else 0])]
check(lambda a, b: sorted(add_ops(a, b)), add_ops_b, lambda: aogen(ri(1, 6)), 300)

def aogen_cap(n, cap=150):
    while True:
        a = aogen(n)
        if len(add_ops(*a)) <= cap: return a

P(282, "addOperators", [["num", "string"], ["target", "number"]], "string[]",
"""You are given a string `num` of digits and an integer `target`. Between each pair of adjacent digits you may insert `+`, `-`, `*` or nothing (nothing joins the digits into a longer number). Return every resulting expression that evaluates to `target`, using normal precedence (`*` before `+` and `-`, otherwise left to right). Return them in any order.

No operand in an expression may have a leading zero: `"0"` is a valid operand, but `"05"` is not. There is no unary minus, so an expression never starts with an operator.

Constraints: 1 ≤ num.length ≤ 9, `num` consists of digits only, −10⁹ ≤ target ≤ 10⁹.""", add_ops,
 [["124", 7], ["222", 6], ["104", 4], ["00", 0], ["345623749", 9191],
  ["999999999", 999999999], ["123456789", 45], ["123456789", -100], ["0000", 0], ["5", 5], ["5", 6],
  ["987654321", 100], ["11111", 1], ["123456789", 100], ["100000009", 9]]
 + [aogen_cap(9) for _ in range(3)], cmp="sorted")

# ---------------- 679 24 Game ----------------
def judge24(cards):
    def go(nums):
        if len(nums) == 1: return nums[0] == 24
        for i in range(len(nums)):
            for j in range(len(nums)):
                if i == j: continue
                a, b = nums[i], nums[j]
                rest = [nums[k] for k in range(len(nums)) if k != i and k != j]
                cand = [a + b, a - b, a * b] + ([a / b] if b != 0 else [])
                for c in cand:
                    if go(rest + [c]): return True
        return False
    return go([Fraction(c) for c in cards])
def judge24_b(cards):
    ops = [lambda x, y: x + y, lambda x, y: x - y, lambda x, y: x * y,
           lambda x, y: None if y == 0 else x / y]
    def ap(f, x, y): return None if x is None or y is None else f(x, y)
    for p in set(permutations(cards)):
        a, b, c, d = map(Fraction, p)
        for f, g, h in product(ops, repeat=3):
            vals = [ap(h, ap(g, ap(f, a, b), c), d), ap(h, ap(f, a, b), ap(g, c, d)),
                    ap(h, ap(g, a, ap(f, b, c)), d), ap(h, a, ap(g, ap(f, b, c), d)),
                    ap(h, a, ap(g, b, ap(f, c, d)))]
            if 24 in vals: return True
    return False
check(judge24, judge24_b, lambda: [arr(4, 1, 9)], 150)

P(679, "judgePoint24", [["cards", "number[]"]], "boolean",
"""You have four cards, each showing a number from 1 to 9. Arrange all four numbers in any order and combine them with the operators `+`, `-`, `*` and `/` and any parentheses, using every card exactly once, so that the expression equals 24.

Division is exact real division (so 1 / 3 is one third, not 0), and you may not divide by zero. Every operator is binary: you cannot use `-` as a unary minus, and you cannot glue cards together into multi-digit numbers.

Return `true` if 24 can be reached, otherwise `false`.

Constraints: cards.length == 4, 1 ≤ cards[i] ≤ 9.""", judge24,
 [[[2, 3, 5, 9]], [[1, 1, 2, 2]], [[3, 3, 8, 8]], [[1, 1, 1, 1]], [[1, 5, 5, 5]], [[3, 8, 3, 8]], [[9, 9, 9, 9]],
  [[1, 3, 4, 6]], [[1, 1, 7, 7]], [[4, 4, 7, 7]], [[6, 6, 6, 6]], [[1, 1, 3, 8]]]
 + [[arr(4, 1, 9)] for _ in range(8)])

# ---------------- 301 Remove Invalid Parentheses ----------------
def remove_invalid(s):
    lrem = rrem = 0
    for c in s:
        if c == "(": lrem += 1
        elif c == ")":
            if lrem: lrem -= 1
            else: rrem += 1
    res, n = set(), len(s)
    def go(i, bal, l, r, acc):
        if i == n:
            if bal == 0 and l == 0 and r == 0: res.add("".join(acc))
            return
        c = s[i]
        if c == "(" and l:
            go(i + 1, bal, l - 1, r, acc)
        if c == ")" and r:
            go(i + 1, bal, l, r - 1, acc)
        if c == "(":
            acc.append(c); go(i + 1, bal + 1, l, r, acc); acc.pop()
        elif c == ")":
            if bal: acc.append(c); go(i + 1, bal - 1, l, r, acc); acc.pop()
        else:
            acc.append(c); go(i + 1, bal, l, r, acc); acc.pop()
    go(0, 0, lrem, rrem, [])
    return sorted(res)
def valid_par(t):
    b = 0
    for c in t:
        if c == "(": b += 1
        elif c == ")":
            b -= 1
            if b < 0: return False
    return b == 0
def remove_invalid_b(s):
    pos = [i for i, c in enumerate(s) if c in "()"]
    for k in range(len(pos) + 1):
        out = set()
        for rm in combinations(pos, k):
            rs = set(rm); t = "".join(c for i, c in enumerate(s) if i not in rs)
            if valid_par(t): out.add(t)
        if out: return sorted(out)
def rpgen(n, letters=.25):
    return "".join(R.choice("ab") if R.random() < letters else R.choice("()") for _ in range(n))
check(remove_invalid, remove_invalid_b, lambda: [rpgen(ri(0, 11))], 300)

P(301, "removeInvalidParentheses", [["s", "string"]], "string[]",
"""A string of `(`, `)` and letters is *valid* if its parentheses are balanced: reading left to right, the number of `)` never exceeds the number of `(` seen so far, and the two counts are equal at the end. Letters do not matter.

Remove as few parentheses as possible from `s` to make it valid (letters are never removed). Return every distinct valid string reachable with that minimum number of removals, in any order. The result always contains at least one string, possibly the empty string.

Constraints: 0 ≤ s.length ≤ 25, `s` consists of `(`, `)` and lowercase English letters, with at most 20 parentheses.""", remove_invalid,
 [["(()))"], ["a)b(c)"], ["))(("], [""], ["abc"], ["(((((((((("], ["))))((((ab"], ["()()()()()"],
  ["(()(()(()(()(()(()(abcd"], [")()()()()()()()()()(abcde"], ["((a)b(c)d)e)f(g(h)i)j)kl"]]
 + [[rpgen(20, 0) + word(5, "xyz")] for _ in range(3)] + [[rpgen(ri(10, 20))] for _ in range(4)])

# ---------------- 1307 Verbal Arithmetic Puzzle ----------------
def verbal(words, result):
    if max(map(len, words)) > len(result): return False
    rows = [w[::-1] for w in words] + [result[::-1]]
    lead = {w[0] for w in words + [result] if len(w) > 1}
    L = len(result)
    # cells in column-major order: (col, row); row == len(words) is the result row
    val, used = {}, [False] * 10
    def go(col, row, carry):
        if col == L: return carry == 0
        if row == len(words):
            ch = rows[-1][col]; d = carry % 10
            if ch in val:
                return val[ch] == d and go(col + 1, 0, carry // 10)
            if used[d] or (d == 0 and ch in lead): return False
            val[ch] = d; used[d] = True
            ok = go(col + 1, 0, carry // 10)
            del val[ch]; used[d] = False
            return ok
        w = rows[row]
        if col >= len(w): return go(col, row + 1, carry)
        ch = w[col]
        if ch in val: return go(col, row + 1, carry + val[ch])
        for d in range(10):
            if used[d] or (d == 0 and ch in lead): continue
            val[ch] = d; used[d] = True
            if go(col, row + 1, carry + d):
                del val[ch]; used[d] = False
                return True
            del val[ch]; used[d] = False
        return False
    return go(0, 0, 0)
def verbal_b(words, result):
    letters = sorted(set("".join(words) + result))
    if len(letters) > 10: return False
    lead = {w[0] for w in words + [result] if len(w) > 1}
    for p in permutations(range(10), len(letters)):
        m = dict(zip(letters, p))
        if any(m[c] == 0 for c in lead): continue
        num = lambda w: int("".join(str(m[c]) for c in w))
        if sum(map(num, words)) == num(result): return True
    return False
def vgen(nw, maxlen, nlet=10, solvable=None):
    abc = R.sample("ABCDEFGHIJKLMNOPQRSTUVWXYZ", 10)[:nlet]
    if solvable is None: solvable = R.random() < .5
    if solvable:
        while True:
            dig = R.sample(range(10), 10); mp = {d: abc[i] for i, d in enumerate(dig) if i < nlet}
            nums = []
            for _ in range(nw):
                l = ri(1, maxlen)
                nums.append(ri(10 ** (l - 1) if l > 1 else 0, 10 ** l - 1))
            tot = sum(nums)
            if len(str(tot)) > maxlen: continue
            ss = [str(x) for x in nums] + [str(tot)]
            if all(c in "".join(map(str, mp)) for s in ss for c in s):
                ws = ["".join(mp[int(c)] for c in s) for s in ss]
                return [ws[:-1], ws[-1]]
    words = [word(ri(1, maxlen), abc) for _ in range(nw)]
    return [words, word(ri(max(map(len, words)), maxlen), abc)]
check(verbal, verbal_b, lambda: vgen(ri(2, 3), 3, ri(2, 5)), 250)

P(1307, "isSolvable", [["words", "string[]"], ["result", "string"]], "boolean",
"""You are given an addition puzzle written in letters: `words[0] + words[1] + ... = result`. Decide whether you can replace each letter with a digit so that the equation holds, under these rules:
- every letter stands for one digit 0–9, the same letter always gets the same digit, and different letters get different digits;
- read with the digits substituted, every word and `result` is an ordinary decimal number without leading zeros. So the first letter of any word or of `result` that has two or more letters cannot be 0 (a one-letter word may be 0).

Return `true` if such a replacement exists, otherwise `false`.

Constraints: 2 ≤ words.length ≤ 5, 1 ≤ words[i].length, result.length ≤ 7, all strings consist of uppercase English letters, and at most 10 different letters appear in total.""", verbal,
 [[["TO", "GO"], "OUT"], [["AB", "BA"], "CC"], [["AB", "CD"], "EFGH"], [["SEND", "MORE"], "MONEY"],
  [["A", "B"], "A"], [["A", "B"], "AA"], [["AB", "CD", "EF"], "GHIJ"], [["THIS", "IS", "TOO"], "FUNNY"],
  [["CBA", "CBA", "CBA", "CBA", "CBA"], "EDD"], [["ABCDEFG", "HIJ"], "ABCDEFG"]]
 + [vgen(ri(2, 5), 7, 10, True) for _ in range(5)] + [vgen(ri(2, 5), 7, 10, False) for _ in range(3)])

dump(__file__)

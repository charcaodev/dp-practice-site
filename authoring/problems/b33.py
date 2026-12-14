from pk import *

# ---------------- 3995 Minimum Cost to Transform String With Pattern Rules ----------------
def rcost(source, target, rules, costs):
    n = len(source); INF = float("inf")
    rl = [(p, r, c + p.count("*"), len(p)) for (p, r), c in zip(rules, costs)]
    dp = [INF] * (n + 1); dp[0] = 0
    for i in range(n):
        d = dp[i]
        if d == INF: continue
        if source[i] == target[i] and d < dp[i + 1]: dp[i + 1] = d
        for p, r, c, L in rl:
            if i + L > n or target[i:i + L] != r: continue
            if all(a == "*" or a == b for a, b in zip(p, source[i:i + L])) and d + c < dp[i + L]:
                dp[i + L] = d + c
    return -1 if dp[n] == INF else dp[n]
def rcost_b(source, target, rules, costs):
    n = len(source); best = None
    def go(i, cur, total):            # choose applications left to right, explicit string
        nonlocal best
        if i == n:
            if cur == target and (best is None or total < best): best = total
            return
        go(i + 1, cur, total)
        for (p, r), c in zip(rules, costs):
            L = len(p)
            if i + L <= n and all(a == "*" or a == b for a, b in zip(p, cur[i:i + L])):
                go(i + L, cur[:i] + r + cur[i + L:], total + c + p.count("*"))
    go(0, source, 0)
    return -1 if best is None else best
def gen_rc(n, nr, maxL, abc="ab", star=.3, keep=.8, ch=.6):
    src = word(n, abc); tgt = list(src)
    rules = []; costs = []
    for _ in range(nr):
        L = ri(1, min(maxL, n)); i = ri(0, n - L)
        p = "".join("*" if R.random() < star else (src[j] if R.random() < keep else R.choice(abc)) for j in range(i, i + L))
        rep = word(L, abc)
        rules.append([p, rep]); costs.append(ri(1, 10))
        if R.random() < ch: tgt[i:i + L] = rep
    return [src, "".join(tgt), rules, costs]
check(rcost, rcost_b, lambda: gen_rc(ri(1, 7), ri(1, 4), 3), 400)
P(3995, "minimumCost", [["source", "string"], ["target", "string"], ["rules", "string[][]"], ["costs", "number[]"]], "number",
"""`source` and `target` have the same length. Each rule `rules[i] = [pattern_i, replacement_i]` has a pattern and a replacement of equal length; patterns may contain the wildcard `'*'`.

Applying rule `i` at position `l` uses the positions `l … l + len(pattern_i) − 1`. It is allowed only if every pattern character is `'*'` or equals the current character at that position; those positions then become `replacement_i`. It costs `costs[i]` plus the number of `'*'` in `pattern_i`. Rules may be used any number of times, but every position may be covered by at most one application in total.

Positions that are never covered must already equal `target`. Return the minimum total cost to turn `source` into `target`, or −1 if it cannot be done.

Constraints: 1 ≤ n ≤ 2000, 1 ≤ rules.length ≤ 50, 1 ≤ pattern length ≤ 10, 1 ≤ costs[i] ≤ 1000; strings are lowercase letters (patterns may also contain '*').""", rcost,
 [["hello", "world", [["he", "wo"], ["llo", "rld"]], [3, 4]], ["cat", "dog", [["c*t", "dog"]], [2]],
  ["test", "next", [["*e*t", "next"]], [4]], ["ab", "bc", [["a*", "bd"]], [9]],
  ["abc", "abc", [["a", "z"]], [5]], ["aaaa", "bbbb", [["a", "b"], ["**", "bb"], ["aaaa", "bbbb"]], [3, 1, 20]]] +
 [gen_rc(ri(8, 30), ri(2, 6), 4) for _ in range(4)] +
 [(lambda g: [g[0], g[1], g[2], [ri(1, 1000) for _ in g[3]]])(gen_rc(2000, 50, 10, "ab", .2, 1, .5)),
  (lambda g: [g[0], g[1], g[2], [ri(1, 1000) for _ in g[3]]])(gen_rc(2000, 50, 10, "ab", .3, 1, .3)),
  (lambda g: [g[0], g[1], g[2], [ri(1, 1000) for _ in g[3]]])(gen_rc(1500, 40, 6, "abc", .4, .9, .6))])

# ---------------- 4009 Minimize Maximum Wait at Two Fuel Dispensers ----------------
def mmw(demand, fuel):
    n = len(demand)
    st = {(fuel[0], fuel[1], 0, 0): 0}       # (fuel left 0, fuel left 1, free0 - allowed, free1 - allowed) -> min max wait
    bestc, bestw = 0, -1
    for i in range(n):
        d = demand[i]; ns = {}
        for (f0, f1, s0, s1), w in st.items():
            for k in (0, 1):
                if (f0, f1)[k] < d: continue
                wait = (s0, s1)[k]; nw = max(w, wait)
                if k == 0: key = (f0 - d, f1, wait + d - wait, max(0, s1 - wait))
                else: key = (f0, f1 - d, max(0, s0 - wait), d)
                if key not in ns or nw < ns[key]: ns[key] = nw
        if not ns: break
        st = ns; bestc = i + 1; bestw = min(st.values())
    return bestw
def mmw_b(demand, fuel):
    n = len(demand); best = (0, 1)
    for m in range(1 << n):
        fl = list(fuel); fr = [0, 0]; a = 0; cnt = 0; mw = 0
        for i in range(n):
            ok = [k for k in (0, 1) if fl[k] >= demand[i]]
            if not ok: break
            k = (m >> i) & 1
            if k not in ok: cnt = -1; break       # invalid choice: skip this mask
            s = max(a, fr[k]); mw = max(mw, s - a)
            fr[k] = s + demand[i]; fl[k] -= demand[i]; a = s; cnt += 1
        if cnt < 0: continue
        if (cnt, -mw) > (best[0], -best[1]) or (cnt > 0 and best[0] == 0): best = (cnt, mw)
    return -1 if best[0] == 0 else best[1]
check(mmw, mmw_b, lambda: [arr(ri(1, 9), 1, 8), [ri(1, 25), ri(1, 25)]], 600)
P(4009, "minMaxWait", [["demand", "number[]"], ["fuel", "number[]"]], "number",
"""Cars `0 … n − 1` queue at two fuel dispensers; dispenser `j` starts with `fuel[j]` units. Car 0 is allowed to go at time 0, and car `i` (`i ≥ 1`) is allowed to go at the moment car `i − 1` starts refuelling.

When car `i` is allowed to go, it is assigned to a dispenser that still has at least `demand[i]` units left (if both qualify, either may be chosen, no matter which becomes free first). It waits until that dispenser is free, then refuels for `demand[i]` seconds, using `demand[i]` units. If neither dispenser has enough fuel left, the whole process stops and no later car is served. A car's waiting time is its start time minus the time it was allowed to go.

Among all assignments that serve the largest possible number of cars, return the smallest possible maximum waiting time over the served cars. Return −1 if not even car 0 can be served.

Constraints: 1 ≤ n ≤ 50, 1 ≤ demand[i] ≤ 20, 1 ≤ fuel[j] ≤ 50.""", mmw,
 [[[6, 8, 4, 6, 5], [16, 13]], [[5], [3, 4]], [[3], [1, 3]], [[2, 2, 2, 2], [4, 4]], [[1, 1, 1], [50, 50]], [[10, 1, 1], [10, 2]]] +
 [[arr(ri(5, 15), 1, 10), [ri(10, 50), ri(10, 50)]] for _ in range(4)] +
 [[arr(50, 1, 20), [50, 50]], [arr(50, 1, 3), [50, 50]], [arr(50, 1, 2), [37, 41]]])

dump(__file__)

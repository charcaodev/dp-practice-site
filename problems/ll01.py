from pk import *
from collections import OrderedDict

def digits(n):
    d = arr(n, 0, 9)
    if n > 1 and d[-1] == 0: d[-1] = ri(1, 9)
    return d
def srt(n, lo, hi): return sorted(arr(n, lo, hi))

# ======================= basic list surgery =======================

def addTwoNumbers(l1, l2):
    out, c, i = [], 0, 0
    while i < len(l1) or i < len(l2) or c:
        s = c + (l1[i] if i < len(l1) else 0) + (l2[i] if i < len(l2) else 0)
        out.append(s % 10); c = s // 10; i += 1
    return out
def atn_b(l1, l2):
    v = int("".join(map(str, l1[::-1]))) + int("".join(map(str, l2[::-1])))
    return [int(ch) for ch in str(v)[::-1]]
check(addTwoNumbers, atn_b, lambda: [digits(ri(1, 8)), digits(ri(1, 8))])
P(2, "addTwoNumbers", [["l1", "ListNode"], ["l2", "ListNode"]], "ListNode",
"""Two non-negative integers are stored as linked lists of digits, least significant digit first (the head holds the ones digit). Neither number has leading zeros, except the number 0 itself, which is the single node `0`. Return their sum as a linked list in the same format.

Constraints: 1 ≤ length of each list ≤ 100, 0 ≤ Node.val ≤ 9.""", addTwoNumbers,
 [[[3, 4, 2], [5, 6, 4]], [[0], [0]], [[9, 9, 9], [1]], [[5], [5]], [[1, 8], [0]]]
 + [[digits(ri(1, 20)), digits(ri(1, 20))] for _ in range(4)] + [[digits(100), digits(100)], [[9] * 100, [1]]])

def mergeTwoLists(list1, list2):
    i = j = 0; out = []
    while i < len(list1) and j < len(list2):
        if list1[i] <= list2[j]: out.append(list1[i]); i += 1
        else: out.append(list2[j]); j += 1
    return out + list1[i:] + list2[j:]
check(mergeTwoLists, lambda a, b: sorted(a + b), lambda: [srt(ri(0, 6), -5, 5), srt(ri(0, 6), -5, 5)])
P(21, "mergeTwoLists", [["list1", "ListNode"], ["list2", "ListNode"]], "ListNode",
"""You are given the heads of two linked lists, each sorted in non-decreasing order. Splice their nodes together into one sorted list and return its head.

Constraints: 0 ≤ length of each list ≤ 1000, -10⁴ ≤ Node.val ≤ 10⁴, both lists are sorted in non-decreasing order.""", mergeTwoLists,
 [[[1, 3, 5], [2, 3, 6, 8]], [[], []], [[], [4]], [[1, 1, 1], [1, 1]]]
 + [[srt(ri(0, 30), -50, 50), srt(ri(0, 30), -50, 50)] for _ in range(4)] + [[srt(1000, -10**4, 10**4), srt(1000, -10**4, 10**4)]])

def swapPairs(head):
    h = lnode(head); d = ListNode(0, h); p = d
    while p.next and p.next.next:
        a, b = p.next, p.next.next
        a.next = b.next; b.next = a; p.next = b; p = a
    return llist(d.next)
def sp_b(head):
    a = head[:]
    for i in range(0, len(a) - 1, 2): a[i], a[i + 1] = a[i + 1], a[i]
    return a
check(swapPairs, sp_b, lambda: [arr(ri(0, 9), 0, 9)])
P(24, "swapPairs", [["head", "ListNode"]], "ListNode",
"""Swap every two adjacent nodes of a linked list: the 1st with the 2nd, the 3rd with the 4th, and so on. If the length is odd, the last node stays in place. Rearrange the nodes themselves rather than changing their values, and return the new head.

Constraints: 0 ≤ list length ≤ 100, 0 ≤ Node.val ≤ 100.""", swapPairs,
 [[[1, 2, 3, 4]], [[]], [[7, 8, 9]], [[5]]] + [[arr(ri(2, 30), 0, 100)] for _ in range(4)] + [[arr(100, 0, 100)], [arr(99, 0, 100)]])

def reverseKGroup(head, k):
    h = lnode(head); d = ListNode(0, h); prev = d
    while True:
        t = prev
        for _ in range(k):
            t = t.next
            if t is None: return llist(d.next)
        nxt = t.next; cur = prev.next; p = nxt
        while cur is not nxt:
            q = cur.next; cur.next = p; p = cur; cur = q
        first = prev.next; prev.next = t; prev = first
def rkg_b(head, k):
    out = []
    for i in range(0, len(head), k):
        g = head[i:i + k]; out += g[::-1] if len(g) == k else g
    return out
check(reverseKGroup, rkg_b, lambda: (lambda n: [arr(n, 0, 9), ri(1, n)])(ri(1, 10)))
P(25, "reverseKGroup", [["head", "ListNode"], ["k", "number"]], "ListNode",
"""Split a linked list into consecutive groups of `k` nodes from the head. Reverse the order of nodes inside each complete group; a final group with fewer than `k` nodes keeps its order. Move nodes, do not just rewrite values. Return the new head.

Constraints: 1 ≤ k ≤ list length ≤ 1500, 0 ≤ Node.val ≤ 1000.""", reverseKGroup,
 [[[1, 2, 3, 4, 5], 2], [[1, 2, 3, 4, 5], 3], [[1, 2, 3], 1], [[4, 5, 6], 3]]
 + [(lambda n: [arr(n, 0, 1000), ri(1, n)])(ri(1, 40)) for _ in range(4)] + [[arr(1500, 0, 1000), 7], [arr(1500, 0, 1000), 1500]])

def deleteDuplicates(head):
    out = []
    for v in head:
        if not out or out[-1] != v: out.append(v)
    return out
check(deleteDuplicates, lambda h: [k for k, _ in __import__("itertools").groupby(h)], lambda: [srt(ri(0, 10), 0, 4)])
P(83, "deleteDuplicates", [["head", "ListNode"]], "ListNode",
"""A linked list is sorted in non-decreasing order. Remove nodes so that each value appears exactly once, keeping the first node of each run of equal values, and return the head of the resulting sorted list.

Constraints: 0 ≤ list length ≤ 300, -100 ≤ Node.val ≤ 100, the list is sorted.""", deleteDuplicates,
 [[[1, 1, 2, 3, 3]], [[]], [[2, 2, 2]]] + [[srt(ri(1, 50), -10, 10)] for _ in range(4)] + [[srt(300, -100, 100)], [list(range(-100, 100))]])

def reverseBetween(head, left, right):
    h = lnode(head); d = ListNode(0, h); p = d
    for _ in range(left - 1): p = p.next
    cur = p.next
    for _ in range(right - left):
        q = cur.next; cur.next = q.next; q.next = p.next; p.next = q
    return llist(d.next)
check(reverseBetween, lambda h, l, r: h[:l - 1] + h[l - 1:r][::-1] + h[r:],
      lambda: (lambda n: (lambda l: [arr(n, 0, 9), l, ri(l, n)])(ri(1, n)))(ri(1, 9)))
P(92, "reverseBetween", [["head", "ListNode"], ["left", "number"], ["right", "number"]], "ListNode",
"""Positions in a linked list are numbered from 1. Reverse the nodes from position `left` to position `right` inclusive, leave the rest in place, and return the head. Try to do it in one pass.

Constraints: 1 ≤ list length ≤ 500, -500 ≤ Node.val ≤ 500, 1 ≤ left ≤ right ≤ list length.""", reverseBetween,
 [[[1, 2, 3, 4, 5], 2, 4], [[9], 1, 1], [[3, 5], 1, 2]]
 + [(lambda n: (lambda l: [arr(n, -500, 500), l, ri(l, n)])(ri(1, n)))(ri(1, 40)) for _ in range(5)] + [[arr(500, -500, 500), 1, 500], [arr(500, -500, 500), 37, 412]])

def insertionSortList(head):
    h = lnode(head); d = ListNode(-10**9)
    while h:
        nx = h.next; p = d
        while p.next and p.next.val <= h.val: p = p.next
        h.next = p.next; p.next = h; h = nx
    return llist(d.next)
check(insertionSortList, sorted, lambda: [arr(ri(1, 10), -5, 5)])
P(147, "insertionSortList", [["head", "ListNode"]], "ListNode",
"""Sort a linked list in non-decreasing order using insertion sort: take the nodes one by one from the input and insert each into its place in a growing sorted list. Return the head of the sorted list.

Constraints: 1 ≤ list length ≤ 600, -5000 ≤ Node.val ≤ 5000.""", insertionSortList,
 [[[4, 2, 1, 3]], [[-1, 5, 3, 4, 0]], [[7]]] + [[arr(ri(1, 50), -5000, 5000)] for _ in range(4)]
 + [[arr(600, -5000, 5000)], [list(range(600, 0, -1))]])

def removeElements(head, val): return [v for v in head if v != val]
def re_b(head, val):
    a = head[:]
    while val in a: a.remove(val)
    return a
check(removeElements, re_b, lambda: [arr(ri(0, 8), 1, 4), ri(1, 4)])
P(203, "removeElements", [["head", "ListNode"], ["val", "number"]], "ListNode",
"""Remove every node whose value equals `val` from a linked list and return the new head (which may be empty).

Constraints: 0 ≤ list length ≤ 3000, 1 ≤ Node.val ≤ 50, 0 ≤ val ≤ 50.""", removeElements,
 [[[1, 2, 6, 3, 4, 5, 6], 6], [[], 1], [[7, 7, 7, 7], 7], [[1, 2, 3], 0]]
 + [[arr(ri(1, 40), 1, 5), ri(1, 5)] for _ in range(4)] + [[arr(3000, 1, 50), 25]])

def reverseList(head):
    h = lnode(head); p = None
    while h: h.next, p, h = p, h, h.next
    return llist(p)
check(reverseList, lambda a: a[::-1], lambda: [arr(ri(0, 8), 0, 9)])
P(206, "reverseList", [["head", "ListNode"]], "ListNode",
"""Reverse a singly linked list and return the head of the reversed list. Both an iterative and a recursive solution are worth writing.

Constraints: 0 ≤ list length ≤ 2000, -5000 ≤ Node.val ≤ 5000.""", reverseList,
 [[[1, 2, 3, 4, 5]], [[1, 2]], [[]], [[8]]] + [[arr(ri(2, 50), -5000, 5000)] for _ in range(4)] + [[arr(2000, -5000, 5000)]])

def deleteNode(head, node):
    h = lnode(head); n = h
    while n.val != node: n = n.next
    n.val = n.next.val; n.next = n.next.next
    return llist(h)
check(deleteNode, lambda h, x: [v for v in h if v != x], lambda: (lambda a: [a, R.choice(a[:-1])])(R.sample(range(20), ri(2, 8))))
P(237, "deleteNode", [["head", "ListNode"], ["node", "number"]], "ListNode",
"""All values in a linked list are distinct. Delete the node whose value is `node`; it is never the last node. In the classic version of this task you are handed only that node, not the head, so the trick is to overwrite it with its successor and unlink the successor. Here you get the head; return the head of the list after the deletion.

Constraints: 2 ≤ list length ≤ 1000, -1000 ≤ Node.val ≤ 1000, values are distinct, `node` is a value in the list other than the last.""", deleteNode,
 [[[4, 5, 1, 9], 5], [[4, 5, 1, 9], 1], [[1, 2], 1]]
 + [(lambda a: [a, R.choice(a[:-1])])(R.sample(range(-1000, 1001), ri(2, 50))) for _ in range(4)]
 + [(lambda a: [a, a[0]])(R.sample(range(-1000, 1001), 1000)), (lambda a: [a, a[-2]])(R.sample(range(-1000, 1001), 1000))])

def oddEvenList(head):
    h = lnode(head)
    if not h: return []
    o, e = h, h.next; eh = e
    while e and e.next:
        o.next = e.next; o = o.next; e.next = o.next; e = e.next
    o.next = eh
    return llist(h)
check(oddEvenList, lambda a: a[::2] + a[1::2], lambda: [arr(ri(0, 9), 0, 9)])
P(328, "oddEvenList", [["head", "ListNode"]], "ListNode",
"""Number the nodes of a linked list 1, 2, 3, ... by position (not by value). Regroup the list so all odd-position nodes come first, followed by all even-position nodes, keeping the relative order within each group. Use O(1) extra space and O(n) time. Return the head.

Constraints: 0 ≤ list length ≤ 1500, -10⁶ ≤ Node.val ≤ 10⁶.""", oddEvenList,
 [[[1, 2, 3, 4, 5]], [[2, 1, 3, 5, 6, 4, 7]], [[]], [[1]], [[1, 2]]]
 + [[arr(ri(3, 50), -10**6, 10**6)] for _ in range(3)] + [[arr(1500, -10**6, 10**6)]])

def plusOne(head):
    a = head[:]; i = len(a) - 1
    while i >= 0 and a[i] == 9: a[i] = 0; i -= 1
    if i < 0: return [1] + a
    a[i] += 1; return a
check(plusOne, lambda h: [int(c) for c in str(int("".join(map(str, h))) + 1)],
      lambda: (lambda n: [[ri(1, 9)] + [R.choice([9, 9, ri(0, 9)]) for _ in range(n - 1)]])(ri(1, 8)))
P(369, "plusOne", [["head", "ListNode"]], "ListNode",
"""A non-negative integer is stored in a linked list, one digit per node, most significant digit first. There are no leading zeros except for the number 0 itself. Add one to the number and return the head of the resulting list.

Constraints: 1 ≤ list length ≤ 100, 0 ≤ Node.val ≤ 9.""", plusOne,
 [[[1, 2, 3]], [[1, 9, 9]], [[9, 9]], [[0]]]
 + [[[ri(1, 9)] + [R.choice([9, 9, ri(0, 9)]) for _ in range(ri(1, 30))]] for _ in range(4)] + [[[9] * 100], [[ri(1, 9)] + arr(99, 0, 9)]])

def oddCase(n):
    return [R.choice(range(0, 101, 2)) if i % 2 == 0 else R.choice(range(1, 101, 2)) for i in range(n)]
def gameResult(head):
    e = o = 0
    for i in range(0, len(head), 2):
        if head[i] > head[i + 1]: e += 1
        elif head[i] < head[i + 1]: o += 1
    return "Even" if e > o else "Odd" if o > e else "Tie"
def gr_b(head):
    pts = Counter("Even" if a > b else "Odd" for a, b in zip(head[::2], head[1::2]))
    return "Tie" if pts["Even"] == pts["Odd"] else max(pts, key=pts.get)
check(gameResult, gr_b, lambda: [oddCase(2 * ri(1, 5))])
P(3062, "gameResult", [["head", "ListNode"]], "string",
"""A linked list has even length. Nodes at even indices (0, 2, 4, ...) hold even values and nodes at odd indices hold odd values. Group the nodes into consecutive pairs (index 0 with 1, 2 with 3, ...). In each pair, the team `"Even"` scores a point if the even-index node has the larger value, and the team `"Odd"` scores a point otherwise. Return the name of the team with more points, or `"Tie"` if they are equal.

Constraints: 2 ≤ list length ≤ 100, list length is even, 1 ≤ Node.val ≤ 100, values at even indices are even and values at odd indices are odd.""", gameResult,
 [[[2, 1]], [[2, 5, 4, 7, 20, 5]], [[4, 5, 2, 1]]] + [[oddCase(2 * ri(1, 20))] for _ in range(4)] + [[oddCase(100)], [oddCase(100)]])

def frequenciesOfElements(head):
    c = Counter(head); return [c[v] for v in dict.fromkeys(head)]
def foe_b(head):
    seen, out = [], []
    for v in head:
        if v not in seen: seen.append(v); out.append(head.count(v))
    return out
check(frequenciesOfElements, foe_b, lambda: [arr(ri(1, 10), 1, 4)])
P(3063, "frequenciesOfElements", [["head", "ListNode"]], "ListNode",
"""Given a linked list, return a new linked list with one node per distinct value of the input, holding how many times that value occurs. Order the output by the first occurrence of each distinct value in the input.

Constraints: 1 ≤ list length ≤ 2000, 1 ≤ Node.val ≤ 10⁵.""", frequenciesOfElements,
 [[[1, 1, 2, 1, 2, 3]], [[1, 1, 2, 2, 2]], [[6, 5, 4, 3, 2, 1]]]
 + [[arr(ri(1, 50), 1, 8)] for _ in range(4)] + [[arr(2000, 1, 300)], [arr(2000, 1, 10**5)]])

def modifiedList(nums, head):
    s = set(nums); return [v for v in head if v not in s]
check(modifiedList, lambda nums, h: [v for v in h if all(v != x for x in nums)],
      lambda: (lambda h: [arr(ri(1, 4), 1, 6), h])(arr(ri(1, 8), 1, 6)))
def mlCase(n, m, V):
    h = arr(n, 1, V)
    while True:
        nums = list(set(arr(m, 1, V)))
        if any(v not in nums for v in h): return [nums, h]
P(3217, "modifiedList", [["nums", "number[]"], ["head", "ListNode"]], "ListNode",
"""Remove from the linked list every node whose value appears in the array `nums` (whose values are distinct), and return the head of the remaining list. At least one node is guaranteed to remain.

Constraints: 1 ≤ nums.length ≤ 1500, 1 ≤ list length ≤ 1500, 1 ≤ nums[i], Node.val ≤ 10⁵, nums has distinct values.""", modifiedList,
 [[[1, 2, 3], [1, 2, 3, 4, 5]], [[1], [1, 2, 1, 2, 1, 2]], [[5], [1, 2, 3, 4]]]
 + [mlCase(ri(1, 40), ri(1, 10), 15) for _ in range(4)] + [mlCase(1500, 1500, 1500), mlCase(1500, 1, 10**5)])

def toArray(head): return head[:]
P(3263, "toArray", [["head", "ListNode"]], "number[]",
"""You are given the head of a linked list (in the original version it is doubly linked; only the forward links matter here). Return the node values from head to tail as an array.

Constraints: 1 ≤ list length ≤ 50, 1 ≤ Node.val ≤ 50.""", toArray,
 [[[1, 2, 3, 4, 3, 2, 1]], [[2, 2, 2, 2, 2]], [[3, 2, 3, 2, 3, 2]]] + [[arr(ri(1, 50), 1, 50)] for _ in range(5)])

def getDecimalValue(head):
    v = 0
    for b in head: v = v * 2 + b
    return v
check(getDecimalValue, lambda h: int("".join(map(str, h)), 2), lambda: [[1] + arr(ri(0, 10), 0, 1)])
P(1290, "getDecimalValue", [["head", "ListNode"]], "number",
"""Each node of a linked list holds a bit, 0 or 1. Read from head to tail, the bits form a binary number with the most significant bit first. Return its decimal value.

Constraints: 1 ≤ list length ≤ 30, Node.val is 0 or 1, the list is non-empty, and the value fits in a 32-bit signed integer.""", getDecimalValue,
 [[[1, 0, 1]], [[0]], [[1, 1, 1, 1]], [[0, 0, 1]]] + [[[1] + arr(ri(0, 29), 0, 1)] for _ in range(4)] + [[[1] * 30], [[1] + [0] * 29]])

def deleteNodes(head, m, n):
    out = []; i = 0
    while i < len(head): out += head[i:i + m]; i += m + n
    return out
def dn_b(head, m, n): return [v for i, v in enumerate(head) if i % (m + n) < m]
check(deleteNodes, dn_b, lambda: [arr(ri(1, 15), 1, 9), ri(1, 4), ri(1, 4)])
P(1474, "deleteNodes", [["head", "ListNode"], ["m", "number"], ["n", "number"]], "ListNode",
"""Walk a linked list from the head and repeat: keep the next `m` nodes, then delete the following `n` nodes, until the list ends (fewer nodes than needed at the end are kept or deleted as far as they go). Return the head of the modified list.

Constraints: 1 ≤ list length ≤ 2000, 1 ≤ Node.val ≤ 1000, 1 ≤ m, n ≤ 1000.""", deleteNodes,
 [[list(range(1, 14)), 2, 3], [list(range(1, 12)), 1, 3], [[1, 2, 3], 5, 1]]
 + [[arr(ri(1, 50), 1, 100), ri(1, 6), ri(1, 6)] for _ in range(4)] + [[arr(2000, 1, 1000), 7, 2], [arr(2000, 1, 1000), 1000, 1000]])

def mergeInBetween(list1, a, b, list2): return list1[:a] + list2 + list1[b + 1:]
def mib_b(list1, a, b, list2):
    h1 = lnode(list1); h2 = lnode(list2); p = h1
    for _ in range(a - 1): p = p.next
    q = p
    for _ in range(b - a + 2): q = q.next
    t = h2
    while t.next: t = t.next
    p.next = h2; t.next = q
    return llist(h1)
def mibCase(n, m):
    a = ri(1, n - 2); return [arr(n, 0, 10**4), a, ri(a, n - 2), arr(m, 0, 10**4)]
check(mergeInBetween, mib_b, lambda: mibCase(ri(3, 10), ri(1, 5)))
P(1669, "mergeInBetween", [["list1", "ListNode"], ["a", "number"], ["b", "number"], ["list2", "ListNode"]], "ListNode",
"""Nodes of `list1` are indexed from 0. Remove the nodes of `list1` with indices `a` through `b` inclusive and put the whole of `list2` in their place. Return the head of the result.

Constraints: 3 ≤ list1.length ≤ 1500, 1 ≤ a ≤ b < list1.length - 1, 1 ≤ list2.length ≤ 800, 0 ≤ Node.val ≤ 10⁴.""", mergeInBetween,
 [[[10, 11, 12, 13, 14, 15], 3, 4, [7, 8, 9]], [[0, 1, 2], 1, 1, [5, 5]], [[1, 2, 3, 4, 5, 6, 7], 1, 5, [9]]]
 + [mibCase(ri(3, 40), ri(1, 20)) for _ in range(4)] + [mibCase(800, 800), [arr(1500, 0, 10**4), 1, 1498, [0]]])

def deleteDuplicatesUnsorted(head):
    c = Counter(head); return [v for v in head if c[v] == 1]
check(deleteDuplicatesUnsorted, lambda h: [v for v in h if h.count(v) == 1], lambda: [arr(ri(1, 10), 1, 6)])
P(1836, "deleteDuplicatesUnsorted", [["head", "ListNode"]], "ListNode",
"""A linked list is not sorted. Find every value that occurs more than once and delete all nodes holding such values. Keep the remaining nodes in their order and return the head (possibly an empty list).

Constraints: 1 ≤ list length ≤ 1500, 1 ≤ Node.val ≤ 10⁵.""", deleteDuplicatesUnsorted,
 [[[1, 2, 3, 2]], [[2, 1, 1, 2]], [[3, 2, 2, 1, 3, 2, 4]], [[5]]]
 + [[arr(ri(1, 50), 1, 30)] for _ in range(4)] + [[arr(1500, 1, 1000)], [arr(1500, 1, 10**5)]])

def nodesBetweenCriticalPoints(head):
    cp = [i for i in range(1, len(head) - 1) if (head[i] - head[i - 1]) * (head[i] - head[i + 1]) > 0]
    if len(cp) < 2: return [-1, -1]
    return [min(cp[i + 1] - cp[i] for i in range(len(cp) - 1)), cp[-1] - cp[0]]
def nbcp_b(head):
    cp = [i for i in range(1, len(head) - 1) if head[i] > max(head[i - 1], head[i + 1]) or head[i] < min(head[i - 1], head[i + 1])]
    d = [abs(x - y) for x in cp for y in cp if x != y]
    return [min(d), max(d)] if d else [-1, -1]
check(nodesBetweenCriticalPoints, nbcp_b, lambda: [arr(ri(2, 12), 1, 4)])
P(2058, "nodesBetweenCriticalPoints", [["head", "ListNode"]], "number[]",
"""A node is a critical point if it has both a previous and a next node and its value is strictly greater than both neighbours (a local maximum) or strictly smaller than both (a local minimum). Using node positions in the list, return `[minDistance, maxDistance]`: the smallest and largest distance between two distinct critical points. If there are fewer than two critical points, return `[-1, -1]`.

Constraints: 2 ≤ list length ≤ 6000, 1 ≤ Node.val ≤ 10⁵.""", nodesBetweenCriticalPoints,
 [[[3, 1]], [[5, 3, 1, 2, 5, 1, 2]], [[1, 3, 2, 2, 3, 2, 2, 2, 7]], [[2, 3, 3, 2]]]
 + [[arr(ri(2, 50), 1, 5)] for _ in range(4)] + [[arr(3000, 1, 10**5)], [[1, 2] * 3000]])

def reverseEvenLengthGroups(head):
    out = []; i = 0; g = 1
    while i < len(head):
        part = head[i:i + g]
        out += part[::-1] if len(part) % 2 == 0 else part
        i += g; g += 1
    return out
def relg_b(head):
    h = lnode(head); prev = h; g = 2
    if not h: return []
    while prev.next:
        cnt = 0; t = prev
        while t.next and cnt < g: t = t.next; cnt += 1
        if cnt % 2 == 0:
            cur = prev.next; nxt = t.next; p = nxt
            first = cur
            while cur is not nxt:
                q = cur.next; cur.next = p; p = cur; cur = q
            prev.next = t; prev = first
        else: prev = t
        g += 1
    return llist(h)
check(reverseEvenLengthGroups, relg_b, lambda: [arr(ri(1, 25), 0, 9)])
P(2074, "reverseEvenLengthGroups", [["head", "ListNode"]], "ListNode",
"""Split a linked list, from the head, into consecutive groups of sizes 1, 2, 3, 4, ... The last group may be shorter than its intended size because the list runs out. Reverse the nodes of every group whose actual length is even, leave odd-length groups as they are, and return the head.

Constraints: 1 ≤ list length ≤ 2500, 0 ≤ Node.val ≤ 1000.""", reverseEvenLengthGroups,
 [[[5, 2, 6, 3, 9, 1, 7, 3, 8, 4]], [[1, 1, 0, 6]], [[1, 1, 0, 6, 5]], [[2]]]
 + [[arr(ri(1, 60), 0, 100)] for _ in range(4)] + [[arr(2500, 0, 1000)]])

def mergeNodes(head):
    out = []; s = 0
    for v in head[1:]:
        if v == 0: out.append(s); s = 0
        else: s += v
    return out
def mn_b(head):
    z = [i for i, v in enumerate(head) if v == 0]
    return [sum(head[z[i]:z[i + 1]]) for i in range(len(z) - 1)]
def mnCase(k, L, V):
    a = [0]
    for _ in range(k): a += arr(ri(1, L), 1, V) + [0]
    return [a]
check(mergeNodes, mn_b, lambda: mnCase(ri(1, 4), 3, 9))
P(2181, "mergeNodes", [["head", "ListNode"]], "ListNode",
"""A linked list starts and ends with a node of value 0, and no two 0 nodes are adjacent. For each stretch of nodes between two consecutive 0s, replace the stretch by a single node holding its sum. Return the list of these sums, with no 0 nodes.

Constraints: 3 ≤ list length ≤ 3000, 0 ≤ Node.val ≤ 1000, the list starts and ends with 0, no two consecutive nodes are both 0.""", mergeNodes,
 [[[0, 3, 1, 0, 4, 5, 2, 0]], [[0, 1, 0, 3, 0, 2, 2, 0]], [[0, 7, 0]]]
 + [mnCase(ri(1, 10), 5, 1000) for _ in range(4)] + [mnCase(400, 4, 1000), mnCase(1, 2900, 1000)])

def spiralMatrix(m, n, head):
    g = [[-1] * n for _ in range(m)]; r = c = d = 0; D = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    for v in head:
        g[r][c] = v
        nr, nc = r + D[d][0], c + D[d][1]
        if not (0 <= nr < m and 0 <= nc < n and g[nr][nc] == -1):
            d = (d + 1) % 4; nr, nc = r + D[d][0], c + D[d][1]
        r, c = nr, nc
    return g
def sm_b(m, n, head):
    g = [[-1] * n for _ in range(m)]; cells = []; t, b, l, rr = 0, m - 1, 0, n - 1
    while t <= b and l <= rr:
        cells += [(t, j) for j in range(l, rr + 1)]
        cells += [(i, rr) for i in range(t + 1, b + 1)]
        if t < b: cells += [(b, j) for j in range(rr - 1, l - 1, -1)]
        if l < rr: cells += [(i, l) for i in range(b - 1, t, -1)]
        t += 1; b -= 1; l += 1; rr -= 1
    for (i, j), v in zip(cells, head): g[i][j] = v
    return g
def smCase(M, N):
    m, n = ri(1, M), ri(1, N); return [m, n, arr(ri(1, m * n), 0, 1000)]
check(spiralMatrix, sm_b, lambda: smCase(5, 5))
P(2326, "spiralMatrix", [["m", "number"], ["n", "number"], ["head", "ListNode"]], "number[][]",
"""Fill an `m x n` matrix with the values of a linked list, in order, following a clockwise spiral that starts at the top-left cell: go right along the top row, then down the right column, then left along the bottom row, then up, and keep turning inward. If the list runs out, the remaining cells hold -1. Return the matrix.

Constraints: 1 ≤ m, n ≤ 40, 1 ≤ list length ≤ m·n, 0 ≤ Node.val ≤ 1000.""", spiralMatrix,
 [[3, 5, [3, 0, 2, 6, 8, 1, 7, 9, 4, 2, 5, 5, 0]], [1, 4, [0, 1, 2]], [2, 2, [1, 2, 3, 4]], [4, 1, [5, 6, 7, 8]]]
 + [smCase(10, 10) for _ in range(4)] + [[40, 40, arr(1600, 0, 1000)], [40, 30, arr(500, 0, 1000)]])

def insertGreatestCommonDivisors(head):
    out = [head[0]]
    for v in head[1:]: out += [math.gcd(out[-1], v), v]
    return out
def igcd_b(head):
    out = []
    for i, v in enumerate(head):
        if i: out.append(max(d for d in range(1, min(v, head[i - 1]) + 1) if v % d == 0 and head[i - 1] % d == 0))
        out.append(v)
    return out
check(insertGreatestCommonDivisors, igcd_b, lambda: [arr(ri(1, 6), 1, 60)])
P(2807, "insertGreatestCommonDivisors", [["head", "ListNode"]], "ListNode",
"""Between every pair of adjacent nodes of a linked list, insert a new node whose value is the greatest common divisor of the two values. Return the head of the longer list.

Constraints: 1 ≤ list length ≤ 1500, 1 ≤ Node.val ≤ 1000.""", insertGreatestCommonDivisors,
 [[[18, 6, 10, 3]], [[7]], [[12, 8, 8]]] + [[arr(ri(2, 40), 1, 1000)] for _ in range(4)] + [[arr(1500, 1, 1000)]])

def splitListToParts(head, k):
    n = len(head); q, r = divmod(n, k); out = []; i = 0
    for j in range(k):
        s = q + (j < r); out.append(head[i:i + s]); i += s
    return out
def slp_b(head, k):
    parts = [[] for _ in range(k)]; sizes = [0] * k
    for t in range(len(head)): sizes[min(range(k), key=lambda j: (sizes[j], j))] += 1
    i = 0
    for j in range(k): parts[j] = head[i:i + sizes[j]]; i += sizes[j]
    return parts
check(splitListToParts, slp_b, lambda: [arr(ri(0, 12), 0, 9), ri(1, 6)])
P(725, "splitListToParts", [["head", "ListNode"], ["k", "number"]], "number[][]",
"""Cut a linked list into exactly `k` consecutive parts, in order. The sizes of any two parts may differ by at most one, and earlier parts are never smaller than later ones; some parts may be empty if the list is short. Return the parts as arrays of node values (an empty part is `[]`).

Constraints: 0 ≤ list length ≤ 1000, 0 ≤ Node.val ≤ 1000, 1 ≤ k ≤ 50.""", splitListToParts,
 [[[1, 2, 3], 5], [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3], [[], 2]]
 + [[arr(ri(1, 40), 0, 1000), ri(1, 50)] for _ in range(4)] + [[arr(1000, 0, 1000), 50], [arr(1000, 0, 1000), 1]])

def numComponents(head, nums):
    s = set(nums)
    return sum(1 for i, v in enumerate(head) if v in s and (i + 1 == len(head) or head[i + 1] not in s))
def nc_b(head, nums):
    return len([g for g in "".join("1" if v in nums else "0" for v in head).split("0") if g])
def ncCase(n):
    h = R.sample(range(n), n); return [h, R.sample(range(n), ri(1, n))]
check(numComponents, nc_b, lambda: ncCase(ri(1, 10)))
P(817, "numComponents", [["head", "ListNode"], ["nums", "number[]"]], "number",
"""A linked list holds distinct values `0` to `n - 1` in some order. `nums` is a subset of those values. Two values of `nums` are connected if their nodes are adjacent in the list. Return the number of connected components, that is, the number of maximal runs of consecutive nodes whose values all belong to `nums`.

Constraints: 1 ≤ n ≤ 2000, the list holds each of 0..n-1 once, 1 ≤ nums.length ≤ n, nums has distinct values.""", numComponents,
 [[[0, 1, 2, 3], [0, 1, 3]], [[0, 1, 2, 3, 4], [0, 3, 1, 4]], [[2, 0, 1], [1]]]
 + [ncCase(ri(1, 40)) for _ in range(4)] + [ncCase(2000), ncCase(1000)])

def removeZeroSumSublists(head):
    ps = [0]; vals = []; idx = {0: 0}
    for v in head:
        s = ps[-1] + v
        if s in idx:
            k = idx[s]
            for t in ps[k + 1:]: del idx[t]
            del ps[k + 1:]; del vals[k:]
        else:
            ps.append(s); vals.append(v); idx[s] = len(ps) - 1
    return vals
def rzs_b(head):
    kept = []
    for v in head:
        kept.append(v)
        for i in range(len(kept)):
            if sum(kept[i:]) == 0: del kept[i:]; break
    return kept
check(removeZeroSumSublists, rzs_b, lambda: [arr(ri(1, 12), -3, 3)])
P(1171, "removeZeroSumSublists", [["head", "ListNode"]], "ListNode",
"""Repeatedly deleting runs of consecutive nodes that sum to 0 can end in different lists, so this version fixes the order. Walk the input from head to tail, appending each node to a result list. Right after each append, if the result list ends with a run of consecutive nodes summing to 0, delete that run (at most one such run can exist at that moment). Return the final result list. No zero-sum run remains in it.

Constraints: 1 ≤ list length ≤ 1000, -1000 ≤ Node.val ≤ 1000.""", removeZeroSumSublists,
 [[[1, 2, -3, 3, 1]], [[1, 2, 3, -3, 4]], [[1, 2, 3, -3, -2]], [[0]], [[5, -5, 5, -5]]]
 + [[arr(ri(1, 40), -5, 5)] for _ in range(3)] + [[arr(1000, -10, 10)], [arr(1000, -1000, 1000)]])

def flatten(lists, links):
    child = {(i, j): k for i, j, k in links}; out = []; st = [(0, 0)]
    while st:
        i, j = st.pop()
        if j >= len(lists[i]): continue
        out.append(lists[i][j]); st.append((i, j + 1))
        if (i, j) in child: st.append((child[(i, j)], 0))
    return out
def fl_b(lists, links):
    ch = {(i, j): k for i, j, k in links}
    def go(i): return [x for j, v in enumerate(lists[i]) for x in [v] + (go(ch[(i, j)]) if (i, j) in ch else [])]
    return go(0)
def flCase(c, L, V):
    lists = [arr(ri(1, L), 1, V) for _ in range(c)]; used = set(); links = []
    for k in range(1, c):
        while True:
            i = ri(0, k - 1); j = ri(0, len(lists[i]) - 1)
            if (i, j) not in used: break
        used.add((i, j)); links.append([i, j, k])
    R.shuffle(links)
    return [lists, links]
check(flatten, fl_b, lambda: flCase(ri(1, 5), 4, 9))
P(430, "flatten", [["lists", "number[][]"], ["links", "number[][]"]], "number[]",
"""A multilevel doubly linked list has nodes with `next`, `prev` and `child` pointers; a child pointer leads to the head of another such list. Here it is given as plain data: `lists[i]` holds the values of the i-th list from head to tail, `lists[0]` is the top level, and each `links` entry `[i, j, k]` says the node at index `j` of list `i` has list `k` as its child. Every list except list 0 is the child of exactly one node, and a node has at most one child.

Flatten the structure into a single level: each node's child list (itself flattened) is inserted right after that node and before the node's original `next`. Return the values of the flattened list in order.

Constraints: 1 ≤ lists.length ≤ 200, 1 ≤ lists[i].length, total number of nodes ≤ 1000, 1 ≤ value ≤ 10⁵, links.length = lists.length - 1.""", flatten,
 [[[[1, 2, 3, 4, 5, 6], [7, 8, 9, 10], [11, 12]], [[0, 2, 1], [1, 1, 2]]], [[[1, 2], [3]], [[0, 0, 1]]], [[[4]], []]]
 + [flCase(ri(1, 12), 6, 100) for _ in range(4)] + [flCase(200, 9, 10**5), flCase(10, 100, 10**5)])

# ======================= design classes =======================

def lruCache(ops, args):
    out = []; c = OrderedDict(); cap = 0
    for op, a in zip(ops, args):
        if op == "LRUCache": cap = a[0]; c = OrderedDict()
        elif op == "get":
            if a[0] in c: c.move_to_end(a[0]); out.append(c[a[0]])
            else: out.append(-1)
        else:
            if a[0] in c: c.move_to_end(a[0])
            c[a[0]] = a[1]
            if len(c) > cap: c.popitem(last=False)
    return out
def lru_b(ops, args):
    out = []; L = []; cap = 0
    for op, a in zip(ops, args):
        if op == "LRUCache": cap = a[0]
        elif op == "get":
            hit = [e for e in L if e[0] == a[0]]
            if hit: L.remove(hit[0]); L.append(hit[0]); out.append(hit[0][1])
            else: out.append(-1)
        else:
            L = [e for e in L if e[0] != a[0]] + [[a[0], a[1]]]
            if len(L) > cap: L.pop(0)
    return out
def cacheCase(m, cap, K, ctor):
    ops = [ctor]; args = [[cap]]
    for _ in range(m):
        if R.random() < .5: ops.append("put"); args.append([ri(0, K), ri(0, 10**5)])
        else: ops.append("get"); args.append([ri(0, K)])
    return [ops, args]
check(lruCache, lru_b, lambda: cacheCase(ri(1, 20), ri(1, 4), 6, "LRUCache"))
P(146, "lruCache", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate a least-recently-used cache. `ops[i]` is an operation and `args[i]` its arguments:

- `"LRUCache"` with `[capacity]`: create an empty cache that holds at most `capacity` keys. Always the first operation; no output.
- `"get"` with `[key]`: output the value stored for `key`, or -1 if it is absent. A successful get counts as a use of the key.
- `"put"` with `[key, value]`: store or overwrite the value of `key`, which counts as a use. If this makes the cache exceed its capacity, evict the key whose last use is oldest. No output.

Return the outputs of the `get` operations in order. Aim for O(1) per operation.

Constraints: 1 ≤ capacity ≤ 700, 0 ≤ key ≤ 10⁴, 0 ≤ value ≤ 10⁵, 2 ≤ ops.length ≤ 701.""", lruCache,
 [[["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"], [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]],
  [["LRUCache", "put", "put", "get", "get"], [[1], [5, 50], [5, 51], [5], [6]]],
  [["LRUCache", "get", "put", "get"], [[3], [7], [7, 0], [7]]]]
 + [cacheCase(ri(10, 60), ri(1, 5), 10, "LRUCache") for _ in range(4)] + [cacheCase(700, 50, 200, "LRUCache"), cacheCase(700, 700, 10**4, "LRUCache")])

def lfuCache(ops, args):
    out = []; cap = 0; kv = {}; kf = {}; fl = defaultdict(OrderedDict); mf = 0
    def touch(k):
        nonlocal mf
        f = kf[k]; del fl[f][k]
        if not fl[f]:
            del fl[f]
            if mf == f: mf = f + 1
        kf[k] = f + 1; fl[f + 1][k] = None
    for op, a in zip(ops, args):
        if op == "LFUCache": cap = a[0]
        elif op == "get":
            if a[0] in kv: touch(a[0]); out.append(kv[a[0]])
            else: out.append(-1)
        else:
            k, v = a
            if k in kv: kv[k] = v; touch(k); continue
            if len(kv) == cap:
                ev, _ = fl[mf].popitem(last=False)
                if not fl[mf]: del fl[mf]
                del kv[ev]; del kf[ev]
            kv[k] = v; kf[k] = 1; fl[1][k] = None; mf = 1
    return out
def lfu_b(ops, args):
    out = []; cap = 0; E = {}; t = 0
    for op, a in zip(ops, args):
        t += 1
        if op == "LFUCache": cap = a[0]
        elif op == "get":
            if a[0] in E: e = E[a[0]]; e[1] += 1; e[2] = t; out.append(e[0])
            else: out.append(-1)
        else:
            k, v = a
            if k in E: E[k][0] = v; E[k][1] += 1; E[k][2] = t; continue
            if len(E) == cap: del E[min(E, key=lambda x: (E[x][1], E[x][2]))]
            E[k] = [v, 1, t]
    return out
check(lfuCache, lfu_b, lambda: cacheCase(ri(1, 25), ri(1, 4), 6, "LFUCache"))
P(460, "lfuCache", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Simulate a least-frequently-used cache. Each key in the cache has a use counter, set to 1 when the key is inserted and increased by 1 on every later `get` or `put` of that key. `ops[i]` is an operation and `args[i]` its arguments:

- `"LFUCache"` with `[capacity]`: create an empty cache holding at most `capacity` keys. Always the first operation; no output.
- `"get"` with `[key]`: output the key's value, or -1 if absent.
- `"put"` with `[key, value]`: if the key is present, overwrite its value. Otherwise, if the cache is full, first evict the key with the smallest use counter, breaking ties by evicting the one whose last use is oldest; then insert the key. No output.

Return the outputs of the `get` operations in order. Aim for O(1) per operation.

Constraints: 1 ≤ capacity ≤ 700, 0 ≤ key ≤ 10⁴, 0 ≤ value ≤ 10⁵, 2 ≤ ops.length ≤ 701.""", lfuCache,
 [[["LFUCache", "put", "put", "get", "put", "get", "get", "put", "get", "get", "get"], [[2], [1, 1], [2, 2], [1], [3, 3], [2], [3], [4, 4], [1], [3], [4]]],
  [["LFUCache", "put", "get", "put", "get", "get"], [[1], [2, 1], [2], [3, 2], [2], [3]]],
  [["LFUCache", "put", "put", "put", "get", "get", "get"], [[2], [1, 10], [1, 11], [2, 20], [1], [2], [3]]]]
 + [cacheCase(ri(10, 60), ri(1, 5), 10, "LFUCache") for _ in range(4)] + [cacheCase(700, 40, 200, "LFUCache"), cacheCase(700, 700, 10**4, "LFUCache")])

def phoneDirectory(ops, args):
    out = []; free = []; used = set()
    for op, a in zip(ops, args):
        if op == "PhoneDirectory": free = list(range(a[0])); heapq.heapify(free); used = set()
        elif op == "get":
            if free: x = heapq.heappop(free); used.add(x); out.append(x)
            else: out.append(-1)
        elif op == "check": out.append(0 if a[0] in used else 1)
        else:
            if a[0] in used: used.remove(a[0]); heapq.heappush(free, a[0])
    return out
def pd_b(ops, args):
    out = []; av = []
    for op, a in zip(ops, args):
        if op == "PhoneDirectory": av = [True] * a[0]
        elif op == "get":
            i = next((i for i, f in enumerate(av) if f), -1)
            if i >= 0: av[i] = False
            out.append(i)
        elif op == "check": out.append(int(av[a[0]]))
        else: av[a[0]] = True
    return out
def pdCase(m, n):
    ops = ["PhoneDirectory"]; args = [[n]]
    for _ in range(m):
        o = R.choice(["get", "get", "check", "release"]); ops.append(o); args.append([] if o == "get" else [ri(0, n - 1)])
    return [ops, args]
check(phoneDirectory, pd_b, lambda: pdCase(ri(1, 20), ri(1, 5)))
P(379, "phoneDirectory", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Manage a pool of phone numbers `0` to `maxNumbers - 1`, all available at the start. `ops[i]` is an operation and `args[i]` its arguments:

- `"PhoneDirectory"` with `[maxNumbers]`: create the pool. Always the first operation; no output.
- `"get"` with `[]`: hand out the smallest available number and output it (it is no longer available); output -1 if none is available.
- `"check"` with `[number]`: output 1 if `number` is available, otherwise 0.
- `"release"` with `[number]`: make `number` available again (nothing happens if it already is). No output.

Return the outputs in order. (The original lets `get` return any available number; here it must be the smallest.)

Constraints: 1 ≤ maxNumbers ≤ 10⁴, 0 ≤ number < maxNumbers, 2 ≤ ops.length ≤ 801.""", phoneDirectory,
 [[["PhoneDirectory", "get", "get", "check", "get", "check", "release", "check"], [[3], [], [], [2], [], [2], [2], [2]]],
  [["PhoneDirectory", "get", "get", "release", "get"], [[1], [], [], [0], []]],
  [["PhoneDirectory", "get", "get", "release", "get", "check"], [[5], [], [], [0], [], [1]]]]
 + [pdCase(ri(10, 60), ri(1, 10)) for _ in range(4)] + [pdCase(800, 300), pdCase(800, 10**4)])

def allOne(ops, args):
    cnt = {}; out = []
    for op, a in zip(ops, args):
        if op == "inc": cnt[a[0]] = cnt.get(a[0], 0) + 1
        elif op == "dec":
            cnt[a[0]] -= 1
            if not cnt[a[0]]: del cnt[a[0]]
        elif op == "getMaxKey": out.append(min(cnt, key=lambda k: (-cnt[k], k)) if cnt else "")
        elif op == "getMinKey": out.append(min(cnt, key=lambda k: (cnt[k], k)) if cnt else "")
    return out
def ao_b(ops, args):
    bag = []; out = []
    for op, a in zip(ops, args):
        if op == "inc": bag.append(a[0])
        elif op == "dec": bag.remove(a[0])
        elif op in ("getMaxKey", "getMinKey"):
            c = Counter(bag)
            if not c: out.append(""); continue
            t = max(c.values()) if op == "getMaxKey" else min(c.values())
            out.append(sorted(k for k in c if c[k] == t)[0])
    return out
def aoCase(m, keys):
    ops = ["AllOne"]; args = [[]]; cnt = Counter()
    for _ in range(m):
        r = R.random()
        if r < .45: k = R.choice(keys); cnt[k] += 1; ops.append("inc"); args.append([k])
        elif r < .65 and +cnt:
            k = R.choice(sorted(+cnt)); cnt[k] -= 1; ops.append("dec"); args.append([k])
        else: ops.append(R.choice(["getMaxKey", "getMinKey"])); args.append([])
    return [ops, args]
KEYS = ["a", "b", "ab", "ba", "cat", "dog", "x", "leet", "code", "zz"]
check(allOne, ao_b, lambda: aoCase(ri(1, 25), KEYS[:ri(1, 5)]))
P(432, "allOne", [["ops", "string[]"], ["args", "string[][]"]], "string[]",
"""Keep a counter for string keys. `ops[i]` is an operation and `args[i]` its arguments:

- `"AllOne"` with `[]`: start with no keys. Always the first operation; no output.
- `"inc"` with `[key]`: add 1 to the count of `key` (a new key starts at 1). No output.
- `"dec"` with `[key]`: subtract 1 from the count of `key`, which is present; a key whose count reaches 0 is removed. No output.
- `"getMaxKey"` with `[]`: output a key with the highest count; among ties, the lexicographically smallest. Output `""` if there are no keys.
- `"getMinKey"` with `[]`: output a key with the lowest count; among ties, the lexicographically smallest. Output `""` if there are no keys.

Return the outputs in order. (The original accepts any tied key and asks for O(1) per operation; here ties are fixed so the answer is unique.)

Constraints: 2 ≤ ops.length ≤ 701, 1 ≤ key.length ≤ 10, keys are lowercase letters, at most 100 distinct keys.""", allOne,
 [[["AllOne", "inc", "inc", "inc", "getMaxKey", "getMinKey", "inc", "getMaxKey", "getMinKey"], [[], ["hello"], ["hello"], ["leet"], [], [], ["leet"], [], []]],
  [["AllOne", "getMaxKey", "inc", "dec", "getMinKey"], [[], [], ["a"], ["a"], []]],
  [["AllOne", "inc", "inc", "inc", "dec", "getMaxKey", "getMinKey"], [[], ["b"], ["a"], ["b"], ["b"], [], []]]]
 + [aoCase(ri(10, 60), KEYS) for _ in range(4)] + [aoCase(700, KEYS), aoCase(700, [word(ri(1, 6), "abcdefghij") for _ in range(100)])])

def circularQueue(ops, args):
    out = []; q = deque(); k = 0
    for op, a in zip(ops, args):
        if op == "MyCircularQueue": k = a[0]
        elif op == "enQueue":
            ok = len(q) < k
            if ok: q.append(a[0])
            out.append(int(ok))
        elif op == "deQueue":
            out.append(int(bool(q)))
            if q: q.popleft()
        elif op == "Front": out.append(q[0] if q else -1)
        elif op == "Rear": out.append(q[-1] if q else -1)
        elif op == "isEmpty": out.append(int(not q))
        else: out.append(int(len(q) == k))
    return out
def cq_b(ops, args):
    out = []; buf = []; k = 0; head = 0; size = 0
    for op, a in zip(ops, args):
        if op == "MyCircularQueue": k = a[0]; buf = [0] * k
        elif op == "enQueue":
            if size < k: buf[(head + size) % k] = a[0]; size += 1; out.append(1)
            else: out.append(0)
        elif op == "deQueue":
            if size: head = (head + 1) % k; size -= 1; out.append(1)
            else: out.append(0)
        elif op == "Front": out.append(buf[head] if size else -1)
        elif op == "Rear": out.append(buf[(head + size - 1) % k] if size else -1)
        elif op == "isEmpty": out.append(int(size == 0))
        else: out.append(int(size == k))
    return out
def dsCase(m, k, ctor, names, withArg):
    ops = [ctor]; args = [[k]]
    for _ in range(m):
        o = R.choice(names); ops.append(o); args.append([ri(0, 1000)] if o in withArg else [])
    return [ops, args]
CQ = ["enQueue", "enQueue", "enQueue", "deQueue", "deQueue", "Front", "Rear", "isEmpty", "isFull"]
check(circularQueue, cq_b, lambda: dsCase(ri(1, 25), ri(1, 4), "MyCircularQueue", CQ, {"enQueue"}))
P(622, "circularQueue", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a fixed-size circular (ring-buffer) queue. `ops[i]` is an operation and `args[i]` its arguments. Booleans are reported as 1 (true) and 0 (false):

- `"MyCircularQueue"` with `[k]`: create an empty queue of capacity `k`. Always the first operation; no output.
- `"enQueue"` with `[value]`: add `value` at the rear if there is room; output 1 on success, 0 if full.
- `"deQueue"` with `[]`: remove the front element; output 1 on success, 0 if empty.
- `"Front"` / `"Rear"` with `[]`: output the front / rear element, or -1 if empty.
- `"isEmpty"` / `"isFull"` with `[]`: output 1 or 0.

Return all outputs in order. Do not use a built-in queue; use a fixed array.

Constraints: 1 ≤ k ≤ 1000, 0 ≤ value ≤ 1000, 2 ≤ ops.length ≤ 701.""", circularQueue,
 [[["MyCircularQueue", "enQueue", "enQueue", "enQueue", "enQueue", "Rear", "isFull", "deQueue", "enQueue", "Rear", "Front"], [[3], [1], [2], [3], [4], [], [], [], [4], [], []]],
  [["MyCircularQueue", "Front", "deQueue", "isEmpty", "enQueue", "isFull", "Rear"], [[1], [], [], [], [9], [], []]],
  [["MyCircularQueue", "enQueue", "deQueue", "enQueue", "Front", "Rear"], [[2], [5], [], [6], [], []]]]
 + [dsCase(ri(10, 60), ri(1, 6), "MyCircularQueue", CQ, {"enQueue"}) for _ in range(4)]
 + [dsCase(700, 30, "MyCircularQueue", CQ, {"enQueue"}), dsCase(700, 1000, "MyCircularQueue", CQ, {"enQueue"})])

def circularDeque(ops, args):
    out = []; q = deque(); k = 0
    for op, a in zip(ops, args):
        if op == "MyCircularDeque": k = a[0]
        elif op in ("insertFront", "insertLast"):
            ok = len(q) < k
            if ok: (q.appendleft if op == "insertFront" else q.append)(a[0])
            out.append(int(ok))
        elif op in ("deleteFront", "deleteLast"):
            out.append(int(bool(q)))
            if q: (q.popleft if op == "deleteFront" else q.pop)()
        elif op == "getFront": out.append(q[0] if q else -1)
        elif op == "getRear": out.append(q[-1] if q else -1)
        elif op == "isEmpty": out.append(int(not q))
        else: out.append(int(len(q) == k))
    return out
def cd_b(ops, args):
    out = []; L = []; k = 0
    for op, a in zip(ops, args):
        if op == "MyCircularDeque": k = a[0]
        elif op == "insertFront": out.append(int(len(L) < k)); L[:0] = [a[0]] if len(L) < k else []
        elif op == "insertLast": out.append(int(len(L) < k)); L += [a[0]] if len(L) < k else []
        elif op == "deleteFront": out.append(int(len(L) > 0)); L = L[1:]
        elif op == "deleteLast": out.append(int(len(L) > 0)); L = L[:-1]
        elif op == "getFront": out.append(L[0] if L else -1)
        elif op == "getRear": out.append(L[-1] if L else -1)
        elif op == "isEmpty": out.append(int(L == []))
        else: out.append(int(len(L) == k))
    return out
CD = ["insertFront", "insertLast", "insertFront", "insertLast", "deleteFront", "deleteLast", "getFront", "getRear", "isEmpty", "isFull"]
check(circularDeque, cd_b, lambda: dsCase(ri(1, 25), ri(1, 4), "MyCircularDeque", CD, {"insertFront", "insertLast"}))
P(641, "circularDeque", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a fixed-size circular double-ended queue. `ops[i]` is an operation and `args[i]` its arguments. Booleans are reported as 1 (true) and 0 (false):

- `"MyCircularDeque"` with `[k]`: create an empty deque of capacity `k`. Always the first operation; no output.
- `"insertFront"` / `"insertLast"` with `[value]`: add at the front / back if there is room; output 1 on success, 0 if full.
- `"deleteFront"` / `"deleteLast"` with `[]`: remove from the front / back; output 1 on success, 0 if empty.
- `"getFront"` / `"getRear"` with `[]`: output the front / back element, or -1 if empty.
- `"isEmpty"` / `"isFull"` with `[]`: output 1 or 0.

Return all outputs in order.

Constraints: 1 ≤ k ≤ 1000, 0 ≤ value ≤ 1000, 2 ≤ ops.length ≤ 701.""", circularDeque,
 [[["MyCircularDeque", "insertLast", "insertLast", "insertFront", "insertFront", "getRear", "isFull", "deleteLast", "insertFront", "getFront"], [[3], [1], [2], [3], [4], [], [], [], [4], []]],
  [["MyCircularDeque", "getFront", "deleteLast", "insertFront", "getRear", "isFull"], [[1], [], [], [7], [], []]],
  [["MyCircularDeque", "insertFront", "insertFront", "deleteLast", "getFront", "getRear"], [[2], [1], [2], [], [], []]]]
 + [dsCase(ri(10, 60), ri(1, 6), "MyCircularDeque", CD, {"insertFront", "insertLast"}) for _ in range(4)]
 + [dsCase(600, 30, "MyCircularDeque", CD, {"insertFront", "insertLast"}), dsCase(600, 1000, "MyCircularDeque", CD, {"insertFront", "insertLast"})])

def hashSet(ops, args):
    s = set(); out = []
    for op, a in zip(ops, args):
        if op == "add": s.add(a[0])
        elif op == "remove": s.discard(a[0])
        elif op == "contains": out.append(a[0] in s)
    return out
def hs_b(ops, args):
    L = []; out = []
    for op, a in zip(ops, args):
        if op == "add" and a[0] not in L: L.append(a[0])
        elif op == "remove" and a[0] in L: L.remove(a[0])
        elif op == "contains": out.append(any(x == a[0] for x in L))
    return out
def hsCase(m, K):
    ops = ["MyHashSet"]; args = [[]]
    for _ in range(m):
        ops.append(R.choice(["add", "add", "remove", "contains", "contains"])); args.append([ri(0, K)])
    return [ops, args]
check(hashSet, hs_b, lambda: hsCase(ri(1, 25), 8))
P(705, "hashSet", [["ops", "string[]"], ["args", "number[][]"]], "boolean[]",
"""Implement a set of integers without using a built-in hash table. `ops[i]` is an operation and `args[i]` its arguments:

- `"MyHashSet"` with `[]`: start with an empty set. Always the first operation; no output.
- `"add"` with `[key]`: insert `key` (no effect if present). No output.
- `"remove"` with `[key]`: delete `key` (no effect if absent). No output.
- `"contains"` with `[key]`: output whether `key` is in the set.

Return the outputs of the `contains` operations in order.

Constraints: 0 ≤ key ≤ 10⁶, 2 ≤ ops.length ≤ 901.""", hashSet,
 [[["MyHashSet", "add", "add", "contains", "contains", "add", "contains", "remove", "contains"], [[], [1], [2], [1], [3], [2], [2], [2], [2]]],
  [["MyHashSet", "contains", "remove", "contains"], [[], [0], [0], [0]]],
  [["MyHashSet", "add", "add", "remove", "contains"], [[], [1000000], [1000000], [1000000], [1000000]]]]
 + [hsCase(ri(10, 60), 15) for _ in range(4)] + [hsCase(900, 300), hsCase(900, 10**6)])

def hashMap(ops, args):
    d = {}; out = []
    for op, a in zip(ops, args):
        if op == "put": d[a[0]] = a[1]
        elif op == "remove": d.pop(a[0], None)
        elif op == "get": out.append(d.get(a[0], -1))
    return out
def hm_b(ops, args):
    L = []; out = []
    for op, a in zip(ops, args):
        if op == "put": L = [e for e in L if e[0] != a[0]] + [a]
        elif op == "remove": L = [e for e in L if e[0] != a[0]]
        elif op == "get": out.append(next((e[1] for e in L if e[0] == a[0]), -1))
    return out
def hmCase(m, K):
    ops = ["MyHashMap"]; args = [[]]
    for _ in range(m):
        o = R.choice(["put", "put", "remove", "get", "get"]); ops.append(o)
        args.append([ri(0, K), ri(0, 10**6)] if o == "put" else [ri(0, K)])
    return [ops, args]
check(hashMap, hm_b, lambda: hmCase(ri(1, 25), 8))
P(706, "hashMap", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a map from integer keys to integer values without using a built-in hash table. `ops[i]` is an operation and `args[i]` its arguments:

- `"MyHashMap"` with `[]`: start with an empty map. Always the first operation; no output.
- `"put"` with `[key, value]`: set the value for `key`, replacing any old value. No output.
- `"get"` with `[key]`: output the value for `key`, or -1 if absent.
- `"remove"` with `[key]`: delete `key` if present. No output.

Return the outputs of the `get` operations in order.

Constraints: 0 ≤ key, value ≤ 10⁶, 2 ≤ ops.length ≤ 801.""", hashMap,
 [[["MyHashMap", "put", "put", "get", "get", "put", "get", "remove", "get"], [[], [1, 1], [2, 2], [1], [3], [2, 1], [2], [2], [2]]],
  [["MyHashMap", "get", "put", "get"], [[], [0], [0, 0], [0]]],
  [["MyHashMap", "put", "remove", "put", "get"], [[], [7, 70], [7], [7, 71], [7]]]]
 + [hmCase(ri(10, 60), 15) for _ in range(4)] + [hmCase(800, 300), hmCase(800, 10**6)])

def myLinkedList(ops, args):
    d = ListNode(); n = 0; out = []
    def at(i):
        p = d
        for _ in range(i): p = p.next
        return p
    for op, a in zip(ops, args):
        if op == "get": out.append(at(a[0] + 1).val if 0 <= a[0] < n else -1)
        elif op in ("addAtHead", "addAtTail", "addAtIndex"):
            i, v = (0, a[0]) if op == "addAtHead" else (n, a[0]) if op == "addAtTail" else a
            if i <= n: p = at(i); p.next = ListNode(v, p.next); n += 1
        elif op == "deleteAtIndex":
            if 0 <= a[0] < n: p = at(a[0]); p.next = p.next.next; n -= 1
    return out
def mll_b(ops, args):
    L = []; out = []
    for op, a in zip(ops, args):
        if op == "get": out.append(L[a[0]] if a[0] < len(L) else -1)
        elif op == "addAtHead": L.insert(0, a[0])
        elif op == "addAtTail": L.append(a[0])
        elif op == "addAtIndex":
            if a[0] <= len(L): L.insert(a[0], a[1])
        elif op == "deleteAtIndex":
            if a[0] < len(L): del L[a[0]]
    return out
def mllCase(m, I):
    ops = ["MyLinkedList"]; args = [[]]
    for _ in range(m):
        o = R.choice(["get", "get", "addAtHead", "addAtTail", "addAtIndex", "addAtIndex", "deleteAtIndex"]); ops.append(o)
        args.append([ri(0, I), ri(0, 1000)] if o == "addAtIndex" else [ri(0, 1000)] if o in ("addAtHead", "addAtTail") else [ri(0, I)])
    return [ops, args]
check(myLinkedList, mll_b, lambda: mllCase(ri(1, 25), 5))
P(707, "myLinkedList", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement your own linked list (singly or doubly linked) with 0-indexed positions. `ops[i]` is an operation and `args[i]` its arguments:

- `"MyLinkedList"` with `[]`: start with an empty list. Always the first operation; no output.
- `"get"` with `[index]`: output the value at `index`, or -1 if the index is invalid.
- `"addAtHead"` / `"addAtTail"` with `[val]`: insert `val` before the first / after the last element. No output.
- `"addAtIndex"` with `[index, val]`: insert `val` so it ends up at position `index`. If `index` equals the length, append it; if `index` is larger than the length, do nothing. No output.
- `"deleteAtIndex"` with `[index]`: delete the element at `index` if the index is valid. No output.

Return the outputs of the `get` operations in order.

Constraints: 0 ≤ index, val ≤ 1000, 2 ≤ ops.length ≤ 701.""", myLinkedList,
 [[["MyLinkedList", "addAtHead", "addAtTail", "addAtIndex", "get", "deleteAtIndex", "get"], [[], [1], [3], [1, 2], [1], [1], [1]]],
  [["MyLinkedList", "get", "addAtIndex", "addAtIndex", "get", "deleteAtIndex", "get"], [[], [0], [1, 5], [0, 5], [0], [3], [0]]],
  [["MyLinkedList", "addAtTail", "addAtTail", "addAtIndex", "deleteAtIndex", "get", "get"], [[], [4], [6], [2, 8], [0], [0], [1]]]]
 + [mllCase(ri(10, 60), 8) for _ in range(4)] + [mllCase(700, 400), mllCase(700, 30)])

class _SkipNode:
    __slots__ = ("val", "nxt")
    def __init__(self, v, h): self.val = v; self.nxt = [None] * h
def skiplist(ops, args):
    rng = random.Random(7); H = 16; head = _SkipNode(-1, H); out = []
    def path(t):
        upd = [None] * H; p = head
        for lv in range(H - 1, -1, -1):
            while p.nxt[lv] and p.nxt[lv].val < t: p = p.nxt[lv]
            upd[lv] = p
        return upd
    for op, a in zip(ops, args):
        if op == "Skiplist": continue
        upd = path(a[0]); nx = upd[0].nxt[0]; found = nx is not None and nx.val == a[0]
        if op == "search": out.append(found)
        elif op == "add":
            h = 1
            while h < H and rng.random() < .5: h += 1
            nd = _SkipNode(a[0], h)
            for lv in range(h): nd.nxt[lv] = upd[lv].nxt[lv]; upd[lv].nxt[lv] = nd
        else:
            out.append(found)
            if found:
                for lv in range(len(nx.nxt)):
                    if upd[lv].nxt[lv] is nx: upd[lv].nxt[lv] = nx.nxt[lv]
    return out
def sk_b(ops, args):
    bag = []; out = []
    for op, a in zip(ops, args):
        if op == "add": bag.append(a[0])
        elif op == "search": out.append(a[0] in bag)
        elif op == "erase":
            out.append(a[0] in bag)
            if a[0] in bag: bag.remove(a[0])
    return out
def skCase(m, K):
    ops = ["Skiplist"]; args = [[]]
    for _ in range(m): ops.append(R.choice(["add", "add", "search", "erase"])); args.append([ri(0, K)])
    return [ops, args]
check(skiplist, sk_b, lambda: skCase(ri(1, 30), 6))
P(1206, "skiplist", [["ops", "string[]"], ["args", "number[][]"]], "boolean[]",
"""Implement a skiplist, a multiset of integers made of stacked sorted linked lists, giving expected O(log n) operations without a built-in balanced tree. Duplicates are allowed. `ops[i]` is an operation and `args[i]` its arguments:

- `"Skiplist"` with `[]`: start empty. Always the first operation; no output.
- `"search"` with `[target]`: output whether `target` is present.
- `"add"` with `[num]`: insert one copy of `num`. No output.
- `"erase"` with `[num]`: remove one copy of `num` if present; output whether a copy was removed.

Return the outputs of `search` and `erase` in order.

Constraints: 0 ≤ num, target ≤ 2·10⁴, 2 ≤ ops.length ≤ 1001.""", skiplist,
 [[["Skiplist", "add", "add", "add", "search", "add", "search", "erase", "erase", "search"], [[], [1], [2], [3], [0], [4], [1], [0], [1], [1]]],
  [["Skiplist", "add", "add", "erase", "search", "erase", "search"], [[], [5], [5], [5], [5], [5], [5]]],
  [["Skiplist", "search", "erase"], [[], [3], [3]]]]
 + [skCase(ri(10, 60), 10) for _ in range(4)] + [skCase(1000, 300), skCase(1000, 2 * 10**4)])

def fmbQueue(ops, args):
    a = deque(); b = deque(); out = []   # len(a) in {len(b), len(b) - 1}
    def bal():
        if len(a) > len(b): b.appendleft(a.pop())
        elif len(b) > len(a) + 1: a.append(b.popleft())
    for op, x in zip(ops, args):
        if op == "pushFront": a.appendleft(x[0]); bal()
        elif op == "pushMiddle":
            if len(a) == len(b): b.appendleft(x[0])
            else: a.append(x[0])
        elif op == "pushBack": b.append(x[0]); bal()
        elif op.startswith("pop"):
            if not b: out.append(-1); continue
            if op == "popFront": out.append(a.popleft() if a else b.popleft())
            elif op == "popBack": out.append(b.pop())
            else: out.append(a.pop() if len(a) == len(b) else b.popleft())
            bal()
    return out
def fmb_b(ops, args):
    L = []; out = []
    for op, x in zip(ops, args):
        if op == "pushFront": L.insert(0, x[0])
        elif op == "pushMiddle": L.insert(len(L) // 2, x[0])
        elif op == "pushBack": L.append(x[0])
        elif op.startswith("pop"):
            if not L: out.append(-1)
            else: out.append(L.pop(0 if op == "popFront" else -1 if op == "popBack" else (len(L) - 1) // 2))
    return out
FMB = ["pushFront", "pushMiddle", "pushBack", "popFront", "popMiddle", "popBack"]
def fmbCase(m):
    ops = ["FrontMiddleBackQueue"]; args = [[]]
    for _ in range(m):
        o = R.choice(FMB); ops.append(o); args.append([ri(1, 10**9)] if o.startswith("push") else [])
    return [ops, args]
check(fmbQueue, fmb_b, lambda: fmbCase(ri(1, 30)))
P(1670, "fmbQueue", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""Implement a queue that supports pushing and popping at the front, the middle and the back. `ops[i]` is an operation and `args[i]` its arguments:

- `"FrontMiddleBackQueue"` with `[]`: start empty. Always the first operation; no output.
- `"pushFront"` / `"pushBack"` with `[val]`: add `val` at the front / back. No output.
- `"pushMiddle"` with `[val]`: insert `val` so that it ends up at index `floor(len / 2)`, where `len` is the length before the insertion. No output.
- `"popFront"` / `"popBack"` with `[]`: remove and output the front / back element.
- `"popMiddle"` with `[]`: remove and output the element at index `floor((len - 1) / 2)` (the front one of the two middles when the length is even).

Every pop outputs -1 if the queue is empty. Return the outputs of the pops in order.

Constraints: 1 ≤ val ≤ 10⁹, 2 ≤ ops.length ≤ 801.""", fmbQueue,
 [[["FrontMiddleBackQueue", "pushFront", "pushBack", "pushMiddle", "pushMiddle", "popFront", "popMiddle", "popMiddle", "popBack", "popFront"], [[], [1], [2], [3], [4], [], [], [], [], []]],
  [["FrontMiddleBackQueue", "pushMiddle", "pushMiddle", "pushMiddle", "popMiddle", "popMiddle"], [[], [1], [2], [3], [], []]],
  [["FrontMiddleBackQueue", "popBack", "pushBack", "popMiddle"], [[], [], [5], []]]]
 + [fmbCase(ri(10, 60)) for _ in range(4)] + [fmbCase(600), [["FrontMiddleBackQueue"] + ["pushMiddle"] * 400 + ["popMiddle"] * 400, [[]] + [[i] for i in range(1, 401)] + [[]] * 400]])

def mruQueue(ops, args):
    n = 0; L = []; out = []
    for op, a in zip(ops, args):
        if op == "MRUQueue": L = list(range(1, a[0] + 1))
        else: v = L.pop(a[0] - 1); L.append(v); out.append(v)
    return out
def mru_b(ops, args):
    out = []; pos = {}; t = 0
    for op, a in zip(ops, args):
        if op == "MRUQueue": pos = {v: v for v in range(1, a[0] + 1)}; t = a[0]
        else:
            v = sorted(pos, key=pos.get)[a[0] - 1]; t += 1; pos[v] = t; out.append(v)
    return out
def mruCase(n, m):
    return [["MRUQueue"] + ["fetch"] * m, [[n]] + [[ri(1, n)] for _ in range(m)]]
check(mruQueue, mru_b, lambda: mruCase(ri(1, 8), ri(1, 12)))
P(1756, "mruQueue", [["ops", "string[]"], ["args", "number[][]"]], "number[]",
"""A most-recently-used queue starts as `[1, 2, ..., n]`. `ops[i]` is an operation and `args[i]` its arguments:

- `"MRUQueue"` with `[n]`: create the queue. Always the first operation; no output.
- `"fetch"` with `[k]`: take the `k`-th element (1-indexed) out of the queue, move it to the end, and output it.

Return the outputs of the `fetch` operations in order. Can you beat O(n) per fetch?

Constraints: 1 ≤ n ≤ 2000, 1 ≤ k ≤ n, 1 ≤ number of fetches ≤ 800.""", mruQueue,
 [[["MRUQueue", "fetch", "fetch", "fetch", "fetch"], [[8], [3], [5], [2], [8]]], [["MRUQueue", "fetch", "fetch"], [[1], [1], [1]]],
  [["MRUQueue", "fetch", "fetch", "fetch"], [[3], [1], [1], [1]]]]
 + [mruCase(ri(2, 30), ri(5, 40)) for _ in range(4)] + [mruCase(2000, 800), mruCase(50, 800)])

def authManager(ops, ids, times):
    ttl = 0; exp = {}; out = []
    for op, tid, t in zip(ops, ids, times):
        if op == "AuthenticationManager": ttl = t
        elif op == "generate": exp[tid] = t + ttl
        elif op == "renew":
            if exp.get(tid, 0) > t: exp[tid] = t + ttl
        else:
            for k in [k for k, e in exp.items() if e <= t]: del exp[k]
            out.append(len(exp))
    return out
def am_b(ops, ids, times):
    ttl = 0; ev = []; out = []
    for op, tid, t in zip(ops, ids, times):
        if op == "AuthenticationManager": ttl = t
        elif op == "generate": ev.append([tid, t + ttl])
        elif op == "renew":
            live = [e for e in ev if e[0] == tid and e[1] > t]
            if live: live[-1][1] = t + ttl
        else:
            last = {}
            for k, e in ev: last[k] = e
            out.append(sum(1 for e in last.values() if e > t))
    return out
def amCase(m, ttl, ntok, step):
    ops = ["AuthenticationManager"]; ids = [""]; times = [ttl]; t = 0; made = []
    for _ in range(m):
        t += ri(1, step); r = R.random()
        if r < .35 or not made:
            k = "t" + str(len(made)); made.append(k); ops.append("generate"); ids.append(k) if len(made) <= ntok else None
            if len(made) > ntok: made.pop(); ops[-1] = "renew"; ids.append(R.choice(made))
        elif r < .7: ops.append("renew"); ids.append(R.choice(made + ["zz"]))
        else: ops.append("countUnexpiredTokens"); ids.append("")
        times.append(t)
    return [ops, ids, times]
check(authManager, am_b, lambda: amCase(ri(1, 20), ri(1, 6), 5, 3))
P(1797, "authManager", [["ops", "string[]"], ["ids", "string[]"], ["times", "number[]"]], "number[]",
"""Manage authentication tokens that each expire `timeToLive` seconds after they were last generated or renewed. Operation `ops[i]` takes the token id `ids[i]` and the time `times[i]`:

- `"AuthenticationManager"`: `times[0]` is `timeToLive` and `ids[0]` is `""`. Always the first operation; no output.
- `"generate"`: create token `ids[i]` at time `times[i]`; it expires at `times[i] + timeToLive`. The id is new. No output.
- `"renew"`: if token `ids[i]` exists and has not expired at time `times[i]`, reset its expiry to `times[i] + timeToLive`; otherwise do nothing. No output.
- `"countUnexpiredTokens"` (with `ids[i] = ""`): output how many tokens are unexpired at time `times[i]`.

A token whose expiry equals the current time counts as already expired, before anything else happens at that time. Return the outputs in order.

Constraints: 1 ≤ timeToLive ≤ 10⁸, after the first operation times strictly increase, 1 ≤ times[i] ≤ 10⁸, 2 ≤ ops.length ≤ 601, at most 300 distinct token ids.""", authManager,
 [[["AuthenticationManager", "renew", "generate", "countUnexpiredTokens", "generate", "renew", "renew", "countUnexpiredTokens"], ["", "aaa", "aaa", "", "bbb", "aaa", "bbb", ""], [5, 1, 2, 6, 7, 8, 10, 15]],
  [["AuthenticationManager", "generate", "renew", "countUnexpiredTokens"], ["", "x", "x", ""], [3, 1, 4, 6]],
  [["AuthenticationManager", "generate", "generate", "countUnexpiredTokens", "countUnexpiredTokens"], ["", "a", "b", "", ""], [10, 1, 5, 11, 15]]]
 + [amCase(ri(10, 60), ri(1, 20), 15, 5) for _ in range(4)] + [amCase(600, 500, 300, 20), amCase(600, 10**8, 300, 1000)])

dump(__file__)

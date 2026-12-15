"""Run this file to check the examples. Each section is also shown independently."""

# lesson dp.L
def climb(n):
    ways = [1] * (n + 1)
    for i in range(2, n + 1):
        ways[i] = ways[i - 1] + ways[i - 2]
    return ways[n]


assert climb(4) == 5


# lesson dp.K
def max_subarray(nums):
    end = best = nums[0]
    for x in nums[1:]:
        end = max(x, end + x)
        best = max(best, end)
    return best


assert max_subarray([-2, 3, -1, 4, -5]) == 6
assert max_subarray([-5, -2]) == -2


# lesson dp.G
def min_path(grid):
    cols = len(grid[0])
    dp = [float("inf")] * cols
    dp[0] = 0
    for row in grid:
        for j, cost in enumerate(row):
            left = dp[j - 1] if j else float("inf")
            dp[j] = cost + min(dp[j], left)
    return dp[-1]


assert min_path([[1, 3, 1], [2, 1, 2]]) == 6


# lesson dp.KS
def max_profit(present, future, budget):
    best = [0] * (budget + 1)
    for price, sale in zip(present, future):
        profit = sale - price
        # Read the previous row before overwriting it.
        for b in range(budget, price - 1, -1):
            best[b] = max(best[b], profit + best[b - price])
    return best[budget]


assert max_profit([3, 2], [7, 5], 5) == 7
assert max_profit([2], [5], 4) == 3


# lesson dp.UK
def coin_change(coins, amount):
    dp = [0] + [float("inf")] * amount
    for coin in coins:
        # Start where j - coin first reaches zero.
        for j in range(coin, amount + 1):
            dp[j] = min(dp[j], 1 + dp[j - coin])
    return -1 if dp[amount] == float("inf") else dp[amount]


assert coin_change([2, 3], 6) == 2
assert coin_change([2, 3], 1) == -1
assert coin_change([2, 3], 0) == 0


# lesson dp.LIS
def lis_length(nums):
    length = [1] * len(nums)
    for i, x in enumerate(nums):
        for j in range(i):
            if nums[j] < x:
                length[i] = max(length[i], length[j] + 1)
    return max(length, default=0)


assert lis_length([3, 1, 2, 5, 4]) == 3


# lesson graph.BFS
from collections import deque


def distances(graph, start):
    queue = deque([start])
    dist = {start: 0}
    while queue:
        u = queue.popleft()
        for v in graph.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                queue.append(v)
    return dist


edges = {"A": ["B", "D"], "B": ["C"], "D": ["C"]}
assert distances(edges, "A")["C"] == 2


# lesson graph.DIJK
from heapq import heappush, heappop


def shortest_paths(graph, start):
    pending = [(0, start)]
    dist = {start: 0}
    while pending:
        cost, u = heappop(pending)
        if cost != dist[u]:
            continue  # An earlier entry is out of date.
        for v, weight in graph.get(u, []):
            new = cost + weight
            if new < dist.get(v, float("inf")):
                dist[v] = new
                heappush(pending, (new, v))
    return dist


roads = {"A": [("B", 7), ("C", 2)], "C": [("B", 3)]}
assert shortest_paths(roads, "A")["B"] == 5


# lesson tree.TRAV
def inorder(tree):
    # The children of i are at 2i + 1 and 2i + 2.
    order = []

    def visit(i):
        if i >= len(tree) or tree[i] is None:
            return
        visit(2 * i + 1)
        order.append(tree[i])
        visit(2 * i + 2)

    visit(0)
    return order


assert inorder([4, 2, 6, 1, 3, 5, 7]) == [1, 2, 3, 4, 5, 6, 7]


# lesson backtracking.SUB
def subsets(items):
    answers, path = [], []

    def visit(i):
        if i == len(items):
            answers.append(path.copy())
            return
        path.append(items[i])
        visit(i + 1)
        path.pop()
        visit(i + 1)

    visit(0)
    return answers


assert subsets("ab") == [["a", "b"], ["a"], ["b"], []]


# lesson prefix.RUN
def prefix_sums(nums):
    pre = [0]
    for x in nums:
        pre.append(pre[-1] + x)
    return pre


assert prefix_sums([3, -2, 4, 1]) == [0, 3, 1, 5, 6]


# lesson prefix.HCNT
def count_ranges(nums, target):
    freq = {0: 1}
    total = count = 0
    for x in nums:
        total += x
        count += freq.get(total - target, 0)
        freq[total] = freq.get(total, 0) + 1
    return count


assert count_ranges([1, 1, 0, 2], 2) == 4
assert count_ranges([0, 0], 0) == 3


# lesson prefix.HLEN
def longest_range(nums, target):
    first = {0: 0}
    total = best = 0
    for end, x in enumerate(nums, start=1):
        total += x
        if total - target in first:
            best = max(best, end - first[total - target])
        first.setdefault(total, end)
    return best


assert longest_range([1, -1, 3, 0], 3) == 4


# lesson window.FIX
def max_sum(nums, k):
    # Assume 1 <= k <= len(nums).
    current = best = sum(nums[:k])
    for right in range(k, len(nums)):
        current += nums[right] - nums[right - k]
        best = max(best, current)
    return best


assert max_sum([2, 1, 5, 1, 3, 2], 3) == 9


# lesson window.VAR
def longest_unique(text):
    left = best = 0
    seen = set()
    for right, ch in enumerate(text):
        while ch in seen:
            seen.remove(text[left])
            left += 1
        seen.add(ch)
        best = max(best, right - left + 1)
    return best


assert longest_unique("abbca") == 3


# lesson bsearch.SEARCH
def search(nums, target):
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


assert search([1, 3, 5, 7, 9], 7) == 3


# lesson bsearch.LIS
from bisect import bisect_left


def fast_lis(nums):
    tails = []
    for x in nums:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    return len(tails)


assert fast_lis([3, 5, 2, 4, 6]) == 3


# lesson stack.PAREN
def balanced(text):
    matches = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in matches:
            if not stack or stack.pop() != matches[ch]:
                return False
        else:
            stack.append(ch)
    return not stack


assert balanced("([])")
assert not balanced("([)]")


# lesson heap.TOPK
from heapq import heappush, heappop


def kth_largest(nums, k):
    top = []
    for x in nums:
        heappush(top, x)
        if len(top) > k:
            heappop(top)
    return top[0]


assert kth_largest([4, 1, 7, 3, 9], 3) == 4


# lesson linked.REV
class Node:
    def __init__(self, value, nxt=None):
        self.value = value
        self.next = nxt


def reverse(curr):
    prev = None
    while curr:
        nxt = curr.next
        curr.next = prev
        prev, curr = curr, nxt
    return prev


head = reverse(Node("A", Node("B", Node("C"))))
assert head.value == "C" and head.next.value == "B"
assert head.next.next.value == "A"
assert head.next.next.next is None


# lesson trie.BASIC
def build_trie(words):
    root = {}
    for word in words:
        node = root
        for ch in word:
            node = node.setdefault(ch, {})
        node[None] = True  # End of word
    return root


trie = build_trie(["car", "cat"])
prefix = trie["c"]["a"]
assert None not in prefix
assert None in prefix["r"]


# lesson bits.READ
def count_ones(n):
    # Assume n is nonnegative.
    count = 0
    while n:
        count += n & 1
        n >>= 1
    return count


assert count_ones(0b1011) == 3


# lesson greedy.ONE
def best_trade(prices):
    low = float("inf")
    best = 0
    for price in prices:
        best = max(best, price - low)
        low = min(low, price)
    return best


assert best_trade([7, 2, 5, 1, 4]) == 3
assert best_trade([7, 2, 1]) == 0

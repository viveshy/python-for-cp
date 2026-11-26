"""
A heap gives you the smallest item quickly, even while new items keep arriving.

    import heapq
    heapq.heapify(a)        turn a list into a heap, O(n)
    heapq.heappush(h, x)    add an item, O(log n)
    heapq.heappop(h)        remove and return the smallest, O(log n)
    h[0]                    look at the smallest, O(1)

Python's heap is a MIN-heap. For the largest, push negative numbers.
The list is not fully sorted: only h[0] is guaranteed to be the smallest.

Contests use it for:
    - Dijkstra's shortest paths
    - greedy problems: "always take the smallest / earliest next"
    - keeping the k largest items seen so far

We will cover:
1. heapify, push, pop
2. A max-heap by negating
3. Tuples as priorities, and the tie trap
4. k-th largest, and merging
5. Dijkstra
"""
import heapq

# 1. HEAPIFY, PUSH, POP
# ___________________
h = [5, 1, 8, 3]
heapq.heapify(h)
assert h[0] == 1

heapq.heappush(h, 0)
assert h[0] == 0

assert [heapq.heappop(h) for _ in range(len(h))] == [0, 1, 3, 5, 8]  # always the smallest next
assert h == []

# 2. A MAX-HEAP BY NEGATING
# ___________________
h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, -x)
assert -h[0] == 8  # the largest
assert -heapq.heappop(h) == 8
assert -heapq.heappop(h) == 5

# 3. TUPLES AS PRIORITIES, AND THE TIE TRAP
# ___________________
# Tuples compare by their first item, then the second, and so on
tasks = []
heapq.heappush(tasks, (2, 'write'))
heapq.heappush(tasks, (1, 'read'))
heapq.heappush(tasks, (2, 'test'))
assert heapq.heappop(tasks) == (1, 'read')
assert heapq.heappop(tasks) == (2, 'test')  # a tie on 2, so 'test' < 'write' decides

# THE TRAP: when priorities tie and the second items can't be compared
# (dicts, or objects of your own classes), a push or a later pop crashes
try:
    h = [(1, {'name': 'a'})]
    heapq.heappush(h, (1, {'name': 'b'}))
    pushed = True
except TypeError:
    pushed = False
assert pushed is False

# The fix: put a unique counter between the priority and the item
h = []
for i, item in enumerate([{'name': 'a'}, {'name': 'b'}]):
    heapq.heappush(h, (1, i, item))
assert heapq.heappop(h)[2] == {'name': 'a'}

# 4. K-TH LARGEST, AND MERGING
# ___________________
nums = [3, 2, 1, 5, 6, 4]
assert heapq.nlargest(2, nums) == [6, 5]
assert heapq.nsmallest(2, nums) == [1, 2]


# Keep a heap of only the k largest seen so far; its smallest is the k-th largest
def kth_largest(a, k):
    h = []
    for x in a:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)  # drop the smallest, so the k largest stay
    return h[0]


assert kth_largest(nums, 2) == 5
assert kth_largest(nums, 1) == 6

assert list(heapq.merge([1, 4, 9], [2, 3, 10])) == [1, 2, 3, 4, 9, 10]  # merges sorted lists

# 5. DIJKSTRA
# ___________________
# The shortest distance from start to every node, when no edge weight is negative.
def dijkstra(n, edges, start):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
    dist = [float('inf')] * n
    dist[start] = 0
    h = [(0, start)]
    while h:
        d, u = heapq.heappop(h)
        if d > dist[u]:  # an old entry; a shorter way to u was already found
            continue
        for v, w in graph[u]:
            if d + w < dist[v]:
                dist[v] = d + w
                heapq.heappush(h, (dist[v], v))
    return dist


# One-way edges: (from, to, weight)
edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1)]
assert dijkstra(4, edges, 0) == [0, 3, 1, 4]  # 0 -> 2 -> 1 costs 3, cheaper than 0 -> 1 (4)
assert dijkstra(3, [(0, 1, 5)], 0) == [0, 5, float('inf')]  # node 2 can't be reached

# POINTS TO REMEMBER
# ___________________
# - heapq is a MIN-heap: heappop() returns the smallest, and h[0] looks at it.
#   For the largest, push -x and negate what comes out.
# - heapify(a) is O(n); heappush and heappop are O(log n). The list is not sorted:
#   only h[0] is sure to be the smallest.
# - Tuples compare item by item, so (priority, item) comes out by priority. On a tie,
#   if the items can't be compared (dicts, objects of your own classes), a push or
#   pop raises TypeError. Put a unique counter in between: (priority, i, item).
# - k-th largest: push each item and pop whenever the heap holds more than k.
#   Then h[0] is the k-th largest.
# - Dijkstra (no negative weights): when a popped distance is bigger than dist[u],
#   skip it. It is an old entry.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1164 Room Allocation: https://cses.fi/problemset/task/1164
# - CSES 1671 Shortest Routes I: https://cses.fi/problemset/task/1671
# - CSES 1076 Sliding Window Median: https://cses.fi/problemset/task/1076
# - LeetCode 215 Kth Largest Element in an Array: https://leetcode.com/problems/kth-largest-element-in-an-array/

print('All checks passed.')

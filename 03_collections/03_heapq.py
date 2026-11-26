"""
A heap gives you the smallest item quickly, even while new items keep arriving.

    ┌──────────────────────┬──────────────────────────────────┬──────────┐
    │ Code                 │ What it does                     │ Time     │
    ├──────────────────────┼──────────────────────────────────┼──────────┤
    │ heapq.heapify(a)     │ turns a list into a heap         │ O(n)     │
    │ heapq.heappush(h, x) │ adds an item                     │ O(log n) │
    │ heapq.heappop(h)     │ removes and returns the smallest │ O(log n) │
    │ h[0]                 │ looks at the smallest            │ O(1)     │
    └──────────────────────┴──────────────────────────────────┴──────────┘

Python's heap is a MIN-heap: for the largest, push negative numbers. The list
is not fully sorted: only h[0] is sure to be the smallest.

Why it matters: Dijkstra's shortest paths, greedy problems that always take
the smallest or earliest next item, and keeping the k largest items seen so
far all use a heap.

We will cover:
1. heapify, push, pop
2. A max-heap by negating
3. Tuples as priorities, and ties
4. k-th largest, and merging
5. Dijkstra
"""

import heapq


# ┌────────────────────────────────────────────────────────────┐
# │ 1. HEAPIFY, PUSH, POP                                      │
# └────────────────────────────────────────────────────────────┘
# heapify() turns a list into a heap, in place. heappop() always takes the
# smallest next.

h = [5, 1, 8, 3]
heapq.heapify(h)
assert h[0] == 1

heapq.heappush(h, 0)
assert h[0] == 0

assert [heapq.heappop(h) for _ in range(len(h))] == [0, 1, 3, 5, 8]
assert h == []


# ┌────────────────────────────────────────────────────────────┐
# │ 2. A MAX-HEAP BY NEGATING                                  │
# └────────────────────────────────────────────────────────────┘
# Push -x instead of x. The smallest -x belongs to the largest x, so negate
# what comes out.

h = []
for x in [5, 1, 8, 3]:
    heapq.heappush(h, -x)
assert -h[0] == 8  # the largest
assert -heapq.heappop(h) == 8
assert -heapq.heappop(h) == 5


# ┌────────────────────────────────────────────────────────────┐
# │ 3. TUPLES AS PRIORITIES, AND TIES                          │
# └────────────────────────────────────────────────────────────┘
# Tuples compare by their first item, then the second, and so on. So
# (priority, item) comes out by priority, and a tie goes to the second items.

tasks = []
heapq.heappush(tasks, (2, 'write'))
heapq.heappush(tasks, (1, 'read'))
heapq.heappush(tasks, (2, 'test'))
assert heapq.heappop(tasks) == (1, 'read')
assert heapq.heappop(tasks) == (2, 'test')  # a tie: 'test' < 'write' decides

# When priorities tie and the second items can't be compared (dicts, or
# objects of your own classes), a push or a later pop raises a TypeError.

try:
    h = [(1, {'name': 'a'})]
    heapq.heappush(h, (1, {'name': 'b'}))
    pushed = True
except TypeError:
    pushed = False
assert pushed is False

# Put a unique counter between the priority and the item. Two counters never
# tie, so the items are never compared.

h = []
for i, item in enumerate([{'name': 'a'}, {'name': 'b'}]):
    heapq.heappush(h, (1, i, item))
assert heapq.heappop(h)[2] == {'name': 'a'}


# ┌────────────────────────────────────────────────────────────┐
# │ 4. K-TH LARGEST, AND MERGING                               │
# └────────────────────────────────────────────────────────────┘
# nlargest(k, a) and nsmallest(k, a) give the k largest or smallest items.

nums = [3, 2, 1, 5, 6, 4]
assert heapq.nlargest(2, nums) == [6, 5]
assert heapq.nsmallest(2, nums) == [1, 2]

# Keep a heap of only the k largest seen so far: its smallest is the k-th
# largest.

def kth_largest(a, k):
    h = []
    for x in a:
        heapq.heappush(h, x)
        if len(h) > k:
            heapq.heappop(h)  # drop the smallest, so the k largest stay
    return h[0]

assert kth_largest(nums, 2) == 5
assert kth_largest(nums, 1) == 6

# merge() turns sorted lists into one sorted run.

assert list(heapq.merge([1, 4, 9], [2, 3, 10])) == [1, 2, 3, 4, 9, 10]


# ┌────────────────────────────────────────────────────────────┐
# │ 5. DIJKSTRA                                                │
# └────────────────────────────────────────────────────────────┘
# The shortest distance from start to every node, when no edge weight is
# negative. The heap always hands out the node with the smallest distance
# found so far.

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

# One-way edges: (from, to, weight). 0 -> 2 -> 1 costs 1 + 2 = 3, cheaper than
# going straight from 0 to 1 (4).

edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1)]
assert dijkstra(4, edges, 0) == [0, 3, 1, 4]

# A node that can't be reached keeps the distance float('inf'), infinity.

assert dijkstra(3, [(0, 1, 5)], 0) == [0, 5, float('inf')]


print('All checks passed.')

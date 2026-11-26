"""
A deque ("deck", double-ended queue) adds and removes at BOTH ends in O(1).
A list is only fast at its end: pop(0) and insert(0, x) shift every item.

    ┌───────┬─────────────────┬─────────────┬───────┐
    │ End   │ Add             │ Remove      │ Look  │
    ├───────┼─────────────────┼─────────────┼───────┤
    │ right │ d.append(x)     │ d.pop()     │ d[-1] │
    │ left  │ d.appendleft(x) │ d.popleft() │ d[0]  │
    └───────┴─────────────────┴─────────────┴───────┘

Reading or changing an item in the MIDDLE (d[i]) is O(n), so a deque doesn't
replace a list everywhere.

Why it matters: BFS (breadth-first search) keeps its queue of places to visit
in a deque, and sliding windows use one to keep only the items that still
matter.

We will cover:
1. Both ends
2. maxlen and rotate
3. BFS with a deque
4. Sliding window maximum
"""

from collections import deque


# ┌────────────────────────────────────────────────────────────┐
# │ 1. BOTH ENDS                                               │
# └────────────────────────────────────────────────────────────┘
# append() and pop() work at the right end, appendleft() and popleft() at the
# left end.

d = deque([2, 3])
d.append(4)
d.appendleft(1)
assert list(d) == [1, 2, 3, 4]

assert d.popleft() == 1
assert d.pop() == 4
assert list(d) == [2, 3]
assert d[0] == 2 and d[-1] == 3  # look at both ends without removing anything

# An empty deque is falsy, so `while queue:` loops read well.

assert not deque()


# ┌────────────────────────────────────────────────────────────┐
# │ 2. MAXLEN AND ROTATE                                       │
# └────────────────────────────────────────────────────────────┘
# deque(items, maxlen=k) keeps only the newest k items: adding one more drops
# the oldest, at the other end.

last_three = deque([1, 2, 3, 4], maxlen=3)  # keeps only the newest 3
assert last_three == deque([2, 3, 4])
last_three.append(5)  # 2 falls off the left end
assert list(last_three) == [3, 4, 5]

# rotate(1) moves the last item to the front, and rotate(-1) moves it back.

d = deque([1, 2, 3, 4])
d.rotate(1)  # the last item moves to the front
assert list(d) == [4, 1, 2, 3]
d.rotate(-1)  # and back again
assert list(d) == [1, 2, 3, 4]


# ┌────────────────────────────────────────────────────────────┐
# │ 3. BFS WITH A DEQUE                                        │
# └────────────────────────────────────────────────────────────┘
# BFS finds the fewest steps from a start node to every other node, when every
# step costs the same. Graph edges: 0-1, 0-2, 1-3, 2-3, 3-4.

graph = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2, 4], 4: [3]}

dist = {0: 0}
queue = deque([0])
while queue:
    node = queue.popleft()  # oldest first: that is what makes it breadth-first
    for nxt in graph[node]:
        if nxt not in dist:
            dist[nxt] = dist[node] + 1
            queue.append(nxt)

assert dist == {0: 0, 1: 1, 2: 1, 3: 2, 4: 3}


# ┌────────────────────────────────────────────────────────────┐
# │ 4. SLIDING WINDOW MAXIMUM                                  │
# └────────────────────────────────────────────────────────────┘
# The largest value in every window of k neighbours, in O(n) total. The deque
# holds indices whose values decrease from front to back, so the front is
# always the current window's maximum.

def window_max(a, k):
    best = []
    window = deque()
    for i, x in enumerate(a):
        # smaller values can never be the maximum again
        while window and a[window[-1]] <= x:
            window.pop()
        window.append(i)
        if window[0] <= i - k:  # the front index has slid out of the window
            window.popleft()
        if i >= k - 1:
            best.append(a[window[0]])
    return best

a = [1, 3, -1, -3, 5, 3, 6, 7]
assert window_max(a, 3) == [3, 3, 5, 5, 6, 7]

# The slow O(n * k) way agrees:

assert window_max(a, 3) == [max(a[i:i + 3]) for i in range(len(a) - 2)]


print('All checks passed.')

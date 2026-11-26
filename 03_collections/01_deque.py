"""
A deque ("deck", double-ended queue) adds and removes at BOTH ends in O(1).
A list is only fast at its end: pop(0) and insert(0, x) shift every item.

    from collections import deque
    d = deque()
    d.append(x)       d.appendleft(x)
    d.pop()           d.popleft()

Contests use it for:
    - BFS (breadth-first search): the queue of places to visit next
    - Sliding windows: keeping only the items that still matter

Reading or changing an item in the MIDDLE (d[i]) is O(n), so a deque doesn't
replace a list everywhere.

We will cover:
1. Both ends
2. maxlen and rotate
3. BFS with a deque
4. Sliding window maximum
"""
from collections import deque

# 1. BOTH ENDS
# ___________________
d = deque([2, 3])
d.append(4)
d.appendleft(1)
assert list(d) == [1, 2, 3, 4]

assert d.popleft() == 1
assert d.pop() == 4
assert list(d) == [2, 3]
assert d[0] == 2 and d[-1] == 3  # look at both ends without removing anything

assert not deque()  # an empty deque is falsy, so `while queue:` loops read well

# 2. MAXLEN AND ROTATE
# ___________________
last_three = deque([1, 2, 3, 4], maxlen=3)  # keeps only the newest 3
assert last_three == deque([2, 3, 4])
last_three.append(5)  # 2 falls off the left end
assert list(last_three) == [3, 4, 5]

d = deque([1, 2, 3, 4])
d.rotate(1)  # the last item moves to the front
assert list(d) == [4, 1, 2, 3]
d.rotate(-1)  # and back again
assert list(d) == [1, 2, 3, 4]

# 3. BFS WITH A DEQUE
# ___________________
# BFS finds the fewest steps from a start node to every other node, when every
# step costs the same. Graph edges: 0-1, 0-2, 1-3, 2-3, 3-4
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

# 4. SLIDING WINDOW MAXIMUM
# ___________________
# The largest value in every window of k neighbours, in O(n) total.
# The deque holds indices whose values decrease from front to back, so the
# front is always the current window's maximum.
def window_max(a, k):
    best = []
    window = deque()
    for i, x in enumerate(a):
        while window and a[window[-1]] <= x:  # smaller values can never be the max again
            window.pop()
        window.append(i)
        if window[0] <= i - k:  # the front index has slid out of the window
            window.popleft()
        if i >= k - 1:
            best.append(a[window[0]])
    return best


a = [1, 3, -1, -3, 5, 3, 6, 7]
assert window_max(a, 3) == [3, 3, 5, 5, 6, 7]
assert window_max(a, 3) == [max(a[i:i + 3]) for i in range(len(a) - 2)]  # the slow O(n * k) way agrees

# POINTS TO REMEMBER
# ___________________
# - A deque adds and removes at both ends in O(1): append, appendleft, pop, popleft.
#   A list's pop(0) and insert(0, x) shift every item, so they are O(n).
# - d[i] in the middle is O(n). d[0] and d[-1] look at the ends without removing.
# - BFS: popleft() takes the oldest node first, which makes it breadth-first. It
#   finds the fewest steps when every step costs the same. An empty deque is falsy,
#   so loop with `while queue:`.
# - deque(items, maxlen=k) keeps only the newest k. d.rotate(1) moves the last item
#   to the front.
# - Sliding window maximum in O(n): keep indices whose values decrease from front to
#   back. Pop smaller values off the back, and pop the front once it slides out of
#   the window. The front is then the window's maximum.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1667 Message Route: https://cses.fi/problemset/task/1667
# - CSES 1193 Labyrinth: https://cses.fi/problemset/task/1193
# - CSES 1644 Maximum Subarray Sum II: https://cses.fi/problemset/task/1644
# - LeetCode 239 Sliding Window Maximum: https://leetcode.com/problems/sliding-window-maximum/

print('All checks passed.')

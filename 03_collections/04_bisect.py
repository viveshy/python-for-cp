"""
bisect does binary search on a SORTED list: O(log n) instead of O(n).

    ┌────────────────────┬────────────────────────────────────────────────┐
    │ Call               │ Gives                                          │
    ├────────────────────┼────────────────────────────────────────────────┤
    │ bisect_left(a, x)  │ the index where x would go, before equal items │
    │ bisect_right(a, x) │ the index just after the last item equal to x  │
    │ insort(a, x)       │ inserts x and keeps a sorted                   │
    └────────────────────┴────────────────────────────────────────────────┘

insort finds the place in O(log n), but inserting shifts the items after it,
so it is O(n) overall.

Why it matters: questions like "how many items are <= x" and "the first item
>= x", the longest increasing subsequence, and binary search on the answer
all use it.

We will cover:
1. bisect_left and bisect_right
2. Counting in a range
3. First item >= x, last item <= x
4. Longest increasing subsequence
5. Binary search on the answer
"""

from bisect import bisect_left, bisect_right, insort


# ┌────────────────────────────────────────────────────────────┐
# │ 1. BISECT_LEFT AND BISECT_RIGHT                            │
# └────────────────────────────────────────────────────────────┘
# With equal items, bisect_left gives the index before them and bisect_right
# the index after them.

a = [1, 2, 2, 2, 5]
assert bisect_left(a, 2) == 1
assert bisect_right(a, 2) == 4
assert bisect_right(a, 2) - bisect_left(a, 2) == 3  # how many 2s there are

# 3 isn't there: both say where it would go.

assert bisect_left(a, 3) == bisect_right(a, 3) == 4
assert bisect_left(a, 0) == 0
assert bisect_left(a, 9) == 5  # past the end

insort(a, 3)
assert a == [1, 2, 2, 2, 3, 5]


# ┌────────────────────────────────────────────────────────────┐
# │ 2. COUNTING IN A RANGE                                     │
# └────────────────────────────────────────────────────────────┘
# On a sorted list, two searches count the items between two values.

scores = sorted([50, 20, 90, 70, 30, 70])
assert scores == [20, 30, 50, 70, 70, 90]

def count_between(a, lo, hi):
    """How many items x have lo <= x <= hi."""
    return bisect_right(a, hi) - bisect_left(a, lo)

assert count_between(scores, 30, 70) == 4  # 30, 50, 70, 70
assert count_between(scores, 91, 100) == 0
assert bisect_right(scores, 60) == 3  # how many are <= 60
assert len(scores) - bisect_left(scores, 60) == 3  # how many are >= 60


# ┌────────────────────────────────────────────────────────────┐
# │ 3. FIRST ITEM >= X, LAST ITEM <= X                         │
# └────────────────────────────────────────────────────────────┘
# bisect_left finds the first item >= x, and bisect_right - 1 the last item
# <= x. Check the index before you use it.

i = bisect_left(scores, 60)
assert scores[i] == 70  # the first item >= 60

i = bisect_left(scores, 95)
assert i == len(scores)  # nothing is >= 95, so check i before using scores[i]

j = bisect_right(scores, 60) - 1
assert scores[j] == 50  # the last item <= 60

j = bisect_right(scores, 10) - 1
assert j == -1  # nothing is <= 10: scores[-1] would wrongly be the last item


# ┌────────────────────────────────────────────────────────────┐
# │ 4. LONGEST INCREASING SUBSEQUENCE                          │
# └────────────────────────────────────────────────────────────┘
# A subsequence keeps the items in order, but may skip some. tails[k] is the
# smallest value that can end an increasing subsequence of length k + 1. Each
# new x either extends the longest one or improves a tail. That is O(n log n),
# instead of the O(n**2) DP (dynamic programming).

def lis_length(a):
    tails = []
    for x in a:
        k = bisect_left(tails, x)  # bisect_right would allow equal neighbours
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)

assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # for example 2, 3, 7, 18
assert lis_length([5, 4, 3]) == 1
assert lis_length([2, 2, 2]) == 1  # strictly increasing
assert lis_length([]) == 0


# ┌────────────────────────────────────────────────────────────┐
# │ 5. BINARY SEARCH ON THE ANSWER                             │
# └────────────────────────────────────────────────────────────┘
# "What is the smallest x that works?" If the answers go False, False, ...,
# True, True as x grows, binary search finds the first True. On Python 3.10+,
# bisect can do it with key=. The smallest x with x * x >= 50:

assert bisect_left(range(100), True, key=lambda x: x * x >= 50) == 8

# Huge ranges work too, up to sys.maxsize (about 9 * 10**18):

assert bisect_left(range(10**18), True, key=lambda t: t >= 123) == 123

# Still, learn to write it by hand: for answers that are floats, for ranges
# past sys.maxsize, for judges older than Python 3.10, and for interviews,
# where it is expected written out.

# The CSES 1620 sample: machines take 3, 2 and 5 seconds per product, and 7
# products are needed. What is the shortest total time?

def min_time(machines, target):
    def enough(t):
        # the number of products made in t seconds
        return sum(t // m for m in machines) >= target

    # hi always works: the fastest machine alone finishes by then
    lo, hi = 0, min(machines) * target
    while lo < hi:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid  # mid works, so the answer is mid or smaller
        else:
            lo = mid + 1  # mid fails, so the answer is bigger
    return lo

assert min_time([3, 2, 5], 7) == 8  # in 8 seconds: 2 + 4 + 1 = 7 products


print('All checks passed.')

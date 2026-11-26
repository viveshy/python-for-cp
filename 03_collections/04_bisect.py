"""
bisect does binary search on a SORTED list: O(log n) instead of O(n).

    bisect_left(a, x)    the first index where x could go (before any equal items)
    bisect_right(a, x)   the index just after the last item equal to x
    insort(a, x)         insert x and keep a sorted (finding the place is O(log n),
                         but inserting shifts items, so it is O(n) overall)

Contests use it for: "how many items are <= x", "the first item >= x", the
longest increasing subsequence, and binary search on the answer.

We will cover:
1. bisect_left and bisect_right
2. Counting in a range
3. First item >= x, last item <= x
4. Longest increasing subsequence
5. Binary search on the answer
"""
from bisect import bisect_left, bisect_right, insort

# 1. BISECT_LEFT AND BISECT_RIGHT
# ___________________
a = [1, 2, 2, 2, 5]
assert bisect_left(a, 2) == 1
assert bisect_right(a, 2) == 4
assert bisect_right(a, 2) - bisect_left(a, 2) == 3  # how many 2s there are

assert bisect_left(a, 3) == bisect_right(a, 3) == 4  # 3 isn't there: both say where it would go
assert bisect_left(a, 0) == 0
assert bisect_left(a, 9) == 5  # past the end

insort(a, 3)
assert a == [1, 2, 2, 2, 3, 5]

# 2. COUNTING IN A RANGE
# ___________________
scores = sorted([50, 20, 90, 70, 30, 70])
assert scores == [20, 30, 50, 70, 70, 90]


def count_between(a, lo, hi):
    """How many items x have lo <= x <= hi."""
    return bisect_right(a, hi) - bisect_left(a, lo)


assert count_between(scores, 30, 70) == 4  # 30, 50, 70, 70
assert count_between(scores, 91, 100) == 0
assert bisect_right(scores, 60) == 3  # how many are <= 60
assert len(scores) - bisect_left(scores, 60) == 3  # how many are >= 60

# 3. FIRST ITEM >= X, LAST ITEM <= X
# ___________________
i = bisect_left(scores, 60)
assert scores[i] == 70  # the first item >= 60

i = bisect_left(scores, 95)
assert i == len(scores)  # nothing is >= 95, so check i before using scores[i]

j = bisect_right(scores, 60) - 1
assert scores[j] == 50  # the last item <= 60

j = bisect_right(scores, 10) - 1
assert j == -1  # nothing is <= 10, and scores[-1] would wrongly give the last item

# 4. LONGEST INCREASING SUBSEQUENCE
# ___________________
# tails[k] is the smallest value that can end an increasing subsequence of
# length k + 1. Each new x either extends the longest one or improves a tail.
# O(n log n) instead of the O(n**2) DP.
def lis_length(a):
    tails = []
    for x in a:
        k = bisect_left(tails, x)  # bisect_right instead allows equal neighbours
        if k == len(tails):
            tails.append(x)
        else:
            tails[k] = x
    return len(tails)


assert lis_length([10, 9, 2, 5, 3, 7, 101, 18]) == 4  # for example 2, 3, 7, 18
assert lis_length([5, 4, 3]) == 1
assert lis_length([2, 2, 2]) == 1  # strictly increasing
assert lis_length([]) == 0

# 5. BINARY SEARCH ON THE ANSWER
# ___________________
# "What is the smallest x that works?" If the answers go False, False, ..., True,
# True as x grows, binary search finds the first True. On Python 3.10+, bisect
# can do it with key=:
assert bisect_left(range(100), True, key=lambda x: x * x >= 50) == 8  # the smallest x with x*x >= 50
assert bisect_left(range(10**18), True, key=lambda t: t >= 123) == 123  # huge ranges work, up to sys.maxsize (about 9 * 10**18)


# Still, learn to write it by hand: for answers that are floats, for ranges
# past sys.maxsize, for judges older than Python 3.10, and for interviews,
# where it is expected written out.
# CSES 1620 sample: machines take 3, 2 and 5 seconds per product, and 7 products
# are needed. What is the shortest total time?
def min_time(machines, target):
    def enough(t):
        return sum(t // m for m in machines) >= target  # products made in t seconds

    lo, hi = 0, min(machines) * target  # hi always works: the fastest machine alone
    while lo < hi:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid  # mid works, so the answer is mid or smaller
        else:
            lo = mid + 1  # mid fails, so the answer is bigger
    return lo


assert min_time([3, 2, 5], 7) == 8  # in 8 seconds: 2 + 4 + 1 = 7 products

# POINTS TO REMEMBER
# ___________________
# - bisect only works on a SORTED list. Each search is O(log n):
#     Question                  Code
#     how many items are <= x   bisect_right(a, x)
#     how many items are >= x   len(a) - bisect_left(a, x)
#     how many in lo..hi        bisect_right(a, hi) - bisect_left(a, lo)
#     first item >= x           a[bisect_left(a, x)]
#     last item <= x            a[bisect_right(a, x) - 1]
# - Check the index before using it. bisect_left can return len(a), and
#   bisect_right(a, x) - 1 can be -1, where a[-1] would wrongly give the last item.
# - insort(a, x) keeps a sorted, but it is O(n) overall: inserting shifts items.
# - LIS length in O(n log n): bisect_left on tails keeps it strictly increasing.
#   bisect_right instead allows equal neighbours.
# - Binary search on the answer: on Python 3.10+, bisect_left(range(...), True,
#   key=...) finds the first x that works, for ranges up to sys.maxsize.
#   Know the loop by hand too: while lo < hi, take mid = (lo + hi) // 2, then set
#   hi = mid if mid works, else lo = mid + 1. You need it for floats, ranges past
#   sys.maxsize, judges older than Python 3.10, and interviews.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1073 Towers: https://cses.fi/problemset/task/1073
# - CSES 1145 Increasing Subsequence: https://cses.fi/problemset/task/1145
# - CSES 1620 Factory Machines: https://cses.fi/problemset/task/1620
# - LeetCode 35 Search Insert Position: https://leetcode.com/problems/search-insert-position/

print('All checks passed.')

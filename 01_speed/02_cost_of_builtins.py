"""
A correct solution that is too slow still fails ("Time Limit Exceeded"). Usually
the cause is one innocent-looking line inside a loop.

A rough budget for a 1-second time limit:
    - CPython: about 10**7 simple steps per second
    - PyPy:    several times more
So with n = 2 * 10**5, an O(n log n) solution (about 3.5 million steps) is fine,
but an O(n**2) one (4 * 10**10 steps) is hopeless in any language.

What common operations cost (n = the size of the list, string, set or dict):

    Operation                            Cost
    len(x)                               O(1)
    a[i], a[i] = v                       O(1)
    a.append(v), a.pop()  (at the end)   O(1)  on average: now and then the list
                                               moves to bigger storage
    a.pop(0), a.insert(0, v)             O(n)  every other item shifts; use a deque
    v in a_list, a.index(v), a.count(v)  O(n)  looks at every item
    v in a_set, v in a_dict, d[key]      O(1)  on average
    a[i:j]  (a slice)                    O(j - i), because it makes a copy
    min(a), max(a), sum(a)               O(n)
    sorted(a), a.sort()                  O(n log n)
    s1 + s2  (strings)                   O(len(s1) + len(s2)), it builds a new string

We will cover:
1. Membership: list vs set
2. Slices are copies
3. Removing from the front
4. sorted() vs .sort()
5. The hidden O(n) inside a loop
"""
from collections import deque

# 1. MEMBERSHIP: LIST VS SET
# ___________________
# Both give the same answer. A list checks item by item (slower as it grows);
# a set jumps straight to the answer.
numbers = list(range(10))
number_set = set(numbers)
assert (7 in numbers) is True and (7 in number_set) is True
assert (42 in numbers) is False and (42 in number_set) is False

# Typical use: remember what you have already seen
seen = set()
duplicates = []
for x in [3, 1, 3, 2, 1]:
    if x in seen:  # O(1); with a list this loop would be O(n**2)
        duplicates.append(x)
    seen.add(x)
assert duplicates == [3, 1]

# 2. SLICES ARE COPIES
# ___________________
a = [1, 2, 3]
b = a[:]  # a new list with the same items
assert b == a
assert b is not a

b.append(4)
assert a == [1, 2, 3]  # the original is untouched

# So `rest = a[1:]` inside a loop copies the list every time: O(n) per step.
# Move an index instead of slicing.

# 3. REMOVING FROM THE FRONT
# ___________________
a = [1, 2, 3]
d = deque([1, 2, 3])
assert a.pop(0) == 1  # O(n): every remaining item shifts left
assert d.popleft() == 1  # O(1)
assert a == [2, 3]
assert list(d) == [2, 3]

# 4. SORTED() VS .SORT()
# ___________________
a = [3, 1, 2]
b = sorted(a)  # a new sorted list
assert b == [1, 2, 3]
assert a == [3, 1, 2]  # unchanged

assert a.sort() is None  # sorts a in place and returns None
assert a == [1, 2, 3]

# 5. THE HIDDEN O(n) INSIDE A LOOP
# ___________________
a = [5, 1, 4, 2, 5]

# Slow: max(a) walks the whole list again for every x, so O(n**2) in total
slow = [x == max(a) for x in a]

# Fast: work it out once, before the loop
biggest = max(a)
fast = [x == biggest for x in a]

assert slow == fast == [True, False, False, False, True]

# The same trap with `in` on a list
first = [1, 2, 3, 4]
second = [3, 4, 5, 6]
slow_common = [x for x in first if x in second]  # O(len(first) * len(second))
second_set = set(second)
fast_common = [x for x in first if x in second_set]  # O(len(first))
assert slow_common == fast_common == [3, 4]

# POINTS TO REMEMBER
# ___________________
# - Budget: CPython does about 10**7 simple steps a second, PyPy several times more.
#   With n = 2 * 10**5, O(n log n) is fine and O(n**2) is hopeless.
# - v in a_list is O(n). v in a_set and d[key] are O(1) on average, so remember
#   what you have seen in a set.
# - a.pop(0) and a.insert(0, v) are O(n): every other item shifts. Use a deque.
# - A slice a[i:j] is a copy. Inside a loop, move an index instead of slicing.
# - a.sort() sorts in place and returns None. sorted(a) returns a new list.
# - The hidden O(n) inside a loop makes it O(n**2): work out max(a) once before
#   the loop, and turn the other list into a set before testing `in`.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1621 Distinct Numbers: https://cses.fi/problemset/task/1621
# - CSES 1640 Sum of Two Values: https://cses.fi/problemset/task/1640
# - CSES 1092 Two Sets: https://cses.fi/problemset/task/1092

print('All checks passed.')

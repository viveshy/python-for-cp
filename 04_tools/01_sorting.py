"""
Many greedy solutions (ones that make the best-looking choice at each step)
start with "sort by the right thing". Python's sort is O(n log n), stable, and
takes a key function that says what to sort by.

    ┌───────────────────────────────────────┬────────────────────────────────┐
    │ Code                                  │ Gives                          │
    ├───────────────────────────────────────┼────────────────────────────────┤
    │ sorted(a)                             │ a new sorted list              │
    │ a.sort()                              │ sorts a in place, returns None │
    │ sorted(a, key=f)                      │ sorted by f(item)              │
    │ sorted(a, reverse=True)               │ largest first                  │
    │ sorted(a, key=lambda x: (x[1], x[0])) │ by several things in turn      │
    └───────────────────────────────────────┴────────────────────────────────┘

Why it matters: greedy problems about meetings, deadlines or pairing things up
usually begin with a sort, and coordinate compression and custom orders build
on it.

We will cover:
1. sorted() and .sort()
2. Sorting by several keys
3. Stable sorting
4. Sorting indices, and coordinate compression
5. A comparison function with cmp_to_key
"""

from functools import cmp_to_key


# ┌────────────────────────────────────────────────────────────┐
# │ 1. SORTED() AND .SORT()                                    │
# └────────────────────────────────────────────────────────────┘
# sorted() returns a new list and leaves a alone. .sort() changes a and
# returns None.

a = [3, 1, 2]
assert sorted(a) == [1, 2, 3]
assert sorted(a, reverse=True) == [3, 2, 1]
assert a == [3, 1, 2]  # sorted() left a alone

assert a.sort() is None  # .sort() changes a and returns None
assert a == [1, 2, 3]

# key=len sorts by length, shortest first.

words = ['banana', 'kiwi', 'apple', 'fig']
assert sorted(words, key=len) == ['fig', 'kiwi', 'apple', 'banana']


# ┌────────────────────────────────────────────────────────────┐
# │ 2. SORTING BY SEVERAL KEYS                                 │
# └────────────────────────────────────────────────────────────┘
# Return a tuple: tuples compare by their first item, then the second, ...
# Here by length, then alphabetically.

by_length = sorted(['bb', 'a', 'ab', 'c'], key=lambda w: (len(w), w))
assert by_length == ['a', 'c', 'ab', 'bb']

# Highest score first, and equal scores in name order: negate the number.

players = [('ana', 90), ('bo', 85), ('cy', 90), ('di', 70)]
ranking = sorted(players, key=lambda p: (-p[1], p[0]))
assert ranking == [('ana', 90), ('cy', 90), ('bo', 85), ('di', 70)]

# Negating only works for numbers. For strings in reverse order, use two
# sorts (section 3).


# ┌────────────────────────────────────────────────────────────┐
# │ 3. STABLE SORTING                                          │
# └────────────────────────────────────────────────────────────┘
# Stable means items that compare equal keep their original order. So sort by
# the LESS important key first, then by the more important one.

people = [('bo', 30), ('ana', 25), ('cy', 25)]
by_name = sorted(people, key=lambda p: p[0])
by_age_then_name = sorted(by_name, key=lambda p: p[1])
assert by_age_then_name == [('ana', 25), ('cy', 25), ('bo', 30)]

# Ascending number, then names in REVERSE order:

items = [('a', 1), ('b', 2), ('c', 1)]
step1 = sorted(items, key=lambda p: p[0], reverse=True)  # c, b, a
assert sorted(step1, key=lambda p: p[1]) == [('c', 1), ('a', 1), ('b', 2)]


# ┌────────────────────────────────────────────────────────────┐
# │ 4. SORTING INDICES, AND COORDINATE COMPRESSION             │
# └────────────────────────────────────────────────────────────┘
# Often you need the positions in order of value, not the values themselves.

a = [40, 10, 30, 20]
order = sorted(range(len(a)), key=lambda i: a[i])
assert order == [1, 3, 2, 0]
assert [a[i] for i in order] == [10, 20, 30, 40]

# a.__getitem__(i) is a[i]. As a key, it is a little faster than a lambda.

assert sorted(range(len(a)), key=a.__getitem__) == order

# Coordinate compression: replace each value by its rank (0, 1, 2, ...). It
# helps when values are huge (up to 10**9) but there are only a few of them.

values = [40, 10, 30, 10]
rank = {v: r for r, v in enumerate(sorted(set(values)))}
assert [rank[v] for v in values] == [2, 0, 1, 0]


# ┌────────────────────────────────────────────────────────────┐
# │ 5. A COMPARISON FUNCTION WITH CMP_TO_KEY                   │
# └────────────────────────────────────────────────────────────┘
# Sometimes "a goes before b" depends on both together, and no simple key
# works. The largest number made from these pieces: a goes first if
# a + b > b + a.

def compare(a, b):
    if a + b > b + a:
        return -1  # a goes first
    if a + b < b + a:
        return 1  # b goes first
    return 0

pieces = ['3', '30', '34', '5', '9']
assert ''.join(sorted(pieces, key=cmp_to_key(compare))) == '9534330'

# A plain string sort gets it wrong:

assert ''.join(sorted(pieces, reverse=True)) == '9534303'


print('All checks passed.')

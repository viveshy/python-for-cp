"""
itertools builds what brute-force solutions (ones that try every possibility)
need, without nested loops.

    ┌────────────────────────┬────────────────────────────────────────┐
    │ Tool                   │ Gives                                  │
    ├────────────────────────┼────────────────────────────────────────┤
    │ permutations(items)    │ every ordering: n! of them             │
    │ combinations(items, r) │ every group of r: C(n, r) of them      │
    │ product(a, b)          │ every pairing: len(a) * len(b) of them │
    │ accumulate(items)      │ running totals (prefix sums)           │
    │ groupby(items)         │ runs of equal neighbours               │
    │ pairwise(items)        │ neighbour pairs (Python 3.10+)         │
    └────────────────────────┴────────────────────────────────────────┘

C(n, r) is "n choose r": the number of ways to pick r of n items. These tools
produce items one at a time (lazily): wrap them in list() to see them all.

Why it matters: when n is small, trying everything is often the intended
solution: 8! = 40 320 orderings, and 2**20 (about a million) yes/no choices.
Prefix sums answer range-sum questions in O(1).

We will cover:
1. permutations and combinations
2. product
3. accumulate
4. groupby, pairwise, chain
5. Brute force with product: splitting into two groups
"""

import math
from itertools import (accumulate, chain, combinations, groupby, pairwise,
                       permutations, product)


# ┌────────────────────────────────────────────────────────────┐
# │ 1. PERMUTATIONS AND COMBINATIONS                           │
# └────────────────────────────────────────────────────────────┘
# permutations gives every ordering. combinations gives every group of r,
# where the order inside a group doesn't matter.

perms = list(permutations('abc'))
assert len(perms) == math.factorial(3) == 6
assert perms[0] == ('a', 'b', 'c')

# They come out sorted, because 'abc' is sorted.

assert [''.join(p) for p in perms] == ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']

# Repeated letters give repeated results. A set removes them.

assert len(list(permutations('aab'))) == 6
assert len(set(permutations('aab'))) == 3

pairs = list(combinations([1, 2, 3, 4], 2))
assert pairs == [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
assert len(list(combinations(range(10), 3))) == math.comb(10, 3) == 120

# permutations(items, 2) gives ordered pairs: (1, 2) and (2, 1) both count.

assert len(list(permutations(range(4), 2))) == 12


# ┌────────────────────────────────────────────────────────────┐
# │ 2. PRODUCT                                                 │
# └────────────────────────────────────────────────────────────┘
# product(a, b) works like two nested loops. repeat=k uses the same items k
# times: product([0, 1], repeat=3) is every yes/no choice for 3 items.

assert list(product('ab', [1, 2])) == [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
assert list(product([0, 1], repeat=2)) == [(0, 0), (0, 1), (1, 0), (1, 1)]
assert len(list(product([0, 1], repeat=3))) == 8


# ┌────────────────────────────────────────────────────────────┐
# │ 3. ACCUMULATE                                              │
# └────────────────────────────────────────────────────────────┘
# accumulate gives running totals. With initial=0, a 0 goes in front: these
# are the prefix sums.

a = [1, 2, 3, 4]
assert list(accumulate(a)) == [1, 3, 6, 10]

prefix = list(accumulate(a, initial=0))  # with a 0 in front
assert prefix == [0, 1, 3, 6, 10]

# The sum of a[i:j] is prefix[j] - prefix[i], in O(1):

assert prefix[3] - prefix[1] == sum(a[1:3]) == 5

# With max instead of +, it gives the running maximum:

assert list(accumulate([3, 1, 4, 1, 5], max)) == [3, 3, 4, 4, 5]


# ┌────────────────────────────────────────────────────────────┐
# │ 4. GROUPBY, PAIRWISE, CHAIN                                │
# └────────────────────────────────────────────────────────────┘
# groupby groups NEIGHBOURS that are equal. Sort first to group all equal
# items.

runs = [(k, len(list(g))) for k, g in groupby('aaabbc')]
assert runs == [('a', 3), ('b', 2), ('c', 1)]

# The two runs of 'a' here are not neighbours, so they stay apart:

assert [k for k, _ in groupby('aabaa')] == ['a', 'b', 'a']

# The longest run, GGG:

assert max(len(list(g)) for _, g in groupby('ATTCGGGA')) == 3

# pairwise gives each pair of neighbours (Python 3.10+).

assert list(pairwise([1, 4, 9, 16])) == [(1, 4), (4, 9), (9, 16)]
assert [b - a for a, b in pairwise([1, 4, 9, 16])] == [3, 5, 7]  # the gaps

# chain.from_iterable flattens one level of lists.

assert list(chain.from_iterable([[1, 2], [3], []])) == [1, 2, 3]


# ┌────────────────────────────────────────────────────────────┐
# │ 5. BRUTE FORCE WITH PRODUCT: SPLITTING INTO TWO GROUPS     │
# └────────────────────────────────────────────────────────────┘
# The CSES 1623 sample: split apples weighing 3, 2, 7, 4, 1 into two groups
# whose totals are as close as possible. With n <= 20 there are at most 2**20
# (about a million) splits, so trying them all works. Each choice holds a 0 or
# a 1 per apple: 1 means "in the first group".

weights = [3, 2, 7, 4, 1]
total = sum(weights)
best = total
for choice in product([0, 1], repeat=len(weights)):
    first = sum(w for w, c in zip(weights, choice) if c)
    best = min(best, abs(total - 2 * first))
assert best == 1  # for example 3 + 2 + 4 = 9 against 7 + 1 = 8

# product is the clearest way to write it, but at n = 20 it is too slow on
# CPython. Faster: build every subset sum by doubling a list, once per apple.

sums = [0]
for w in weights:
    sums += [s + w for s in sums]  # every old sum, without and with this apple
assert len(sums) == 2 ** len(weights)
assert min(abs(total - 2 * s) for s in sums) == 1


print('All checks passed.')

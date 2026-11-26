"""
itertools builds what brute-force solutions need, without nested loops.

    permutations(items)        every ordering           n! of them
    combinations(items, r)     every group of r         C(n, r) of them
    product(a, b), repeat=k    every pairing            len(a) * len(b) of them
    accumulate(items)          running totals (prefix sums)
    groupby(items)             runs of equal neighbours
    pairwise(items)            neighbours: (a0, a1), (a1, a2), ...   (3.10+)

They produce items one at a time (lazily); wrap them in list() to see them all.
Brute force is fine when n is small: 8! = 40 320, and 2**20 is about a million.

We will cover:
1. permutations and combinations
2. product
3. accumulate
4. groupby, pairwise, chain
5. Brute force with product: splitting into two groups
"""
import math
from itertools import accumulate, chain, combinations, groupby, pairwise, permutations, product

# 1. PERMUTATIONS AND COMBINATIONS
# ___________________
perms = list(permutations('abc'))
assert len(perms) == math.factorial(3) == 6
assert perms[0] == ('a', 'b', 'c')
assert [''.join(p) for p in perms] == ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']  # sorted, because 'abc' is

assert len(list(permutations('aab'))) == 6  # repeated letters give repeated results
assert len(set(permutations('aab'))) == 3  # a set removes them

assert list(combinations([1, 2, 3, 4], 2)) == [(1, 2), (1, 3), (1, 4), (2, 3), (2, 4), (3, 4)]
assert len(list(combinations(range(10), 3))) == math.comb(10, 3) == 120
assert len(list(permutations(range(4), 2))) == 12  # ordered pairs: (1, 2) and (2, 1) both count

# 2. PRODUCT
# ___________________
assert list(product('ab', [1, 2])) == [('a', 1), ('a', 2), ('b', 1), ('b', 2)]  # like two nested loops
assert list(product([0, 1], repeat=2)) == [(0, 0), (0, 1), (1, 0), (1, 1)]
assert len(list(product([0, 1], repeat=3))) == 8  # every yes/no choice for 3 items

# 3. ACCUMULATE
# ___________________
a = [1, 2, 3, 4]
assert list(accumulate(a)) == [1, 3, 6, 10]

prefix = list(accumulate(a, initial=0))  # with a 0 in front
assert prefix == [0, 1, 3, 6, 10]
assert prefix[3] - prefix[1] == sum(a[1:3]) == 5  # the sum of a[i:j] is prefix[j] - prefix[i], in O(1)

assert list(accumulate([3, 1, 4, 1, 5], max)) == [3, 3, 4, 4, 5]  # the running maximum

# 4. GROUPBY, PAIRWISE, CHAIN
# ___________________
# groupby groups NEIGHBOURS that are equal (sort first to group all equal items)
assert [(k, len(list(g))) for k, g in groupby('aaabbc')] == [('a', 3), ('b', 2), ('c', 1)]
assert [k for k, _ in groupby('aabaa')] == ['a', 'b', 'a']  # 'a' appears twice: not neighbours
assert max(len(list(g)) for _, g in groupby('ATTCGGGA')) == 3  # the longest run (GGG)

assert list(pairwise([1, 4, 9, 16])) == [(1, 4), (4, 9), (9, 16)]
assert [b - a for a, b in pairwise([1, 4, 9, 16])] == [3, 5, 7]  # the gaps between neighbours

assert list(chain.from_iterable([[1, 2], [3], []])) == [1, 2, 3]  # flatten one level

# 5. BRUTE FORCE WITH PRODUCT: SPLITTING INTO TWO GROUPS
# ___________________
# CSES 1623 sample: split apples weighing 3, 2, 7, 4, 1 into two groups whose
# totals are as close as possible. With n <= 20 there are at most 2**20 (about a
# million) splits, so trying them all works.
weights = [3, 2, 7, 4, 1]
total = sum(weights)
best = total
for choice in product([0, 1], repeat=len(weights)):  # 1 means "in the first group"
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

# POINTS TO REMEMBER
# ___________________
# - These tools hand out items one at a time: wrap them in list() to see them all.
# - Brute force only works for small n: 8! = 40 320, and 2**20 is about a million.
# - permutations of repeated items gives repeated results. set() removes them.
# - Prefix sums: prefix = list(accumulate(a, initial=0)). The sum of a[i:j] is then
#   prefix[j] - prefix[i], in O(1).
# - groupby only groups equal NEIGHBOURS: sort first to group all equal items.
#   pairwise (the neighbour pairs) needs Python 3.10 or newer.
# - At n = 20, a loop over product is too slow on CPython. Build every subset sum
#   by doubling a list instead.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1622 Creating Strings: https://cses.fi/problemset/task/1622
# - CSES 1623 Apple Division: https://cses.fi/problemset/task/1623
# - CSES 1624 Chessboard and Queens: https://cses.fi/problemset/task/1624
# - CSES 1646 Static Range Sum Queries: https://cses.fi/problemset/task/1646

print('All checks passed.')

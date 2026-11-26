"""
Counting things and grouping things come up in almost every contest. Counter
and defaultdict, from the collections module, make both short.

    ┌───────────────────┬───────────────────────────────────────────────────┐
    │ Tool              │ What it gives                                     │
    ├───────────────────┼───────────────────────────────────────────────────┤
    │ Counter(items)    │ counts each item: 'banana' gives a: 3, n: 2, b: 1 │
    │ defaultdict(int)  │ a dict where a missing key starts at 0            │
    │ defaultdict(list) │ a dict where a missing key starts as []           │
    └───────────────────┴───────────────────────────────────────────────────┘

Both are dicts underneath, so a key lookup is O(1) on average.

Why it matters: counting (how often each value appears, anagrams), grouping
(the neighbours of each node in a graph) and counting subarrays with prefix
sums all use them.

We will cover:
1. Counter basics
2. Counter arithmetic
3. defaultdict: a start value for missing keys
4. Prefix sums + Counter: counting subarrays
"""

from collections import Counter, defaultdict


# ┌────────────────────────────────────────────────────────────┐
# │ 1. COUNTER BASICS                                          │
# └────────────────────────────────────────────────────────────┘
# Counter(items) counts each item. most_common(k) gives the k most common
# items with their counts.

c = Counter('banana')
assert c == Counter({'a': 3, 'n': 2, 'b': 1})
assert c['a'] == 3
assert c['z'] == 0  # a missing item counts as 0, with no KeyError
assert 'z' not in c  # and reading it doesn't add it
assert c.most_common(1) == [('a', 3)]
assert sum(c.values()) == 6  # the total number of items

c.update('aa')  # count some more items
assert c['a'] == 5

# Anagrams have the same letters with the same counts.

assert Counter('listen') == Counter('silent')
assert Counter('aab') != Counter('abb')


# ┌────────────────────────────────────────────────────────────┐
# │ 2. COUNTER ARITHMETIC                                      │
# └────────────────────────────────────────────────────────────┘
# + adds the counts. - subtracts them, and counts that drop to 0 or below
# disappear.

assert Counter('ab') + Counter('bc') == Counter({'a': 1, 'b': 2, 'c': 1})
assert Counter('aab') - Counter('abb') == Counter({'a': 1})

# Can a note be cut out of a magazine, using each letter once? Whatever is
# left after subtracting is what's missing. Nothing missing: yes. Missing an
# a and a b: no.

assert Counter('aab') - Counter('baac') == Counter()
assert Counter('aabb') - Counter('abc') == Counter({'a': 1, 'b': 1})


# ┌────────────────────────────────────────────────────────────┐
# │ 3. DEFAULTDICT: A START VALUE FOR MISSING KEYS             │
# └────────────────────────────────────────────────────────────┘
# In a defaultdict(int), a missing key starts at 0, so counting needs no check
# first.

counts = defaultdict(int)
for word in ['hi', 'yo', 'hi']:
    counts[word] += 1  # no need to check whether the key exists first
assert counts == {'hi': 2, 'yo': 1}

# Grouping: defaultdict(list) builds an adjacency list (the neighbours of each
# node) for a graph with edges 1-2 and 1-3.

adj = defaultdict(list)
for u, v in [(1, 2), (1, 3)]:
    adj[u].append(v)
    adj[v].append(u)
assert adj == {1: [2, 3], 2: [1], 3: [1]}

# Just READING a missing key adds it too, with its start value.

d = defaultdict(int)
assert d['z'] == 0
assert 'z' in d  # added by the read on the line above
assert len(d) == 1

# When you only want to look, use `in` or .get(), which don't add anything.

assert d.get('q') is None
assert 'q' not in d


# ┌────────────────────────────────────────────────────────────┐
# │ 4. PREFIX SUMS + COUNTER: COUNTING SUBARRAYS               │
# └────────────────────────────────────────────────────────────┘
# How many subarrays (contiguous pieces) add up to k? With prefix[j] = the sum
# of the first j items, the sum of a[i:j] is prefix[j] - prefix[i]. So for
# each prefix sum p, count the earlier prefix sums equal to p - k. That is
# O(n) instead of O(n**2).

def count_subarrays(a, k):
    seen = Counter({0: 1})  # the empty prefix, before any item
    total = 0
    prefix = 0
    for x in a:
        prefix += x
        total += seen[prefix - k]
        seen[prefix] += 1
    return total

assert count_subarrays([1, 1, 1], 2) == 2  # [1, 1] at index 0 and at index 1
assert count_subarrays([1, 2, 3], 3) == 2  # [1, 2] and [3]

# Check against the slow way, on an array with negative numbers.

a = [3, -1, 2, 1, -2, 4]
slow = sum(1 for i in range(len(a)) for j in range(i + 1, len(a) + 1)
           if sum(a[i:j]) == 3)
assert count_subarrays(a, 3) == slow


print('All checks passed.')

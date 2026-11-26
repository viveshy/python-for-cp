"""
Contest string problems are mostly about characters and counting. Python strings
can't be changed in place, so changing a character means building a new string.

    list(s) ... ''.join(chars)       change characters, then glue them back
    ord('a') == 97, chr(97) == 'a'   characters <-> numbers
    s[::-1]                          reversed
    s.find(t), s.count(t)            careful: find gives -1, count skips overlaps

We will cover:
1. Changing characters
2. Characters as numbers
3. Reversing and palindromes
4. Searching: find, index, count
5. Sorting and comparing strings
6. Grids of characters
"""
import string

# 1. CHANGING CHARACTERS
# ___________________
s = 'hello'
try:
    s[0] = 'j'
    changed = True
except TypeError:
    changed = False
assert changed is False  # strings can't be changed in place

chars = list(s)
chars[0] = 'j'
assert ''.join(chars) == 'jello'
assert s == 'hello'  # the original is untouched
assert s[0].upper() + s[1:] == 'Hello'  # or build a new string from slices

# 2. CHARACTERS AS NUMBERS
# ___________________
assert ord('a') == 97
assert chr(97) == 'a'
assert ord('c') - ord('a') == 2  # a letter's position in the alphabet, counting from 0
assert chr(ord('a') + 25) == 'z'
assert string.ascii_lowercase == 'abcdefghijklmnopqrstuvwxyz'

# Counting letters with a list of 26 (often faster than a dict)
counts = [0] * 26
for c in 'banana':
    counts[ord(c) - ord('a')] += 1
assert counts[0] == 3  # a
assert counts[ord('n') - ord('a')] == 2
assert sum(counts) == 6

# Shift every letter 3 places, wrapping z back round to a
assert ''.join(chr((ord(c) - ord('a') + 3) % 26 + ord('a')) for c in 'xyz') == 'abc'

# 3. REVERSING AND PALINDROMES
# ___________________
assert 'abc'[::-1] == 'cba'


def is_palindrome(s):
    return s == s[::-1]


assert is_palindrome('racecar')
assert not is_palindrome('abca')
assert is_palindrome('')

# 4. SEARCHING: FIND, INDEX, COUNT
# ___________________
s = 'banana'
assert s.find('an') == 1
assert s.find('an', 2) == 3  # start searching at index 2
assert s.find('xyz') == -1  # not found: -1, and no error

try:
    s.index('xyz')
    found = True
except ValueError:
    found = False
assert found is False  # index() raises an error instead

# count() does NOT count overlapping matches
assert 'aaaa'.count('aa') == 2  # 'aa' + 'aa'
overlapping = sum(1 for i in range(len('aaaa')) if 'aaaa'.startswith('aa', i))
assert overlapping == 3  # starting at index 0, 1 and 2
# (That loop is O(n * m). For long strings, CSES 1753 needs a faster algorithm
# such as KMP, which comes in a later stage.)

# 5. SORTING AND COMPARING STRINGS
# ___________________
assert ''.join(sorted('banana')) == 'aaabnn'
assert 'apple' < 'banana'  # dictionary order
assert 'app' < 'apple'  # a prefix comes first
assert 'Z' < 'a'  # by character code: every capital comes before every small letter
assert sorted(['b', 'A', 'a', 'B']) == ['A', 'B', 'a', 'b']
assert sorted(['b', 'A', 'a', 'B'], key=str.lower) == ['A', 'a', 'b', 'B']  # ignore case; ties keep their order

# 6. GRIDS OF CHARACTERS
# ___________________
grid = ['abc', 'def']
assert [''.join(column) for column in zip(*grid)] == ['ad', 'be', 'cf']  # columns (transpose)
assert [row[::-1] for row in grid] == ['cba', 'fed']  # mirror each row
assert sum(row.count('e') for row in grid) == 1

# POINTS TO REMEMBER
# ___________________
# - A string can't be changed in place: s[0] = 'j' raises TypeError. Use
#   chars = list(s), change chars, then ''.join(chars).
# - A letter's position: ord(c) - ord('a'). Back again: chr(ord('a') + i).
#   A list of 26 counts is often faster than a dict.
# - s.find(t) returns -1 when t is missing. s.index(t) raises ValueError instead.
# - s.count(t) skips overlapping matches: 'aaaa'.count('aa') is 2, not 3.
# - Strings compare by character code, so every capital comes before every small
#   letter ('Z' < 'a'). Sort with key=str.lower to ignore case.
# - zip(*grid) gives the columns of a grid of strings.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1755 Palindrome Reorder: https://cses.fi/problemset/task/1755
# - Codeforces 112A Petya and Strings: https://codeforces.com/problemset/problem/112/A
# - Codeforces 281A Word Capitalization: https://codeforces.com/problemset/problem/281/A

print('All checks passed.')

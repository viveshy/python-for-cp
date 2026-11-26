"""
Contest string problems are mostly about characters and counting. Python
strings can't be changed in place, so changing a character means building a
new string.

    ┌──────────────────────────────┬────────────────────────────────────┐
    │ Code                         │ Gives                              │
    ├──────────────────────────────┼────────────────────────────────────┤
    │ list(s), then ''.join(chars) │ change characters, then glue back  │
    │ ord('a')                     │ 97, the character's code           │
    │ chr(97)                      │ 'a', the character with code 97    │
    │ s[::-1]                      │ s reversed                         │
    │ s.find(t)                    │ first index of t, or -1 if missing │
    │ s.count(t)                   │ matches of t, overlaps not counted │
    └──────────────────────────────┴────────────────────────────────────┘

Why it matters: string problems usually come down to counting letters,
turning letters into numbers and back, and building a new string.

We will cover:
1. Changing characters
2. Characters as numbers
3. Reversing and palindromes
4. Searching: find, index, count
5. Sorting and comparing strings
6. Grids of characters
"""

import string


# ┌────────────────────────────────────────────────────────────┐
# │ 1. CHANGING CHARACTERS                                     │
# └────────────────────────────────────────────────────────────┘
# A string can't be changed in place: s[0] = 'j' raises a TypeError.

s = 'hello'
try:
    s[0] = 'j'
    changed = True
except TypeError:
    changed = False
assert changed is False  # strings can't be changed in place

# Make it a list, change the list, then glue it back with ''.join().

chars = list(s)
chars[0] = 'j'
assert ''.join(chars) == 'jello'
assert s == 'hello'  # the original is untouched
assert s[0].upper() + s[1:] == 'Hello'  # or build a new string from slices


# ┌────────────────────────────────────────────────────────────┐
# │ 2. CHARACTERS AS NUMBERS                                   │
# └────────────────────────────────────────────────────────────┘
# ord() gives a character's code, and chr() turns a code back into the
# character. The codes of a to z are in a row, so ord(c) - ord('a') is a
# letter's position in the alphabet, counting from 0.

assert ord('a') == 97
assert chr(97) == 'a'
assert ord('c') - ord('a') == 2  # c is letter 2, counting from 0
assert chr(ord('a') + 25) == 'z'
assert string.ascii_lowercase == 'abcdefghijklmnopqrstuvwxyz'

# Counting letters with a list of 26 (often faster than a dict):

counts = [0] * 26
for c in 'banana':
    counts[ord(c) - ord('a')] += 1
assert counts[0] == 3  # a
assert counts[ord('n') - ord('a')] == 2
assert sum(counts) == 6

# Shift every letter 3 places, wrapping z back round to a:

shifted = ''.join(chr((ord(c) - ord('a') + 3) % 26 + ord('a')) for c in 'xyz')
assert shifted == 'abc'


# ┌────────────────────────────────────────────────────────────┐
# │ 3. REVERSING AND PALINDROMES                               │
# └────────────────────────────────────────────────────────────┘
# s[::-1] is s reversed. A palindrome reads the same both ways.

assert 'abc'[::-1] == 'cba'

def is_palindrome(s):
    return s == s[::-1]

assert is_palindrome('racecar')
assert not is_palindrome('abca')
assert is_palindrome('')


# ┌────────────────────────────────────────────────────────────┐
# │ 4. SEARCHING: FIND, INDEX, COUNT                           │
# └────────────────────────────────────────────────────────────┘
# find() gives the index of the first match, or -1 when there is none.

s = 'banana'
assert s.find('an') == 1
assert s.find('an', 2) == 3  # start searching at index 2
assert s.find('xyz') == -1  # not found: -1, and no error

# index() raises a ValueError instead.

try:
    s.index('xyz')
    found = True
except ValueError:
    found = False
assert found is False

# count() does NOT count overlapping matches.

assert 'aaaa'.count('aa') == 2  # 'aa' + 'aa'
overlapping = sum(1 for i in range(len('aaaa')) if 'aaaa'.startswith('aa', i))
assert overlapping == 3  # starting at index 0, 1 and 2

# (That loop is O(n * m). For long strings, CSES 1753 needs a faster algorithm
# such as KMP, which comes in a later stage.)


# ┌────────────────────────────────────────────────────────────┐
# │ 5. SORTING AND COMPARING STRINGS                           │
# └────────────────────────────────────────────────────────────┘
# Strings compare character by character, by character code: dictionary order
# for small letters, and a prefix comes first.

assert ''.join(sorted('banana')) == 'aaabnn'
assert 'apple' < 'banana'  # dictionary order
assert 'app' < 'apple'  # a prefix comes first
assert 'Z' < 'a'  # every capital comes before every small letter
assert sorted(['b', 'A', 'a', 'B']) == ['A', 'B', 'a', 'b']

# key=str.lower ignores case, and ties keep their order:

assert sorted(['b', 'A', 'a', 'B'], key=str.lower) == ['A', 'a', 'b', 'B']


# ┌────────────────────────────────────────────────────────────┐
# │ 6. GRIDS OF CHARACTERS                                     │
# └────────────────────────────────────────────────────────────┘
# A grid is a list of strings, one per row. zip(*grid) walks the rows side by
# side, so it gives the columns.

grid = ['abc', 'def']
assert [''.join(column) for column in zip(*grid)] == ['ad', 'be', 'cf']
assert [row[::-1] for row in grid] == ['cba', 'fed']  # mirror each row
assert sum(row.count('e') for row in grid) == 1


print('All checks passed.')

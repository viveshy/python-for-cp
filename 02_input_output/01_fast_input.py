r"""
Contest problems give their input on stdin (standard input): the judge pipes a
file into your program. With 2 * 10**5 lines, the built-in input() alone can use
a big share of the time limit. These are the fast ways to read.

    input = sys.stdin.readline        read one line at a time, fast
    sys.stdin.buffer.read().split()   read everything at once, fastest

The one thing to remember: readline() KEEPS the '\n' at the end of each line.
(The last line may have none, so remove it with strip() or rstrip('\n'), never
by cutting off the last character with [:-1].)

So this lesson runs without you typing, it fakes stdin with a few bytes of sample
input and puts the real stdin back afterwards. Your own solutions never do that.

We will cover:
1. sys.stdin.readline and the newline it keeps
2. Strings need strip (or rstrip('\n'))
3. Reading everything at once
4. Reading a grid
"""
import io
import sys


def fake_stdin(text):
    """Pretend that `text` is the input (only this lesson needs this)."""
    sys.stdin = io.TextIOWrapper(io.BytesIO(text.encode()))


# 1. SYS.STDIN.READLINE AND THE NEWLINE IT KEEPS
# ___________________
fake_stdin('5\n1 2 3\nhello\n')
input = sys.stdin.readline  # the usual first line of a solution

first = input()
assert first == '5\n'  # the newline is still there
assert int(first) == 5  # int() ignores spaces and newlines around the number

numbers = list(map(int, input().split()))  # split() drops the newline too
assert numbers == [1, 2, 3]

word = input()
assert word == 'hello\n'
assert word != 'hello'  # comparing without removing the newline: a classic wrong answer

assert input() == ''  # at the end of the input, readline() returns an empty string
sys.stdin = sys.__stdin__

# 2. STRINGS NEED STRIP (OR RSTRIP('\n'))
# ___________________
fake_stdin('hello\n  ab \n')
input = sys.stdin.readline

assert input().strip() == 'hello'

# strip() removes spaces as well. When the spaces at the ends of a line
# matter, remove only the newline.
line = input()
assert line.rstrip('\n') == '  ab '
assert line.strip() == 'ab'  # the spaces are gone too
sys.stdin = sys.__stdin__

# The last line of the input may have no '\n'. Cutting off the last character
# with [:-1] would then remove a real letter.
fake_stdin('abc')
last = sys.stdin.readline()
assert last == 'abc'  # no newline at all
assert last[:-1] == 'ab'  # wrong: the c is gone
assert last.rstrip('\n') == 'abc'  # right, with or without a newline
sys.stdin = sys.__stdin__

# 3. READING EVERYTHING AT ONCE
# ___________________
# One call reads the whole input and splits it into words. Line breaks stop
# mattering, which helps when the input layout is awkward.
fake_stdin('3\n1 2 3\n')
data = sys.stdin.buffer.read().split()  # .buffer gives bytes, which is faster
assert data == [b'3', b'1', b'2', b'3']
assert int(b'3') == 3  # int() accepts bytes directly
assert b'abc'.decode() == 'abc'  # turn bytes into a str when you need text

# Walk through the words with an iterator
it = iter(data)
n = int(next(it))
a = [int(next(it)) for _ in range(n)]
assert n == 3
assert a == [1, 2, 3]

# Or, when every word is a number
assert list(map(int, data)) == [3, 1, 2, 3]
sys.stdin = sys.__stdin__

# 4. READING A GRID
# ___________________
fake_stdin('2 3\n#.#\n...\n')
input = sys.stdin.readline

rows, cols = map(int, input().split())
grid = [input().strip() for _ in range(rows)]  # strip, or every row ends in '\n'
assert grid == ['#.#', '...']
assert grid[0][1] == '.'  # row 0, column 1
assert len(grid[0]) == cols

# Strings can't be changed, so make each row a list when the grid must change
grid = [list(row) for row in grid]
grid[0][1] = '#'
assert grid[0] == ['#', '#', '#']
sys.stdin = sys.__stdin__

# POINTS TO REMEMBER
# ___________________
# - Start with input = sys.stdin.readline. It KEEPS the '\n' at the end of a line,
#   and returns '' at the end of the input.
# - int() and split() ignore the '\n', but strings don't: 'hello\n' != 'hello'.
#   Use strip(), or rstrip('\n') when the spaces at the ends matter.
# - Never remove the '\n' with [:-1]. The last line may have none, and then a real
#   letter goes.
# - sys.stdin.buffer.read().split() reads every word at once, as bytes. int()
#   accepts bytes. Walk the words with it = iter(data) and int(next(it)).
# - Grid rows are strings, which can't be changed. Make each row a list to edit it.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1083 Missing Number: https://cses.fi/problemset/task/1083
# - CSES 1069 Repetitions: https://cses.fi/problemset/task/1069
# - Codeforces 1A Theatre Square: https://codeforces.com/problemset/problem/1/A
# - Codeforces 4A Watermelon: https://codeforces.com/problemset/problem/4/A

print('All checks passed.')

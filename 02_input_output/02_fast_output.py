r"""
Printing is slow too: calling print() 2 * 10**5 times can cost more than the
algorithm itself. The fix is to collect all the output and print it once.

    ┌───────────────────────────────┬─────────────────────────────────────────┐
    │ Code                          │ What it prints                          │
    ├───────────────────────────────┼─────────────────────────────────────────┤
    │ print(*a)                     │ the items of a, with spaces between     │
    │ print(x, y, sep=',', end='!') │ x and y, with your own sep and end      │
    │ print('\n'.join(out))         │ every answer, one per line, at once     │
    │ sys.stdout.write(s)           │ exactly s, with no newline added        │
    │ f'{x:.6f}'                    │ x with 6 digits after the decimal point │
    └───────────────────────────────┴─────────────────────────────────────────┘

Why it matters: many problems print one answer per test case, often 10**5 or
more of them. Printing them one call at a time can go over the time limit.

We will cover:
1. print() with several values
2. Collecting output and printing it once
3. sys.stdout.write
4. Formatting decimals
"""

import contextlib
import io
import sys


# So this lesson can check what gets printed, it catches the output in a string
# (contextlib.redirect_stdout). Your own solutions just print.

def printed(func):
    """Run func() and return what it printed (only this lesson needs this)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        func()
    return buffer.getvalue()


# ┌────────────────────────────────────────────────────────────┐
# │ 1. PRINT() WITH SEVERAL VALUES                             │
# └────────────────────────────────────────────────────────────┘
# print(*a) spreads a list out into separate values, printed with spaces
# between. sep= and end= choose the separator and the ending.

assert printed(lambda: print(*[1, 2, 3])) == '1 2 3\n'
assert printed(lambda: print(1, 2, sep=',', end='!')) == '1,2!'


# ┌────────────────────────────────────────────────────────────┐
# │ 2. COLLECTING OUTPUT AND PRINTING IT ONCE                  │
# └────────────────────────────────────────────────────────────┘
# map(str, answers) turns each answer into a string. Then '\n'.join() puts
# one per line, and ' '.join() puts them all on one line.

answers = [3, 1, 2]
assert '\n'.join(map(str, answers)) == '3\n1\n2'  # one answer per line
assert ' '.join(map(str, answers)) == '3 1 2'  # all on one line

# join() only accepts strings, so turn numbers into strings first.

try:
    ' '.join([1, 2])
    joined = True
except TypeError:
    joined = False
assert joined is False

# The usual shape: collect an answer for each test case, then print once.

out = []
for n in [4, 7, 10]:
    out.append('YES' if n % 2 == 0 else 'NO')
assert printed(lambda: print('\n'.join(out))) == 'YES\nNO\nYES\n'


# ┌────────────────────────────────────────────────────────────┐
# │ 3. SYS.STDOUT.WRITE                                        │
# └────────────────────────────────────────────────────────────┘
# sys.stdout.write(s) writes exactly s: no newline at the end, and only
# strings.

buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    written = sys.stdout.write('hi')
assert written == 2  # it returns how many characters it wrote
assert buffer.getvalue() == 'hi'  # no newline added


# ┌────────────────────────────────────────────────────────────┐
# │ 4. FORMATTING DECIMALS                                     │
# └────────────────────────────────────────────────────────────┘
# When a problem asks for a fixed number of decimal places:

assert f'{2 / 3:.6f}' == '0.666667'
assert f'{5:.2f}' == '5.00'


print('All checks passed.')

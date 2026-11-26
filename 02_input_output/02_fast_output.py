r"""
Printing is slow too: calling print() 2 * 10**5 times can cost more than the
algorithm itself. The fix is to collect all the output and print it once:

    out = []
    for ...:
        out.append(str(answer))
    print('\n'.join(out))

So this lesson can check what gets printed, it catches the output in a string
(contextlib.redirect_stdout). Your own solutions just print.

We will cover:
1. print() with several values
2. Collecting output and printing it once
3. sys.stdout.write
4. Formatting decimals
"""
import contextlib
import io
import sys


def printed(func):
    """Run func() and return what it printed (only this lesson needs this)."""
    buffer = io.StringIO()
    with contextlib.redirect_stdout(buffer):
        func()
    return buffer.getvalue()


# 1. PRINT() WITH SEVERAL VALUES
# ___________________
assert printed(lambda: print(*[1, 2, 3])) == '1 2 3\n'  # * spreads the list out, spaces between
assert printed(lambda: print(1, 2, sep=',', end='!')) == '1,2!'  # choose the separator and the ending

# 2. COLLECTING OUTPUT AND PRINTING IT ONCE
# ___________________
answers = [3, 1, 2]
assert '\n'.join(map(str, answers)) == '3\n1\n2'  # one answer per line
assert ' '.join(map(str, answers)) == '3 1 2'  # all on one line

# join() only accepts strings, so turn numbers into strings first
try:
    ' '.join([1, 2])
    joined = True
except TypeError:
    joined = False
assert joined is False

# The usual shape: answers for many test cases
out = []
for n in [4, 7, 10]:
    out.append('YES' if n % 2 == 0 else 'NO')
assert printed(lambda: print('\n'.join(out))) == 'YES\nNO\nYES\n'

# 3. SYS.STDOUT.WRITE
# ___________________
# It writes exactly what you give it: no newline at the end, and only strings.
buffer = io.StringIO()
with contextlib.redirect_stdout(buffer):
    written = sys.stdout.write('hi')
assert written == 2  # it returns how many characters it wrote
assert buffer.getvalue() == 'hi'  # no newline added

# 4. FORMATTING DECIMALS
# ___________________
# When a problem asks for a fixed number of decimal places
assert f'{2 / 3:.6f}' == '0.666667'
assert f'{5:.2f}' == '5.00'

# POINTS TO REMEMBER
# ___________________
# - Collect the answers in a list and print once: print('\n'.join(out)).
#   Calling print() 2 * 10**5 times can cost more than the algorithm itself.
# - join() accepts only strings. Turn numbers into strings first: map(str, answers).
# - print(*a) prints a list's items with spaces between. sep= and end= change the
#   separator and the ending.
# - sys.stdout.write() takes only strings and adds no newline.
# - Fixed decimal places: f'{2 / 3:.6f}' gives '0.666667'.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1070 Permutations: https://cses.fi/problemset/task/1070
# - CSES 2205 Gray Code: https://cses.fi/problemset/task/2205
# - CSES 2165 Tower of Hanoi: https://cses.fi/problemset/task/2165

print('All checks passed.')

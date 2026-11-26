"""
PyPy is a second way to run Python. It runs the same code, but is often much
faster on contest problems.

CPython is the usual Python (the `python3` you run here). It turns your code
into small instructions (bytecode) and carries them out one at a time. PyPy
has a JIT ("just-in-time") compiler: while your program runs, it spots the
loops that run many times and turns them into machine code. Loop-heavy code,
which is most contest code, usually runs several times faster.

    ┌────────────┬────────────────────────────────────────────┐
    │ Judge      │ Pythons it offers                          │
    ├────────────┼────────────────────────────────────────────┤
    │ Codeforces │ PyPy 3 (choose the 64-bit one) and CPython │
    │ AtCoder    │ PyPy and CPython                           │
    │ CSES       │ PyPy and CPython                           │
    │ LeetCode   │ CPython only                               │
    └────────────┴────────────────────────────────────────────┘

Why it matters: picking PyPy is free speed. It often turns a Time Limit
Exceeded into an accepted solution, with no change to the code. Pick CPython
instead for heavy big-integer maths (section 4).

We will cover:
1. Which Python is running
2. Same code, same answers
3. Joining strings the safe way
4. Python integers never overflow
"""

import platform
import sys


# ┌────────────────────────────────────────────────────────────┐
# │ 1. WHICH PYTHON IS RUNNING                                 │
# └────────────────────────────────────────────────────────────┘
# sys.implementation.name says which Python runs the file: 'cpython' or
# 'pypy'. These lessons need Python 3.10 or newer.

assert sys.version_info >= (3, 10)
assert sys.implementation.name in ('cpython', 'pypy')

# platform.python_implementation() gives the same name with capitals:
# 'CPython' or 'PyPy'.

assert platform.python_implementation().lower() == sys.implementation.name

# A program can check which one it is running on, if it ever needs to.

on_pypy = sys.implementation.name == 'pypy'
assert on_pypy in (True, False)


# ┌────────────────────────────────────────────────────────────┐
# │ 2. SAME CODE, SAME ANSWERS                                 │
# └────────────────────────────────────────────────────────────┘
# PyPy is the same language: everything in these lessons works on both. Only
# the speed differs. Here a loop and the formula for the sum of squares
# 0 + 1 + 4 + ... + (n - 1)**2 agree.

n = 10 ** 5
assert sum(i * i for i in range(n)) == (n - 1) * n * (2 * n - 1) // 6


# ┌────────────────────────────────────────────────────────────┐
# │ 3. JOINING STRINGS THE SAFE WAY                            │
# └────────────────────────────────────────────────────────────┘
# Building a string with += in a loop is fine on CPython, which has a special
# shortcut for it. PyPy doesn't, so there it can get very slow. Collect the
# pieces in a list and join them once: that is fast on both.

parts = [str(i) for i in range(1000)]

slow = ''
for part in parts:
    slow += part  # fine on CPython, can be very slow on PyPy

fast = ''.join(parts)  # fast on both
assert fast == slow
assert len(fast) == 2890  # 10 one-digit + 90 two-digit + 900 three-digit


# ┌────────────────────────────────────────────────────────────┐
# │ 4. PYTHON INTEGERS NEVER OVERFLOW                          │
# └────────────────────────────────────────────────────────────┘
# In C++ or Java, a 64-bit integer stops at 2**63 - 1. Python just keeps going.

assert (2 ** 63 - 1) + 1 == 2 ** 63
assert len(str(2 ** 1000)) == 302  # 302 digits, exact

# Small and medium numbers are fast on both. Numbers with thousands of digits
# are where CPython is often faster than PyPy.


print('All checks passed.')

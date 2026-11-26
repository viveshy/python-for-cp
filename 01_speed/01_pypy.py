"""
PyPy is a second way to run Python. It runs the same code, but is often much
faster on contest problems. Knowing when to pick it is free speed.

CPython is the usual Python (the `python3` you run here). It turns your code
into small instructions (bytecode) and carries them out one at a time.

PyPy has a JIT ("just-in-time") compiler: while your program runs, it spots the
loops that run many times and turns them into machine code. Loop-heavy code,
which is most contest code, usually runs several times faster.

Which judges offer it:
    - Codeforces: PyPy 3 (choose the 64-bit one) and CPython
    - AtCoder:    PyPy and CPython
    - CSES:       PyPy and CPython
    - LeetCode:   CPython only

Where PyPy is slower, or gains nothing:
    - Very large integers (thousands of digits): CPython is often faster.
    - Deep recursion: slow on PyPy, and it uses a lot of memory
      (05_recursion shows the ways around it).
    - Building a string with s += ... in a loop: CPython has a special shortcut
      for this, PyPy doesn't, so it can get very slow. Always collect the pieces
      in a list and ''.join() them.
    - Tiny inputs: the JIT needs time to warm up, so short runs gain little.

Rule of thumb:
    1. Submit with PyPy by default.
    2. Switch to CPython for heavy big-integer maths.
    3. If PyPy still runs out of time, check the complexity first
       (02_cost_of_builtins.py). Then look for the usual Python costs: slow
       input or output (02_input_output), deep recursion (05_recursion), and
       work repeated inside a loop.

We will cover:
1. Which Python is running
2. Same code, same answers
3. Joining strings the safe way
4. Python integers never overflow
"""
import platform
import sys

# 1. WHICH PYTHON IS RUNNING
# ___________________
assert sys.version_info >= (3, 10)  # these lessons use features from Python 3.10
assert sys.implementation.name in ('cpython', 'pypy')
assert platform.python_implementation().lower() == sys.implementation.name  # 'CPython' or 'PyPy'

# A program can check which one it is running on, if it ever needs to
on_pypy = sys.implementation.name == 'pypy'
assert on_pypy in (True, False)

# 2. SAME CODE, SAME ANSWERS
# ___________________
# PyPy is the same language: everything in these lessons works on both.
# Only the speed differs.
n = 10 ** 5
assert sum(i * i for i in range(n)) == (n - 1) * n * (2 * n - 1) // 6  # sum of squares formula

# 3. JOINING STRINGS THE SAFE WAY
# ___________________
parts = [str(i) for i in range(1000)]

slow = ''
for part in parts:
    slow += part  # fine on CPython, can be very slow on PyPy

fast = ''.join(parts)  # fast on both
assert fast == slow
assert len(fast) == 2890  # 10 one-digit + 90 two-digit + 900 three-digit numbers

# 4. PYTHON INTEGERS NEVER OVERFLOW
# ___________________
# In C++ or Java a 64-bit integer stops at 2**63 - 1. Python just keeps going.
assert (2 ** 63 - 1) + 1 == 2 ** 63
assert len(str(2 ** 1000)) == 302  # 302 digits, exact

# Small and medium numbers are fast on both. Numbers with thousands of digits
# are where CPython is often faster than PyPy.

# POINTS TO REMEMBER
# ___________________
# - Submit with PyPy by default (on Codeforces, the 64-bit PyPy 3). Switch to
#   CPython for heavy big-integer maths. LeetCode has CPython only.
# - PyPy is slow at deep recursion, and at building a string with s += in a loop.
#   Collect the pieces in a list and ''.join() them: that is fast on both.
# - Python integers never overflow: (2**63 - 1) + 1 is exactly 2**63, past the
#   largest 64-bit integer in C++ or Java.
# - Tiny inputs gain little from PyPy: its JIT needs time to warm up.
# - Still too slow on PyPy? Check the complexity first. Then look for slow input or
#   output, deep recursion, and work repeated inside a loop.

# These inputs are small, so PyPy's warm-up can hide its speed here (see "Tiny
# inputs" at the top). The gap shows on big inputs, like the later lessons' problems.
# PRACTICE: submit each solution twice, with CPython and then PyPy, and compare the times
# ___________________
# - CSES 1068 Weird Algorithm: https://cses.fi/problemset/task/1068
# - CSES 1094 Increasing Array: https://cses.fi/problemset/task/1094
# - CSES 1072 Two Knights: https://cses.fi/problemset/task/1072

print('All checks passed.')

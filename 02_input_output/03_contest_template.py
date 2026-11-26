r"""
template.py (in the repo root) is the file to copy at the start of every
problem. This lesson runs it on sample input, the way a judge does, and checks
the output.

    ┌─────────────────────────────┬──────────────────────────────────────────┐
    │ Part                        │ What it does                             │
    ├─────────────────────────────┼──────────────────────────────────────────┤
    │ input = sys.stdin.readline  │ fast input (01_fast_input.py)            │
    │ def solve():                │ solves ONE test case, returns its answer │
    │ for _ in range(t):          │ goes through the t test cases            │
    │ out = [] ... '\n'.join(out) │ collects the answers, prints once        │
    │ main()                      │ runs the code inside a function          │
    └─────────────────────────────┴──────────────────────────────────────────┘

Most Codeforces problems have t test cases. Code inside a function runs faster
on CPython, because local names are quicker to look up than globals. For a
single-test problem, replace the body of main() with print(solve()).

Why it matters: starting every solution from the same tested file saves time
in a contest, and gives you fast input and output without thinking about it.

We will cover:
1. Running a program the way a judge does
2. What the template reads and prints
3. A runtime error on purpose
"""

import subprocess
import sys
from pathlib import Path

TEMPLATE = Path(__file__).resolve().parent.parent / 'template.py'


def run(program, given_input):
    """Run a Python file with given_input as its stdin, the way a judge does."""
    return subprocess.run(
        [sys.executable, str(program)],
        input=given_input,
        capture_output=True,
        text=True,
        timeout=10,
    )


# ┌────────────────────────────────────────────────────────────┐
# │ 1. RUNNING A PROGRAM THE WAY A JUDGE DOES                  │
# └────────────────────────────────────────────────────────────┘
# 2 test cases: [1, 2, 3] and [5, 5]. The placeholder solve() returns the sum.

sample = '2\n3\n1 2 3\n2\n5 5\n'
result = run(TEMPLATE, sample)
assert result.returncode == 0  # 0 means it finished without an error
assert result.stdout == '6\n10\n'  # the judge compares this with its answer


# ┌────────────────────────────────────────────────────────────┐
# │ 2. WHAT THE TEMPLATE READS AND PRINTS                      │
# └────────────────────────────────────────────────────────────┘
# The template reads with sys.stdin.readline and prints all the answers with
# one print.

source = TEMPLATE.read_text()
assert 'input = sys.stdin.readline' in source
assert 'def solve():' in source
assert "print('\\n'.join(out))" in source  # one print for all the answers

assert result.stdout.splitlines() == ['6', '10']  # one line per test case


# ┌────────────────────────────────────────────────────────────┐
# │ 3. A RUNTIME ERROR ON PURPOSE                              │
# └────────────────────────────────────────────────────────────┘
# The input says there is 1 test case, then ends. int('') fails, the program
# crashes, and a judge would show "Runtime Error".

broken = run(TEMPLATE, '1\n')
assert broken.returncode != 0
assert 'ValueError' in broken.stderr


print('All checks passed.')

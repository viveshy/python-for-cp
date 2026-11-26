r"""
template.py (in the repo root) is the file to copy at the start of every problem.
This lesson runs it on sample input, the way a judge does, and checks the output.

The parts of the template:
    input = sys.stdin.readline     fast input (01_fast_input.py)
    def solve():                   solves ONE test case and returns its answer
    for _ in range(t):             most Codeforces problems have t test cases
    out = [] ... '\n'.join(out)    collect the answers, print once (02_fast_output.py)
    main()                         code inside a function runs faster on CPython,
                                   because local names are quicker to look up than globals

For a single-test problem, replace the body of main() with print(solve()).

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


# 1. RUNNING A PROGRAM THE WAY A JUDGE DOES
# ___________________
# 2 test cases: [1, 2, 3] and [5, 5]. The placeholder solve() returns the sum.
sample = '2\n3\n1 2 3\n2\n5 5\n'
result = run(TEMPLATE, sample)
assert result.returncode == 0  # 0 means it finished without an error
assert result.stdout == '6\n10\n'  # what the judge compares with the expected output

# 2. WHAT THE TEMPLATE READS AND PRINTS
# ___________________
source = TEMPLATE.read_text()
assert 'input = sys.stdin.readline' in source
assert 'def solve():' in source
assert "print('\\n'.join(out))" in source  # one print for all the answers

assert result.stdout.splitlines() == ['6', '10']  # one line per test case

# 3. A RUNTIME ERROR ON PURPOSE
# ___________________
# The input says there is 1 test case, then ends. int('') fails, the program
# crashes, and a judge would show "Runtime Error".
broken = run(TEMPLATE, '1\n')
assert broken.returncode != 0
assert 'ValueError' in broken.stderr

# POINTS TO REMEMBER
# ___________________
# - Copy template.py at the start of every problem.
# - solve() handles ONE test case and returns its answer. main() reads t, collects
#   the answers in a list and prints them once.
# - For a single-test problem, replace the body of main() with print(solve()).
# - Keep the code inside functions: on CPython, local names are quicker to look up
#   than globals.
# - If the input ends early, int(input()) gets '' and raises ValueError. A judge
#   shows that as "Runtime Error".

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1071 Number Spiral: https://cses.fi/problemset/task/1071
# - Codeforces 71A Way Too Long Words: https://codeforces.com/problemset/problem/71/A
# - Codeforces 158A Next Round: https://codeforces.com/problemset/problem/158/A

print('All checks passed.')

# Input and output: summary

Read this after the lessons, and again before a contest or an interview.
Each lesson has two parts:

- **Tips to remember:** the facts and the mistakes to avoid, with the reason.
- **What to expect in CP/DSA:** where the topic shows up in competitive
  programming (CP) and in the data structures and algorithms (DSA) problems of
  coding interviews.

Practice problems for this folder are in [problems.md](problems.md).

## 1. Fast input

Lesson: [01_fast_input.py](01_fast_input.py)

### Tips to remember

- Start with `input = sys.stdin.readline`. The built-in `input()` is slow:
  with `2 * 10**5` lines, it alone can use a big share of the time limit.
- `readline()` KEEPS the `'\n'` at the end of each line, and returns `''` at
  the end of the input.
- `int()` and `split()` ignore the `'\n'`, but a string keeps it:
  `'hello\n' != 'hello'`, a classic Wrong Answer. Use `strip()`, or
  `rstrip('\n')` when the spaces at the ends of the line matter.
- Never remove the `'\n'` with `[:-1]`. The last line may have none, and then
  a real character goes: `'abc'[:-1] == 'ab'`.
- `sys.stdin.buffer.read().split()` reads every word at once, as bytes: the
  fastest way. `int()` accepts bytes (`int(b'3') == 3`), and `.decode()`
  turns bytes into a str.
- Walk those words with `it = iter(data)` and `int(next(it))`, or use
  `list(map(int, data))` when every word is a number. Line breaks stop
  mattering, which helps when the input layout is awkward.
- Grid rows are strings, which can't be changed. Make each row a list to edit
  it: `grid = [list(row) for row in grid]`.

### What to expect in CP/DSA

- Almost every contest solution starts with `input = sys.stdin.readline`.
- The usual reads: one number with `int(input())`, a line of numbers with
  `list(map(int, input().split()))`, a few numbers with
  `n, m = map(int, input().split())`, and a word with `input().strip()`.
- A grid: read its size, then `grid = [input().strip() for _ in range(rows)]`.
  `grid[r][c]` is row r, column c.
- A missing `strip()` gives a Wrong Answer, not an error, so it is easy to
  miss.
- LeetCode calls your function with the input ready, so none of this is
  needed there.

## 2. Fast output

Lesson: [02_fast_output.py](02_fast_output.py)

### Tips to remember

- Collect the answers in a list and print once: `print('\n'.join(out))`.
  Calling `print()` `2 * 10**5` times can cost more than the algorithm itself.
- `join()` accepts only strings: `' '.join([1, 2])` raises a TypeError. Turn
  the numbers into strings first: `' '.join(map(str, answers))`.
- `'\n'.join(...)` puts one answer per line, and `' '.join(...)` puts them
  all on one line.
- `print(*a)` prints a list's items with spaces between. `sep=` and `end=`
  change the separator and the ending: `print(1, 2, sep=',', end='!')` prints
  `1,2!`.
- `sys.stdout.write(s)` takes only strings and adds no newline. It returns how
  many characters it wrote.
- Fixed decimal places: `f'{2 / 3:.6f}'` gives `'0.666667'`, and
  `f'{5:.2f}'` gives `'5.00'`.

### What to expect in CP/DSA

- Problems with t test cases print one answer per test: append each answer to
  `out`, and print once at the end.
- A list as the answer: `print(' '.join(map(str, ans)))` on one line, or
  `print('\n'.join(map(str, ans)))` one per line.
- "Print the answer with 6 digits after the decimal point" means
  `print(f'{ans:.6f}')`.
- Building one long output string with `s += ...` can be slow on PyPy
  (01_speed/01_pypy.py): join a list instead.
- LeetCode checks the value your function returns, so output speed matters
  only on contest judges.

## 3. Contest template

Lesson: [03_contest_template.py](03_contest_template.py)

### Tips to remember

- Copy `template.py` at the start of every problem.
- `solve()` handles ONE test case and returns its answer. `main()` reads t,
  collects the answers in a list, and prints them once.
- For a single-test problem, replace the body of `main()` with
  `print(solve())`.
- Keep the code inside functions: on CPython, local names are quicker to look
  up than globals.
- `solve()` reads n even when it doesn't use it, to move past its line of the
  input.
- If the input ends early, `int(input())` gets `''` and raises a ValueError.
  A judge shows that as "Runtime Error".

### What to expect in CP/DSA

- Most Codeforces problems start with t, the number of test cases. The
  template's loop handles that.
- A judge runs your file with the input on stdin, and compares everything
  printed with the expected answer. Print nothing else: no prompt like
  `input('n = ')` and no debug prints.
- "Runtime Error" means the program crashed: reading past the end of the
  input, an index out of range, or recursion that went too deep
  (05_recursion).
- On LeetCode you write only the function, so there is no template. On CSES,
  Codeforces and AtCoder you write the whole program.

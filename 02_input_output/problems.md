# Input and output: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md). Pick PyPy 3 where the judge offers it.

10 problems: 8 Easy, 2 Medium. All are free.

These problems are on CSES and Codeforces, not LeetCode: LeetCode calls
your function with the input already read and checks what it returns, so
there is nothing to read or print there.

Level: CSES has no official levels, so the level comes from how many people
solved the problem there: Easy for 50,000 or more, Medium for 20,000 or more,
Hard for fewer. Later CSES problems get fewer solvers, so take it as a rough
guide. Codeforces levels come from the problem's rating: Easy up to 1200, Medium
up to 1900, Hard above.

## 1. Fast input

Lesson: [01_fast_input.py](01_fast_input.py)

| Problem | Level | Hint |
|---|---|---|
| [CSES 1083. Missing Number](https://cses.fi/problemset/task/1083) | Easy | Read n, then the numbers with `map(int, input().split())`. The answer is `n * (n + 1) // 2 - sum(a)` |
| [CSES 1069. Repetitions](https://cses.fi/problemset/task/1069) | Easy | Read the string with `input().strip()`, then keep the current run and the longest run in one pass |
| [Codeforces 1A. Theatre Square](https://codeforces.com/problemset/problem/1/A) | Easy | Three numbers on one line: `n, m, a = map(int, input().split())`. Round up both sides with `-(-n // a)` (04_tools/04_math_and_modular.py, section 3) and multiply |
| [Codeforces 4A. Watermelon](https://codeforces.com/problemset/problem/4/A) | Easy | One number w: YES when w is even and bigger than 2 |

## 2. Fast output

Lesson: [02_fast_output.py](02_fast_output.py)

| Problem | Level | Hint |
|---|---|---|
| [CSES 1070. Permutations](https://cses.fi/problemset/task/1070) | Easy | Print the even numbers, then the odd ones, on one line with `' '.join(map(str, ...))`. n = 2 and n = 3 have no solution |
| [CSES 2205. Gray Code](https://cses.fi/problemset/task/2205) | Medium | Code number i is `i ^ (i // 2)` (`^` is XOR), written with n binary digits: `f'{g:0{n}b}'`. Collect all `2**n` codes and print once |
| [CSES 2165. Tower of Hanoi](https://cses.fi/problemset/task/2165) | Medium | Move n - 1 disks out of the way, then the biggest, then the n - 1 back on top: recursion, `2**n - 1` moves. Collect the moves and print once |

## 3. Contest template

Lesson: [03_contest_template.py](03_contest_template.py)

| Problem | Level | Hint |
|---|---|---|
| [CSES 1071. Number Spiral](https://cses.fi/problemset/task/1071) | Easy | t tests, like the template's loop. With `k = max(y, x)`, ring k holds the numbers `(k - 1)**2 + 1` to `k**2`, and whether k is even or odd tells which way it runs |
| [Codeforces 71A. Way Too Long Words](https://codeforces.com/problemset/problem/71/A) | Easy | n words, one per line. A word longer than 10 letters becomes `w[0] + str(len(w) - 2) + w[-1]` |
| [Codeforces 158A. Next Round](https://codeforces.com/problemset/problem/158/A) | Easy | Count the scores that are positive and at least the k-th one, `a[k - 1]` |

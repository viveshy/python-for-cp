# Speed: summary

Read this after the lessons, and again before a contest or an interview.
Each lesson has two parts:

- **Tips to remember:** the facts and the mistakes to avoid, with the reason.
- **What to expect in CP/DSA:** where the topic shows up in competitive
  programming (CP) and in the data structures and algorithms (DSA) problems of
  coding interviews.

Practice problems for this folder are in [problems.md](problems.md).

## 1. PyPy

Lesson: [01_pypy.py](01_pypy.py)

### Tips to remember

- PyPy runs the same code as CPython, the usual `python3`. Its JIT compiler
  turns the loops that run many times into machine code while the program
  runs, so loop-heavy code, which is most contest code, usually runs several
  times faster.
- Submit with PyPy by default. On Codeforces, choose the 64-bit PyPy 3.
- Switch to CPython for heavy big-integer maths: with numbers of thousands of
  digits, CPython is often faster.
- PyPy is slow at deep recursion, and uses a lot of memory there.
  05_recursion shows the ways around it.
- Building a string with `s += piece` in a loop is fine on CPython, which has a
  special shortcut for it, but can get very slow on PyPy. Collect the pieces
  in a list and `''.join()` them once: that is fast on both.
- Tiny inputs gain little from PyPy, because its JIT needs time to warm up.
- Python integers never overflow: `(2**63 - 1) + 1 == 2**63`, one past the
  largest 64-bit integer in C++ or Java.

### What to expect in CP/DSA

Which Python each judge offers:

| Judge | Pythons |
|---|---|
| Codeforces | PyPy 3 (choose the 64-bit one) and CPython |
| AtCoder | PyPy and CPython |
| CSES | PyPy and CPython |
| LeetCode | CPython only |

- A solution that gets Time Limit Exceeded on CPython often passes on PyPy,
  with no change to the code.
- Still too slow on PyPy? Check the complexity first (02_cost_of_builtins.py).
  Then look for the usual Python costs: slow input or output
  (02_input_output), deep recursion (05_recursion), and work repeated inside a
  loop.
- No overflow means products like `10**9 * 10**9` are exact, where C++ needs
  care. Big numbers are slower, though, so contest answers are usually asked
  modulo `10**9 + 7` (04_tools/04_math_and_modular.py).
- LeetCode, the usual interview practice site, runs CPython only, so the
  complexity has to be right there: PyPy can't rescue a slow solution.

## 2. Cost of built-ins

Lesson: [02_cost_of_builtins.py](02_cost_of_builtins.py)

### Tips to remember

- The budget: CPython does about `10**7` simple steps a second, and PyPy
  several times more. With `n = 2 * 10**5`, O(n log n) is about 3.5 million
  steps: fine. O(n**2) is `4 * 10**10` steps: hopeless in any language.
- `v in a_list`, `a.index(v)` and `a.count(v)` look at every item: O(n).
  `v in a_set`, `v in a_dict` and `d[key]` are O(1) on average, so remember
  what you have seen in a set.
- `a.pop(0)` and `a.insert(0, v)` are O(n), because every other item shifts.
  Use a deque (03_collections/01_deque.py): `popleft()` is O(1).
- `a.append(v)` and `a.pop()` at the end are O(1) on average: now and then
  the list moves to bigger storage, which makes that one step slower.
- A slice `a[i:j]` is a copy: O(j - i). Inside a loop, `rest = a[1:]` copies
  the list every time. Move an index instead.
- `a.sort()` sorts in place and returns None, so `a = a.sort()` loses the
  list. `sorted(a)` returns a new list and leaves `a` alone.
- `min(a)`, `max(a)` and `sum(a)` walk the whole list: O(n). `s1 + s2` builds
  a new string: O(len(s1) + len(s2)).
- A hidden O(n) inside a loop makes the loop O(n**2):
  `[x == max(a) for x in a]` walks the list again for every x. Work out
  `max(a)` once before the loop, and turn the other list into a set before
  testing `in`.

### What to expect in CP/DSA

- Read the limits first: the largest n tells you which complexity you need.
  With n up to `2 * 10**5`, aim for O(n) or O(n log n).
- "Have I seen this value before?" is a set: repeated values, how many
  different values there are (`len(set(a))`). A dict from value to position
  finds two values with a given sum in one pass.
- Taking items from the front, as queues and BFS do, needs a deque, not
  `list.pop(0)`.
- Time Limit Exceeded with the right idea? Look for an O(n) call inside a
  loop: `max()`, `sum()`, `in` on a list, a slice, `count()` or `index()`.
- Interviewers ask for the time complexity of your solution. These costs are
  how you work it out, line by line.

# Python for CP

Python for competitive programming: the tools and habits that contest solutions
rely on, learned hands-on. Every lesson checks itself, and each folder lists
real problems to solve on a judge.

Before this: the Python fundamentals (variables, strings, loops, collections,
functions) in the `programming-language` repo.

## How a lesson works

Each lesson is a Python file whose facts are written as `assert` lines:

```python
assert bisect_left([1, 2, 2, 2, 5], 2) == 1
```

If a fact is false, Python stops with an `AssertionError` that shows the file
and line. When a lesson reaches its end, it prints `All checks passed.`

Each folder holds its lessons and two Markdown files:

- **The lessons** (`01_pypy.py`, ...) teach. Each one opens with what the
  topic is (usually with a table of its main forms), why it matters, and a
  "We will cover" list. Then come numbered sections, each in a box, with the
  idea in plain words and the asserts that check it.
- **`summary.md`** is for revising. For each lesson it lists the tips to
  remember, with the mistakes to avoid, and what to expect when the topic comes
  up in competitive programming (CP) and in interview problems (DSA).
- **`problems.md`** lists problems to practise, lesson by lesson, with a link,
  the level and a hint for each. All are free LeetCode problems. LeetCode runs
  only CPython and hands your function its input, so for the PyPy lesson and
  the input and output lessons they practise the parts LeetCode can check.

Run one lesson:

```bash
python3 01_speed/01_pypy.py
```

Check every lesson at once:

```bash
python3 check_lessons.py
```

The lessons need Python 3.10 or newer, the version contest judges run.

## How to practise

1. **Read the lesson.** Cover the right-hand side of each assert and predict it.
   Then change a value, run the file, and see which line stops it.
2. **Read its part of the folder's `summary.md`:** the tips to remember, and
   what to expect in contests and interviews.
3. **Solve its problems in the folder's `problems.md`** on LeetCode. LeetCode
   tells you whether your answer is right.
4. **In a contest on Codeforces, CSES or AtCoder, start every solution from
   [`template.py`](template.py):** fast input, a test-case loop, and output
   printed once. On LeetCode, write only the function it asks for.
5. **Pick the language on the judge:**
   - Codeforces: PyPy 3, 64-bit
   - CSES and AtCoder: PyPy 3, or CPython for heavy big-integer maths
   - LeetCode: Python3 (CPython is the only choice there)
6. **Stuck for 30–45 minutes?** Read the problem's hint in `problems.md`, then
   write the code yourself.

Before a contest or an interview, reread the `summary.md` files.

To try PyPy on your own machine, download PyPy 3.10 or newer from pypy.org.
(Your Linux distribution's `pypy3` package may be an older version.)

## Study order

### 01 Speed

[Summary](01_speed/summary.md) · [Problems](01_speed/problems.md)

- [ ] [PyPy](01_speed/01_pypy.py): what it is, which judges offer it, when it is faster or slower
- [ ] [Cost of built-ins](01_speed/02_cost_of_builtins.py): which operations are O(1) and which are O(n), and the time budget

### 02 Input and output

[Summary](02_input_output/summary.md) · [Problems](02_input_output/problems.md)

- [ ] [Fast input](02_input_output/01_fast_input.py): `sys.stdin.readline`, the newline it keeps, reading everything at once
- [ ] [Fast output](02_input_output/02_fast_output.py): collecting the answers and printing once
- [ ] [Contest template](02_input_output/03_contest_template.py): what each part of `template.py` does

### 03 Collections

[Summary](03_collections/summary.md) · [Problems](03_collections/problems.md)

- [ ] [Deque](03_collections/01_deque.py): both ends in O(1), BFS, sliding window maximum
- [ ] [Counter and defaultdict](03_collections/02_counter_and_defaultdict.py): counting, grouping, start values for missing keys, subarray sums
- [ ] [Heaps](03_collections/03_heapq.py): min-heap and max-heap, ties in tuples, k-th largest, Dijkstra
- [ ] [Binary search with bisect](03_collections/04_bisect.py): counting in a range, LIS, binary search on the answer

### 04 Tools

[Summary](04_tools/summary.md) · [Problems](04_tools/problems.md)

- [ ] [Sorting](04_tools/01_sorting.py): keys, several keys, stability, coordinate compression, `cmp_to_key`
- [ ] [itertools](04_tools/02_itertools.py): permutations, combinations, product, prefix sums, groupby
- [ ] [Memoization](04_tools/03_memoization.py): `lru_cache`, clearing it between tests, hashable arguments, bottom-up DP
- [ ] [Maths and modular arithmetic](04_tools/04_math_and_modular.py): modulo 10⁹+7, `pow`, inverses, `isqrt`, n choose k
- [ ] [Strings](04_tools/05_strings.py): `ord` and `chr`, counting letters, `find` vs `count`, grids

### 05 Recursion

[Summary](05_recursion/summary.md) · [Problems](05_recursion/problems.md)

- [ ] [Recursion limit](05_recursion/01_recursion_limit.py): `RecursionError`, a bigger thread stack, the generator trick
- [ ] [DFS with your own stack](05_recursion/02_iterative_dfs.py): components, flood fill, tree sizes, very deep inputs, finding a cycle

More topics will be added as new numbered folders.

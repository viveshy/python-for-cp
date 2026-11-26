# Speed: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md). Pick PyPy 3 where the judge offers it.

6 problems: 4 Easy, 2 Medium. All are free.

Level: LeetCode problems have LeetCode's own level. CSES has no official levels,
so the level comes from how many people solved the problem there: Easy for
50,000 or more, Medium for 20,000 or more, Hard for fewer. Later CSES problems
get fewer solvers, so take it as a rough guide.

## 1. PyPy

Lesson: [01_pypy.py](01_pypy.py)

These stay on CSES, which offers both CPython and PyPy (LeetCode has only
CPython). Submit each solution twice, once with each, and compare the
times. The inputs are small, so PyPy's warm-up can hide its speed here.

| Problem | Level | Hint |
|---|---|---|
| [CSES 1068. Weird Algorithm](https://cses.fi/problemset/task/1068) | Easy | Halve n when it is even, else make it `3 * n + 1`, until it is 1. Collect every value and print them once |
| [CSES 1094. Increasing Array](https://cses.fi/problemset/task/1094) | Easy | Keep the largest value so far. Each smaller value must be raised to it: add up the differences. The total can pass `2**31`, which is fine in Python (section 4) |
| [CSES 1072. Two Knights](https://cses.fi/problemset/task/1072) | Easy | For each k: all pairs of squares, `k*k * (k*k - 1) // 2`, minus the pairs that attack each other, `4 * (k - 1) * (k - 2)` |

## 2. Cost of built-ins

Lesson: [02_cost_of_builtins.py](02_cost_of_builtins.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 888. Fair Candy Swap](https://leetcode.com/problems/fair-candy-swap/) | Easy | Work out `delta = (sum(bobSizes) - sum(aliceSizes)) // 2` once, before the loop. Alice gives x and gets `x + delta`: look that up in a set of Bob's boxes, not in his list (section 5) |
| [LeetCode 1679. Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | Medium | One pass with a dict of the numbers still waiting for a partner: if `k - x` is waiting, use it up and count a pair, else add x. Each look-up is O(1) (section 1) |
| [LeetCode 128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Put the numbers in a set, and loop over the set: a list can repeat a number, and each copy would walk the same run again. Start only at an x whose `x - 1` is missing, then step to x + 1, x + 2, ... while they are there. Each number is stepped over once, so O(n) |

# Speed: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md).

6 problems: 1 Easy, 5 Medium. All are free.

Level: LeetCode problems have LeetCode's own level.

## 1. PyPy

Lesson: [01_pypy.py](01_pypy.py)

LeetCode runs only CPython, so it can't practise picking PyPy: try that in
your next contest on Codeforces, CSES or AtCoder. These three practise the
rest of the lesson: big integers (section 4) and a loop that runs many times.

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 67. Add Binary](https://leetcode.com/problems/add-binary/) | Medium | `int(a, 2)` reads a string of 0s and 1s as a number, exactly, even with 10,000 digits (section 4). Add the two numbers, and `f'{total:b}'` writes the sum back in binary |
| [LeetCode 1404. Number of Steps to Reduce a Number in Binary Representation to One](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-in-binary-representation-to-one/) | Medium | `n = int(s, 2)`: up to 500 binary digits, still exact (section 4). Then loop until n is 1: halve n when it is even, else add 1, and count the steps |
| [LeetCode 1387. Sort Integers by The Power Value](https://leetcode.com/problems/sort-integers-by-the-power-value/) | Medium | The power of x is how many steps take it to 1: halve x when it is even, else make it `3 * x + 1`. Sort lo to hi with `key=lambda x: (power(x), x)` (04_tools/01_sorting.py, section 2) and return item k - 1 |

## 2. Cost of built-ins

Lesson: [02_cost_of_builtins.py](02_cost_of_builtins.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 888. Fair Candy Swap](https://leetcode.com/problems/fair-candy-swap/) | Easy | Work out `delta = (sum(bobSizes) - sum(aliceSizes)) // 2` once, before the loop. Alice gives x and gets `x + delta`: look that up in a set of Bob's boxes, not in his list (section 5) |
| [LeetCode 1679. Max Number of K-Sum Pairs](https://leetcode.com/problems/max-number-of-k-sum-pairs/) | Medium | One pass with a dict of the numbers still waiting for a partner: if `k - x` is waiting, use it up and count a pair, else add x. Each look-up is O(1) (section 1) |
| [LeetCode 128. Longest Consecutive Sequence](https://leetcode.com/problems/longest-consecutive-sequence/) | Medium | Put the numbers in a set, and loop over the set: a list can repeat a number, and each copy would walk the same run again. Start only at an x whose `x - 1` is missing, then step to x + 1, x + 2, ... while they are there. Each number is stepped over once, so O(n) |

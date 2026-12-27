# Tools: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md).

21 problems: 6 Easy, 13 Medium, 2 Hard. All are free.

Level: LeetCode problems have LeetCode's own level.

## 1. Sorting

Lesson: [01_sorting.py](01_sorting.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 455. Assign Cookies](https://leetcode.com/problems/assign-cookies/) | Easy | Sort both lists. Walk them with two indices, giving each child the smallest cookie that is big enough |
| [LeetCode 435. Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/) | Medium | Sort by end. Keep each interval that starts no earlier than the last kept one ends. The answer is how many you did not keep |
| [LeetCode 1029. Two City Scheduling](https://leetcode.com/problems/two-city-scheduling/) | Medium | Sort the people by `aCost - bCost`, so those who save the most by flying to city A come first. Send the first n to city A and the rest to city B |
| [LeetCode 881. Boats to Save People](https://leetcode.com/problems/boats-to-save-people/) | Medium | Sort the weights. Pair the lightest person with the heaviest when they fit in one boat, otherwise the heaviest goes alone: two indices moving in from both ends |
| [LeetCode 179. Largest Number](https://leetcode.com/problems/largest-number/) | Medium | Section 5's `compare` with `cmp_to_key`. When every piece is 0, the answer is `'0'`, not `'00'` |

## 2. itertools

Lesson: [02_itertools.py](02_itertools.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 303. Range Sum Query - Immutable](https://leetcode.com/problems/range-sum-query-immutable/) | Easy | Build `self.prefix = list(accumulate(nums, initial=0))` once in `__init__` (section 3). Then `sumRange(left, right)` is `self.prefix[right + 1] - self.prefix[left]` |
| [LeetCode 47. Permutations II](https://leetcode.com/problems/permutations-ii/) | Medium | `set(permutations(nums))` keeps each different order once (section 1). Return them as lists. Interviews expect the backtracking written by hand, so try that too |
| [LeetCode 1049. Last Stone Weight II](https://leetcode.com/problems/last-stone-weight-ii/) | Medium | Smashing the stones works out the same as splitting them into two groups: the answer is the smallest difference between the two totals, section 5's problem. `2**30` subsets are too many, but no total passes 3000, so keep the subset sums in a set: `sums.update([s + w for s in sums])` |
| [LeetCode 52. N-Queens II](https://leetcode.com/problems/n-queens-ii/) | Hard | Try every `permutations(range(n))` as the queens' columns, one queen per row: at most 9! = 362 880 tries. Keep those where all `r + c` differ and all `r - c` differ |

## 3. Memoization

Lesson: [03_memoization.py](03_memoization.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 70. Climbing Stairs](https://leetcode.com/problems/climbing-stairs/) | Easy | Like `fib`: `ways(n) = ways(n - 1) + ways(n - 2)`. Use `@lru_cache` or a table |
| [LeetCode 377. Combination Sum IV](https://leetcode.com/problems/combination-sum-iv/) | Medium | Section 5's `dice_ways` with nums in place of the faces 1 to 6: `dp[s]` adds up `dp[s - x]` for each x in nums with `x <= s`. Drop the `% MOD`: this problem wants the exact count, which fits in 32 bits (up to about `2 * 10**9`) |
| [LeetCode 63. Unique Paths II](https://leetcode.com/problems/unique-paths-ii/) | Medium | Bottom-up: `dp[r][c] = dp[r - 1][c] + dp[r][c - 1]`, and 0 on an obstacle (a 1). The answer is at most `2 * 10**9`, so no modulo |
| [LeetCode 322. Coin Change](https://leetcode.com/problems/coin-change/) | Medium | Section 5's `min_coins`, as it is |

## 4. Maths and modular arithmetic

Lesson: [04_math_and_modular.py](04_math_and_modular.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 50. Pow(x, n)](https://leetcode.com/problems/powx-n/) | Medium | Square the base and halve the exponent, O(log n) steps: the method behind `pow` (section 2). For a negative n, raise `1 / x` to `-n`. `x ** n` passes too, but interviews ask for this by hand |
| [LeetCode 372. Super Pow](https://leetcode.com/problems/super-pow/) | Medium | Adding a digit d to the exponent y makes it `10*y + d`, and `a**(10*y + d)` is `(a**y)**10 * a**d`. So go through the digits of b: `r = pow(r, 10, 1337) * pow(a, d, 1337) % 1337`. 1337 = 7 * 191 is not prime, so section 2's trick of taking the exponent modulo `MOD - 1` doesn't apply |
| [LeetCode 1680. Concatenation of Consecutive Binary Numbers](https://leetcode.com/problems/concatenation-of-consecutive-binary-numbers/) | Medium | `i.bit_length()` is how many binary digits i has. Writing those digits after r's doubles r that many times and adds i: `r = (r * 2**i.bit_length() + i) % MOD`, taking `% MOD` at every step (section 1) |
| [LeetCode 172. Factorial Trailing Zeroes](https://leetcode.com/problems/factorial-trailing-zeroes/) | Medium | Section 6's `trailing_zeros`, as it is |
| [LeetCode 1735. Count Ways to Make Array With Product](https://leetcode.com/problems/count-ways-to-make-array-with-product/) | Hard | Split k into primes. A prime that appears e times can share its e copies among the n numbers in `ncr(n - 1 + e, e)` ways ("stars and bars"): multiply that over the primes. Build `fact` and `inv_fact` up to `10**4 + 13` once (section 5), for up to `10**4` queries |

## 5. Strings

Lesson: [05_strings.py](05_strings.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 409. Longest Palindrome](https://leetcode.com/problems/longest-palindrome/) | Easy | Count the letters: capital and small letters are different. Every pair of equal letters can stand on both sides, so add `count // 2 * 2` for each letter, then 1 for the middle if any count is odd |
| [LeetCode 2129. Capitalize the Title](https://leetcode.com/problems/capitalize-the-title/) | Easy | Split into words. A word of 1 or 2 letters becomes all small, any other `w[0].upper() + w[1:].lower()` (section 1). Join them back with `' '.join` |
| [LeetCode 953. Verifying an Alien Dictionary](https://leetcode.com/problems/verifying-an-alien-dictionary/) | Easy | With `rank = {c: i for i, c in enumerate(order)}`, turn each word into the list `[rank[c] for c in w]`. Lists compare like strings, item by item, with a prefix first (section 5), so check that each list is `<=` the next |

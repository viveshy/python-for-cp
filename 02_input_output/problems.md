# Input and output: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md).

9 problems: 3 Easy, 5 Medium, 1 Hard. All are free.

LeetCode calls your function with the input already read and checks what it
returns, so there is nothing to read or print there. These problems practise
the work on either side instead: cutting text into words and numbers, and
building one string or list of answers.

Level: LeetCode problems have LeetCode's own level.

## 1. Fast input

Lesson: [01_fast_input.py](01_fast_input.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 2224. Minimum Number of Operations to Convert Time](https://leetcode.com/problems/minimum-number-of-operations-to-convert-time/) | Easy | `h, m = map(int, current.split(':'))`, like two numbers on one line of input. Turn both times into minutes, then use as many 60s as fit in the difference, then 15s, 5s and 1s |
| [LeetCode 811. Subdomain Visit Count](https://leetcode.com/problems/subdomain-visit-count/) | Medium | `count, domain = item.split()`, then `int(count)`. With `parts = domain.split('.')`, the domains are `'.'.join(parts[i:])` for each i. Add up the counts in a `defaultdict(int)` (03_collections/02_counter_and_defaultdict.py, section 3), then build `f'{c} {d}'` for each |
| [LeetCode 609. Find Duplicate File in System](https://leetcode.com/problems/find-duplicate-file-in-system/) | Medium | `parts = line.split()`: `parts[0]` is the folder, the rest are files. Cut each file at '(': `name, content = f[:-1].split('(')`. Group `folder + '/' + name` by content in a dict of lists, and return the groups of 2 or more |

## 2. Fast output

Lesson: [02_fast_output.py](02_fast_output.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 1694. Reformat Phone Number](https://leetcode.com/problems/reformat-phone-number/) | Easy | Keep only the digits: `''.join(c for c in number if c.isdigit())`. Cut off blocks of 3 while more than 4 digits are left. 4 left make two blocks of 2; 2 or 3 left make one block. `'-'.join(blocks)` once at the end |
| [LeetCode 6. Zigzag Conversion](https://leetcode.com/problems/zigzag-conversion/) | Medium | One list per row. Add each character to the current row, and turn around at the top and the bottom row. Join each row, then the rows, once at the end (section 2). With one row, the answer is s |
| [LeetCode 68. Text Justification](https://leetcode.com/problems/text-justification/) | Hard | Take words for a line while they fit with one space between each. Share the spaces out: `divmod(spaces, gaps)` gives each gap's share, and the leftover goes to the leftmost gaps, one each. The last line, and a line of one word, are joined with single spaces and padded with `ljust(maxWidth)` |

## 3. Contest template

Lesson: [03_contest_template.py](03_contest_template.py)

LeetCode has no template to practise: it calls your function directly. Like
the template's loop over test cases, these answer many queries one at a time,
collect the answers in a list and return it once.

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 2389. Longest Subsequence With Limited Sum](https://leetcode.com/problems/longest-subsequence-with-limited-sum/) | Easy | Sort nums: the smallest numbers fit the most. Build the running totals of the sorted list, then for each query collect `bisect_right(prefix, q)` (03_collections/04_bisect.py, section 1) |
| [LeetCode 1310. XOR Queries of a Subarray](https://leetcode.com/problems/xor-queries-of-a-subarray/) | Medium | Prefix XORs, like prefix sums (03_collections/02_counter_and_defaultdict.py, section 4): `p[i + 1] = p[i] ^ arr[i]`. Query [l, r] is `p[r + 1] ^ p[l]`. Collect one answer per query |
| [LeetCode 2055. Plates Between Candles](https://leetcode.com/problems/plates-between-candles/) | Medium | Three passes over s: prefix counts of plates, the nearest candle at or after each index, and the nearest at or before it. For [l, r], take the first candle from l and the last one up to r. If the first is before the last, count the plates between them with the prefix counts, else 0 |

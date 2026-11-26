# Tools: summary

Read this after the lessons, and again before a contest or an interview.
Each lesson has two parts:

- **Tips to remember:** the facts and the mistakes to avoid, with the reason.
- **What to expect in CP/DSA:** where the topic shows up in competitive
  programming (CP) and in the data structures and algorithms (DSA) problems of
  coding interviews.

Practice problems for this folder are in [problems.md](problems.md).

## 1. Sorting

Lesson: [01_sorting.py](01_sorting.py)

### Tips to remember

- `sorted(a)` returns a new list and leaves `a` alone. `a.sort()` sorts `a`
  in place and returns None, so `a = a.sort()` loses the list.
- The sort is O(n log n). `key=` says what to sort by, as in
  `sorted(words, key=len)`, and `reverse=True` puts the largest first.
- Sort by several things with a tuple key: `key=lambda p: (p[1], p[0])` sorts
  by the second item, then by the first. Negate a number to put the largest
  first: `key=lambda p: (-p[1], p[0])`.
- Negating only works for numbers. The sort is stable (equal items keep their
  order), so for strings in reverse order sort twice: by the less important
  key first, then by the more important one. Names Z to A, equal names by age:
  sort by age, then by name with `reverse=True`.
- Positions in order of value: `sorted(range(len(a)), key=lambda i: a[i])`.
- Coordinate compression (huge values, only a few of them):
  `rank = {v: r for r, v in enumerate(sorted(set(values)))}`. Values up to
  `10**9` become ranks 0, 1, 2, ..., small enough to index a list.
- When "a goes before b" depends on both together, write `compare(a, b)` that
  returns -1 (a first), 1 (b first) or 0, and sort with
  `key=cmp_to_key(compare)`.

### What to expect in CP/DSA

- Greedy problems usually start with a sort: meetings by end time (to fit in
  the most), tasks shortest first, the lightest person with the heaviest (two
  indices moving in from both ends).
- Interval problems, such as merging overlapping intervals, sort by start.
- Coordinate compression comes before the structures that index by value,
  when values go up to `10**9` but there are only `2 * 10**5` of them.
- "The largest number made by joining these numbers" is the classic
  `cmp_to_key` problem: put a before b when `a + b > b + a` as strings.
- Sorting first is a common opening move in interviews. Count its O(n log n)
  in the complexity you give.

## 2. itertools

Lesson: [02_itertools.py](02_itertools.py)

### Tips to remember

- These tools hand out items one at a time (lazily): wrap them in `list()` to
  see them all. They are used up after one pass: a second loop over the same
  `permutations(...)` object gets nothing.
- How many: `permutations(items)` gives n! orderings, `combinations(items, r)`
  gives C(n, r) groups, `product(a, b)` gives `len(a) * len(b)` pairs, and
  `product(a, repeat=k)` gives `len(a)**k`.
- Brute force only works for small n: 8! = 40 320, and `2**20` is about a
  million.
- `permutations` of repeated items gives repeated results:
  `permutations('aab')` gives 6, and `set()` leaves the 3 different ones.
- Prefix sums: `prefix = list(accumulate(a, initial=0))`. The sum of
  `a[i:j]` is then `prefix[j] - prefix[i]`, in O(1).
- `groupby` only groups equal NEIGHBOURS: sort first to group all equal
  items. `[(k, len(list(g))) for k, g in groupby(s)]` gives the runs.
- `pairwise` (the neighbour pairs) needs Python 3.10 or newer. On older
  judges, `zip(a, a[1:])` gives the same pairs.
- `chain.from_iterable(lists)` flattens one level of lists.
- At n = 20, a loop over `product` is too slow on CPython. Build every subset
  sum by doubling a list instead: `sums += [s + w for s in sums]` for each w.

### What to expect in CP/DSA

- Small limits are a hint: n <= 8 suggests trying every ordering, and n <= 20
  every subset.
- Prefix sums answer each range-sum query in O(1), and they are the start of
  the subarray-counting trick in 03_collections.
- `groupby` gives run lengths: the longest run of one character, or "aaabb"
  written as "a3b2".
- Interview questions that ask for every permutation or subset usually want
  the recursion (backtracking) written by hand. itertools still helps to check
  your answer.

## 3. Memoization

Lesson: [03_memoization.py](03_memoization.py)

### Tips to remember

- `@lru_cache(maxsize=None)` remembers every answer. On 3.9+,
  `@functools.cache` means the same.
- The arguments must be hashable: ints, strings, tuples. A list raises a
  TypeError, so pass `tuple(items)`.
- The cache looks only at the arguments. If the function reads data that
  changes between test cases, call `f.cache_clear()` first, or old answers
  come back wrong.
- It is still recursion, so the limit of about 1000 levels applies
  (05_recursion). On some CPython versions, including 3.12 (your python3), an
  `@lru_cache` function stops at a few thousand levels however high you set
  the limit, because the cache is written in C. For deep recursion, keep the
  answers in a dict yourself, or fill a table bottom-up.
- A bottom-up table has no recursion, so it has no limit. Fill it in an order
  where every smaller answer is ready before it is needed.
- Take `% MOD` (`10**9 + 7`) at every step to keep the numbers small.

### What to expect in CP/DSA

- DP problems: counting the ways (dice sums, paths in a grid), the fewest
  steps or coins, the longest subsequence. Write the recursion with
  `@lru_cache` to get it right, then turn it into a bottom-up table when n is
  big.
- The arguments are the state: f(i), f(i, j), f(i, remaining). The number of
  states times the work per state is the running time.
- Contest limits are often sized for C++. Count the steps first: `10**8` is
  fine in C++ but too slow for Python, as the lesson's coin problem shows.
- Interview classics: climbing stairs, house robber, coin change, the longest
  common subsequence, edit distance.

## 4. Maths and modular arithmetic

Lesson: [04_math_and_modular.py](04_math_and_modular.py)

### Tips to remember

- Take `% MOD` after every step: the answer is the same as taking it at the
  end, and the numbers stay small and fast.
- In Python, `%` with a positive MOD is never negative: `-3 % MOD` is
  `MOD - 3`. In C++ or Java it can be negative.
- `pow(a, b, MOD)` is fast even for huge b: O(log b) steps.
  `pow(a, -1, MOD)` is the inverse, and dividing modulo a prime means
  multiplying by it.
- `10**9 + 7` is prime, so every number that isn't a multiple of it has an
  inverse.
- Fermat: when `a % MOD != 0`, an exponent can be taken modulo `MOD - 1`.
  For a multiple of MOD it is wrong: `pow(0, MOD - 1, MOD)` is 0, but the
  reduced exponent 0 gives 1.
- Round up with `-(-a // b)`, and take square roots with `math.isqrt(n)`.
  `math.ceil(a / b)` and `math.sqrt(n)` go through floats, which are wrong
  for big numbers: `int(math.sqrt(10**18 - 1))` gives `10**9`, one too many.
- For many n choose k queries, build `fact` and `inv_fact` once. Each query
  is then two multiplications. `math.comb(n, k)` is exact, but slow for many
  queries with big n.
- Trailing zeros of n!: count the factors of 5, `n // 5 + n // 25 + ...`.

### What to expect in CP/DSA

- "Print the answer modulo `10**9 + 7`" means a counting problem: ways,
  paths, arrangements. Expect `% MOD` at every step, powers and inverses.
- C++ solutions find the inverse as `pow(b, MOD - 2, MOD)` (Fermat again).
  In Python, `pow(b, -1, MOD)` gives the same number.
- n choose k counts choices: the paths through a grid moving only right or
  down are `C(r + c, r)`.
- gcd and lcm: fractions in lowest terms, and when repeating events line up.
- Interviews rarely go deep into modular maths, but "write pow(x, n)" is a
  classic: square the base and halve the exponent, O(log n), by hand.

## 5. Strings

Lesson: [05_strings.py](05_strings.py)

### Tips to remember

- A string can't be changed in place: `s[0] = 'j'` raises a TypeError. Use
  `chars = list(s)`, change chars, then `''.join(chars)`.
- A letter's position: `ord(c) - ord('a')`. Back again: `chr(ord('a') + i)`.
  A list of 26 counts is often faster than a dict.
- `s.find(t)` returns -1 when t is missing, and -1 is also an index: with no
  match, `s[s.find(t):]` quietly gives the last character. `s.index(t)` raises
  a ValueError instead.
- `s.count(t)` skips overlapping matches: `'aaaa'.count('aa')` is 2, not 3.
- Strings compare by character code, so every capital letter comes before
  every small letter (`'Z' < 'a'`). Sort with `key=str.lower` to ignore case.
- `s[::-1]` is s reversed, so s is a palindrome when `s == s[::-1]`.
- `zip(*grid)` gives the columns of a grid of strings, as tuples.
- `w.capitalize()` also makes the other letters small. To change only the
  first letter: `w[0].upper() + w[1:]`.

### What to expect in CP/DSA

- Contest string problems are mostly counting letters (a list of 26),
  building a new string, and palindromes. The letters can be rearranged into
  a palindrome when at most one letter has an odd count.
- Grids come as lists of strings: `grid[r][c]`, with the neighbours
  `(r ± 1, c)` and `(r, c ± 1)` checked against the edges.
- Searching for a pattern by trying every position is O(n * m). For long
  strings, contests expect a faster algorithm such as KMP, which comes in a
  later stage.
- Interview favourites: anagrams, palindromes, reversing the words
  (`' '.join(s.split()[::-1])`), the longest substring without a repeated
  character (a sliding window with a set), and compressing runs (`groupby`).

"""
Memoization means remembering answers you have already worked out, so a
recursive function never solves the same smaller problem twice. It turns many
slow (exponential) recursions into fast ones, and it is the easiest way into
DP (dynamic programming). lru_cache comes from the functools module.

    ┌──────────────────────────┬──────────────────────────────────────────────┐
    │ Code                     │ What it does                                 │
    ├──────────────────────────┼──────────────────────────────────────────────┤
    │ @lru_cache(maxsize=None) │ remembers every answer of the function below │
    │ @functools.cache         │ the same, on Python 3.9+                     │
    │ f.cache_info()           │ counts the reused (hits) and stored answers  │
    │ f.cache_clear()          │ forgets every stored answer                  │
    └──────────────────────────┴──────────────────────────────────────────────┘

Why it matters: DP problems (counting the ways, the fewest coins, paths in a
grid) are full of repeated smaller problems. Memoization or a bottom-up table
solves each one only once.

We will cover:
1. lru_cache
2. Clearing the cache between test cases
3. Arguments must be hashable
4. The recursion limit, and bottom-up tables
5. Two classic DPs
"""

from functools import lru_cache

MOD = 10**9 + 7


# ┌────────────────────────────────────────────────────────────┐
# │ 1. LRU_CACHE                                               │
# └────────────────────────────────────────────────────────────┘
# Without a cache, slow_fib works out the same small values again and again.

calls = 0

def slow_fib(n):
    global calls
    calls += 1
    return n if n < 2 else slow_fib(n - 1) + slow_fib(n - 2)

assert slow_fib(20) == 6765
assert calls == 21891  # the same small values are worked out again and again

# With @lru_cache(maxsize=None), each n is worked out only once.

@lru_cache(maxsize=None)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

assert fib(80) == 23416728348467685  # instant: each n is worked out once
assert fib.cache_info().hits > 0  # answers were reused from the cache
assert fib.cache_info().currsize == 81  # fib(0) to fib(80) are remembered


# ┌────────────────────────────────────────────────────────────┐
# │ 2. CLEARING THE CACHE BETWEEN TEST CASES                   │
# └────────────────────────────────────────────────────────────┘
# The cache remembers answers by their arguments only. If the function also
# reads data that changes between test cases, the old answers become wrong.

data = [5]

@lru_cache(maxsize=None)
def times_data(k):
    return data[0] * k

assert times_data(2) == 10
data[0] = 7  # the next test case
assert times_data(2) == 10  # WRONG: the old answer came from the cache

# cache_clear() forgets the old answers.

times_data.cache_clear()
assert times_data.cache_info().currsize == 0
assert times_data(2) == 14  # right again


# ┌────────────────────────────────────────────────────────────┐
# │ 3. ARGUMENTS MUST BE HASHABLE                              │
# └────────────────────────────────────────────────────────────┘
# The cache finds an answer by its arguments, the way a dict finds a key. So
# the arguments must be hashable: ints, strings, tuples. Not lists.

@lru_cache(maxsize=None)
def total(items):
    return sum(items)

try:
    total([1, 2, 3])
    worked = True
except TypeError:
    worked = False
assert worked is False  # a list can't be a cache key
assert total((1, 2, 3)) == 6  # a tuple can


# ┌────────────────────────────────────────────────────────────┐
# │ 4. THE RECURSION LIMIT, AND BOTTOM-UP TABLES               │
# └────────────────────────────────────────────────────────────┘
# It is still recursion, so the recursion limit applies: about 1000 nested
# calls.

@lru_cache(maxsize=None)
def fib_deep(n):
    return n if n < 2 else fib_deep(n - 1) + fib_deep(n - 2)

try:
    fib_deep(5000)
    finished = True
except RecursionError:
    finished = False
assert finished is False  # 5000 nested calls, over the limit of about 1000

# On some CPython versions, including 3.12 (your python3), an @lru_cache
# function stops at a few thousand levels however high you set the limit,
# because the cache is written in C. A dict memo does the same job with no C
# code in between, so the 05_recursion tricks (a raised limit, a bigger thread
# stack) can take it deep.

memo = {0: 0, 1: 1}

def fib_memo(n):
    if n not in memo:
        memo[n] = fib_memo(n - 1) + fib_memo(n - 2)
    return memo[n]

assert fib_memo(80) == fib(80)

# Bottom-up: start from the smallest answers and fill a table upwards. There
# is no recursion, so there is no limit.

def fib_table(n):
    dp = [0, 1] + [0] * max(n - 1, 0)
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]

assert fib_table(80) == fib(80)
assert fib_table(0) == 0 and fib_table(1) == 1

# Contest answers are usually asked modulo 10**9 + 7, which keeps the numbers
# small.

def fib_mod(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, (a + b) % MOD
    return a

assert fib_mod(5000) == fib_table(5000) % MOD
assert 0 <= fib_mod(10**5) < MOD  # 10**5 steps, no recursion anywhere


# ┌────────────────────────────────────────────────────────────┐
# │ 5. TWO CLASSIC DPS                                         │
# └────────────────────────────────────────────────────────────┘
# CSES 1633: how many ways can you make the sum n by throwing a die (1 to 6)
# any number of times? Ways(s) = Ways(s - 1) + ... + Ways(s - 6).

def dice_ways(n):
    dp = [0] * (n + 1)
    dp[0] = 1  # one way to make 0: throw nothing
    for s in range(1, n + 1):
        dp[s] = sum(dp[s - d] for d in range(1, 7) if s - d >= 0) % MOD
    return dp[n]

assert dice_ways(3) == 4  # 1+1+1, 1+2, 2+1, 3

# CSES 1634: the fewest coins that add up to target. (At CSES's full size this
# is 10**8 steps, too slow for Python. The version in problems.md is smaller.)

def min_coins(coins, target):
    INF = float('inf')
    dp = [0] + [INF] * target
    for s in range(1, target + 1):
        for c in coins:
            if c <= s and dp[s - c] + 1 < dp[s]:
                dp[s] = dp[s - c] + 1
    return dp[target] if dp[target] != INF else -1

assert min_coins([1, 2, 5], 11) == 3  # 5 + 5 + 1
assert min_coins([2], 3) == -1  # impossible


print('All checks passed.')

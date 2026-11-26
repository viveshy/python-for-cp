"""
Contest maths in Python. Integers never overflow, but answers are usually asked
"modulo 10**9 + 7" to keep them small, and floats can't be trusted with big numbers.

    MOD = 10**9 + 7       a prime, so every non-zero number has an inverse
    pow(a, b, MOD)        a**b % MOD, fast even for huge b (O(log b) steps)
    pow(a, -1, MOD)       the modular inverse: the x with a * x % MOD == 1
    math.gcd, math.lcm    greatest common divisor, least common multiple
    math.isqrt(n)         the exact integer square root
    math.comb(n, k)       n choose k

We will cover:
1. Arithmetic modulo 10**9 + 7
2. Fast powers and inverses
3. gcd, lcm, and dividing with rounding up
4. Exact square roots
5. n choose k modulo a prime
6. Trailing zeros of n!
"""
import math

MOD = 10**9 + 7

# 1. ARITHMETIC MODULO 10**9 + 7
# ___________________
assert (10**9 + 10**9) % MOD == 999999993

# Taking % after every step gives the same answer as at the end, but the
# numbers stay small, which keeps the arithmetic fast
nums = [10**9, 10**9 - 1, 123456789]
at_the_end = 1
for x in nums:
    at_the_end *= x
at_the_end %= MOD

along_the_way = 1
for x in nums:
    along_the_way = along_the_way * x % MOD
assert along_the_way == at_the_end

# In Python, % with a positive MOD is never negative (unlike C++ or Java)
assert (3 - 5) % MOD == MOD - 2
assert (-3) % MOD == MOD - 3

# 2. FAST POWERS AND INVERSES
# ___________________
assert pow(2, 10, 1000) == 24  # 1024 % 1000
# Fermat: when a % MOD != 0, the exponent can be taken modulo MOD - 1
assert pow(2, 10**18, MOD) == pow(2, 10**18 % (MOD - 1), MOD)
# The condition matters: for a multiple of MOD, reducing gives the wrong answer
assert pow(0, MOD - 1, MOD) == 0
assert pow(0, (MOD - 1) % (MOD - 1), MOD) == 1  # wrong: the reduced exponent became 0

assert pow(3, -1, 7) == 5  # 3 * 5 = 15 = 2 * 7 + 1
assert 3 * pow(3, -1, 7) % 7 == 1

inv2 = pow(2, -1, MOD)
assert inv2 == pow(2, MOD - 2, MOD)  # Fermat's little theorem gives the same inverse
assert 2 * inv2 % MOD == 1
assert 10 * inv2 % MOD == 5  # dividing modulo a prime = multiplying by the inverse

# CSES 1712 asks for a**(b**c) modulo a prime: reduce the exponent modulo MOD - 1
# first (fine when a % MOD != 0; a multiple of MOD to a positive power is just 0)
assert pow(3, pow(7, 2, MOD - 1), MOD) == pow(3, 49, MOD)

# 3. GCD, LCM, AND DIVIDING WITH ROUNDING UP
# ___________________
assert math.gcd(12, 18) == 6
assert math.lcm(4, 6) == 12
assert math.gcd(0, 5) == 5

# How many boxes of 3 hold 7 items? 7 / 3, rounded up
assert -(-7 // 3) == 3
assert (7 + 3 - 1) // 3 == 3  # the same, for positive numbers

# math.ceil(a / b) goes through a float, which is wrong for big numbers
big = 10**18 + 1
assert -(-big // 2) == 5 * 10**17 + 1  # exact
assert math.ceil(big / 2) != 5 * 10**17 + 1  # the float lost the + 1

# 4. EXACT SQUARE ROOTS
# ___________________
assert math.isqrt(99) == 9  # rounded down
assert math.isqrt(10**18) == 10**9

# The trap: math.sqrt works in floats, which round big numbers
n = 10**18 - 1
assert int(math.sqrt(n)) == 10**9  # WRONG: 10**9 squared is bigger than n
assert math.isqrt(n) == 10**9 - 1  # right
assert (10**9 - 1) ** 2 <= n < (10**9) ** 2


def is_square(n):
    r = math.isqrt(n)
    return r * r == n


assert is_square(144)
assert not is_square(10**18 - 1)

# 5. N CHOOSE K MODULO A PRIME
# ___________________
assert math.comb(5, 2) == 10  # exact, but slow for many queries with big n

# For many queries, compute factorials and their inverses once. Then each
# n choose k takes two multiplications.
N = 1000
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD

inv_fact = [1] * (N + 1)
inv_fact[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv_fact[i - 1] = inv_fact[i] * i % MOD


def ncr(n, k):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv_fact[k] % MOD * inv_fact[n - k] % MOD


assert ncr(10, 3) == 120
assert ncr(1000, 500) == math.comb(1000, 500) % MOD
assert ncr(5, 7) == 0

# 6. TRAILING ZEROS OF N!
# ___________________
# Each trailing zero needs a factor 10 = 2 * 5, and 5s are rarer than 2s.
# So count the factors of 5 in 1..n: n // 5 + n // 25 + n // 125 + ...
def trailing_zeros(n):
    count = 0
    power = 5
    while power <= n:
        count += n // power
        power *= 5
    return count


assert trailing_zeros(20) == 4  # the CSES 1618 sample
assert trailing_zeros(100) == 24
digits = str(math.factorial(100))
assert len(digits) - len(digits.rstrip('0')) == 24  # counting the zeros directly agrees

# POINTS TO REMEMBER
# ___________________
# - Take % MOD after every step: the answer is the same as at the end, and the
#   numbers stay small and fast.
# - In Python, % with a positive MOD is never negative (unlike C++ or Java).
# - pow(a, b, MOD) is fast even for huge b. pow(a, -1, MOD) is the inverse, and
#   dividing modulo a prime means multiplying by it.
# - Reducing an exponent modulo MOD - 1 is safe only when a % MOD != 0.
# - Round up with -(-a // b), and take square roots with math.isqrt(n).
#   math.ceil(a / b) and math.sqrt(n) go through floats: wrong for big numbers.
# - For many n choose k queries, build fact and inv_fact once. Each query is then
#   two multiplications.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1095 Exponentiation: https://cses.fi/problemset/task/1095
# - CSES 1712 Exponentiation II: https://cses.fi/problemset/task/1712
# - CSES 1617 Bit Strings: https://cses.fi/problemset/task/1617
# - CSES 1618 Trailing Zeros: https://cses.fi/problemset/task/1618
# - CSES 1079 Binomial Coefficients: https://cses.fi/problemset/task/1079

print('All checks passed.')

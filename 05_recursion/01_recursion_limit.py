"""
Recursion is natural for trees, graphs and DP, but Python limits how deep it can
go. A contest tree can be a line of 2 * 10**5 nodes, which is far deeper.

    sys.getrecursionlimit()     1000 by default on CPython
    sys.setrecursionlimit(n)    raise the limit
    RecursionError              what you get when you go past it

Raising the limit a lot can crash the whole program instead (a segmentation
fault: the judge shows "Runtime Error" with no Python message), because deep
calls can also run out of the C stack underneath Python.

Ways around it, from simplest to safest:
    1. sys.setrecursionlimit          fine up to a few thousand levels
    2. A thread with a bigger stack   deep recursion on CPython
    3. The generator trick            deep recursion that also works well on PyPy
    4. No recursion at all: your own stack (02_iterative_dfs.py)

On some CPython versions, including 3.12 (your python3), tricks 1 and 2 don't
help a function wrapped in @lru_cache: it stops at a few thousand levels anyway.
Use a dict as the memo instead (04_tools/03_memoization.py).

We will cover:
1. The limit and RecursionError
2. Raising the limit
3. Running in a thread with a bigger stack
4. The generator ("bootstrap") trick
"""
import sys
import threading
from types import GeneratorType


def depth(n):
    """Recurse n levels deep and return n."""
    return 0 if n == 0 else 1 + depth(n - 1)


# 1. THE LIMIT AND RECURSIONERROR
# ___________________
if sys.implementation.name == 'cpython':
    assert sys.getrecursionlimit() == 1000  # the default (PyPy handles its limit differently)

assert depth(500) == 500

try:
    depth(2000)
    finished = True
except RecursionError:
    finished = False
assert finished is False

# 2. RAISING THE LIMIT
# ___________________
old_limit = sys.getrecursionlimit()
sys.setrecursionlimit(10**4)
assert depth(5000) == 5000

sys.setrecursionlimit(old_limit)  # put it back (a solution would just leave it raised)
assert sys.getrecursionlimit() == old_limit

# 3. RUNNING IN A THREAD WITH A BIGGER STACK
# ___________________
# The main thread's stack size is fixed when the program starts, but a new
# thread can be given a bigger one. So run the whole solution inside a thread.
result = []


def deep_work():
    sys.setrecursionlimit(10**6)
    result.append(depth(10**5))


threading.stack_size(1 << 27)  # 128 MB for threads started from now on
worker = threading.Thread(target=deep_work)
worker.start()
worker.join()  # wait for the thread to finish

threading.stack_size(0)  # back to the default
sys.setrecursionlimit(old_limit)
assert result == [10**5]  # 100 000 levels deep worked

# In a solution, the end of the file looks like this:
#     sys.setrecursionlimit(10**6)
#     threading.stack_size(1 << 27)
#     threading.Thread(target=main).start()


# 4. THE GENERATOR ("BOOTSTRAP") TRICK
# ___________________
# Each call becomes a generator. Instead of calling f(x), the function writes
# `yield f(x)`; instead of `return v`, it writes `yield v`. The decorator keeps
# its own list of paused calls, so Python's call stack never grows.
# This is a well-known contest snippet: copy it as it is. (`stack=[]` is shared
# on purpose: it is the decorator's own call stack.)
def bootstrap(f, stack=[]):
    def wrapped(*args, **kwargs):
        if stack:
            return f(*args, **kwargs)
        to = f(*args, **kwargs)
        while True:
            if type(to) is GeneratorType:
                stack.append(to)
                to = next(to)
            else:
                stack.pop()
                if not stack:
                    break
                to = stack[-1].send(to)
        return to

    return wrapped


@bootstrap
def depth_gen(n):
    if n == 0:
        yield 0  # works like: return 0
    else:
        rest = yield depth_gen(n - 1)  # works like: rest = depth_gen(n - 1)
        yield rest + 1  # works like: return rest + 1


assert depth_gen(3) == 3
assert depth_gen(10**5) == 10**5  # 100 000 levels deep...
assert sys.getrecursionlimit() == old_limit  # ...and the limit was never raised

# Every path through the function must end in a yield. A function that returns
# nothing (it only fills a list, say) must end with a bare `yield`; without it,
# the call crashes with StopIteration.
# Subtree sizes for the tree 1 -> 2, 3 and 2 -> 4 and 3 -> 5:
children = [[], [2, 3], [4], [5], [], []]
size = [1] * 6  # each node counts itself


@bootstrap
def fill_sizes(node):
    for child in children[node]:
        yield fill_sizes(child)  # works like: fill_sizes(child)
        size[node] += size[child]
    yield  # the bare yield: the end of a function that returns nothing


fill_sizes(1)
assert size[1:] == [5, 2, 2, 1, 1]

# POINTS TO REMEMBER
# ___________________
# - CPython stops at 1000 levels by default with RecursionError. A contest tree can
#   be a line of 2 * 10**5 nodes.
# - sys.setrecursionlimit is fine up to a few thousand levels. Raising it a lot can
#   crash the program instead: the judge shows "Runtime Error" with no message.
# - For deep recursion on CPython, end the solution with:
#     sys.setrecursionlimit(10**6)
#     threading.stack_size(1 << 27)
#     threading.Thread(target=main).start()
# - On 3.12 (your python3), neither of those helps an @lru_cache function: it stops
#   at a few thousand levels anyway. Use a dict as the memo.
# - The bootstrap trick also works well on PyPy: write `yield f(x)` for a call and
#   `yield v` for `return v`. It never raises the limit.
# - With bootstrap, every path must end in a yield. A function that returns nothing
#   ends with a bare `yield`, or it crashes with StopIteration.

# PRACTICE: solve these on the judge (pick PyPy 3 where it is offered)
# ___________________
# - CSES 1674 Subordinates: https://cses.fi/problemset/task/1674
# - CSES 1131 Tree Diameter: https://cses.fi/problemset/task/1131
# - CSES 1130 Tree Matching: https://cses.fi/problemset/task/1130

print('All checks passed.')

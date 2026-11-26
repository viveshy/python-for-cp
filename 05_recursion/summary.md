# Recursion: summary

Read this after the lessons, and again before a contest or an interview.
Each lesson has two parts:

- **Tips to remember:** the facts and the mistakes to avoid, with the reason.
- **What to expect in CP/DSA:** where the topic shows up in competitive
  programming (CP) and in the data structures and algorithms (DSA) problems of
  coding interviews.

Practice problems for this folder are in [problems.md](problems.md).

## 1. Recursion limit

Lesson: [01_recursion_limit.py](01_recursion_limit.py)

### Tips to remember

- CPython stops at 1000 nested calls by default, with a RecursionError. A
  contest tree can be a line of `2 * 10**5` nodes.
- `sys.setrecursionlimit(n)` is fine up to a few thousand levels. Raising it a
  lot can crash the whole program instead (a segmentation fault), because deep
  calls also run out of the C stack underneath Python. The judge then shows
  "Runtime Error" with no Python message.
- For deep recursion on CPython, end the solution with these lines. The new
  thread gets a stack of 128 MB (`1 << 27` bytes), and the lesson runs 100 000
  levels this way.

  ```python
  sys.setrecursionlimit(10**6)
  threading.stack_size(1 << 27)
  threading.Thread(target=main).start()
  ```

- On some CPython versions, including 3.12 (your python3), neither of those
  helps a function wrapped in `@lru_cache`: it stops at a few thousand levels
  anyway. Use a dict as the memo.
- The bootstrap trick works well on PyPy too: write `yield f(x)` for a call
  and `yield v` for `return v`. Python's own call stack never grows, so the
  limit never needs raising. Copy the decorator as it is.
- With bootstrap, every path must end in a yield. A function that returns
  nothing ends with a bare `yield`, or it crashes with StopIteration.
- PyPy is slow at deep recursion and uses a lot of memory there
  (01_speed/01_pypy.py). On PyPy, prefer bootstrap or your own stack.

### What to expect in CP/DSA

- Trees often come as n - 1 edges with n up to `2 * 10**5`, and the tests
  usually include a path, the deepest tree possible. Plain recursion fails
  there.
- Subtree sizes, depths, the diameter and DP on trees are natural as
  recursion. Pick a way round the limit before you submit, not after the
  Runtime Error.
- A Runtime Error with no message on a deep input usually means the C stack
  overflowed.
- In interviews, recursion is fine and expected for tree questions. If the
  interviewer asks about very deep inputs, mention Python's limit and offer
  the version with your own stack.

## 2. DFS with your own stack

Lesson: [02_iterative_dfs.py](02_iterative_dfs.py)

### Tips to remember

- Keep your own stack (a list) instead of recursing: pop a node, push the
  neighbours nobody has reached yet. It works the same on CPython and PyPy, at
  any depth.
- Mark a node as seen when you push it, so nothing is pushed twice.
- That DFS can visit nodes in a different order from recursion. That is fine
  when only the set of nodes or a count matters.
- When the order matters (finding a cycle, topological order), push
  `(node, index of the next neighbour)`, so the stack holds exactly the
  current path.
- In an undirected graph, going straight back along the edge to the parent is
  not a cycle: skip it.
- The three states (not visited, on the current path, finished) matter most
  in directed graphs. There, reaching a finished node is not a cycle; reaching
  a node on the current path is.
- Tree sums without recursion: list the nodes so parents come before
  children, then walk that list backwards.
- On a grid, check `0 <= ny < rows` and `0 <= nx < cols` before reading
  `grid[ny][nx]`. Negative indices raise no error in Python: `grid[-1]` is the
  last row, so a missing check quietly wraps round to the other side.

### What to expect in CP/DSA

- Connected components (islands, rooms, groups of friends), flood fill on a
  grid, splitting a graph into two teams (two-colouring) and finding a cycle
  are all DFS, or BFS.
- Counting islands on a grid is one of the most common interview questions:
  it is flood fill.
- Topological order (course schedules, build orders) needs the real DFS order
  of section 6, or a BFS over the nodes with no remaining prerequisites.
- On trees, the children-before-parents order gives subtree sizes, sums and
  DP without recursion.
- When the fewest steps matter, use BFS with a deque instead
  (03_collections/01_deque.py): DFS doesn't find shortest paths.

# Collections: summary

Read this after the lessons, and again before a contest or an interview.
Each lesson has two parts:

- **Tips to remember:** the facts and the mistakes to avoid, with the reason.
- **What to expect in CP/DSA:** where the topic shows up in competitive
  programming (CP) and in the data structures and algorithms (DSA) problems of
  coding interviews.

Practice problems for this folder are in [problems.md](problems.md).

## 1. Deque

Lesson: [01_deque.py](01_deque.py)

### Tips to remember

- A deque adds and removes at both ends in O(1): `append`, `appendleft`,
  `pop`, `popleft`. A list's `pop(0)` and `insert(0, x)` shift every item, so
  they are O(n).
- `d[0]` and `d[-1]` look at the ends without removing. `d[i]` in the middle
  is O(n), so a deque doesn't replace a list everywhere.
- `deque(items, maxlen=k)` keeps only the newest k items: adding one more
  drops the oldest. `d.rotate(1)` moves the last item to the front, and
  `d.rotate(-1)` moves it back.
- BFS: `popleft()` takes the oldest node first, which makes the search
  breadth-first. That finds the fewest steps when every step costs the same.
- An empty deque is falsy, so loop with `while queue:`.
- Mark a node as seen when you push it, as the lesson does with `dist`.
  Marking it only when you pop it lets the same node into the queue many
  times.
- Sliding window maximum in O(n): keep indices whose values decrease from
  front to back. Pop smaller values off the back before adding a new index,
  and pop the front once it slides out of the window. The front is then the
  window's maximum. Keep indices, not values: the index tells you when the
  front has left the window.

### What to expect in CP/DSA

- BFS is the standard way to find the fewest steps in a graph or a grid where
  every step costs the same: a route through a network, a path through a maze.
  Remember the node (or the move) that reached each place, then walk back from
  the end to rebuild the path.
- Several starting points at once: put them all in the deque first, each at
  distance 0. Interview questions about a spreading fire or rot use this.
- Level-order traversal of a binary tree, a common interview question, is BFS
  with a deque.
- The sliding window maximum is often called a monotonic queue. The same
  deque gives the smallest prefix sum in a range of positions, for "the best
  subarray whose length is between a and b".
- A list with `pop(0)` gives the same answers, but each pop shifts the whole
  queue, which is too slow for big graphs.

## 2. Counter and defaultdict

Lesson: [02_counter_and_defaultdict.py](02_counter_and_defaultdict.py)

### Tips to remember

- `Counter(items)` counts each item, and `most_common(k)` gives the k most
  common with their counts. A missing item reads as 0, and reading it doesn't
  add it.
- Equal Counters mean anagrams: `Counter(s) == Counter(t)`.
- `+` adds the counts. `-` subtracts them and drops the counts that fall to 0
  or below, so `Counter(need) - Counter(have)` is empty when nothing is
  missing.
- `defaultdict(int)` for counting, `defaultdict(list)` for grouping, like the
  neighbours of each node in a graph.
- Just READING a missing key of a defaultdict adds it, with its start value.
  So `len(d)` grows, and a read inside `for k in d:` can raise a RuntimeError,
  because the dict changed size during the loop. To only look, use `in` or
  `.get()`, which add nothing.
- Subarrays that sum to k, in O(n): start with `seen = Counter({0: 1})`. For
  each prefix sum p, add `seen[p - k]` to the total, then count p. The
  `{0: 1}` is the empty prefix, so subarrays that start at index 0 count too.
  Negative numbers are fine.

### What to expect in CP/DSA

- Counting is everywhere: anagrams, the most frequent items, the first item
  that appears only once, and whether one string can be built from the
  letters of another (subtract the Counters).
- Grouping: a `defaultdict(list)` keyed by a signature, such as
  `''.join(sorted(word))` to group anagrams.
- Graph input becomes adjacency lists: `graph[u].append(v)` and
  `graph[v].append(u)` for each edge. When the nodes are numbered 1..n, a list
  of lists, `[[] for _ in range(n + 1)]`, does the same job.
- "Count the subarrays whose sum is k" is a classic interview question:
  prefix sums and a Counter. For sums that divide by k, count the prefix sums
  modulo k instead.

## 3. Heaps

Lesson: [03_heapq.py](03_heapq.py)

### Tips to remember

- `heapq` is a MIN-heap: `heappop()` returns the smallest, and `h[0]` looks
  at it without removing. For the largest, push `-x` and negate what comes
  out.
- `heapify(a)` is O(n). `heappush` and `heappop` are O(log n).
- The list is not sorted: only `h[0]` is sure to be the smallest. After
  `heapify` of `[1, 5, 2]`, `h[1]` is 5, not the second smallest.
- Tuples compare item by item, so `(priority, item)` comes out by priority.
  On a tie, Python compares the items next. If they can't be compared (dicts,
  objects of your own classes), a push or a later pop raises a TypeError. Put
  a unique counter in between: `(priority, i, item)`.
- k-th largest: push each item and pop whenever the heap holds more than k.
  Then `h[0]` is the k-th largest, in O(n log k). `nlargest(k, a)` and
  `nsmallest(k, a)` give the k largest or smallest items at once.
- `heapq.merge(...)` turns sorted lists into one sorted run. It returns an
  iterator: wrap it in `list()` to get a list.
- Dijkstra (no negative weights): push `(distance, node)`. When a popped
  distance is bigger than `dist[u]`, skip it: it is an old entry, from before
  a shorter way to u was found.

### What to expect in CP/DSA

- Dijkstra is the usual shortest-path algorithm for graphs with weights, as
  long as no weight is negative.
- Greedy problems that always take the smallest or earliest next item: rooms
  or machines that free up (a heap of end times), the cheapest next step.
- Top k: the k largest items, the k most frequent (a Counter, then a heap),
  and the k-th largest are interview favourites.
- Merging k sorted lists keeps a heap of each list's current head. On
  LeetCode the heads are node objects, which can't be compared, so the tie
  counter is needed there.
- The running median of a stream uses two heaps: a max-heap (negated) for the
  smaller half and a min-heap for the larger half.

## 4. Binary search with bisect

Lesson: [04_bisect.py](04_bisect.py)

### Tips to remember

- bisect only works on a SORTED list. Each search is O(log n):

| Question | Code |
|---|---|
| how many items are < x | `bisect_left(a, x)` |
| how many items are <= x | `bisect_right(a, x)` |
| how many items are > x | `len(a) - bisect_right(a, x)` |
| how many items are >= x | `len(a) - bisect_left(a, x)` |
| how many in lo..hi | `bisect_right(a, hi) - bisect_left(a, lo)` |
| first item >= x | `a[bisect_left(a, x)]` |
| last item <= x | `a[bisect_right(a, x) - 1]` |

- Check the index before using it. `bisect_left` can return `len(a)`, when no
  item is >= x. `bisect_right(a, x) - 1` can be -1, when no item is <= x, and
  then `a[-1]` quietly gives the last item instead of an error.
- `insort(a, x)` keeps `a` sorted, but it is O(n) overall: finding the place
  is O(log n), and inserting shifts the items after it.
- LIS (longest increasing subsequence) length in O(n log n): `tails[k]` is the
  smallest value that can end an increasing subsequence of length k + 1.
  `bisect_left` on tails keeps it strictly increasing; `bisect_right` instead
  allows equal neighbours.
- Binary search on the answer needs answers that go False, ..., False, True,
  ..., True as x grows: once an x works, every bigger x works too. On Python
  3.10+, `bisect_left(range(n), True, key=works)` finds the first x in
  0..n-1 that works, for ranges up to `sys.maxsize`.
- That call returns an INDEX into the range. With `range(lo, hi)`, add lo to
  get the value.
- Know the loop by hand too: `while lo < hi`, take `mid = (lo + hi) // 2`,
  then set `hi = mid` if mid works, else `lo = mid + 1`. Start hi at a value
  that surely works. You need the loop for floats, ranges past `sys.maxsize`,
  judges older than Python 3.10, and interviews.

### What to expect in CP/DSA

- `bisect_left` and `bisect_right` are C++'s `lower_bound` and
  `upper_bound`, which editorials (the official solutions) use a lot.
- Counting the values in a range, or finding the value nearest to x: with
  `i = bisect_left(a, x)`, compare `a[i - 1]` and `a[i]`, checking both
  indices first.
- The longest increasing subsequence is a classic in contests and interviews.
  The O(n**2) DP is too slow for n = `2 * 10**5`.
- Binary search on the answer: "the shortest time to make t products", "the
  largest smallest gap", "the smallest capacity that ships everything in d
  days". Write a yes/no check for a guessed answer, make sure bigger guesses
  never turn a yes into a no, and search. The check is usually O(n), so the
  total is O(n log(range)).
- Interviewers expect the loop written by hand. Off-by-one mistakes are
  common, so test it on lists of 0, 1 and 2 items.

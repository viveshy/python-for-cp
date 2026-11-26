# Collections: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md). Pick PyPy 3 where the judge offers it.

16 problems: 2 Easy, 11 Medium, 3 Hard. All are free.

Level: LeetCode problems have LeetCode's own level.

## 1. Deque

Lesson: [01_deque.py](01_deque.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 752. Open the Lock](https://leetcode.com/problems/open-the-lock/) | Medium | BFS from `'0000'` (section 3). Each lock state is a node, joined to the 8 states one turn away: one wheel up or down, with 9 and 0 next to each other. Never step onto a deadend, and check `'0000'` itself first |
| [LeetCode 1926. Nearest Exit from Entrance in Maze](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/) | Medium | BFS on the grid from the entrance (section 3), marking cells when you push them. The first empty border cell you reach, other than the entrance, is the answer. None: -1 |
| [LeetCode 862. Shortest Subarray with Sum at Least K](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/) | Hard | With prefix sums, a subarray sum is `prefix[j] - prefix[i]`. Keep a deque of indices whose prefix sums increase from front to back, like section 4's window. For each j, pop the front while `prefix[j] - prefix[front] >= k` (each pop is a candidate length), then pop the back while its prefix sum is `>= prefix[j]`, and append j |
| [LeetCode 239. Sliding Window Maximum](https://leetcode.com/problems/sliding-window-maximum/) | Hard | Section 4's `window_max`, as it is |

## 2. Counter and defaultdict

Lesson: [02_counter_and_defaultdict.py](02_counter_and_defaultdict.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 242. Valid Anagram](https://leetcode.com/problems/valid-anagram/) | Easy | `Counter(s) == Counter(t)` |
| [LeetCode 560. Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/) | Medium | Section 4's `count_subarrays`, as it is. Negative values are fine |
| [LeetCode 974. Subarray Sums Divisible by K](https://leetcode.com/problems/subarray-sums-divisible-by-k/) | Medium | Count the prefix sums modulo k in a `Counter`, starting from `Counter({0: 1})` like `count_subarrays`: two equal remainders give a subarray whose sum divides by k. Python's `%` is never negative, so negative values need no fix |
| [LeetCode 347. Top K Frequent Elements](https://leetcode.com/problems/top-k-frequent-elements/) | Medium | `Counter(nums).most_common(k)` gives the k most common values with their counts (section 1): keep only the values |

## 3. Heaps

Lesson: [03_heapq.py](03_heapq.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 2406. Divide Intervals Into Minimum Number of Groups](https://leetcode.com/problems/divide-intervals-into-minimum-number-of-groups/) | Medium | Sort the intervals by start, and keep a min-heap of the end of each group. When the smallest end is before the new start, that group is free: pop it. Then push the new end. The answer is the heap's size |
| [LeetCode 743. Network Delay Time](https://leetcode.com/problems/network-delay-time/) | Medium | Section 5's `dijkstra`: the times are one-way edges `(u, v, w)`, as it expects. Nodes are numbered 1..n, so pass n + 1 nodes and start k. The answer is the largest distance over nodes 1..n, or -1 if one is still infinity |
| [LeetCode 215. Kth Largest Element in an Array](https://leetcode.com/problems/kth-largest-element-in-an-array/) | Medium | Section 4's `kth_largest`, or `heapq.nlargest(k, nums)[-1]` |
| [LeetCode 295. Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/) | Hard | Two heaps: a max-heap (negated, section 2) for the smaller half and a min-heap for the larger half. Push each number into the half it belongs to, then move a top across if one half has two more. The median is the bigger half's top, or the mean of both tops |

## 4. Binary search with bisect

Lesson: [04_bisect.py](04_bisect.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 35. Search Insert Position](https://leetcode.com/problems/search-insert-position/) | Easy | `bisect_left(nums, target)` |
| [LeetCode 34. Find First and Last Position of Element in Sorted Array](https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/) | Medium | `bisect_left(nums, target)` and `bisect_right(nums, target) - 1` (section 1). When the first is `len(nums)` or doesn't point at target, the answer is `[-1, -1]` (section 3) |
| [LeetCode 300. Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/) | Medium | Section 4's `lis_length`, as it is: the subsequence must be strictly increasing |
| [LeetCode 2187. Minimum Time to Complete Trips](https://leetcode.com/problems/minimum-time-to-complete-trips/) | Medium | Section 5's `min_time`, as it is: the buses are the machines, and the trips the products |

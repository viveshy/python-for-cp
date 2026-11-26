# Recursion: problems

Practice problems for the lessons in this folder, in lesson order.
Do a lesson first, then its problems. The tips for each lesson are in
[summary.md](summary.md). Pick PyPy 3 where the judge offers it.

7 problems: 6 Medium, 1 Hard. All are free.

Level: LeetCode problems have LeetCode's own level.

## 1. Recursion limit

Lesson: [01_recursion_limit.py](01_recursion_limit.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 2049. Count Nodes With the Highest Score](https://leetcode.com/problems/count-nodes-with-the-highest-score/) | Medium | Find every subtree's size, like section 4's `fill_sizes`. Removing a node leaves its children's subtrees and the `n - size[node]` other nodes: multiply the sizes that aren't 0. The tree can be a chain of `10**5` nodes, far past the default limit, so recurse with `bootstrap` (section 4) |
| [LeetCode 337. House Robber III](https://leetcode.com/problems/house-robber-iii/) | Medium | For each node, work out two answers, robbing it or not, from its children's two answers: children before the parent. The tree can be one chain of `10**4` nodes, past the default limit: recurse with `bootstrap` (section 4), or use your own stack (02_iterative_dfs.py) |
| [LeetCode 2246. Longest Path With Different Adjacent Characters](https://leetcode.com/problems/longest-path-with-different-adjacent-characters/) | Hard | For each node, take the two longest paths down into children whose letter differs from the node's: the best path through the node joins them, plus the node itself. The tree can be a chain of `10**5` nodes, so recurse with `bootstrap` (section 4) |

## 2. DFS with your own stack

Lesson: [02_iterative_dfs.py](02_iterative_dfs.py)

| Problem | Level | Hint |
|---|---|---|
| [LeetCode 695. Max Area of Island](https://leetcode.com/problems/max-area-of-island/) | Medium | Section 3's `count_rooms`, with land `1` (a number) in place of `'.'`. Count the cells of each island as you pop them, and keep the biggest count |
| [LeetCode 1319. Number of Operations to Make Network Connected](https://leetcode.com/problems/number-of-operations-to-make-network-connected/) | Medium | With fewer than n - 1 cables, the answer is -1. Otherwise it is the number of components minus 1: section 2's `count_components`, after adding 1 to every computer's number (it expects nodes 1..n) |
| [LeetCode 886. Possible Bipartition](https://leetcode.com/problems/possible-bipartition/) | Medium | `build_graph(n, dislikes)` (section 6), then a DFS with your own stack from each person not yet placed, giving each neighbour the other group. A disliked person already in the same group means False |
| [LeetCode 684. Redundant Connection](https://leetcode.com/problems/redundant-connection/) | Medium | The edges form a tree plus one extra edge, so there is exactly one cycle: section 6's `find_cycle` finds it. Return the last edge in the input whose two ends are next to each other on that cycle |

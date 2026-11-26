"""
DFS (depth-first search) goes as deep as it can along one path, then backs up
to try the next. The safest way round the recursion limit is not to recurse at
all: keep your own stack (a list) of what to visit next. It works the same on
CPython and PyPy, at any depth.

    ┌────────────────────────────────────┬───────────────────────────┐
    │ Way                                │ Order of visits           │
    ├────────────────────────────────────┼───────────────────────────┤
    │ recursion (about 1000 levels deep) │ the real DFS order        │
    │ a stack, marking nodes when pushed │ can differ from recursion │
    │ a stack of (node, next neighbour)  │ the real DFS order        │
    └────────────────────────────────────┴───────────────────────────┘

Why it matters: DFS on graphs and grids, and tree calculations (subtree sizes,
depths), meet inputs that are 10**5 levels deep. A stack of your own handles
any depth.

We will cover:
1. DFS with your own stack
2. Counting connected components
3. Flood fill on a grid
4. Tree calculations: children before parents
5. Very deep inputs
6. The real DFS order: finding a cycle
"""


# ┌────────────────────────────────────────────────────────────┐
# │ 1. DFS WITH YOUR OWN STACK                                 │
# └────────────────────────────────────────────────────────────┘
# Recursion visits a node, then calls itself on each neighbour. With a stack:
# pop a node, then push its neighbours. Graph edges: 1-2, 1-3, 2-4, 3-4, 5-6.

graph = {1: [2, 3], 2: [1, 4], 3: [1, 4], 4: [2, 3], 5: [6], 6: [5]}

def dfs_recursive(graph, node, seen):
    seen.add(node)
    for nxt in graph[node]:
        if nxt not in seen:
            dfs_recursive(graph, nxt, seen)

def dfs_stack(graph, start):
    seen = {start}
    stack = [start]
    while stack:
        node = stack.pop()
        for nxt in graph[node]:
            if nxt not in seen:
                seen.add(nxt)  # mark when pushing, so nothing is pushed twice
                stack.append(nxt)
    return seen

# Both reach the same nodes:

recursive_seen = set()
dfs_recursive(graph, 1, recursive_seen)
assert dfs_stack(graph, 1) == recursive_seen == {1, 2, 3, 4}

# The ORDER of visits can differ from the recursive version. When only the set
# of nodes or a count matters, that is fine. When the order matters, use the
# version in section 6.


# ┌────────────────────────────────────────────────────────────┐
# │ 2. COUNTING CONNECTED COMPONENTS                           │
# └────────────────────────────────────────────────────────────┘
# A connected component is a group of nodes joined by paths. Start a DFS from
# every node nobody has reached yet: each start is a new component.

def count_components(n, edges):
    graph = [[] for _ in range(n + 1)]  # nodes 1..n; index 0 unused
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    seen = [False] * (n + 1)
    components = 0
    for start in range(1, n + 1):
        if seen[start]:
            continue
        components += 1  # a node nobody reached yet starts a new component
        seen[start] = True
        stack = [start]
        while stack:
            node = stack.pop()
            for nxt in graph[node]:
                if not seen[nxt]:
                    seen[nxt] = True
                    stack.append(nxt)
    return components

assert count_components(6, [(1, 2), (1, 3), (2, 4), (5, 6)]) == 2
assert count_components(3, []) == 3  # no edges: every node alone


# ┌────────────────────────────────────────────────────────────┐
# │ 3. FLOOD FILL ON A GRID                                    │
# └────────────────────────────────────────────────────────────┘
# Flood fill: from each floor cell nobody has reached yet, visit every floor
# cell joined to it. The CSES 1192 sample: '.' is floor, '#' is wall. How many
# rooms?

grid = [
    '########',
    '#..#...#',
    '####.#.#',
    '#..#...#',
    '########',
]

def count_rooms(grid):
    rows, cols = len(grid), len(grid[0])
    seen = [[False] * cols for _ in range(rows)]
    rooms = 0
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] != '.' or seen[r][c]:
                continue
            rooms += 1
            seen[r][c] = True
            stack = [(r, c)]
            while stack:
                y, x = stack.pop()
                for ny, nx in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                    if (0 <= ny < rows and 0 <= nx < cols
                            and grid[ny][nx] == '.' and not seen[ny][nx]):
                        seen[ny][nx] = True
                        stack.append((ny, nx))
    return rooms

assert count_rooms(grid) == 3


# ┌────────────────────────────────────────────────────────────┐
# │ 4. TREE CALCULATIONS: CHILDREN BEFORE PARENTS              │
# └────────────────────────────────────────────────────────────┘
# Recursion would add up the children's answers. Without recursion: list the
# nodes so parents come before children, then walk that list backwards.

# The CSES 1674 sample: employees 1..5, and employee 1 is the top boss. The
# bosses of employees 2, 3, 4, 5 are 1, 1, 2, 3. How many people are below each
# employee, directly or not?

def subordinates(n, bosses):
    children = [[] for _ in range(n + 1)]
    for employee, boss in enumerate(bosses, start=2):
        children[boss].append(employee)

    order = []  # every parent appears before its children
    stack = [1]
    while stack:
        node = stack.pop()
        order.append(node)
        stack.extend(children[node])

    size = [1] * (n + 1)  # each person counts themselves
    for node in reversed(order):  # children are finished before their parents
        for child in children[node]:
            size[node] += size[child]
    return [size[i] - 1 for i in range(1, n + 1)]

assert subordinates(5, [1, 1, 2, 3]) == [4, 1, 1, 0, 0]


# ┌────────────────────────────────────────────────────────────┐
# │ 5. VERY DEEP INPUTS                                        │
# └────────────────────────────────────────────────────────────┘
# A path 1 - 2 - 3 - ... - 100 000: recursion would need 100 000 levels.

n = 10**5
path = [[] for _ in range(n + 1)]
for i in range(1, n):
    path[i].append(i + 1)
    path[i + 1].append(i)

seen = [False] * (n + 1)
seen[1] = True
stack = [1]
visited = 0
while stack:
    node = stack.pop()
    visited += 1
    for nxt in path[node]:
        if not seen[nxt]:
            seen[nxt] = True
            stack.append(nxt)
assert visited == n  # every node, and no RecursionError

# A tree that is one long chain: employee e's boss is e - 1.

chain_bosses = list(range(1, n))
answer = subordinates(n, chain_bosses)
assert answer[0] == n - 1  # the top boss has everyone below
assert answer[-1] == 0  # the last employee has nobody


# ┌────────────────────────────────────────────────────────────┐
# │ 6. THE REAL DFS ORDER: FINDING A CYCLE                     │
# └────────────────────────────────────────────────────────────┘
# dfs_stack marks nodes when it pushes them, so it doesn't walk the graph the
# way recursion would. Some problems need the real order, where the stack holds
# exactly the current path from the start: finding a cycle (CSES 1669 Round
# Trip), topological order, and more. So push (node, index of the next
# neighbour to try), and move on one neighbour at a time.

def find_cycle(graph, n):
    """Return a cycle as a list of nodes (first == last), or None.

    The graph is undirected, with nodes 1..n.
    """
    # state: 0 = not visited, 1 = on the current path, 2 = finished
    state = [0] * (n + 1)
    parent = [0] * (n + 1)
    for start in range(1, n + 1):
        if state[start]:
            continue
        state[start] = 1
        stack = [(start, 0)]
        while stack:
            node, i = stack[-1]
            if i == len(graph[node]):  # every neighbour tried: leave the path
                state[node] = 2
                stack.pop()
                continue
            stack[-1] = (node, i + 1)
            nxt = graph[node][i]
            if nxt == parent[node]:
                continue  # straight back along the same edge is not a cycle
            if state[nxt] == 1:  # nxt is on the current path: a cycle
                cycle = [nxt]
                v = node
                while v != nxt:
                    cycle.append(v)
                    v = parent[v]
                cycle.append(nxt)
                return cycle
            if state[nxt] == 0:
                state[nxt] = 1
                parent[nxt] = node
                stack.append((nxt, 0))
    return None

def build_graph(n, edges):
    graph = [[] for _ in range(n + 1)]
    for u, v in edges:
        graph[u].append(v)
        graph[v].append(u)
    return graph

triangle = build_graph(3, [(1, 2), (2, 3), (3, 1)])
assert find_cycle(triangle, 3) == [1, 3, 2, 1]

# A tree has no cycle:

assert find_cycle(build_graph(4, [(1, 2), (1, 3), (3, 4)]), 4) is None

# A cycle through all 100 000 nodes, still with no recursion:

ring = build_graph(n, [(i, i + 1) for i in range(1, n)] + [(n, 1)])
assert len(find_cycle(ring, n)) == n + 1


print('All checks passed.')

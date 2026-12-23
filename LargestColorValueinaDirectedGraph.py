"""
1857. Largest Color Value in a Directed Graph
Solved
Hard
Topics
premium lock icon
Companies
Hint
There is a directed graph of n colored nodes and m edges. The nodes are numbered from 0 to n - 1.

You are given a string colors where colors[i] is a lowercase English letter representing the color of the ith node in this graph (0-indexed). You are also given a 2D array edges where edges[j] = [aj, bj] indicates that there is a directed edge from node aj to node bj.

A valid path in the graph is a sequence of nodes x1 -> x2 -> x3 -> ... -> xk such that there is a directed edge from xi to xi+1 for every 1 <= i < k. The color value of the path is the number of nodes that are colored the most frequently occurring color along that path.

Return the largest color value of any valid path in the given graph, or -1 if the graph contains a cycle.

 

Example 1:

    [0:a] ---> [2:a] ---> [3:c] ---> [4:a]
      |
      v
    [1:b]

Input: colors = "abaca", edges = [[0,1],[0,2],[2,3],[3,4]]
Output: 3
Explanation: The path 0 -> 2 -> 3 -> 4 contains 3 nodes that are colored "a" (red in the above image).



Example 2:

     |-----|
     v     |
    [0] ---|

Input: colors = "a", edges = [[0,0]]
Output: -1
Explanation: There is a cycle from 0 to 0.
 

Constraints:

n == colors.length
m == edges.length
1 <= n <= 105
0 <= m <= 105
colors consists of lowercase English letters.
0 <= aj, bj < n


Hint 1
Use topological sort.

Hint 2
let dp[u][c] := the maximum count of vertices with color c of any path starting from vertex u. (by JerryJin2905)
"""




# Solving it using Topological sorting with time: O(v + e) and space: O(v + e)
from collections import deque, defaultdict

def largestPathValue(colors, edges):
    adj = defaultdict(list)
    n = len(colors)
    count = [[0] * 26 for i in range(n)]
    visit = 0
    res = 0

    indegree = [0] * n
    for src, dst in edges:
        adj[src].append(dst)
        indegree[dst] += 1

    q = deque()
    for i in range(n):
        if indegree[i] == 0:
            q.append(i)

    while q:
        node = q.popleft()
        visit += 1
        colorIdx = ord(colors[node]) - ord('a')
        count[node][colorIdx] += 1
        res = max(res, count[node][colorIdx])

        for nei in adj[node]:
            for c in range(26):
                count[nei][c] = max(count[nei][c], count[node][c])
            indegree[nei] -= 1
            if indegree[nei] == 0:
                q.append(nei)

    return res if visit == n else -1




# Solving it using DFS with time: O(v + e) and space: O(v + e)

def largestPathValueDFS(colors, edges):
    adj = defaultdict(list)
    n = len(colors)
    count = [[0] * 26 for i in range(n)]
    visit = set()
    path = set()
    res = 0

    for src, dst in edges:
        adj[src].append(dst)

    def dfs(node):
        if node in path:
            return float('inf')
        if node in visit:
            return 0

        visit.add(node)
        path.add(node)
        colorIdx = ord(colors[node]) - ord('a')
        count[node][colorIdx] = 1

        for nei in adj[node]:
            if dfs(nei) == float('inf'):
                return float('inf')
            for c in range(26):
                count[node][c] = max((1 if c == colorIdx else 0) + count[nei][c], count[node][c])

        path.remove(node)
        return max(count[node])

    for i in range(n):
        res = max(res, dfs(i))

    return -1 if res == float('inf') else res
    


    # [0:a] ---> [2:a] ---> [3:c] ---> [4:a]
    #   |
    #   v
    # [1:b]

colors = "abaca"
edges = [[0,1],[0,2],[2,3],[3,4]]
output = 3
# Explanation: The path 0 -> 2 -> 3 -> 4 contains 3 nodes that are colored "a" (red in the above image).

res = largestPathValue(colors, edges)
res2 = largestPathValueDFS(colors, edges)

print(res)
print(res2)
print(output)
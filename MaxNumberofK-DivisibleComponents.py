"""
2872. Maximum Number of K-Divisible Components

Solved
Hard
Topics
premium lock icon
Companies
Hint

There is an undirected tree with n nodes labeled from 0 to n - 1. You are given the integer n and a 2D integer array edges of length n - 1, where edges[i] = [ai, bi] indicates that there is an edge between nodes ai and bi in the tree.

You are also given a 0-indexed integer array values of length n, where values[i] is the value associated with the ith node, and an integer k.

A valid split of the tree is obtained by removing any set of edges, possibly empty, from the tree such that the resulting components all have values that are divisible by k, where the value of a connected component is the sum of the values of its nodes.

Return the maximum number of components in any valid split.

 

Example 1:

    [node]:value

            [1]:8                  [1]:8
          /     \                      \ 
        [2]:1   [3]:4          [2]:1   [3]:4
      /     \                /     \
    [4]:4   [0]:1          [4]:4   [0]:1

Input: n = 5, edges = [[0,2],[1,2],[1,3],[2,4]], values = [1,8,1,4,4], k = 6
Output: 2
Explanation: We remove the edge connecting node 1 with 2. The resulting split is valid because:
- The value of the component containing nodes 1 and 3 is values[1] + values[3] = 12.
- The value of the component containing nodes 0, 2, and 4 is values[0] + values[2] + values[4] = 6.
It can be shown that no other valid split has more than 2 connected components.



Example 2:

              [0]:3                           [0]:3          
          /           \                      
        [2]:6         [1]:0             [2]:6         [1]:0          
      /     \       /     \           /     \       /     \  
    [6]:1   [5]:2  [4]:5  [3]:1     [6]:1   [5]:2  [4]:5  [3]:1  

Input: n = 7, edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]], values = [3,0,6,1,5,2,1], k = 3
Output: 3
Explanation: We remove the edge connecting node 0 with 2, and the edge connecting node 0 with 1. The resulting split is valid because:
- The value of the component containing node 0 is values[0] = 3.
- The value of the component containing nodes 2, 5, and 6 is values[2] + values[5] + values[6] = 9.
- The value of the component containing nodes 1, 3, and 4 is values[1] + values[3] + values[4] = 6.
It can be shown that no other valid split has more than 3 connected components.
 

Constraints:

1 <= n <= 3 * 104
edges.length == n - 1
edges[i].length == 2
0 <= ai, bi < n
values.length == n
0 <= values[i] <= 109
1 <= k <= 109
Sum of values is divisible by k.
The input is generated such that edges represents a valid tree.
"""



# Solving it using DFS with time: O(n) and space: O(n)
from collections import defaultdict, deque

def maxKDivisibleComponents(n, edges, values, k):
    adj = defaultdict(list)
    res = 0

    for n1, n2 in edges:
        adj[n1].append(n2)
        adj[n2].append(n1)

    def dfs(node, parent):
        total = values[node]
        nonlocal res

        for child in adj[node]:
            if child != parent:
                total += dfs(child, node)
        if total % k == 0:
            res += 1
        return total

    dfs(0, -1) # (node, parent)
    return res



# Solving it using Topological sort with time: O(n) and space: O(n)
# this algorithm is not gonna have a maximum depth call error as the algorithm above if the input is so big


def maxKDivisibleComponentsII(n, edges, values, k):
    if n == 1:
        return 1

    adj = [[] for _ in range(n)]
    degree = [0] * n
    for n1, n2 in edges:
        adj[n1].append(n2)
        adj[n2].append(n1)
        degree[n1] += 1
        degree[n2] += 1

    # edges  = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]
    # adj    = [[1, 2], [0, 3, 4], [0, 5, 6], [1], [1], [2], [2]]
    # degree = [2, 3, 3, 1, 1, 1, 1] degree = edge

    rem = [v % k for v in values]
    visited = [False] * n
    q = deque(i for i in range(n) if degree[i] == 1)  # record all leave node
    components = 0

    # rem     = [0, 0, 0, 1, 2, 2, 1]   reminder
    # visited = [False, False, False, False, False, False, False]
    # q       = deque([3, 4, 5, 6])    leave node

    while q:
        node = q.popleft()
        visited[node] = True
        if rem[node] == 0:
            components += 1
        for child in adj[node]:
            if not visited[child]:
                rem[child] = (rem[child] + rem[node]) % k
                degree[child] -= 1
                if degree[child] == 1:
                    q.append(child)

    return components





    #           [0]:3                           [0]:3          
    #       /           \                      
    #     [2]:6         [1]:0             [2]:6         [1]:0          
    #   /     \       /     \           /     \       /     \  
    # [6]:1   [5]:2  [4]:5  [3]:1     [6]:1   [5]:2  [4]:5  [3]:1  

n = 7
edges = [[0,1],[0,2],[1,3],[1,4],[2,5],[2,6]]
values = [3,0,6,1,5,2,1]
k = 3
output = 3

res = maxKDivisibleComponents(n, edges, values, k)
res2 = maxKDivisibleComponentsII(n, edges, values, k)

print(res)
print(res2)
print(output)
"""
2359. Find Closest Node to Given Two Nodes

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given a directed graph of n nodes numbered from 0 to n - 1, where each node has at most one outgoing edge.

The graph is represented with a given 0-indexed array edges of size n, indicating that there is a directed edge from node i to node edges[i]. If there is no outgoing edge from i, then edges[i] == -1.

You are also given two integers node1 and node2.

Return the index of the node that can be reached from both node1 and node2, such that the maximum between the distance from node1 to that node, and from node2 to that node is minimized. If there are multiple answers, return the node with the smallest index, and if no possible answer exists, return -1.

Note that edges may contain cycles.

 

Example 1: 

    [1]----->[2]<------[0]
              |
              |
              v
             [3]

Input: edges = [2,2,3,-1], node1 = 0, node2 = 1
Output: 2
Explanation: The distance from node 0 to node 2 is 1, and the distance from node 1 to node 2 is 1.
The maximum of those two distances is 1. It can be proven that we cannot get a node with a smaller maximum distance than 1, so we return node 2.




Example 2:

    [1]<------[0]
      \
        \
          \-->[2]    

Input: edges = [1,2,-1], node1 = 0, node2 = 2
Output: 2
Explanation: The distance from node 0 to node 2 is 2, and the distance from node 2 to itself is 0.
The maximum of those two distances is 2. It can be proven that we cannot get a node with a smaller maximum distance than 2, so we return node 2.



Example 3:

    [0]------>[1]
     ^         |
     |         |
     |         |
     |         v
    [3]<------[2]  

Input: edges = [1,2,3,0]
node1 = 0
node2 = 2
Output: 0
 

Constraints:

n == edges.length
2 <= n <= 105
-1 <= edges[i] < n
edges[i] != i
0 <= node1, node2 < n
"""

# Solving it using BFS with time: O(n) and space: O(n)
from collections import deque, defaultdict

def closestMeetingNode(edges, node1, node2):
    adj = defaultdict(list)
    for i, e in enumerate(edges):
        adj[i].append(e)
    # adj = defaultdict(<class 'list'>, 
    # {
    # 0: [2], 
    # 1: [2], 
    # 2: [3], 
    # 3: [-1]
    # })

    def bfs(src, distantMap):
        q = deque()
        q.append([src, 0]) # node, distant
        distantMap[src] = 0

        while q:
            node, dist = q.popleft()
            for nei in adj[node]:
                if nei not in distantMap:
                    q.append([nei, dist + 1])
                    distantMap[nei] = dist + 1

    node1Dist, node2Dist = {}, {}
    bfs(node1, node1Dist)
    bfs(node2, node2Dist)

    # node1d {
    # 0: 0, 
    # 2: 1, 
    # 3: 2, 
    # -1: 3}
    # node2d {
    # 1: 0, 
    # 2: 1, 
    # 3: 2, 
    # -1: 3}

    res = -1
    resDist = float('inf')
    for i in range(len(edges)):
        if i in node1Dist and i in node2Dist:
            dist = max(node1Dist[i], node2Dist[i])
            if dist < resDist:
                res = i
                resDist = dist

    return res


def closestMeetingNodeII(edges, node1, node2):
    n = len(edges)
    seen1 = [False] * n
    seen2 = [False] * n
    a, b = node1, node2
    # edges = [2,2,3,-1], a = 0, b = 1
    # seen1 = [False, False, False, False]
    # seen2 = [False, False, False, False]


    while a != -1 or b != -1:
        if a != -1:
            seen1[a] = True
        if b != -1:
            seen2[b] = True

        # first loop
        # seen1 [True, False, False, False]
        # seen2 [False, True, False, False]
        # second loop
        # seen1 [True, False, True, False]
        # seen2 [False, True, True, False]


        candidates = []
        if a != -1 and seen2[a]:
            candidates.append(a)
        if b != -1 and seen1[b]:
            candidates.append(b)
        # first loop
        # candidates  []
        # second loop
        # candidates = [2, 2]
        if candidates:
            return min(candidates)  
        if a != -1:
            a = edges[a]
            if a != -1 and seen1[a]:
                a = -1
        if b != -1:
            b = edges[b]
            if b != -1 and seen2[b]:
                b = -1

    return -1



    # [1]----->[2]<------[0]
    #           |
    #           |
    #           v
    #          [3]

edges = [2,2,3,-1]
node1 = 0
node2 = 1
output = 2

res = closestMeetingNode(edges, node1, node2)
res2 = closestMeetingNodeII(edges, node1, node2)

print(res)
print(res2)
print(output)
"""
1129. Shortest Path with Alternating Colors

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given an integer n, the number of nodes in a directed graph where the nodes are labeled from 0 to n - 1. Each edge is red or blue in this graph, and there could be self-edges and parallel edges.

You are given two arrays redEdges and blueEdges where:

redEdges[i] = [ai, bi] indicates that there is a directed red edge from node ai to node bi in the graph, and
blueEdges[j] = [uj, vj] indicates that there is a directed blue edge from node uj to node vj in the graph.
Return an array answer of length n, where each answer[x] is the length of the shortest path from node 0 to node x such that the edge colors alternate along the path, or -1 if such a path does not exist.

 

Example 1:

Input: n = 3, redEdges = [[0,1],[1,2]], blueEdges = []
Output: [0,1,-1]



Example 2:

Input: n = 3, redEdges = [[0,1]], blueEdges = [[2,1]]
Output: [0,1,-1]



Example 3:

                RED        BLUE       RED
            [0]------>[1]------->[2]------->[3]

distant:     0         1          2          3  

Input: n = 4, redEdges = [[0,1],[2,3]], blueEdges = [[1,2]]
Output: [0,1,2,3]
Explanation: The route 0 → 1 → 2 → 3 uses red, blue, then red. Its prefixes reach nodes 1, 2, and 3 in 1, 2, and 3 edges.




Example 4:                          BLUE
                           |-------------------|
                           |                   |
                    RED    v   RED             |
                [0]------>[1]------->[2]       |
                           |-------------------|
    distant:     0         1          3            

Input: n = 3, redEdges = [[0,1],[1,2]], blueEdges = [[1,1]]
Output: [0,1,3]
Explanation: To reach node 2, take the red edge 0 → 1, the blue self-loop 1 → 1, and the red edge 1 → 2. This alternating route has length 3. Node 1 is reachable in one edge.
 

Constraints:

1 <= n <= 100
0 <= redEdges.length, blueEdges.length <= 400
redEdges[i].length == blueEdges[j].length == 2
0 <= ai, bi, uj, vj < n
"""




# Solving it using BFS with time: O(v + e) and space: O(v + e)
from collections import deque, defaultdict

def shortestAlternatingPaths(n, redEdges, blueEdges):
    red = defaultdict(list)
    blue = defaultdict(list)

    for src, dst in redEdges:
        red[src].append(dst)
    for src, dst in blueEdges:
        blue[src].append(dst)

    answer = [-1] * n
    q = deque()
    q.append([0, 0, None]) # node, lenght, prevColor
    visit = set()
    visit.add((0, None)) # node, color

    while q:
        node, lenght, prevColor = q.popleft()
        if answer[node] == -1:
            answer[node] = lenght

        if prevColor != 'RED':
            for nei in red[node]:
                if (nei, 'RED') not in visit:
                    visit.add((nei, 'RED'))
                    q.append([nei, lenght + 1, 'RED'])

        if prevColor != 'BLUE':
            for nei in blue[node]:
                if (nei, 'BLUE') not in visit:
                    visit.add((nei, 'BLUE'))
                    q.append([nei, lenght + 1, 'BLUE'])

    return answer





#                 RED        BLUE       RED
#             [0]------>[1]------->[2]------->[3]

# distant:     0         1          2          3  

n = 4
redEdges = [[0,1],[2,3]]
blueEdges = [[1,2]]
output = [0,1,2,3]


res = shortestAlternatingPaths(n, redEdges, blueEdges)

print(res)
print(output)
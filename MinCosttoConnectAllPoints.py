"""
1584. Min Cost to Connect All Points

Solved
Medium
Topics
premium lock icon
Companies
Hint

You are given an array points representing integer coordinates of some points on a 2D-plane, where points[i] = [xi, yi].

The cost of connecting two points [xi, yi] and [xj, yj] is the manhattan distance between them: |xi - xj| + |yi - yj|, where |val| denotes the absolute value of val.

Return the minimum cost to make all points connected. All points are connected if there is exactly one simple path between any two points.

 

Example 1:

       ^
    10 |     *
     9 |
     8 |
     7 |
     6 |
     5 |
     4 |
     3 |
     2 |    *     *
     1 |
     --*--------------*--------->
       0  1 2 3 4 5 6 7 8 9

Input: points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
Output: 20
Explanation: 

       ^
    10 |      *
     9 |     /
     8 |    |
     7 |    | 9
     6 |    |
     5 |    |                           Total cost : 4 + 3 + 9 + 4 = 20
     4 |    |
     3 |    |  3
     2 |    *-----*
     1 | / 4        \ 4
     --*--------------*--------->
       0  1 2 3 4 5 6 7 8 9

We can connect the points as shown above to get the minimum cost of 20.
Notice that there is a unique path between every pair of points.



Example 2:

Input: points = [[3,12],[-2,5],[-4,1]]
Output: 18
 

Constraints:

1 <= points.length <= 1000
-106 <= xi, yi <= 106
All pairs (xi, yi) are distinct.

Hint 1
Connect each pair of points with a weighted edge, the weight being the manhattan distance between those points.
Hint 2
The problem is now the cost of minimum spanning tree in graph with above edges.
"""




# Solving it using Prim's algorithm which is combinations of BFS and Min Heap with time: 
# O(n^2 logn) and space: O(n^2)
from collections import defaultdict
import heapq

def minCostConnectPoints(points):
    n = len(points)
    adj = defaultdict(list)
    for node in range(n):
        x1, y1 = points[node]
        for nei in range(node + 1, n):
            x2, y2 = points[nei]
            dist = abs(x1 - x2) + abs(y1 - y2)
            adj[node].append([dist, nei])
            adj[nei].append([dist, node])

    # Prim's Algorithm
    res = 0
    visit = set()
    minHeap = [[0, 0]] # [cost, node]

    while len(visit) != n:
        cost, node = heapq.heappop(minHeap)
        if node in visit:
            continue
        visit.add(node)
        res += cost
        for neiCost, nei in adj[node]:
            if nei not in visit:
                heapq.heappush(minHeap, [neiCost, nei])

    return res


    

points = [[0,0],[2,2],[3,10],[5,2],[7,0]]
output = 20

res = minCostConnectPoints(points)

print(res)
print(output)
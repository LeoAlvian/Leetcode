"""
2503. Maximum Number of Points From Grid Queries

Solved
Hard
Topics
premium lock icon
Companies
Hint

You are given an m x n integer matrix grid and an array queries of size k.

Find an array answer of size k such that for each integer queries[i] you start in the top left cell of the matrix and repeat the following process:

If queries[i] is strictly greater than the value of the current cell that you are in, then you get one point if it is your first time visiting this cell, and you can move to any adjacent cell in all 4 directions: up, down, left, and right.
Otherwise, you do not get any points, and you end this process.
After the process, answer[i] is the maximum number of points you can get. Note that for each query you are allowed to visit the same cell multiple times.

Return the resulting array answer.

 

Example 1:

    [1,2,3]
    [2,5,7]
    [3,5,1]

Input: grid = [[1,2,3],[2,5,7],[3,5,1]], queries = [5,6,2]
Output: [5,8,1]
Explanation: The diagrams above show which cells we visit to get points for each query.



Example 2:

    [5,2,1]
    [1,1,2]

Input: grid = [[5,2,1],[1,1,2]], queries = [3]
Output: [0]
Explanation: We can not get any points because the value of the top left cell is already greater than or equal to 3.
 

Constraints:

m == grid.length
n == grid[i].length
2 <= m, n <= 1000
4 <= m * n <= 105
k == queries.length
1 <= k <= 104
1 <= grid[i][j], queries[i] <= 106
"""

import heapq

def maxPoints(grid, queries):
    ROWS, COLS = len(grid), len(grid[0])
    q_idx = [(q, i) for i, q in enumerate(queries)]
    q_idx.sort()
    res = [0] * len(queries)
    minHeap = [(grid[0][0], 0, 0)]
    visit = set([(0, 0)])
    point = 0

    for val, idx in q_idx:
        while minHeap and minHeap[0][0] < val:
            node, r, c = heapq.heappop(minHeap)
            point += 1
            directions = [[r + 1, c], [r - 1, c], [r, c + 1], [r, c - 1]]
            for dr, dc in directions:
                if 0 <= dr < ROWS and 0 <= dc < COLS and (dr, dc) not in visit:
                    heapq.heappush(minHeap, (grid[dr][dc], dr, dc))
                    visit.add((dr, dc))
        res[idx] = point
    
    return res


    # [1,2,3]
    # [2,5,7]
    # [3,5,1]

grid = [[1,2,3],[2,5,7],[3,5,1]]
queries = [5,6,2]
output = [5,8,1]

res = maxPoints(grid, queries)

print(res)
print(output)
"""
1162. As Far from Land as Possible

Solved
Medium
Topics
premium lock icon
Companies
Hint

Given an n x n grid containing only values 0 and 1, where 0 represents water and 1 represents land, find a water cell such that its distance to the nearest land cell is maximized, and return the distance. If no land or water exists in the grid, return -1.

The distance used in this problem is the Manhattan distance: the distance between two cells (x0, y0) and (x1, y1) is |x0 - x1| + |y0 - y1|.

 

Example 1:

    [1,0,1]
    [0,0,0]
    [1,0,1]

Input: grid = [[1,0,1],[0,0,0],[1,0,1]]
Output: 2
Explanation: The cell (1, 1) is as far as possible from all the land with distance 2.



Example 2:

    [1,0,0]
    [0,0,0]
    [0,0,0]

Input: grid = [[1,0,0],[0,0,0],[0,0,0]]
Output: 4
Explanation: The cell (2, 2) is as far as possible from all the land with distance 4.
 

Constraints:

n == grid.length
n == grid[i].length
1 <= n <= 100
grid[i][j] is 0 or 1
"""



# Solving it using Multi Source BFS with time: O(n^2) and space: O(n^2)
from collections import deque

def maxDistance(grid):
    n = len(grid)
    q = deque()
    directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

    for r in range(n):
        for c in range(n):
            if grid[r][c]:
                q.append([r, c])

    if len(q) == n * n or not q:
        return -1
    
    res = 0
    while q:
        r, c = q.popleft()
        res = grid[r][c]
        for dr, dc in directions:
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                q.append([nr, nc])
                grid[nr][nc] = grid[r][c] + 1

    return res - 1




# Using BFS but slightly different in term of checking the directions which is faster on leetcode

def maxDistanceII(grid):
    n = len(grid)
    q = deque()

    for r in range(n):
        for c in range(n):
            if grid[r][c]:
                q.append([r, c])

    if len(q) == n * n or not q:
        return -1

    res = 0
    while q:
        res += 1
        for i in range(len(q)):
            r, c = q.popleft()
            if r > 0 and grid[r - 1][c] == 0:
                grid[r - 1][c] = res
                q.append([r - 1, c])
            if c > 0 and grid[r][c - 1] == 0:
                grid[r][c - 1] = res
                q.append([r, c - 1])
            if r < n - 1 and grid[r + 1][c] == 0:
                grid[r + 1][c] = res
                q.append([r + 1, c])
            if c < n - 1 and grid[r][c + 1] == 0:
                grid[r][c + 1] = res
                q.append([r, c + 1])

    maxRes = 1
    for r in range(n):
        for c in range(n):
            res = grid[r][c]
            maxRes = max(maxRes, res)

    return maxRes




    # [1,0,1]
    # [0,0,0]
    # [1,0,1]

grid = [[1,0,1],[0,0,0],[1,0,1]]
grid2 = [[1,0,1],[0,0,0],[1,0,1]]
output = 2

res = maxDistance(grid)
res2 = maxDistanceII(grid2)

print(res)
print(res2)
print(output)